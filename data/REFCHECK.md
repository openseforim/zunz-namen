# Reference check: Bible, Mishnah, Tosefta, Bavli, Yerushalmi

Date: 13-Dec-2026. Checked against the Sefaria texts in `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\`. Scripts and full results: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\zunz-namen\data\work\` (`results.jsonl`, one line per reference).

## Method

1. The German text (all 13 parts, text and footnotes) was cut into the reader's units; a parser took out every reference to the Bible, Apocrypha, New Testament, midrash, Mishnah, Tosefta, Bavli (tractate + folio) and Yerushalmi (chapter, halakhah), with the name it belongs to; each was corrected by hand (`curate.py`).
2. For each name I set the Hebrew/Aramaic spellings (Zunz's own Hebrew where he gives it), and searched the cited place in the vowel-free Sefaria text (prefix letters allowed; a second, loose pass ignores ו, י, א).
3. Tolerance: ±2 verses / mishnayot / halakhot, ±1 leaf (2 sides) in the Bavli; Tosefta by chapter, both editions; Yerushalmi folio references (Zunz's edition, not Venice or Vilna) by chapter only.
4. Not found at the place: the whole book or tractate was searched; every ELSEWHERE and NOT FOUND case, and the loose matches, were read by me in the text.
5. The English reference of each German reference was compared for book, chapter, verse and folio.

## Counts

References to a name (or, in 7 cases, to a topic such as names in bills of divorce) in the five corpora and in the books not on disk. Not counted: 11 medieval references inside the same strings (Rashi, Tosafot, Asheri, Mordekhai, *Yam shel Shelomo*) and 4 false hits of the parser.

| Corpus | FOUND | NEAR | ELSEWHERE | NOT FOUND | NOT CHECKABLE | Total |
|---|---|---|---|---|---|---|
| Bible | 85 | 1 | 1 | 0 | 0 | 87 |
| Mishnah | 37 | 1 | 1 | 1 | 4 | 44 |
| Tosefta | 9 | 0 | 1 | 0 | 1 | 11 |
| Bavli | 74 | 2 | 1 | 10 | 0 | 87 |
| Yerushalmi | 66 | 0 | 0 | 7 | 0 | 73 |
| Apocrypha | 0 | 0 | 0 | 0 | 15 | 15 |
| NT | 0 | 0 | 0 | 0 | 22 | 22 |
| Midrash | 0 | 0 | 0 | 0 | 50 | 50 |
| **All** | **271** | **4** | **4** | **18** | **92** | **389** |

Of the 297 references that could be checked, 271 (91%) are FOUND at the place and 4 NEAR it.

Loose matches (accepted after reading): the name stands at the place in another spelling, for example Antigonus = אנטיגנס (y. Ma'aserot 4:2), Scholasticus = איסכולסטיקא (y. Berakhot 4:2), Pyxis = פכסס (y. Nazir 7:1), Asteion = אסטיון (Bava Metsi'a 86b), Bunias = בוניוס (Eruvin 83a), Verus = ברייס (Bava Kamma 82a), Monobaz = מנבז (m. Yoma 3:10), Abutal = אביטול (Mo'ed Katan 18a), Buleutes = בלווטי (Arakhin 11a). Other forms found at the place: Gedidim = יהודה בן גדידיה, Poira = אלעזר בן פועירה (Kiddushin 66a); Autolaus: Vilna reads אבטולמוס (Bava Kamma 83a), not Zunz's אבטולס; Aegyptius = ניפטיים הגר (Yevamot 98a); שלציון = בשל ציון המלכה (Shabbat 16b).

NEAR (Sefaria's place): Makbanai, I Chronicles 12, 13 → 12:14 (מכבני); Chrysippides, Niddah f. 47 a → 46a (כרוספדאי); foreign name in the bill of divorce, Gittin 4, 3 → 4:2 (שמו ושמה); Isac, Bava Metzia f. 22 b → 21b (יצחק). 1 Chr 12:13 → 12:14 is likely a difference of verse count in that chapter.

## (a) English differs from German

No case found. Every Bible, Mishnah, Tosefta, Bavli and Yerushalmi reference of the German has the same book, chapter, verse or folio in the English (also the odd forms: "ib. 2. 59" = "ibid. 2. 59", "Gittin f. 11 a, b" = "fol. 11a, b"). One point of form only: part 2 writes tractate names in Sefaria's spelling (Chullin, Ketubot, Pesachim, Taanit, Peah, Chagigah) where `abbreviations.json` and the later parts have Ḥullin, Ketubbot, Pesaḥim, Ta'anit, Pe'ah, Ḥagigah.

## (b) ELSEWHERE

| Printed page | Name | Zunz's reference | Where the name stands (Sefaria) | Hebrew found | Judgement |
|---|---|---|---|---|---|
| 7 | Maon | 1 Chron. 2, 28 | I Chronicles 2:45 | מעון (בן שמי) | misprint likely (28 for 45); 2:28 has שמי, the father |
| 12 | Antigonus | Sabbat f. 103 b | Shabbat 150b | אלעזר בן אנטיגנוס | uncertain: the only Antigonus in Shabbat; 103b has none |
| 12 | Hyrkanus | Sota 5, 1 | Sotah 5:5 | יהושע בן הורקנוס | misprint likely (5, 1 for 5, 5); Sotah ch. 5 has five mishnayot |
| 26 | Beruria | Tosefta Kelim 11 | Kelim Bava Metzia 1:3 | וברוריא | other count: Zunz counts the Kelim chapters through; uncertain |

## (c) NOT FOUND

| Printed page | Name | Zunz's reference | Spellings tried | Note |
|---|---|---|---|---|
| 12 | Hyrkanus | Nidda f. 19 a | הורקנוס / הרקנוס / הורקנס | Hyrkanus is in no side of Niddah |
| 14 | Doso | jerus. Gittin 4, 3 | דוסו / דוסא / דוסון | Gittin has only דוסתי / דוסתאי (1:5, 9:7) |
| 14 | Epikurus | Mischna Jadajim Ende | אפיקורוס / אפיקורס / אפיקורסין | Yadayim 4:6–8 has צדוקים, צדוקי גלילי; no אפיקורוס in the tractate |
| 14 | Eurydemus | jerus. Schebiit c. 8 f. 19 a | ורדימוס / ורדימס | no ורדימוס in the whole Yerushalmi of Sefaria (the name is in Bavli Shabbat 118b, found) |
| 14 | Eurydemus | jerus. Jebamot 1, 1 | ורדימוס / ורדימס | same as above |
| 16 | Pistus | jerus. Megilla 3, 7 | פיסטוס / פסטוס / פיסטס | no Pistus in Megillah |
| 17 | Snilion | Sota f. 13 b. unten | סניליון / סנליון / סנליאון | not in Sotah; 13b (end) is the story of Potiphar and Moses' death |
| 21 | Verus | Berachot f. 75 b | ורוס / וירוס / בירוס / וורוס / ורס | Berakhot ends at fol. 64a: the folio cannot be right; ברייס (R. Berayes) stands at Bava Kamma 82a (found) |
| 20 | הולס (fn) | jerus. Kilajim 2 Ende | הולס / הילוס / הולוס | not in Kilayim ch. 2 nor in the tractate |
| 20 | הולס (fn) | Sanhedrin f. 36 a | הולס / הילוס / הולוס | not in Sanhedrin |
| 22 | Milai | Sanhedrin f. 98 a | מילאי | not in Sanhedrin (98a–b has the names of the Messiah: שילה, ינון, חנינה, מנחם) |
| 26 | Choka | Baba kama f. 80 a | חוקא / חוקה / חוכא | only a loose match (דוחקיה, 29b): the name is not in Bava Kamma |
| 26 | Ibu | Taanit f. 25 a | איבו / אבו | not in Taanit |
| 26 | Nefata | Gittin f. 63 b | נפתא / נפטא / נופתא | not in Gittin |
| 26 | Ospesta | Taanit f. 24 b | אוספסתא / אספסתא / איספסתא / אוספיסתא / אוספסטא | not in Taanit; 24b has איפרא הורמיז (mother of Shapur): perhaps another reading |
| 34 | Mathon | Berachot f. 24 a | מתון / מתן / מאתון / מטון | only the common word מתון / מתן: no person Mathon in Berakhot |
| 34 | Judaica (Jewish town hall) | jerus. Gittin 1, 1 | יודיקא / יודיקי / יודיקה / אודיקי | not in the Yerushalmi of Sefaria |
| 45 | Isa | jerus. Nasir 6, 1 | איסה / איסא / עיסא / איסי | not in Nazir |

A NOT FOUND may be my spelling, or a reading of Zunz's edition that Sefaria's text (Vilna Bavli; the Yerushalmi of Sefaria's edition) does not have.

## (d) NOT CHECKABLE

| Reason | Count |
|---|---|
| midrash/targum (outside the five corpora) | 50 |
| New Testament (not on disk) | 22 |
| Apocrypha (not on disk) | 15 |
| no place given (Mischna only) | 4 |
| no chapter given | 1 |

Notes: "Mischna" with no tractate (Sakkai, Schammai, Zomus = זומא, Meir): the name is in the Mishnah (זכאי 33 places, שמאי 226, זומא 8, מאיר 335). "Tosefta Machschirin" (Nomus) has no chapter, and נומוס is not in Tosefta Makhshirin. Yerushalmi folio numbers ("jerus. Berachot c. 1. f. 4 b") were not checked: they follow Zunz's edition; the chapter was checked.
