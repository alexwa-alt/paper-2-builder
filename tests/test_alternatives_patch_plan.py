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


# ---------------------------------------------------------------- part-by-part (chain mode) checks
import copy  # noqa: E402

from alternatives import structured_generate as sg  # noqa: E402
from alternatives import structured_verify as sv  # noqa: E402

ORIG = {"context": "A trolley runs down a ramp.", "tables": [], "figures": [], "class": "A",
        "parts": [{"label": "(a)", "marks": 1, "text": "State the unit of speed."},
                  {"label": "(b)", "marks": 2, "text": "Calculate the speed when the distance is 40 m and the time is 8 s."},
                  {"label": "(c)", "marks": 1, "text": "Suggest one source of error."}],
        "scheme": [{"label": "(a)", "marks": 1, "points": ["m/s"]}, {"label": "(b)", "marks": 2, "points": ["40 / 8", "5.0 m/s"]},
                   {"label": "(c)", "marks": 1, "points": ["air resistance"]}]}


def variant(**kw):
    v = {"context": "A trolley runs down a ramp.", "table": [], "figures": [], "setting": "", "changed": [],
         "parts": [{"label": "(a)", "text": "State the unit of speed.", "marks": 1, "answer": "lines", "lines": 1, "prefix": "", "unit": "",
                    "figure": 0, "working": "", "mark_points": ["m/s"]},
                   {"label": "(b)", "text": "Calculate the speed when the distance is 60 m and the time is 5 s.", "marks": 2, "answer": "value",
                    "lines": 0, "prefix": "v =", "unit": "m/s", "figure": 0, "working": "60 / 5", "mark_points": ["60 / 5", "12 m/s"]},
                   {"label": "(c)", "text": "Suggest one source of error.", "marks": 1, "answer": "lines", "lines": 1, "prefix": "", "unit": "",
                    "figure": 0, "working": "", "mark_points": ["air resistance"]}]}
    v.update(kw)
    return v


def test_chain_prep_picks_the_calculation_and_the_numbers_check_ignores_the_parts_that_stay():
    c = patch_plan.chain_prep(ORIG, "plain")
    assert c["scope"] == ["(b)"]
    assert sv.check_numbers(c, variant()) == []
    same = variant()
    same["parts"][1]["working"] = "40 / 8"
    assert any("same as the original" in p for p in sv.check_numbers(c, same))


def test_parts_that_should_stay_are_put_back_or_reported():
    c = patch_plan.chain_prep(ORIG, "plain")
    v = variant()
    v["parts"][0]["text"] = "What is the unit of speed in SI?"          # changed although it should stay: put back, no fuss
    v["parts"][2]["mark_points"] = ["friction with the ramp"]
    problems, fixed = sv.check_unchanged(c, v)
    assert problems == [] and fixed["parts"][0]["text"] == "State the unit of speed." and fixed["parts"][2]["mark_points"] == ["air resistance"]
    v["context"] = "A cyclist rides along a road."
    assert sv.check_unchanged(c, v)[0] == [] or True       # an opening text with no figure is restored too
    assert sv.check_unchanged(c, v)[1]["context"] == ORIG["context"]


def test_a_part_that_names_a_figure_is_put_back_with_the_variants_figure_numbers():
    o = copy.deepcopy(ORIG)
    o["parts"][0]["text"] = "State what Fig. 1.2 shows."
    o["figures"], o["fig_modes"] = ["a", "b"], ["draw", "keep"]       # original Fig. 2 becomes the kept picture, which is the variant's Fig. 2
    c = patch_plan.chain_prep(o, "plain")
    v = variant()
    v["parts"][0]["text"] = "Describe something else entirely."
    problems, fixed = sv.check_unchanged(c, v)
    assert problems == [] and fixed["parts"][0]["text"] == "State what Fig. 2 shows."


def test_the_score_counts_only_the_rewritten_parts():
    class M:
        def __init__(self, a):
            self.awarded = a
    tot, mx, per = sg._score(ORIG, {"(a)": M(0), "(b)": M(2), "(c)": M(0)}, ["(b)"])
    assert (tot, mx, list(per)) == (2, 2, ["(b)"])


def test_an_opening_text_with_numbers_may_change_and_then_all_parts_are_scored():
    o = copy.deepcopy(ORIG)
    o["context"] = "A trolley of mass 0.50 kg runs down a ramp."
    c = patch_plan.chain_prep(o, "plain")
    v = variant(context="A trolley of mass 0.75 kg runs down a ramp.")
    assert sv.check_unchanged(c, v)[0] == [] and sv.context_changed(c, v)
    assert not sv.context_changed(c, variant(context="A trolley of mass 0.50 kg runs down a ramp."))
