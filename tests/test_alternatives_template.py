"""Parametric templates: one template, many variants made by code with the answers computed."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from alternatives import template as tp  # noqa: E402

ORIG = {"context": "A block of mass 2.0 kg is lifted through 3.5 m.", "tables": [], "figures": [], "class": "A", "subject": "Physics",
        "parts": [{"label": "(a)", "marks": 2, "text": "Calculate the gain in gravitational potential energy. Use g = 9.8 N/kg."},
                  {"label": "(b)", "marks": 1, "text": "The lift takes 4.0 s. Calculate the power developed."}],
        "scheme": [{"label": "(a)", "marks": 2, "points": ["2.0 x 9.8 x 3.5", "68.6 J"]}, {"label": "(b)", "marks": 1, "points": ["17 W"]}]}


def template(**kw):
    t = {"applicable": True, "reason": "", "context": "A block of mass {m} kg is lifted through {h} m.", "table": [],
         "params": [{"name": "m", "original": 2.0, "lo": 1.0, "hi": 6.0, "decimals": 1}, {"name": "h", "original": 3.5, "lo": 1.5, "hi": 8.0, "decimals": 1},
                    {"name": "t", "original": 4.0, "lo": 2.0, "hi": 9.0, "decimals": 1}],
         "derived": [{"name": "E", "expr": "m * 9.8 * h"}, {"name": "P", "expr": "E / t"}], "constraints": ["h > 1"],
         "parts": [{"label": "(a)", "text": "Calculate the gain in gravitational potential energy. Use g = 9.8 N/kg.", "marks": 2, "answer": "value", "lines": 0,
                    "prefix": "E =", "unit": "J", "working": "{m} * 9.8 * {h}", "mark_points": ["{m} x 9.8 x {h}", "{E:.3g} J"]},
                   {"label": "(b)", "text": "The lift takes {t} s. Calculate the power developed.", "marks": 1, "answer": "value", "lines": 0,
                    "prefix": "P =", "unit": "W", "working": "{E} / {t}", "mark_points": ["{P:.2g} W"]}]}
    t.update(kw)
    t.setdefault("figures", [])
    for pt in t["parts"]:
        pt.setdefault("figure", 0)
    return tp.Template.model_validate(t)


def test_the_template_with_the_originals_values_gives_the_original():
    t = template()
    assert tp.static_problems(t) == [] and tp.roundtrip_problems(t, ORIG) == []


def test_a_template_whose_formula_is_wrong_is_caught_by_the_round_trip():
    t = template(derived=[{"name": "E", "expr": "m * 9.8 + h"}, {"name": "P", "expr": "E / t"}])
    assert any("working" in p or "mark scheme" in p for p in tp.roundtrip_problems(t, ORIG))


def test_variants_have_new_values_and_answers_computed_by_code():
    t = template()
    got, last = tp.make_instances(t, ORIG, 3, seed=1)
    assert len(got) == 3
    for var, notes, vals in got:
        e = vals["m"] * 9.8 * vals["h"]
        assert f"{e:.3g} J" in var["parts"][0]["mark_points"][-1]
        assert str(vals["t"]) in var["parts"][1]["text"] or f"{vals['t']:.1f}" in var["parts"][1]["text"]
    assert len({tuple(v[2].values()) for v in got}) == 3          # all different


def test_a_constraint_that_cannot_be_met_gives_no_variants_instead_of_a_wrong_one():
    t = template(constraints=["m > 100"])
    got, _ = tp.make_instances(t, ORIG, 2, seed=1, tries=50)
    assert got == []


def test_standard_form_and_unknown_names():
    assert tp._spec("sci2", 0.00051, None) == "5.1 x 10^{-4}"
    assert any("no parameter" in p for p in tp.static_problems(template(context="mass {zz} kg")))


def test_significant_figures_are_written_out_never_as_e_notation():
    assert tp._spec(".2g", 4494.0, None) == "4500" and tp._spec(".3g", 1735000.0, None) == "1740000"
    assert tp._spec(".3g", 0.0123456, None) == "0.0123" and tp._spec(".2g", 17.0, None) == "17"
    assert tp._spec(None, 12.3456, None) == "12.3"


def test_constraints_may_join_clauses_and_use_not_equal():
    env = {"a": 2.0, "b": 5.0}
    assert tp.holds("a < b and b < 10", env) and tp.holds("a != b", env) and tp.holds("a < b <= 5", env)
    assert not tp.holds("a > b", env) and not tp.holds("a < b and b > 10", env)


def test_a_words_question_may_add_the_pictures_values_to_the_text():
    o = dict(ORIG, mode="words", figures=["a block hanging 3.5 m above the floor"])
    o["parts"] = [dict(p) for p in ORIG["parts"]]
    t = template()
    assert tp.roundtrip_problems(t, o) == []


def test_a_working_with_a_function_is_written_as_its_value():
    t = template()
    t.parts[1].working = "sqrt({E}) / {t}"
    var, env = tp.instance(t, tp.original_values(t))
    w = var["parts"][1]["working"]
    assert "sqrt" not in w and abs(float(w) - (68.6 ** 0.5) / 4.0) < 1e-6


def test_a_parameter_that_cannot_move_does_not_block_the_others():
    t = template()
    t.params.append(tp.TParam(name="k", original=5.0, lo=5.0, hi=5.0, decimals=1))      # a fixed value that was listed as a parameter
    t.parts[0].text += " The constant is {k}."
    got, _ = tp.make_instances(t, ORIG, 2, seed=3)
    assert len(got) == 2


GRAPH_ORIG = {"subject": "Physics", "class": "B", "context": "A trolley accelerates uniformly from rest. Fig. 1.1 shows its speed against time.",
              "tables": [], "figures": ["graph of speed v / m/s (0 to 12) against time t / s (0 to 6): crosses at (0, 0), (2, 4), (4, 8), (6, 12)"],
              "parts": [{"label": "(a)", "marks": 2, "text": "Use Fig. 1.1 to calculate the acceleration of the trolley."}],
              "scheme": [{"label": "(a)", "marks": 2, "points": ["12 / 6", "2.0 m/s^2"]}]}


def graph_template(**kw):
    fig = {"kind": "graph", "x_label": "t / s", "y_label": "v / m/s", "x_max": "6", "y_max": "a*6*1.1", "line": "straight", "supply": "none",
           "series": [], "parallel": [], "voltmeters": [], "instrument": "none", "scale_min": "0", "scale_max": "0", "major_step": "0",
           "minor_per_major": 0, "reading": "0", "unit": "",
           "points": [["0", "0"], ["2", "a*2"], ["4", "a*4"], ["6", "a*6"]]}
    fig.update(kw)
    return template(context="A trolley accelerates uniformly from rest. Fig. 1.1 shows its speed against time.", constraints=[],
                    params=[{"name": "a", "original": 2.0, "lo": 1.0, "hi": 4.0, "decimals": 1}], derived=[],
                    figures=[fig], parts=[{"label": "(a)", "text": "Use Fig. 1.1 to calculate the acceleration of the trolley.", "marks": 2,
                                          "answer": "value", "lines": 0, "prefix": "a =", "unit": "m/s^2", "figure": 1, "working": "{a}",
                                          "mark_points": ["{a} x 6 / 6", "{a:.2g} m/s^2"]}])


def test_a_graph_template_round_trips_and_redraws_the_graph_for_new_values():
    t = graph_template()
    assert tp.static_problems(t) == [] and tp.roundtrip_problems(t, GRAPH_ORIG) == []
    var, _ = tp.instance(t, {"a": 3.0})
    assert var["figures"][0]["points"][-1] == [6.0, 18.0] and var["parts"][0]["figure"] == 1


def test_a_graph_that_loses_the_originals_data_fails_the_round_trip():
    t = graph_template(points=[["0", "0"], ["1", "a*3"], ["5", "a*7"], ["7", "a*9"]])
    assert any("figure 1" in p for p in tp.roundtrip_problems(t, GRAPH_ORIG))


def test_an_unknown_name_in_a_figure_formula_is_a_static_problem():
    t = graph_template(y_max="zz*2")
    assert any("zz" in p for p in tp.static_problems(t))
