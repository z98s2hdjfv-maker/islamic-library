# The four caliphs' index (direct push, 2026-12-20)

**What it is.** A list of what each of Abu Bakr, ʿUmar, ʿUthman and ʿAli narrates or says in the hadith layer, by topic,
so that the caliphs' seats of the Jalasa can be heard on a case. Built by `pipeline/index/caliphs.py --build` into
`apparatus/caliphs/caliph_index.tsv.gz` (one row per record and topic); counts in `reports/index/caliph_summary.tsv`.
Rebuild it after any change to the hadith layer.

**Coverage.** 4,203 records: Abu Bakr 249, ʿUmar 1,164, ʿUthman 271, ʿAli 2,519. Of these, 3,887 are records whose
narrator is the caliph (the layer's `caliph` field) and 316 were found at the tail of the chain, where the layer records
a Follower as narrator ("Suwayd ibn Ghafala said: ʿAli said ...").

**Use.**
```
python3 pipeline/index/caliphs.py --repo . --caliph ali --topic khawarij
python3 pipeline/index/caliphs.py --repo . --topic amana --count
python3 pipeline/index/caliphs.py --repo . --caliph umar --phrase "الأمانة" --limit 5
python3 pipeline/index/caliphs.py --repo . --topics
```
Topics: `catalogs/caliph_topics.tsv` (29 topics for the caliphs' seats) plus the concepts of `catalogs/concepts.tsv`.
Add a topic by adding a row, then rebuild.

**Cautions.**
- It gathers evidence and does not grade. Read the record and run the saying through `authenticate.py`.
- **Whose words?** Most rows are the Prophet's words as the caliph narrates them; some are the caliph's own words or
  acts. `speaks` (prophet / own?) only says whether the text names the Prophet. Read the record.
- **The caliphs' own rulings are mostly elsewhere:** the two Musannafs, al-Bayhaqi's Sunan and the other works of the
  Companions canon (`docs/companions/README.md`), and Shah Wali Allah's Izalat al-khafaʾ. These are not indexed by
  caliph yet (do list 87).
- `via = isnad_tail` rows come from a pattern match on the end of the chain: check who speaks.
- `check_name = 1`: a bare "Abu Bakr" in a book by a compiler of that name (Ibn Khuzayma, al-Bazzar, al-Bayhaqi).
- Topics are word matches, not sense-filtered. The snippet is normalised text: quote from the record.
- Not checked by a sample: the precision of the topic matches and of the tail-of-chain rows (16 tail rows were
  looked at; one was wrong).

**First use (2026-12-20).** ʿAli on the Khawarij (29 records) and ʿUmar and ʿAli on the trust (7 records) were added to
the Najd and Amana cases: `sijill/entries/2026-12-20-caliphs-and-masters-followup.jsonl`.
