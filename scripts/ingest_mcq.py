"""Add raw Cambridge multiple-choice papers (Paper 2) to an existing MCQ bank.

Same input as scripts/ingest_papers.py: the "super PDF" made by scripts/apps_script/compile_papers.gs (set
componentDigit to "2"). No AI is used. For each question paper this script
  * finds each of the 40 questions by its number at the top left (several questions share a page),
  * crops every question to its own greyscale image (200 dpi, 16 shades, like the older images),
  * reads the answer letter for each question from the answer-key table in the matching mark scheme,
  * adds the question to site/data/<bank>/questions.json in the format the older MCQ bank uses.

Questions already in the bank (same paper and question number) are skipped, so it is safe to run again.
New questions have no topic section yet (raw papers are in exam order). Run placement, then tagging:
workflow "2b" with mode place, then mode tag.

Usage:
  python scripts/ingest_mcq.py --bank physics-p2 --pdf input/0625_paper2_compiled_part1.pdf
  python scripts/ingest_mcq.py --bank physics-p2 --pdf ... --only 0625_s25      # a pilot: one session
  python scripts/ingest_mcq.py --bank physics-p2 --pdf ... --dry-run            # report only, write nothing
"""
import argparse
import datetime as dt
import json
import re
import sys

import pymupdf
from PIL import Image

from common import bank_paths, get_bank, load_config, parse_paper, save_json, to_16_grey, write_manifest
from ingest_papers import find_files, is_front_or_back, open_pdfs, wanted_paper

QUESTIONS = 40
LEFT_X, RIGHT_X = 38, 566
HEADER_Y = 45            # page number and barcode sit above this
START_RE = re.compile(r"^(\d{1,2})\s*\n")
KEY_RE = re.compile(r"(?<!\d)(\d{1,2})\s*\n\s*([ABCD])\s*\n\s*1\s*(?:\n|$)")


def question_starts(page):
    """[(question number, y of its top)] for every question number printed in the left margin, top to bottom.
    (Block text is unreliable here: a question's number can be merged into the block above it, so use words.)"""
    out = []
    for x0, y0, x1, y1, text, *_ in page.get_text("words"):
        if x0 < 66 and x1 < 72 and y0 > HEADER_Y and re.fullmatch(r"\d{1,2}", text):
            out.append((int(text), y0))
    return sorted(out, key=lambda t: t[1])


def footer_y(page):
    """Top of the copyright line at the foot of the page."""
    ys = [b[1] for b in page.get_text("blocks") if "©" in b[4] and b[1] > page.rect.height * 0.8]
    return min(ys) - 2 if ys else page.rect.height - 40


def has_content(page, y0, y1):
    """True when there is something printed (text, picture or line) between y0 and y1 on the page."""
    for b in page.get_text("blocks"):
        if b[1] >= y0 - 1 and b[3] <= y1 + 1 and b[4].strip() and "©" not in b[4] and "Turn over" not in b[4]:
            return True
    return False


def split_paper(doc, first, last, warn, label):
    """{question number: [(page number, y0, y1)]} for pages first..last."""
    out, expected, current = {}, 1, None
    for pno in range(first, last + 1):
        page = doc[pno]
        starts = question_starts(page)
        if not starts and is_front_or_back(page.get_text()):
            continue                       # cover, blank page or copyright page: not part of any question
        bottom = footer_y(page)
        # the part of the page above the first question belongs to the question carried over from the last page
        top_end = starts[0][1] if starts else bottom
        if current and has_content(page, HEADER_Y, top_end - 3):
            out[current].append((pno, HEADER_Y, top_end - 3))
        for i, (n, y0) in enumerate(starts):
            if n != expected:
                warn.append(f"{label}: page {pno + 1} shows question {n} where {expected} was expected; ignored")
                continue
            y1 = starts[i + 1][1] - 3 if i + 1 < len(starts) else bottom
            out[n] = [(pno, y0 - 3, y1)]
            current, expected = n, expected + 1
    return out


def answer_key(doc, first, last):
    text = "\n".join(doc[p].get_text() for p in range(first, last + 1))
    return {int(n): letter for n, letter in KEY_RE.findall(text)}


def render(doc, segments, dpi, path):
    """Render each page's part of a question and stack the parts; return (width mm, height mm)."""
    parts = []
    for pno, y0, y1 in segments:
        clip = pymupdf.Rect(LEFT_X, y0, RIGHT_X, y1) & doc[pno].rect
        pix = doc[pno].get_pixmap(dpi=dpi, clip=clip, colorspace=pymupdf.csGRAY, alpha=False)
        img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        parts.append(trim(img))
    if len(parts) == 1:
        img = parts[0]
    else:
        gap = int(dpi * 0.1)
        img = Image.new("L", (max(p.width for p in parts), sum(p.height for p in parts) + gap * (len(parts) - 1)), 255)
        y = 0
        for p in parts:
            img.paste(p, (0, y))
            y += p.height + gap
    img = to_16_grey(img)
    if path:
        img.save(path, optimize=True)
    return round(img.width / dpi * 25.4, 1), round(img.height / dpi * 25.4, 1)


def trim(img, pad=8, threshold=200):
    """Crop away the white border, keeping a small margin (the older images are trimmed the same way)."""
    mask = img.point(lambda v: 255 if v < threshold else 0)
    box = mask.getbbox()
    if not box:
        return img
    x0, y0, x1, y1 = box
    return img.crop((max(0, x0 - pad), max(0, y0 - pad), min(img.width, x1 + pad), min(img.height, y1 + pad)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True, help="an MCQ bank, e.g. physics-p2")
    ap.add_argument("--pdf", required=True, nargs="+", help="the compiled super PDF (all parts, if there are several)")
    ap.add_argument("--only", help="only paper ids starting with this, e.g. 0625_s25")
    ap.add_argument("--dry-run", action="store_true", help="report what would be added; write nothing")
    args = ap.parse_args()

    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    if bank["kind"] != "mcq":
        sys.exit(f"{args.bank} is not an MCQ bank (use ingest_papers.py for structured banks)")
    paths = bank_paths(cfg, bank["id"])
    dpi = cfg["render_dpi"]
    folder, prefix = paths["images"], paths["image_prefix"]

    existing = json.loads(paths["questions"].read_text())
    have = {(r["paper"], r["q"]) for q in existing["questions"] for r in q.get("refs", [])}
    sn = max([r["sn"] for q in existing["questions"] for r in q.get("refs", [])] or [0])

    doc = open_pdfs(args.pdf, lambda fid: wanted_paper(bank, fid))
    files = find_files(doc)
    papers = sorted((f for f in files if "_qp_" in f and wanted_paper(bank, f)
                     and (not args.only or f.startswith(args.only))),
                    key=lambda f: (int(f.split("_")[1][1:3]), "msw".index(f.split("_")[1][0]), f))
    print(f"{', '.join(args.pdf)}: {len(doc)} pages, {len(files)} source files, {len(papers)} question papers to read")
    if not args.dry_run:
        folder.mkdir(parents=True, exist_ok=True)

    warnings, added, skipped = [], [], 0
    for qp_id in papers:
        meta = parse_paper(qp_id)
        ms_id = qp_id.replace("_qp_", "_ms_")
        segs = split_paper(doc, *files[qp_id], warnings, qp_id)
        key = answer_key(doc, *files[ms_id]) if ms_id in files else {}
        if ms_id not in files:
            warnings.append(f"{qp_id}: no mark scheme in the PDF, so no answers")
        print(f"  {qp_id}: {len(segs)} questions, {len(key)} answers")
        if len(segs) != QUESTIONS:
            warnings.append(f"{qp_id}: found {len(segs)} questions, expected {QUESTIONS}")
        if key and len(key) != QUESTIONS:
            warnings.append(f"{ms_id}: found {len(key)} answers, expected {QUESTIONS}")
        for q in sorted(segs):
            if (qp_id, q) in have:
                skipped += 1
                continue
            text = " ".join(doc[pno].get_text(clip=pymupdf.Rect(LEFT_X, y0, RIGHT_X, y1)) for pno, y0, y1 in segs[q])
            if "has been removed from the question paper" in text:
                warnings.append(f"{qp_id} Q{q}: the exam board removed this question; left out")
                continue
            sn += 1
            name = f"{sn}.png"
            w_mm, h_mm = render(doc, segs[q], dpi, None if args.dry_run else folder / name)
            answer = key.get(q)
            if answer is None and key:
                warnings.append(f"{qp_id} Q{q}: no answer found in the mark scheme")
            added.append({
                "id": f"q{sn}", "image": f"{prefix}/{name}", "w_mm": w_mm, "h_mm": h_mm,
                "chapter": None, "section": None, "levels": [meta["level"]], "answer": answer,
                "refs": [{"sn": sn, "q": q, **meta, "answer": answer}],
            })

    print(f"\nAdded {len(added)} questions, skipped {skipped} already in the bank, {len(warnings)} warnings")
    for w in warnings:
        print("  !", w)
    if args.dry_run or not added:
        return
    existing["questions"] += added
    existing["generated"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    save_json(paths["questions"], existing, compact=True)
    write_manifest(cfg)
    print(f"Saved {paths['questions']}")


if __name__ == "__main__":
    main()
