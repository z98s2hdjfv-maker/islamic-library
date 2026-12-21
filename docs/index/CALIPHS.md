# The four caliphs' index (direct pushes, 2026-12-20 and 2026-12-21)

**What it is.** A list of what each of Abu Bakr, ʿUmar, ʿUthman and ʿAli narrates, says or does, by topic, so that the
caliphs' seats of the Jalasa can be heard on a case. Built by `pipeline/index/caliphs.py --build` into
`apparatus/caliphs/caliph_index.tsv.gz` (one row per record and topic); counts in `reports/index/caliph_summary.tsv`.
Rebuild it after any change to the hadith layer or the athar works.

**Three layers, kept apart (`layer` column) and always shown in this order.**
| Layer | Source | Records | What a row is |
|---|---|---|---|
| `hadith` | the hadith layer, 21 collections | 4,204 (3,887 by the recorded narrator, 317 found at the tail of the chain) | mostly the Prophet's words as the caliph narrates them; graded where the layer has a grade |
| `athar` | `corpus/athar/`: the two Musannafs, al-Bayhaqi's Sunan, Abu ʿUbayd's Amwal, Abu Yusuf's Kharaj | 4,591 paragraphs | a paragraph in which the caliph is the subject of a verb ("ʿAli said", "ʿUmar wrote"): where his own words and rulings are. **No grades** |
| `izala` | Shah Wali Allah's Izalat al-khafaʾ (d. 1176), OCR | 587 passages | a late report about the caliphs. Cite it as such |

Per caliph: Abu Bakr 248 / 296 / 96; ʿUmar 1,165 / 2,055 / 390; ʿUthman 271 / 265 / 41; ʿAli 2,520 / 1,975 / 60.

**Use.**
```
python3 pipeline/index/caliphs.py --repo . --caliph ali --topic khawarij
python3 pipeline/index/caliphs.py --repo . --caliph abu-bakr --topic amana --own      # not the Prophet's words (a cue)
python3 pipeline/index/caliphs.py --repo . --caliph umar --phrase "بيت المال" --layer athar --limit 5
python3 pipeline/index/caliphs.py --repo . --topic khawarij --count
python3 pipeline/index/caliphs.py --repo . --topics
```
Topics: `catalogs/caliph_topics.tsv` (29 topics for the caliphs' seats) plus the concepts of `catalogs/concepts.tsv`.
Add a topic by adding a row, then rebuild. A phrase the topics miss (for example "قوم بغوا علينا") is found with
`textsearch.py --folder athar`.

**Cautions.**
- It gathers evidence and does not grade. Read the record; run a prophetic saying through `authenticate.py`.
- **Whose words?** `speaks` = prophet (the text names the Prophet), own (the caliph is the subject of a verb of saying,
  writing or ruling and the Prophet is not named), own? (neither), report (Izalat al-khafaʾ). A cue only.
- **athar rows are name patterns in running text.** The chain is not parsed and nothing is graded: check that the
  report reaches the caliph, and that it is he. Known false matches: ʿUmar ibn ʿAbd al-ʿAziz and other bearers of the
  four names when they are called by the bare name.
- `via = isnad_tail`: a pattern match on the end of a hadith's chain. `check_name = 1`: a bare "Abu Bakr" in a book
  by a compiler of that name.
- Topics are word matches, not sense-filtered ("amana" also catches aman, safe-conduct). The snippet is normalised
  text: quote from the record.
- Precision is not measured. Looked at by eye: 16 tail rows (one wrong) and 14 athar rows (all named the caliph).
- Not indexed: Ibn ʿAbd al-Barr's Istidhkar, Ibn Saʿd's Tabaqat and the histories, which also carry the caliphs' words.

**First uses.** 2026-12-20: ʿAli's narration on the Khawarij; ʿUmar and ʿAli narrating on the trust. 2026-12-21: ʿAli's
own words on the Khawarij ("a people who rebelled against us"), Abu Bakr's sermon on the trust. Sijill files
`2026-12-20-caliphs-and-masters-followup.jsonl` and `2026-12-21-every-seat-heard.jsonl`.
