"""Method questions: the Paper 6 questions that ask the student to plan an experiment and write a method. They are one big
question with no parts, usually 6 or 7 marks.

The rule (the single source of truth for the website and for the AI jobs):
  - the bank is a practical structured bank (Paper 6), not a theory one;
  - the question's text version (enriched.json) has exactly one part (no (a), (b), ...);
  - its marks are within config.yaml `method_questions: marks` (6 to 8);
  - it has page images and a mark scheme (the website prints both).

This replaces an older guess from the skill tags (planning, and none of readings, graphs or calculations), which missed
real method questions that carry an extra tag and counted multi-part Biology questions of up to 22 marks.

scripts/method_questions.py writes the list for each bank to site/data/<bank>/method.json (ids only, so it is safe in a public
repository); the website reads it (site/app.js sets q.method) and alternatives.js swaps a method question for another one
with no AI, within one mark. The AI jobs leave method questions out (swap_ids), since rewriting them would add nothing.
tests/test_alternatives_methods.py fails if the checked-in lists are out of date."""
import json

from common import bank_paths, iter_banks, load_config, load_json

DEFAULT_MARKS = (6, 8)


def rule(cfg):
    """(lowest marks, highest marks) of a method question."""
    m = (cfg.get("method_questions") or {}).get("marks") or DEFAULT_MARKS
    return int(m[0]), int(m[1])


def is_practical(bank):
    """A Paper 6 style bank: structured, and not the theory one."""
    return bank.get("kind") == "structured" and bank.get("focus") != "theory"


def marks_of(rec, tag):
    """The question's marks: the tag's total when it has one, else the total of the parts in the text version."""
    if tag and tag.get("status") == "done" and tag.get("marks"):
        return tag["marks"]
    return sum(p.get("marks") or 0 for p in (rec or {}).get("parts") or [])


def is_method(rec, tag, question, marks_range=DEFAULT_MARKS):
    """rec: the question's text version from enriched.json (None if it has none); tag: its tag; question: its questions.json entry."""
    if not rec or len(rec.get("parts") or []) != 1:
        return False
    lo, hi = marks_range
    return bool(lo <= marks_of(rec, tag) <= hi and question.get("pages") and question.get("ms"))


def method_marks(cfg, bank):
    """{id: marks} of every method question in the bank ({} for a bank that has none by definition)."""
    if not is_practical(dict(iter_banks(cfg)).get(bank, {})):
        return {}
    paths = bank_paths(cfg, bank)
    raw = load_json(paths["tags"], {})
    tags = raw.get("tags", raw) if isinstance(raw, dict) else {}
    enriched = load_json(paths["data"] / "enriched.json", {})
    out = {}
    for q in load_json(paths["questions"], {"questions": []})["questions"]:
        if is_method(enriched.get(q["id"]), tags.get(q["id"]), q, rule(cfg)):
            out[q["id"]] = marks_of(enriched[q["id"]], tags.get(q["id"]))
    return out


def swap_ids(cfg, bank):
    """Ids of method questions that have at least one stand-in (another method question within one mark) in the same bank.
    A method question with no stand-in is NOT listed, so it can still be rewritten by the AI."""
    marks = method_marks(cfg, bank)
    return {i for i, m in marks.items() if any(j != i and abs(n - m) <= 1 for j, n in marks.items())}


def path(cfg, bank):
    return bank_paths(cfg, bank)["data"] / "method.json"


def build(cfg, bank):
    lo, hi = rule(cfg)
    return {"version": 1,
            "rule": f"one part, {lo} to {hi} marks, with page images and a mark scheme",
            "questions": sorted(method_marks(cfg, bank))}


def banks(cfg):
    return [b for b, info in iter_banks(cfg) if is_practical(info)]


def write_all(cfg=None):
    cfg = cfg or load_config()
    for bank in banks(cfg):
        p = path(cfg, bank)
        text = json.dumps(build(cfg, bank), indent=0) + "\n"
        if not p.exists() or p.read_text() != text:
            p.write_text(text)
        print(f"{bank}: {len(json.loads(text)['questions'])} method questions -> {p.name}")
