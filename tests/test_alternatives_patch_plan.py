"""Free triage for part-by-part rewriting: calculations with numbers in the text are patchable; readings and linked parts are not."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from alternatives import patch_plan  # noqa: E402


def prep(*parts):
    return {"parts": [{"label": l, "marks": m, "text": t} for l, m, t in parts]}


def test_a_stand_alone_calculation_is_patchable_and_words_parts_stay():
    p = patch_plan.plan(prep(("(a)", 3, "Calculate the power when the current is 2.0 A and the voltage is 6.0 V."),
                             ("(b)", 1, "Suggest one source of error.")))
    assert p["patch"] == ["(a)"] and p["marks"] == 3 and p["share"] == 0.75


def test_a_calculation_from_figure_readings_is_not_patchable():
    p = patch_plan.plan(prep(("(a)", 1, "Record the weight W1 shown in Fig. 1.1."),
                             ("(b)", 2, "Calculate the density using your reading from (a) and 3.0 cm3.")))
    assert p["patch"] == []                      # (b) quotes a reading that cannot change


def test_a_part_that_quotes_a_patchable_answer_keeps_it_unchanged():
    p = patch_plan.plan(prep(("(a)", 2, "Calculate the speed when the distance is 40 m and the time is 8 s."),
                             ("(b)", 1, "Plot a graph of your answer to (a).")))
    assert p["patch"] == []                      # (b) would be left expecting the old answer


def test_chains_join_parts_that_name_each_other_or_the_same_figure():
    q = prep(("(a)", 1, "Record the weight W1 shown in Fig. 1.1."),
             ("(b)", 2, "Calculate the density using your reading from (a)."),
             ("(c)", 1, "Suggest one source of error."))
    q["figures"] = ["a forcemeter"]
    q["fig_modes"] = ["draw"]
    c = patch_plan.chains(q)
    kinds = sorted((x["kind"], x["marks"]) for x in c)
    assert kinds == [("rewritable", 3), ("words", 1)]
    q["fig_modes"] = ["keep"]                        # the same chain on a picture that is kept unchanged cannot change
    assert sorted(x["kind"] for x in patch_plan.chains(q)) == ["fixed", "words"]
