"""Instructions for rewriting structured questions. The fixed rules come first so they can be cached (see generate.fixed)."""
import json

COMMON = """You rewrite Cambridge IGCSE {subject} structured (written) questions and their mark schemes so that students who \
sit the same test on different days cannot pass answers on. You are given one question as text, with its mark scheme.

The rewritten question must be a complete, ready-to-print question and mark scheme:
- Keep EVERY part, exactly as listed in the original: the same labels written exactly as in the original (including forms like \
  '(b)(iii)1'), the same order, the same marks for each part, the same \
  command words and the same skills. This includes introductory parts worth 0 marks (for example '(a)' that only introduces \
  '(a)(i)' and '(a)(ii)'): keep them, with 0 marks and no mark points. Do not merge, drop or add parts.
  A part that is recall or explanation stays as it is unless the new setting forces a rewording.
- `marks` equals the number of `mark_points` for each part, exactly: if a part is worth 3 marks write exactly 3 entries (split a \
  point worth two marks into two entries). One entry per mark, in Cambridge mark scheme style (C1 for a \
  method mark, M1, A1, B1; 'OR' for alternatives; 'ecf' when an error carried forward is allowed; 'accept' / 'ignore').
- For every part that is a calculation, put in `working` ONE plain arithmetic expression (numbers, + - * / ^ and brackets, \
  sqrt, pi) that gives the correct final value, in the unit the mark scheme uses. It is only an expression: no '=' sign, no \
  units, no words, no second step. Write powers of ten as 1.6e-19 or 3e8. The mark scheme must contain that value.
  Where a later part uses an earlier answer, use the earlier answer's full unrounded value in `working`.
- Choose `answer`, `lines`, `prefix` and `unit` for each part as an exam would: 'lines' (1-4 dotted lines, about one per \
  mark) for explanations, 'value' (prefix such as 'm =' and the unit) for a single calculated value, 'table' to complete \
  Table 1, 'grid' to plot on a grid figure, 'space' for a drawing, 'none' to tick or circle. Any part that refers to a figure \
  gives that figure's number in `figure`.
- Put a table in `table` (first row = headings 'quantity / unit', numbers only in the cells). At most one table, as 'Table 1', \
  with at most 8 data rows.
- A figure may only be one of the kinds you are offered (graph, grid, circuit, scale); never describe a figure that cannot be \
  drawn from numbers. If the original needs a picture you cannot give as such a figure, it is NOT applicable.
- When a part asks students to choose, underline, circle or tick from a list of words or quantities, end the instruction with the \
sentence that introduces the list, then put the options on a NEW LINE under it (a line break in `text`), separated by spaces. \
They are printed in bold.
- Write complete text. Never abbreviate with '...'. Use powers and subscripts with braces: m/s^{{2}}, 10^{{3}}, H_{{2}}O. No LaTeX.
- `changed`: list each value or setting you changed, for the teacher.
- First decide `applicable`: false if the task below cannot be done without breaking the physics/chemistry/biology or the marks. \
  Say why in `reason`.
- Reply only in the requested structure."""

NUMBERS = """

TASK: DIFFERENT NUMBERS, same situation. Change the input values wherever they occur (text, Table 1, graph points, scale \
readings, circuit values) and recalculate every answer and every mark point.
- Every value must be physically sensible and about as precise (same significant figures) as the original, with numbers a \
  student can handle without a calculator beyond what the original needed.
- Change each input quantity by at least 10%, and use different values in each variant. Do not leave the original's \
  answers anywhere in the mark scheme.
- Keep the difficulty the same: the same number of steps, the same kind of arithmetic, no part becoming trivial or impossible.
- The data must keep the same shape: the same trend or pattern (a straight line stays a straight line through the origin \
  if it was one, an anomaly stays an anomaly) so every part still makes sense. Re-derive any readings, gradients, means \
  or conclusions the mark scheme relies on.
- If the question has no numbers or data that can change, it is not applicable."""

CONTEXT = """

TASK: DIFFERENT CONTEXT, same science. Change the setting (objects, scenario, substances, organisms) substantially while the \
science, the method, the marks and the difficulty stay the same. Reword at least half of the context and the part texts.
- Keep numbers and units unless they become unrealistic for the new setting; if you change a number, recalculate every answer \
  and mark point.
- The science must stay true in the new setting (stated assumptions, conditions and safe procedures). Mark points must be \
  correct for the new setting and must not mention the old one.
- Set `setting` to the new setting in a few words.
- If the setting is the point of the question (a named device, process or organism whose details are tested), it is NOT applicable."""

BOTH = """

TASK: DIFFERENT NUMBERS AND A DIFFERENT CONTEXT. Do both of the following, together.""" + NUMBERS.split("TASK: DIFFERENT NUMBERS, same situation.", 1)[1] + "\n\nAnd also:\n" + CONTEXT.split("TASK: DIFFERENT CONTEXT, same science.", 1)[1]

SOLVE_RULES = """You are an able Cambridge IGCSE {subject} student. Answer the question below part by part, showing working for \
calculations, as you would in the exam. You will not be given a mark scheme. If the question is ambiguous, inconsistent, lacks \
information, or has an unrealistic value, say so in `problem` (and still answer it). Reply only in the requested structure."""

MARK_RULES = """You are a careful Cambridge IGCSE {subject} examiner. You are given several question sheets. For each sheet you \
get the question, its mark scheme and one student's answers. Mark each part strictly against ITS OWN mark scheme: award the \
number of marks that the mark points support (allow error carried forward where the scheme says ecf). Do not use outside \
knowledge to add or remove marks. If a mark scheme is wrong (it contradicts the question, its arithmetic is wrong, or it cannot \
be applied), put that in `problem` and mark as best you can. Reply only in the requested structure."""

AUDIT_RULES = """You compare rewritten versions of a Cambridge IGCSE {subject} structured question with the original. For each \
variant judge whether every part tests the same skills with the same command words and the same number of steps, and whether \
the whole question is as hard as the original. Report real differences only; `note` is for the teacher. Separately, check each \
variant's mark scheme against that variant's own question, redoing the arithmetic of every worked answer and every accepted \
alternative: put any error in `scheme_fault` (leave `note` for other remarks). `scheme_fault` must stay EMPTY unless you found a \
specific wrong value, unit or step: then quote the wrong item and say what it should be. Never list things that are correct. Reply \
only in the requested structure."""


FIX_RULES = """You correct the MARK SCHEME of a Cambridge IGCSE {subject} structured question. The question text is fixed and must not \
change. You are told which parts of the scheme are wrong. For each affected part give corrected mark points (one entry per mark, \
Cambridge style, accept/ignore/ecf notes inside the entry), recalculating every value, accepted alternative and unit from the numbers \
in the question. Return only the parts that needed changing. Reply only in the requested structure."""


def fix_prompt(q, fault, hints=()):
    return ("THE QUESTION AND ITS CURRENT MARK SCHEME\n\n" + question_text(q) + "\n\nWHAT IS WRONG\n" + fault
            + (("\n\nVALUES COMPUTED BY CODE (use these, do not recompute them by eye)\n- " + "\n- ".join(hints)) if hints else ""))


ARBITER_RULES = """You are the final checker of the MARK SCHEME of a rewritten Cambridge IGCSE {subject} structured question. A reviewer reported a fault, but \
reviewers often raise false alarms (they list items that are correct, make arithmetic slips of their own, or demand more precision than a school \
mark scheme has). Recompute EVERY value in the flagged parts yourself, step by step, from the question's own numbers (means, differences, \
interpolations, gradients, unit conversions, ratios). Accepted ranges only need to contain every sensible reading.
- If the scheme is right: real = false and say in one sentence why the reviewer was wrong.
- If something really is wrong: real = true, and give in `parts` the corrected mark points (one entry per mark) for ONLY the wrong parts, with a corrected `working` for \
  a calculation part ('' otherwise). The question text cannot change.
Reply only in the requested structure."""


def arbiter_prompt(q, fault, hints=()):
    return fix_prompt(q, "THE REVIEWER'S REPORT (may be wrong)\n" + fault, hints)


def suggest_values(numbers, rng, count=24):
    """A line of NEW values, drawn by code, for the original's input numbers: each is moved by 15 to 60% in either direction and keeps its decimal
    places, so the AI no longer keeps some of the originals. Constants and fixed set-up values are for the AI to recognise and leave."""
    seen, pairs = set(), []
    for n in numbers:
        key = f"{n:g}"
        if key in seen or (n == int(n) and 0 <= n <= 3):
            continue
        seen.add(key)
        dec = len(key.split(".")[1]) if "." in key and "e" not in key else 0
        for _ in range(20):
            new = round(n * (1 + rng.choice((-1, 1)) * rng.uniform(0.15, 0.6)), dec)
            if abs(new - n) >= 0.1 * abs(n) and new > 0:
                pairs.append(f"{key} -> {new:.{dec}f}")
                break
        if len(pairs) >= count:
            break
    if not pairs:
        return ""
    return ("Suggested NEW values for the input numbers (use them for the inputs; keep any number that is a constant, a unit conversion or a fixed "
            "set-up value as it is, and choose your own where a suggestion would be unrealistic): " + "; ".join(pairs) + ".")


REPAIR = """

REPAIR. Below is a rewritten question (as data) that FAILED automatic checks, with the reasons. Return the corrected question as `variant` \
(applicable = true). Change only what is needed to remove each reason; keep the same setting, the same parts, labels and marks, and keep \
every value that is fine. Wherever you change a value, re-derive every answer, `working` and mark point that depends on it (all later parts \
too). Follow the same rules as before. If a reason says the answers or numbers did not change, change the inputs named so that the \
answers really change. Only answer applicable = false if the checks cannot be met without breaking the science or the marks."""


def repair_prompt(orig, var_json, problems, extra=""):
    return ("THE ORIGINAL QUESTION (for reference)\n\n" + question_text(orig) + "\n\nTHE REWRITTEN QUESTION THAT FAILED (data)\n\n" + var_json
            + "\n\nWHY IT FAILED\n- " + "\n- ".join(problems) + (("\n\n" + extra) if extra else ""))


FIGURES = """

FIGURES. This question has figure(s). You cannot see them; their descriptions are given. Give every figure again in `figures` as a \
drawable spec with the new values, in the same order and of the same kind of figure:
- Refer to figures only as Fig. 1, Fig. 2 ... in the order you give them (even if the original says Fig. 8.1), and never mention a \
  figure that you do not give.
- graph (data to read from): label both axes 'quantity / unit'; at least 4 points, all between 0 and x_max, y_max (axes start at 0). \
  Use line 'straight' ONLY if you compute every point exactly on one straight line (for example y = m x + c); for a curve use \
  'curve', for scattered data use 'none'. Re-derive every reading, gradient and area that the mark scheme uses from your points.
- grid (axes for the student to plot or sketch on): points []. If the original's axes are labelled and numbered, give x_label, \
  y_label (as 'quantity / unit'), x_max and y_max so they are drawn labelled with a scale; leave them empty only for blank graph paper. EVERY part that asks the student to plot or sketch is \
  `answer` 'grid' with `figure` set to that grid's number. A blank set of axes in the original is a grid, never a graph.
- circuit: `supply` is exactly one of cell, battery, dc, ac (never none); `series` and `parallel` hold components written as a kind plus an optional label, like 'resistor R1', 'lamp L', \
  'thermistor', 'ldr', 'ammeter', 'switch'. Use only the kinds in this list: {kinds}. Any other device (heater, fan, motor, pump, \
  wire) must be drawn as a 'resistor' or 'lamp' and named in the text. Give at least one component. A voltmeter in `voltmeters` \
  must use exactly the label of a component in the circuit (voltmeters ['R1'] needs 'resistor R1'); values such as 6.0 V or \
  1.2 kΩ go in the question text, not in the component name.
- scale (an instrument showing a reading): the reading must agree with the mark scheme of the part that uses it."""


KEEP = """

PICTURE. This question has a picture that is printed UNCHANGED (the original, added by code after your context); you cannot see it, but \
its description is given. Refer to it only as Fig. 1 (and Fig. 2 for a second one), in that order, even if the original calls it Fig. 10.1 (the picture is printed with that number), and leave `figures` EMPTY.
- Do not change anything the picture shows (objects, directions, labels, layout) and do not write anything that depends on a detail of it \
  that the description does not confirm.
- Change only the values and words that are in the text. The picture carries no numbers, so every number in the text may change.
- If the question cannot be rewritten without the picture no longer fitting (a picture of a cliff must stay a cliff, a lens a lens), \
  keep the setting as it is, or answer applicable = false if nothing useful can change."""

WORDS = """

NO PICTURE. The original has a picture, described below, that cannot be redrawn. Your version has NO figures: leave `figures` empty and \
never write 'Fig.', 'the diagram', 'the picture' or 'shown below'. Put everything the picture showed that the student needs (what the \
apparatus or situation is, every labelled value, directions, positions) into the context or the part text in words, with the NEW values \
for your version; state each value the picture carried once, clearly (EVERY value the picture showed must appear in your text: the same value when only the context changes, a new one when the numbers change). Do not make the question easier or harder than the original: \
do not give away anything the student had to read or work out from the picture. If the question depends on the student studying the \
picture itself (reading a shape, drawing on it), answer applicable = false."""


MIXED = """

PICTURES. This question has several figures and they are handled differently (the list for this question follows the rules). The \
figures you draw go in `figures` (as specified above) and are Fig. 1, Fig. 2 ...; pictures that are kept are printed UNCHANGED by code \
after yours, so you cannot see them (their descriptions are given): refer to them by the numbers given in the list and never change \
anything they show. A figure that is put into words is left out: never call it a figure, and state in the text, in words, everything it \
showed, with the new values."""


def _mixed_plan(orig):
    """[(original figure number, role, your figure number or None)] for a mixed question."""
    modes, out, d, k = orig.get("fig_modes") or [], [], 0, 0
    total_draw = modes.count("draw")
    for i, m in enumerate(modes, 1):
        if m == "draw":
            d += 1
            out.append((i, m, d))
        elif m == "keep":
            k += 1
            out.append((i, m, total_draw + k))
        else:
            out.append((i, m, None))
    return out


def mixed_note(orig):
    descs = orig.get("figures") or []
    lines = []
    for i, m, mine in _mixed_plan(orig):
        d = (descs[i - 1] if i <= len(descs) else "")[:140]
        lines.append({"draw": f"- original Fig. {i} ({d}): REDRAW it as your Fig. {mine} (a drawable `figures` entry with the values you use).",
                      "keep": f"- original Fig. {i} ({d}): KEPT unchanged, printed by code as your Fig. {mine}; do not put it in `figures`.",
                      "words": f"- original Fig. {i} ({d}): LEFT OUT; put what it showed into the text in words, with the new values."}[m])
    n = sum(1 for _, m, _ in _mixed_plan(orig) if m == "draw")
    return ("FIGURES OF THIS QUESTION (the 'Fig.' numbers in the original text below are the ORIGINAL numbers; use YOUR numbers in your "
            f"version). `figures` must hold exactly {n} drawing{'s' if n != 1 else ''}:\n" + "\n".join(lines))


def chain_note(orig):
    """Part-by-part rewriting: which parts the AI may change."""
    labels = ", ".join(orig.get("scope") or [])
    return (f"PART BY PART. Change the numbers of ONLY these parts: {labels} (and the table or figures they use). Give every other part, the "
            "mark schemes exactly as in the original: same wording, same values, same mark points (only the figure numbers may change, to match "
            "yours). The opening text may change ONLY to carry the new set-up values of the changed parts; keep every value the other parts use. The changed parts must not quote or depend on any part that stays. Still return every part.")


def mixed_summary(orig):
    modes = orig.get("fig_modes") or []
    bits = [f"{modes.count(m)} {w}" for m, w in (("draw", "redrawn"), ("keep", "kept unchanged"), ("words", "described in words")) if modes.count(m)]
    return "pictures: " + ", ".join(bits)


CHEMISTRY = """

CHEMISTRY. Keep the chemistry correct and the same level:
- Use the same substances, formulas and reactions (a rewritten question about a different compound or reaction is a different question), \
  so relative formula masses, relative atomic masses, molar ratios and equations stay as in the original; change only measured or given \
  quantities (masses, volumes, concentrations, times, temperatures, currents). Atomic masses come from the Periodic Table, not the text.
- Write formulas and equations with subscripts and charges as in the original (H_{{2}}SO_{{4}}, Cu^{{2+}}); balance every equation you write \
  and keep the state symbols the original has. Never invent a reaction, a colour change or a test result that is not standard IGCSE chemistry.
- Moles, masses and volumes must be consistent: recompute each step of every mole calculation, including limiting reagents and percentage yield. \
  A gas volume uses 24 dm^{{3}} per mole at room temperature and pressure (22.4 at s.t.p.) as the original does.
- Keep concentrations, volumes and masses to the precision of the original (the same significant figures) and realistic for a school laboratory."""


def rules(kind, subject, figures=False, mode=""):
    body = {"numbers": NUMBERS, "context": CONTEXT, "both": BOTH}[kind]
    text = (COMMON + body).format(subject=subject)
    if subject == "Chemistry":
        text += CHEMISTRY.format()
    if mode == "keep":
        return text + KEEP
    if mode == "words":
        return text + WORDS
    if figures:
        import sys
        from pathlib import Path
        gen = str(Path(__file__).resolve().parent.parent / "generator")
        if gen not in sys.path:
            sys.path.append(gen)
        import circuits                        # scripts/generator/circuits.py
        text += FIGURES.replace("{kinds}", ", ".join(circuits.COMPONENTS))
    if mode == "mixed":
        text += MIXED
    return text


def figure_text(f):
    """A figure spec (dict) in words the AI can use, since it cannot see the picture."""
    k = f.get("kind")
    if k == "graph":
        pts = "; ".join(f"({x:g}, {y:g})" for x, y in f.get("points") or [])
        return f"graph, x: {f.get('x_label')} (0 to {f.get('x_max'):g}), y: {f.get('y_label')} (0 to {f.get('y_max'):g}), crosses at {pts}, line: {f.get('line')}"
    if k == "grid":
        return "blank graph grid for the student to plot on"
    if k == "circuit":
        return (f"circuit: supply {f.get('supply')}, in series {', '.join(f.get('series') or []) or 'nothing'}"
                + (f", parallel branches {f.get('parallel')}" if f.get("parallel") else "")
                + (f", voltmeter across {', '.join(f.get('voltmeters'))}" if f.get("voltmeters") else ""))
    if k == "scale":
        return (f"{f.get('instrument')} scale {f.get('scale_min'):g} to {f.get('scale_max'):g} {f.get('unit', '')}, numbered every "
                f"{f.get('major_step'):g}, {f.get('minor_per_major')} small divisions per numbered one, showing {f.get('reading'):g}")
    if k == "keep":
        return f.get("description", "")
    return json.dumps(f)


def table_text(rows):
    return "\n".join(" | ".join(r) for r in rows)


def question_text(q, with_scheme=True, with_marks=True):
    """q: {context, tables: [rows], figures: [str], parts: [{label, marks, text}], scheme: [{label, marks, points}]}."""
    out = []
    if q.get("context"):
        out.append(q["context"])
    for k, rows in enumerate(q.get("tables") or [], 1):
        out.append(f"Table {k}:\n{table_text(rows)}")
    for k, d in enumerate(q.get("figures") or [], 1):
        out.append(f"Fig. {k}: {d}")
    for p in q["parts"]:
        out.append(f"{p['label']} {p['text']}" + (f" [{p['marks']}]" if with_marks and p["marks"] else ""))
    if with_scheme:
        out.append("MARK SCHEME")
        for s in q.get("scheme") or []:
            out.append(f"{s['label']} [{s['marks']}] " + " / ".join(s["points"]))
    return "\n\n".join(out)


def required_parts(orig):
    """The parts every variant must contain, in order, with their marks (a 0-mark part only introduces the parts after it)."""
    return "REQUIRED PARTS, in this order, with these marks: " + "; ".join(
        f"{p['label']} [{p['marks']}]" + (" (introduction only: keep its text, no mark points)" if not p["marks"] else "") for p in orig["parts"])


def change_these(numbers):
    """A line telling the AI which of the original's numbers must not come back (constants such as 3e8 or 9.8 may)."""
    seen = []
    for n in numbers:
        t = f"{n:g}"
        if t not in seen:
            seen.append(t)
    if not seen:
        return ""
    return ("These numbers are in the original. Your question must use DIFFERENT values for every one of them (do not keep any, and do "
            "not just swap two of them): " + ", ".join(seen[:30]) + ". Physical constants and fixed set-up values such as axis steps may stay.")


def change_answers(orig, numbers_in):
    """A line listing the original's final answers (the last number in the last mark point of each part): a variant whose answers come out
    the same is no different (a ratio or a percentage that does not depend on the inputs gives the same answer every time)."""
    answers = []
    for part in orig.get("scheme") or []:
        nums = numbers_in(" ".join(part["points"][-1:])) if part.get("points") else []
        if nums and f"{nums[-1]:g}" not in answers and nums[-1] not in (0, 1, 2, 3):
            answers.append(f"{nums[-1]:g}")
    if not answers:
        return ""
    return ("The original's final answers are " + ", ".join(answers[:12]) + ". EVERY calculated answer of your question must differ from these "
            "by at least 10%, so choose inputs that really change the result (a ratio, percentage or efficiency must come out differently too, "
            "and a quantity that cancels out is not a changed input).")


def generate_prompt(orig, n, extra=""):
    return (f"Write {n} different rewritten version{'s' if n != 1 else ''} of this question.\n" + required_parts(orig) + "\n"
            + (extra + "\n" if extra else "") + "\nORIGINAL QUESTION\n\n" + question_text(orig))


def solve_prompt(q):
    return "QUESTION\n\n" + question_text(q, with_scheme=False)


def mark_prompt(items):
    """items: [(question dict with scheme, answers [{label, answer}])]."""
    out = []
    for n, (q, answers) in enumerate(items, 1):
        out.append(f"=== SHEET {n} ===\n" + question_text(q) + "\n\nSTUDENT'S ANSWERS\n"
                   + "\n".join(f"{a['label']} {a['answer']}" for a in answers))
    return "\n\n".join(out)


def audit_prompt(orig, variants):
    out = ["ORIGINAL\n\n" + question_text(orig)]
    for n, v in enumerate(variants, 1):
        out.append(f"VARIANT {n}\n\n" + question_text(v))
    return "\n\n".join(out)
