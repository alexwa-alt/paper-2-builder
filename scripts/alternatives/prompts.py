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


def question_text(stem, options):
    return stem.strip() + "\n" + "\n".join(f"{'ABCD'[i]}  {o}" for i, o in enumerate(options))


def generate_prompt(rules, stem, options, answer, n, extra=""):
    return [rules, f"THE ORIGINAL QUESTION (correct answer: {answer}):\n{question_text(stem, options)}\n\n"
                   f"Write {n} variant{'s' if n != 1 else ''}.{(' ' + extra) if extra else ''}"]


def solve_prompt(items):
    """items: [(stem, options)] -> the prompt for SolveBatch (numbered from 1)."""
    body = "\n\n".join(f"QUESTION {i}\n{question_text(s, o)}" for i, (s, o) in enumerate(items, 1))
    return [SOLVE_RULES, body]
