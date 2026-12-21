#!/usr/bin/env python3
"""The four caliphs' index: what each of Abu Bakr, Umar, Uthman and Ali narrates, says or does, by topic.

Three layers, kept apart in the `layer` column and always shown in this order:
  hadith  the hadith layer (apparatus/hadith/*.jsonl.gz): records whose Companion is the caliph (the `caliph` field, or,
          where a Follower is the recorded narrator, the caliph found at the tail of the chain: via = isnad_tail)
  athar   the athar works of the Companions canon (corpus/athar/: the two Musannafs, al-Bayhaqi's Sunan, Abu Ubayd's
          Amwal, Abu Yusuf's Kharaj): paragraphs in which a caliph is named as speaking or acting. No grades here.
  izala   Shah Wali Allah's Izalat al-khafa (d. 1176; OCR): a late report about the caliphs, not their transmitters.

  python3 pipeline/index/caliphs.py --repo . --build
  python3 pipeline/index/caliphs.py --repo . --caliph ali --topic khawarij            # list, hadith layer first
  python3 pipeline/index/caliphs.py --repo . --caliph abu-bakr --topic amana --own     # his own words (a cue)
  python3 pipeline/index/caliphs.py --repo . --caliph umar --phrase "الأمانة" --layer athar --limit 5
  python3 pipeline/index/caliphs.py --repo . --topic khawarij --count                  # all four, by layer
  python3 pipeline/index/caliphs.py --repo . --topics                                  # the topic list

It gathers evidence and does not grade. Cautions (docs/index/CALIPHS.md):
- `speaks`: prophet = the text names the Prophet (usually his words, narrated by the caliph); own = the caliph is the
  subject of a verb of saying, writing or ruling and the Prophet is not named; own? = neither. A cue: read the record.
- athar rows come from name patterns in running text, without the chain being parsed: check that it is the caliph
  (not another Umar, Uthman or Ali) and that the report reaches him.
- `check_name` = 1 where the narrator is a bare "Abu Bakr" in a book by a compiler of that name.
- Topics are word matches, not sense-filtered. The snippet is the normalised text around the match (hamza and alif
  forms folded): quote from the record itself, never from the snippet.
"""
import argparse, collections, csv, glob, gzip, io, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'search'))
from textnorm import norm

OUT = 'apparatus/caliphs/caliph_index.tsv.gz'
SUMMARY = 'reports/index/caliph_summary.tsv'
ORDER = ['Abu Bakr', 'Umar', 'Uthman', 'Ali']
LAYERS = ['hadith', 'athar', 'izala']
NAMES = {'abu bakr': 'Abu Bakr', 'abubakr': 'Abu Bakr', 'umar': 'Umar', 'uthman': 'Uthman', 'ali': 'Ali'}
ABU_BAKR_COMPILERS = ('0311IbnKhuzayma', '0292AbuBakrBazzar', '0235IbnAbiShayba', '0458Bayhaqi', '0211CabdRazzaq')
COLS = ['caliph', 'topic', 'layer', 'record_id', 'work', 'printed', 'speaks', 'check_name', 'via', 'graded', 'grades', 'snippet']
ATHAR_WORKS = ['0235IbnAbiShayba.Musannaf', '0211CabdRazzaqSancani.Musannaf', '0458Bayhaqi.SunanKubra', '0224QasimIbnSallam.Amwal', '0182AbuYusufYacqub.Kharaj']
IZALA = 'corpus/dihlawi/1176ShahWaliAllahDihlawi.IzalatKhafa.jsonl.gz'

N = lambda s: re.sub(r'\s+', ' ', norm(s or ''))
PROPHET = re.compile('|'.join(N(x) for x in ['رسول الله', 'النبي', 'نبي الله']))
_HON = '(?: (?:' + '|'.join(N(x) for x in ['رضي الله عنه', 'رضي الله تعالى عنه', 'رضوان الله عليه', 'عليه السلام', 'كرم الله وجهه', 'رحمه الله']) + '))?'
_SAY = [N(x) for x in ['قال', 'فقال', 'يقول', 'كتب', 'فكتب', 'خطب', 'قضى', 'فقضى', 'أمر', 'فأمر', 'نهى']]           # own-speech verbs
_ACT = _SAY + [N(x) for x in ['أن', 'عن', 'سمعت', 'شهدت', 'رأيت', 'كان', 'أتي', 'أتى', 'إلى', 'سئل', 'سألت', 'جلد', 'صلى', 'استعمل', 'بعث']]
_AFTER = [N(x) for x in ['قال', 'يقول', 'كتب', 'قضى', 'أنه', 'كان', 'أمر', 'نهى', 'خطب', 'جلد', 'فقال', 'سئل', 'أتي', 'في', 'إلى', 'لما', 'حين', 'وهو', 'على المنبر', 'يخطب']]
_PERSON = {'Ali': '(?:' + N('أمير المؤمنين') + ' )?' + N('علي') + '(?:ا)?(?: ' + N('بن أبي طالب') + ')?',
           'Umar': N('عمر') + '(?: ' + N('بن الخطاب') + ')?',
           'Uthman': N('عثمان') + '(?: ' + N('بن عفان') + ')?',
           'Abu Bakr': '(?:' + '|'.join(N(x) for x in ['أبو', 'أبا', 'أبي']) + ') ' + N('بكر') + '(?: ' + N('الصديق') + ')?'}
# tail of a chain in the hadith layer: "... said: Ali said"
TAIL = [(c, re.compile('(?:' + '|'.join(_ACT[:len(_SAY) + 5]) + ') ' + p + _HON + '(?: (?:' + '|'.join(_AFTER[:5] + [N('أنه قال'), N('على المنبر')]) + '))*[ :،.]*$')) for c, p in _PERSON.items()]
# running text of the athar works: verb + caliph + (honorific) + a following word that shows he is the subject
TEXT = [(c, re.compile('(?<![\u0621-\u064a])(' + '|'.join(_ACT) + ') ' + p + _HON + '(?= (?:' + '|'.join(_AFTER) + ')|[:،.]|$)')) for c, p in _PERSON.items()]


def rx(forms):
    """A form matches as a whole word, allowing the one-letter proclitics (wa-, fa-, bi-, li-, ka-) before it."""
    return re.compile(r'(?<![\u0621-\u064a])[\u0648\u0641]?[\u0628\u0644\u0643]?(?:' + '|'.join(re.escape(f) for f in forms) + r')(?![\u0621-\u064a])')


def topics(repo):
    out = []
    for r in csv.DictReader(open(os.path.join(repo, 'catalogs/caliph_topics.tsv'), encoding='utf-8'), delimiter='\t'):
        forms = [norm(f) for f in r['arabic_forms'].split('|') if f.strip()]
        out.append((r['topic'], r['label'], rx(forms), r.get('note', '')))
    for r in csv.DictReader(open(os.path.join(repo, 'catalogs/concepts.tsv'), encoding='utf-8'), delimiter='\t'):
        forms = [norm(f) for f in r['arabic_forms'].split('|') if f.strip()]
        if forms and r['concept'] not in {t[0] for t in out}:
            out.append((r['concept'], r['label'], rx(forms), 'from catalogs/concepts.tsv'))
    return out


def tail_caliph(isnad):
    t = N(isnad)[-70:].strip()
    for c, r_ in TAIL:
        if r_.search(t):
            return c
    return None


def grade_text(d):
    gs = d.get('grades') or []
    real = [g for g in gs if g.get('method') != 'collection']
    txt = '; '.join(f"{g.get('by')}: {g.get('grade')}" for g in (real or gs))
    return (1 if real or any('Bukhari' in str(g.get('by')) or 'Muslim' in str(g.get('by')) for g in gs) else 0), txt[:160]


def printed(d):
    e = d.get('edition_numbers') or []
    return f"{e[0].get('number')} ({e[0].get('edition')})" if e else str(d.get('number'))


def emit(rows, summ, tps, c, layer, rid, work, pr, speaks, chk, via, g, gt, flat, anchor=None):
    hit = [(t, m) for t, m in ((t, r_.search(flat)) for t, _, r_, _ in tps) if m]
    if not hit:
        a0 = max(0, (anchor or 0) - 60)
        rows.append([c, '(none)', layer, rid, work, pr, speaks, chk, via, g, gt, ('' if a0 == 0 else '... ') + flat[a0:a0 + 240]]); summ[(layer, c, '(none)')] += 1
    for t, m in hit:
        a0 = max(0, m.start() - 120)
        rows.append([c, t, layer, rid, work, pr, speaks, chk, via, g, gt, ('' if a0 == 0 else '... ') + flat[a0:m.end() + 120]]); summ[(layer, c, t)] += 1


def build(repo):
    tps = topics(repo)
    rows, summ, seen, vias = [], collections.Counter(), collections.Counter(), collections.Counter()
    # 1. the hadith layer
    for p in sorted(glob.glob(os.path.join(repo, 'apparatus/hadith/*.jsonl.gz'))):
        for line in gzip.open(p, 'rt', encoding='utf-8'):
            d = json.loads(line)
            c, via = d.get('caliph'), 'narrator'
            if not c:
                c, via = tail_caliph(d.get('isnad')), 'isnad_tail'
                if not c:
                    continue
            seen[('hadith', c)] += 1; vias[via] += 1
            flat = N(d.get('matn'))
            speaks = 'prophet' if PROPHET.search(flat) or PROPHET.search(N(d.get('isnad'))[-60:]) else 'own?'
            chk = 1 if c == 'Abu Bakr' and norm(d.get('narrator') or '') == norm('أبو بكر') and d['collection'].startswith(ABU_BAKR_COMPILERS) else 0
            g, gt = grade_text(d)
            emit(rows, summ, tps, c, 'hadith', d['id'], d['collection'], printed(d), speaks, chk, via, g, gt, flat)
    # 2. the athar works: a paragraph in which a caliph is the subject of a verb
    for w in ATHAR_WORKS:
        for p in sorted(glob.glob(os.path.join(repo, 'corpus/athar', w + '*.jsonl.gz'))):
            for line in gzip.open(p, 'rt', encoding='utf-8'):
                d = json.loads(line)
                raw = d.get('text') or d.get('text_raw') or ''
                if len(raw) < 40:
                    continue
                flat = N(raw)
                num = re.match(r'\s*(\d{1,6})\s', raw)
                got = {}
                for c, r_ in TEXT:
                    m = r_.search(flat)
                    if m:
                        got[c] = m
                for c, m in got.items():
                    seen[('athar', c)] += 1
                    prophet = bool(PROPHET.search(flat))
                    speaks = 'prophet' if prophet else ('own' if m.group(1) in _SAY else 'own?')
                    emit(rows, summ, tps, c, 'athar', d['id'], w, num.group(1) if num else f"vol {d.get('vol')} p. {(d.get('page_before') or 0) + 1}", speaks, 0, 'text_pattern', 0, '', flat, m.start())
    # 3. Izalat al-khafa: a late report, OCR
    p = os.path.join(repo, IZALA)
    if os.path.exists(p):
        for line in gzip.open(p, 'rt', encoding='utf-8'):
            d = json.loads(line)
            flat = N(d.get('text') or d.get('text_raw'))
            for c, r_ in TEXT:
                m = r_.search(flat)
                if m:
                    seen[('izala', c)] += 1
                    emit(rows, summ, tps, c, 'izala', d['id'], '1176ShahWaliAllahDihlawi.IzalatKhafa', f"vol {d.get('vol')} p. {d.get('printed_page')}", 'report', 0, 'text_pattern', 0, '', flat, m.start())
    os.makedirs(os.path.join(repo, os.path.dirname(OUT)), exist_ok=True)
    rows.sort(key=lambda r: (ORDER.index(r[0]), r[1], LAYERS.index(r[2]), -r[9], r[4], r[3]))
    buf = io.StringIO(); w = csv.writer(buf, delimiter='\t', lineterminator='\n'); w.writerow(COLS); w.writerows(rows)
    with gzip.GzipFile(os.path.join(repo, OUT), 'wb', mtime=0) as gz:
        gz.write(buf.getvalue().encode('utf-8'))
    os.makedirs(os.path.join(repo, os.path.dirname(SUMMARY)), exist_ok=True)
    with open(os.path.join(repo, SUMMARY), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['topic', 'label'] + [f'{c} ({l})' for c in ORDER for l in LAYERS])
        w.writerow(['(records)', 'all records of the caliph in the layer'] + [seen[(l, c)] for c in ORDER for l in LAYERS])
        for t, label, _, _ in tps + [('(none)', 'no topic matched', None, '')]:
            if any(summ[(l, c, t)] for c in ORDER for l in LAYERS):
                w.writerow([t, label] + [summ[(l, c, t)] for c in ORDER for l in LAYERS])
    tot = {l: sum(seen[(l, c)] for c in ORDER) for l in LAYERS}
    print(f"caliph index: {len(rows)} rows. hadith layer {tot['hadith']} records ({vias['narrator']} by narrator, {vias['isnad_tail']} by the tail of the chain); athar works {tot['athar']}; Izalat al-khafa {tot['izala']} -> {OUT}")
    for c in ORDER:
        print(f"  {c}: " + ', '.join(f"{l} {seen[(l, c)]}" for l in LAYERS))


def load(repo):
    p = os.path.join(repo, OUT)
    if not os.path.exists(p):
        sys.exit('no index yet: run  python3 pipeline/index/caliphs.py --repo . --build')
    return list(csv.DictReader(io.TextIOWrapper(gzip.open(p, 'rb'), encoding='utf-8'), delimiter='\t'))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--repo', default='.'); ap.add_argument('--build', action='store_true')
    ap.add_argument('--caliph'); ap.add_argument('--topic'); ap.add_argument('--phrase')
    ap.add_argument('--layer', choices=LAYERS, help='only one layer')
    ap.add_argument('--own', action='store_true', help="only rows that are not the Prophet's words (speaks = own or own?): a cue")
    ap.add_argument('--count', action='store_true'); ap.add_argument('--topics', action='store_true')
    ap.add_argument('--limit', type=int, default=10); ap.add_argument('--context', type=int, default=240)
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
    if a.layer:
        rows = [r for r in rows if r['layer'] == a.layer]
    if a.own:
        rows = [r for r in rows if r['speaks'] in ('own', 'own?')]
    if a.phrase:
        q = N(a.phrase); rows = [r for r in rows if q in r['snippet']]
    uniq, seen = [], set()
    for r in rows:
        k = (r['caliph'], r['record_id'])
        if k not in seen:
            seen.add(k); uniq.append(r)
    uniq.sort(key=lambda r: (ORDER.index(r['caliph']), LAYERS.index(r['layer']), 0 if r['speaks'] == 'own' else 1, -int(r['graded'])))
    if a.count:
        cnt = collections.Counter((r['caliph'], r['layer']) for r in uniq); own = collections.Counter(r['caliph'] for r in uniq if r['speaks'] == 'own')
        for c in ORDER:
            if any(cnt[(c, l)] for l in LAYERS):
                print(f"{c}: " + ', '.join(f"{l} {cnt[(c, l)]}" for l in LAYERS) + f"; marked as his own words: {own[c]}")
        return
    print(f"{len(uniq)} records; showing {min(a.limit, len(uniq))}. A cue is not a grade: open the record.")
    for r in uniq[:a.limit]:
        flag = '  [check the name: a compiler called Abu Bakr]' if r['check_name'] == '1' else ''
        flag += '  [found at the tail of the chain: check who speaks]' if r['via'] == 'isnad_tail' else ''
        flag += '  [name pattern in running text: check it is the caliph and the chain reaches him]' if r['via'] == 'text_pattern' and r['layer'] == 'athar' else ''
        flag += '  [late report, OCR]' if r['layer'] == 'izala' else ''
        print(f"\n{r['caliph']} | {r['layer']} | {r['record_id']} | {r['printed']} | speaks: {r['speaks']}{flag}\n  grades: {r['grades'] or '(none)'}\n  {r['snippet'][:a.context]}")


if __name__ == '__main__':
    main()
