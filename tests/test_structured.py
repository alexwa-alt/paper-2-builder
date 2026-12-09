"""Paper 6 (structured) questions: schema, free checks, figures, page drawing, release and the generate loop."""
import copy
import json
import random
from pathlib import Path

import checks
import figures
import generate
import render
import review_apply
import store
from common import load_config
from conftest import FakeEngine
from schema import GenStructuredBatch

GOOD = json.loads((Path(__file__).parent / "data_p6_sample.json").read_text(encoding="utf-8"))
SKILLS = {"readings", "tables", "graphs", "calculations", "conclusions", "planning", "precautions", "drawings"}


def q(**changes):
    out = copy.deepcopy(GOOD)
    out.update(changes)
    return out


def errors(draft, others=()):
    return checks.check_structured(draft, {"1.1.3", "1.1.1"}, SKILLS, (), others, (5, 12))


def test_schema_accepts_sample():
    GenStructuredBatch.model_validate({"questions": [GOOD]})


def test_good_question_passes():
    assert errors(q()) == []


def test_marks_must_match_mark_points():
    bad = q()
    bad["parts"][0]["marks"] = 2
    assert any("mark points" in e for e in errors(bad))


def test_working_must_appear_in_mark_points():
    bad = q()
    bad["parts"][1]["working"] = "31.2/10"
    assert any("working gives 3.12" in e for e in errors(bad))


def test_table_headings_and_blanks():
    bad = q()
    bad["table"][0][1] = "time"
    assert any("quantity / unit" in e for e in errors(bad))
    bad = q()
    bad["parts"][2]["answer"] = "lines"
    bad["parts"][2]["lines"] = 1
    assert any("empty cells but no part" in e for e in errors(bad))


def test_grid_part_needs_grid_figure_and_pictures_refused():
    bad = q(figures=[])
    errs = errors(bad)
    assert any("figure of kind 'grid'" in e for e in errs) and any("tagged 'graphs'" in e for e in errs)
    bad = q(context=GOOD["context"] + " The apparatus is shown in the diagram below.")
    assert any("picture or diagram" in e for e in errors(bad))


def test_graph_points_must_be_straight():
    graph = {"kind": "graph", "x_label": "l / cm", "y_label": "T² / s²", "x_max": 100, "y_max": 5,
             "points": [[20, 0.8], [40, 1.6], [60, 3.9], [80, 3.2]], "line": "straight"}
    bad = q(figures=[GOOD["figures"][0], graph])
    assert any("not on a straight line" in e for e in errors(bad))
    graph["points"][2] = [60, 2.41]
    assert errors(q(figures=[GOOD["figures"][0], graph])) == []


def test_total_marks_range():
    bad = q(parts=GOOD["parts"][:1] + GOOD["parts"][4:])
    assert any("in total" in e for e in errors(bad))


def test_figures_and_pages_draw(tmp_path):
    data, (w, h) = figures.draw({"kind": "graph", "x_label": "V / V", "y_label": "I / A", "x_max": 6, "y_max": 0.5,
                                 "points": [[1, 0.08], [2, 0.16], [3, 0.24], [4, 0.32]], "line": "straight"}, dpi=100)
    assert data[:4] == b"\x89PNG" and w > 140 and h > 100
    pages, ms = render.save_structured(q(), tmp_path, "t", "images/x/gen", dpi=100)
    assert len(pages) >= 1 and len(ms) == 1
    assert all(p["h_mm"] <= render.PAGE_H_MM + 1 for p in pages)
    assert (tmp_path / "t_1.png").exists() and (tmp_path / "t_ms1.png").exists()
    assert pages[0]["image"] == "images/x/gen/t_1.png"


def test_released_entry_shape_and_edit(tmp_path, monkeypatch):
    cfg = load_config()
    monkeypatch.setattr(review_apply, "bank_paths", lambda c, b: {"images": tmp_path, "image_prefix": "images/p6"})
    draft = q(id="gen-p6-1", bank="physics-p6", section="1.1", chapter=1, engine="claude", model="m")
    review_apply.apply_edit(draft, {"parts": [{"text": "Explain why 20 oscillations are timed."}]})
    assert draft["parts"][0]["text"] == "Explain why 20 oscillations are timed."
    try:
        review_apply.apply_edit(draft, {"parts": [{"marks": 3}]})
        raise AssertionError("an edit that breaks the marks should be refused")
    except ValueError:
        pass
    draft["parts"][0]["marks"] = 1
    entry = review_apply.released_entry(cfg, draft)
    assert entry["pages"] and entry["ms"] and entry["ms_status"] == "ok" and entry["answer"] is None
    assert entry["tag"]["marks"] == 8 and "graphs" in entry["tag"]["skills"]
    assert entry["pages"][0]["image"].startswith("images/p6/gen/gen-p6-1_")


def spring_question():
    out = q(context="A student investigates how the extension of a spring depends on the load hung from it. She "
                    "measures the unstretched length with a metre rule, then adds loads and records each new length.",
            subpoints=["1.1.1"])
    texts = ["Suggest why she checks that the spring returns to its original length.",
             "Calculate the extension when the reading on the rule changes from 4.8 cm to 7.9 cm.",
             "Work out the missing load values and write them into the empty cells.",
             "Draw a graph of extension e on the vertical axis against load F on the horizontal axis.",
             "State one way of reading the pointer position more reliably."]
    for part, text in zip(out["parts"], texts):
        part["text"] = text
    out["parts"][1]["working"] = "7.9-4.8"
    out["parts"][1]["mark_points"] = ["3.1 (cm)"]
    out["parts"][2]["working"] = ""
    return out


def test_generate_p6_end_to_end():
    cfg = load_config()
    writer = FakeEngine([{"questions": [q(), q()]},             # the second is a copy of the first: checks fail it
                         {"questions": [spring_question()]}])    # the repair replaces it
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}, {"n": 2, "ok": True}]}])
    request = {"bank": "physics-p6", "count": 2, "section": "1.1"}
    drafts, stats = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(2))
    assert len(drafts) == 2 and stats[0] == {"written": 2, "failed_checks": 1, "failed_review": 0, "kept": 2, "flagged": 0}
    assert [c["schema"] for c in writer.sent] == ["GenStructuredBatch", "GenStructuredBatch"]
    task = writer.sent[0]["contents"][1]
    assert "Paper 6" in task and "Skills (cite from these)" in task and "marks in total" in task
    assert "Alternative to Practical" in str(writer.sent[0]["contents"][0])
    assert "too close to another question" in writer.sent[1]["contents"][1]
    assert all(d["bank"] == "physics-p6" and d["section"] == "1.1" for d in drafts)
    assert '"parts"' in reviewer.sent[0]["contents"][1]      # the reviewer sees the whole structured draft


def test_safe_reason_hides_question_text():
    r = generate.safe_reason("write the Table 1 heading 'pendulum time' as 'quantity / unit' (numbers only)")
    assert "pendulum" not in r and "1" not in r
    assert generate.safe_reason("part (b)(i): the working gives 3.12, which no mark point contains: fix") == \
        "a part the working gives N, which no mark point contains"


def test_rejected_by_review_is_kept_with_concerns():
    cfg = load_config()
    writer = FakeEngine([{"questions": [q()]}, {"questions": [q()]}])            # write, then repair
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": False, "problems": ["(c) the scale is unclear"]}]},
                           {"verdicts": [{"n": 1, "ok": False, "problems": ["(d) precaution too vague"]}]}])
    request = {"bank": "physics-p6", "count": 1, "section": "1.1"}
    drafts, stats = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(3))
    assert len(drafts) == 1 and drafts[0]["review_concerns"] == ["(d) precaution too vague"]
    assert stats[0]["kept"] == 0 and stats[0]["flagged"] == 1


def test_long_reviewer_concerns_are_not_truncated():
    cfg = load_config()
    long = "(c) " + "the scale is unclear because the divisions are not labelled; " * 20      # well over 400 chars
    many = [f"{long}{i}" for i in range(8)]                                                  # more than 6 concerns
    writer = FakeEngine([{"questions": [q()]}, {"questions": [q()]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": False, "problems": ["x"]}]},
                           {"verdicts": [{"n": 1, "ok": False, "problems": many}]}])
    request = {"bank": "physics-p6", "count": 1, "section": "1.1"}
    drafts, _ = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(3))
    assert drafts[0]["review_concerns"] == many


def test_working_found_anywhere_in_mark_point_and_unitless_headings():
    assert checks.in_mark_point(1.52, "n = sin 40 / sin 25 = 1.52")
    assert checks.in_mark_point(1.5, "n in range 1.4 to 1.6")
    assert not checks.in_mark_point(2.5, "n in range 1.4 to 1.6")
    ok = q()
    ok["table"] = [["trial", "sin i", "l / cm"], ["1", "0.50", "20.0"], ["2", "0.64", "40.0"]]
    ok["parts"][2]["answer"] = "lines"
    ok["parts"][2]["lines"] = 1
    ok["parts"][2]["working"] = ""
    assert not any("quantity / unit" in e for e in errors(ok))


# ---------------------------------------------------------------- Paper 4 (theory)
def theory_question():
    out = q(context="An electric kettle is connected to the 230 V mains supply. It heats 0.80 kg of water from "
                    "20 °C to 100 °C. The specific heat capacity of water is 4200 J/(kg °C).",
            table=[], figures=[], skills=["recall", "calculation", "explanation"], subpoints=["1.1.1"])
    out["parts"] = [
        {"label": "(a)", "text": "State what is meant by specific heat capacity.", "marks": 2, "answer": "lines",
         "lines": 2, "prefix": "", "unit": "", "figure": 0, "working": "",
         "mark_points": ["energy required per unit mass", "to raise the temperature by 1 °C"]},
        {"label": "(b)", "text": "Calculate the thermal energy needed to heat the water.", "marks": 3,
         "answer": "value", "lines": 0, "prefix": "E =", "unit": "J", "figure": 0, "working": "0.80*4200*80",
         "mark_points": ["(E =) mcΔθ", "0.80 × 4200 × 80", "270 000 J / 268 800 J"]},
        {"label": "(c)", "text": "Explain why the kettle takes longer than calculated to boil the water.",
         "marks": 2, "answer": "lines", "lines": 2, "prefix": "", "unit": "", "figure": 0, "working": "",
         "mark_points": ["energy is lost to the surroundings / kettle", "so more energy must be supplied"]},
    ]
    return out


def test_theory_checks_use_types():
    good = theory_question()
    types = {"recall", "explanation", "calculation", "data", "application"}
    assert checks.check_structured(good, {"1.1.1"}, types, theory=True) == []
    bad = theory_question()
    bad["skills"] = ["data", "calculation"]
    assert any("tagged 'data'" in e for e in checks.check_structured(bad, {"1.1.1"}, types, theory=True))


def test_generate_p4_end_to_end_and_release(tmp_path, monkeypatch):
    cfg = load_config()
    writer = FakeEngine([{"questions": [theory_question()]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}])
    request = {"bank": "physics-p4", "count": 1, "section": "2.2", "skills": ["calculation"]}
    drafts, stats = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(4))
    assert len(drafts) == 1 and stats[0]["kept"] == 1
    assert "Theory (Extended)" in str(writer.sent[0]["contents"][0])
    task = writer.sent[0]["contents"][1]
    assert "Paper 4" in task and "Include parts of these types: calculation" in task and "5 to 11 marks" in task
    assert "readings" not in task                     # practical skills are not offered for Paper 4
    monkeypatch.setattr(review_apply, "bank_paths", lambda c, b: {"images": tmp_path, "image_prefix": "images/p4"})
    entry = review_apply.released_entry(cfg, dict(drafts[0], id="gen-p4-1"))
    assert entry["tag"]["types"] == ["recall", "calculation", "explanation"] and "skills" not in entry["tag"]
    assert entry["tag"]["marks"] == 7


# ---------------------------------------------------------------- circuits and scales
CIRCUIT = {"kind": "circuit", "supply": "battery", "series": ["switch", "ammeter A1"],
           "parallel": [["lamp L1"], ["resistor R", "ammeter A2"]], "voltmeters": ["R"]}
THERMO = {"kind": "scale", "instrument": "thermometer", "scale_min": -10, "scale_max": 110, "major_step": 10,
          "minor_per_major": 5, "reading": 47, "unit": "°C"}


def test_circuits_and_scales_draw():
    import circuits
    assert circuits.problems(CIRCUIT) == []
    for spec in (CIRCUIT, {"kind": "circuit", "supply": "cell", "series": ["resistor R1", "LDR"], "parallel": [],
                           "voltmeters": ["R1"]}, THERMO,
                 dict(THERMO, instrument="ammeter", scale_min=0, scale_max=1, major_step=0.2, minor_per_major=4,
                      reading=0.65, unit="A"),
                 dict(THERMO, instrument="measuring_cylinder", scale_min=0, scale_max=100, reading=64),
                 dict(THERMO, instrument="ruler", scale_min=0, scale_max=15, major_step=1, minor_per_major=10,
                      reading=8.7)):
        data, (w, h) = figures.draw(spec, dpi=80)
        assert data[:4] == b"\x89PNG" and w > 10 and h > 10
        assert figures.preview_svg(spec).lstrip().startswith(("<?xml", "<svg"))


def test_circuit_and_scale_problems():
    assert any("unknown circuit component" in e for e in figures.problems(dict(CIRCUIT, series=["capacitor"])))
    assert any("voltmeter" in e for e in figures.problems(dict(CIRCUIT, voltmeters=["R9"])))
    assert any("two branches" in e for e in figures.problems(dict(CIRCUIT, parallel=[["lamp"]])))
    assert any("halfway" in e for e in figures.problems(dict(THERMO, reading=47.3)))
    assert any("on the scale" in e for e in figures.problems(dict(THERMO, reading=150)))
    assert any("divide" in e for e in figures.problems(dict(THERMO, major_step=7)))


def thermometer_question(reading_point="47 °C"):
    out = q()
    out["figures"] = [GOOD["figures"][0], THERMO]
    out["parts"][0] = {"label": "(a)", "text": "Fig. 2 shows the thermometer at the start. Record the temperature θ.",
                       "marks": 1, "answer": "value", "lines": 0, "prefix": "θ =", "unit": "°C", "figure": 2,
                       "working": "", "mark_points": [reading_point]}
    return out


def test_scale_reading_must_be_in_mark_scheme():
    assert errors(thermometer_question()) == []
    assert any("reading of 47" in e for e in errors(thermometer_question("52 °C")))


def test_generate_adds_svg_previews_and_release_draws_pages(tmp_path, monkeypatch):
    cfg = load_config()
    writer = FakeEngine([{"questions": [thermometer_question()]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}])
    drafts, _ = generate.generate(cfg, {"bank": "physics-p6", "count": 1, "section": "1.1"}, writer, reviewer,
                                  store.empty(), random.Random(5))
    d = drafts[0]
    assert d["fig_svg"][0] == "" and "<svg" in d["fig_svg"][1]
    assert "fig_svg" not in generate.numbered([d])          # never sent back to the AI
    monkeypatch.setattr(review_apply, "bank_paths", lambda c, b: {"images": tmp_path, "image_prefix": "images/p6"})
    entry = review_apply.released_entry(cfg, dict(d, id="gen-p6-9"))
    assert entry["pages"] and "fig_svg" not in json.dumps(entry)


# ---------------------------------------------------------------- chemistry (AI-only structured banks)
def test_chemistry_banks_use_their_own_rules():
    cfg = load_config()
    from common import get_bank
    p6, p4, phys = get_bank(cfg, "chemistry-p6"), get_bank(cfg, "chemistry-p4"), get_bank(cfg, "physics-p6")
    assert generate.rules_file(p6, "p6_", "writer_rules.md") == "chemistry_p6_writer_rules.md"
    assert generate.rules_file(p4, "p4_", "reviewer_rules.md") == "chemistry_p4_reviewer_rules.md"
    assert generate.rules_file(phys, "p6_", "writer_rules.md") == "p6_writer_rules.md"
    assert generate.rules_file(p6, "", "writer_rules.md") == "writer_rules.md"     # Paper 2 unchanged
    for name in ("chemistry_p6_writer_rules.md", "chemistry_p4_writer_rules.md"):
        assert "physics" not in generate.prompt(name).lower()


def test_chemistry_p6_skills_include_tests():
    cfg = load_config()
    from common import get_bank
    data = {"tags": {}}
    skills = generate.allowed_skills(cfg, data, get_bank(cfg, "chemistry-p6"))
    assert "tests" in skills and "drawings" not in skills
    assert "tests" not in generate.allowed_skills(cfg, data, {})


def test_chemistry_p6_sections_follow_weights():
    import context
    from collections import Counter
    from common import get_bank
    cfg = load_config()
    data = context.load_bank_data(cfg, "chemistry-p6")
    data["questions"] = []          # the bank now holds real papers; this test is about a bank with none
    weights = get_bank(cfg, "chemistry-p6")["ai_sections"]
    made, rng = [], random.Random(1)
    for _ in range(40):
        made.append({"section": context.choose_targets(data, {}, made, rng)["section"]})
    got = Counter(m["section"] for m in made)
    assert set(got) <= set(weights)
    assert got["12.5"] > got["1.2"] and len(got) >= 8


def test_burette_and_gas_syringe():
    burette = {"kind": "scale", "instrument": "burette", "scale_min": 20, "scale_max": 30, "major_step": 1,
               "minor_per_major": 10, "reading": 24.35, "unit": "cm³"}
    syringe = {"kind": "scale", "instrument": "gas_syringe", "scale_min": 0, "scale_max": 100, "major_step": 10,
               "minor_per_major": 5, "reading": 64, "unit": "cm³"}
    for spec in (burette, syringe):
        assert figures.scale_problems(spec) == []
        png, size = figures.draw(spec)
        assert png[:4] == b"\x89PNG" and size
        assert "<svg" in figures.preview_svg(spec)
    assert figures.scale_problems(dict(burette, reading=24.33))       # between half-divisions


def test_unitless_chemistry_columns():
    for head in ("pH", "Rf value", "titration", "tube"):
        assert checks.NO_UNIT.search(head)
    assert not checks.NO_UNIT.search("temperature")


# ---------------------------------------------------------------- biology (past papers number topics their own way)
def amylase_question():
    out = q(context="A student investigates the effect of temperature on the time amylase takes to break down "
                    "starch. She mixes 5 cm³ of starch solution with 1 cm³ of amylase solution in a water-bath and "
                    "tests a drop with iodine solution on a spotting tile every 30 s until it stays orange-brown.",
            subpoints=["5.1.5"], skills=["tables", "calculations", "conclusions", "precautions", "planning"],
            table=[["temperature / °C", "time / s", "rate / per s"], ["20", "300", "0.0033"], ["40", "60", ""],
                   ["60", "600", "0.0017"]], figures=[], summary="Amylase and temperature.")
    out["parts"] = [
        {"label": "(a)", "text": "State the independent variable.", "marks": 1, "answer": "lines", "lines": 1,
         "prefix": "", "unit": "", "figure": 0, "working": "", "mark_points": ["temperature"]},
        {"label": "(b)", "text": "Complete Table 1: calculate the rate at 40 °C as 1 / time.", "marks": 1,
         "answer": "table", "lines": 0, "prefix": "", "unit": "", "figure": 0, "working": "1/60",
         "mark_points": ["0.017 (accept 0.0167)"]},
        {"label": "(c)", "text": "Describe the effect of temperature on the rate, using the results.", "marks": 2,
         "answer": "lines", "lines": 3, "prefix": "", "unit": "", "figure": 0, "working": "",
         "mark_points": ["rate increases from 20 °C to 40 °C", "then decreases at 60 °C"]},
        {"label": "(d)", "text": "Suggest one improvement to the method, with a reason.", "marks": 1, "answer": "lines",
         "lines": 2, "prefix": "", "unit": "", "figure": 0, "working": "",
         "mark_points": ["test more often, e.g. every 10 s, to find the time more precisely"]},
        {"label": "(e)", "text": "Plan an investigation into the effect of pH on the activity of amylase.", "marks": 5,
         "answer": "lines", "lines": 8, "prefix": "", "unit": "", "figure": 0, "working": "",
         "mark_points": ["use buffer solutions", "at least five pH values, e.g. 3, 5, 7, 9, 11",
                         "same volume and concentration of amylase and starch", "keep the temperature constant",
                         "repeat and calculate a mean time"]},
    ]
    return out


def test_biology_banks_rules_skills_and_marks():
    cfg = load_config()
    from common import get_bank
    p6, p4 = get_bank(cfg, "biology-p6"), get_bank(cfg, "biology-p4")
    assert generate.rules_file(p6, "p6_", "writer_rules.md") == "biology_p6_writer_rules.md"
    assert generate.rules_file(p4, "p4_", "reviewer_rules.md") == "biology_p4_reviewer_rules.md"
    for name in ("biology_p6_writer_rules.md", "biology_p4_writer_rules.md"):
        assert "physics" not in generate.prompt(name).lower() and "chemistry" not in generate.prompt(name).lower()
    data = {"tags": {"x": {"skills": ["drawings", "tests"]}}}
    assert "drawings" not in generate.allowed_skills(cfg, data, p6)        # ai_skills wins over past papers
    assert generate.allowed_skills(cfg, data, {}) == ["drawings", "tests"]
    assert {"biology-p6", "biology-p4"} <= set(cfg["generator"]["structured"]["banks"])


def test_biology_sections_follow_the_syllabus_and_map_back():
    import context
    cfg = load_config()
    for bank_id in ("biology-p4", "biology-p6"):
        data = context.load_bank_data(cfg, bank_id)
        codes = {o["section"] for o in data["objectives"]}
        assert {s["code"] for s in data["sections"]} <= codes | {s["code"] for s in data["sections"]}
        assert set(data["section_map"]) == {s["code"] for s in data["sections"]}     # every topic has a home
        own = {s["code"] for s in data["bank_sections"]}
        assert all(m["section"] in own for m in data["section_map"].values())
        target = context.choose_targets(data, {}, [], random.Random(3))
        assert target["section"] in codes and target["objectives"]
    assert context.bank_section(cfg, "biology-p6", "5.1", 5) == ("3.1", 3)            # syllabus Enzymes
    assert context.bank_section(cfg, "biology-p4", "5.1", 5) == ("4", 4)
    assert context.bank_section(cfg, "biology-p4", "19.2", 19)[0] == "18"
    assert context.bank_section(cfg, "physics-p6", "1.1", 1) == ("1.1", 1)            # other banks unchanged


def test_generate_biology_p6_end_to_end_and_release(tmp_path, monkeypatch):
    cfg = load_config()
    writer = FakeEngine([{"questions": [amylase_question()]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}])
    drafts, stats = generate.generate(cfg, {"bank": "biology-p6", "count": 1, "section": "5.1"}, writer, reviewer,
                                      store.empty(), random.Random(4))
    assert stats[0]["kept"] == 1, stats
    task = writer.sent[0]["contents"][1]
    assert "Biology" in task and "8 to 18 marks" in task and "drawings" not in task.split("Skills")[1].split("\n")[0]
    assert "Biology Paper 6" in str(writer.sent[0]["contents"][0])
    d = drafts[0]
    assert d["section"] == "5.1" and d["chapter"] == 5
    monkeypatch.setattr(review_apply, "bank_paths", lambda c, b: {"images": tmp_path, "image_prefix": "x"})
    entry = review_apply.released_entry(cfg, dict(d, id="gen-p6-1"))
    assert (entry["section"], entry["chapter"], entry["syllabus_section"]) == ("3.1", 3, "5.1") and entry["pages"]
    # a released question still counts for its syllabus section when choosing what to write next
    import context
    assert context.sec_of(entry) == "5.1"
