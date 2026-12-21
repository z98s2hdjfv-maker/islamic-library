#!/usr/bin/env python3
"""The four caliphs' index: what each of Abu Bakr, Umar, Uthman and Ali narrates or says, by topic.

Source: the hadith layer (apparatus/hadith/*.jsonl.gz), records whose `caliph` field is set (the caliph is the
Companion at the head of the chain). One row per (record, topic) in apparatus/caliphs/caliph_index.tsv.gz.

  python3 pipeline/index/caliphs.py --repo . --build
  python3 pipeline/index/caliphs.py --repo . --caliph ali --topic khawarij            # list, graded first
  python3 pipeline/index/caliphs.py --repo . --caliph umar --phrase "الأمانة" --limit 5
  python3 pipeline/index/caliphs.py --repo . --topic khawarij --count                  # all four, counts only
  python3 pipeline/index/caliphs.py --repo . --topics                                  # the topic list

It gathers evidence and does not grade. Cautions (docs/index/CALIPHS.md):
- A row may be the Prophet's words narrated by the caliph, or the caliph's own words or act. `speaks` is a cue only
  (prophet = the text names the Prophet; own? = it does not): read the record.
- `via` = isnad_tail where the layer records a Follower as narrator and the caliph was found at the end of the chain
  ("... Suwayd ibn Ghafala said: Ali said"): a pattern match, so check who speaks.
- `check_name` = 1 where the narrator is a bare "Abu Bakr" in a book by a compiler of that name.
- Topics are word matches, not sense-filtered. The snippet is the normalised text around the match (hamza and
  alif forms folded): quote from the record itself, never from the snippet.
"""
import argparse, collections, csv, glob, gzip, io, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'search'))
from textnorm import norm

OUT = 'apparatus/caliphs/caliph_index.tsv.gz'
SUMMARY = 'reports/index/caliph_summary.tsv'
NAMES = {'abu bakr': 'Abu Bakr', 'abubakr': 'Abu Bakr', 'umar': 'Umar', 'uthman': 'Uthman', 'ali': 'Ali'}
PROPHET = re.compile(norm('رسول الله') + '|' + norm('النبي') + '|' + norm('نبي الله'))
ABU_BAKR_COMPILERS = ('0311IbnKhuzayma', '0292AbuBakrBazzar', '0235IbnAbiShayba', '0458Bayhaqi', '0211CabdRazzaq')
COLS = ['caliph', 'topic', 'hadith_id', 'collection', 'printed', 'speaks', 'check_name', 'via', 'graded', 'grades', 'snippet']
# v57: the layer's `caliph` field is set only where the caliph is the recorded narrator. Where a Follower is recorded
# ("... from Suwayd ibn Ghafala: Ali said"), the caliph is found at the tail of the chain instead (via = isnad_tail).
_V = '(?:قال|عن|سمعت|ان|خطبنا|اتيت|سالت|شهدت|راي|رايت)'
_H = '(?: (?:رضي الله عنه|رضي الله تعالي عنه|رضوان الله عليه|عليه السلام|كرم الله وجهه))?'
_S = '(?: (?:قال|يقول|انه قال|انه|يخطب|علي المنبر|وهو علي المنبر))*[ :،.]*$'
TAIL = [(c, re.compile(norm(_V) + ' ' + norm(n) + _H.replace('رضي الله تعالي عنه', norm('رضي الله تعالى عنه')) + _S)) for c, n in [
    ('Ali', '(?:امير المومنين )?علي(?:ا)?(?: بن ابي طالب)?'), ('Umar', 'عمر(?: بن الخطاب)?'),
    ('Uthman', 'عثمان(?: بن عفان)?'), ('Abu Bakr', '(?:ابو|ابا|ابي) بكر(?: الصديق)?')]]


def tail_caliph(isnad):
    t = re.sub(r'\s+', ' ', norm(isnad or ''))[-70:].strip()
    for c, r_ in TAIL:
        if r_.search(t):
            return c
    return None


def rx(forms):
    """A form matches as a whole word, allowing the one-letter proclitics (wa-, fa-, bi-, li-, ka-) before it."""
    return re.compile(r'(?<![\u0621-\u064a])[\u0648\u0641]?[\u0628\u0644\u0643]?(?:' + '|'.join(re.escape(f) for f in forms) + r')(?![\u0621-\u064a])')


def topics(repo):
    rows = list(csv.DictReader(open(os.path.join(repo, 'catalogs/caliph_topics.tsv'), encoding='utf-8'), delimiter='\t'))
    out = []
    for r in rows:
        forms = [norm(f) for f in r['arabic_forms'].split('|') if f.strip()]
        out.append((r['topic'], r['label'], rx(forms), r.get('note', '')))
    for r in csv.DictReader(open(os.path.join(repo, 'catalogs/concepts.tsv'), encoding='utf-8'), delimiter='\t'):
        forms = [norm(f) for f in r['arabic_forms'].split('|') if f.strip()]
        if forms and r['concept'] not in {t[0] for t in out}:
            out.append((r['concept'], r['label'], rx(forms), 'from catalogs/concepts.tsv'))
    return out


def grade_text(d):
    gs = d.get('grades') or []
    real = [g for g in gs if g.get('method') != 'collection']
    txt = '; '.join(f"{g.get('by')}: {g.get('grade')}" for g in (real or gs))
    return (1 if real or any('Bukhari' in str(g.get('by')) or 'Muslim' in str(g.get('by')) for g in gs) else 0), txt[:160]


def printed(d):
    e = d.get('edition_numbers') or []
    return f"{e[0].get('number')} ({e[0].get('edition')})" if e else str(d.get('number'))


def build(repo):
    tps = topics(repo)
    rows, summ = [], collections.Counter()
    seen, vias = collections.Counter(), collections.Counter()
    for p in sorted(glob.glob(os.path.join(repo, 'apparatus/hadith/*.jsonl.gz'))):
        for line in gzip.open(p, 'rt', encoding='utf-8'):
            d = json.loads(line)
            c, via = d.get('caliph'), 'narrator'
            if not c:
                c, via = tail_caliph(d.get('isnad')), 'isnad_tail'
                if not c:
                    continue
            seen[c] += 1; vias[via] += 1
            matn = d.get('matn') or ''
            n = norm(matn)
            speaks = 'prophet' if PROPHET.search(n) or PROPHET.search(norm((d.get('isnad') or '')[-60:])) else 'own?'
            chk = 1 if c == 'Abu Bakr' and norm(d.get('narrator') or '') == norm('أبو بكر') and d['collection'].startswith(ABU_BAKR_COMPILERS) else 0
            g, gt = grade_text(d)
            flat = re.sub(r'\s+', ' ', n)                      # the normalised text: the snippet is cut around the match
            hit = [(t, m) for t, m in ((t, r_.search(flat)) for t, _, r_, _ in tps) if m]
            if not hit:
                rows.append([c, '(none)', d['id'], d['collection'], printed(d), speaks, chk, via, g, gt, flat[:240]]); summ[(c, '(none)')] += 1
            for t, m in hit:
                a0 = max(0, m.start() - 120)
                rows.append([c, t, d['id'], d['collection'], printed(d), speaks, chk, via, g, gt, ('' if a0 == 0 else '... ') + flat[a0:m.end() + 120]])
                summ[(c, t)] += 1
    os.makedirs(os.path.join(repo, os.path.dirname(OUT)), exist_ok=True)
    rows.sort(key=lambda r: (r[0], r[1], -r[8], r[3], r[2]))
    buf = io.StringIO(); w = csv.writer(buf, delimiter='\t', lineterminator='\n'); w.writerow(COLS); w.writerows(rows)
    with gzip.GzipFile(os.path.join(repo, OUT), 'wb', mtime=0) as gz:
        gz.write(buf.getvalue().encode('utf-8'))
    os.makedirs(os.path.join(repo, os.path.dirname(SUMMARY)), exist_ok=True)
    order = ['Abu Bakr', 'Umar', 'Uthman', 'Ali']
    with open(os.path.join(repo, SUMMARY), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['topic', 'label'] + order)
        w.writerow(['(records)', 'all records of the caliph in the hadith layer'] + [seen[c] for c in order])
        for t, label, _, _ in tps:
            if any(summ[(c, t)] for c in order):
                w.writerow([t, label] + [summ[(c, t)] for c in order])
        w.writerow(['(none)', 'no topic matched'] + [summ[(c, '(none)')] for c in order])
    print(f"caliph index: {len(rows)} rows from {sum(seen.values())} records ({', '.join(f'{c} {seen[c]}' for c in order)}) ; {vias['narrator']} by the recorded narrator, {vias['isnad_tail']} by the tail of the chain -> {OUT}")


def load(repo):
    p = os.path.join(repo, OUT)
    if not os.path.exists(p):
        sys.exit('no index yet: run  python3 pipeline/index/caliphs.py --repo . --build')
    return list(csv.DictReader(io.TextIOWrapper(gzip.open(p, 'rb'), encoding='utf-8'), delimiter='\t'))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--repo', default='.'); ap.add_argument('--build', action='store_true')
    ap.add_argument('--caliph'); ap.add_argument('--topic'); ap.add_argument('--phrase')
    ap.add_argument('--own', action='store_true', help="only rows whose text does not name the Prophet (a cue for the caliph's own words)")
    ap.add_argument('--count', action='store_true'); ap.add_argument('--topics', action='store_true')
    ap.add_argument('--limit', type=int, default=10); ap.add_argument('--context', type=int, default=220)
    a = ap.parse_args()
    if a.build:
        return build(a.repo)
    if a.topics:
        for t, label, _, note in topics(a.repo):
            print(f"{t}\t{label}\t{note}")
        return
    rows = load(a.repo)
    if a.caliph:
        c = NAMES.get(a.caliph.lower().replace('-', ' ').replace('_', ' '))
        if not c:
            sys.exit('caliph: abu-bakr | umar | uthman | ali')
        rows = [r for r in rows if r['caliph'] == c]
    if a.topic:
        rows = [r for r in rows if r['topic'] == a.topic]
    if a.own:
        rows = [r for r in rows if r['speaks'] == 'own?']
    if a.phrase:
        q = norm(a.phrase); rows = [r for r in rows if q in norm(r['snippet'])]
    uniq, seen = [], set()
    for r in rows:
        k = (r['caliph'], r['hadith_id'])
        if k not in seen:
            seen.add(k); uniq.append(r)
    if a.count:
        cnt = collections.Counter((r['caliph'], r['speaks']) for r in uniq)
        for c in ['Abu Bakr', 'Umar', 'Uthman', 'Ali']:
            if cnt[(c, 'prophet')] or cnt[(c, 'own?')]:
                print(f"{c}: {cnt[(c, 'prophet')] + cnt[(c, 'own?')]} records ({cnt[(c, 'own?')]} do not name the Prophet)")
        return
    print(f"{len(uniq)} records; showing {min(a.limit, len(uniq))}. A cue is not a grade: read the record (zgrep the id in apparatus/hadith/).")
    for r in uniq[:a.limit]:
        flag = '  [check the name: a compiler called Abu Bakr]' if r['check_name'] == '1' else ''
        flag += '  [found at the tail of the chain: check who speaks]' if r['via'] == 'isnad_tail' else ''
        print(f"\n{r['caliph']} | {r['hadith_id']} | no. {r['printed']} | speaks: {r['speaks']}{flag}\n  grades: {r['grades'] or '(none in the layer)'}\n  {r['snippet'][:a.context]}")


if __name__ == '__main__':
    main()
