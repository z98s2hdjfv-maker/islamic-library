# Dossier: Shah Wali Allah al-Dihlawi (d. 1176/1762)

> **A map, not an answer.** This dossier says where the library's evidence is. Before answering a study question,
> query the repo itself (see `START_HERE.md`), open the cited records, and check each work's source_type.

*Hanafi by affiliation, a hadith scholar trained in Mecca and Medina (1730-1732) under Abu Tahir al-Kurani, a
Naqshbandi master, and the great reconciler of his age: of the madhhabs with one another and with the hadith, of
Ibn ʿArabi's waḥdat al-wujūd with Sirhindi's waḥdat al-shuhūd, and of reason with revelation.*
Repo state: v56. Works: docs/canons/README.md, section dihlawi.

## 1. Start here
```
python3 pipeline/search/textsearch.py "عالم المثال" "وحدة الوجود" "وحدة الشهود" --folder dihlawi --count
python3 pipeline/search/search.py --author dihlawi --root خلف
```

## 2. Where each question is
| Question | Where (record id) | Note |
|---|---|---|
| The imaginal world (ʿālam al-mithāl) | Hujjat: `urn:openiti:1176ShahWaliAllahDihlawi.HujjatAllahBaligha.Shamela0000773-ara1:p00028` (1:43, "Bab dhikr alam al-mithal") and p00086 (1:50); also Budur (11 passages), Lamahat (4) | the frame for the Miʿraj, visions and the Throne cases. Budur leaf 13 is the EDITOR's introduction (his term vs Plato's forms), not his text |
| Why the jurists disagree | Insaf: p00009 (Companions and Successors, p.15), p00101 (the schools, p.34), p00164 (hadith people vs opinion, p.46), p00252, p00339 (before and after the 4th century) | `urn:openiti:1176ShahWaliAllahDihlawi.InsafFiBayan.Shamela0000422-ara1:` + id. The structure-of-disagreement material for the juristic layer (DO LIST G) |
| Holding to the four schools | Iqd: p00034 (p.12), p00037 (p.13, "the chapter on holding to these four schools") | `…CiqdJayyid.Shamela0006357-ara1:` |
| Raising the hands (the podcast's story) | Hujjat p01509 (1:238: how such disagreements should be settled), p02280 (2:12); Musawwa (5), Sharh tarajim (6) | his method in practice |
| Waḥdat al-wujūd and al-shuhūd | Lamahat leaves 7-8 (`urn:lib:dihlawi.1176ShahWaliAllahDihlawi.Lamahat:v01.0007`, `.0008`): the two as stations of the seeker (al-shuhūd the higher); in his second sense al-shuhūd is held by Ibn ʿArabi and his followers too, so setting it against him is a mistake ("sahw"); he took the term from followers of Shaykh Adam al-Banuri; Khayr p00116, p00163 (1:31, 1:37) | Lamahat OCR has Urdu letter forms |
| Ibn Taymiyya defended | Dhabb (38 passages); leaf 40 on wujūd and shuhūd | the leaves mix al-Dhayb's study with the letter: check which voice speaks |
| The awtād and the hidden order | Lamahat leaf 81 (the four awtād) | beside the wilaya canon |
| The caliphate of the four | Izalat: v01.0014 (what "al-khilafa al-khassa" means), v01.0084 (the plan of the proofs); 112 passages on the special caliphate | Arabic TRANSLATION: quote as such. For the Jalasa's caliph seats (DO LIST 16) |
| Abrogation reduced to five verses | Fawz p00521 (p.93) | Arabic translation of the Persian |
| His chains, Abu Tahir al-Kurani | Irshad; Rasa'il al-thalath (6 passages) | al-Fadl al-mubin gives chained hadith by madhhab (e.g. leaf 60, the Hanbali chain) |
| Visions of the Prophet ﷺ | al-Durr al-thamin, in the Rasa'il al-thalath | his main book of visions, Fuyud al-Haramayn, is NOT in yet (scan only) |

## 3. Cautions
- **Kashf is not law.** He keeps his visions in separate books (Fuyud, al-Durr al-thamin) apart from his legal
  works. Ibn ʿArabi accepts kashf as a way to confirm a hadith; record the difference, do not merge them.
- **Translations and editors.** al-Fawz and Izalat are translations. Budur, the Rasa'il, Dhabb and Sharh tarajim
  carry modern editors' words on the same pages.
- **Missing:** Fuyud al-Haramayn, al-Tafhimat, Sataat, Hamaat, Altaf al-quds, al-Intibah (see the canons README).
