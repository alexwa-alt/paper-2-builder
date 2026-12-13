"""Checks on a variant, done by code (never by trusting the AI): structure, the arithmetic of a numeric rewrite (a safe
expression evaluator runs the AI's expression on the old and the new values), and whether the question really changed.
The blind solve (a second AI call that sees only the finished question) is in generate.py."""
import ast
import difflib
import math
import re

NAME_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,15}$")
FUNCS = {"sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan, "asin": math.asin, "acos": math.acos,
         "atan": math.atan, "log": math.log, "log10": math.log10, "exp": math.exp, "radians": math.radians,
         "degrees": math.degrees, "abs": abs, "floor": math.floor, "ceil": math.ceil, "round": round}
CONSTS = {"pi": math.pi}
MAX_NODES = 80
MAX_POWER = 400      # powers of ten such as 1.6e-19 or 10^23 are ordinary physics; floats keep them cheap and safe


class Unsafe(ValueError):
    """The expression uses something other than arithmetic, or could not be evaluated."""


def evaluate(expr, values):
    """The value of an arithmetic expression. Only numbers, the given names, + - * / ** and the FUNCS are allowed."""
    try:
        tree = ast.parse(str(expr).replace("^", "**").strip(), mode="eval")
    except SyntaxError as e:
        raise Unsafe(f"not an expression ({e.msg})") from e
    if sum(1 for _ in ast.walk(tree)) > MAX_NODES:
        raise Unsafe("expression too long")

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return float(n.value)
        if isinstance(n, ast.Name):
            if n.id in values:
                return float(values[n.id])
            if n.id in CONSTS:
                return CONSTS[n.id]
            raise Unsafe(f"unknown name {n.id!r}")
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = ev(n.operand)
            return -v if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow)):
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Add):
                return a + b
            if isinstance(n.op, ast.Sub):
                return a - b
            if isinstance(n.op, ast.Mult):
                return a * b
            if isinstance(n.op, ast.Div):
                if b == 0:
                    raise Unsafe("division by zero")
                return a / b
            if abs(b) > MAX_POWER:
                raise Unsafe("power too large")
            try:
                r = float(a) ** b if isinstance(a, int) and abs(b) > 12 else a ** b
            except (ZeroDivisionError, OverflowError) as e:
                raise Unsafe("power failed") from e
            if isinstance(r, complex):
                raise Unsafe("complex result")
            return r
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS and len(n.args) == 1 and not n.keywords:
            try:
                return float(FUNCS[n.func.id](ev(n.args[0])))
            except (ValueError, OverflowError) as e:
                raise Unsafe(f"{n.func.id} failed") from e
        raise Unsafe("only arithmetic is allowed")
    out = ev(tree)
    if not math.isfinite(out):
        raise Unsafe("result is not a finite number")
    return out


# ---------------------------------------------------------------- numbers in option text
_SCI = re.compile(r"([-+−]?\d+(?:[.,]\d+)?|[-+−]?\.\d+)\s*(?:[x×*]|\\times)\s*10\s*\^?\s*\{?\s*([-+−]?\d+)\s*\}?")
_NUM = re.compile(r"[-+−]?\d+(?:[.,]\d+)?|[-+−]?\.\d+")


def _f(text):
    return float(text.replace("−", "-").replace(",", "."))


def parse_number(text):
    """(value, decimals) of the single number in an option such as '2.5 x 10^3 N' or '0.50 m/s^2', or None if there is not
    exactly one. Unit exponents (m/s^2, cm3) are not numbers. decimals: digits shown after the point (for rounding)."""
    t = str(text)
    sci = _SCI.search(t)
    if sci:
        mant, exp = sci.group(1), int(sci.group(2).replace("−", "-"))
        rest = (t[:sci.start()] + " " + t[sci.end():])
        if _NUM.findall(_strip_units(rest)):
            return None
        dec = len(mant.replace(",", ".").split(".")[1]) if "." in mant.replace(",", ".") else 0
        return _f(mant) * 10 ** exp, dec - exp
    nums = _NUM.findall(_strip_units(t))
    if len(nums) != 1:
        return None
    n = nums[0].replace(",", ".")
    return _f(n), len(n.split(".")[1]) if "." in n else 0


def _strip_units(t):
    t = re.sub(r"[A-Za-zµΩ°/·]+\s*\^\s*\{?[-+−]?\d+\}?", " ", t)      # m/s^2, cm^3
    return re.sub(r"(?<=[A-Za-zµ])\d+", " ", t)                                          # cm3, m2


def close(value, shown, decimals, rel=0.025):
    """Does the computed value match the number printed in an option (to its rounding, or within 2.5 %)?"""
    if abs(value - shown) <= 0.5 * 10 ** (-decimals) * 1.001:
        return True
    return abs(value - shown) <= rel * max(abs(shown), 1e-12)


def numbers_in(text):
    """Every number token in a text (unit exponents ignored), as floats."""
    t = str(text)
    out = []
    for m in _SCI.finditer(t):
        out.append(_f(m.group(1)) * 10 ** int(m.group(2).replace("−", "-")))
    rest = _SCI.sub(" ", t)
    out += [_f(x) for x in _NUM.findall(_strip_units(rest))]
    return out


def similarity(a, b):
    return difflib.SequenceMatcher(None, re.sub(r"\s+", " ", a.lower()), re.sub(r"\s+", " ", b.lower())).ratio()


# ---------------------------------------------------------------- the checks
def structure(stem, options, answer, original_stem=""):
    """Problems with the shape of a question (empty list = fine). original_stem: the question it was made from."""
    problems = []
    if not str(stem).strip():
        problems.append("empty stem")
    elif re.search(r"\.\.\.|\u2026", f"{stem} {' '.join(map(str, options))}"):
        problems.append("contains an ellipsis (the AI left something out)")
    elif original_stem and len(str(stem).strip()) < 0.5 * len(str(original_stem).strip()):
        problems.append("the stem is much shorter than the original")
    if len(options) != 4 or any(not str(o).strip() for o in options):
        problems.append("needs exactly four non-empty options")
    elif len({re.sub(r"\s+", " ", str(o).strip().lower()) for o in options}) < 4:
        problems.append("two options are identical")
    if answer not in tuple("ABCD"):
        problems.append("answer is not A, B, C or D")
    if re.search(r"unclear|\[picture\]|\\\(|\$\$", f"{stem} {' '.join(map(str, options))}", re.I):
        problems.append("contains 'unclear', '[picture]' or LaTeX")
    return problems


def _text_numbers(text, subject):
    """The numbers of a text; in chemistry the digits inside formulas (H_{2}SO_{4}, 2H_{2}O) are not numbers."""
    if subject == "Chemistry":
        from . import structured_verify as sv
        text = sv.strip_formulas(str(text).replace("_{", "").replace("}", ""))
    return numbers_in(text)


def check_numbers(orig, var, min_change=0.1, subject="Physics"):
    """Problems with a numeric variant. orig: {stem, options, answer}; var: a NumberVariant as a dict.
    Returns (problems, notes). Problems fail the variant; notes are for the teacher (not failures)."""
    problems, notes = structure(var["stem"], var["options"], var["answer"], orig["stem"]), []
    if var["answer"] != orig["answer"]:
        problems.append("the correct option moved to another letter")
    qs = var.get("quantities") or []
    if not qs:
        problems.append("no changed quantities listed")
    names = [q["name"] for q in qs]
    if any(not NAME_RE.match(n) for n in names) or len(set(names)) != len(names):
        problems.append("quantity names are invalid or repeated")
    if problems:
        return problems, notes
    shown = [parse_number(o) for o in var["options"]]
    oshown = [parse_number(o) for o in orig["options"]]
    if any(s is None for s in shown):
        return ["each option must be a single number"], notes
    if any(s is None for s in oshown):
        return ["the original's options are not single numbers"], notes
    if len({round(s[0], 12) for s in shown}) < 4:
        problems.append("two options show the same number")
    i = "ABCD".index(var["answer"])
    old = {q["name"]: q["old"] for q in qs}
    new = {q["name"]: q["new"] for q in qs}
    try:
        got_old = evaluate(var["expression"], old)
        got_new = evaluate(var["expression"], new)
    except Unsafe as e:
        return problems + [f"expression: {e}"], notes
    o_val, o_dec = oshown["ABCD".index(orig["answer"])]
    if not close(got_old, o_val, o_dec):
        problems.append(f"the expression gives {got_old:.4g} for the original values, but the original answer is {o_val:g}")
    n_val, n_dec = shown[i]
    if not close(got_new, n_val, n_dec):
        problems.append(f"the expression gives {got_new:.4g} for the new values, but the correct option shows {n_val:g}")
    big = [q for q in qs if abs(q["new"] - q["old"]) >= min_change * max(abs(q["old"]), 1e-12)]
    if any(q["new"] == q["old"] for q in qs):
        problems.append("a listed quantity did not change")
    elif not big:
        problems.append(f"no quantity changed by at least {min_change:.0%}")
    if abs(n_val - o_val) < 0.05 * max(abs(o_val), 1e-12):
        problems.append("the correct answer is (almost) the same number as the original's")
    text_nums = _text_numbers(var["stem"] + " " + " ".join(var["options"]), subject)
    for q in qs:
        if not any(abs(t - q["new"]) <= 1e-9 * max(1, abs(q["new"])) + 1e-12 for t in text_nums):
            notes.append(f"{q['name']} = {q['new']:g} does not appear in the new question text")
    old_text = _text_numbers(var["stem"], subject)
    for q in qs:
        # an old value left in the stem (unless another quantity's NEW value happens to equal it)
        if any(abs(o["new"] - q["old"]) <= 1e-9 * max(1, abs(q["old"])) for o in qs if o is not q):
            continue
        if any(abs(t - q["old"]) <= 1e-9 * max(1, abs(q["old"])) + 1e-12 for t in old_text):
            problems.append(f"the old value {q['old']:g} of {q['name']} is still in the stem")
    if similarity(orig["stem"], var["stem"]) < 0.5:
        notes.append("the wording changed a lot, not just the numbers")
    return problems, notes


def check_context(orig, var, max_similarity=0.8):
    """Problems with a context variant (same shape as check_numbers)."""
    problems, notes = structure(var["stem"], var["options"], var["answer"], orig["stem"]), []
    if var["answer"] != orig["answer"]:
        problems.append("the correct option moved to another letter")
    sim = similarity(orig["stem"], var["stem"])
    if sim > max_similarity:
        problems.append(f"the stem is too similar to the original ({sim:.0%})")
    # Numbers in the stem normally stay; report it when they all changed (the physics may have changed too).
    a, b = set(numbers_in(orig["stem"])), set(numbers_in(var["stem"]))
    if a and not (a & b):
        notes.append("none of the original's numbers is in the new stem")
    return problems, notes
