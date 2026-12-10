"""One uniform record for any question the builder may use, whichever file holds its text.

Sources, per bank (all inside site/data/):
  past      questions.json + tags.json (+ enriched.json for Paper 4 and 6 past papers: workflow 2c)
  released  generated.json: AI-written questions students can see (text in tag.text, or text_version for structured ones)
  reserved  staff/private/<bank>.enc: AI-written, staff only (needs the staff password to open)

An Item is a plain dict:
  id, bank, source ('past' | 'released' | 'reserved'), kind ('mcq' | 'structured'), section, chapter,
  marks (a multiple-choice question is 1), difficulty (1 to 3, or None), type (e.g. 'calculation', 'graphs, tables'),
  subpoints (syllabus codes), text (the question as the student reads it), answer (the answer letter, MCQ only),
  scheme (the mark scheme as text, structured only), quality ('full' | 'summary'), warnings (strings).
quality 'summary' means only the tagger's short summary exists (the full text has not been made yet), so a give-away
that depends on exact wording or numbers cannot be seen; the builder tells the teacher when a paper includes one.
"""
import re

from common import bank_paths, get_bank, load_json


# ---------------------------------------------------------------- composing text from an enriched-style dict
def compose_text(tv):
    """The question as one block of plain text, from a dict shaped like an enriched.json entry."""
    lines = []
    if tv.get("context"):
        lines.append(tv["context"])
    for t in tv.get("tables") or []:
        lines.append(f"{t.get('label') or 'Table'}:")
        lines += [" | ".join(row) for row in t.get("rows") or []]
    for f in tv.get("figures") or []:
        lines.append(f"{f.get('label') or 'Figure'}: {f.get('description', '')}")
    for p in tv.get("parts") or []:
        marks = f" [{p['marks']}]" if p.get("marks") else ""
        lines.append(f"{p.get('label', '')} {p.get('text', '')}{marks}".strip())
    return "\n".join(x for x in lines if x)


def compose_scheme(tv):
    """The mark scheme as plain text, one line per part."""
    return "\n".join(f"{m.get('label', '')}: " + " | ".join(m.get("points") or [])
                     for m in tv.get("mark_scheme") or [] if m.get("points"))


def total_marks(tv):
    return sum(int(p.get("marks") or 0) for p in tv.get("parts") or [])


# ---------------------------------------------------------------- one entry -> Item
def make_item(bank_id, kind, source, entry, tag, enriched=None):
    """tag: the entry's tags ({} if none). enriched: its enriched.json entry, if it has one with status 'done'."""
    tag = tag or {}
    base = {"id": entry["id"], "bank": bank_id, "source": source, "kind": kind, "section": entry.get("section", ""),
            "chapter": entry.get("chapter"), "difficulty": tag.get("difficulty"), "subpoints": list(tag.get("subpoints") or []),
            "answer": "", "scheme": "", "warnings": []}
    if kind == "mcq":
        base.update(marks=1, type=tag.get("type") or "", text=(tag.get("text") or "").strip(),
                    answer=entry.get("answer") or "", quality="full" if tag.get("text") else "none")
        return base
    tv = None
    if enriched and enriched.get("status") == "done":
        tv = enriched
        base["warnings"] = list(enriched.get("warnings") or [])
    elif entry.get("text_version"):
        tv = entry["text_version"]
    skills = tag.get("skills") or tag.get("types") or []
    base["type"] = ", ".join(skills)
    if tv:
        base.update(text=compose_text(tv), scheme=compose_scheme(tv), quality="full",
                    marks=tag.get("marks") or total_marks(tv))
        if not base["scheme"]:
            base["warnings"].append("no mark scheme text")
    else:
        base.update(text=(tag.get("text") or "").strip(), quality="summary" if tag.get("text") else "none",
                    marks=tag.get("marks") or 0)
    return base


# ---------------------------------------------------------------- a whole bank
def load_pool(cfg, bank_id, key=None, include_reserved=True):
    """{id: Item} for every question in the bank that has any text. Reserved questions are included when a key is
    given (the staff password's key) and include_reserved is true; they are never in the public files."""
    bank = get_bank(cfg, bank_id)
    kind = "mcq" if bank.get("kind") == "mcq" else "structured"
    paths = bank_paths(cfg, bank_id)
    tags = load_json(paths["tags"], {})
    enriched = load_json(paths["data"] / "enriched.json", {})
    qdata = load_json(paths["questions"], {"questions": []})
    pool = {}
    for e in qdata["questions"]:
        item = make_item(bank_id, kind, "past", e, tags.get(e["id"]), enriched.get(e["id"]))
        if item["quality"] != "none":
            pool[item["id"]] = item
    generated = load_json(paths["data"] / "generated.json", {"questions": []})
    for e in generated["questions"]:
        if e.get("status", "live") != "live":
            continue
        item = make_item(bank_id, kind, "released", e, e.get("tag"))
        if item["quality"] != "none":
            pool[item["id"]] = item
    if key is not None and include_reserved:
        import store
        for e in store.load_private(key, bank_id)["questions"]:
            if e.get("status") != "reserved":
                continue
            item = make_item(bank_id, kind, "reserved", e, e.get("tag"))
            if item["quality"] != "none":
                pool[item["id"]] = item
    return pool


def qualified(bank_id, qid):
    """The id a question has in a mixed (several-bank) pool: ids repeat between banks, so the bank goes in front."""
    return f"{bank_id}/{qid}"


def split_qualified(qid):
    """(bank id, plain id) of a qualified id; ('', qid) if it has no bank in front."""
    bank, sep, plain = str(qid).partition("/")
    return (bank, plain) if sep else ("", str(qid))


def load_mixed_pool(cfg, bank_ids, key=None, include_reserved=True):
    """{qualified id: Item} for several banks at once, for a paper that mixes papers. Each Item's id is qualified
    ("physics-p4/p4-12") and its section is too ("physics-p4:2.1"), so ids and sections of different banks never clash
    and the code checks (counts, section limits, swaps) keep working part by part."""
    pool = {}
    for bank_id in bank_ids:
        for item in load_pool(cfg, bank_id, key, include_reserved).values():
            q = dict(item, id=qualified(bank_id, item["id"]), section=f"{bank_id}:{item['section']}")
            pool[q["id"]] = q
    return pool


# ---------------------------------------------------------------- multiple-choice helpers
OPTION_RE = re.compile(r"^\s*([ABCD])[\s.)]+(.+)$")


def option_texts(item):
    """{'A': text, ...} read from an MCQ's text (the options are its last lines); {} if they cannot be found."""
    out = {}
    for line in item["text"].splitlines():
        m = OPTION_RE.match(line)
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out if len(out) == 4 else {}


def answer_text(item):
    """What the answer says: the correct option's wording for an MCQ, the mark scheme for a structured question."""
    if item["kind"] == "mcq":
        return option_texts(item).get(item["answer"], "")
    return item["scheme"]
