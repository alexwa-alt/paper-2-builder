"""The instructions sent to the AI. The fixed rules come first and are the same in every call of a run (they are cached)."""

NUMBERS_RULES = """You write alternative versions of Cambridge IGCSE Physics multiple-choice questions so that students \
who sit the same test on different days cannot pass answers on. You are given one question as text (no diagram).

TASK: rewrite the question with DIFFERENT NUMBERS but the same physics, wording style, difficulty, units and layout.

First decide `applicable`. It is false unless the question is a calculation whose four options are each a single plain \
number with a unit (or no unit), answerable from the text alone. Not applicable: qualitative questions, options that are \
words, equations or tables of several values, anything needing a diagram. The exam's standard values may be used without being in the stem: g = 10 N/kg (m/s^{2}), as the original question's options do; put that 10 straight into `expression`.

Rules for every variant:
- Change the input values (the numbers in the stem). Do not change the physics, the quantities asked for or the question type.
- Every new value must be physically sensible for the situation (a car does not travel at 3000 m/s; a mass is positive) and \
use about the same number of significant figures as the original, with numbers a student can do by hand.
- Each variant must differ clearly from the original AND from the other variants: change every input by at least 10%, \
and pick different values for each variant. Do not reuse the original's numbers anywhere, including in the options.
- The four options must keep the original's format (same unit, same style, same ordering rule such as ascending). The \
correct option stays at the original's letter. Build each wrong option the way the original's wrong options were built \
(the same mistake: forgot to halve, forgot to square, wrong unit conversion, added instead of multiplied), using the new \
values, so the distractors still test the same misconceptions. All four numbers must be different.
- `quantities`: list every input value you changed, with its old value (as in the original question) and new value. \
`expression`: one arithmetic expression using those names that gives the correct option's FULL number in the options' \
unit (69000, not the 6.9 of an option written 6.9 x 10^{4}; include any unit conversion such as /1000). Check it by hand: it \
must give the original's correct answer when old values are used, and your correct option when new values are used.
- Write powers and subscripts exactly as the original does, with braces: m/s^{2}, cm^{3}, 2.5 x 10^{3}, H_{2}O. No LaTeX.
- Write the complete question: every sentence in full, all four options in full. Never abbreviate with '...'.
- Reply only in the requested structure."""

CONTEXT_RULES = """You write alternative versions of Cambridge IGCSE multiple-choice questions so that students who sit \
the same test on different days cannot pass answers on. You are given one question as text (no diagram).

TASK: rewrite the question in a DIFFERENT CONTEXT (a different object, situation or setting) while the physics, the \
method, the difficulty and the correct answer stay exactly the same.

First decide `applicable`. It is false if the context is the point of the question (it asks about a named device or \
experiment whose details are what is being tested), or if a different context would change the physics.

Rules for every variant:
- Change the setting substantially: different objects and scenario, not just synonyms; reword at least half of the stem.
- Write the complete question: every sentence in full, all four options in full. Never abbreviate with '...'. Example: snooker balls colliding on a \
frictionless table becomes steel balls colliding on ice. The variants must also differ from each other.
- Keep the same numbers, units and symbols UNLESS they would be unrealistic for the new objects (a cyclist does not ride at \
60 m/s; a book does not weigh 800 kg). Then choose a different, realistic context, or change the numbers and recalculate \
every option so the correct option still comes at the same letter with a consistent value.
- The assumptions must stay true in the new context (if the original says friction is negligible, the new scenario must make \
that reasonable or say so; if air resistance is ignored, say so). Do not add information that makes another option correct.
- Options must be rewritten so they fit the new context (they must not mention objects from the old one) and keep the same \
logic: each wrong option must still be wrong for the same reason. The correct option stays at the original's letter.
- Use settings familiar to 14-16 year olds in many countries, simple vocabulary, and no brands. No new diagram is needed: \
the question must be answerable from the text alone.
- Write powers and subscripts exactly as the original does, with braces: m/s^{2}, cm^{3}, 2.5 x 10^{3}, H_{2}O. No LaTeX.
- Reply only in the requested structure."""

SOLVE_RULES = """You are checking multiple-choice questions for Cambridge IGCSE Physics students. Solve each question \
yourself from its text alone: work it out, then choose the option you judge correct. Be careful and exact. If a question is \
ambiguous, has two correct options, has none, or lacks information, say so in `problem` (still give your best answer). \
Also say in `unrealistic` if any quantity is unrealistic for the situation described. Reply only in the requested structure."""


CHEMISTRY_NUMBERS = """

CHEMISTRY: keep the same substances, formulas and equations, so the molar ratios stay the same; change only measured or given quantities \
(masses, volumes, concentrations, temperatures, times, currents). Relative atomic masses and formula masses, the molar volume (24 dm^{3}) and the \
Faraday constant are constants, not inputs: they are never changed and are put straight into `expression`. Digits inside formulas (H_{2}SO_{4}) \
are not quantities.
Data-book values are constants too: never list a relative atomic mass, a bond energy, an enthalpy of combustion taken from a table, a molar \
volume or a Faraday constant as a changed quantity (a question whose only numbers are such values has no input to change: applicable = false). \
Keep the quantity names in `expression` to the measured amounts that really change."""

BIOLOGY_NUMBERS = """

BIOLOGY: keep the same organism, process and units; change only measured or given values (counts, lengths, times, masses, percentages, magnification). \
Every new value must be biologically sensible (a cell is not 5 cm long; a heart rate is not 900 per minute). Numbers that are part of the biology \
(chromosome numbers, 4 chambers, 46 chromosomes) are not inputs."""

SUBJECT_CONTEXT = """

SUBJECT NOTE ({subject}): a new context is only possible for a question that tests a calculation or a pattern of reasoning. If the question tests recall \
(a definition, a named substance, organism, structure, organelle, process or piece of apparatus), or depends on one named example, answer \
applicable = false: changing the example would change what is tested."""


def _subject(text, subject):
    """The Physics rules reworded for another subject (the Physics text itself is unchanged, so its cached variants stay valid)."""
    return (text.replace("Cambridge IGCSE Physics", f"Cambridge IGCSE {subject}")
                .replace("the same physics", "the same science").replace("Do not change the physics", "Do not change the science")
                .replace("while the physics, the", "while the science, the").replace("change the physics", "change the science")
                .replace("a different context would change the physics", "a different context would change the science"))


def numbers_rules(subject="Physics"):
    if subject == "Physics":
        return NUMBERS_RULES
    t = _subject(NUMBERS_RULES, subject)
    g = " The exam's standard values may be used without being in the stem: g = 10 N/kg (m/s^{2}), as the original question's options do; put that 10 straight into `expression`."
    t = t.replace(g, " Standard values may be used without being in the stem, as the original question's options do; put them straight into `expression`.")
    return t + (CHEMISTRY_NUMBERS if subject == "Chemistry" else BIOLOGY_NUMBERS if subject == "Biology" else "")


def context_rules(subject="Physics"):
    if subject == "Physics":
        return CONTEXT_RULES
    return _subject(CONTEXT_RULES, subject) + SUBJECT_CONTEXT.format(subject=subject)


def solve_rules(subject="Physics"):
    return SOLVE_RULES if subject == "Physics" else _subject(SOLVE_RULES, subject)


REPAIR_NUMBERS = """

REPAIR. Below is a rewritten question (as data) that FAILED automatic checks, with the reasons. Return the corrected question as `variant` \
(applicable = true). Change only what is needed to remove each reason: keep the same setting and wording, but where the problem is an \
option that repeats another, or an `expression` that disagrees with the correct option, choose new input values (or fix the option or the \
expression) and recompute ALL four options from the new values the way the original's wrong options were built, so the four numbers are different \
and the correct option stays at the original letter. `expression` must give the correct option's number from the new values AND the original's \
correct number from the old values. If the checks cannot be met without changing what the question tests, say applicable = false."""


def repair_prompt(subject, stem, options, answer, var_json, problems):
    rules = (numbers_rules(subject) + REPAIR_NUMBERS)
    return [rules, f"THE ORIGINAL QUESTION (correct answer: {answer}):\n{question_text(stem, options)}\n\nTHE REWRITTEN QUESTION THAT FAILED (data)\n\n{var_json}"
                   "\n\nWHY IT FAILED\n- " + "\n- ".join(problems)]


def question_text(stem, options):
    return stem.strip() + "\n" + "\n".join(f"{'ABCD'[i]}  {o}" for i, o in enumerate(options))


def generate_prompt(rules, stem, options, answer, n, extra=""):
    return [rules, f"THE ORIGINAL QUESTION (correct answer: {answer}):\n{question_text(stem, options)}\n\n"
                   f"Write {n} variant{'s' if n != 1 else ''}.{(' ' + extra) if extra else ''}"]


def solve_prompt(items, subject="Physics"):
    """items: [(stem, options)] -> the prompt for SolveBatch (numbered from 1)."""
    body = "\n\n".join(f"QUESTION {i}\n{question_text(s, o)}" for i, (s, o) in enumerate(items, 1))
    return [solve_rules(subject), body]
