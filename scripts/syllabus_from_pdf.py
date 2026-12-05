"""Read a Cambridge IGCSE syllabus PDF's learning objectives straight from its layout (no AI needed), and
optionally start an AI-only question bank for that subject.

The subject content pages have topic headings ("3  Stoichiometry"), subtopic headings ("3.1  Formulae") and
numbered points in two columns: Core on the left, Supplement on the right. This writes the subject's
syllabus.json in the same shape tag.py makes it with Gemini, so tagging and the generator treat it the same way.

  python scripts/syllabus_from_pdf.py chemistry                     # writes site/data/chemistry/syllabus.json
  python scripts/syllabus_from_pdf.py chemistry --start-ai-bank p2  # and an empty AI-only Paper 2 bank

An AI-only bank has no past papers: its questions.json lists the topics and subtopics but no questions, and it
fills up as teachers approve AI-written questions (README, "Generating questions").
"""
import argparse
import re
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, SITE, bank_paths, get_bank, load_config, load_json, save_json, write_manifest  # noqa: E402

TOPIC = re.compile(r"^(\d{1,2})\t\s*(.+)$", re.S)
SUBTOPIC = re.compile(r"^(\d{1,2}\.\d{1,2})\t\s*(.+)$", re.S)
POINT = re.compile(r"^(\d{1,2})\t\s*(.+)$", re.S)
SUPPLEMENT_X = 300        # points that start right of this (in points from the left edge) are Supplement
LEFT_X = 70               # headings and Core points start left of this
MAX_TEXT = 600


def clean(t):
    t = t.replace("\x07", "").replace(" ", " ")
    t = re.sub(r"(?:\b[A-Z]\b\s+){5,}", " ", t + " ")     # letters of drawn structural formulae
    return re.sub(r"\s+", " ", t).strip()


def blocks(pdf):
    """Text blocks of the subject content pages in reading order, split so each starts at most one point."""
    out = []
    for page in pdf:
        if "Subject content" not in page.get_text()[:300]:
            continue
        h = page.rect.height
        for x0, y0, x1, y1, text, *_ in page.get_text("blocks"):
            if 60 < y0 < h - 40:                               # skip the running header and footer
                out += [(x0, part) for part in re.split(r"\n(?=\d{1,2}\t)", text)]
    return out


def read(pdf_path):
    pdf = pymupdf.open(pdf_path)
    bl = blocks(pdf)
    chapters, sections, objectives = [], [], []
    sec, last = None, {"core": None, "supplement": None}
    for k, (x0, text) in enumerate(bl):
        tc = clean(text)
        if not tc or tc in ("Core", "Supplement", "Core Supplement") or tc.lower().startswith("continued"):
            continue
        nxt = next((t for _, t in bl[k + 1:k + 4] if clean(t) not in ("Core", "Supplement")), "")
        col = "supplement" if x0 >= SUPPLEMENT_X else "core"
        m = TOPIC.match(text)
        if m and x0 < LEFT_X and re.match(re.escape(m.group(1)) + r"\.1\t", nxt):
            chapters.append({"num": int(m.group(1)), "title": clean(m.group(2))})
            sec = None
            continue
        m = SUBTOPIC.match(text)
        if m and x0 < LEFT_X and chapters:
            if any(x["code"] == m.group(1) for x in sections):   # "... continued" on the next page
                sec = m.group(1)
                continue
            sec = m.group(1)
            sections.append({"code": sec, "title": clean(m.group(2)), "chapter": int(sec.split(".")[0])})
            last = {"core": None, "supplement": None}
            continue
        m = POINT.match(text)
        if m and sec and (x0 < LEFT_X or SUPPLEMENT_X <= x0 < SUPPLEMENT_X + 15):
            o = {"code": f"{sec}.{m.group(1)}", "section": sec, "level": col, "text": clean(m.group(2))}
            objectives.append(o)
            last[col] = o
            continue
        if sec and last[col]:                                  # sub-points (a), (b)... and wrapped lines
            last[col]["text"] += " " + tc
    seen = set()
    for o in objectives:
        if o["code"] in seen:                                  # numbering restarted for Supplement
            o["code"] += "s"
        seen.add(o["code"])
        o["text"] = clean(o["text"])
        o["text"] = o["text"] if len(o["text"]) <= MAX_TEXT else o["text"][:MAX_TEXT - 1].rsplit(" ", 1)[0] + "…"
    order = lambda o: [int(x) for x in re.findall(r"\d+", o["code"])]
    objectives.sort(key=order)
    return chapters, sections, objectives


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("subject")
    ap.add_argument("--start-ai-bank", metavar="BANK", help="also start an empty AI-only bank, e.g. p2")
    args = ap.parse_args(argv)
    cfg = load_config()
    subject = cfg["subjects"][args.subject]
    chapters, sections, objectives = read(ROOT / subject["syllabus"]["pdf"])
    if not (chapters and sections and objectives):
        sys.exit("Could not read the subject content from the syllabus PDF.")
    path = SITE / subject["data_root"] / "syllabus.json"
    save_json(path, {
        "objectives": objectives, "chapters_done": [c["num"] for c in chapters], "complete": True,
        "outline": {"chapters": chapters, "sections": [{"code": s["code"], "title": s["title"]} for s in sections]},
        "source": f'read from {subject["syllabus"]["pdf"]} by scripts/syllabus_from_pdf.py'})
    print(f"{path.relative_to(ROOT)}: {len(chapters)} topics, {len(sections)} subtopics, {len(objectives)} objectives")
    if args.start_ai_bank:
        bank_id = f"{args.subject}-{args.start_ai_bank}"
        bank = get_bank(cfg, bank_id)
        if not bank.get("ai_only"):
            sys.exit(f"Set ai_only: true for {bank_id} in config.yaml first.")
        qpath = bank_paths(cfg, bank_id)["questions"]
        old = load_json(qpath)
        if old and old.get("questions"):
            sys.exit(f"{bank_id} already has questions: not touching it.")
        save_json(qpath, {"bank": bank_id, "subject": args.subject, "label": bank["label"], "kind": bank["kind"],
                          "ai_only": True, "chapters": chapters, "sections": sections, "questions": []})
        write_manifest(cfg)
        print(f"{qpath.relative_to(ROOT)}: empty AI-only bank started")


if __name__ == "__main__":
    main()
