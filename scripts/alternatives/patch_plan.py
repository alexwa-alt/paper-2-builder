"""Free triage for part-by-part rewriting (no AI): which parts of a long question could be rewritten alone, so that the other parts
can be copied unchanged. A part is *patchable* when it is a calculation whose numbers sit in the text (or a text table), it needs no
picture, graph or measurement, and nothing outside the patch set quotes its answer. This module only plans; nothing is written yet."""
import re

LABEL = re.compile(r"\(([a-z]|[ivx]+)\)")
CALC = re.compile(r"\b(calculate|determine|work out|find the value|evaluate|estimate)\b", re.I)
PICTURE = re.compile(r"\b(fig\.?\s*\d|shown in|in the diagram|on the diagram|plot|draw|sketch|graph|gradient|line of best fit|measure|read|reading|record|"
                     r"scale|pointer|ruler|stopwatch|protractor|thermometer|balance|ammeter|voltmeter|tick|circle|label)", re.I)
# a calculation may say "using your readings"; whether those readings can change is decided by the link rule below, not here
OWN_PICTURE = re.compile(r"\b(fig\.?\s*\d|in the diagram|on the diagram|plot|draw|sketch|graph|gradient|line of best fit|"
                         r"pointer|ruler|stopwatch|protractor|thermometer|ammeter|voltmeter|tick|circle|label)", re.I)
QUOTES = re.compile(r"\b(your|from|using|answer to|value (of|in)|result|readings?)\b", re.I)
NUMBER = re.compile(r"\d")


def _labels(text):
    """Labels such as (a) or (b)(i) named in a part's text, as 'a', 'b'... (the part letter only)."""
    return {m.group(1) for m in LABEL.finditer(text or "") if len(m.group(1)) == 1 or m.group(1) in ("ii", "iii", "iv")}


def _letter(label):
    m = LABEL.search(label or "")
    return m.group(1) if m else (label or "")


def classify(part):
    """'calc' (can be rewritten alone), 'picture' (needs a picture, graph or reading), or 'other' (words only: stays as it is)."""
    t = part.get("text", "")
    if CALC.search(t) and NUMBER.search(t) and not OWN_PICTURE.search(t):
        return "calc"
    if PICTURE.search(t):
        return "picture"
    return "other"


def plan(prep):
    """{patch: [labels], marks, total, share, why: {label: reason}} for one prepared question."""
    parts = prep.get("parts") or []
    total = sum(p.get("marks") or 0 for p in parts) or 1
    letters = [_letter(p["label"]) for p in parts]
    cand = {i for i, p in enumerate(parts) if classify(p) == "calc"}
    why = {parts[i]["label"]: classify(parts[i]) for i in range(len(parts)) if i not in cand}
    changed = True
    while changed:
        changed = False
        for i in sorted(cand):
            me = letters[i]
            # a part that quotes an answer from a part outside the patch set can't change (its input would stay the old one)
            refs = {l for l in _labels(parts[i]["text"]) if l != me}
            outside = {j for j, l in enumerate(letters) if l in refs and j not in cand and j != i}
            # a part outside the set that quotes this part's answer would be left expecting the old answer
            quoted = any(j not in cand and me in _labels(parts[j]["text"]) and QUOTES.search(parts[j]["text"]) for j in range(len(parts)) if j != i)
            if outside or quoted:
                cand.discard(i)
                why[parts[i]["label"]] = "linked to a part that must stay"
                changed = True
    marks = sum(parts[i].get("marks") or 0 for i in cand)
    return {"patch": [parts[i]["label"] for i in sorted(cand)], "marks": marks, "total": total, "share": marks / total, "why": why}
