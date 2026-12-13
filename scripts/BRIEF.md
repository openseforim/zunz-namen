# Brief: one unit of Zunz, *Namen der Juden* (German text files and English translation)

Book: Leopold Zunz, *Namen der Juden. Eine geschichtliche Untersuchung* (Leipzig 1837). A history of Jewish
personal names from the Bible to 1837, written against a Prussian order that would forbid Jews to use "Christian"
first names. German in Antiqua type, with Hebrew and Greek words, long lists of names with their sources, and a few
footnotes marked `*)`.

You get a range of scan images (the page files are named by the image number, `pNNN`). You make two things:
the German text of each page in a reading form, and a close English translation aligned to it.

## Inputs

- `D:\Claude\judaica\openseforim-scans\kaggle\hebpass\namen\pNNNN.txt` (four digits): the OCR text of the page,
  line for line as printed, already corrected once (Hebrew words were read against the scan). Line 1 is usually
  the printed page number (`— 22 —`).
- `D:\Claude\judaica\openseforim-scans\kaggle\hebpass\namen\crops\pNNNN_0.jpg`, `_1.jpg`, `_2.jpg`: the top,
  middle and foot of the page scan (they overlap). Read them with the Read tool, at most 6 images in one message.
- `D:\Claude\judaica\openseforim-scans\kaggle\hebpass\namen\REVIEW.md`: Hebrew readings that are still in doubt.

Look at the crops of EVERY page. The scan is the authority: where the OCR text differs from the print, follow
the print, and list each such change in your report. You need the crops also for what the OCR text does not show:
paragraph indents, italics, spaced-out type, braces that join list entries, the footnote rule.

## Output 1: the German page files

Write `C:\Users\ezrab\Ezra Brandt\Claude\judaica\zunz-namen\data\de\pNNN.txt` (three digits), UTF-8, one per page:

```
@ 22

Zu letzteren gehören: *Abuja* (st. Abija), *Chanin* und *Chanina* (st. Chanan, Chananja), ...

# A heading, if the page has one

The next paragraph, on one line.

---
*) the text of a footnote, on one line
```

- Line 1: `@ ` and the printed page number as printed (`@ 22`, `@ VIII`). If the page has no printed number,
  give the number it has in the sequence in square brackets (`@ [VII]`, `@ [1]`).
- **One paragraph = one line of the file. A blank line between paragraphs.** Join the printed lines of a
  paragraph. Resolve a hyphen at the end of a printed line: join the word (`Ma-` + `thia` = `Mathia`), but keep a
  hyphen that belongs to the word (`Bar-Ibai`, `Bet-Samuel`). A word divided between two pages goes whole on the
  earlier page.
- **A paragraph that runs on from the page before:** the file starts with its text right after the `@` line,
  with NO blank line between. A page that starts with a new paragraph has one blank line after the `@` line.
  In the same way, do not end a file with a blank line when its last paragraph runs on to the next page.
  (The builder joins the pieces with a space.)
- **Long paragraphs:** Zunz's paragraphs run for pages. Divide a paragraph of more than about 120 words into rows:
  put the mark `¦` (with a space on each side) at the end of a sentence, about every 60 to 120 words, at a place
  where the thought turns. Put the same marks at the same sentence ends in the English block: the German and the
  English of a paragraph must have the same count of `¦`, and each piece must hold the same sentences. Never put
  a mark inside a sentence or inside a bracket. The mark may stand in any page file that the paragraph runs
  through.
- **Lists of names:** each entry of a list (a name with its sources) is a paragraph of its own. Where a brace of
  the print joins two or more entries, keep each entry as its own paragraph and start the first of them with `{ `
  and each of the others with `| ` (a mark for the builder; do not keep the OCR's `(`, `[` or `{` for the brace).
- **Headings** (a centred or numbered title line such as `1. Arabische Namen.`): `# ` and the text.
- **Italics and spaced-out type** of the print: `*word*`. The names in the lists are in italics.
- **Hebrew and Greek** as printed, in their own letters, at their place in the sentence (logical order). Keep the
  vowel points that the input has. A line of Hebrew words reads from right to left: the input has them in reading
  order already.
- **Footnotes:** in the text, write the call as `⟦*⟧` right after the word it stands on (`⟦**⟧` for a second
  footnote on the page). After the body, a line `---`, then each footnote on one line starting `*) ` (or `**) `).
  A footnote that runs on to the next page: put its whole text on the page where it starts and say so in the report.
- Do not copy: the sheet signatures at the foot (`1`, `1 *`, `2`), catchwords, pencil marks, show-through noise.
- Spelling as printed (1837: `Theil`, `Maassregel`, `giebt`). Do not modernise, do not correct Zunz. If the
  print has a clear misprint, keep it and add a ⚠ note in the English (see below). The book's own errata page
  (image 138) will be applied later by the editor: do not apply it.
- Punctuation and spaces as printed; one space after a full stop inside references (`f. 98 a`, `2, 12, 4`).

## Output 2: the English

For each part that you are given, write in `C:\Users\ezrab\Ezra Brandt\Claude\judaica\zunz-namen\data\en\`:

- `part-NN.en.txt`: one block for each German unit (a heading or a paragraph) IN ORDER, a blank line between
  blocks. A paragraph that runs over a page break is ONE unit. The count of blocks must equal the count of units.
- `part-NN.fn.en.txt`: one block for each footnote, in order, each starting `N) ` where N is the number of the
  footnote through the part (1, 2, 3 ...). Write an empty file if the part has no footnote.
- `part-NN.notes.json`: `{"1": {"he": "the German or Hebrew words concerned", "note": "what is uncertain"}, ...}`
  for the ⚠ marks; `{}` if none.

Translation rules (the owner wants close, literal, academic English):

- Stay close to the German: keep the order of the clauses where English allows, do not smooth, do not shorten,
  do not add. Zunz's long sentences stay long. Plain words; no flourish.
- **Names are the data of this book.** Give every name in the form that Zunz prints (*Chanin*, *Jehuda*,
  *Oschaja*, *Schemarja*): do not change it to an English form, also not for biblical names, and keep his italics
  with `*...*`. Names of authors and places in running prose take their usual English form (Josephus, Jerusalem,
  Judah Maccabee) when Zunz gives the usual German form.
- **Hebrew and Greek words** stay in their own letters in the English, as in the German. After a Hebrew or Greek
  word, where it helps, add a transliteration or gloss in square brackets: `אַהֲבָה [ahavah, "love"]`.
- **References** (Bible, Mishnah, Talmud, Josephus, manuscripts, responsa): keep Zunz's reference with his
  numbers, with English words for the German ones (`f.` = `fol.`, `S.` = `p.`, `Th.` = `part`, `vgl.` = `cf.`,
  `st.` = `for`, `rad.` = `root`, `ib.` = `ibid.`, `l. l.` = `loc. cit.`, `Jos. Arch.` = `Josephus, Ant.`,
  `bell.` = `War`, `jerus.` = `Jerusalem Talmud`, `1 Makk.` = `1 Macc.`, `Mischna Sota 9, 9` =
  `Mishnah Sotah 9:9`, `Nehem. 12, 36` = `Neh 12:36`, `Sanhedrin f. 98 a` = `Sanhedrin fol. 98a`).
  Titles of Hebrew books in the usual English transliteration, in italics (`*Seder ha-Dorot*`, `*Yuḥasin*`).
  Do not add references of your own and do not check or correct Zunz's references; if a reference looks wrong,
  leave it and add a ⚠ note.
- **Square brackets are the translator's.** Everything that you add (a gloss, a transliteration, a word that
  English needs) goes in `[ ]`. Zunz's own square brackets are written `⟨ ⟩` in the English.
- **Footnote calls** in the English: `{N}` after the word, N = the footnote's number through the part.
- **Uncertain:** where you are not sure of a reading or a rendering, put `⚠N` after the word (N counts through
  the part) and explain in `part-NN.notes.json`. Use it sparingly and concretely.
- The marks `{ ` and `| ` at the start of joined list entries: repeat them at the start of the English blocks.
- No translator's comments in the text, no summaries, no "draft".

## Checks before you finish

- Count: the units of the German (headings and paragraphs, with run-on paragraphs joined) equal the blocks of
  `part-NN.en.txt`; the footnotes equal the blocks of `part-NN.fn.en.txt`; every `⟦*⟧` has its footnote and its
  `{N}`; every `⚠N` has its note; the JSON is valid.
- Read your English once against the German, sentence by sentence, for a dropped clause or a wrong number.

Do not change any other file. Do not run OCR tools or network calls. Do not start subagents. Do not commit.

## Report (short)

Pages done and the unit and footnote counts of each part; where each part's last paragraph ends (does it run on to
the next image?); the changes to the OCR text that you made from the scan (page, old, new); the ⚠ notes; anything
the editor must decide.
