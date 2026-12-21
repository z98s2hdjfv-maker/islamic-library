# Dossier: Muhyi al-Din Ibn ʿArabi (d. 638/1240)

> **A map, not an answer.** This dossier says where the library's evidence is. Before answering a study question,
> query the repo itself (see `START_HERE.md`), open the cited records, and check each work's attribution and OCR level.

*The most contested seat of the Jalasa. Quote him in his own words, with the edition, and keep later labels apart from his text.*
Repo state: v56. Related: `nur.md` (the Muhammadan Light and Reality), `wilaya.md` (the saints' hierarchy), `asma.md` (the Names),
`first_created.md`; in the Project, the dossier on ʿIsa and Maryam.

## 1. Start here
```
python3 pipeline/search/textsearch.py "الإنسان الكامل" "الأعيان الثابتة" "ختم الولاية" --folder ibnarabi --count
python3 pipeline/search/textsearch.py "عرضنا الأمانة" --folder ibnarabi --work futuhat.arabiyya --limit 3 --context 150
python3 pipeline/index/lookup.py --repo . --concept nur_muhammadi --work ibnarabi
```
Ids: `urn:shamela:ibnarabi.<work>:rNNNNN` (typed), `urn:lib:ibnarabi.<work>:NNNNN` (page images read as text).

## 2. What the library holds
| Work | Key (records) | Note |
|---|---|---|
| al-Futuhat al-Makkiyya, old Cairo print | `ibnarabi.futuhat.arabiyya` (2,585; typed, 4 parts) | the working text: cite part and page |
| al-Futuhat, ed. al-Mansub (from the Konya autograph) | `ibnarabi.futuhat.mansub_ocr` (8,242) | the better edition, but uncorrected OCR: use `--best-reading` and give the confidence level |
| Fusus al-hikam, ed. Nizam al-Din Ahmad | `ibnarabi.fusus.nizamaldin_textlayer` (520 leaves) and `…_ocr` | cite the leaf |
| Commentaries holding the Fusus text | `ibnarabi.jami_sharh_fusus`, `jami_naqd_nusus`, `parsa_sharh_fusus`; al-Qaysari and al-Qashani in `corpus/nur/` | a commentator's reading is his own layer |
| Rahma min al-Rahman | `ibnarabi.rahma` (2,422) | **a modern compilation** (Mahmud Ghurab) of his words, arranged by verse: use it to find what he says on a verse, then trace the passage in the Futuhat |
| ʿAnqaʾ mughrib; Inshaʾ al-dawaʾir, ʿUqlat al-mustawfiz, al-Tadbirat al-ilahiyya; al-Tanazzulat al-Mawsiliyya; al-Tajalliyat (with Ibn Sawdakin); Taj al-tarajim; Manzil al-manazil; al-Khalwa; al-Mubashshirat | `ibnarabi.*` | secure |
| Tarjuman al-ashwaq with his own commentary | `ibnarabi.0638IbnCarabi.TarjumanAshwaq` | OCR, uncorrected |
| Kashf al-maʿna (the Names) | `asma.0638IbnCarabi.KashfMacna` | OCR, uncorrected |
| Four collections of Rasaʾil | `ibnarabi.rasail.*` | **mixed**: some treatises are not his. Check each before quoting |
| Muhadarat al-abrar | `ibnarabi.muhadarat_abrar` | **doubtful** |
| "Tafsir Ibn ʿArabi" | `ibnarabi.tafsir_qashani` | **not his**: it is al-Qashani's Taʾwilat |
| Not in yet | Mishkat al-anwar (the 101 divine sayings; do list 36) | |

Do not confuse him with the Maliki judge Abu Bakr Ibn al-ʿArabi (d. 543), whose Ahkam al-Qurʾan is in `corpus/tafsir_ahkam/`.

## 3. Where each question is
All Futuhat ids below are `urn:shamela:ibnarabi.futuhat.arabiyya:` + id, old Cairo print.
| Question | Where | Note |
|---|---|---|
| The beginning of creation, the dust (habaʾ) and the Muhammadan Reality (ch. 6) | `r00119` to `r00121` (1:118-120); "al-habaʾ" 36 passages | his term for prime matter is habaʾ: search it, not hayula (START_HERE 4b). See `nur.md`, `first_created.md` |
| The Poles, the abdal and the questions of al-Hakim al-Tirmidhi (ch. 73) | from `r00765` (2:2) | see `wilaya.md` |
| The seal of sainthood | `r00152` (1:151), `r00186` (1:185), `r00245` (1:244), `r00772` (2:9), `r00812` (2:49), `r01540` (3:84); and ʿAnqaʾ mughrib | read all before stating his claim |
| The alchemy of happiness: the ascent of the follower and the philosopher (ch. 167) | from `r01033` (2:270) | |
| His own ascent (ch. 367) | from `r01798` (3:340) | seven heavens case, open question (do list 24) |
| The Names, one by one (ch. 558) | from `r02226` (4:196) | see `asma.md` |
| The perfect human being | 109 passages | |
| The fixed entities (aʿyan thabita) | 21 passages | |
| Imagination and the barzakh | "al-khayal" 208 passages | |
| **The trust (33:72)** | `r00157` (1:156), `r00840` (2:77), `r01376` (2:613), `r01393` (2:630), `r01458` (3:2), `r01791` (3:333), `r02167` (4:138), `r02214` (4:185); Rahma `urn:shamela:ibnarabi.rahma:r01634` | read on 2026-12-21: "what trust is greater than deputyship on behalf of the Real over His servants?" is at 4:185; the refusal of the heavens was knowledge, not ignorance (3:2, 2:630), and real speech (3:333, 2:77, 2:613). Sijill `position:am-ibn-arabi-trust-in-the-futuhat` |
| The Khawarij | `r00308` (1:307, a line of verse), `r01633` (3:175, the report of their heads) | read on 2026-12-21: sijill `position:nj-ibn-arabi-the-khawarij` |
| ʿIsa: the Fusus chapter | Fusus `urn:lib:ibnarabi.fusus.nizamaldin_textlayer:00313` | with the Project's ʿIsa and Maryam dossier |
| Musa and Pharaoh: the Fusus chapter | Fusus `…:00444`; "Firʿawn" 70 passages in the Futuhat | the faith of Pharaoh is his most attacked position: set the Futuhat beside the Fusus |
| The Muhammadan chapter of the Fusus | Fusus `…:00477` | |
| Unveiling (kashf) and the Law | "al-kashf" 524 passages, "al-shariʿa" 185 | he accepts kashf to confirm a hadith; Shah Wali Allah keeps visions apart from law (do list 82) |

## 4. Cautions
- **"Wahdat al-wujud" is not his phrase**: it does not occur in the Futuhat text here (0 passages). It is a later
  label. Say whose term it is when using it.
- **Keep the layers apart:** his own text; his commentators (al-Qunawi, al-Qashani, al-Qaysari, Jami); his critics
  (Ibn Taymiyya and others, in `corpus/kalam/` and `corpus/wilaya/`); modern compilations (Rahma).
- **Attribution:** the Rasaʾil are mixed, the Muhadarat doubtful, the "Tafsir" not his.
- **OCR:** al-Mansub's Futuhat, the Fusus OCR, the Tarjuman and Kashf al-maʿna are uncorrected: check
  `reports/collation/confidence.tsv.gz`.
- The chapter starts above were found by phrase and should be confirmed on the page before a long quotation.
