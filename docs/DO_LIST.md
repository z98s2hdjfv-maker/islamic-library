# Do list: what the next patch should fix

Running list of everything the live cases and audits find. Add to it after every case. When it is large enough,
Housam asks for a patch (the next one is v57).

**Master copy:** `docs/DO_LIST.md` in the repo (since 2026-12-20). The Project doc "DO LIST.md" is a mirror: Claude edits
the repo file, pushes it, then uploads the same file to the Project in the same turn. Edit the repo copy, not the mirror.

Last updated: 2026-12-21. **Repo at v56** (applied 2026-12-19, workflow run 50516471008) plus direct pushes of 2026-12-19 to 2026-12-21: three ledger studies in the sijill and START_HERE 4d; this list and the ledger moved into the repo; the four caliphs' index (hadith layer, then the athar works and Izalat al-khafa); dossiers for al-Ghazali and Ibn ʿArabi; and two follow-up studies that brought the caliphs and the masters into the Najd and Amana cases. Sijill 733 entries; 11 dossiers in the repo. Stress test last reported at v55: 84 of 84 must, 0 of 15 goals, in 167 seconds; **not run since** (next step, at Housam's word). 57 open items.

How updates reach the repo now (since 2026-12-19)
- Claude has write access through the Claude GitHub App and can start the workflow. Small changes (sijill entries, docs) are pushed directly; Housam reviews or asks Claude to merge.
- A patch zip: Housam attaches it in the chat (or Claude builds it); Claude checks the checksums, pushes it to the repo root and starts "Library update and search index", after asking. The workflow starts only by hand; a merge does not start it.
- Findings of studies go first into the Jalasa ledger (`docs/jalasa/LEDGER.md`, mirrored in the Project as `claude/JALASA LEDGER.md`), then into the sijill.

How to use this list
- Each item says where it came from and which stress-test goal it would meet (docs/jalasa/STRESS_TEST.md).
- When a patch does an item, move it to "Done" with the version. When a goal starts passing, change it to `must`.
- New findings go under "Open" with the next free number. Never renumber.

## Open

### A. Hadith layer
| # | Item | From | Goal |
|---|---|---|---|
| 2 | Match a long hadith by a short part of it. The Kursi-and-ring hadith is in Ibn Hibban's Sahih but was found only through al-Haythami's Mawarid | seven heavens case | B17 |
| 3 | A popular wording should lead to Muslim's version (الإسلام يجب ما قبله; إنما الأعمال بالنيات) | stress test v50 | B9, B12 |
| 6 | More classical grades and narrator links (70.0% of hadith ungraded; 44.9% of names linked) | audit gaps 1 and 4 | K7, K8 |
| 34 | Mark divine sayings (hadith qudsi) in the hadith layer, so every saying in which Allah speaks can be listed and counted | divine sayings case | new |
| 59 | Rebuild the critics' and modern grade tables, the parallels and the chains for the 131 hadith added to al-Tirmidhi's layer in v53 (they show only his own grade) | v53 | K7 |
| 64 | 18 printed (Shakir) numbers of al-Tirmidhi still have no hadith in his layer (3,938 of 3,956 are covered): find what the JK text does with them | v53 | new |

### B. Tools
| # | Item | From | Goal |
|---|---|---|---|
| 8 | Whole-corpus search of many phrases is too slow: 18 phrases took nine and a half minutes | seven heavens case | new |
| 9 | Authenticate under one second per saying | stress test v50 | J3 |
| 10 | Trace a master's saying to who said it inside authenticate.py (al-Shadhili's saying was found only by a phrase search) | heart case; seven heavens case | B11 |
| 11 | A route from an English or paraphrased report to candidate Arabic wordings, so reports given without Arabic can be tested | seven heavens case; divine sayings case (all 40 wordings came from Claude's memory); Jilani case (every story wording came from Claude's memory); Najd case (the "two signs" and Yamama sayings were given in English only) | new |
| 81 | Check that textnorm.py folds the Urdu letter forms found in Arabic texts printed in Urdu-style naskh (ی ہ ھ ک ۃ ٹ), so al-Lamahat and similar Indian printings are found by Arabic searches | v56 build | new |

### C. Indexes and dossiers
| # | Item | From | Goal |
|---|---|---|---|
| 15 | Superseded by items 50 to 52 (Rumi's voice). Kept for its goal number | stress test v50 | C7 |
| 88 | The caliphs' index, what is left after 2026-12-21: measure its precision on a sample (topic matches, tail-of-chain rows, athar name patterns); keep out other bearers of the four names (ʿUmar ibn ʿAbd al-ʿAziz and the like); parse the chain of an athar so a report is tied to the caliph; add Ibn ʿAbd al-Barr's Istidhkar, Ibn Saʿd's Tabaqat and the histories; add stress-test rows for `caliphs.py`; find al-Jilani's chapter on the sects in al-Ghunya (not found by 'al-Khawarij') | caliphs' index (2026-12-21) | D8 |

### C2. Rumi's voice (Housam, 2026-10-03: "troubled by the silence of Rumi… make sure his work and knowledge is properly represented, even if we need his work in English")
Finding behind these items: Rumi is in the library (Mathnawi 25,637 couplets with Nicholson numbering, Divan-i Shams, Fihi ma fihi, Majalis-i sabʿa), but searches are made in Arabic and he writes in Persian with his own vocabulary. In the ether case he was reported silent on the Malakut; a Persian search then found him at Mathnawi 4:3692-3693 ("the world of creation has directions; the world of the Command has none") and "la-makan" 92 times.
| # | Item | Goal |
|---|---|---|
| 53 | Dropped by Housam, 2026-10-03: no separate English layer. Claude reads the Persian and translates each passage it quotes, marking the translation as its own | - |
| 58 | Add a classical commentary on the Mathnawi so Rumi's stories are read through the tradition and not only through Claude (first candidate: the Arabic al-Manhaj al-qawi of Yusuf ibn Ahmad al-Mawlawi; check for a free typed text). Put it in corpus/mathnawi_sharh | L7 |
| 60 | Story maps for Books 2 to 6 of the Mathnawi, as for Book 1 (the headings are in; grouping them into stories is reading) | L6 |
| 61 | Fill the `frame` and `speaker` fields of the Mathnawi records for each story as it is read (the grocer and the parrot first) | new |
| 77 | Record in the sijill (confirmations file) that Housam confirmed, on 2026-10-04, the two phrases noted in the parrot readings: 'body and soul are aligned and no longer in constant quarrel' (section 11) and 'the true choice becomes clear with patience' (316). The two readings in v55 still say 'not confirmed' | new |
| 63 | Sample the precision of Rumi's Persian matches in the concept index: common words (فنا، قضا، عرش، اختیار) include everyday uses and are not sense-filtered | new |
| 86 | A stress-test row that checks a translation of Mathnawi 2:1950 keeps the Kaaba (the rest of item 83, whose rule is done) | new |

### D. Works to add
| # | Item | From |
|---|---|---|
| 18 | A classical takhrij that grades the Kursi-and-ring hadith of Abu Dharr | seven heavens case |
| 19 | Still without a free witness: Shams's Maqalat, al-Tirmidhi's Masʾala fi wasf al-mufarradin, a typeset al-Qaysari Fusus commentary. For Rumi's circle also still missing: his Maktubat (letters) and Aflaki's Manaqib (needed for "Rumi was a Hanafi jurist", Rumi case) | earlier audits; Rumi case |
| 36 | Ibn ʿArabi's Mishkat al-anwar fi ma ruwiya ʿan Allah min al-akhbar (the 101 divine sayings, with his chains) | divine sayings case |
| 37 | A classical definition of the divine saying, for example al-Jurjani's Taʿrifat, and a commentary on the forty qudsi collections | divine sayings case |
| 44 | Said Nursi's works (Isharat al-iʿjaz, the Flashes, the Words, and Sikke-i Tasdik-i Gaybi) in the modern layer, clearly labelled modern. Three cases rest on him and he cannot be checked | seven heavens case; ether case; Jilani case |
| 66 | Ibn Rajab's Dhayl Tabaqat al-Hanabila: the critical Hanbali biography of al-Jilani and its verdict on al-Shattanawfi's Bahja | Jilani case |
| 67 | Ahmad Sirhindi's (Imam Rabbani) Maktubat, for the saying that all blessings to later saints pass through al-Jilani; later layer, labelled as such. Also needed beside Shah Wali Allah's Lamahat on wahdat al-wujud and al-shuhud | Jilani case; Dihlawi |
| 68 | Gumushhanevi's Majmuʿat al-ahzab (the page the script cites for the 'sign' of Nursi) and a Qadiri collection of litanies, to place Hizb al-Nasr; late layer, labelled as such | Jilani case |
| 79 | Shah Wali Allah: transcribe the works whose archive.org scans exist but whose OCR is unusable (old Indian lithographs), Claude reading the page images: first Fuyud al-Haramayn (AAlexandrina-104733, 112 pages), then al-Tafhimat al-ilahiyya, Sataʿat, al-Qawl al-jamil, al-ʿAqida al-hasana, Altaf al-quds, Anfas al-ʿarifin. Full list in docs/canons/README.md (dihlawi) | Dihlawi podcast (2026-11-11) |
| 80 | Shah Wali Allah: not found anywhere free: Hamaʿat, al-Intibah fi salasil awliyaʾ Allah (only in Urdu), Kashf al-ghayn, al-Juzʾ al-latif, al-Zahrawayn, Ithaf al-nabih; and the Persian originals of al-Fawz al-kabir and Izalat al-khafa as typed text (v56 has them only in Arabic translation) | Dihlawi podcast |
| 84 | The classical geographers, to check where Yamama and Najd lie: Yaqut's Muʿjam al-buldan, al-Hamdani's Sifat Jazirat al-ʿArab, al-Bakri's Muʿjam ma istaʿjam (check first whether any is already in the library) | Najd case |

### E. Sijill
| # | Item | From |
|---|---|---|
| 21 | Compare the heart-lecture verdicts (a fresh run in v52) with the ones approved in the earlier chat; supersede where they differ | heart case |

### F. Studies still to run (open questions from the cases)
| # | Item | From |
|---|---|---|
| 22 | How the commentators reconcile the Sidra in the sixth heaven (Ibn Masʿud) with the seventh (Anas): al-Nawawi, Ibn Hajar | seven heavens case |
| 23 | Qadi ʿIyad's full list of who held the night journey to be in spirit (al-Shifaʾ 1:362-365) | seven heavens case |
| 24 | Ibn ʿArabi's own ascent narrative in the Futuhat | seven heavens case |
| 25 | Check the seven-heavens lecture's quotations from Ibn Kathir, al-Qurtubi and al-Nawawi on the Sidra | seven heavens case |
| 26 | The standing of Ibn Masʿud's saying that sin makes one forget knowledge | heart case |
| 27 | The classical grade of Anas's report of ʿUmar's conversion, beside Ibn Ishaq's account | heart case |
| 28 | Read Ibn ʿArabi's full passages on infant faith (fitra case) | fitra case |
| 39 | Al-Dhahabi's verdict on al-Hakim no. 8718 (two men kneeling before the Lord of Might) | divine sayings case |
| 40 | How the commentators read "I am as My servant thinks of Me", beside Rumi's and Ibn ʿArabi's reading | divine sayings case |
| 41 | The remaining 61 sayings of the Mishkat (the lecture covered only the first forty) | divine sayings case |
| 46 | What the library's seven works say of Hermes and Idris (al-Tabari's Tarikh, al-Alusi, al-Suhrawardi, the Ikhwan, al-Qaysari, al-Fanari, al-Dhahabi) | ether case |
| 47 | Al-Tabari's readings of "He taught Adam the names" (Tafsir 1:489-511) | ether case |
| 48 | Read the critics' passages on the Pen hadith. Partly answered in v53: al-Tirmidhi's own grade is now found (printed 3319: fair and strange; 2155: strange) | ether case |
| 49 | The first created thing: set the Companions' report of the water (al-Tabari 1:461) beside the Pen, the Throne and Ibn ʿArabi's dust, and what the commentators do with the conflict | ether case |
| 78 | Nearness and union: what the seats say of 'one with the Creator' and 'the face who is the face' (Housam's wordings in the parrot reading): Ibn Taymiyya, al-Jilani, Ibn ʿArabi, Rumi; and the two readings of Mathnawi 1:314 | parrot reading |
| 69 | Who "the one with knowledge of the Book" is (27:40): read al-Tabari, Ibn Abi Hatim and the later commentators (305 passages in 44 works) | Jilani case |
| 70 | Read the stories in al-Shattanawfi's Bahja itself (OCR, best reading), with their chains, beside al-Tadifi's Qalaʾid; note where the video differs from both | Jilani case |
| 71 | Karamat in the seats not yet searched: Rumi (Persian: کرامت، کرامات), Ibn ʿArabi (Futuhat chapters on karamat), al-Qushayri's Risala, and the creed works (al-Tahawi, Ibn Taymiyya's Wasitiyya and Furqan) | Jilani case |
| 72 | Calling on a saint after his death ("Ya Shaykh, help me"): set out the disagreement with each voice's words; al-Jilani's own "you ask Him and ask no one else" (Futuh al-ghayb) beside Ibn Taymiyya and the defenders | Jilani case |
| 73 | The seven stages of the soul: where the scheme first appears, and whether any secure work of al-Jilani has it (found only in Sirr al-asrar, doubtful) | Jilani case |
| 74 | Whether a prophet's miracle (raising the dead) can appear as a saint's karama: al-Qushayri and the creed commentaries | Jilani case |
| 82 | Kashf as evidence: Shah Wali Allah keeps his visions in separate books, apart from law; Ibn ʿArabi accepts kashf to confirm a hadith; al-Ghazali and the jurists. Set out each voice's words (open question from the Dihlawi podcast) | Dihlawi podcast |

### G. Juristic layer (larger; not for a small patch)
| # | Item | From | Goal |
|---|---|---|---|
| 29 | An index of legal questions across the four schools, so a disagreement shows every school's position (Shah Wali Allah's Insaf, ʿIqd al-jid and Musawwa, in v56, give the causes of disagreement and a school-by-school layout to build on) | stress test v50 | E3, E4 |
| 30 | A `ruling` type in the sijill, with evidence, consensus claimed and disagreement | audit gap 8 | H6 |

### H. Review
| # | Item |
|---|---|
| 31 | A scholar's review of the verdicts and positions in the sijill; all entries are drafts (733 entries) |
| 32 | Re-sample the rule-made class labels on critics' verdicts (not checked since v48) |
| 33 | Re-measure duplicate works (24 at v48) |

## Suggested contents of v57
Items 59, 2, 60, 61, 81, 86, 88, and 58 if a free text of a commentary is found. Then a second story of the Mathnawi (goal L8), and the studies in section F (72, 78 and 82 first). Item 79 (transcribing Fuyud al-Haramayn) can run in a study chat at any time.

## Done
| Version | What |
|---|---|
| v51 | Seven heavens case recorded in the sijill (134 entries); H4 and H5 became must |
| v52 | Heart lecture recorded in the sijill (80 entries) |
| v53 | Item 1: al-Tirmidhi's layer completed: 131 missed hadith added (3,843 to 3,974), no id changed |
| v53 | Item 4: cite.py resolves hadith-layer ids (and Mathnawi couplets) |
| v53 | Item 5: authenticate.py flags a saying with no classical verdict in the library |
| v53 | Item 7: authenticate.py --brief |
| v53 | Item 12: concept qalb (the heart, by phrases) |
| v53 | Item 13: concepts miraj, sidra, kursi, arsh, sab_samawat |
| v53 | Item 20: Dr. Umar confirmed as speaker of the heart lecture (position:housam-confirms-heart-speaker) |
| v53 | Item 35: cite.py --many: several ids in one call, under a second |
| v53 | Item 38: forty divine sayings case recorded (133 entries) |
| v53 | Item 42: authenticate.py checks the sijill first and shows the earlier standing |
| v53 | Item 43: concepts malakut and awwal_makhluq; dossier first_created.md |
| v53 | Item 45: ether and Malakut case recorded (99 entries) |
| v53 | Item 50: term bridge catalogs/term_bridge.tsv, used by textsearch.py and the concept index |
| v53 | Item 51: Rumi's works in the concept index (rebuilt in full, 76,664 rows) |
| v53 | Item 52: Rumi dossier docs/dossiers/rumi.md |
| v53 | Item 54: START_HERE.md section 4b: never record a master as silent before searching his own language |
| v54 | Item 55: Rumi's headings for all 972 sections (apparatus/mathnawi/sections.tsv); story map of Book 1; story.py |
| v54 | Item 56: START_HERE.md section 4c and the sijill: voice in the text and layer of each reading |
| v54 | Item 57: sijill types passage and reading, layers registry, view readings.md; the grocer and the parrot sections 1 to 8 recorded (11 passages, 33 readings) |
| v55 | Item 62: the grocer and the parrot read to its end (sections 9 to 12: 4 passages, 13 readings; 46 readings in all) |
| v55 | Item 65: the al-Jilani karamat case recorded (41 entries); case record in docs/jalasa/cases |
| v55 | Item 14, in part: the al-Jilani dossier docs/dossiers/jilani.md |
| v55 | Item 75: textsearch.py --work takes several names |
| v55 | Item 76: stress test rows C22 to C24, F6, L9; floors raised in H and L; the Ibn Jahdam caution is in the al-Jilani dossier |
| v55 | The whisperer (114:4) added to the term bridge: وسواس، وسوسه، خناس |
| direct push, 2026-12-19 (commit 055f447) | Item 83: START_HERE.md section 4d, quoting Rumi as the Muslim scholar he was (Persian only with couplet number; keep his Islamic terms; name the verse or hadith). Its stress-test row is now item 86 |
| direct push, 2026-12-19 (commits 055f447, c116aeb) | Three studies from the Jalasa ledger recorded in the sijill as drafts: Amana beyond the Dunya (18 entries), the Najd hadith and the Khawarij (53), Rumi and the popular English versions (20); sijill views regenerated |
| v56 (built 2026-11-11, applied 2026-12-19, commit 69edf57) | The Shah Wali Allah al-Dihlawi canon: 14 works, 13,610 records in corpus/dihlawi (6 from OpenITI, 8 archive.org OCR), collation for the Rasaʾil al-thalath, dossier docs/dossiers/dihlawi.md (also in the Project as claude/dossier_dihlawi.md), ingest_canon.py pins forced OpenITI versions without a metadata file. Workflow run 50516471008: apply, search index and release asset all succeeded |
| direct push, 2026-12-20 | The do list and the Jalasa ledger moved into the repo (docs/DO_LIST.md, docs/jalasa/LEDGER.md); the Project docs are mirrors |
| direct push, 2026-12-20 (evening) | Item 16: the four caliphs' index (pipeline/index/caliphs.py, apparatus/caliphs/, catalogs/caliph_topics.tsv, docs/index/CALIPHS.md): 4,203 records of the four caliphs in the hadith layer, by topic. Its extension to the athar works is item 87 |
| direct push, 2026-12-20 (evening) | Item 14: dossiers for al-Ghazali (docs/dossiers/ghazali.md, with a map of the forty books of the Ihya) and Ibn ʿArabi (docs/dossiers/ibn_arabi.md); both mirrored in the Project |
| direct push, 2026-12-20 (evening) | Item 17 withdrawn: al-Munqidh min al-dalal and Tahafut al-falasifa were already in the library (corpus/openiti/0505Ghazali, three witnesses and one; the Tahafut also in corpus/nur). Located in the al-Ghazali dossier |
| direct push, 2026-12-20 (evening) | Item 85, in part: al-Khattabi's gloss of qarn as a generation confirmed at Fath al-Bari 13:47 and the verdict on the two horns corrected (superseding entry); ʿAli heard on the Khawarij; al-Ghazali, Ibn ʿArabi, ʿUmar and ʿAli heard on the trust (sijill/entries/2026-12-20-caliphs-and-masters-followup.jsonl, 11 entries) |
| direct push, 2026-12-21 | Item 87: the caliphs' index extended to the athar works (4,591 paragraphs) and Izalat al-khafa (587 passages), in three layers kept apart, with a cue for the caliph's own words (`--own`, `--layer`). What is left is item 88 |
| direct push, 2026-12-21 | Item 85 closed: Housam says Dr. Umar did not give the Najd lecture (speaker unidentified); al-Nawawi on the two horns; ʿAli's own words on the Khawarij; Rumi and Ibn ʿArabi on the Khawarij; Ibn ʿArabi's Futuhat passages on the trust; Abu Bakr on the trust; the critics on "the Dunya is the farm of the Hereafter" (sijill/entries/2026-12-21-every-seat-heard.jsonl, 14 entries). The geography of Yamama and Najd stays open as item 84 |
