"""Add raw Cambridge past papers to an existing structured (Paper 6) bank.

Input is the "super PDF" made by scripts/apps_script/compile_papers.gs: every question paper and mark scheme
one after another, each preceded by a divider page that reads "SOURCE FILE" and then an id such as 0625_s25_qp_61.

No AI is used. For each question paper this script
  * finds where each question starts (the question number printed at the top left of its first page),
  * crops each page to its content (dropping the barcode header, page number, footer and margin text),
  * finds the question's rows in the matching mark scheme table and crops them,
  * adds the question to site/data/<bank>/questions.json in the same format the older compiled banks use.

Questions already in the bank (same paper and question number) are skipped, so it is safe to run again.
New questions have no section yet (raw papers are in exam order, not topic order). Run the tagger afterwards.

Usage:
  python scripts/ingest_papers.py --bank physics-p6 --pdf input/0625_paper6_compiled_part1.pdf
  python scripts/ingest_papers.py --bank physics-p6 --pdf ... --only 0625_s25      # a pilot: one session
  python scripts/ingest_papers.py --bank physics-p6 --pdf ... --dry-run            # report only, write nothing
"""
import argparse
import datetime as dt
import re
import sys
from collections import defaultdict

import pymupdf
from PIL import Image

from common import bank_paths, get_bank, load_config, parse_paper, save_json, to_16_grey, write_manifest

DIVIDER_RE = re.compile(r"\s*SOURCE FILE\s*\n\s*(\d{4}_[msw]\d{2}_(?:qp|ms)_\d{2})\b")
TOTAL_RE = re.compile(r"\[Total:\s*(\d+)\]")
# A mark as printed in the Marks column: "1" in Paper 6, "B1", "C1", "A2" (a type letter and the number) in Paper 4
MARK_RE = re.compile(r"^[ABCM]?(\d)$")
LABEL_RE = re.compile(r"^(\d{1,2})(?:\([a-z]+\))?(?:\([ivx]+\))?$")

# Question paper page geometry (points, A4 portrait): header (barcode, page number) above HEADER_Y,
# footer below FOOTER_Y, margin text left of LEFT_X.
HEADER_Y, FOOTER_Y, LEFT_X, RIGHT_X = 56, 795, 38, 565
PAD = 5
# The older compiled banks print question pages about 148 mm wide, but A4 papers are 180 mm wide at full size.
# The recorded print size (w_mm, h_mm) is scaled to match the old banks so mixed papers look consistent;
# the image pixels are unchanged, so they stay sharp. Mark scheme tables are landscape, so they scale a little more.
QP_SCALE, MS_SCALE = 0.82, 0.70


def part_number(path):
    m = re.search(r"(\d+)(?!.*\d)", str(path).rsplit("/", 1)[-1])
    return (int(m[1]) if m else 0, str(path))


def open_pdfs(paths, keep=None):
    """One document from one or more compiled PDFs (compile_papers.gs makes many parts for a big run). With keep,
    a function of a file id such as 0620_s25_qp_41, only the files it accepts are copied in (with their divider
    page), so the other subjects and papers in a 350 MB set never take up memory."""
    if len(paths) == 1 and keep is None:
        return pymupdf.open(paths[0])
    doc = pymupdf.open()
    for path in sorted(paths, key=part_number):          # part2 before part10
        with pymupdf.open(path) as part:
            if keep is None:
                doc.insert_pdf(part)
                continue
            for fid, (first, last) in find_files(part).items():
                if keep(fid):
                    doc.insert_pdf(part, from_page=first - 1, to_page=last)   # divider page, then the file
    return doc


def wanted_paper(bank, paper_id):
    """True when a paper id such as 0620_s25_qp_41 belongs to this bank: its subject code and paper number.
    A mega PDF holds every subject and paper type. Core and Extended papers share a bank: Paper 2 takes papers 1
    and 2 (multiple choice), Paper 4 takes papers 3 and 4 (theory), Paper 6 takes 6. Each question records its tier."""
    digits = {"2": "12", "4": "34"}.get(bank["id"][-1], bank["id"][-1])
    return paper_id.startswith(bank["code"] + "_") and paper_id.split("_")[-1][0] in digits


def find_files(doc):
    """{file id: [first page, last page]} (0-based, inclusive, divider page excluded)."""
    marks = []
    for p in doc:
        m = DIVIDER_RE.match(p.get_text()[:200])
        if m:
            marks.append((p.number, m[1]))
    out = {}
    for i, (pno, fid) in enumerate(marks):
        end = marks[i + 1][0] - 1 if i + 1 < len(marks) else len(doc) - 1
        out[fid] = (pno + 1, end)
    return out


# ---------- question papers ----------

def is_front_or_back(text):
    t = text.strip()
    return ("This document has" in t[:80] or "Permission to reproduce" in t
            or (t.count("BLANK PAGE") and len(t) < 400))


def question_start(page):
    """The question number a page opens, or None: a number at the top left, just under the header."""
    for x0, y0, x1, y1, txt, *_ in page.get_text("blocks"):
        # "1 \nA train..." normally; question 10 and up print the text on the same line: "10 Fig. 10.1 shows..."
        m = re.match(r"(\d{1,2})\s*(?:\n|$)", txt) or re.match(r"(1\d)\s+(?=[A-Z(])", txt)
        if m and x0 < 60 and HEADER_Y - 4 <= y0 <= HEADER_Y + 30:
            return int(m[1])
    return None


def split_questions(doc, first, last, warnings, label):
    """[(question number, [page numbers], total marks or None)]"""
    questions, current, expected = [], None, 1
    for pno in range(first, last + 1):
        page = doc[pno]
        text = page.get_text()
        n = question_start(page)
        # the copyright notice can share the last page with the final question, so only a page that opens no
        # question counts as a cover or back page
        if n is None and is_front_or_back(text):
            continue
        if n == expected:
            current = {"q": n, "pages": [], "text": ""}
            questions.append(current)
            expected += 1
        elif n is not None and current:
            warnings.append(f"{label}: SKIPPED - page {pno + 1} looks like the start of question {n} but question "
                            f"{expected} was expected (questions that start part-way down a page are not supported yet)")
            return []
        if current is None:
            continue   # cover or instruction page before question 1
        current["pages"].append(pno)
        current["text"] += text
    out = []
    for q in questions:
        m = TOTAL_RE.findall(q["text"])
        if m:
            total = int(m[-1])
        else:   # the planning question prints its marks as "[7]" instead of "[Total: 7]"
            parts = re.findall(r"\[(\d{1,2})\]", q["text"])
            total = sum(int(x) for x in parts) if parts else None
        out.append((q["q"], q["pages"], total))
    return out


def content_rect(page):
    """The part of a question page that holds the question."""
    zone = pymupdf.Rect(LEFT_X, HEADER_Y, RIGHT_X, FOOTER_Y)
    boxes = []
    for b in page.get_text("blocks"):
        r = pymupdf.Rect(b[:4])
        if r.intersects(zone) and r.y0 >= HEADER_Y - 1 and r.y1 <= FOOTER_Y + 1 and "DO NOT WRITE" not in b[4]:
            boxes.append(r)
    for d in page.get_drawings():
        r = d["rect"]
        if r.y0 >= HEADER_Y and r.y1 <= FOOTER_Y and r.x0 >= LEFT_X - 2 and r.x1 <= RIGHT_X + 2:
            boxes.append(r)
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"])
        if r.y0 >= HEADER_Y and r.y1 <= FOOTER_Y and r.x0 >= LEFT_X - 2:
            boxes.append(r)
    if not boxes:
        return None
    u = pymupdf.Rect(boxes[0])
    for r in boxes[1:]:
        u |= r
    u = pymupdf.Rect(max(u.x0 - PAD, LEFT_X), max(u.y0 - PAD, HEADER_Y),
                     min(u.x1 + PAD, RIGHT_X), min(u.y1 + PAD, FOOTER_Y))
    # Keep every page of a question the same width so the pages line up when stacked.
    return pymupdf.Rect(LEFT_X + 5, u.y0, RIGHT_X - 8, u.y1)


# ---------- mark schemes ----------

def page_words(page):
    """Words as [x0, y0, x1, y1, text, ...] in the page as it is displayed. Some mark schemes (June 2023 and 2024)
    are stored as portrait pages rotated 90 degrees, and PyMuPDF reports their text and lines unrotated."""
    words = page.get_text("words")
    if not page.rotation:
        return words
    out = []
    for w in words:
        r = (pymupdf.Rect(w[:4]) * page.rotation_matrix).normalize()
        out.append((r.x0, r.y0, r.x1, r.y1) + tuple(w[4:]))
    return out


def page_rects(page):
    """Rectangles of every drawing on the page, as displayed."""
    for d in page.get_drawings():
        r = d["rect"]
        yield (r * page.rotation_matrix).normalize() if page.rotation else r


def ms_table_pages(doc, first, last):
    out = []
    for pno in range(first, last + 1):
        words = page_words(doc[pno])
        head = {w[4]: w for w in words if w[1] < 75 and w[4] in ("Question", "Answer", "Marks", "Guidance")}
        if {"Question", "Answer", "Marks"} <= set(head):
            out.append((pno, head))
    return out


def row_lines(page):
    """y positions of horizontal table borders."""
    ys = set()
    for r in page_rects(page):
        if r.width > 250 and r.height < 3:
            ys.add(round((r.y0 + r.y1) / 2, 1))
    return sorted(ys)


def column_borders(page, head=None):
    """x of the table's vertical borders: [left, Question|Answer, Answer|Marks, right], or from 2026 on
    [left, Question|Answer, Answer|Marks, Marks|Guidance, right]. None if they can't be found."""
    count = defaultdict(int)
    for r in page_rects(page):
        if r.width < 3 and r.height > 10:
            count[round((r.x0 + r.x1) / 2)] += 1
    xs = sorted(x for x, n in count.items() if n >= 2)
    if len(xs) in (4, 5) and (head is None or len(xs) == 4 + ("Guidance" in head)):
        return xs
    if head is None or len(xs) < 4:
        return None
    # Extra vertical lines (a table inside an answer, say). Headings are centred in their columns, so find
    # each border from the heading words instead: first line right of "Question", last line left of "Marks",
    # first line right of "Marks" (when a Guidance column follows).
    q_a = min((x for x in xs if x > head["Question"][2]), default=None)
    a_m = max((x for x in xs if x <= head["Marks"][0]), default=None)
    out = [xs[0], q_a, a_m]
    if "Guidance" in head:
        out.append(min((x for x in xs if x >= head["Marks"][2]), default=None))
    out.append(xs[-1])
    return out if None not in out and out == sorted(out) else None


def ms_segments(doc, first, last, warn):
    """{question number: [(page number, Rect, marks found in the Marks column)]} in page order."""
    out = defaultdict(list)
    prev_q = None
    for pno, head in ms_table_pages(doc, first, last):
        page = doc[pno]
        words = page_words(page)
        lines = row_lines(page)
        cols = column_borders(page, head)
        if cols is None:
            warn.append(f"mark scheme page {pno + 1}: table borders not found, column positions guessed")
            cols = [page.rect.x0 + 40, head["Question"][2] + 16, head["Marks"][0] - 8, page.rect.x1 - 40]
        qx1, mx0 = cols[1] - 2, cols[2] + 2                # Question column ends / Marks column starts
        mx1 = cols[3] + 2 if len(cols) == 5 else page.rect.x1   # ... and ends (a Guidance column may follow)
        header_bottom = head["Marks"][3] + 4
        labels = sorted(((w[1], w[4]) for w in words if w[0] < qx1 and w[1] > header_bottom
                         and LABEL_RE.match(w[4])), key=lambda t: t[0])
        foot = [w[1] for w in words if w[4] == "©" and w[1] > page.rect.height * 0.85]
        footer_y = min(foot) if foot else page.rect.height - 40
        borders = [y for y in lines if y < footer_y - 2]
        bottom = max(borders) + 1 if borders else footer_y - 6
        table_top = min([y for y in borders if y < header_bottom + 6] or [header_bottom - 16]) - 1

        def snap(y):   # the border just above a row's text
            above = [b for b in borders if b <= y + 1]
            return (max(above) - 0.5) if above else y - 6

        starts = []
        if not labels or snap(labels[0][0]) > header_bottom + 14:
            if prev_q is not None:                      # rows carried over from the previous page
                starts.append((table_top, prev_q))
        for y, lab in labels:
            starts.append((snap(y), int(LABEL_RE.match(lab)[1])))
        # merge consecutive starts of the same question
        merged = []
        for y, q in starts:
            if merged and merged[-1][1] == q:
                continue
            merged.append((y, q))
        for i, (y0, q) in enumerate(merged):
            y1 = merged[i + 1][0] if i + 1 < len(merged) else bottom
            # the first block on a page keeps the table's header row so the crop reads on its own
            top = table_top if i == 0 else y0
            rect = pymupdf.Rect(cols[0] - 3, top, cols[-1] + 3, y1 + 1)
            marks = [int(m[1]) for w in words if mx0 <= w[0] < mx1 and (m := MARK_RE.match(w[4]))
                     and y0 - 1 <= w[1] <= y1
                     and w[1] > header_bottom]
            out[q].append((pno, rect, marks))
        if merged:
            prev_q = merged[-1][1]
    return out


# ---------- rendering ----------

def render(doc, pno, rect, dpi, path, scale):
    pix = doc[pno].get_pixmap(clip=rect, dpi=dpi)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    img = to_16_grey(img)  # 16 shades of grey: about a third of the size, same look (see common.py)
    img.save(path, optimize=True)
    return {"w_mm": round(img.width / dpi * 25.4 * scale, 1), "h_mm": round(img.height / dpi * 25.4 * scale, 1)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True, help="a structured bank, e.g. physics-p6")
    ap.add_argument("--pdf", required=True, nargs="+", help="the compiled super PDF (all parts, if there are several)")
    ap.add_argument("--only", help="only paper ids starting with this, e.g. 0625_s25")
    ap.add_argument("--dry-run", action="store_true", help="report what would be added; write nothing")
    args = ap.parse_args()

    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    if bank["kind"] != "structured":
        sys.exit(f"{args.bank} is not a structured bank")
    paths = bank_paths(cfg, bank["id"])
    dpi = cfg["render_dpi"]
    prefix, folder = paths["image_prefix"], paths["images"]

    existing = {"questions": [], "sections": [], "chapters": []}
    if paths["questions"].exists():
        import json
        existing = json.loads(paths["questions"].read_text())
    have = {(r["paper"], r["q"]) for q in existing["questions"] for r in q.get("refs", [])}
    sn = max([r["sn"] for q in existing["questions"] for r in q.get("refs", [])] or [0])

    doc = open_pdfs(args.pdf, lambda fid: wanted_paper(bank, fid))
    files = find_files(doc)
    papers = sorted(f for f in files if "_qp_" in f and wanted_paper(bank, f)
                    and (not args.only or f.startswith(args.only)))
    print(f"{', '.join(args.pdf)}: {len(doc)} pages, {len(files)} source files, {len(papers)} question papers to read")

    warnings, added, skipped = [], [], 0
    chrono = lambda f: (int(f.split("_")[1][1:3]), "msw".index(f.split("_")[1][0]), f)
    if not args.dry_run:
        folder.mkdir(parents=True, exist_ok=True)

    for qp_id in sorted(papers, key=chrono):
        meta = parse_paper(qp_id)
        ms_id = qp_id.replace("_qp_", "_ms_")
        qs = split_questions(doc, *files[qp_id], warnings, qp_id)
        segs = ms_segments(doc, *files[ms_id], warnings) if ms_id in files else {}
        if ms_id not in files:
            warnings.append(f"{qp_id}: no mark scheme in the PDF")
        print(f"  {qp_id}: {len(qs)} questions, mark scheme rows for questions {sorted(segs)}")
        for q, pages, total in qs:
            ref = f"{qp_id} Q{q}"
            if (qp_id, q) in have:
                skipped += 1
                continue
            sn += 1
            qimgs, ok = [], True
            for k, pno in enumerate(pages, 1):
                rect = content_rect(doc[pno])
                if rect is None:
                    warnings.append(f"{ref}: page {pno + 1} looks empty, left out")
                    continue
                name = f"{sn}_{k}.png"
                if not args.dry_run:
                    info = render(doc, pno, rect, dpi, folder / name, QP_SCALE)
                else:
                    info = {"w_mm": 0, "h_mm": 0}
                qimgs.append({"image": f"{prefix}/{name}", **info})
            mimgs, mark_sum = [], 0
            for k, (pno, rect, marks) in enumerate(segs.get(q, []), 1):
                name = f"{sn}_ms{k}.png"
                info = render(doc, pno, rect, dpi, folder / name, MS_SCALE) if not args.dry_run else {"w_mm": 0, "h_mm": 0}
                mimgs.append({"image": f"{prefix}/{name}", **info})
                mark_sum += sum(marks)
            if not mimgs:
                status = "missing"
                warnings.append(f"{ref}: no mark scheme rows found")
            else:
                status = "ok"
                if total is not None and mark_sum != total and meta["component"] // 10 != 4:
                    warnings.append(f"{ref}: mark scheme marks add up to {mark_sum}, paper says [Total: {total}] - check")
            if total is None:
                warnings.append(f"{ref}: no [Total: n] line found (cannot cross-check marks)")
            added.append({
                "id": f'{bank.get("id_prefix", "p6-")}{sn}',
                "pages": qimgs, "ms": mimgs, "ms_status": status,
                "chapter": None, "section": None,
                "levels": [] if meta["level"] == "both" else [meta["level"]], "answer": None,
                "refs": [{"sn": sn, "q": q, **meta}],
            })
        extra = sorted(set(segs) - {q for q, _, _ in qs})
        if extra:
            warnings.append(f"{ms_id}: mark scheme has rows for questions {extra} that were not found in the paper")

    print(f"\nAdded {len(added)} questions, skipped {skipped} already in the bank, {len(warnings)} warnings")
    for w in warnings:
        print("  !", w)
    if args.dry_run or not added:
        return
    existing["questions"] += added
    existing["generated"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    save_json(paths["questions"], existing, compact=True)
    save_json(paths["data"] / "ingest_review.json",
              {"generated": existing["generated"], "added": len(added), "warnings": warnings})
    write_manifest(cfg)
    print(f"Saved {paths['questions']}")


if __name__ == "__main__":
    main()
