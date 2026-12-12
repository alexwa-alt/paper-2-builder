"""Code checks for rewritten STRUCTURED questions (layers 1 and 2 of PLAN-alternative-structured.md): the shape, the marks, the
arithmetic of every calculation part, and whether the question really changed. The AI-based checks (blind solve and mark,
equivalence audit) are in structured_generate.py.

Everything here works on plain dicts shaped like structured_schema.SVariant, and on `prep` dicts (see prepare in
structured_generate.py): {context, tables: [rows], figures: [text], parts: [{label, marks, text}], scheme: [{label, marks, points}]}."""
import copy
import re

from . import structured_schema  # noqa: F401  (puts scripts/generator on sys.path)
from . import verify

import checks as gchecks  # noqa: E402  (scripts/generator/checks.py)

SUP = dict(zip("0123456789+-−()ni", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁽⁾ⁿⁱ"))
SUB = dict(zip("0123456789+-−()aehijklmnoprstuvx", "₀₁₂₃₄₅₆₇₈₉₊₋₋₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ"))
MARKUP = re.compile(r"([\^_])\{([^{}]*)\}")


def unicodeize(text):
    """'m/s^{2}' -> 'm/s²', 'H_{2}O' -> 'H₂O', '10^{-4}' -> '10⁻⁴' (what the page renderer and the generator's checks use).
    A power or subscript with a character that has no such form is written plainly (V_c, x^q) rather than rejected."""
    def one(m):
        table = SUP if m.group(1) == "^" else SUB
        inner = m.group(2).replace(" ", "")
        return "".join(table[c] for c in inner) if inner and all(c in table for c in inner) else m.group(1) + m.group(2)
    return MARKUP.sub(one, text)


def unicodeize_all(obj):
    """The same, on every string in a nested dict / list (a variant)."""
    if isinstance(obj, str):
        return unicodeize(obj)
    if isinstance(obj, list):
        return [unicodeize_all(x) for x in obj]
    if isinstance(obj, dict):
        return {k: unicodeize_all(v) for k, v in obj.items()}
    return obj


LEAD = re.compile(r"\b([ABCMQ]\d)\s+(?=[\d(])")


def plain_points(points):
    """Mark points as the generator's number reader should see them: 'A1 120 000 N' -> 'A1: 120 000 N' (else the 1 of A1 joins the
    digit group and the value reads as 1 120 000)."""
    return [LEAD.sub(r"\1: ", m) for m in points]


GROUPS = re.compile(r"(?<![\d.,])(\d{1,3})((?:[ \u00a0\u2009,]\d{3})+)(?![\d])")
RANGE = re.compile(r"([-−]?\d+(?:\.\d+)?)\s*(?:to|-|–)\s*([-−]?\d+(?:\.\d+)?)")


def has_value(value, points, rel=0.05):
    """Does any mark point show `value` (within rounding: `rel`, default 5%, which allows 1435 -> 1400), or a range containing it?
    Unlike the generator's reader this works for tiny and huge values (4.5 x 10^-13) and reads '120 000' as one number."""
    for text in plain_points(points):
        t = GROUPS.sub(lambda m: m.group(1) + re.sub(r"\D", "", m.group(2)), str(text))
        for m in RANGE.finditer(t):
            lo, hi = sorted((float(m.group(1).replace("−", "-")), float(m.group(2).replace("−", "-"))))
            if lo <= value <= hi:
                return True
        for n in verify.numbers_in(t):
            if abs(value - n) <= rel * max(abs(n), 1e-300):
                return True
    return False


ELLIPSIS = re.compile(r"(?<!\.)\.\.\.(?!\.)|…")


def prep_of(var):
    """A variant dict as a `prep` dict (what the prompts and the render step read)."""
    return {"context": var.get("context", ""),
            "tables": [var["table"]] if var.get("table") else [],
            "figures": [__import__("alternatives.structured_prompts", fromlist=["x"]).figure_text(f) for f in var.get("figures") or []],
            "parts": [{"label": p["label"], "marks": p["marks"], "text": p["text"]} for p in var.get("parts") or []],
            "scheme": [{"label": p["label"], "marks": p["marks"], "points": list(p.get("mark_points") or [])} for p in var.get("parts") or []]}


def _all_text(q):
    cells = [c for rows in q.get("tables") or [] for r in rows for c in r]
    return " ".join([q.get("context", ""), *cells, *[p["text"] for p in q["parts"]]])


def clean_working(w, mark_points):
    """(value, expression). The AI sometimes writes a worked line ('V = 9.0*2.0/6.0 = 3.0 V') where an expression is wanted. Read
    × ÷ − as * / -, and if there are '=' signs take the first piece that is an expression whose value a mark point shows."""
    norm = lambda s: s.replace("×", "*").replace("÷", "/").replace("−", "-").replace("–", "-").replace("—", "-").replace("·", "*").replace(",", "").strip()
    w = norm(w)
    try:
        return verify.evaluate(w, {}), w
    except (ValueError, KeyError, ZeroDivisionError, OverflowError):
        if "=" not in w:
            raise
    first_error, first_ok = None, None
    for seg in w.split("="):
        seg = seg.strip()
        try:
            val = verify.evaluate(seg, {})
        except (ValueError, KeyError, ZeroDivisionError, OverflowError) as e:
            first_error = first_error or e
            continue
        if has_value(val, mark_points):
            return val, seg
        first_ok = first_ok or (val, seg)
    if first_ok:
        return first_ok            # a real expression whose value no mark point shows: the caller reports that clearly
    raise ValueError(str(first_error or "no expression"))


def fix_figures(var):
    """Mechanical slips in figure use that code can put right without asking the AI again: a circuit with no supply kind, and a
    plotting part that is not tied to the (only) grid figure."""
    figs = var.get("figures") or []
    for f in figs:
        if f.get("kind") == "circuit" and f.get("supply") not in ("cell", "battery", "dc", "ac"):
            f["supply"] = "battery" if any("battery" in str(c).lower() for c in (var.get("context") or "").split()) else "dc"
    grids = [k for k, f in enumerate(figs, 1) if f.get("kind") == "grid"]
    if len(grids) == 1:
        for p in var.get("parts") or []:
            if p.get("answer") == "grid" and p.get("figure") != grids[0]:
                p["figure"] = grids[0]
    return var


def check_structure(orig, var):
    """(problems, var) where var is the variant with the generator's quiet clean-ups applied. orig: the `prep` of the original."""
    q = fix_figures(copy.deepcopy(var))
    for p in q.get("parts") or []:                 # a worked line becomes its expression before the generator's own check reads it
        w = (p.get("working") or "").strip()
        if w:
            try:
                p["working"] = clean_working(w, plain_points(p.get("mark_points") or []))[1]
            except (ValueError, KeyError, ZeroDivisionError, OverflowError):
                pass
    shown = unicodeize_all(q)                      # the generator's checks read powers as printed: 10⁻⁴, not 10^{-4}
    shown.update(subpoints=["x"], skills=["x"], difficulty=2, summary="x")
    for p in shown["parts"]:
        p["mark_points"] = plain_points(p["mark_points"])
    zero = {p["label"].replace(" ", "") for p in orig["parts"] if p["marks"] == 0}
    want_labels = {p["label"].replace(" ", "") for p in orig["parts"]}
    total = sum(p["marks"] for p in orig["parts"])
    errs = gchecks.check_structured(shown, {"x"}, {"x"}, marks_range=(total, total))
    keep = []
    for e in errs:
        if "no mark point contains" in e:
            continue                                           # replaced by our own reader below (works for tiny and huge values)
        if e.startswith("give between 3 and 8 parts") and not 3 <= len(orig["parts"]) <= 10:
            continue                                           # the original has that many parts, so must the variant
        m = re.match(r"label parts .*; '(.*)' is not a part label", e)
        if m and m.group(1) in want_labels:
            continue                                           # deeper labels such as (b)(iii)1 are the original's own
        if any(e == f"part {lab} must be worth at least 1 mark" for lab in zero):
            continue                                           # an introduction such as "(a)" before "(a)(i)" has no marks
        if e.startswith("describe the investigation") and len(orig.get("context", "")) < 40:
            continue
        keep.append(e)
    problems = keep
    for p in q["parts"]:
        w = (p.get("working") or "").strip()
        if w:
            try:
                val, w = clean_working(w, p["mark_points"])
                p["working"] = w
            except (ValueError, KeyError, ZeroDivisionError, OverflowError):
                problems.append(f"part {p['label']}: the working '{w}' is not a plain arithmetic expression")
                continue
            if not has_value(val, p["mark_points"]):
                problems.append(f"part {p['label']}: the working gives {val:.4g}, which no mark point shows: check the science and the arithmetic")
    labels = [p["label"] for p in q["parts"]]
    want = [p["label"].replace(" ", "") for p in orig["parts"]]
    if labels != want:
        problems.append(f"the parts must be exactly {', '.join(want)} in that order, not {', '.join(labels)}")
    else:
        for p, o in zip(q["parts"], orig["parts"]):
            if p["marks"] != o["marks"]:
                problems.append(f"part {p['label']} must be worth {o['marks']} marks like the original, not {p['marks']}")
    text = " ".join([q["context"], *[p["text"] for p in q["parts"]], *[m for p in q["parts"] for m in p["mark_points"]]])
    if ELLIPSIS.search(text):
        problems.append("the text contains '...': write everything out in full")
    return problems, q


FIG_TABLE_REF = re.compile(r"\b(Fig(ure|\.)?|Table)\s*\d+(\.\d+)?", re.I)


# Physical constants and standard values stay the same in every variant, so they are not inputs that must change.
CONSTANTS = (3e8, 1.6e-19, 9.8, 9.81, 10.0, 6.63e-34, 8.31, 6.02e23, 4200.0, 4180.0, 3.34e5, 2.26e6, 340.0, 330.0, 1.0e5, 1.01e5)


def _numbers(q):
    # the first column of a table is usually the independent variable (time, current ...): its steps may stay
    cells = [c for rows in q.get("tables") or [] for r in rows[1:] for c in r[1:]]
    text = " ".join([q.get("context", ""), *cells, *[p["text"] for p in q["parts"]]])
    text = FIG_TABLE_REF.sub(" ", text)                         # "Fig. 1.1" and "Table 1" are labels, not data
    return [n for n in verify.numbers_in(text)
            if not (n == int(n) and 0 <= n <= 3) and not any(abs(n - c) <= 1e-9 * max(1.0, abs(c)) for c in CONSTANTS)]


def calc_values(var):
    """{label: value} for each part whose `working` can be evaluated."""
    out = {}
    for p in var.get("parts") or []:
        w = (p.get("working") or "").strip()
        if w:
            try:
                out[p["label"]] = verify.evaluate(w, {})
            except (ValueError, KeyError, ZeroDivisionError, OverflowError):
                pass
    return out


def check_numbers(orig, var):
    """Did the numbers really change? orig: prep of the original; var: the variant dict (clean-ups applied)."""
    problems = []
    mine = prep_of(var)
    before = {round(n, 6) for n in _numbers(orig)}
    after = {round(n, 6) for n in _numbers(mine)}
    if not before:
        problems.append("the original has no numbers to change")
        return problems
    kept = before & after
    # A question with a graph or circuit has fixed set-up values (time points, axis steps) that rightly stay, so there it is enough
    # that most of the numbers changed and that every calculated answer changed (checked below).
    limit = 0.75 if orig.get("figures") else 0.5
    if len(kept) > len(before) * limit:
        problems.append(f"most of the original's numbers are still there ({', '.join(f'{k:g}' for k in sorted(kept)[:5])}): change the inputs")
    # every calculation answer of the original must be gone from the variant's mark scheme (as a value of the matching part)
    old_scheme = {s["label"]: s["points"] for s in orig["scheme"]}
    values = calc_values(var)
    if values:
        same = [lab for lab, v in values.items() if has_value(v, old_scheme.get(lab, []), rel=0.02)]
        if len(same) == len(values):
            problems.append("every calculated answer is the same as the original's: the values did not change")
    return problems


def check_context(orig, var, max_similarity=0.8):
    problems = []
    mine = prep_of(var)
    if not (var.get("setting") or "").strip():
        problems.append("name the new setting in `setting`")
    if verify.similarity(_all_text(orig), _all_text(mine)) > max_similarity:
        problems.append("the wording is too close to the original: change the setting more")
    return problems


def check_variant(kind, orig, var):
    """(problems, notes, cleaned variant) for one variant of the given kind."""
    problems, var = check_structure(orig, var)
    if problems:
        return problems, [], var
    problems = []
    if kind in ("numbers", "both"):
        problems += check_numbers(orig, var)
    if kind in ("context", "both"):
        problems += check_context(orig, var)
    notes = []
    if not any((p.get("working") or "").strip() for p in var["parts"]) and any(
            re.search(r"\b(calculate|determine)\b", p["text"], re.I) for p in var["parts"]):
        notes.append("check: a calculation part has no `working`, so its arithmetic was not re-run by code")
    return problems, notes, var
