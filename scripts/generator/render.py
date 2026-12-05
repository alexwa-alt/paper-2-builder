"""Draw an approved question as a PNG in the same style as the images extract.py cuts from past papers (stem, an
optional table, then bold A-D options; greyscale, no question number), so the website and its PDF builder need
no changes to show it."""
import html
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
