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
