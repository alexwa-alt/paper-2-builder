import checks
import pytest
from conftest import mcq

VALID = {"1.1.5", "1.2.3", "1.5.1"}


def test_good_question_passes():
    assert checks.check(mcq(), VALID) == []


def test_evaluate_and_numbers():
    assert checks.evaluate("0.5*2.0*3.0**2") == pytest.approx(9.0)
    assert checks.evaluate("2 × 10^3 / 4") == pytest.approx(500)
    assert checks.evaluate("sqrt(16) + sin(30)") == pytest.approx(4.5)
    with pytest.raises(ValueError):
        checks.evaluate("__import__('os').system('ls')")
    assert checks.number_in("3.0 × 10⁸ m/s")[0] == pytest.approx(3e8)
    assert checks.number_in("2.4 kJ")[0] == pytest.approx(2.4)
    assert checks.number_in("north") is None


def test_working_must_match_the_key():
    q = mcq(stem="A force of 12 N acts on a 4.0 kg mass. What is its acceleration?",
            options=["0.33 m/s²", "3.0 m/s²", "8.0 m/s²", "48 m/s²"], answer="B", working="12/4.0",
            subpoints=["1.5.1"])
    assert checks.check(q, VALID) == []
    q["answer"] = "D"
    errors = checks.check(q, VALID)
    assert any("matches the option '3.0 m/s²'" in e for e in errors)
    q["working"] = "12*4.0+1"
    assert any("does not match" in e for e in checks.check(q, VALID))


def test_common_faults():
    assert any("all of the above" in e for e in checks.check(
        mcq(options=["mass", "speed", "velocity", "all of the above"]), VALID))
    assert any("four" in e for e in checks.check(mcq(options=["mass", "speed", "velocity"]), VALID))
    assert any("same" in e for e in checks.check(mcq(options=["mass", "Mass", "velocity", "energy"]), VALID))
    assert any("diagram" in e for e in checks.check(mcq(stem="The diagram shows a ramp. Which force acts?"), VALID))
    assert any("'?'" in e for e in checks.check(mcq(stem="Pick the vector"), VALID))
    long_right = mcq(options=["mass", "speed", "the velocity of the object measured in a direction", "energy"])
    assert any("longer" in e for e in checks.check(long_right, VALID))


def test_quiet_fixes():
    q = mcq(subpoints=["1.1.5", "9.9.9", "1.1.5"], difficulty=7)
    assert checks.check(q, VALID) == []
    assert q["subpoints"] == ["1.1.5"] and q["difficulty"] == 3
    assert any("syllabus" in e for e in checks.check(mcq(subpoints=["9.9.9"]), VALID))


def test_near_duplicates():
    existing = ["Which quantity is a vector? A mass B speed C velocity D energy"]
    assert any("already in the bank" in e for e in checks.check(mcq(), VALID, existing))
    first = mcq()
    assert any("this batch" in e for e in checks.check(mcq(), VALID, others=[first]))


def test_balance_spreads_answers_and_orders_numbers():
    items = [mcq(stem=f"Question {i} about vectors?", answer="C") for i in range(8)]
    checks.balance_answers(items, seed="x")
    letters = [q["answer"] for q in items]
    assert max(letters.count(x) for x in "ABCD") <= 2
    for q in items:
        assert q["options"]["ABCD".index(q["answer"])] == "velocity"
    num = mcq(options=["48 N", "3.0 N", "12 N", "0.33 N"], answer="B")
    checks.balance_answers([num])
    assert num["options"] == ["0.33 N", "3.0 N", "12 N", "48 N"] and num["answer"] == "B"
