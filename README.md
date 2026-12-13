# Leopold Zunz, *Namen der Juden* (Leipzig 1837)

German text with an English translation of Zunz's history of Jewish personal names, from the Bible to 1837. Zunz
wrote it against a Prussian order of 1836 on the first names of Jews.

Reader: <https://openseforim.org/zunz-namen/>

## Status

| Part | Section | Printed pages | Status |
|---|---|---|---|
| 1 | Foreword | VII–VIII | Translated |
| 2 | The names of the Bible and of the Second Temple | 1–9 | Translated |
| 3 | Greek and Roman names (the list) | 9–21 | Translated |
| — | The Persian and Aramaic names of the Roman period, the Middle Ages, the lists of names, the answer to the Prussian order | 21–125 | In progress |

## Sources and method

- **Base text:** the first print (Leipzig: L. Fort, 1837; VIII + 125 pp.; public domain). Scan: the Harvard copy,
  [archive.org namenderjudenein00zunz_0](https://archive.org/details/namenderjudenein00zunz_0). The page files are
  named by the image number of that scan (`pNNN`; printed page = image − 12).
- **German:** OCR with Kraken (model PP-OCRv6 medium, Kaggle batch 8 of the Open Seforim scans), then every page
  read against the scan for the Hebrew and Greek words and for clear OCR faults. The translating agents read the
  scan again and write the page files in a reading form (`data/de/pNNN.txt`: one paragraph on one line; in the
  lists, one name on one line). Spelling as printed. The book's own list of corrections (image 138) is not yet
  applied.
- **English:** by Claude (Anthropic), directed and reviewed by Ezra Brand (`data/en/`). Close and literal. Biblical,
  rabbinic, Greek and Latin names take their standard English form; vernacular names stay as Zunz prints them
  (the German column always shows his form). A list of names is a table: the name as printed, its English form,
  the sources. Zunz's short references have fixed English short forms (`data/abbreviations.json`, shown on the
  page "Sources and abbreviations"; the identifications are the editor's and are marked where not certain).
  Zunz's references were not checked against the sources. Uncertain readings and
  renderings are marked `⚠n` and explained in `part-NN.notes.json`.
- **Agents:** `scripts/BRIEF.md` is the brief for one unit.
- **Site build:** `py -3.13 -I scripts/make_scans.py pNNN ...` and `py -3.13 -I scripts/build_site.py` (uses
  `../openseforim-site/tools/oslib.py`).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).
