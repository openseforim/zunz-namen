"""Build the Namen der Juden reader (from the Maggid Meisharim builder, changed for a German source text):
docs/part-NN.html per translated part, docs/index.html, docs/background.html (if any), docs/work.json.
The work-specific settings are in scripts/config.py.

  py -3.13 -I scripts/build_site.py

German: data/de/pNNN.txt (NNN = image number of the scan), in a reading form, with marks:
  '@ N'       the printed page number (first line)
  '# text'    a heading, one unit
  one paragraph on one line; a blank line between paragraphs. A paragraph runs on across pages when the next
              file has no blank line after its '@' line.
  '{ text'    the first entry of a group that a brace of the print joins; '| text' each further entry
  '*word*'    italics or spaced-out type of the print
  '¦'         in a long paragraph: the end of a row (the same marks stand in the English block)
  '⟦*⟧'       a footnote call ('⟦**⟧' the second on the page)
  '---'       the footnote rule: the lines after it are the page's footnotes, each starting '*) ' ('**) ')
English: data/en/part-NN.en.txt, one block per German unit, blank lines between ({N} = footnote call, N through
the part; [..] the translator's; ⟨..⟩ Zunz's own square brackets); data/en/part-NN.fn.en.txt, one block per
footnote ('N) ...'), in order; ⚠n uncertain, explained in part-NN.notes.json."""
import html
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
import cite  # noqa: E402  (citations -> Sefaria links, as in the Weiss reader)
DOCS = ROOT / "docs"
e = html.escape
TOK = re.compile(r"\{page:(p\d{3})\}")
CALL = re.compile(r"\s?⟦(\*{1,3})⟧")
HEB = re.compile(r"[֑-ׇא-ת][֑-ׇא-ת׳״'\" ־]*[֑-ׇא-ת׳״]|[א-ת]")
GRK = re.compile(r"[Ͱ-Ͽἀ-῿]+(?: [Ͱ-Ͽἀ-῿]+)*")

PARTS = C.PARTS
PRINTED = {}  # page file -> printed page number (from the first line '@ N')

sys.path.insert(0, str(ROOT.parent / "openseforim-site" / "tools"))
import oslib  # noqa: E402  (the shared build library: openseforim-site/tools/oslib.py)
HEAD = oslib.HEAD_OWN_CSS
read_blocks, split_spec, italics = oslib.read_blocks, oslib.split_spec, oslib.italics

STYLE = """/* Namen der Juden: the source column is German (left to right, Latin type) with Hebrew and Greek words inside */
.row > p.he.src{font-family:"Noto Serif",Georgia,serif!important;font-size:1rem;direction:ltr;text-align:left;line-height:1.65}
.row.head > p.he.src{text-align:left}
.row > p.he.src [lang="he"]{font-size:1.15em;unicode-bidi:isolate}
.row > p.en [lang="he"]{font-size:1.12em;unicode-bidi:isolate}
p.title-he.src{font-family:"Noto Serif",Georgia,serif!important;direction:ltr;text-align:left;font-style:italic}
/* entries that a brace of the print joins: a line at the left of the group */
.row.jn > p{border-left:2px solid var(--muted,#888);padding-left:.6em}
.row.jn.j1 > p{border-top-left-radius:4px}
.row.fnrow > p.he.src{font-size:.9rem}
"""


def page_label(stem):
    return oslib.page_label(stem, PRINTED)


def spans(text):
    """Escaped text: the Hebrew and Greek runs get a lang attribute (font, and no mixing of directions)."""
    text = HEB.sub(lambda m: f'<span lang="he" dir="rtl">{m.group(0)}</span>', text)
    return GRK.sub(lambda m: f'<span lang="grc">{m.group(0)}</span>', text)


def fmt_de(text):
    out = oslib.fmt_he(text, TOK, page_label, C.scan_url, C.SCAN_NAME)   # escapes; page boxes; ⟦n⟧ -> call
    return spans_outside_tags(italics(out))


def parse_pages(stems):
    """Units ((kind, joined mark, text); kind 'h' or 'p') and footnotes ((page stem, number, text)) of a run of
    pages. Footnotes are numbered through the part."""
    units, notes = [], []
    seq = 0
    open_par = False      # the last paragraph may run on into the next page
    for spec in stems:
        stem, mode, kth = split_spec(spec)
        lines = (ROOT / "data" / "de" / f"{stem}.txt").read_text(encoding="utf-8").splitlines()
        if lines and lines[0].startswith("@"):
            PRINTED[stem] = lines[0][1:].strip().strip("[]"); lines = lines[1:]
        body, fn = lines, []
        if "---" in [l.strip() for l in lines]:
            k = [l.strip() for l in lines].index("---")
            body, fn = lines[:k], lines[k + 1:]
        if mode:
            # a part that ends or begins at the kth paragraph break (empty line after text) of the page
            breaks = [i for i, l in enumerate(body) if not l.strip() and any(x.strip() for x in body[:i])]
            cut = breaks[kth - 1]
            body = body[:cut] if mode == "-" else body[cut:]
        while body and not body[-1].strip():   # blank lines at the end of a page say nothing: the next page's
            body = body[:-1]                    # first line does (blank = a new paragraph)
        local = {}
        first = True

        def num(m):
            nonlocal seq
            seq += 1
            local[m.group(1)] = seq
            return f"⟦{seq}⟧"
        for l in body:
            s = l.strip()
            if not s:
                open_par = False
                continue
            s = CALL.sub(num, s)
            tok = ""
            if first:
                tok, first = f"{{page:{stem}}} ", False
            if s.startswith("#"):
                units.append(("h", "", tok + s.lstrip("# ").strip())); open_par = False
                continue
            mark = ""
            if s[:2] in ("{ ", "| "):
                mark, s = ("j1" if s[0] == "{" else "j2"), s[2:]
            if open_par and units and units[-1][0] == "p":
                k0, m0, t0 = units[-1]
                units[-1] = (k0, m0, t0 + " " + tok + s)
            else:
                units.append(("p", mark, tok + s))
            open_par = True
        if mode == "-":
            open_par = False
        cur = None
        for l in fn:
            s = l.strip()
            m = re.match(r"^(\*{1,3})\)\s*(.*)", s)
            if m:
                if m.group(1) not in local:
                    if mode:  # the call is in the other half of a split page
                        cur = None
                        continue
                    sys.exit(f"{stem}: footnote {m.group(1)}) has no call in the text")
                cur = [stem, str(local[m.group(1)]), m.group(2)]; notes.append(cur)
            elif cur and s:
                cur[2] += " " + s
    return units, notes


def fmt_en(text, before=""):
    """English: italics, citations as Sefaria links, [translator's additions] in gray, ⟨Zunz's own brackets⟩ as
    plain square brackets, footnote calls, ⚠ marks."""
    text = cite.link_outside_osv(italics(e(text, quote=False)), before)
    text = re.sub(r"\[([^\]]+)\]", r'<span class="ref">[\1]</span>', text)
    text = text.replace("⟨", "[").replace("⟩", "]")
    text = re.sub(r"\{(\d{1,3})\}", r'<sup class="fn" id="fnref-\1"><a href="#fn-\1">\1</a></sup>', text)
    text = re.sub(r"\s*⚠(\d+)", r' <a class="warn" href="#n\1" id="r\1" title="uncertain rendering">⚠\1</a>', text)
    return spans_outside_tags(text)


def spans_outside_tags(text):
    return "".join(p if p.startswith("<") else spans(p) for p in re.split(r"(<[^>]+>)", text))


def part_page(num):
    title, subtitle, stems = PARTS[num]
    units, notes = parse_pages(stems)
    en = read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    fn_en = read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.fn.en.txt")
    warn = json.loads((ROOT / "data" / "en" / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
    if len(units) != len(en) or len(notes) != len(fn_en):
        sys.exit(f"part {num}: German {len(units)} units / {len(notes)} footnotes, English {len(en)} / {len(fn_en)}")
    for stem in dict.fromkeys(split_spec(s)[0] for s in stems):
        if not (DOCS / "scans" / f"{stem}.jpg").exists():
            sys.exit(f"part {num}: no page image docs/scans/{stem}.jpg; run scripts/make_scans.py")
    # a long paragraph is divided into rows at the marks ¦ (set by the editor at the same sentence ends in the
    # German and in the English); the rows after the first have the class 'cont'
    pairs = []
    for u, ((kind, mark, h), x) in enumerate(zip(units, en), 1):
        hs, xs = [s.strip() for s in h.split("¦")], [s.strip() for s in x.split("¦")]
        if len(hs) != len(xs):
            sys.exit(f"part {num}: unit {u} has {len(hs)} German pieces and {len(xs)} English pieces (marks ¦)")
        pairs += [((kind, mark + (" cont" if k else ""), a), b) for k, (a, b) in enumerate(zip(hs, xs))]
    rows, cur = [], None
    for i, ((kind, mark, h), x) in enumerate(pairs, 1):
        cls = "row head" if kind == "h" else "row"
        if "cont" in mark:
            cls += " cont"
        if mark.split(" ")[0] in ("j1", "j2"):
            cls += f" jn {mark.split(' ')[0]}"
            x = re.sub(r"^[{|] ", "", x)
        starts = [m.group(1) for m in TOK.finditer(h)]
        pg = ([cur] if cur and not h.startswith("{page:") else []) + starts
        cur = starts[-1] if starts else cur
        nums = [page_label(s) for s in pg]
        lab = f"row {i}, " + (f"p. {nums[0]}" if len(nums) == 1 else f"pp. {nums[0]}–{nums[-1]}")
        rows.append(f'<div class="{cls}" id="u{i}" data-label="{lab}"><a class="ln" href="#u{i}">{i}</a>'
                    f'<p class="en">{fmt_en(x)}</p><p class="he src" lang="de" dir="ltr">{fmt_de(h)}</p></div>')
    fnrows = []
    for (stem, n, h), x in zip(notes, fn_en):
        x = re.sub(r"^\d+\)\s*", "", x)
        fnrows.append(f'<div class="row fnrow" id="fn-{n}" data-label="note {n} (p. {page_label(stem)})"><a class="ln back" href="#fnref-{n}" title="Back to the text">{n}<span aria-hidden="true"> ↩</span></a>'
                      f'<p class="en">{fmt_en(x)} <a class="fnback" href="#fnref-{n}">↩ back to the text</a></p><p class="he src" lang="de" dir="ltr">{spans(italics(e(h, quote=False)))}'
                      f' <span class="fnpage">(p. {page_label(stem)})</span></p></div>')
    marks = set(re.findall(r"⚠(\d+)", " ".join(en + fn_en)))
    if marks - set(warn):
        sys.exit(f"part {num}: notes missing for ⚠{sorted(marks - set(warn))}")
    warn_rows = "\n".join(f'<li id="n{k}"><a href="#r{k}">⚠{k}</a> <span class="src-inline" lang="de">{spans(e(v["he"]))}</span>'
                          f' — {spans_outside_tags(cite.link(italics(e(v["note"], quote=False))))}</li>' for k, v in warn.items())
    labels = [page_label(s) for s in dict.fromkeys(split_spec(x)[0] for x in stems)]
    pages = labels[0] if len(labels) == 1 else f"{labels[0]}–{labels[-1]}"
    page = HEAD.format(title=f"{e(title)} — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Part {num}</span></nav>
<p class="title-he src" lang="de" dir="ltr">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
<p class="sub">{e(subtitle)}</p>
<details class="about"><summary>About this text</summary>
<p class="meta">Pp. {pages} ({C.EDITION}). One row is one heading, one paragraph or, in the lists, one name; a long paragraph is divided into rows at
sentence ends by the editor (a row that continues a paragraph has no indent mark of its own). Boxes
marked "p. N" in the German show where a printed page begins; they link to {C.SCAN_NAME}, and the <b>Scan</b> button
at the top shows the page beside the text. A line at the left of a group of rows stands for a brace of the print.
<span class="ref">[Gray brackets]</span> are the translator's; plain square brackets are Zunz's own.
<a class="warn" href="#notes">⚠</a> marks an uncertain rendering or reading. The names are in the forms that Zunz
prints; his references are kept as he gives them. Spelling is as printed in 1837.</p>
</details>
</header>
<main class="prose">
{chr(10).join(rows)}
{(chr(10) + '<h2 class="fnhead">' + C.NOTES_HEAD + '</h2>' + chr(10) + chr(10).join(fnrows)) if fnrows else ""}
</main>
<footer id="notes">
{('<h2>Uncertain renderings</h2>' + chr(10) + '<ul class="notes">' + chr(10) + warn_rows + chr(10) + '</ul>') if warn_rows else ''}
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav>
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {len(units)} units, {len(notes)} footnotes")
    return len(units)


def main():
    DOCS.mkdir(exist_ok=True)
    (DOCS / "style.css").write_text(STYLE, encoding="utf-8")
    for k in sorted(PARTS):
        part_page(k)
    oslib.index_page(ROOT, DOCS, C, oslib.toc_parts(PARTS, C.REST))
    oslib.background_page(ROOT, DOCS, C)
    oslib.work_json(DOCS, C.WORK)


if __name__ == "__main__":
    main()
    oslib.postbuild(C.WORK["slug"], DOCS)
