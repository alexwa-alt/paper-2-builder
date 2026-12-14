"""Draw an approved question as a PNG in the same style as the images extract.py cuts from past papers (stem, an
optional table, then bold A-D options; greyscale, no question number), so the website and its PDF builder need
no changes to show it."""
import html
import re
import io
from pathlib import Path

import pymupdf
from PIL import Image, ImageOps

TEXT_WIDTH_MM = 140
MARGIN_PX = 6
CSS = """
* { font-family: sans-serif; font-size: 9.5pt; line-height: 1.35; }
p.stem { margin: 0 0 7pt 0; }
table.data { border-collapse: collapse; margin: 0 0 8pt 0; }
table.data td, table.data th { border: 0.7pt solid black; padding: 1.5pt 5pt; text-align: center; }
table.data th { font-weight: bold; }
table.opts { border-collapse: collapse; }
table.opts td { padding: 0 0 6pt 0; vertical-align: top; }
td.letter { font-weight: bold; width: 18pt; }
"""


def question_html(q):
    e = html.escape
    parts = [f'<p class="stem">{e(q["stem"])}</p>']
    rows = q.get("table") or []
    if rows:
        head = "".join(f"<th>{e(c)}</th>" for c in rows[0])
        body = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
        parts.append(f'<table class="data"><tr>{head}</tr>{body}</table>')
    parts.append('<table class="opts">' + "".join(
        f'<tr><td class="letter">{letter}</td><td>{e(opt)}</td></tr>'
        for letter, opt in zip("ABCD", q["options"])) + "</table>")
    return "".join(parts)


def render_png(q, dpi=200):
    """PNG bytes and size in mm (w_mm, h_mm) for a question dict (stem, table, options)."""
    width = TEXT_WIDTH_MM / 25.4 * 72
    height = 1400
    doc = pymupdf.open()
    page = doc.new_page(width=width, height=height)
    spare, scale = page.insert_htmlbox(pymupdf.Rect(0, 0, width, height), question_html(q), css=CSS)
    if spare < 0 or scale < 1:
        raise ValueError("the question is too long to draw")
    used = height - spare
    pix = page.get_pixmap(dpi=dpi, clip=pymupdf.Rect(0, 0, width, used + 4), colorspace=pymupdf.csGRAY)
    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
    box = ImageOps.invert(img).point(lambda v: 255 if v > 40 else 0).getbbox()
    if box:
        l, t, r, b = box
        img = img.crop((max(0, l - MARGIN_PX), max(0, t - MARGIN_PX),
                        min(img.width, r + MARGIN_PX), min(img.height, b + MARGIN_PX)))
    out = io.BytesIO()
    img.save(out, "PNG", optimize=True)
    return out.getvalue(), round(img.width / dpi * 25.4, 1), round(img.height / dpi * 25.4, 1)


def save(q, path, dpi=200):
    data, w, h = render_png(q, dpi)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return w, h


# ---------------------------------------------------------------- structured questions (Paper 6)
PAGE_W_MM = 160           # extracted Paper 6 pages are about 148-163 mm wide and at most 228 mm tall
PAGE_H_MM = 228
ORPHAN_MM = 25
MS_W_MM = 163
SCSS = """
* { font-family: sans-serif; font-size: 10pt; line-height: 1.35; }
p { margin: 0 0 7pt 0; }
p.cap { text-align: center; font-weight: bold; margin: 3pt 0 9pt 0; }
table.data { border-collapse: collapse; margin: 4pt auto 2pt auto; }
table.data td, table.data th { border: 0.7pt solid black; padding: 3pt 8pt; text-align: center; min-width: 40pt; }
table.data th { font-weight: bold; }
table.part { border-collapse: collapse; width: 100%; margin: 4pt 0 8pt 0; }
table.part td { vertical-align: top; padding: 0; }
td.lab { font-weight: bold; width: 42pt; }
p.dots { margin: 12pt 0 0 0; letter-spacing: 1pt; }
p.marks { text-align: right; margin: 2pt 0 0 0; }
div.work { height: 10pt; }
div.space { border: 0.7pt solid black; height: 170pt; margin: 6pt 0 0 0; }
p.fig { text-align: center; margin: 6pt 0 2pt 0; }
"""
MS_CSS = """
* { font-family: sans-serif; font-size: 9.5pt; line-height: 1.3; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 0.7pt solid black; padding: 3pt 5pt; vertical-align: top; }
th { font-weight: bold; text-align: left; }
td.lab { width: 46pt; font-weight: bold; }
td.m { width: 34pt; text-align: center; }
"""
DOTS = "." * 118


def label_html(label, previous):
    """'(b)(ii)' after another (b) part prints as '(ii)' indented, like the papers."""
    import re
    m = re.match(r"^(\([a-h]\))(\(\w+\))?$", label or "")
    if m and m.group(2) and previous and previous.startswith(m.group(1)):
        return f"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{m.group(2)}"
    return html.escape(label or "")


def table_html(rows):
    e = html.escape
    head = "".join(f"<th>{e(c)}</th>" for c in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{e(c) or '&nbsp;'}</td>" for c in r) + "</tr>" for r in rows[1:])
    # One table across the text width. (Nesting it in a centring table made the HTML engine shrink it to its
    # narrowest possible columns, so long column headings ran out of their cells and overprinted each other.)
    return (f'<table class="data" width="100%"><tr>{head}</tr>{body}</table>'
            '<p class="cap">Table 1</p>')


WORK_PT_PER_MARK = 40     # printed calculation parts leave about 14 mm of working space per mark (a 3-mark part ~42 mm, a 5-mark ~70 mm)


def work_html(marks):
    """Blank working space above a calculation's answer line, in proportion to its marks, so a rewritten question leaves
    students the room the original did (a 1-mark answer needs only a little)."""
    pt = WORK_PT_PER_MARK * marks if marks >= 2 else 14
    return f'<div style="height:{pt}pt"></div>'


# A lead-in such as "Underline the two scalar quantities in the list below." / "Choose words from the list:" ends where the
# list of options starts. Cambridge prints the options on their own line, in bold, under the instruction.
_LIST_INTRO = re.compile(
    r"^(?P<lead>.*?\b(?:(?:in|from|using|with) (?:the|this) (?:list|box|words?|options?|terms?)(?: below| above| given)?"
    r"|(?:the )?following(?: (?:words?|terms?|quantities|quantity|options?|list))?|list below)\s*[.:])\s*(?P<rest>\S.*)$",
    re.S | re.I)


def text_html(text):
    """A part's text as paragraphs: blank lines and line breaks start new paragraphs, and the options that follow a
    'from the list below' instruction go on a new line, in bold."""
    e = html.escape
    paras = [x.strip() for x in re.split(r"\n+", text or "") if x.strip()] or [""]
    out = []
    for i, para in enumerate(paras):
        m = _LIST_INTRO.match(para) if len(para) > 0 else None
        if m and i == len(paras) - 1 and m.group("rest").count(" ") >= 1 and "\n" not in m.group("rest"):
            out.append(f"<p>{e(m.group('lead'))}</p><p><b>{e(m.group('rest'))}</b></p>")
        elif i > 0 and _LIST_INTRO_END.search(paras[i - 1]) and i == len(paras) - 1:
            out.append(f"<p><b>{e(para)}</b></p>")
        else:
            out.append(f"<p>{e(para)}</p>")
    return "".join(out)


_LIST_INTRO_END = re.compile(
    r"(?:\b(?:list|box|words?|options?|terms?)(?: below| above| given)?|following(?: \w+)?)\s*[.:]$", re.I)


def structured_html(q, figure_names):
    """HTML for a structured question; figure_names[k] is the archive name of Fig. k+1's PNG (with its width)."""
    e = html.escape
    out = [f"<p>{e(q['context'])}</p>"]
    if q.get("table"):
        out.append(table_html(q["table"]))
    shown = set()
    previous = ""
    for p in q["parts"]:
        fig = p.get("figure") or 0
        body = [text_html(p["text"])]
        fig_html = ""
        if fig and fig not in shown and fig <= len(figure_names):
            name, w_mm = figure_names[fig - 1]
            fig_html = (f'<p class="fig"><img src="{name}" width="{w_mm / 25.4 * 72:.0f}"/></p>'
                        f'<p class="cap">Fig. {fig}</p>')
            shown.add(fig)
        kind = p.get("answer")
        # a lead-in part (0 marks) carries no mark label, as in the printed papers
        mk = f'<p class="marks">[{p["marks"]}]</p>' if p.get("marks") else ""
        if kind == "lines":
            n = max(1, min(4, p.get("lines") or 1))
            body += [f'<p class="dots">{DOTS}</p>'] * n + [mk]
        elif kind == "value":
            body.append(work_html(p.get("marks") or 0))
            body.append(f'<p class="dots">{e(p.get("prefix") or "")} {"." * 40} {e(p.get("unit") or "")}</p>' + mk)
        elif kind == "space":
            body.append(f'<div class="space"></div>' + mk)
        else:
            body.append(mk)
        # A graph to read from comes before the part; a grid to plot on comes after it, as in the papers.
        if fig_html and kind == "grid":
            body.append(fig_html)
        elif fig_html:
            out.append(fig_html)
        out.append(f'<table class="part"><tr><td class="lab">{label_html(p["label"], previous)}</td>'
                   f'<td>{"".join(body)}</td></tr></table>')
        previous = p["label"]
    for k, (name, w_mm) in enumerate(figure_names, 1):    # a figure no part named still gets printed
        if k not in shown:
            out.append(f'<p class="fig"><img src="{name}" width="{w_mm / 25.4 * 72:.0f}"/></p><p class="cap">Fig. {k}</p>')
    return "".join(out)


def _tall_render(body_html, css, width_mm, dpi, archive=None, height_pt=6000):
    width = width_mm / 25.4 * 72
    doc = pymupdf.open()
    page = doc.new_page(width=width, height=height_pt)
    spare, scale = page.insert_htmlbox(pymupdf.Rect(0, 0, width, height_pt), body_html, css=css, archive=archive)
    if spare < 0 or scale < 1:
        raise ValueError("the question is too long to draw")
    used = height_pt - spare
    pix = page.get_pixmap(dpi=dpi, clip=pymupdf.Rect(0, 0, width, used + 6), colorspace=pymupdf.csGRAY)
    return Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")


def split_pages(img, dpi, page_h_mm=PAGE_H_MM):
    """Cut a tall image into page-sized pieces at blank rows (never through a line of text or a graph)."""
    import numpy as np
    a = np.asarray(img) < 128
    ink = a.any(axis=1)
    limit = int(page_h_mm / 25.4 * dpi)
    pieces, top = [], 0
    slack = int(ORPHAN_MM / 25.4 * dpi)       # a last bit this short stays on the page before it
    while img.height - top > limit + slack:
        cut = top + limit
        while cut > top + limit // 3 and ink[cut]:
            cut -= 1
        # move to the middle of the blank gap
        if not ink[cut]:
            hi = cut
            while hi > top and not ink[hi - 1]:
                hi -= 1
            cut = (hi + cut) // 2 if cut - hi > 2 else cut
        else:
            cut = top + limit
        pieces.append(img.crop((0, top, img.width, cut)))
        top = cut
    pieces.append(img.crop((0, top, img.width, img.height)))
    return [trim(p) for p in pieces if ImageOps.invert(p).point(lambda v: 255 if v > 40 else 0).getbbox()]


def trim(img):
    box = ImageOps.invert(img).point(lambda v: 255 if v > 40 else 0).getbbox()
    if not box:
        return img
    l, t, r, b = box
    return img.crop((max(0, l - MARGIN_PX), max(0, t - MARGIN_PX), min(img.width, r + MARGIN_PX),
                     min(img.height, b + MARGIN_PX)))


def png_bytes(img):
    out = io.BytesIO()
    img.save(out, "PNG", optimize=True)
    return out.getvalue()


def structured_pages(q, dpi=200):
    """[(png bytes, w_mm, h_mm)] for the question pages."""
    import tempfile
    import figures
    with tempfile.TemporaryDirectory() as tmp:
        names = []
        for k, f in enumerate(q.get("figures") or [], 1):
            data, (w, h) = figures.draw(f, dpi=dpi)
            name = f"fig{k}.png"
            Path(tmp, name).write_bytes(data)
            # printed width: within the kind's width and height limits (a tall thermometer); graphs keep 2 mm squares
            names.append((name, min(w, figures.MAX_W_MM.get(f.get("kind"), 999), w * figures.MAX_H_MM.get(f.get("kind"), 999) / h)))
        img = _tall_render(structured_html(q, names), SCSS, PAGE_W_MM, dpi, archive=pymupdf.Archive(tmp))
    return [(png_bytes(p), round(p.width / dpi * 25.4, 1), round(p.height / dpi * 25.4, 1))
            for p in split_pages(img, dpi)]


def mark_scheme_html(q):
    e = html.escape
    rows = ['<tr><th>Question</th><th>Answer</th><th>Marks</th></tr>']
    for p in q["parts"]:
        for i, m in enumerate(p.get("mark_points") or []):
            rows.append(f'<tr><td class="lab">{e(p["label"]) if i == 0 else ""}</td><td>{e(m)}</td>'
                        f'<td class="m">1</td></tr>')
    total = sum(p.get("marks") or 0 for p in q["parts"])
    rows.append(f'<tr><td class="lab"></td><td><b>Total</b></td><td class="m"><b>{total}</b></td></tr>')
    return "<table>" + "".join(rows) + "</table>"


def mark_scheme_pages(q, dpi=200):
    img = _tall_render(mark_scheme_html(q), MS_CSS, MS_W_MM, dpi)
    return [(png_bytes(p), round(p.width / dpi * 25.4, 1), round(p.height / dpi * 25.4, 1))
            for p in split_pages(img, dpi)]


def save_structured(q, folder, stem, prefix, dpi=200):
    """Write <stem>_1.png ... and <stem>_ms1.png ... into folder; returns (pages, ms) entries for questions.json,
    with image paths under prefix (the site path of folder)."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = {"pages": [], "ms": []}
    for kind, pages, tag in (("pages", structured_pages(q, dpi), ""), ("ms", mark_scheme_pages(q, dpi), "ms")):
        for i, (data, w, h) in enumerate(pages, 1):
            name = f"{stem}_{tag}{i}.png"
            (folder / name).write_bytes(data)
            out[kind].append({"image": f"{prefix}/{name}", "w_mm": w, "h_mm": h})
    return out["pages"], out["ms"]
