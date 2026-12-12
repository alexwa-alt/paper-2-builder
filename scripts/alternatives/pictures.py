"""Questions whose picture code cannot redraw (a cliff, a trolley on a slope, a ray diagram ...), made rewritable in two ways
(PLAN-alternative-structured.md, "Parked ideas"):

  keep   the picture shows no numbers (its description has no digits): the AI rewrites the numbers or the context in the text and the
         ORIGINAL picture is printed unchanged. The picture is cropped out of the question page once: the AI is asked where each figure
         is on the page (a box), code trims the box to the white space around the drawing, and the crop is saved as a public PNG
         (site/data/<subject>/<paper>/figures/<question>-<n>.png; the picture is already public in the past paper).
  words  the picture carries numbers (a height marked 15 m): the picture is left out and the AI writes everything it showed into the
         text, with the new values. Nothing printed can then contradict a number that was drawn on the picture.

A question is `keep` or `words` only when every figure is of kind "other" and the picture is not something to be measured or drawn on.
"""
import json
import re
from pathlib import Path

from pydantic import BaseModel, Field

from .structured_audit import REDRAWABLE, classify

ROOT = Path(__file__).resolve().parent.parent.parent
SITE = ROOT / "site"
MAX_FIGURES = 4
DIGIT = re.compile(r"\d")
MEASURE = re.compile(r"\b(protractor|ruler|to scale|scale drawing|micrometer|vernier|squared paper|graph paper|axes|photograph|photo)\b", re.I)
ON_PICTURE = re.compile(r"\b(draw|sketch|complete|add|label|mark|continue|construct|trace|extend|shade|show)\b[^.?]{0,80}\b(on|in|to) (the )?(Fig|diagram|picture|figure)", re.I)


NOT_TO_SCALE = re.compile(r"\(?\bnot (?:drawn )?to scale\b\)?", re.I)
INCOMPLETE = re.compile(r"\b(incomplete|unfinished)\b", re.I)


def _measured(desc):
    """True if a picture is something to be measured (a ruler, a protractor, a scale drawing ...). The caption "not to scale" says the
    opposite (nothing is to be measured), so it does not count."""
    return bool(MEASURE.search(NOT_TO_SCALE.sub(" ", desc)))


def fig_modes(record):
    """For a record with several kinds of picture: what is done with each figure, in order: "draw" (a graph, circuit or scale the AI
    specifies and code redraws), "keep" (a picture with no numbers: printed unchanged) or "words" (a picture with numbers: left out and
    put into words)."""
    _, kinds = classify(record)
    return ["draw" if k in REDRAWABLE else ("words" if DIGIT.search(f.get("description", "")) else "keep")
            for k, f in zip(kinds, record.get("figures") or [])]


def mode(record):
    """"keep", "words", "mixed" or None for an enriched.json record (see the module text). "mixed": some figures the code redraws and
    some it cannot (each is drawn, kept or put into words, see fig_modes)."""
    cls, kinds = classify(record)
    figs = record.get("figures") or []
    if cls != "C" or not figs or len(figs) > MAX_FIGURES:
        return None
    descs = [f.get("description", "") for f in figs]
    others = [d for d, k in zip(descs, kinds) if k not in REDRAWABLE]
    if any(_measured(d) for d in others):
        return None
    on = any(ON_PICTURE.search(p.get("text", "")) for p in record.get("parts") or [])
    if len(others) < len(descs):                 # mixed
        if any(INCOMPLETE.search(d) for d, k in zip(descs, kinds) if k in REDRAWABLE):
            return None                          # a part-built circuit for the student to finish cannot be redrawn from numbers
        if on and any(DIGIT.search(d) for d in others):
            return None
        return "mixed"
    if any(DIGIT.search(d) for d in descs):
        return None if on else "words"          # a picture with numbers is left out: the student cannot draw on a picture that is not there
    return "keep"


def keep_idx(prep):
    """The 1-based numbers of the original's figures whose picture is cut out and printed unchanged."""
    if prep.get("mode") == "keep":
        return list(range(1, len(prep.get("figures") or []) + 1))
    return [k for k, m in enumerate(prep.get("fig_modes") or [], 1) if m == "keep"]


def attach(prep, bank_dir, qid, question):
    """Say where a question's page images and its crop folder are (relative to the repository), so ensure() can find them."""
    if not keep_idx(prep):
        return prep
    prep["_src"] = {"qid": qid, "dir": str(Path(bank_dir).resolve().relative_to(ROOT)),
                    "pages": [{"image": p["image"], "w_mm": p.get("w_mm", 0), "h_mm": p.get("h_mm", 0)} for p in (question or {}).get("pages") or []]}
    return prep


class Box(BaseModel):
    n: int = Field(description="the figure number, 1 for the first figure listed")
    page: int = Field(description="which of the page images it is on, 1 for the first image")
    x0: float = Field(description="left edge of the drawing, as a fraction of the page width (0 to 1)")
    y0: float = Field(description="top edge, as a fraction of the page height (0 to 1)")
    x1: float = Field(description="right edge, as a fraction of the page width")
    y1: float = Field(description="bottom edge, as a fraction of the page height")


class Boxes(BaseModel):
    figures: list[Box]


BOX_RULES = ("You are shown the page image(s) of one exam question. For each figure listed, give the box that contains ONLY the drawing "
             "(the diagram itself with its labels and arrows): not the question text above or below it, not the caption 'Fig. 1.1', and not the "
             "answer lines. Coordinates are fractions of the page image: x0 left, y0 top, x1 right, y1 bottom, each between 0 and 1. "
             "A little spare white space around the drawing is fine.")


def _paths(src, k):
    d = ROOT / src["dir"] / "figures"
    return d / f"{src['qid']}-{k}.png", d / f"{src['qid']}-{k}.json"


def snap(img, box, margin=6):
    """Pixel box (l, t, r, b) for a fractional `box` on a grayscale PIL image: grown outwards while its edge cuts through ink (up to 8%
    of the page), then trimmed to the ink plus a small margin. Returns None if the result is not plausibly one drawing."""
    import numpy as np
    a = np.asarray(img.convert("L")) < 200
    h, w = a.shape
    l, t, r, b = (int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h))
    l, t, r, b = max(0, l), max(0, t), min(w, max(r, l + 8)), min(h, max(b, t + 8))
    grow, band = int(0.08 * max(w, h)), 18
    # a side grows while ink touches it or lies within `band` pixels beyond it (a label a little below the drawing is part of it)
    for _ in range(grow // 3):
        moved = False
        if t > 0 and a[max(0, t - band):t + 1, l:r].any():
            t -= 3; moved = True
        if b < h and a[b - 1:min(h, b + band), l:r].any():
            b += 3; moved = True
        if l > 0 and a[t:b, max(0, l - band):l + 1].any():
            l -= 3; moved = True
        if r < w and a[t:b, r - 1:min(w, r + band)].any():
            r += 3; moved = True
        l, t, r, b = max(0, l), max(0, t), min(w, r), min(h, b)
        if not moved:
            break
    ink = a[t:b, l:r]
    if not ink.any():
        return None
    rows, cols = np.where(ink.any(axis=1))[0], np.where(ink.any(axis=0))[0]
    l, r = l + cols[0] - margin, l + cols[-1] + 1 + margin
    t, b = t + rows[0] - margin, t + rows[-1] + 1 + margin
    l, t, r, b = max(0, l), max(0, t), min(w, r), min(h, b)
    if (r - l) * (b - t) > 0.7 * w * h or (r - l) < 0.08 * w or (b - t) < 0.04 * h:
        return None
    return l, t, r, b


def ensure(engine, prep):
    """Crops of the original's pictures for a `keep` question (made once: files in the bank's figures folder), as figure specs in
    prep["pictures"]. Returns True when every picture is ready; False (and prep["picture_problem"]) when one could not be cropped."""
    idx = keep_idx(prep)
    if not idx:
        prep.setdefault("pictures", [])
        return True
    if "pictures" in prep:
        return bool(prep["pictures"])
    src, descs = prep.get("_src"), prep.get("figures") or []
    if not src or not src["pages"]:
        prep["picture_problem"] = "no page image for the question"
        return False
    todo = [k for k in idx if not all(p.exists() for p in _paths(src, k))]
    if todo:
        from PIL import Image
        pages = [Image.open(SITE / p["image"]) for p in src["pages"]]
        listing = "\n".join(f"Figure {k}: {d}" for k, d in enumerate(descs, 1) if k in todo)
        contents = [BOX_RULES, *[engine.upload(str(SITE / p["image"]), "image/png") for p in src["pages"]], "FIGURES\n" + listing]
        got = engine.ask(contents, Boxes)
        done = set()
        for b in got.figures:
            if b.n not in todo or not 1 <= b.page <= len(pages) or b.n in done:
                continue
            img, meta = pages[b.page - 1], src["pages"][b.page - 1]
            px = snap(img, (b.x0, b.y0, b.x1, b.y1))
            if px is None:
                continue
            png, js = _paths(src, b.n)
            png.parent.mkdir(parents=True, exist_ok=True)
            crop = img.convert("RGB").crop(px)
            crop.save(png, optimize=True)
            w_mm = round((px[2] - px[0]) / img.width * (meta.get("w_mm") or img.width * 25.4 / 150), 1)
            js.write_text(json.dumps({"w_mm": w_mm, "h_mm": round(w_mm * crop.height / crop.width, 1), "page": b.page}), encoding="utf-8")
            done.add(b.n)
    specs = []
    for k, d in enumerate(descs, 1):
        if k not in idx:
            continue
        png, js = _paths(src, k)
        if not (png.exists() and js.exists()):
            prep["picture_problem"] = f"the picture of Fig. {k} could not be cut out of the page"
            return False
        m = json.loads(js.read_text(encoding="utf-8"))
        specs.append({"kind": "keep", "source": k, "image": png.relative_to(ROOT).as_posix(), "w_mm": m["w_mm"], "h_mm": m["h_mm"], "description": d})
    prep["pictures"] = specs
    return True
