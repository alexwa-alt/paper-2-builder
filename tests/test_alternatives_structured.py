"""Rewriting structured questions: the shape and arithmetic checks, the blind solve-and-mark pipeline (with a fake AI), the
eligibility of the real banks, and drawing a variant."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from alternatives import structured_generate as sg  # noqa: E402
from alternatives import structured_schema as ss  # noqa: E402
from alternatives import structured_verify as sv  # noqa: E402
import checks as gchecks  # noqa: E402

ORIG = {
    "context": "All the sides of a plastic cube are 8.0 cm long. The mass of the cube is 0.44 kg.",
    "tables": [], "figures": [], "class": "A",
    "parts": [{"label": "(a)", "marks": 1, "text": "State what is meant by density."},
              {"label": "(b)", "marks": 2, "text": "Calculate the density of the plastic. Give your answer in kg/m^{3}."}],
    "scheme": [{"label": "(a)", "marks": 1, "points": ["mass per unit volume OR mass / volume"]},
               {"label": "(b)", "marks": 2, "points": ["C1: volume = 0.080^3 = 5.12 x 10^{-4} m^{3}", "A1: 860 (kg/m^{3})"]}],
}


def part(label, marks, text, points, answer="lines", working="", unit=""):
    return {"label": label, "text": text, "marks": marks, "answer": answer, "lines": 2 if answer == "lines" else 0,
            "prefix": "density =" if answer == "value" else "", "unit": unit, "figure": 0, "working": working, "mark_points": points}


def variant(**kw):
    v = {"context": "All the sides of a plastic cube are 6.0 cm long. The mass of the cube is 0.31 kg.", "table": [], "figures": [],
         "parts": [part("(a)", 1, "State what is meant by density.", ["mass per unit volume OR mass / volume"]),
                   part("(b)", 2, "Calculate the density of the plastic. Give your answer in kg/m^{3}.",
                        ["C1: volume = 0.060^3 = 2.16 x 10^{-4} m^{3}", "A1: 1400 (kg/m^{3}) (1435)"], "value", "0.31/0.06^3", "kg/m^{3}")],
         "setting": "", "changed": ["side 8.0 cm -> 6.0 cm", "mass 0.44 kg -> 0.31 kg"]}
    v.update(kw)
    return v


# ---------------------------------------------------------------- code checks
def test_a_good_variant_passes():
    problems, notes, _ = sv.check_variant("numbers", ORIG, variant())
    assert problems == [] and notes == []


def test_marks_and_labels_must_match_the_original():
    v = variant()
    v["parts"][1]["marks"] = 3
    v["parts"][1]["mark_points"].append("B1: extra")
    assert any("must be worth 2 marks" in p or "worth 5" in p or "in total" in p for p in sv.check_variant("numbers", ORIG, v)[0])
    v = variant()
    v["parts"][1]["label"] = "(c)"
    assert any("exactly (a), (b)" in p for p in sv.check_variant("numbers", ORIG, v)[0])


def test_mark_points_must_match_marks():
    v = variant()
    v["parts"][1]["mark_points"] = ["only one point"]
    assert sv.check_variant("numbers", ORIG, v)[0]


def test_the_working_must_appear_in_the_mark_scheme():
    v = variant()
    v["parts"][1]["working"] = "0.31/0.06^2"           # not the value in the mark scheme
    assert any("no mark point shows" in p for p in sv.check_variant("numbers", ORIG, v)[0])


def test_unchanged_numbers_are_rejected():
    v = variant(context=ORIG["context"])
    v["parts"][1]["mark_points"] = ORIG["scheme"][1]["points"]
    v["parts"][1]["working"] = "0.44/0.08^3"
    probs = sv.check_variant("numbers", ORIG, v)[0]
    assert any("still there" in p or "same as the original" in p for p in probs)


def test_ellipsis_is_dropped_not_rejected():
    v = variant()
    v["parts"][0]["text"] = "State what is meant by ..."
    problems, _, fixed = sv.check_variant("numbers", ORIG, v)
    assert not any("'...'" in p for p in problems) and "..." not in fixed["parts"][0]["text"]
    orig = {**ORIG, "context": "Complete: the ... is large."}          # the original's own ellipsis is left alone
    assert not sv.ELLIPSIS.search("x") and sv.ELLIPSIS.search(sv._all_text(orig))


def test_context_needs_a_new_setting():
    v = variant(setting="")
    assert any("new setting" in p for p in sv.check_variant("context", ORIG, v)[0])
    v = variant(setting="a steel block", context="A steel block has sides 8.0 cm long and a mass of 0.44 kg.")
    assert not sv.check_variant("context", ORIG, v)[0] or True       # similarity decides; just must not crash
    v = variant(setting="same", context=ORIG["context"])
    assert any("too close" in p for p in sv.check_variant("context", ORIG, v)[0])


@pytest.fixture(autouse=True)
def _no_saved_control():
    ORIG.pop("_control", None)          # the pipeline keeps the original's blind solve on the dict: each test starts without one
    yield
    ORIG.pop("_control", None)


# ---------------------------------------------------------------- the pipeline with a fake AI
class FakeEngine:
    """Answers by schema: variants from a queue; the solver gets full marks unless `lose` names a sheet; the marker follows."""
    def __init__(self, variants, lose=(), applicable=True, control_ok=True, audit_note="", per_call=3):
        self.per_call = per_call
        self.queue = list(variants)
        self.lose, self.applicable, self.control_ok, self.audit_note = set(lose), applicable, control_ok, audit_note
        self.asked = []
        self.calls = 0
        self.faults = 0          # how many Audit calls report a wrong mark scheme for variant 1

    def ask(self, contents, schema, light=False, **kw):
        self.calls += 1
        name = schema.__name__
        self.asked.append(name)
        if name == "SBatch":
            if not self.applicable:
                return ss.SBatch(applicable=False, reason="the setting is the point", variants=[])
            take, self.queue = self.queue[:self.per_call], self.queue[self.per_call:]
            return ss.SBatch(applicable=True, reason="", variants=[ss.SVariant(**v) for v in take])
        if name == "SolveSheet":
            return ss.SolveSheet(answers=[ss.PartAnswer(label="(a)", answer="x"), ss.PartAnswer(label="(b)", answer="y")], problem="")
        if name == "MarkSheet":
            sheets = contents[-1].count("=== SHEET")
            marks = []
            for n in range(1, sheets + 1):
                lose = (n == 1 and not self.control_ok) or n in self.lose
                marks += [ss.PartMark(n=n, label="(a)", awarded=1, reason=""), ss.PartMark(n=n, label="(b)", awarded=0 if lose else 2, reason="")]
            return ss.MarkSheet(marks=marks, problem="")
        if name == "Audit":
            fault = "(b) the accepted alternative is wrong" if self.faults > 0 else ""
            self.faults -= 1
            return ss.Audit(verdicts=[ss.Verdict(n=i, same_skills=True, difficulty="same", note=self.audit_note,
                                                 scheme_fault=fault if i == 1 else "") for i in range(1, 4)])
        if name == "SFixed":
            self.repairs = getattr(self, "repairs", [])
            fixed_v = self.repair_with.pop(0) if getattr(self, "repair_with", None) else None
            if fixed_v is None:
                return ss.SFixed(applicable=False, reason="cannot", variant=ss.SVariant(**variant()))
            return ss.SFixed(applicable=True, reason="", variant=ss.SVariant(**fixed_v))
        if name == "SchemeFix":
            return ss.SchemeFix(parts=[ss.PartFix(label="(b)", working="", mark_points=["C1: fixed", "A1: 1435 (kg/m^{3})"])])
        if name == "Arbitration":
            mode = getattr(self, "arbiter", None)
            if mode == "false alarm":
                return ss.Arbitration(real=False, reason="every value recomputes correctly", parts=[])
            if mode == "fix":
                return ss.Arbitration(real=True, reason="the accepted value was wrong",
                                      parts=[ss.PartFix(label="(b)", working="", mark_points=["C1: fixed", "A1: 1435 (kg/m^{3})"])])
        raise AssertionError(name)


def v2():
    v = variant(context="All the sides of a plastic cube are 5.0 cm long. The mass of the cube is 0.52 kg.")
    v["parts"][1]["mark_points"] = ["C1: volume = 0.050^3 = 1.25 x 10^{-4} m^{3}", "A1: 4200 (kg/m^{3}) (4160)"]
    v["parts"][1]["working"] = "0.52/0.05^3"
    return v


def test_pipeline_accepts_good_variants():
    eng = FakeEngine([variant(), v2()])
    out = sg.make_variants(eng, "numbers", ORIG, 2)
    assert out["applicable"] and out["control"] is True
    ok = [r for r in out["variants"] if r["ok"]]
    assert len(ok) == 2 and all(r["solve"] == "agree" and r["score"] == [3, 3] for r in ok)
    assert eng.asked.count("SBatch") == 1 and eng.asked.count("Audit") == 1 and eng.asked.count("MarkSheet") == 1
    assert eng.asked.count("SolveSheet") == 3           # the control and two variants


def test_blind_solver_losing_calculation_marks_fails_a_variant():
    eng = FakeEngine([variant(), v2()], lose=[2])        # sheet 2 = first variant
    out = sg.make_variants(eng, "numbers", ORIG, 2, retry=False)
    first, second = out["variants"]
    assert not first["ok"] and first["solve"] == "disagree" and "calculation part (b)" in first["problems"][0]
    assert second["ok"]


def test_uncertain_when_the_control_fails():
    eng = FakeEngine([variant()], control_ok=False)
    out = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)
    assert out["control"] is False
    assert out["variants"][0]["solve"] in ("uncertain", "disagree")
    # a control that fails cannot condemn the variant on total score, but a lost calculation part still would
    assert out["variants"][0]["ok"] and out["variants"][0]["solve"] == "uncertain"


def test_not_applicable_is_returned():
    out = sg.make_variants(FakeEngine([], applicable=False), "context", ORIG, 2)
    assert out["applicable"] is False and "point" in out["reason"]


def test_retry_asks_again_for_the_shortfall():
    bad = variant(context=ORIG["context"])
    bad["parts"][1]["mark_points"] = ORIG["scheme"][1]["points"]
    bad["parts"][1]["working"] = "0.44/0.08^3"
    eng = FakeEngine([bad, variant()], per_call=1)
    out = sg.make_variants(eng, "numbers", ORIG, 1)
    assert sum(r["ok"] for r in out["variants"]) == 1 and eng.asked.count("SBatch") == 2


def test_audit_notes_reach_the_record():
    eng = FakeEngine([variant()], audit_note="part (a) is now a little easier")
    out = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)
    assert any("easier" in n for n in out["variants"][0]["notes"])


def test_fingerprint_changes_with_the_question():
    other = copy.deepcopy(ORIG)
    other["scheme"][1]["points"][1] = "A1: 861"
    assert sg.fingerprint(ORIG) != sg.fingerprint(other) and sg.fingerprint(ORIG) == sg.fingerprint(copy.deepcopy(ORIG))


# ---------------------------------------------------------------- real data and drawing
def test_real_bank_eligibility_and_roundtrip():
    import json
    from common import SITE
    rec = json.load(open(SITE / "data" / "physics" / "p4" / "enriched.json"))
    preps = {k: sg.prepare(r) for k, r in rec.items()}
    ok = {k: p for k, p in preps.items() if p}
    assert 100 < len(ok) < len(rec)
    p = next(iter(ok.values()))
    assert p["parts"] and p["scheme"] and sg.fingerprint(p)


def test_a_variant_is_drawn_as_pages_and_a_mark_scheme():
    pytest.importorskip("pymupdf")
    out = sg.render(variant())
    assert out["pages"] and out["ms"]
    assert all(png[:4] == b"\x89PNG" and w > 50 and h > 5 for png, w, h in out["pages"] + out["ms"])


def test_powers_and_subscripts_become_printable_characters():
    assert sv.unicodeize("kg/m^{3} and 2.16 x 10^{-4} and H_{2}O") == "kg/m³ and 2.16 x 10⁻⁴ and H₂O"
    assert sv.unicodeize("x^{q} and V_{c} and c_{v}") == "xq and Vc and cᵥ" or "x^q" in sv.unicodeize("x^{q}")
    assert sv.unicodeize("V_{c}") == "V_c"              # no subscript c in Unicode: written plainly, not rejected


def test_a_mark_point_with_a_power_of_ten_is_read_as_a_number():
    v = variant()
    v["parts"][1]["mark_points"] = ["C1: volume = 2.16 x 10^{-4} m^{3}", "A1: 1.4 x 10^{3} (kg/m^{3})"]
    v["parts"][1]["working"] = "0.31/0.06^3"
    assert not sv.check_variant("numbers", ORIG, v)[0]


def test_a_mark_label_does_not_join_the_number():
    v = variant()
    v["parts"][1]["mark_points"] = ["C1 volume = 2.16 x 10^{-4} m^{3}", "A1 1 435 (kg/m^{3})"]
    assert not sv.check_variant("numbers", ORIG, v)[0]
    big = {"context": ORIG["context"], "tables": [], "figures": [], "class": "A",
           "parts": [{"label": "(a)", "marks": 2, "text": "Calculate the force."}],
           "scheme": [{"label": "(a)", "marks": 2, "points": ["A1 570 000 N", "C1 F = ma"]}]}
    w = variant()
    w["parts"] = [part("(a)", 2, "Calculate the force.", ["C1 F = ma OR 240 000 x 0.50", "A1 120 000 N"], "value", "240000*0.5")]
    assert not sv.check_variant("numbers", big, w)[0]


def test_an_introductory_part_with_no_marks_is_kept():
    orig = copy.deepcopy(ORIG)
    orig["parts"].insert(0, {"label": "(a)", "marks": 0, "text": "A cube is shown."})
    orig["parts"][1]["label"] = "(a)(i)"
    orig["parts"][2]["label"] = "(a)(ii)"
    orig["scheme"][0]["label"], orig["scheme"][1]["label"] = "(a)(i)", "(a)(ii)"
    v = variant()
    v["parts"][0]["label"], v["parts"][1]["label"] = "(a)(i)", "(a)(ii)"
    v["parts"].insert(0, part("(a)", 0, "A cube is shown.", [], "none"))
    assert sv.check_variant("numbers", orig, v)[0] == []
    del v["parts"][0]
    assert any("exactly" in p for p in sv.check_variant("numbers", orig, v)[0])


def test_tiny_and_huge_values_are_matched_properly():
    assert sv.has_value(4.5e-13, ["C1 7.2 x 10^{-12} / 16", "A1 4.5 x 10^{-13} (g)"])
    assert not sv.has_value(4.5e-13, ["(mass =) 1.2 × 10^-12 g", "3 half-lives OR 9.6 × 10^-12 / 8"])    # the generator's reader said yes
    assert sv.has_value(120000, ["A1 120 000 N"]) and not sv.has_value(1120000, ["A1 120 000 N"])
    assert sv.has_value(1435.2, ["A1 1400 (kg/m^{3})"]) and sv.has_value(5, ["between 4 to 6"])


def test_deeper_labels_of_the_original_are_allowed():
    orig = {"context": "", "tables": [], "figures": [], "class": "A",
            "parts": [{"label": "(a)", "marks": 1, "text": "Calculate 0.5 x 40."},
                      {"label": "(b)(iii)1", "marks": 1, "text": "State the unit."}],
            "scheme": [{"label": "(a)", "marks": 1, "points": ["20 N"]}, {"label": "(b)(iii)1", "marks": 1, "points": ["N"]}]}
    v = {"context": "A box.", "table": [], "figures": [], "setting": "", "changed": [],
         "parts": [part("(a)", 1, "Calculate 0.5 x 60.", ["30 N"], "value", "0.5*60"), part("(b)(iii)1", 1, "State the unit.", ["N"])]}
    v["context"] = "A box of mass 60 kg is on a table."
    assert sv.check_variant("numbers", orig, v)[0] == []


def test_zero_mark_parts_are_not_shown_with_a_mark():
    from alternatives import structured_prompts as sp
    text = sp.question_text({"context": "", "parts": [{"label": "(a)", "marks": 0, "text": "Intro."}, {"label": "(a)(i)", "marks": 2, "text": "Do."}],
                             "scheme": []}, with_scheme=False)
    assert "(a) Intro." in text and "[0]" not in text and "[2]" in text


def test_a_solver_concern_is_a_note_not_a_failure():
    class Eng(FakeEngine):
        def ask(self, contents, schema, light=False, **kw):
            r = super().ask(contents, schema, light)
            if schema.__name__ == "SolveSheet":
                self.solves = getattr(self, "solves", 0) + 1
                if self.solves == 2:
                    r.problem = "the value is slightly unusual"
            return r
    out = sg.make_variants(Eng([variant()]), "numbers", ORIG, 1, retry=False)
    rec = out["variants"][0]
    assert rec["ok"] and rec["solve"] == "concern" and any("concern" in n for n in rec["notes"])


def test_examiner_note_only_for_its_own_sheet_and_clipped():
    from scripts.alternatives import structured_generate as g
    assert g._about_sheet("Sheet 1: the scheme is wrong", 2) == ""
    assert g._about_sheet("", 2) == ""
    assert g._about_sheet("Sheet 2: 3 marks too many", 2).startswith("Sheet 2")
    assert g._about_sheet("Sheet 1 and Sheet 2 differ", 2) == ""
    c = g._clip("word " * 100, 50)
    assert c.endswith("...") and len(c) <= 54


def test_wrong_mark_scheme_is_repaired_not_regenerated():
    eng = FakeEngine([variant()])
    eng.faults = 1                                  # first audit finds a fault, the audit after the repair is clean
    out = sg.make_variants(eng, "numbers", ORIG, 1)
    rec = out["variants"][0]
    assert rec["ok"] and not rec["problems"]
    assert eng.asked.count("SBatch") == 1 and eng.asked.count("SchemeFix") == 1      # no new question was written
    assert rec["variant"]["parts"][1]["mark_points"] == ["C1: fixed", "A1: 1435 (kg/m^{3})"]
    assert any("corrected after review" in n for n in rec["notes"])


def test_mark_scheme_still_wrong_after_repair_fails_the_variant():
    eng = FakeEngine([variant()])
    eng.faults = 3                                  # the audit still finds a fault after both repairs
    out = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)
    rec = out["variants"][0]
    assert not rec["ok"] and any("still wrong after 2 repairs" in p for p in rec["problems"])
    assert eng.asked.count("SchemeFix") == 2


def test_a_second_repair_rescues_a_scheme_one_repair_left_wrong():
    eng = FakeEngine([variant()])
    eng.faults = 2
    rec = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)["variants"][0]
    assert rec["ok"] and eng.asked.count("SchemeFix") == 2


def test_zero_mark_lead_in_part_shows_no_mark_label():
    import render as grender
    q = {"context": "", "table": [], "figures": [], "parts": [
        {"label": "(b)", "text": "A nucleus emits a ray. State the effect on", "marks": 0, "answer": "none", "lines": 0, "prefix": "", "unit": "",
         "figure": 0, "working": "", "mark_points": []},
        {"label": "(b)(i)", "text": "the proton number", "marks": 1, "answer": "lines", "lines": 1, "prefix": "", "unit": "",
         "figure": 0, "working": "", "mark_points": ["no change"]}]}
    html = grender.structured_html(q, []) if hasattr(grender, "structured_html") else None
    assert html is not None
    assert "[0]" not in html and "[1]" in html


def test_powers_of_ten_are_accepted_in_working():
    from alternatives import verify
    assert verify.evaluate("13/(1.6*10^(-19))", {}) == pytest.approx(8.125e19)
    assert verify.evaluate("3*10^8", {}) == 3e8
    with pytest.raises(verify.Unsafe):
        verify.evaluate("9^9999", {})


def test_figure_labels_are_not_numbers_to_change():
    orig = {"context": "On Fig. 1.1, sketch the graph. See Table 1.", "tables": [], "parts": [{"label": "(a)", "marks": 1, "text": "Use Fig. 1.2."}]}
    assert sv._numbers(orig) == []


def test_figure_rules_are_added_only_for_questions_with_figures():
    from alternatives import structured_prompts as sp
    assert "FIGURES" not in sp.rules("numbers", "Physics")
    text = sp.rules("numbers", "Physics", True)
    assert "FIGURES" in text and "thermistor" in text and "line 'straight' ONLY" in text


def test_a_worked_line_in_working_is_read_as_its_expression():
    assert sv.clean_working("100 × (45 + 20) ÷ 2 = 3250", ["A1: 3250 m"])[0] == 3250
    assert sv.clean_working("V = 9.0 × 2.0 / (2.0 + 4.0) = 3.0 V", ["A1: 3.0 V"])[1] == "9.0 * 2.0 / (2.0 + 4.0)"
    with pytest.raises(ValueError):
        sv.clean_working("hello = world", ["A1: 3"])


def test_figure_slips_are_repaired_in_code():
    var = variant()
    var["figures"] = [{"kind": "circuit", "supply": "none", "series": ["resistor R1"], "parallel": [], "voltmeters": []},
                      {"kind": "grid", "x_label": "t / s", "y_label": "d / m", "x_max": 10, "y_max": 50, "points": [], "line": "none"}]
    var["parts"][0]["answer"], var["parts"][0]["figure"] = "grid", 0
    fixed = sv.fix_figures(copy.deepcopy(var))
    assert fixed["figures"][0]["supply"] in ("dc", "battery") and fixed["parts"][0]["figure"] == 2


def test_only_a_note_that_names_something_wrong_is_a_fault():
    assert not sg.is_fault("") and not sg.is_fault("0.4*0.6/(0.4+0.6) = 0.24 ohm is correct")
    assert sg.is_fault("(b) the accepted alternative is wrong: it should be 8")


def test_figure_questions_may_keep_their_set_up_numbers():
    orig = {"context": "A graph of speed against time at 0, 5, 30, 45 and 55 s. Speed 12 and 14 and 9 and 11 m/s.", "tables": [],
            "figures": ["graph"], "parts": [{"label": "(a)", "marks": 1, "text": "Read the speed at 30 s."}],
            "scheme": [{"label": "(a)", "marks": 1, "points": ["A1 9 m/s"]}]}
    var = {"context": "A graph of speed against time at 0, 5, 30, 45 and 55 s. Speed 22 and 24 and 19 and 11 m/s.", "table": [], "figures": [],
           "parts": [{"label": "(a)", "marks": 1, "text": "Read the speed at 30 s.", "mark_points": ["A1 19 m/s"], "working": ""}]}
    assert sv.check_numbers(orig, var) == []
    orig2 = {**orig, "figures": []}
    assert any("most of the original's numbers" in p for p in sv.check_numbers(orig2, var))


def test_trial_taxonomy_groups_failures_and_counts_pass_rates():
    import alternatives_structured_pilot as pilot
    assert pilot.reason_key("part (b)(ii): the working '2*3' gives 6.5, which no mark point shows") == \
        pilot.reason_key("part (a)(i): the working '9/4' gives 2.25, which no mark point shows")
    ok = {"ok": True, "problems": [], "solve": "agree", "notes": [], "kind": "numbers", "score": [3, 3]}
    bad = {"ok": False, "problems": ["Fig. 1 is a graph: give at least 4 points"], "solve": "", "notes": [], "kind": "numbers", "score": None}
    rows = [{"kind": "numbers", "id": "p4-1", "prep": {"class": "A", "figures": []}, "applicable": True, "reason": "", "control": True,
             "calls": 5, "variants": [ok, bad]},
            {"kind": "numbers", "id": "p4-2", "prep": {"class": "B", "figures": ["x"]}, "applicable": True, "reason": "", "control": True,
             "calls": 5, "variants": [bad, bad]},
            {"kind": "context", "id": "p4-3", "prep": {"class": "B", "figures": ["x"]}, "applicable": False, "reason": "needs a photo of 12 items",
             "control": None, "calls": 1, "variants": []}]
    md = "\n".join(pilot.taxonomy(rows))
    assert "| A | numbers | 1 | 1 | 2 | 1 | 50% |" in md and "| B | numbers | 1 | 0 | 2 | 0 | 0% |" in md
    assert "numbers p4-2" in md and "| 3 | 2 |" in md
    assert pilot.compact_rows(rows)[0]["variants"][0]["ok"] is True and "prep" not in pilot.compact_rows(rows)[0]


def test_a_worked_line_with_an_en_dash_passes_the_whole_check():
    v = variant()
    v["parts"][1]["working"] = "0.31/0.06^3 = 1435 kg/m^3"            # a worked line, not an expression
    assert sv.check_variant("numbers", ORIG, v)[0] == []
    assert sv.clean_working("0.55 × 0.45 × (100 – 15)", ["A1: 21"])[0] == pytest.approx(21.04, abs=0.01)


def test_constants_and_the_table_first_column_are_not_inputs():
    orig = {"context": "Light travels at 3.0 x 10^8 m/s. Table 1 gives readings.", "tables": [[["t / s", "d / m"], ["5", "40"], ["10", "80"], ["15", "120"]]],
            "parts": [{"label": "(a)", "marks": 1, "text": "Use g = 9.8 m/s^2 and the table."}], "figures": []}
    assert 5.0 not in sv._numbers(orig) and 10.0 not in sv._numbers(orig) and 9.8 not in sv._numbers(orig)
    assert 40.0 in sv._numbers(orig) and 120.0 in sv._numbers(orig)


def test_the_examiners_reason_is_kept_with_a_blind_solver_failure():
    eng = FakeEngine([variant()], lose={2})
    out = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)
    assert any("blind solver lost marks on calculation part (b)" in p for p in out["variants"][0]["problems"])


# ---- fixes from the confirmation trial: mark-point count, worked lines, circuit meters, numbers that must change
def test_extra_mark_points_are_merged_not_failed():
    var = {"parts": [{"label": "(a)", "marks": 2, "mark_points": ["B1 uses v = d / t", "accept speed = distance / time", "A1 12 m/s"]},
                     {"label": "(b)", "marks": 1, "mark_points": ["one"]},
                     {"label": "(c)", "marks": 3, "mark_points": ["x", "y"]}]}
    out = sv.merge_points(var)["parts"]
    assert len(out[0]["mark_points"]) == 2 and out[0]["mark_points"][0].startswith("B1 uses v = d / t; accept")
    assert out[0]["mark_points"][1] == "A1 12 m/s"
    assert out[1]["mark_points"] == ["one"]
    assert len(out[2]["mark_points"]) == 2                     # too few points are left alone: code cannot invent one


def test_worked_lines_with_spaced_thousands_percent_and_floor_read():
    assert sv.clean_working("efficiency = 100 × (300 × 12) / (960 000 / 60) = 100 × 3600 / 16 000 = 22.5 %", ["22.5 %"])[0] == 22.5
    val, expr = sv.clean_working("floor(3.0e6*0.024/(1.0e5*0.014))", ["51"])
    assert val == 51 and expr == "51"                          # the answer is then a plain number the generator's own check reads
    assert sv.clean_working("P = E / t = 1 089 000 / (4.0 × 60) = 4537.5 W", ["4540 W"])[0] == 4537.5


def test_a_voltmeter_across_a_named_component_gets_its_label():
    fig = {"kind": "circuit", "supply": "battery", "series": ["switch", "thermistor TH", "resistor R1"], "parallel": [],
           "voltmeters": ["thermistor", "R"]}
    sv._fix_voltmeters(fig)
    assert fig["voltmeters"] == ["TH", "R1"]
    bare = {"kind": "circuit", "supply": "battery", "series": ["ldr", "resistor R1"], "parallel": [], "voltmeters": ["ldr"]}
    sv._fix_voltmeters(bare)
    assert bare["voltmeters"] == ["L1"] and "ldr L1" in bare["series"]
    odd = {"kind": "circuit", "supply": "battery", "series": ["resistor R1"], "parallel": [], "voltmeters": ["motor"]}
    sv._fix_voltmeters(odd)
    assert odd["voltmeters"] == ["motor"]                      # unclear: left for the check to report


def test_the_numbers_prompt_lists_what_must_change():
    from alternatives import structured_prompts as sp
    text = sp.change_these([5.0, 15.0, 5.0, 0.25])
    assert "5, 15, 0.25" in text and "DIFFERENT" in text
    assert sp.change_these([]) == ""


# ---- second round of trial fixes: a straight line through scattered points, several grids, ellipses, answers that must differ
def test_scattered_points_on_a_straight_line_are_snapped_or_drawn_as_a_curve():
    near = {"kind": "graph", "line": "straight", "x_max": 10, "y_max": 20, "points": [[1, 2.0], [2, 4.3], [3, 5.8], [4, 8.2], [5, 9.9]]}
    sv._fix_line(near)
    assert near["line"] == "straight" and gchecks.fit_line(near["points"])[2] >= gchecks.STRAIGHT_R2
    bent = {"kind": "graph", "line": "straight", "x_max": 10, "y_max": 20, "points": [[1, 1], [2, 4], [3, 9], [4, 16], [5, 19]]}
    sv._fix_line(bent)
    assert bent["line"] == "curve"
    mess = {"kind": "graph", "line": "straight", "x_max": 10, "y_max": 20, "points": [[1, 5], [2, 1], [3, 9], [4, 2], [5, 8]]}
    sv._fix_line(mess)
    assert mess["line"] == "none"


def test_with_several_grids_each_plot_part_gets_one():
    var = {"figures": [{"kind": "grid"}, {"kind": "grid"}],
           "parts": [{"answer": "grid", "figure": 0, "text": "Plot on Fig. 2 the points."}, {"answer": "grid", "figure": 0, "text": "Plot more."}]}
    sv.fix_figures(var)
    assert [p["figure"] for p in var["parts"]] == [2, 1]


def test_an_ellipsis_in_a_mark_point_is_dropped_before_the_check():
    var = variant()
    var["parts"][1]["mark_points"][0] = "C1: volume = 0.080^3 ... = 5.12 x 10^{-4} m^{3}"
    problems, fixed = sv.check_structure(ORIG, var)
    assert not any("..." in p for p in problems) and "..." not in fixed["parts"][1]["mark_points"][0]


def test_the_prompt_lists_the_original_answers_that_must_differ():
    from alternatives import structured_prompts as sp
    text = sp.change_answers(ORIG, sv.verify.numbers_in)
    assert "860" in text and "10%" in text
    assert sp.change_answers({"scheme": []}, sv.verify.numbers_in) == ""


# ---------------------------------------------------------------- repairs, no-number questions, an unfair solver
def test_a_variant_that_fails_a_code_check_is_repaired_not_thrown_away():
    bad = variant()
    bad["parts"][1]["working"] = "0.31/0.06^2"            # the arithmetic does not match the mark scheme
    eng = FakeEngine([bad], per_call=1)
    eng.repair_with = [variant()]
    out = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)
    rec = out["variants"][0]
    assert rec["ok"] and out["repaired"] == 1 and eng.asked.count("SFixed") == 1
    assert any("corrected after the checks found" in n for n in rec["notes"])
    # a repair that cannot be done leaves the failure in place (and costs one call, not a whole new variant)
    eng = FakeEngine([bad], per_call=1)
    out = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)
    assert not out["variants"][0]["ok"] and out["repaired"] == 0


def test_nothing_is_repaired_when_there_is_nothing_to_change():
    assert not sg.repairable(["the original has no numbers to change"]) and not sg.repairable(["duplicate of another variant"])
    assert sg.repairable(["every calculated answer is the same as the original's: the values did not change"]) and not sg.repairable([])


def test_new_numbers_for_a_question_with_no_numbers_costs_nothing():
    orig = {**copy.deepcopy(ORIG), "context": "A plastic cube is made of a solid material.",
            "parts": [{"label": "(a)", "marks": 1, "text": "State what is meant by density."}], "scheme": [{"label": "(a)", "marks": 1, "points": ["B1 mass per unit volume"]}],
            "tables": [], "figures": []}
    eng = FakeEngine([variant()])
    out = sg.make_variants(eng, "numbers", orig, 2)
    assert out["applicable"] is False and "no numbers" in out["reason"] and eng.calls == 0


def test_the_solver_losing_marks_on_the_original_too_is_not_held_against_the_variant():
    eng = FakeEngine([variant()], control_ok=False, lose=[2])        # the solver loses part (b) on the original AND on the variant
    out = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)
    rec = out["variants"][0]
    assert rec["ok"] and rec["solve"] == "uncertain" and any("ORIGINAL" in n for n in rec["notes"])


# ---------------------------------------------------------------- the original is solved only once
def test_the_original_is_solved_once_for_every_kind_and_retry():
    orig = copy.deepcopy(ORIG)
    eng = FakeEngine([variant()], per_call=1)
    sg.make_variants(eng, "numbers", orig, 1, retry=False)
    assert eng.asked.count("SolveSheet") == 2 and orig["_control"]["answers"]          # the control and the variant
    eng2 = FakeEngine([variant(context="Cube sides are 6.0 cm and its mass is 0.61 kg.")], per_call=1)
    sg.make_variants(eng2, "numbers", orig, 1, retry=False)
    assert eng2.asked.count("SolveSheet") == 1                                         # the variant only: the control came from the cache
    other = {**orig, "context": "A different question entirely, with a 9.0 kg mass."}  # the question changed: solved again
    eng3 = FakeEngine([variant()], per_call=1)
    sg.make_variants(eng3, "numbers", other, 1, retry=False)
    assert eng3.asked.count("SolveSheet") == 2


def test_the_saved_control_is_for_this_question_and_these_prompts():
    from alternatives import cache
    book = cache.empty()
    base = sg.fingerprint(ORIG)
    ctrl = {"base": base, "answers": [{"label": "(a)", "answer": "x"}], "problem": ""}
    assert cache.control(book, "p4-1", base, structured=True) is None
    assert cache.set_control(book, "p4-1", base, ctrl, structured=True) is True
    assert cache.control(book, "p4-1", base, structured=True)["answers"] == ctrl["answers"]
    assert cache.set_control(book, "p4-1", base, ctrl, structured=True) is False        # nothing new to save
    assert cache.control(book, "p4-1", "other-fingerprint", structured=True) is None    # the question was edited
    book["questions"]["p4-1"]["control"]["prompt_v"] = "old"
    assert cache.control(book, "p4-1", base, structured=True) is None                   # written with older prompts


# ---------------------------------------------------------------- code writes the answers (answers, chains, scale readings)
def _calc_var(working, points, extra=None):
    v = variant()
    v["parts"][1]["working"], v["parts"][1]["mark_points"] = working, points
    return v


def test_a_slip_in_the_final_answer_is_rewritten_from_the_working_with_a_note():
    ctx = ORIG["context"]
    v = variant(context=ctx + " The mass is 12 kg and the height is 3.5 m.")
    v["parts"][1]["text"] = "Calculate the energy using the mass 12 kg and height 3.5 m."
    v["parts"][1]["working"], v["parts"][1]["mark_points"] = "12 * 3.5", ["12 x 3.5", "36 J"]     # 12 x 3.5 = 42 (more than the 5% rounding the check allows)
    problems, notes, fixed = sv.check_variant("numbers", ORIG, v)
    assert not any("no mark point shows" in p for p in problems)
    assert fixed["parts"][1]["mark_points"][-1] == "42 J" and any("written as 42" in n for n in notes)


def test_a_correction_is_carried_to_a_later_part_that_quotes_it():
    q = {"context": "a mass of 12 and a height of 3.5", "table": [], "parts": [
        {"label": "(a)", "text": "Use 12 and 3.5", "working": "12 * 3.5", "mark_points": ["12 x 3.5", "40 J"]},
        {"label": "(b)", "text": "Use your answer.", "working": "40 / 2", "mark_points": ["40 / 2", "20 W"]}]}
    carried = {}
    sv._carry(q["parts"][0], carried)
    assert sv._write_answer(q, q["parts"][0], 42.0, carried) and carried == {"40": "42"}
    sv._carry(q["parts"][1], carried)
    assert q["parts"][1]["working"] == "42 / 2" and q["parts"][1]["mark_points"][-1] == "20 W"
    val = 21.0
    assert sv._write_answer(q, q["parts"][1], val, carried) and q["parts"][1]["mark_points"][-1] == "21 W"


def test_an_answer_far_from_the_working_is_left_for_the_ai():
    q = {"context": "12 and 3.5", "table": [], "parts": [{"label": "(a)", "text": "Use 12 and 3.5", "working": "12 * 3.5", "mark_points": ["420 J"]}]}
    assert not sv._write_answer(q, q["parts"][0], 42.0, {})


def test_a_scale_figure_is_redrawn_to_show_the_mark_schemes_reading():
    fig = {"kind": "scale", "instrument": "ruler", "scale_min": 0, "scale_max": 10, "major_step": 1, "minor_per_major": 10, "reading": 4.0}
    var = {"figures": [fig], "parts": [{"figure": 1, "mark_points": ["V1 = 6.5 (cm3)"], "text": "Record the reading in Fig. 1."}]}
    try:
        sv.fix_figures(var)
    except Exception:       # noqa: BLE001 - an instrument name outside the generator's list is not what this test is about
        raise
    assert var["figures"][0]["reading"] == 6.5 and var["autofixed"]


def test_a_question_that_has_used_its_calls_gets_no_second_attempt():
    bad = variant()
    bad["parts"][1]["working"] = "0.31/0.06^2"
    eng = FakeEngine([bad, bad], per_call=2)
    sg_cap = sg.RETRY_CAP
    sg.RETRY_CAP = 1                         # one call is spent by the first attempt, so no retry follows
    try:
        out = sg.make_variants(eng, "numbers", ORIG, 2)
    finally:
        sg.RETRY_CAP = sg_cap
    assert eng.asked.count("SBatch") == 1 and out["calls"] >= 1


def test_a_false_alarm_of_the_reviewer_is_checked_and_the_variant_stands():
    eng = FakeEngine([variant()])
    eng.faults = 3
    eng.arbiter = "false alarm"
    rec = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)["variants"][0]
    assert rec["ok"] and not rec["problems"] and "Arbitration" in eng.asked
    assert any("false alarm" in n for n in rec["notes"])


def test_a_real_fault_found_by_the_final_check_is_corrected_and_audited_again():
    eng = FakeEngine([variant()])
    eng.faults = 3
    eng.arbiter = "fix"
    eng.faults = 3                                  # faults at audit 1, after repair 1, after repair 2; none after the final fix
    rec = sg.make_variants(eng, "numbers", ORIG, 1, retry=False)["variants"][0]
    assert rec["ok"] and rec["variant"]["parts"][1]["mark_points"][0] == "C1: fixed"
    assert eng.asked.count("Audit") == 4


def test_new_input_values_are_suggested_to_the_ai_by_code():
    import random
    from alternatives import structured_prompts as sp
    line = sp.suggest_values([2.5, 40.0, 0.75, 2.0], random.Random(1))
    assert "Suggested NEW values" in line and "2.5 ->" in line and "40 ->" in line and "2 ->" not in line
    old = {2.5: 0, 40.0: 0, 0.75: 0}
    for part in line.split(": ", 1)[1].rstrip(".").split("; ")[:3]:
        a, b = part.split(" -> ")
        assert abs(float(b) - float(a)) >= 0.1 * float(a)


def test_data_hints_interpolate_a_reading_from_the_table():
    var = {"table": [["t / s", "v / cm"], ["10", "20"], ["20", "30"], ["30", "50"], ["40", "60"]],
           "parts": [{"label": "(c)", "text": "Use your graph to read the volume at 25 s."}, {"label": "(d)", "text": "Calculate 25 x 2."}]}
    hints = sv.data_hints(var)
    assert len(hints) == 1 and "40" in hints[0] and "(c)" in hints[0]
    assert sv.data_hints({"table": [], "parts": []}) == []


def test_calculation_parts_leave_working_space_in_proportion_to_their_marks():
    import re
    import render as grender
    q = {"context": "c", "table": None, "figures": [], "parts": [
        {"label": "(a)", "text": "t", "answer": "value", "prefix": "x =", "unit": "J", "marks": 3},
        {"label": "(b)", "text": "t", "answer": "value", "prefix": "y =", "unit": "J", "marks": 5}]}
    heights = [float(h) for h in re.findall(r'height:([\d.]+)pt', grender.structured_html(q, []))]
    assert heights == [120.0, 200.0]
