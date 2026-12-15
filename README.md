# Leopold Zunz, *Namen der Juden* (Leipzig 1837)

German text with an English translation of Zunz's history of Jewish personal names, from the Bible to 1837. Zunz
wrote it against a Prussian order of 1836 on the first names of Jews.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/zunz-namen](https://openseforim.org/zunz-namen/)**

- **Status:** Complete · 13 parts (the whole book, pp. 1–125)
- **Cite:** Leopold Zunz, *Namen der Juden*, German text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/zunz-namen/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/zunz-namen/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Section | Printed pages | Status |
|---|---|---|---|
| 1 | Foreword | VII–VIII | Translated |
| 2 | The names of the Bible and of the Second Temple | 1–9 | Translated |
| 3 | Greek and Roman names (the list) | 9–21 | Translated |
| 4 | Aramaic and new Hebrew names; women's names; double names | 21–34 | Translated |
| 5 | Biblical, Aramaic and Arabic names to the year 1000 | 35–41 | Translated |
| 6 | The Middle Ages: foreign names and the synagogue name | 42–52 | Translated |
| 7 | Men's names, 1000–1492: Arabic, European, German | 53–61 | Translated |
| 8 | Men's names, 1000–1492: German; women's Arabic names | 62–71 | Translated |
| 9 | Women's names, 1000–1492: European and German | 72–82 | Translated |
| 10 | Names of the modern period, 1492–1781 | 83–90 | Translated |
| 11 | Biblical names in vernacular forms | 90–99 | Translated |
| 12 | The answer to the Prussian order on first names | 99–112 | Translated |
| 13 | German names and the closing argument | 112–125 | Translated |

The whole book is translated (13-Dec-2026). The book's list of corrections (image 138, 34 corrections) is applied;
each place has a ⚠ note with the reading of the print. Each part had a second reading by a fresh reader (German
against the scan, English against the German); the result for each part and the open decisions are in
`data/REVIEW.md`. Zunz's references to the Bible, the Mishnah, the Tosefta and the two Talmuds were checked against
the Sefaria texts (`data/REFCHECK.md`: 271 of 297 found at the place, 4 near it); his other references are not
checked. Companion pages: background for the reader (`BACKGROUND.md`, sources in `RESEARCH.md`), sources and
abbreviations, index of names.

## Sources and method

- **Base text:** the first print (Leipzig: L. Fort, 1837; VIII + 125 pp.; public domain). Scan: the Harvard copy,
  [archive.org namenderjudenein00zunz_0](https://archive.org/details/namenderjudenein00zunz_0). The page files are
  named by the image number of that scan (`pNNN`; printed page = image − 12).
- **German:** OCR with Kraken (model PP-OCRv6 medium, Kaggle batch 8 of the Open Seforim scans), then every page
  read against the scan for the Hebrew and Greek words and for clear OCR faults. The translating agents read the
  scan again and write the page files in a reading form (`data/de/pNNN.txt`: one paragraph on one line; in the
  lists, one name on one line). Spelling as printed. The book's own list of corrections (image 138) is
  applied, with a note at each place.
- **English:** by Claude (Anthropic), directed and reviewed by Ezra Brand (`data/en/`). Close and literal. Biblical,
  rabbinic, Greek and Latin names take their standard English form; vernacular names stay as Zunz prints them
  (the German column always shows his form). A list of names is a table: the name as printed, its English form,
  the sources. Zunz's short references have fixed English short forms (`data/abbreviations.json`, shown on the
  page "Sources and abbreviations"; the identifications are the editor's and are marked where not certain).
  His references to the Bible, the Mishnah, the Tosefta and the Talmuds were checked (`data/REFCHECK.md`); the
  others were not. Uncertain readings and
  renderings are marked `⚠n` and explained in `part-NN.notes.json`.
- **Agents:** `scripts/BRIEF.md` is the brief for one unit.
- **Site build:** `py -3.13 -I scripts/make_scans.py pNNN ...` and `py -3.13 -I scripts/build_site.py` (uses
  `../openseforim-site/tools/oslib.py`).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit: `py -3.13 -m pip install -e ../openseforim-kit`).
