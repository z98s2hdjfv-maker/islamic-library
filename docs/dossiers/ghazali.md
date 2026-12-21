# Dossier: Abu Hamid al-Ghazali (d. 505/1111)

> **A map, not an answer.** This dossier says where the library's evidence is. Before answering a study question,
> query the repo itself (see `START_HERE.md`), open the cited records, and check each work's attribution.

*Shafiʿi jurist, Ashʿari theologian and Sufi; the fourth master of the Jalasa. His seat speaks most fully in the Ihyaʾ.*
Repo state: v56. Related: `docs/dossiers/heart.md` (the heart case), `asma.md` (al-Maqsad al-asna), `nur.md` (Mishkat al-anwar).

## 1. Start here
```
python3 pipeline/search/textsearch.py "عجائب القلب" "علم المكاشفة" --folder ghazali --count
python3 pipeline/search/textsearch.py "الأمانة" --folder ghazali,openiti --work ihya,Ihya --limit 3 --context 120
python3 pipeline/index/lookup.py --repo . --concept qalb --work ghazali
```
His works sit in two places. `corpus/ghazali/` holds the working copies (ids `urn:shamela:ghazali.<work>:rNNNNN`);
`corpus/openiti/0505Ghazali/` holds 29 works from OpenITI, most in two or three witnesses (ids `urn:openiti:0505Ghazali.<Work>.<version>:pNNNNN`). Cite one witness and name it.

## 2. What the library holds
| Work | Where | Note |
|---|---|---|
| Ihyaʾ ʿulum al-din, with al-ʿIraqi's takhrij | `ghazali.ihya_with_iraqi` (3,326 records); also two OpenITI witnesses | the main text. **Al-ʿIraqi's grading of each hadith runs inside the same record**: say whose words you quote |
| Kimiya-yi saʿadat (Persian) | `ghazali.kimiya.k` (3,355 records, Ganjoor); an Arabic version in OpenITI | his own Persian recasting of the Ihyaʾ: search it in Persian |
| al-Arbaʿin fi usul al-din | `ghazali.arbain` | short summa |
| al-Munqidh min al-dalal | OpenITI, three witnesses | his own account of the philosophers, the Taʿlimiyya and the Sufis |
| Tahafut al-falasifa | OpenITI; also `nur.0505Ghazali.Tahafut` | against the philosophers |
| Mishkat al-anwar | OpenITI; also `nur.0505Ghazali.MishkatAnwar` | the light verse and the veils |
| al-Maqsad al-asna | `asma.0505Ghazali.MaqsadAsna`; OpenITI | the Names: see `asma.md` |
| al-Mustasfa, al-Mankhul, Shifaʾ al-ghalil, al-Wasit | OpenITI | legal theory and Shafiʿi law (for the juristic layer) |
| al-Iqtisad fi al-iʿtiqad, Qawaʿid al-ʿaqaʾid | OpenITI | creed |
| Fadaʾih al-Batiniyya | OpenITI | against the Ismaʿilis |
| Jawahir al-Qurʾan, Mizan al-ʿamal, Miʿyar al-ʿilm, Mihakk al-nazar, Maqasid al-falasifa, Bidayat al-hidaya, al-Tibr al-masbuk, Majmuʿat rasaʾil | OpenITI | |
| al-Durra al-fakhira | `afterlife.0505Ghazali.DurraFakhira` | OCR, uncorrected |
| **Mukashafat al-qulub** | `ghazali.mukashafa` | **spurious** (works_index: spurious_attested): never quote it as his |
| Minhaj al-ʿabidin, Sirr al-ʿalamin, Maʿarij al-quds, al-Radd al-jamil | OpenITI | his authorship of each has been questioned: state that when quoting (Claude's note from general knowledge; the works index has no flag for them) |

## 3. Where each question is
| Question | Where (record id) | Note |
|---|---|---|
| The two knowledges: of practice (muʿamala) and of unveiling (mukashafa) | Ihyaʾ `r00008` (part 1 p. 8); 22 and 37 passages for the two terms | the frame of the whole book |
| The heart, its wonders and what veils it | Ihyaʾ, Kitab sharh ʿajaʾib al-qalb, from `r01469` (3:469) | the mirror of the heart: see `heart.md` and the heart case in the sijill |
| **The trust (33:72)** | Ihyaʾ `r01493` (3:493, in the wonders of the heart): "that trust is knowledge of God and tawhid; the heart of every human being is prepared to bear it"; `r01636` (4:136, in breaking the two appetites): al-Hasan al-Basri's telling of the offer | sijill `position:am-ghazali-trust-is-knowledge-of-god` |
| This world blamed | Ihyaʾ, Kitab dhamm al-dunya, from `r01852` (4:352); love of wealth from `r01921` (4:421) | for "living in the Dunya" questions |
| Any other book of the Ihyaʾ | the chapter map below | |
| Mathematics is demonstrative, metaphysics conjectural | Munqidh `urn:openiti:0505Ghazali.Munqidh.Shamela0009246-ara1:p00106` (p. 139) | his view of the sciences (heart case, open question) |
| The philosophers; the Taʿlimiyya; the Sufis' way; prophecy and karamat | Munqidh `p00040` (p. 117); `p00159` (p. 158); `p00280` (p. 194); `p00222` (p. 179) | same witness |
| Cause and effect are not necessarily joined | Tahafut `urn:openiti:0505Ghazali.Tahafut.Shamela0011055-ara1:p01206` (p. 237) | |
| The three questions on which he declares the philosophers unbelievers | Tahafut `p01714` (p. 307); bodily resurrection `p01613` (p. 294) | |
| The light verse; the seventy veils | Mishkat `urn:openiti:0505Ghazali.MishkatAnwar.Shamela0012421-ara1:p00122` (p. 18); `p00146` (p. 22) | with `nur.md` |
| The imamate | Iqtisad `urn:openiti:0505Ghazali.Iqtisad.Shamela0009217-ara1:p00021` (p. 11) | |

### The forty books of the Ihyaʾ: where each starts
Ids are `urn:shamela:ghazali.ihya_with_iraqi:` + id; (part:page) of this edition. Found from his own opening line for each book
("... and it is the Nth book of the quarter of ..."). Three books were not found by that line (commanding right and
forbidding wrong; earning a living; fear and hope): find them with `textsearch.py`.

| Quarter | Books |
|---|---|
| Acts of worship | knowledge `r00009` (1:9) · foundations of the creed `r00172` (1:172) · purity `r00242` (1:242) · prayer `r00282` (1:282) · zakat `r00405` (1:405) · fasting `r00447` (1:447) · pilgrimage `r00463` (1:463) · reciting the Qur'an `r00527` (2:27) · remembrance and supplication `r00570` (2:70) |
| Customs | eating `r00710` (2:210) · marriage `r00746` (2:246) · the lawful and the unlawful `r00898` (2:398) · companionship `r01025` (3:25) · seclusion `r01152` (3:152) · travel `r01194` (3:194) · listening and ecstasy `r01235` (3:235) · living and the Prophet's character `r01398` (3:398) |
| Things that destroy | wonders of the heart `r01469` (3:469) · training the soul `r01560` (4:60) · breaking the two appetites `r01620` (4:120) · harms of the tongue `r01673` (4:173) · anger, rancour and envy `r01781` (4:281) · this world blamed `r01852` (4:352) · miserliness and love of wealth `r01921` (4:421) · rank and showing off `r02001` (5:1) · pride and conceit `r02117` (5:117) · self-delusion `r02200` (5:200) |
| Things that save | repentance `r02268` (5:268) · patience and thanks `r02382` (5:382) · poverty and renunciation `r02628` (6:128) · tawhid and trust in God `r02731` (6:231) · love, longing, intimacy and contentment `r02827` (6:327) · intention, sincerity and truthfulness `r02962` (6:462) · watchfulness and self-reckoning `r03030` (7:30) · reflection `r03086` (7:86) · death and what follows `r03132` (7:132) |

## 4. Cautions
- **Hadith in the Ihyaʾ.** He quotes many weak reports. Al-ʿIraqi's verdict follows each one in this edition: quote it,
  and run the saying through `authenticate.py` before a council voice relies on it.
- **Attribution.** Mukashafat al-qulub is not his. Four more works are disputed (table above).
- **Page numbers.** `ihya_with_iraqi` gives the Shamela part and page of this edition, not the common Cairo printing.
- **Pages in OpenITI records** start on `page_before + 1` (START_HERE, section 4).
