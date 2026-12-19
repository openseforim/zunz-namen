"""Settings of the Namen der Juden reader, used by build_site.py and make_scans.py."""

SLUG = "zunz-namen"
SHORT = "Zunz, Namen der Juden"
TITLE_HE = "Namen der Juden"          # the title in the language of the source (German here)
TITLE_HTML = "Leopold Zunz, <i>Namen der Juden</i>"
SUBTITLE = ("The Names of the Jews: a historical inquiry (1837) into Jewish personal names from the Bible to the "
            "author's time, with an English translation")
EDITION = "Leipzig 1837"
SCAN_NAME = "the scan of the Harvard copy (archive.org)"
LANGS = "German and English"          # for the title of the contents page
SRC_NAME = "German"
NOTES_HEAD = "Zunz's footnotes"
REST = ""

# Page files: data/pages/pNNN.jpg = image NNN of the archive.org scan (p011-p012 the foreword, pp. VII-VIII;
# p013-p137 the text, printed pp. 1-125; p138 the corrections). Printed page = image - 12.
PAGES_DIR = "data/pages"
IA = "https://archive.org/details/namenderjudenein00zunz_0"


def scan_url(stem):
    """The page in the archive.org viewer (its leaves count from 0, as the image files do)."""
    return f"{IA}/page/n{int(stem[1:4])}/mode/1up"


def _pages(a, b):
    return [f"p{i:03d}" for i in range(a, b + 1)]


# number: (title, subtitle, page files). 'p021-2' = the page up to its 2nd paragraph break; 'p021+2' = from it.
PARTS = {
    1: ("Foreword",
        "Why the inquiry was written: the errors that writers and officials have spread about the names of the "
        "Jews, and the Prussian measure on first names",
        _pages(11, 12)),
    2: ("The names of the Bible and of the Second Temple",
        "Names as a secret history; the Hebrew names of the Bible; the Aramaic, Persian and Greek names that "
        "came in after the exile",
        _pages(13, 20) + ["p021-2"]),
    3: ("Greek and Roman names",
        "The list of the Greek and Latin names that Jews bore before and after the reign of Herod, each with its sources",
        ["p021+2"] + _pages(22, 32) + ["p033-1"]),
    4: ("Aramaic and new Hebrew names; women's names; double names",
        "The Aramaic and new Hebrew formations of the Roman period, the biblical names in use, the women's names of the Talmudic age, an outline of the names of that time, and the double names and foreign names of Jews and proselytes",
        ["p033+1"] + _pages(34, 46)),
    5: ('Biblical, Aramaic and Arabic names to the year 1000',
        'Why foreign names were never forbidden; Hebrew words that became names; biblical names that came into wider use in the early Middle Ages; the new Aramaic, Persian and Arabic names',
        _pages(47, 53)),
    6: ('The Middle Ages: foreign names and the synagogue name',
        'The rest of the Arabic names and the European names to the year 1000; how families repeated names; the names of each region; the synagogue name beside the civil name, and the five ways in which the two were related',
        _pages(54, 64)),
    7: ("Men's names, 1000–1492: Arabic, European, German",
        'The lists of the Arabic, Romance and other European names, and the first German names, that Jews bore between 1000 and 1492, each with its sources',
        _pages(65, 73)),
    8: ("Men's names, 1000–1492: German; women's Arabic names",
        "The rest of the list of German men's names (Burlin to Yenichin, with the names in -man), the opening of the women's names, and the list of Arabic women's names",
        _pages(74, 83)),
    9: ("Women's names, 1000–1492: European and German",
        "The European and German women's names that Jews bore in the Middle Ages, each with its sources; then how the name customs changed from the expulsions to 1781",
        _pages(84, 94)),
    10: ("Names of the modern period, 1492–1781",
        "The lists of the men's and women's names, taken from the languages of the lands, that Jews bore from 1492 to 1781, each with its sources",
        _pages(95, 101) + ["p102-4"]),
    11: ("Biblical names in vernacular forms",
        "The Arabic, Romance, English, German and Slavic forms that Jews made from biblical Hebrew names: men's names (Alcan to Schmerlin), then women's names (Abigaja to Zerline), each with its sources",
        ["p102+4"] + _pages(103, 110) + ["p111-11"]),
    12: ("The answer to the Prussian order on first names",
        "Jews have always borne the names of their lands: tables of the Hebrew, men's and women's names that Jews bore before the present generations, and the defence of the German-Jewish name forms as German forms of the Middle Ages",
        ["p111+11"] + _pages(112, 123) + ["p124-2"]),
    13: ("German names and the closing argument",
        "Two lists of German men's and women's names that Christians bore, like the names of the Jews; then the closing argument: names belong to peoples and languages, not to a church, so there are no Christian names to forbid to the Jews",
        ["p124+2"] + _pages(125, 137)),
}

ABOUT = """Leopold Zunz (1794–1886), the founder of the academic study of Judaism (<i>Wissenschaft des
Judentums</i>), published this book in 1837. A Prussian order of 1836 was to forbid Jews to give
their children "Christian" first names. The Berlin community asked Zunz for an answer, and he gave it as history:
a walk through the names that Jews have used from the Bible to his own day, with long lists of names and the
sources for each. The lists show that Jews took Greek, Latin, Arabic, Romance and German names in every period,
and that most "Christian" names are Hebrew, Greek or pagan. This reader gives the German text of the first print
beside a close English translation."""

BACKGROUND_BLURB = ""

INDEX_BODY = """<h2>The German text</h2>
<ul>
<li><b>Base text:</b> the first print, <i>Namen der Juden. Eine geschichtliche Untersuchung</i> (Leipzig: L. Fort,
1837; VIII + 125 pp.). Scan: the copy of the Harvard Judaica Division on
<a href="https://archive.org/details/namenderjudenein00zunz_0">archive.org</a> (public domain). The revised
text that Zunz printed in his <i>Gesammelte Schriften</i>, vol. 2 (1876), is not used here.</li>
<li><b>How the text was made:</b> the pages were read by OCR (Kraken); then every page was read against the scan
for the Hebrew and Greek words, which the OCR loses, and for the layout of the lists. Spelling is as printed in
1837. The book's own list of corrections (its last page, 34 corrections) is applied: each place has a ⚠ note that gives the reading of the print.</li>
<li><b>Rows:</b> one row for each printed paragraph; in the lists of names, one row for each name. A line at the
left of a group of rows stands for a brace of the print, which joins forms of one name.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>English.</b> Close to the German, and literal. The names are given in the forms that Zunz prints
(<i>Chanin</i>, <i>Jehuda</i>), because the forms are his evidence. Hebrew and Greek words stand in their own
letters, with a transliteration or gloss in gray brackets where it helps. Zunz's references are kept as he gives
them, with English words for the German abbreviations; they were not checked against the sources.</li>
<li><b>Brackets.</b> <span class="ref">[Gray brackets]</span> are the translator's. Plain square brackets are
Zunz's own.</li>
<li><b>Uncertain renderings and readings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>"""

WORK = {"schema": 1, "slug": SLUG, "order": 40, "kind": "translation",
        "title": "Leopold Zunz, *Namen der Juden*", "short_title": "*Namen der Juden*", "title_he": "",
        "author": "Leopold Zunz (1794–1886)",
        "source_lang": "German",
        "status_label": "Complete · 13 parts (the whole book, pp. 1–125)",
        "start": "part-01.html", "start_label": "Foreword",
        "summary": "A history of Jewish personal names from the Bible to 1837, written against a Prussian order "
                   "on first names, with an English translation.",
        "base_edition": {"label": "Leipzig 1837; scan of the Harvard copy (archive.org)",
                         "scan_url": IA,
                         "scan_rights": {"name": "public domain"}},
        "method": "German at the left and English at the right in aligned rows, the lists of names as tables; German from OCR, with the Hebrew and Greek words and the "
                  "layout read from the scan.",
        "cite": "Leopold Zunz, *Namen der Juden*, German text with English translation, ed. Ezra Brand. Open Seforim",
        "url": f"https://openseforim.org/{SLUG}/", "repo": f"https://github.com/openseforim/{SLUG}", "doi": "10.5281/zenodo.25419357",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
