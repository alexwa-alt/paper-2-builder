"""Free checks run on every draft before any paid review call (the commonest multiple-choice faults).

check(q, ...) returns a list of problems (empty = passes) and quietly fixes what needs no AI (e.g. drops syllabus
codes that don't exist, clamps difficulty)."""
import ast
import math
import operator
import re

GIVEAWAY_OPTIONS = ("all of the above", "none of the above", "all of these", "none of these", "both a and b",
                    "a and b", "neither")
DIAGRAM_WORDS = re.compile(r"\b(diagram|figure|fig\.|shown (?:below|above|in the)|the graph shows|graph below|"
                           r"photograph|picture|drawing)\b", re.I)
COMMON = {"through", "between", "because", "which", "would", "should", "object", "following", "student",
          "students", "correct", "statement", "statements", "describes", "increases", "decreases"}
SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
NUMBER = re.compile(r"(?<![\w.])([-−]?\d+(?:[.,]\d+)?)(?:\s*[×xX]\s*10\s*\^?\s*([-−]?\d+))?")
SIMILAR = 0.6             # word overlap above which a draft counts as a copy of an existing question
MAX_TABLE_ROWS = 8


def norm(t):
    return re.sub(r"\s+", " ", str(t or "")).strip()


# ---------------------------------------------------------------- numbers and working
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}
_NAMES = {"pi": math.pi, "g": 9.8, "e": math.e}
_FUNCS = {"sqrt": math.sqrt, "sin": lambda d: math.sin(math.radians(d)), "cos": lambda d: math.cos(math.radians(d)),
          "tan": lambda d: math.tan(math.radians(d)), "asin": lambda x: math.degrees(math.asin(x)),
          "acos": lambda x: math.degrees(math.acos(x)), "atan": lambda x: math.degrees(math.atan(x)),
          "log10": math.log10, "ln": math.log, "exp": math.exp, "abs": abs}


def evaluate(expr):
    """The value of an arithmetic expression such as '0.5*2.0*3.0**2' (no names except pi, g, e and a few
    functions; trigonometry in degrees). Raises ValueError for anything else."""
    expr = str(expr).replace("×", "*").replace("÷", "/").replace("^", "**").replace("−", "-").translate(SUPERSCRIPT)
    expr = re.sub(r"(\d)\s*[eE]\s*([-+]?\d)", r"\1e\2", expr)

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            left, right = ev(node.left), ev(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 50:
                raise ValueError("power too large")
            return _OPS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](ev(node.operand))
        if isinstance(node, ast.Name) and node.id in _NAMES:
            return _NAMES[node.id]
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCS \
                and len(node.args) == 1 and not node.keywords:
            return _FUNCS[node.func.id](ev(node.args[0]))
        raise ValueError(f"not allowed in working: {ast.dump(node)[:40]}")

    try:
        return float(ev(ast.parse(expr, mode="eval")))
    except (SyntaxError, ZeroDivisionError, OverflowError, TypeError) as e:
        raise ValueError(str(e)) from e


def number_in(text):
    """(value, tolerance) of the first number in an option ('3.0 × 10⁸ m/s' -> 3e8), or None."""
    m = NUMBER.search(str(text).translate(SUPERSCRIPT).replace("−", "-"))
    if not m:
        return None
    mant, exp = m.group(1).replace(",", "."), int(m.group(2).replace("−", "-")) if m.group(2) else 0
    decimals = len(mant.split(".")[1]) if "." in mant else 0
    value = float(mant) * 10 ** exp
    return value, 0.5 * 10 ** (exp - decimals)


def matches_number(value, option):
    got = number_in(option)
    if got is None:
        return False
    x, tol = got
    return abs(value - x) <= max(tol, 0.02 * abs(x)) + 1e-12


# ---------------------------------------------------------------- similarity
def words(t):
    return set(re.findall(r"[a-z0-9]+", str(t).lower()))


def similarity(a, b):
    wa, wb = words(a), words(b)
    if len(wa) < 6 or len(wb) < 6:
        return 0.0
    return len(wa & wb) / len(wa | wb)


def stem_echoes(stem, right, distractors):
    """Distinctive words (6+ letters) the correct option shares with the stem that no distractor uses."""
    def long_words(t):
        return {w for w in re.findall(r"[a-z]{6,}", str(t).lower()) if w not in COMMON}
    shared = long_words(right) & long_words(stem)
    for d in distractors:
        shared -= long_words(d)
    return sorted(shared)


# ---------------------------------------------------------------- the check
def check(q, valid_codes, existing=(), others=()):
    """Problems with one draft (a dict shaped like schema.GenMCQ). valid_codes: syllabus codes it may cite.
    existing: texts of questions already in the section. others: the other drafts in this batch (dicts)."""
    errors = []
    stem = norm(q.get("stem"))
    opts = [norm(o) for o in q.get("options") or []]
    q["stem"], q["options"] = stem, opts
    answer = str(q.get("answer", "")).strip().upper()

    # quiet fixes
    codes = [c for c in q.get("subpoints") or [] if c in valid_codes]
    q["subpoints"] = list(dict.fromkeys(codes))
    try:
        q["difficulty"] = min(3, max(1, int(q.get("difficulty") or 2)))
    except (TypeError, ValueError):
        q["difficulty"] = 2
    q["table"] = [[norm(c) for c in row] for row in q.get("table") or [] if any(norm(c) for c in row)]

    if not q["subpoints"]:
        errors.append("cite at least one of the syllabus codes you were given")
    if not stem:
        errors.append("the stem is empty")
    elif stem[-1] not in "?:":
        errors.append("end the stem with '?' or ':'")
    if len(opts) != 4 or any(not o for o in opts):
        errors.append("give exactly four non-empty options")
    elif len({o.lower().rstrip(".") for o in opts}) < 4:
        errors.append("two options are the same")
    if answer not in ("A", "B", "C", "D"):
        errors.append("the answer must be A, B, C or D")
    bad = [o for o in opts if o.lower().rstrip(".") in GIVEAWAY_OPTIONS]
    if bad:
        errors.append(f"don't use '{bad[0]}' as an option")
    if DIAGRAM_WORDS.search(stem) and not q["table"]:
        errors.append("the question refers to a diagram or picture, but only text and tables can be printed: "
                      "describe everything in words or a table")
    if q["table"]:
        widths = {len(r) for r in q["table"]}
        if len(widths) > 1:
            errors.append("every table row must have the same number of cells")
        if len(q["table"]) > MAX_TABLE_ROWS + 1:
            errors.append(f"keep the table to at most {MAX_TABLE_ROWS} data rows")
    if not norm(q.get("explanation")):
        errors.append("add an explanation (why the answer is right and the others wrong)")

    if len(opts) == 4 and answer in ("A", "B", "C", "D"):
        k = "ABCD".index(answer)
        right, wrong = opts[k], [o for i, o in enumerate(opts) if i != k]
        others_len = [len(o) for o in wrong]
        if len(right) > 25 and len(right) > 1.5 * sum(others_len) / 3:
            errors.append("the correct option is much longer than the others (a giveaway); make them similar")
        elif len(right) > 30 and len(right) >= 1.2 * max(others_len):
            errors.append("the correct option is clearly the longest (a giveaway); lengthen a distractor or "
                          "shorten the correct option")
        echoes = stem_echoes(stem, right, wrong)
        if len(echoes) >= 2:
            errors.append(f"the correct option repeats the stem's words ({', '.join(echoes)}) and no distractor "
                          "does (a giveaway)")
        working = norm(q.get("working"))
        if working:
            try:
                value = evaluate(working)
            except ValueError:
                errors.append(f"the working '{working}' is not a plain arithmetic expression")
            else:
                if not matches_number(value, right):
                    hit = [o for o in wrong if matches_number(value, o)]
                    errors.append(f"the working gives {value:.4g}, which "
                                  + (f"matches the option '{hit[0]}', not the answer key"
                                     if hit else "does not match the correct option") + ": check the science "
                                  "and the arithmetic, then fix the key, the options or the working")

    text = stem + " " + " ".join(opts)
    if any(similarity(text, e) > SIMILAR for e in existing):
        errors.append("too close to a question already in the bank: write a different question")
    if any(o is not q and similarity(text, norm(o.get("stem")) + " " + " ".join(o.get("options") or [])) > SIMILAR
           for o in others):
        errors.append("too close to another question in this batch")
    return errors


# ---------------------------------------------------------------- answer positions (from IBDT convert.py)
LETTER_REF = re.compile(r"\b(?:[Oo]ptions?|[Kk]ey|[Aa]nswer|[Dd]istractors?)\s*\(?[A-D]\b|\([A-D]\)|\b[B-D]\b"
                        r"|\bA\s+(?:is|was|would|gives|confuses|uses|assumes|ignores|states)\b|\bA[:,]")


def balance_answers(items, seed=""):
    """Spread correct answers across A-D and put numerical options in order (writers put the answer in the same
    few places; this needs no API call). Items whose explanation names options by letter are left alone."""
    import random
    rng = random.Random(str(seed))
    used = {x: 0 for x in "ABCD"}
    movable = []
    for it in items:
        opts, answer = it.get("options") or [], it.get("answer", "")
        fixed = len(opts) != 4 or answer not in ("A", "B", "C", "D") or LETTER_REF.search(it.get("explanation") or "")
        numbers = [number_in(o) for o in opts]
        if not fixed and all(x is not None for x in numbers):
            right = opts["ABCD".index(answer)]
            order = sorted(range(4), key=lambda k: numbers[k][0])
            it["options"] = [opts[k] for k in order]
            it["answer"] = "ABCD"[it["options"].index(right)]
            fixed = True
        if fixed:
            if it.get("answer") in used:
                used[it["answer"]] += 1
        else:
            movable.append(it)
    rng.shuffle(movable)
    for it in movable:
        low = min(used.values())
        target = rng.choice([x for x in "ABCD" if used[x] == low])
        k, j = "ABCD".index(it["answer"]), "ABCD".index(target)
        opts = list(it["options"])
        opts[k], opts[j] = opts[j], opts[k]
        it["options"], it["answer"] = opts, target
        used[target] += 1
    return items


# ---------------------------------------------------------------- structured questions (Paper 6)
PICTURE_WORDS = re.compile(r"\b(photograph|picture|(?:the|this) diagram|diagram (?:below|above)|circuit diagram "
                           r"(?:below|above)|shown below|shown above)\b", re.I)
REAL_PICTURE = re.compile(r"\b(photograph|picture)\b", re.I)   # with figures, "the diagram" can mean one
FIG_REF = re.compile(r"\bFig(?:ure|\.)?\s*(\d+)", re.I)
LABEL = re.compile(r"^\(([a-h])\)(?:\s*\((i|ii|iii|iv|v|vi)\))?$")
HEADING_UNIT = re.compile(r"\S\s*/\s*\S")
MAX_PART_LINES = 4
STRAIGHT_R2 = 0.995       # a graph drawn "straight" must have its points on a line this closely


def fit_line(points):
    """(gradient, intercept, r²) of the least-squares line through points."""
    n = len(points)
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if not sxx:
        return 0.0, my, 0.0
    m = sxy / sxx
    r2 = 1.0 if not syy else sxy * sxy / (sxx * syy)
    return m, my - m * mx, r2


NO_UNIT = re.compile(r"\b(sin|cos|tan|ratio|index|magnification|number|trial|experiment|reading|test|"
                     r"efficiency|n|N|pH|R\s*f|Rf|run|rough|titration|tube|sample|beaker|flask|group|period|"
                     r"charge|atomic|protons?|neutrons?|electrons?|day|week|quadrat|student|person|plant|leaf|seeds?|"
                     r"disc|bubbles|count)\b|^\s*1\s*/", re.I)    # columns with no unit
RANGE = re.compile(r"([-−]?\d+(?:\.\d+)?)\s*(?:-|–|—|to)\s*([-−]?\d+(?:\.\d+)?)")


def in_mark_point(value, text):
    """True if any number in a mark point matches value, or value lies in a range such as '1.4 to 1.6'."""
    t = str(text).translate(SUPERSCRIPT).replace("−", "-")
    # digit groups as Cambridge prints them: "268 800" or "268,800" -> "268800"
    t = re.sub(r"(?<![\d.,])(\d{1,3})((?:[ \u00a0\u2009,]\d{3})+)(?![\d])",
               lambda m: m.group(1) + re.sub(r"\D", "", m.group(2)), t)
    for m in RANGE.finditer(t):
        lo, hi = sorted((float(m.group(1)), float(m.group(2))))
        if lo <= value <= hi:
            return True
    for m in NUMBER.finditer(t):
        if matches_number(value, m.group(0)):
            return True
    return False


def is_number(cell):
    return bool(re.fullmatch(r"[-−]?\d+(?:\.\d+)?(?:\s*[×x]\s*10\s*[-−⁻]?[\d⁰¹²³⁴⁵⁶⁷⁸⁹]+)?", norm(cell)))


def check_structured(q, valid_codes, valid_skills, existing=(), others=(), marks_range=(5, 13), theory=False):
    """Problems with one structured draft (a dict shaped like schema.GenStructured), with the same quiet fixes as
    check(). valid_skills: skill keys it may cite. marks_range: (least, most) total marks."""
    errors = []
    q["context"] = norm(q.get("context"))
    q["summary"] = norm(q.get("summary"))
    q["subpoints"] = list(dict.fromkeys(c for c in q.get("subpoints") or [] if c in valid_codes))
    q["skills"] = list(dict.fromkeys(s for s in q.get("skills") or [] if s in valid_skills))
    try:
        q["difficulty"] = min(3, max(1, int(q.get("difficulty") or 2)))
    except (TypeError, ValueError):
        q["difficulty"] = 2
    q["table"] = [[norm(c) for c in row] for row in q.get("table") or []]
    while q["table"] and not any(q["table"][-1]):
        q["table"].pop()
    figures = q.get("figures") or []
    parts = q.get("parts") or []
    for p in parts:
        p["label"], p["text"] = norm(p.get("label")).replace(" ", ""), norm(p.get("text"))
        p["mark_points"] = [norm(m) for m in p.get("mark_points") or [] if norm(m)]
        p["working"] = norm(p.get("working"))

    if not q["subpoints"]:
        errors.append("cite at least one of the syllabus codes you were given")
    if not q["skills"]:
        errors.append("cite at least one of the skills you were given")
    if len(q["context"]) < 40:
        errors.append("describe the investigation in the context before part (a)")
    if not 3 <= len(parts) <= 10:
        errors.append("give between 3 and 8 parts")
    labels = [p["label"] for p in parts]
    if len(set(labels)) < len(labels):
        errors.append("two parts have the same label")
    bad_labels = [x for x in labels if not LABEL.match(x)]
    if bad_labels:
        errors.append(f"label parts (a), (b), (b)(i) ...; '{bad_labels[0]}' is not a part label")

    total = 0
    for p in parts:
        name = f"part {p['label'] or '?'}"
        marks = p.get("marks") or 0
        total += max(0, marks)
        if not p["text"]:
            errors.append(f"{name} has no text")
        if marks < 1:
            errors.append(f"{name} must be worth at least 1 mark")
        elif marks != len(p["mark_points"]):
            errors.append(f"{name} is worth {marks} marks but has {len(p['mark_points'])} mark points: give one "
                          "mark point per mark")
        kind = p.get("answer")
        if kind == "lines" and not 1 <= (p.get("lines") or 0) <= MAX_PART_LINES:
            p["lines"] = min(MAX_PART_LINES, max(1, p.get("lines") or 1))
        fig = p.get("figure") or 0
        if fig and not 1 <= fig <= len(figures):
            errors.append(f"{name} uses Fig. {fig}, which is not given")
        if kind == "grid" and not (fig and fig <= len(figures) and figures[fig - 1].get("kind") == "grid"):
            errors.append(f"{name} asks for a plot: give it a figure of kind 'grid' and its number")
        if kind == "table" and not any(c == "" for r in q["table"][1:] for c in r):
            errors.append(f"{name} asks the student to complete Table 1, but the table has no empty cells")
        if p["working"]:
            try:
                value = evaluate(p["working"])
            except ValueError:
                errors.append(f"{name}: the working '{p['working']}' is not a plain arithmetic expression")
            else:
                if not any(in_mark_point(value, m) for m in p["mark_points"]):
                    errors.append(f"{name}: the working gives {value:.4g}, which no mark point contains: check the "
                                  "science and the arithmetic, then fix the mark points or the working")
    lo, hi = marks_range
    if parts and not lo <= total <= hi:
        errors.append(f"the question is worth {total} marks in total; make it {lo} to {hi}")

    text = q["context"] + " " + " ".join(p["text"] for p in parts)
    drawn = any(f.get("kind") in ("graph", "circuit", "scale", "keep") for f in figures)   # a blank grid is no diagram
    if (REAL_PICTURE if drawn else PICTURE_WORDS).search(text):
        errors.append("the question refers to a picture or diagram, but only text, Table 1 and graphs can be "
                      "printed: describe the apparatus and readings in words")
    for m in FIG_REF.finditer(text):
        if not 1 <= int(m.group(1)) <= len(figures):
            errors.append(f"the text refers to Fig. {m.group(1)}, which is not given")
            break
    if re.search(r"\bTable\s*1\b", text) and not q["table"]:
        errors.append("the text refers to Table 1, but no table is given")
    if q["table"]:
        rows = q["table"]
        if len({len(r) for r in rows}) > 1:
            errors.append("every row of Table 1 must have the same number of cells")
        if len(rows) > MAX_TABLE_ROWS + 1:
            errors.append(f"keep Table 1 to at most {MAX_TABLE_ROWS} data rows")
        for j, head in enumerate(rows[0]):
            col = [r[j] for r in rows[1:] if j < len(r) and r[j]]
            if col and all(is_number(c) for c in col) and not HEADING_UNIT.search(head) and not NO_UNIT.search(head):
                errors.append(f"write the Table 1 heading '{head}' as 'quantity / unit' (numbers only in the cells)")
                break
        if any(c == "" for r in rows[1:] for c in r) and not any(p.get("answer") == "table" for p in parts):
            errors.append("Table 1 has empty cells but no part asks the student to complete it")
    import figures as figs
    for k, f in enumerate(figures, 1):
        for e in figs.problems(f):
            errors.append(f"Fig. {k}: {e}")
        if f.get("kind") == "scale" and not figs.scale_problems(f):
            # the part that uses this instrument must have its reading in the mark scheme (± one small division)
            users = [p for p in parts if p.get("figure") == k]
            lo, hi, major, minor = figs.scale_values(f)
            r = float(f["reading"])
            if users and not any(in_mark_point(r, m) or in_mark_point(r - minor, m) and in_mark_point(r + minor, m)
                                 for p in users for m in p["mark_points"]):
                errors.append(f"Fig. {k} shows a reading of {r:g}, but the mark scheme of the part using it "
                              "doesn't give that value")
        if f.get("kind") == "graph":
            pts = [p for p in f.get("points") or [] if len(p) == 2]
            if len(pts) < 4:
                errors.append(f"Fig. {k} is a graph: give at least 4 points")
                continue
            if not (norm(f.get("x_label")) and norm(f.get("y_label"))):
                errors.append(f"label both axes of Fig. {k} as 'quantity / unit'")
            if (f.get("x_max") or 0) <= 0 or (f.get("y_max") or 0) <= 0 or any(
                    not 0 <= x <= f["x_max"] or not 0 <= y <= f["y_max"] for x, y in pts):
                errors.append(f"every point of Fig. {k} must lie between 0 and x_max, y_max")
            if f.get("line") == "straight" and fit_line(pts)[2] < STRAIGHT_R2:
                errors.append(f"the points of Fig. {k} are not on a straight line, but the line is 'straight'")
    if theory:      # Paper 4: "skills" holds question types
        if "data" in q["skills"] and not (figures or q["table"]):
            errors.append("the question is tagged 'data' but has no Table 1 or graph")
    else:
        if "graphs" in q["skills"] and not figures:
            errors.append("the question is tagged 'graphs' but has no graph or grid")
        if "tables" in q["skills"] and not q["table"]:
            errors.append("the question is tagged 'tables' but has no Table 1")

    if any(similarity(text, e) > SIMILAR for e in existing):
        errors.append("too close to a question already in the bank: use a different investigation")
    if any(o is not q and similarity(text, " ".join([o.get("context", "")] + [p.get("text", "") for p in
                                                                             o.get("parts") or []])) > SIMILAR
           for o in others):
        errors.append("too close to another question in this batch")
    return errors
