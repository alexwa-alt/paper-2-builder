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


# ------------------------------------------------------------------ chains (parts that depend on each other)
FIG = re.compile(r"\bfig(?:ure|\.)?\s*(\d+)(?:\.(\d+))?", re.I)
TABLE = re.compile(r"\btable\s*(\d+)", re.I)
GRAPH = re.compile(r"\b(graph|grid|line of best fit|gradient|intercept)\b", re.I)


def _figs(text, n):
    """Indexes (0-based) of the figures a part names: 'Fig. 1.3' is the third figure, 'Fig. 2' the second."""
    out = set()
    for m in FIG.finditer(text or ""):
        k = int(m.group(2) or m.group(1)) - 1
        if 0 <= k < n:
            out.add(k)
    return out


def chains(prep):
    """Group the parts into chains: parts joined by naming each other's label, the same figure, the same table, or the graph.
    Returns [{parts, marks, kind}] where kind is 'words' (no numbers or pictures: can stay as it is), 'rewritable' (numbers, and only
    figures the code redraws or puts into words, or none) or 'fixed' (uses a picture that is kept unchanged)."""
    parts = prep.get("parts") or []
    nfig = len(prep.get("figures") or [])
    modes = prep.get("fig_modes") or ([prep["mode"]] * nfig if prep.get("mode") in ("keep", "words") else [])
    parent = list(range(len(parts)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(a, b):
        parent[find(a)] = find(b)

    letters = [_letter(p["label"]) for p in parts]
    keys = {}
    for i, p in enumerate(parts):
        t = p.get("text", "")
        for l in _labels(t):
            for j, lj in enumerate(letters):
                if lj == l and j != i:
                    join(i, j)
        marks = [("f", k) for k in _figs(t, nfig)] + [("t", m.group(1)) for m in TABLE.finditer(t)] + ([("g", 0)] if GRAPH.search(t) else [])
        for key in marks:
            if key in keys:
                join(i, keys[key])
            else:
                keys[key] = i
    groups = {}
    for i in range(len(parts)):
        groups.setdefault(find(i), []).append(i)
    out = []
    for idx in groups.values():
        text = " ".join(parts[i].get("text", "") for i in idx)
        used = set().union(*[_figs(parts[i].get("text", ""), nfig) for i in idx])
        if any(k < len(modes) and modes[k] == "keep" for k in used):
            kind = "fixed"
        elif NUMBER.search(text) or used or TABLE.search(text):
            kind = "rewritable"
        else:
            kind = "words"
        out.append({"parts": [parts[i]["label"] for i in idx], "marks": sum(parts[i].get("marks") or 0 for i in idx), "kind": kind})
    return out


# ------------------------------------------------------------------ part-by-part preparation ("chain mode")
SCOPE_MIN, SCOPE_MAX = 0.15, 0.85      # share of the marks that is rewritten: less is not worth it, more is the whole question


def natural_modes(prep):
    """What the whole-question rewrite would do with each figure: draw, keep or words."""
    n = len(prep.get("figures") or [])
    if prep.get("fig_modes"):
        return list(prep["fig_modes"])
    return [{"B": "draw", "K": "keep", "W": "words"}.get(prep.get("class"), "draw")] * n


def choose(prep, which):
    """Labels of the parts to rewrite. which='plain': calculation chains that use no figure, graph or table; 'all': every chain that has
    numbers and whose pictures the code can redraw or put into words."""
    parts = {p["label"]: p for p in prep.get("parts") or []}
    out = []
    for c in chains(prep):
        if c["kind"] != "rewritable":
            continue
        text = " ".join(parts[l]["text"] for l in c["parts"])
        if which == "plain" and (FIG.search(text) or GRAPH.search(text) or TABLE.search(text) or not CALC.search(text)):
            continue
        out += c["parts"]
    return [p["label"] for p in prep["parts"] if p["label"] in out]


def chain_prep(prep, which):
    """A copy of `prep` for part-by-part rewriting: prep["scope"] = the labels to rewrite, every figure the chains do not use is kept
    unchanged (cut out of the page), and the others are redrawn or put into words as for the whole question. None if there is no
    worthwhile chain (under SCOPE_MIN of the marks, or the whole question)."""
    import copy
    scope = choose(prep, which)
    parts = prep["parts"]
    total = sum(p.get("marks") or 0 for p in parts) or 1
    share = sum(p.get("marks") or 0 for p in parts if p["label"] in scope) / total
    if not scope or share < SCOPE_MIN or share > SCOPE_MAX:
        return None
    new = copy.deepcopy(prep)
    nfig = len(prep.get("figures") or [])
    used = set().union(*[_figs(p["text"], nfig) for p in parts if p["label"] in scope]) if scope else set()
    nat = natural_modes(prep)
    modes = [nat[k] if k in used else "keep" for k in range(nfig)]
    if any(nat[k] == "keep" for k in used):
        return None                    # a chain that reads a kept picture cannot change
    new["scope"] = scope
    new["class"] = "P"
    new.pop("mode", None)
    new.pop("fig_modes", None)
    if nfig:
        new["mode"], new["fig_modes"] = "mixed", modes
    return new
