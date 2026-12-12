"""Parametric templates: ONE AI call turns a structured question into a template (its input values as parameters with allowed ranges, and
formulas for every calculated value), and code then makes as many variants as wanted with NO further AI spend. Because every answer in a
variant is computed by code from the formulas, the mark scheme cannot disagree with the question, which was the commonest way for a
variant written by the AI to fail.

Validation (all free except the one solve):
  1. round trip: the template, filled in with the original's own values, must give the original's numbers and answers;
  2. every variant goes through the same code checks as an AI-written one (structure, numbers really changed, workings re-run);
  3. an independent blind solve of two variants (and of the original) must reach the template's answers.

Version 1 covers questions with no figure (class A); a table is allowed (its cells are templates too)."""
import math
import random
import re
from typing import Literal

from pydantic import BaseModel, Field

from . import structured_prompts as sp
from . import structured_schema as ss
from . import structured_verify as sv
from . import verify

ALL_REQUIRED = ss.ALL_REQUIRED
PLACEHOLDER = re.compile(r"\{([A-Za-z_]\w*)(?::([^{}]*))?\}")
MIN_CHANGE = 0.1          # a variant changes at least half of the parameters by at least this fraction


class TParam(BaseModel):
    model_config = ALL_REQUIRED
    name: str = Field(description="A short name: letters, digits, underscore, starting with a letter (m, v1, t_total)")
    original: float = Field(description="Its value in the original question")
    lo: float = Field(description="Smallest value a variant may use (realistic and about as awkward to calculate with as the original)")
    hi: float = Field(description="Largest value a variant may use")
    decimals: int = Field(description="Decimal places it is printed with, as in the original (0 for a whole number)")


class TDerived(BaseModel):
    model_config = ALL_REQUIRED
    name: str = Field(description="Name of a calculated quantity (an answer or a value used by a later part)")
    expr: str = Field(description="Arithmetic over parameters and EARLIER derived names: + - * / ** ( ) sqrt sin cos tan asin acos atan log log10 exp radians degrees abs floor ceil round pi (no % operator, min, max or conditions). "
                                  "Written with the quantity's full precision (no rounding)")


class TPart(BaseModel):
    model_config = ALL_REQUIRED
    label: str
    text: str = Field(description="The part's text with {name} where a parameter or derived value is printed")
    marks: int
    answer: Literal["lines", "value", "table", "space", "none"]
    lines: int
    prefix: str
    unit: str
    working: str = Field(description="Calculations only: ONE arithmetic expression over {placeholders} that gives the correct final value "
                                     "(the unrounded answer); '' if the part is not a calculation")
    mark_points: list[str] = Field(description="Exactly `marks` entries, with {name:.3g} where a value is printed")


class Template(BaseModel):
    model_config = ALL_REQUIRED
    applicable: bool = Field(description="False if the question has no input numbers that can be varied, depends on a figure, or cannot "
                                         "be written as a template without changing the science")
    reason: str = Field(description="Why not applicable; '' if applicable")
    context: str = Field(description="Opening text with {placeholders}; '' if none")
    table: list[list[str]] = Field(description="Table 1 (first row = headings); cells may hold {placeholders}; [] if none")
    params: list[TParam]
    derived: list[TDerived]
    constraints: list[str] = Field(description="Conditions every variant must meet, e.g. 'v2 > v1', 'm < 5'; [] if none")
    parts: list[TPart]


RULES = """You turn one Cambridge IGCSE {subject} structured question (with its mark scheme) into a PARAMETRIC TEMPLATE: the question as text with \
placeholders, so that code can print it with many different sets of input values. You are given the original question and mark scheme.

How to write the template:
- `params`: every INPUT value that can change (given masses, lengths, times, currents, temperatures, readings, table data ...), each with its \
  `original` value exactly as in the question, a realistic range `lo`..`hi` (same order of magnitude and as easy to calculate with as the original; \
  never zero or negative where that is unphysical) and the `decimals` it is printed with. Physical constants and data-sheet values (g = 9.8, \
  c = 3.0e8, specific heat capacities, relative atomic masses, the Faraday constant ...) and fixed set-up facts are NOT parameters: write them as plain \
  numbers in the text and in formulas.
- `derived`: each calculated quantity, in the order it is needed, as an arithmetic expression over parameters and earlier derived names. \
  Include the final answer of every calculation part, and every intermediate value the mark scheme states. Use full precision (no rounding in the \
  expression).
- Placeholders are written {{name}} (a parameter prints with its own decimals; a derived value prints with 3 significant figures) or \
  {{name:.2f}} / {{name:.3g}} (any Python format: choose the figures the original's mark scheme uses) or {{name:sci2}} (a standard form with 2 \
  significant figures, printed as 5.1 x 10^{{-4}}). Never write a literal brace for any other purpose.
- Every number in the question text, table and mark scheme that depends on a parameter or derived value is a placeholder, so that nothing printed \
  can contradict another value. In the opening text too: it must contain exactly the original's numbers when the original's values are filled in. Words that name a number ("double", "half") are not parameters; leave them as they are, but only if they stay true \
  for every allowed value (otherwise make the multiple a formula).
- Keep EVERY part, with the original's labels (written exactly), order and marks, and the original's wording except where a number is. \
  `marks` equals the number of `mark_points`: one entry per mark in Cambridge style (C1, M1, A1, B1; 'accept'/'ignore'). Where the mark scheme shows \
  working such as '0.45 x 9.8 = 4.4', write it with placeholders so every value in it is the variant's own.
- A part that is a calculation has `working`: ONE arithmetic expression over placeholders that gives the final value (for example '{{m}} * 9.8 * {{h}}'); \
  where it uses an earlier answer write that answer's placeholder. In `working` use only + - * / ** brackets, sqrt and pi: put any other function \
  (log, exp, sin, cos ...) into a `derived` quantity and write its placeholder. Other parts have '' as `working`.
- Choose `answer`, `lines`, `prefix` and `unit` for each part as an exam would ('value' for a single calculated value with a prefix such as 'E =' \
  and the unit, 'lines' for explanations, 'table' to complete the table, 'space' to draw, 'none' to tick or circle). Never 'grid'.
- `constraints`: inequalities that keep every variant sensible (an order between two values, a physical limit such as a speed below c). Never an \
  equality and never a demand that two independently chosen values match: when two quantities must be related (a mass and its moles, a \
  volume and a concentration, a total), make one a `derived` quantity of the other instead. Choose ranges wide enough that most draws meet every constraint.
- When the original has a table, put it in `table` with placeholders in the cells; at most 8 data rows.
- Not applicable (say why): no input values that can change, an answer that does not depend on the inputs, a figure the student must read or \
  draw on, a question that needs a picture to be understood, or one that cannot be done without changing the science.
- Write complete text. No '...'. Powers and subscripts with braces: m/s^{{2}}, 10^{{3}}, H_{{2}}O. No LaTeX. Reply only in the requested structure."""

CHEMISTRY = """

CHEMISTRY: keep the same substances, formulas and equations, so relative atomic and formula masses and molar ratios stay as they are; vary only measured \
or given quantities (masses, volumes, concentrations, times, temperatures, currents). Atomic masses are not parameters."""


def prompt(orig, subject):
    """(fixed rules, question text) of the template request."""
    rules = RULES.format(subject=subject) + (CHEMISTRY if subject == "Chemistry" else "")
    if orig.get("mode") == "words":
        rules += sp.WORDS + "\nIn the template the picture's values are parameters printed in the text."
    elif orig.get("mode") == "keep":
        rules += sp.KEEP + "\nThe template has no figures; refer to the picture in the part texts as the original does."
    return rules, "ORIGINAL QUESTION AND MARK SCHEME\n\n" + sp.question_text(orig) + "\n\n" + sp.required_parts(orig)


# ---------------------------------------------------------------- filling a template in
def _spec(spec, value, decimals):
    if spec and spec.startswith("sci"):
        digits = int(spec[3:] or 2)
        if value == 0:
            return "0"
        exp = math.floor(math.log10(abs(value)))
        text = f"{value / 10 ** exp:.{max(0, digits - 1)}f}"
        if float(text) >= 10:
            text, exp = f"{float(text) / 10:.{max(0, digits - 1)}f}", exp + 1
        return f"{text} x 10^{{{exp}}}"
    g = re.fullmatch(r"\.(\d+)g", spec or "")
    if g or (not spec and decimals is None):
        n = int(g.group(1)) if g else 3
        if value == 0:
            return "0"
        # significant figures written out in full (4500, not 4.5e+03): the mark scheme and the checks read plain numbers
        r = float(f"{value:.{n}g}")
        return f"{r:.{max(0, n - 1 - math.floor(math.log10(abs(r))))}f}"
    if spec:
        try:
            return format(value, spec)
        except (ValueError, TypeError):
            pass
    if decimals is not None:
        return f"{value:.{decimals}f}"
    return f"{value:.3g}"


def fill(text, env, decimals, plain=False):
    """`text` with every {name} / {name:spec} replaced. plain: for a `working` expression (full precision, no format). Raises KeyError for an
    unknown name."""
    def sub(m):
        v = env[m.group(1)]
        return f"{v:.10g}" if plain else _spec(m.group(2), v, decimals.get(m.group(1)))
    return PLACEHOLDER.sub(sub, text)


def names_used(tpl):
    texts = [tpl.context, *[c for r in tpl.table for c in r]]
    for p in tpl.parts:
        texts += [p.text, p.working, *p.mark_points]
    texts += [d.expr for d in tpl.derived]
    return {m.group(1) for t in texts for m in PLACEHOLDER.finditer(t)}


def evaluate(tpl, values):
    """{name: float} for the parameters (`values`) and every derived quantity."""
    env = dict(values)
    for d in tpl.derived:
        expr = fill(d.expr, env, {}, plain=True) if "{" in d.expr else d.expr
        try:
            env[d.name] = verify.evaluate(expr, env)
        except verify.Unsafe as e:
            raise verify.Unsafe(f"{e} in '{d.name} = {d.expr[:70]}'") from e
    return env


def holds(constraint, env):
    """A constraint such as 'v2 > v1', 'a < b <= c', 'x != 0' or several joined by 'and'."""
    for clause in re.split(r"\s+and\s+|&&", constraint):
        parts = re.split(r"(<=|>=|!=|==|<|>)", clause)
        try:
            vals = [verify.evaluate(p.strip(), env) for p in parts[0::2]]
        except verify.Unsafe as e:
            raise verify.Unsafe(f"{e} in the constraint '{constraint[:70]}'") from e
        ops = parts[1::2]
        for a, b, op in zip(vals, vals[1:], ops):
            if not {"<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b, "!=": a != b, "==": a == b}[op]:
                return False
    return True


def instance(tpl, values):
    """(variant dict, env) for one set of parameter values. Raises if the template does not work."""
    env = evaluate(tpl, values)
    dec = {p.name: p.decimals for p in tpl.params}

    def fl(t):
        return fill(t, env, dec)
    def working(p):
        w = fill(p.working, env, dec, plain=True) if p.working.strip() else ""
        if re.search(r"[A-Za-z_]", w.replace("e-", "").replace("e+", "").replace("e", "")):     # sin(), log() ...: the checks read plain arithmetic only
            w = f"{verify.evaluate(w, {}):.10g}"
        return w
    parts = [{"label": p.label, "text": fl(p.text), "marks": p.marks, "answer": p.answer, "lines": p.lines, "prefix": p.prefix, "unit": p.unit,
              "figure": 0, "working": working(p), "mark_points": [fl(m) for m in p.mark_points]} for p in tpl.parts]
    changed = [f"{p.name} {p.original:.{p.decimals}f} -> {values[p.name]:.{p.decimals}f}" for p in tpl.params if abs(values[p.name] - p.original) > 1e-12]
    return {"context": fl(tpl.context), "table": [[fl(c) for c in r] for r in tpl.table], "figures": [], "parts": parts, "setting": "",
            "changed": changed}, env


def original_values(tpl):
    return {p.name: p.original for p in tpl.params}


def static_problems(tpl):
    """Faults that need no original to see (names, ranges, placeholders)."""
    probs, names = [], set()
    for p in tpl.params:
        if not re.fullmatch(r"[A-Za-z_]\w*", p.name) or p.name in verify.FUNCS or p.name == "pi":
            probs.append(f"parameter name '{p.name}' is not a plain name")
        if p.name in names:
            probs.append(f"name '{p.name}' is used twice")
        names.add(p.name)
        if not p.lo <= p.original <= p.hi:
            probs.append(f"parameter {p.name}: its original value {p.original:g} is outside its range {p.lo:g}..{p.hi:g}")
        if not 0 <= p.decimals <= 6:
            probs.append(f"parameter {p.name}: decimals must be 0 to 6")
    for d in tpl.derived:
        if d.name in names:
            probs.append(f"name '{d.name}' is used twice")
        names.add(d.name)
    unknown = names_used(tpl) - names
    if unknown:
        probs.append("placeholders with no parameter or derived value: " + ", ".join(sorted(unknown)))
    for p in tpl.parts:
        if len(p.mark_points) != p.marks:
            probs.append(f"part {p.label}: {p.marks} marks but {len(p.mark_points)} mark points")
    return probs


def _nums(text, chem=False):
    """The numbers of a text, not counting figure and table labels ('Fig. 2.1', 'Table 1') or, in chemistry, the digits inside formulas
    (H2SO4, 2H2O, Cu2+)."""
    t = sv.FIG_TABLE_REF.sub(" ", str(text).replace("_{", "").replace("^{", "").replace("}", ""))
    return verify.numbers_in(sv.strip_formulas(t) if chem else t)


def _close(a, b, rel=0.02):
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-300)


def _same_numbers(a, b):
    a, b = sorted(a), sorted(b)
    return len(a) == len(b) and all(_close(x, y) for x, y in zip(a, b))


def roundtrip_problems(tpl, orig):
    """The template filled with the original's own values must give the original's numbers (text, table) and answers (workings)."""
    try:
        var, _ = instance(tpl, original_values(tpl))
    except Exception as e:  # noqa: BLE001 - any failure here means the template does not work
        return [f"the template does not run with the original's values ({type(e).__name__}: {str(e)[:100]})"]
    probs = []
    chem = str(orig.get("subject", "")).lower() == "chemistry"
    want = [p["label"].replace(" ", "") for p in orig["parts"]]
    have = [p["label"].replace(" ", "") for p in var["parts"]]
    if want != have:
        return [f"the parts must be exactly {', '.join(want)} in that order, not {', '.join(have)}"]
    old = {s["label"].replace(" ", ""): s["points"] for s in orig["scheme"]}
    for op, vp in zip(orig["parts"], var["parts"]):
        if op["marks"] != vp["marks"]:
            probs.append(f"part {vp['label']} must be worth {op['marks']} marks, not {vp['marks']}")
        a, b = _nums(op["text"], chem), _nums(vp["text"], chem)
        if orig.get("mode") == "words":          # the picture's values are added to the text: the original's own numbers must all be there
            ok = all(any(_close(x, y) for y in b) for x in a)
        else:
            ok = _same_numbers(a, b)
        if not ok:
            probs.append(f"part {vp['label']}: with the original's values the text has the numbers {[round(x, 4) for x in sorted(b)][:6]}, "
                         f"the original had {[round(x, 4) for x in sorted(a)][:6]}")
        if vp["working"].strip():
            try:
                val = verify.evaluate(vp["working"], {})
            except Exception:  # noqa: BLE001
                probs.append(f"part {vp['label']}: the working '{vp['working'][:60]}' is not arithmetic")
                continue
            if not sv.has_value(val, old.get(vp["label"].replace(" ", ""), []), rel=0.05):
                probs.append(f"part {vp['label']}: with the original's values the working gives {val:.4g}, which the original's mark scheme does not show")
    if orig.get("tables"):
        if not _same_numbers(verify.numbers_in(" ".join(c for r in orig["tables"][0] for c in r)),
                             verify.numbers_in(" ".join(c for r in var["table"] for c in r))):
            probs.append("with the original's values Table 1 does not give the original's numbers")
    a, b = _nums(orig.get("context", ""), chem), _nums(var["context"], chem)
    if not (all(any(_close(x, y) for y in b) for x in a) if orig.get("mode") == "words" else _same_numbers(a, b)):
        probs.append(f"with the original's values the opening text has the numbers {[round(x, 4) for x in sorted(b)][:8]}, the original had "
                     f"{[round(x, 4) for x in sorted(a)][:8]}: every number of the opening text is either the same plain number or a placeholder")
    return probs


def make_instances(tpl, orig, n, seed=0, tries=1500):
    """([(variant dict, notes, values)], last problem list): up to n variants with new random values, each already through the code checks. At
    least half of the parameters change by MIN_CHANGE or more, two variants differ in at least one parameter by that much, every constraint holds."""
    rng = random.Random(seed)
    got, seen, last = [], [], []
    why = {"too close to the original": 0, "too close to another variant": 0, "constraint": 0, "formula error": 0}
    # a parameter whose range is (nearly) a single value cannot change by MIN_CHANGE, so it does not count towards "half the parameters change"
    movable = [p for p in tpl.params if p.hi - p.lo >= 1.5 * MIN_CHANGE * max(abs(p.original), 1e-300)]
    need = max(1, math.ceil(len(movable) / 2))
    base = original_values(tpl)

    def far(a, b):
        return sum(1 for p in movable if abs(a[p.name] - b[p.name]) >= MIN_CHANGE * max(abs(b[p.name]), 1e-300) or (b[p.name] == 0 and a[p.name] != 0))
    for _ in range(tries):
        if len(got) >= n:
            break
        vals = {p.name: float(f"{round(rng.uniform(p.lo, p.hi), p.decimals):.10g}") for p in tpl.params}
        if far(vals, base) < need:
            why["too close to the original"] += 1
            continue
        if any(far(vals, s) < 1 for s in seen):
            why["too close to another variant"] += 1
            continue
        try:
            env = evaluate(tpl, vals)
            if not all(holds(c, env) for c in tpl.constraints) or any(not math.isfinite(x) for x in env.values()):
                why["constraint"] += 1
                continue
            var, _ = instance(tpl, vals)
        except Exception as e:  # noqa: BLE001 - a draw the formulas cannot handle (divide by zero ...) is skipped
            last = [f"{type(e).__name__}: {str(e)[:80]}"]
            why["formula error"] += 1
            continue
        problems, notes, var = sv.check_variant("numbers", orig, var)
        if problems:
            last = problems
            continue
        got.append((var, notes, vals))
        seen.append(vals)
    if not last and not got:
        last = ["constraints too tight (draws rejected: " + ", ".join(f"{v} {k}" for k, v in why.items() if v) + ")"]
    return got, last
