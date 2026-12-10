"""The checks code can make for certain, and a free scan for the commonest give-away.

check_paper   ids are real, from the shortlist and not repeated; the question count and marks are right; every section
              has a fair share. Returns a list of problems (empty = fine).
leak_candidates  an earlier question's ANSWER (the correct option's words, or the mark scheme's numbers and distinctive
              terms) that also appears in a LATER question's text. Free: no AI. These are only candidates: the AI reviewer
              decides which are real (a term the later question has to use is not a give-away).
overlap_hints pairs that share a syllabus point, a type and a difficulty: a cheap pointer for the AI reviewer.
"""
import re

from aibuild.fulltext import OPTION_RE, answer_text

NUMBER_RE = re.compile(r"(?<![\w.])\d+(?:\.\d+)?(?![\w.])")
WORD_RE = re.compile(r"[a-z][a-z-]{6,}")
LABEL_RE = re.compile(r"\bM\d+\b|\(\d+\)|\[\d+\]")        # mark scheme labels: M1, (1), [2]
MAX_PER_PAIR = 3
MAX_CANDIDATES = 20
MAX_HINTS = 15


# ---------------------------------------------------------------- structure
def check_paper(order, pool, shortlist, target, quotas=None):
    """Problems with a proposed paper. target: {"count": n} and/or {"marks": m}, each with optional "min_"/"max_" versions
    ("min_marks", "max_marks", "min_count", "max_count"); an exact value means min = max. quotas: {section: {"min": a,
    "max": b}} counted in questions."""
    problems = []
    seen = set()
    for qid in order:
        if qid in seen:
            problems.append(f"{qid} is used more than once")
        seen.add(qid)
        if qid not in pool:
            problems.append(f"{qid} is not a question the builder knows")
        elif qid not in shortlist:
            problems.append(f"{qid} is not in the shortlist")
    items = [pool[q] for q in order if q in pool]
    for name, value in (("count", len(order)), ("marks", sum(i["marks"] for i in items))):
        low = target.get(f"min_{name}", target.get(name))
        high = target.get(f"max_{name}", target.get(name))
        if low is not None and value < low:
            problems.append(f"the paper has {value} {name}, fewer than the {low} needed")
        if high is not None and value > high:
            problems.append(f"the paper has {value} {name}, more than the {high} allowed")
    counts = {}
    for i in items:
        counts[i["section"]] = counts.get(i["section"], 0) + 1
    for section, q in (quotas or {}).items():
        n = counts.get(section, 0)
        if n < q.get("min", 0):
            problems.append(f"section {section} has {n} question(s), at least {q['min']} needed")
        if q.get("max") is not None and n > q["max"]:
            problems.append(f"section {section} has {n} question(s), at most {q['max']} allowed")
    return problems


def check_parts(order, pool, parts):
    """Problems with a proposed MIXED paper: parts is [{"bank", "shortlist", "target", "quotas"}] in paper order (ids and
    sections qualified by bank, as fulltext.load_mixed_pool makes them). Each part is checked like a paper of its own, and
    the parts must stay together in order (all of the first paper's questions, then the second's, ...)."""
    problems = []
    rank = {p["bank"]: n for n, p in enumerate(parts)}
    last = -1
    for qid in order:
        bank = pool[qid]["bank"] if qid in pool else None
        if bank not in rank:
            problems.append(f"{qid} is not a question of this paper's parts")
            continue
        if rank[bank] < last:
            problems.append(f"{qid} is out of place: each paper's questions must stay together, in the order given")
            break
        last = rank[bank]
    for part in parts:
        mine = [q for q in order if q in pool and pool[q]["bank"] == part["bank"]]
        problems += [f"{part['bank']}: {x}" for x in check_paper(mine, pool, part["shortlist"], part["target"], part.get("quotas"))]
    return problems


# ---------------------------------------------------------------- give-away scan
def tokens(text):
    """Distinctive things in some text: decimal or 3-digit-plus numbers, and long words, lower-cased."""
    text = LABEL_RE.sub(" ", text.lower())
    nums = {n for n in NUMBER_RE.findall(text) if "." in n or len(n) >= 3}
    return nums | set(WORD_RE.findall(text))


def common_tokens(pool, share=0.02):
    """Tokens found in more than `share` of the pool's questions (in their text or mark scheme): too ordinary to give
    anything away. Measured on the real banks: at 5% a random 10-question Paper 4 paper threw up 2 to 3 false alarms
    ("kinetic", "gradient"); at 2% about 0.5."""
    counts = {}
    for item in pool.values():
        for t in tokens(item["text"] + " " + item["scheme"]):
            counts[t] = counts.get(t, 0) + 1
    limit = max(3, share * len(pool))
    return {t for t, n in counts.items() if n > limit}


def given_text(item):
    """What the question itself gives the student: for a multiple-choice question its stem only (the options are the
    answers, so the correct option's words are not "given"); for a structured question all of it."""
    if item["kind"] != "mcq":
        return item["text"]
    stem = []
    for line in item["text"].splitlines():
        if OPTION_RE.match(line):
            break
        stem.append(line)
    return "\n".join(stem)


def _snippet(text, token):
    i = text.lower().find(token)
    return text[max(0, i - 40): i + len(token) + 40].replace("\n", " ") if i >= 0 else ""


def leak_candidates(order, pool, common=None):
    """[{"from", "to", "token", "where"}]: an earlier question's answer showing up in a later question's text."""
    common = common if common is not None else common_tokens(pool)
    items = [pool[q] for q in order if q in pool]
    out = []
    for i, early in enumerate(items):
        answer = answer_text(early)
        if not answer:
            continue
        given = given_text(early)
        own = tokens(given)
        given_flat = re.sub(r"\s+", " ", given.lower())
        phrase = re.sub(r"\s+", " ", answer.lower()).strip(" .")
        keys = {t for t in tokens(answer) if t not in own and t not in common}
        for late in items[i + 1:]:
            later = late["text"].lower()
            hits = [t for t in sorted(keys) if re.search(rf"(?<![\w.]){re.escape(t)}(?![\w.])", later)]
            if early["kind"] == "mcq" and len(phrase) >= 5 and phrase not in given_flat and phrase in re.sub(r"\s+", " ", later):
                hits = [phrase] + [t for t in hits if t != phrase]
            for t in hits[:MAX_PER_PAIR]:
                out.append({"from": early["id"], "to": late["id"], "token": t, "where": _snippet(late["text"], t)})
                if len(out) >= MAX_CANDIDATES:
                    return out
    return out


def overlap_hints(order, pool):
    """[(id, id, subpoint)] for pairs that share a syllabus point, a type and a difficulty."""
    items = [pool[q] for q in order if q in pool]
    out = []
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            shared = sorted(set(a["subpoints"]) & set(b["subpoints"]))
            if shared and a["type"] and a["type"] == b["type"] and a["difficulty"] == b["difficulty"]:
                out.append((a["id"], b["id"], shared[0]))
                if len(out) >= MAX_HINTS:
                    return out
    return out
