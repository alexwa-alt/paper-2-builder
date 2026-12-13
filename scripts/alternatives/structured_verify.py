"""Code checks for rewritten STRUCTURED questions (layers 1 and 2 of PLAN-alternative-structured.md): the shape, the marks, the
arithmetic of every calculation part, and whether the question really changed. The AI-based checks (blind solve and mark,
equivalence audit) are in structured_generate.py.

Everything here works on plain dicts shaped like structured_schema.SVariant, and on `prep` dicts (see prepare in
structured_generate.py): {context, tables: [rows], figures: [text], parts: [{label, marks, text}], scheme: [{label, marks, points}]}."""
import copy
import json
import re

from . import structured_schema  # noqa: F401  (puts scripts/generator on sys.path)
from . import verify

import checks as gchecks  # noqa: E402  (scripts/generator/checks.py)
import circuits  # noqa: E402  (scripts/generator/circuits.py)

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


def _unellipse(text):
    return re.sub(r"\s{2,}", " ", ELLIPSIS.sub(" ", text)).replace(" ,", ",").replace(" .", ".").strip() if ELLIPSIS.search(text) else text


def prep_of(var):
    """A variant dict as a `prep` dict (what the prompts and the render step read)."""
    pics = [f for f in var.get("figures") or [] if f.get("kind") == "keep"]
    return {**({"pictures": pics} if pics else {}), "context": var.get("context", ""),
            "tables": [var["table"]] if var.get("table") else [],
            "figures": [__import__("alternatives.structured_prompts", fromlist=["x"]).figure_text(f) for f in var.get("figures") or []],
            "parts": [{"label": p["label"], "marks": p["marks"], "text": p["text"]} for p in var.get("parts") or []],
            "scheme": [{"label": p["label"], "marks": p["marks"], "points": list(p.get("mark_points") or [])} for p in var.get("parts") or []]}


def _all_text(q):
    cells = [c for rows in q.get("tables") or [] for r in rows for c in r]
    return " ".join([q.get("context", ""), *cells, *[p["text"] for p in q["parts"]]])


THOUSANDS = re.compile(r"(?<=\d)[ \u00a0\u2009](?=\d{3}(?!\d))")
UNIT_TAIL = re.compile(r"\s*(?:%|[A-Za-zΩμ°]+(?:\s*/\s*[A-Za-z]+)?(?:\^?-?\d)?)\s*$")
FLOORS = re.compile(r"\b(floor|ceil|round)\b")


def _eval_piece(seg):
    """The value of one piece of a worked line. A trailing unit or % is dropped (22.5 % -> 22.5) if the piece does not read as it is."""
    try:
        return verify.evaluate(seg, {})
    except (ValueError, KeyError, ZeroDivisionError, OverflowError):
        bare = UNIT_TAIL.sub("", seg).strip()
        if bare and bare != seg:
            return verify.evaluate(bare, {}), bare
        raise


def lab(label):
    """A part label as it is compared: '(a)(ii)1.' and '(a)(ii)1' are the same part (the marker and the solver often drop the full stop)."""
    return str(label).replace(" ", "").rstrip(".:").lower()


HEADING_PAREN = re.compile(r"^(.*?)\s*[\(\[]\s*([^()\[\]]+?)\s*[\)\]]\s*$|^(.*?)\s+in\s+([A-Za-z°µμΩ/^0-9\-]+)$")


def fix_table_headings(var, orig=None):
    """Table column headings must read 'quantity / unit' when the column holds numbers: 'speed (m/s)' and 'speed in m/s' become
    'speed / m/s'; a bare 'speed' takes the unit of the original's heading in the same column when that has one."""
    rows = var.get("table") or []
    if len(rows) < 2:
        return var
    before = ((orig or {}).get("tables") or [[]])[0]
    old_heads = before[0] if before else []
    for j, head in enumerate(rows[0]):
        col = [r[j] for r in rows[1:] if j < len(r) and r[j]]
        if not col or not all(gchecks.is_number(c) for c in col) or gchecks.HEADING_UNIT.search(head) or gchecks.NO_UNIT.search(head):
            continue
        m = HEADING_PAREN.match(head.strip())
        if m:
            name, unit = (m.group(1), m.group(2)) if m.group(1) is not None else (m.group(3), m.group(4))
            if name.strip() and unit.strip():
                rows[0][j] = f"{name.strip()} / {unit.strip()}"
                continue
        if j < len(old_heads) and "/" in old_heads[j]:
            rows[0][j] = f"{head.strip()} / {old_heads[j].split('/', 1)[1].strip()}"
    return var


def check_picture_words(kind, orig, var):
    """A picture left out and put into words must keep every value it showed (a new value when the numbers change)."""
    if orig.get("mode") not in ("words", "mixed"):
        return []
    pic = {float(f"{n:.6g}") for n in _picture_numbers(orig)}
    if not pic:
        return []
    mine = {float(f"{n:.6g}") for n in _numbers(prep_of(var))}
    if kind == "context":
        missing = sorted(n for n in pic if n not in mine)
        return [f"the picture's values ({', '.join(f'{n:g}' for n in missing[:4])}) are missing from the text: state every value the picture showed in words"] if missing else []
    had = {float(f"{n:.6g}") for n in _numbers(orig)} | pic
    if len(mine) < len(had) - 1:
        shown = ", ".join(f"{n:g}" for n in sorted(pic)[:10])
        return [f"the question has {len(mine)} distinct numbers but the original (with its picture) had {len(had)}: state every value the picture showed "
                f"(the original's were {shown}), each with its own NEW value, in the opening text or the part texts"]
    return []


def words_descs(orig):
    """The descriptions of the original's pictures that are left out and put into words: all of them (words), or the "words" ones (mixed)."""
    figs = orig.get("figures") or []
    if orig.get("mode") == "words":
        return list(figs)
    if orig.get("mode") == "mixed":
        return [d for d, m in zip(figs, orig.get("fig_modes") or []) if m == "words"]
    return []


AXIS_SENTENCE = re.compile(r"\b(axis|axes)\b", re.I)
AXIS_SCALE = re.compile(r"\b(scale|labels?|labelled at|ticks?|steps?|marked at)\b", re.I)


def _values_in(descs):
    """The data numbers in picture descriptions: the numbers that the scale of an axis is labelled with (0, 2, 4 ... 12) are the
    drawing's frame, not values the picture shows, so sentences that only describe an axis scale are left out."""
    sentences = [x for d in descs for x in re.split(r"(?<=[.;])\s+", FIG_TABLE_REF.sub(" ", d))
                 if not (AXIS_SENTENCE.search(x) and AXIS_SCALE.search(x))]
    return [n for n in verify.numbers_in(" ".join(sentences))
            if not (n == int(n) and 0 <= n <= 3) and not any(abs(n - c) <= 1e-9 * max(1.0, abs(c)) for c in CONSTANTS)]


def _picture_numbers(orig):
    return _values_in(words_descs(orig))


def _inputs(q):
    """The numbers a variant must change: those in the text and tables; when there are none there (the question's numbers are all in a
    figure: a bar chart put into words, a graph that is redrawn) the numbers its figures show, axis scales included."""
    return _numbers(q) or [n for d in q.get("figures") or [] for n in _scale_and_values(d)]


def _scale_and_values(desc):
    return [n for n in verify.numbers_in(FIG_TABLE_REF.sub(" ", desc)) if not (n == int(n) and 0 <= n <= 3)]


LABEL = re.compile(r"^\s*[A-Za-z][A-Za-z ()/'-]{0,30}:\s*")


def _segments(w):
    """The pieces of a worked line to try as an expression: for 'dog: 126 / 90 = 1.4; hamster: 1.13 / 0.8 = 1.41' the pieces of each
    ;-separated step with its 'label:' dropped, then each side of its '=' signs."""
    for step in re.split(r"[;\n]", w):
        step = LABEL.sub("", step).strip()
        if not step:
            continue
        yield step
        if "=" in step:
            yield from step.split("=")


def clean_working(w, mark_points):
    """(value, expression). The AI sometimes writes a worked line ('V = 9.0*2.0/6.0 = 3.0 V', 'floor(a/b)', '100 × 3600 / 16 000 = 22.5 %') where
    an expression is wanted. Read × ÷ − as * / -, join digit groups ('16 000'), drop a trailing unit or %, and if there are '=' signs take the
    first piece that is an expression whose value a mark point shows. floor/ceil/round are worked out here (the answer is then a plain number)."""
    norm = lambda s: THOUSANDS.sub("", s.replace("×", "*").replace("÷", "/").replace("−", "-").replace("–", "-").replace("—", "-").replace("·", "*").replace(",", "").strip())
    w = norm(w)

    def read(seg):
        got = _eval_piece(seg)
        val, expr = (got, seg) if not isinstance(got, tuple) else got
        if FLOORS.search(expr):
            expr = f"{val:.10g}"
        return val, expr

    try:
        return read(w)
    except (ValueError, KeyError, ZeroDivisionError, OverflowError):
        if not re.search(r"[=;:\n]", w):
            raise
    first_error, first_ok = None, None
    for seg in _segments(w):
        seg = seg.strip()
        try:
            val, expr = read(seg)
        except (ValueError, KeyError, ZeroDivisionError, OverflowError) as e:
            first_error = first_error or e
            continue
        if has_value(val, mark_points):
            return val, expr
        first_ok = first_ok or (val, expr)
    if first_ok:
        return first_ok            # a real expression whose value no mark point shows: the caller reports that clearly
    raise ValueError(str(first_error or "no expression"))


LEADING_NOTE = re.compile(r"^(accept|allow|ignore|reject|ecf|or|owtte|condone)\b", re.I)


def merge_points(var):
    """A part with more mark points than marks: the AI often writes an 'accept ...' note or a second half of the same step as its own point.
    Join the points (a note joins the point before it, else the two shortest neighbours) until there is one per mark. A part with too FEW
    points is left alone (code cannot invent a mark point)."""
    for p in var.get("parts") or []:
        pts = [m for m in p.get("mark_points") or [] if str(m).strip()]
        while p.get("marks", 0) >= 1 and len(pts) > p["marks"]:
            k = next((i for i in range(1, len(pts)) if LEADING_NOTE.match(pts[i].strip())), None)
            if k is None:
                k = min(range(1, len(pts)), key=lambda i: len(pts[i - 1]) + len(pts[i]))
            pts[k - 1:k + 1] = [pts[k - 1].rstrip(" .;") + "; " + pts[k]]
        if pts:
            p["mark_points"] = pts
    return var


def _fix_line(fig):
    """A graph marked 'straight' whose points are not on a line (the generator wants r² of 0.995): points that are nearly on the line are
    moved onto it (a small change); points that clearly are not are shown as the smooth curve they follow, or as crosses only."""
    pts = [list(p) for p in fig.get("points") or [] if len(p) == 2]
    if fig.get("line") != "straight" or len(pts) < 4:
        return
    m, c, r2 = gchecks.fit_line(pts)
    if r2 >= gchecks.STRAIGHT_R2:
        return
    if r2 >= 0.985:
        y_max = fig.get("y_max") or 0
        moved = [[x, round(m * x + c, 3)] for x, _ in pts]
        if all(0 <= y <= y_max for _, y in moved):
            fig["points"] = moved
            return
    ys = [y for _, y in sorted(pts)]
    steps = [b - a for a, b in zip(ys, ys[1:])]
    fig["line"] = "curve" if all(d >= 0 for d in steps) or all(d <= 0 for d in steps) else "none"


def _fix_voltmeters(fig):
    """A voltmeter 'across the thermistor' when the component is labelled 'TH' (or 'R1'): use the label of the one component that matches
    by kind or by name; if the matching component has no label, give it one. Anything unclear is left for the check to report."""
    labels, parsed = set(), []
    for i, token in enumerate(list(fig.get("series") or []) + [t for b in fig.get("parallel") or [] for t in b]):
        try:
            kind, label = circuits.parse(token)
        except ValueError:
            continue
        parsed.append((token, kind, label))
        if label:
            labels.add(label)
    out = []
    for v in fig.get("voltmeters") or []:
        if v in labels:
            out.append(v)
            continue
        low = str(v).lower().replace(" ", "")
        hit = [l for l in labels if l.lower() == low or l.lower().startswith(low) or low.startswith(l.lower())]
        if len(hit) != 1:
            hit = [l for _, k, l in parsed if l and str(k).lower() == low]
        if len(hit) == 1:
            out.append(hit[0])
            continue
        bare = [t for t, k, l in parsed if not l and str(k).lower() == low]
        if len(bare) == 1 and low[:1].isalpha():
            new = low[:1].upper() + "1"
            while new in labels:
                new = low[:1].upper() + str(int(new[1:]) + 1)
            for key in ("series",):
                fig[key] = [f"{t} {new}" if t == bare[0] else t for t in fig.get(key) or []]
            fig["parallel"] = [[f"{t} {new}" if t == bare[0] else t for t in b] for b in fig.get("parallel") or []]
            labels.add(new)
            out.append(new)
            continue
        out.append(v)
    fig["voltmeters"] = out


def _fix_readings(var):
    """A scale figure whose pointer reading is not the value the mark scheme of the part using it gives: the picture is redrawn to show
    the mark scheme's value (the downstream arithmetic is built on that number), when it lies on a division the student can read."""
    import figures as figs
    parts = var.get("parts") or []
    for k, f in enumerate(var.get("figures") or [], 1):
        if f.get("kind") != "scale":
            continue
        try:
            lo, hi, major, minor = figs.scale_values(f)
            r = float(f["reading"])
        except (KeyError, TypeError, ValueError):
            continue
        users = [p for p in parts if p.get("figure") == k]
        points = [m for p in users for m in plain_points(p.get("mark_points") or [])]
        if not users or any(has_value(r, [m], rel=1e-9) or (has_value(r - minor, [m], rel=1e-9) and has_value(r + minor, [m], rel=1e-9)) for m in points):
            continue
        first = next((verify.numbers_in(m) for m in points if verify.numbers_in(m)), [])
        if not first:
            continue
        n = first[0]
        half = minor / 2
        snapped = lo + round((n - lo) / half) * half
        if lo <= snapped <= hi and abs(snapped - n) <= 1e-6 * max(1.0, abs(n)):
            f["reading"] = float(f"{snapped:.10g}")
            var.setdefault("autofixed", []).append(f"Fig. {k} reading drawn as {snapped:g} to match the mark scheme")


def fix_figures(var, orig=None):
    """Mechanical slips in figure use that code can put right without asking the AI again: a circuit with no supply kind, and a
    plotting part that is not tied to the (only) grid figure."""
    mode = (orig or {}).get("mode")
    first = 1
    if mode == "keep" and (orig or {}).get("pictures"):
        var["figures"] = copy.deepcopy(orig["pictures"])         # the original pictures, in order: the AI does not draw them
    elif mode == "mixed":                                        # the AI's own drawings (Fig. 1 ...) then the kept pictures
        drawn = [f for f in var.get("figures") or [] if f.get("kind") != "keep"][:(orig.get("fig_modes") or []).count("draw")]
        first = len(drawn) + 1
        var["figures"] = drawn + copy.deepcopy(orig.get("pictures") or [])
    if mode in ("keep", "mixed") and (orig or {}).get("pictures"):
        parts = var.get("parts") or []
        for k in range(first, len(var["figures"]) + 1):                # each picture is printed with the first part that names it
            if parts and not any(p.get("figure") == k for p in parts):
                host = next((p for p in parts if re.search(rf"\bFig(?:ure|\.)?\s*{k}\b", p.get("text") or "")), None)
                if host is None and re.search(rf"\bFig(?:ure|\.)?\s*{k}\b", var.get("context") or ""):
                    host = parts[0]
                if host is not None and not host.get("figure"):
                    host["figure"] = k
    elif mode == "words":
        var["figures"] = []
    figs = var.get("figures") or []
    _fix_readings(var)
    for f in figs:
        if f.get("kind") == "circuit" and f.get("supply") not in ("cell", "battery", "dc", "ac"):
            f["supply"] = "battery" if any("battery" in str(c).lower() for c in (var.get("context") or "").split()) else "dc"
    for f in figs:
        if f.get("kind") == "circuit":
            _fix_voltmeters(f)
        elif f.get("kind") == "graph":
            _fix_line(f)
    for p in var.get("parts") or []:             # a part that names a figure that is not there names none
        if p.get("figure") and not 1 <= p["figure"] <= len(figs):
            p["figure"] = 0
    grids = [k for k, f in enumerate(figs, 1) if f.get("kind") == "grid"]
    if not grids:
        for p in var.get("parts") or []:         # "plot" with no grid to plot on: the student draws on the printed graph or picture, or in a blank box
            if p.get("answer") == "grid":
                on = figs[p["figure"] - 1].get("kind") if p.get("figure") else None
                p["answer"] = "none" if on in ("graph", "keep") else "space"
    if len(grids) == 1:
        for p in var.get("parts") or []:
            if p.get("answer") == "grid" and p.get("figure") != grids[0]:
                p["figure"] = grids[0]
    elif len(grids) > 1:                          # several grids: the one the part names ("Fig. 2"), else the first one nobody uses yet
        used = {p.get("figure") for p in var.get("parts") or [] if p.get("answer") == "grid" and p.get("figure") in grids}
        for p in var.get("parts") or []:
            if p.get("answer") != "grid" or p.get("figure") in grids:
                continue
            named = [int(n) for n in re.findall(r"Fig(?:ure|\.)?\s*(\d+)", p.get("text") or "") if int(n) in grids]
            free = [g for g in grids if g not in used]
            pick = (named or free or grids)[0]
            p["figure"] = pick
            used.add(pick)
    return var


def _heading_as_original(head, old, table):
    """True if a column heading without a unit is one the original's table has too: a heading of its first two rows (a two-row heading
    such as 'hectares of forest' over '1990 | 2000'), the same or part of the same wording ('zone' for 'zone in Fig. 3.2'), or the label
    column of the table (its first column, whose numbers only name the rows)."""
    h = str(head).strip().lower()
    cells = [str(c).strip().lower() for r in old[:2] for c in r if str(c).strip()]
    if any(h == c or (len(h) >= 4 and (h in c or c in h)) for c in cells):
        return True
    if not (table and table[0] and str(table[0][0]).strip().lower() == h):
        return False
    col = [str(r[0]).strip() for r in table[1:] if r]
    return bool(col) and all(c.isdigit() for c in col) and [int(c) for c in col] in (list(range(1, len(col) + 1)), list(range(len(col))))   # 1, 2, 3 ...: row labels


def check_structure(orig, var):
    """(problems, var) where var is the variant with the generator's quiet clean-ups applied. orig: the `prep` of the original."""
    q = fix_table_headings(merge_points(fix_figures(copy.deepcopy(var), orig)), orig)
    if not ELLIPSIS.search(_all_text(orig)):          # an ellipsis the original does not have is dropped from the wording too
        q["context"] = _unellipse(q.get("context") or "")
        for p in q.get("parts") or []:
            p["text"] = _unellipse(p.get("text") or "")
    for p in q.get("parts") or []:                 # an ellipsis in a mark point ("accept ... N") is just dropped (the original's own text is untouched)
        p["mark_points"] = [ELLIPSIS.sub(" ", m).replace("  ", " ").strip(" ;") if ELLIPSIS.search(m) else m for m in p.get("mark_points") or []]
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
        old = (orig.get("tables") or [[]])[0]
        mh = re.match(r"write the Table 1 heading '(.*)' as 'quantity / unit'", e)
        if mh and _heading_as_original(mh.group(1), old, q.get("table") or []):
            continue                                           # the original names that column the same way (a year, a count, a zone): no unit to give
        if e.startswith("keep Table 1 to at most") and len(q.get("table") or []) <= len(old):
            continue                                           # a table as long as the original's is as long as it needs to be
        if e == "Table 1 has empty cells but no part asks the student to complete it" and any(c == "" for r in old[1:] for c in r):
            continue                                           # the original's own table has blank cells (the student fills them or they are not applicable)
        keep.append(e)
    problems = keep
    carried = {}                       # old answer text -> new answer text, passed to the parts that use it (chain recalculation)
    for p in q["parts"]:
        _carry(p, carried)
        w = (p.get("working") or "").strip()
        if w:
            try:
                val, w = clean_working(w, p["mark_points"])
                p["working"] = w
            except (ValueError, KeyError, ZeroDivisionError, OverflowError):
                problems.append(f"part {p['label']}: the working '{w}' is not a plain arithmetic expression")
                continue
            if not has_value(val, p["mark_points"]):
                if _write_answer(q, p, val, carried):
                    continue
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
    if ELLIPSIS.search(text) and not ELLIPSIS.search(_all_text(orig)):      # an original with "... mol/dm3" answer blanks keeps them
        problems.append("the text contains '...': write everything out in full")
    return problems, q


FIG_TABLE_REF = re.compile(r"\b(Fig(ure|\.)?|Table)\s*\d+(\.\d+)?", re.I)


# Physical constants and standard values stay the same in every variant, so they are not inputs that must change.
CONSTANTS = (3e8, 1.6e-19, 9.8, 9.81, 10.0, 6.63e-34, 8.31, 6.02e23, 4200.0, 4180.0, 3.34e5, 2.26e6, 340.0, 330.0, 1.0e5, 1.01e5)


# Chemistry: relative atomic masses (the data sheet gives them), the molar gas volume (24 dm3 at room conditions, 22.4 at s.t.p.), the
# Avogadro constant and the Faraday constant stay the same in every variant, so they are not inputs that must change.
CHEM_CONSTANTS = (1.0, 7.0, 9.0, 11.0, 12.0, 14.0, 16.0, 19.0, 23.0, 24.0, 27.0, 28.0, 31.0, 32.0, 35.5, 39.0, 40.0, 52.0, 55.0, 56.0, 63.5, 64.0,
                  65.0, 80.0, 108.0, 127.0, 137.0, 207.0, 22.4, 24000.0, 22400.0, 6.02e23, 6.0e23, 96500.0, 273.0, 298.0)

# a chemical formula or equation term: its subscripts and coefficients (H2SO4, Ca(OH)2, 2H2, Cu2+) are not data to change
FORMULA = re.compile(r"(?<![\w.])\d*(?:[A-Z][a-z]?\d*|\((?:[A-Z][a-z]?\d*)+\)\d*)+(?:\^?\{?\d*[+\u2212-]\}?)?(?!\w)(?!\.\d)")


RELATIVE_MASS = re.compile(r"\b[MA]_?\{?r\}?\s*(?:of [^=]{1,20})?(?:=|is)?\s*\d+(?:\.\d+)?")   # "M_r = 98", "A_r of Cu = 63.5": data-sheet values that stay


def strip_formulas(text):
    """A text with the chemical formulas that contain digits taken out (H2SO4, C4H10, 2H2O, Cu2+)."""
    text = RELATIVE_MASS.sub(" ", text)
    return FORMULA.sub(lambda m: " " if re.search(r"\d", m.group(0)) and re.search(r"[A-Z]", m.group(0)) else m.group(0), text)


def _numbers(q):
    # the first column of a table is usually the independent variable (time, current ...): its steps may stay
    cells = [c for rows in q.get("tables") or [] for r in rows[1:] for c in r[1:]]
    text = " ".join([q.get("context", ""), *cells, *[p["text"] for p in q["parts"]]])
    text = FIG_TABLE_REF.sub(" ", text)                         # "Fig. 1.1" and "Table 1" are labels, not data
    keep = CONSTANTS
    if str(q.get("subject", "")).lower() == "chemistry":
        text, keep = strip_formulas(text), CONSTANTS + CHEM_CONSTANTS
    return [n for n in verify.numbers_in(text)
            if not (n == int(n) and 0 <= n <= 3) and not any(abs(n - c) <= 1e-9 * max(1.0, abs(c)) for c in keep)]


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


FIG_REF = re.compile(r"\bfig(?:ure|\.)?\s*\d+(?:\.\d+)?", re.I)


def scoped(q):
    """For a part-by-part question (q["scope"] = labels): only the parts that are rewritten, with no opening text, so that numbers
    in the parts that stay are not counted. A table counts only if a rewritten part names it. Any other question is returned as it is."""
    scope = q.get("scope")
    if not scope:
        return q
    keep = {l.replace(" ", "") for l in scope}
    parts = [p for p in q.get("parts") or [] if p["label"].replace(" ", "") in keep]
    uses_table = any(re.search(r"\btable\b", p.get("text", ""), re.I) for p in parts)
    return {**q, "context": "", "parts": parts, "tables": q.get("tables") if uses_table else [],
            "scheme": [x for x in q.get("scheme") or [] if x["label"].replace(" ", "") in keep]}


def _same_words(a, b):
    """Equal apart from spacing, punctuation, capitals and figure numbers (the variant numbers its figures its own way)."""
    f = lambda t: re.sub(r"[^a-z0-9]", "", FIG_REF.sub("", unicodeize(str(t))).lower())  # noqa: E731
    return f(a) == f(b)


def context_changed(orig, var):
    """True if a part-by-part variant changed the opening text (allowed when it holds numbers): the parts that stay may then no longer
    agree with it, so the blind solver is asked to answer ALL parts and every part is scored."""
    return not _same_words(var.get("context") or "", orig.get("context") or "")


def _remap_figs(text, orig):
    """The original's text with its figure numbers ('Fig. 1.2') changed to the variant's own numbering (drawn figures first, then the
    kept pictures). None if it names a figure that is left out (put into words) in the variant."""
    modes = orig.get("fig_modes") or []
    if not modes:
        return text
    from . import structured_prompts as sp
    mine = {i: m for i, _, m in sp._mixed_plan(orig)}
    bad = []

    def sub(m):
        k = int(m.group(2) or m.group(1))
        if mine.get(k) is None:
            bad.append(k)
            return m.group(0)
        return f"Fig. {mine[k]}"
    out = FIG_REF_FULL.sub(sub, text)
    return None if bad else out


FIG_REF_FULL = re.compile(r"\bfig(?:ure|\.)?\s*(\d+)(?:\.(\d+))?", re.I)


def check_unchanged(orig, var):
    """Part-by-part questions: everything outside the rewritten parts must be as in the original. A part, the opening text or the table
    that differs is put back from the original when that is safe (it names no figure); otherwise it is reported as a problem."""
    scope = {l.replace(" ", "") for l in orig.get("scope") or []}
    problems = []
    if not scope:
        return problems, var
    var = copy.deepcopy(var)
    if not _same_words(var.get("context") or "", orig.get("context") or ""):
        if re.search(r"\d", orig.get("context") or ""):
            pass            # the opening text states the set-up values the rewritten parts use, so it may change with them (see context_changed)
        elif FIG_REF.search(orig.get("context") or ""):
            problems.append("the opening text must stay as in the original (only the parts named may change)")
        else:
            var["context"] = orig.get("context") or ""
    old_t = (orig.get("tables") or [[]])[0]
    if not any(re.search(r"\btable\b", p.get("text", ""), re.I) for p in orig["parts"] if p["label"].replace(" ", "") in scope):
        if old_t and not _same_words(json.dumps(var.get("table") or []), json.dumps(old_t)):
            var["table"] = [list(r) for r in old_t]
    scheme = {x["label"].replace(" ", ""): x for x in orig["scheme"]}
    mine = {p["label"].replace(" ", ""): p for p in var.get("parts") or []}
    for op in orig["parts"]:
        key = op["label"].replace(" ", "")
        if key in scope or key not in mine:
            continue
        vp, bad = mine[key], []
        if not _same_words(vp.get("text", ""), op["text"]):
            if FIG_REF.search(op["text"]):
                again = _remap_figs(op["text"], orig)          # same wording, the figure numbers in the variant's numbering
                if again is None:
                    bad.append("wording")
                else:
                    vp["text"] = again
            else:
                vp["text"] = op["text"]
        pts = scheme.get(key, {}).get("points") or []
        if pts and not _same_words(" ".join(vp.get("mark_points") or []), " ".join(pts)):
            fixed_pts = [_remap_figs(x, orig) if FIG_REF.search(x) else x for x in pts]
            if None in fixed_pts:
                bad.append("mark scheme")
            elif len(pts) == op["marks"]:
                vp["mark_points"] = fixed_pts
        if bad:
            problems.append(f"part {op['label']} must stay as in the original ({' and '.join(bad)} changed): only parts {', '.join(sorted(orig['scope']))} may be rewritten")
    return problems, var


NUM_TOKEN = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?![\w.]*\d)")


def _fmt_like(val, old):
    """val written with the same decimal places (or significant figures) as the old answer text `old`."""
    dec = len(old.split(".")[1]) if "." in old else 0
    if dec or abs(val) < 1e4:
        out = f"{val:.{dec}f}"
        if float(out) != 0 or val == 0:
            return out
    return f"{val:.3g}"


def _carry(part, carried):
    """Chain recalculation: a part that quotes an earlier answer that code has corrected gets the corrected value in its working and
    its mark points (only numbers of at least 2 significant digits are replaced, so a 2 or a 10 is never touched)."""
    for old, new in carried.items():
        pat = re.compile(r"(?<![\w.])" + re.escape(old) + r"(?![\d])")
        if part.get("working"):
            part["working"] = pat.sub(new, part["working"])
        part["mark_points"] = [pat.sub(new, m) for m in part.get("mark_points") or []]


def _write_answer(q, p, val, carried):
    """The part's working gives `val` but no mark point shows it. When every number in the working is one the question or this part's mark
    scheme already states (so the inputs are anchored), the final answer in the last mark point that has a number is rewritten to `val`
    and the change is passed to later parts. Returns True when it did."""
    w = (p.get("working") or "").strip()
    ops = verify.numbers_in(w)
    if not ops or not isinstance(val, (int, float)):
        return False
    known = verify.numbers_in(" ".join([q.get("context", ""), *[c for r in q.get("table") or [] for c in r], p.get("text", ""),
                                         *[m for m in plain_points(p.get("mark_points") or [])]]))
    if not all(any(abs(o - k) <= 1e-9 * max(1.0, abs(k)) for k in known) or o in (1, 2, 3, 10, 100, 1000) for o in ops):
        return False
    pts = p.get("mark_points") or []
    for i in range(len(pts) - 1, -1, -1):
        toks = [m for m in NUM_TOKEN.finditer(pts[i])]
        if not toks:
            continue
        last = toks[-1]
        if "10" in pts[i][last.end():last.end() + 6] or "^" in pts[i][last.end():last.end() + 2]:
            return False                                   # a power of ten follows: leave it to the AI
        old = last.group(0)
        new = _fmt_like(val, old)
        if float(old) == float(new) or abs(val - float(old)) > 0.5 * max(abs(float(old)), 1e-300):
            return False            # not a slip of arithmetic or rounding: the working or the scheme is wrong in the science, for the AI to fix
        pts[i] = pts[i][:last.start()] + new + pts[i][last.end():]
        if len(re.sub(r"\D", "", old)) >= 2:
            carried[old] = new
        p["mark_points"] = pts
        q.setdefault("autofixed", []).append(f"answer of part {p['label']} written as {new} from its working")
        return True
    return False


def check_numbers(orig, var):
    """Did the numbers really change? orig: prep of the original; var: the variant dict (clean-ups applied)."""
    problems = []
    mine = scoped({**prep_of(var), "scope": orig.get("scope")})
    orig = scoped(orig)
    # compared to 6 significant figures (not 6 decimal places: 6.6e-7 m and 4.5e-9 m must not both round to 0)
    before = {float(f"{n:.6g}") for n in _inputs(orig)}
    after = {float(f"{n:.6g}") for n in _inputs(mine)}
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
    if orig is not None and mine.get("scope"):
        keep = {p["label"] for p in mine["parts"]}
        values = {k: v for k, v in values.items() if k in keep}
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


READ_WORDS = re.compile(r"\b(read|reading|graph|curve|line|interpolat|extrapolat|estimate|from your|from the)\b", re.I)


def _column(rows, k):
    out = []
    for r in rows[1:]:
        n = verify.numbers_in(r[k]) if k < len(r) else []
        out.append(n[0] if len(n) == 1 else None)
    return out


def data_hints(var):
    """Facts computed by code for the AI that repairs a variant: where a part reads a value 'from the graph / curve' at an x that is not a
    row of the table, the straight-line interpolation between the neighbouring rows of every numeric column (the commonest wrong mark
    point in Paper 6 is a reading the AI worked out by eye). [] when there is no such part or table."""
    rows = var.get("table") or []
    if len(rows) < 4 or not rows[0]:
        return []
    xs = _column(rows, 0)
    if any(x is None for x in xs) or not (all(a < b for a, b in zip(xs, xs[1:])) or all(a > b for a, b in zip(xs, xs[1:]))):
        return []
    cols = []
    for k in range(1, len(rows[0])):
        ys = _column(rows, k)
        if sum(y is not None for y in ys) >= 3:
            cols.append((k, ys))
    out = []
    for part in var.get("parts") or []:
        if not READ_WORDS.search(part.get("text") or ""):
            continue
        for v in verify.numbers_in(FIG_TABLE_REF.sub(" ", part.get("text") or "")):
            if v in xs or not (min(xs) < v < max(xs)):
                continue
            i = next(i for i in range(len(xs) - 1) if min(xs[i], xs[i + 1]) < v < max(xs[i], xs[i + 1]))
            for k, ys in cols:
                if ys[i] is None or ys[i + 1] is None:
                    continue
                y = ys[i] + (ys[i + 1] - ys[i]) * (v - xs[i]) / (xs[i + 1] - xs[i])
                out.append(f"part {part['label']}: at {rows[0][0]} = {v:g} the table's '{rows[0][k]}' column gives {y:.3g} by straight-line interpolation "
                           f"between ({xs[i]:g}, {ys[i]:g}) and ({xs[i + 1]:g}, {ys[i + 1]:g}) (a smooth curve through the points may differ slightly: the accepted range must contain both)")
    return out[:6]


def check_variant(kind, orig, var):
    """(problems, notes, cleaned variant) for one variant of the given kind."""
    if orig.get("mode") == "mixed":
        want = (orig.get("fig_modes") or []).count("draw")
        have = len([f for f in var.get("figures") or [] if f.get("kind") != "keep"])
        if have != want:
            return [f"`figures` must hold exactly {want} drawing{'s' if want != 1 else ''} (the figures to redraw), not {have}: the pictures that are kept are added by code"], [], var
    if orig.get("scope"):
        first, var = check_unchanged(orig, var)
        if first:
            return first, [], var
    problems, var = check_structure(orig, var)
    if problems:
        return problems, [], var
    problems = check_picture_words(kind, orig, var)
    if kind in ("numbers", "both"):
        problems += check_numbers(orig, var)
    if kind in ("context", "both"):
        problems += check_context(orig, var)
    notes = ["check: " + x for x in var.pop("autofixed", [])]
    if not any((p.get("working") or "").strip() for p in var["parts"]) and any(
            re.search(r"\b(calculate|determine)\b", p["text"], re.I) for p in var["parts"]):
        notes.append("check: a calculation part has no `working`, so its arithmetic was not re-run by code")
    return problems, notes, var
