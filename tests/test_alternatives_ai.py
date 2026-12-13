"""Make alternatives, AI half (scripts/alternatives/): the code checks, the safe expression evaluator and the generate-check-
solve pipeline, with a scripted stand-in for the AI (no network, no cost)."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from alternatives import generate, schema, verify  # noqa: E402

ORIG = {"stem": "A trolley of mass 2.0 kg moves at 3.0 m/s. What is its kinetic energy?",
        "options": ["3.0 J", "6.0 J", "9.0 J", "18 J"], "answer": "C"}


def nv(m, v, opts, answer="C", stem=None, expr="0.5*m*v**2", extra=None):
    q = [schema.Quantity(name="m", old=2.0, new=m, unit="kg"), schema.Quantity(name="v", old=3.0, new=v, unit="m/s")]
    return schema.NumberVariant(stem=stem or f"A trolley of mass {m:g} kg moves at {v:g} m/s. What is its kinetic energy?",
                                options=opts, answer=answer, quantities=extra or q, expression=expr)


GOOD = nv(5.0, 4.0, ["10 J", "20 J", "40 J", "80 J"])          # 0.5*5*16 = 40
GOOD2 = nv(4.0, 5.0, ["25 J", "50 J", "100 J", "200 J"])       # 50, answer C = 100? no: fixed below
GOOD2 = nv(6.0, 5.0, ["37 J", "75 J", "150 J", "300 J"], expr="0.5*m*v**2")    # 75 is B: wrong letter on purpose


def d(v):
    return v.model_dump()


# ---------------------------------------------------------------- evaluator and number reading
def test_evaluate_arithmetic_and_functions():
    assert verify.evaluate("0.5*m*v**2", {"m": 2, "v": 3}) == 9
    assert verify.evaluate("sqrt(2*g*h)", {"g": 10, "h": 5}) == pytest.approx(10)
    assert verify.evaluate("2*pi*r", {"r": 1}) == pytest.approx(6.2832, rel=1e-4)
    assert verify.evaluate("v^2/r", {"v": 6, "r": 3}) == 12            # ^ is written as a power


@pytest.mark.parametrize("bad", ["__import__('os').system('x')", "m.real", "open('f')", "m if v else 1", "[1,2]", "x**999",
                                 "1/0", "sqrt(-1)", "lambda: 1", "m == 1", "a"])
def test_evaluate_refuses_anything_but_arithmetic(bad):
    with pytest.raises(verify.Unsafe):
        verify.evaluate(bad, {"m": 1, "v": 1})


@pytest.mark.parametrize("text,value", [("2.5 x 10^3 N", 2500), ("0.50 m/s^2", 0.5), ("120 cm3", 120), ("4.0 J", 4.0),
                                        ("1.2 × 10^-3 m", 0.0012), ("−5 C", -5), ("30 N", 30)])
def test_parse_number(text, value):
    assert verify.parse_number(text)[0] == pytest.approx(value)


@pytest.mark.parametrize("text", ["3 N and 4 N", "force and weight", "", "2.0 kg 3.0 m"])
def test_parse_number_needs_exactly_one_number(text):
    assert verify.parse_number(text) is None


# ---------------------------------------------------------------- the code checks
def test_a_good_numeric_variant_passes():
    problems, notes = verify.check_numbers(ORIG, d(GOOD))
    assert problems == [] and notes == []


def test_wrong_arithmetic_is_caught():
    bad = nv(5.0, 4.0, ["10 J", "20 J", "45 J", "80 J"])               # 40 J is right, option says 45
    assert any("new values" in p for p in verify.check_numbers(ORIG, d(bad))[0])


def test_an_expression_that_does_not_match_the_original_is_caught():
    bad = nv(5.0, 4.0, ["10 J", "20 J", "40 J", "80 J"], expr="0.5*m*v**2 + 1")
    assert verify.check_numbers(ORIG, d(bad))[0]


def test_unchanged_values_and_moved_answer_are_caught():
    same = nv(2.0, 3.0, ["3.0 J", "6.0 J", "9.0 J", "18 J"])
    p = " ".join(verify.check_numbers(ORIG, d(same))[0])
    assert "did not change" in p and "almost" in p and "still in the stem" in p
    moved = nv(5.0, 4.0, ["10 J", "20 J", "80 J", "40 J"], answer="D")
    assert any("another letter" in p for p in verify.check_numbers(ORIG, d(moved))[0])


def test_options_that_are_not_single_numbers_are_caught():
    bad = nv(5.0, 4.0, ["10 J", "20 J", "40 J", "a lot"])
    assert verify.check_numbers(ORIG, d(bad))[0]


def test_context_check_wants_a_real_change():
    same = {"stem": ORIG["stem"] + " Quickly.", "options": ORIG["options"], "answer": "C"}
    assert any("too similar" in p for p in verify.check_context(ORIG, same)[0])
    new = {"stem": "A steel ball of mass 2.0 kg rolls across ice at 3.0 m/s. How much energy does the ball have because of its motion?",
           "options": ORIG["options"], "answer": "C"}
    assert verify.check_context(ORIG, new)[0] == []


def test_structure_catches_latex_and_duplicates():
    assert verify.structure("Q?", ["a", "a", "b", "c"], "A")
    assert verify.structure("Find $$x$$?", ["a", "b", "c", "d"], "A")
    assert verify.structure("Q?", ["a", "b", "c", "d"], "E")


# ---------------------------------------------------------------- the pipeline, with a scripted AI
class FakeEngine:
    """Returns the scripted answers in order and remembers what it was asked."""

    def __init__(self, *answers):
        self.answers, self.asked = list(answers), []

    def ask(self, contents, sch, temperature=None, light=False, **kw):
        self.asked.append((sch.__name__, contents))
        return self.answers.pop(0)


def batch(*variants, applicable=True, reason=""):
    return schema.NumberBatch(applicable=applicable, reason=reason, variants=list(variants))


def solved(*letters, unrealistic=None):
    """A blind-solve answer per letter. unrealistic: {item number: text} for items the solver flags."""
    return schema.SolveBatch(answers=[schema.Solved(n=i, working="w", answer=a, problem="",
                                                    unrealistic=(unrealistic or {}).get(i, ""))
                                      for i, a in enumerate(letters, 1)])


def test_pipeline_keeps_variants_the_solver_agrees_with():
    eng = FakeEngine(batch(GOOD), solved("C", "C"))                    # control (original) and the variant
    out = generate.make_variants(eng, "numbers", ORIG, 1)
    assert out["control"] is True and out["calls"] == 1
    assert [v["ok"] for v in out["variants"]] == [True] and out["variants"][0]["solve"] == "agree"
    # the solver is never shown the intended answers
    solver_text = str(eng.asked[1][1])
    assert "correct answer" not in solver_text.lower()


def test_pipeline_drops_a_variant_the_solver_disagrees_with_then_asks_again():
    other = nv(10.0, 2.0, ["5 J", "10 J", "20 J", "40 J"])             # 0.5*10*4 = 20 -> C
    eng = FakeEngine(batch(GOOD), solved("C", "B"), batch(other, GOOD), solved("C", "C", "C"))
    out = generate.make_variants(eng, "numbers", ORIG, 1)
    assert out["calls"] == 2
    ok = [v for v in out["variants"] if v["ok"]]
    assert len(ok) == 1 and ok[0]["stem"] == other.stem
    assert any("solver chose B" in p for v in out["variants"] for p in v["problems"])
    assert "solver chose B" in str(eng.asked[2][1])                    # told why the first one failed


def test_pipeline_not_applicable_stops_early():
    eng = FakeEngine(batch(applicable=False, reason="options are words"))
    out = generate.make_variants(eng, "numbers", ORIG, 2)
    assert out["applicable"] is False and out["reason"] == "options are words" and len(eng.asked) == 1


def test_uncertain_when_the_solver_fails_the_original():
    eng = FakeEngine(batch(GOOD), solved("B", "C"))
    out = generate.make_variants(eng, "numbers", ORIG, 1, retry=False)
    assert out["control"] is False and out["variants"][0]["ok"] and out["variants"][0]["solve"] == "uncertain"


def test_solver_problem_report_fails_the_variant():
    ans = schema.SolveBatch(answers=[schema.Solved(n=1, working="w", answer="C", problem="", unrealistic=""),
                                     schema.Solved(n=2, working="w", answer="C", problem="two options are correct", unrealistic="")])
    out = generate.make_variants(FakeEngine(batch(GOOD), ans), "numbers", ORIG, 1, retry=False)
    assert not out["variants"][0]["ok"] and "two options" in out["variants"][0]["problems"][0]


def test_duplicates_are_dropped():
    eng = FakeEngine(batch(GOOD, GOOD), solved("C", "C"))
    out = generate.make_variants(eng, "numbers", ORIG, 2, retry=False)
    assert [v["ok"] for v in out["variants"]] == [True, False]


def test_context_pipeline():
    cv = schema.ContextVariant(stem="A steel ball of mass 2.0 kg rolls across ice at 3.0 m/s. How much kinetic energy does the ball have?",
                               options=["3.0 J", "6.0 J", "9.0 J", "18 J"], answer="C", setting="steel ball on ice")
    eng = FakeEngine(schema.ContextBatch(applicable=True, reason="", variants=[cv]), solved("C", "C"))
    out = generate.make_variants(eng, "context", ORIG, 1)
    assert out["variants"][0]["ok"] and out["variants"][0]["setting"] == "steel ball on ice"


def test_fingerprint_changes_with_the_question():
    a = generate.fingerprint("s", ["1", "2", "3", "4"], "A")
    assert a == generate.fingerprint("s ", ["1", "2", "3", "4"], "A") and a != generate.fingerprint("s", ["1", "2", "3", "5"], "A")


def test_ellipsis_and_much_shorter_stems_are_caught():
    cut = {"stem": "A boat is crossing a river, heading directly north relative to the water at 60 m/s...",
           "options": ORIG["options"], "answer": "C"}
    assert any("ellipsis" in p for p in verify.check_context(ORIG, cut)[0])
    short = {"stem": "Energy?", "options": ORIG["options"], "answer": "C"}
    assert any("shorter" in p for p in verify.check_context(ORIG, short)[0])


def test_context_variants_may_share_options():
    cv = lambda s: schema.ContextVariant(stem=s, options=ORIG["options"], answer="C", setting="x")      # noqa: E731
    a = cv("A steel ball of mass 2.0 kg rolls across ice at 3.0 m/s. How much kinetic energy does the ball have?")
    b = cv("A cyclist of mass 2.0 kg freewheels along a path at 3.0 m/s. What is the energy of the cyclist due to its motion?")
    eng = FakeEngine(schema.ContextBatch(applicable=True, reason="", variants=[a, b]), solved("C", "C", "C"))
    out = generate.make_variants(eng, "context", ORIG, 2, retry=False)
    assert [v["ok"] for v in out["variants"]] == [True, True]


def test_unrealistic_values_are_a_note_for_the_teacher_not_a_failure():
    out = generate.make_variants(FakeEngine(batch(GOOD), solved("C", "C", unrealistic={2: "a trolley at 4 m/s is fine but 5 kg is odd"})),
                                 "numbers", ORIG, 1, retry=False)
    v = out["variants"][0]
    assert v["ok"] and any(n.startswith("check: ") for n in v["notes"])
    # ...unless the solver says the same of the original (then it is the question's own style)
    out = generate.make_variants(FakeEngine(batch(GOOD), solved("C", "C", unrealistic={1: "odd", 2: "odd"})), "numbers", ORIG, 1, retry=False)
    assert not any(n.startswith("check: ") for n in out["variants"][0]["notes"])


def test_small_changes_are_fine_when_one_quantity_changes_clearly_and_the_answer_moves():
    slight = nv(2.0, 4.5, ["4.0 J", "9.0 J", "20 J", "40 J"], expr="0.5*m*v**2")      # mass unchanged: a real change is needed
    assert any("did not change" in p for p in verify.check_numbers(ORIG, d(slight))[0])
    ok = nv(2.1, 4.0, ["3.2 J", "6.4 J", "17 J", "34 J"], expr="0.5*m*v**2")           # 0.5*2.1*16 = 16.8 -> 17
    problems = verify.check_numbers(ORIG, d(ok))[0]
    assert problems == []


def test_other_subjects_get_their_own_rules_and_physics_is_unchanged():
    from alternatives import prompts
    assert prompts.numbers_rules("Physics") is prompts.NUMBERS_RULES and prompts.context_rules("Physics") is prompts.CONTEXT_RULES
    chem = prompts.numbers_rules("Chemistry")
    assert "Physics" not in chem and "g = 10" not in chem and "Relative atomic masses" in chem
    assert "Physics" not in prompts.numbers_rules("Biology") and "BIOLOGY:" in prompts.numbers_rules("Biology")
    assert "recall" in prompts.context_rules("Chemistry") and "Physics" not in prompts.context_rules("Biology")
    assert "Physics" not in prompts.solve_rules("Chemistry") and prompts.solve_rules("Physics") is prompts.SOLVE_RULES


def test_digits_inside_chemical_formulas_are_not_old_values_in_chemistry():
    from alternatives import verify
    orig = {"stem": "2.0 mol of H_{2}SO_{4} reacts. How many moles of NaOH are needed?", "options": ["1.0", "2.0", "4.0", "8.0"], "answer": "C"}
    var = {"stem": "3.0 mol of H_{2}SO_{4} reacts. How many moles of NaOH are needed?", "options": ["1.5", "3.0", "6.0", "12.0"], "answer": "C",
           "quantities": [{"name": "n", "old": 2.0, "new": 3.0, "unit": "mol"}], "expression": "2*n", "setting": ""}
    assert verify.check_numbers(orig, var, subject="Chemistry")[0] == []
    assert any("still in the stem" in p for p in verify.check_numbers(orig, var)[0])


def test_a_failed_numeric_variant_is_repaired_once_then_solved():
    bad = nv(5.0, 4.0, ["10 J", "20 J", "40 J", "40 J"])                 # two options show the same number
    fixed = schema.NumberFixed(applicable=True, reason="", variant=GOOD)
    eng = FakeEngine(batch(bad), fixed, solved("C", "C"))
    out = generate.make_variants(eng, "numbers", ORIG, 1, retry=False)
    assert [a for a, _ in eng.asked] == ["NumberBatch", "NumberFixed", "SolveBatch"]
    assert out["variants"][0]["ok"] and any("corrected" in n for n in out["variants"][0]["notes"])


def test_a_variant_that_is_still_wrong_after_repair_is_not_kept():
    bad = nv(5.0, 4.0, ["10 J", "20 J", "40 J", "40 J"])
    eng = FakeEngine(batch(bad), schema.NumberFixed(applicable=True, reason="", variant=bad))
    out = generate.make_variants(eng, "numbers", ORIG, 1, retry=False)
    assert not out["variants"][0]["ok"] and out["variants"][0]["problems"]


def test_chemistry_question_with_only_formulas_is_refused_free():
    q = {"stem": "Which equation shows H2SO4 reacting with NaOH?", "options": ["a", "b", "c", "d"], "answer": "A"}
    eng = FakeEngine()
    out = generate.make_variants(eng, "numbers", q, 2, subject="Chemistry")
    assert out["applicable"] is False and eng.asked == []
