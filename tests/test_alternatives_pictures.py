"""Questions with a picture the code cannot redraw: kept as the original (no numbers on it) or put into words (numbers on it)."""
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from alternatives import pictures as pic  # noqa: E402
from alternatives import structured_generate as sg  # noqa: E402
from alternatives import structured_prompts as sp  # noqa: E402
from alternatives import structured_verify as sv  # noqa: E402

PIL = pytest.importorskip("PIL")
fig = lambda d: {"label": "Fig. 1", "description": d}
rec = lambda figs, parts=None: {"status": "done", "context": "c", "figures": figs, "tables": [],
                                "parts": parts or [{"label": "(a)", "marks": 1, "text": "Calculate the force."}],
                                "mark_scheme": [{"label": "(a)", "marks": 1, "points": ["B1 5 N"]}]}


def test_a_picture_without_numbers_is_kept_and_one_with_numbers_goes_into_words():
    keep = rec([fig("Drawing of a smoke detector with a radioactive source and metal plates.")])
    words = rec([fig("Diagram of a cliff. A vertical arrow labelled 15 m runs from the edge to the rocks.")])
    assert pic.mode(keep) == "keep" and pic.mode(words) == "words"
    assert sg.prepare(keep)["class"] == "K" and sg.prepare(words)["class"] == "W"
    assert sg.prepare(words)["mode"] == "words"


def test_pictures_to_measure_or_draw_on_are_left_alone():
    assert pic.mode(rec([fig("Photograph of a ruler beside a spring.")])) is None
    assert pic.mode(rec([fig("A lens with a ray arriving at it.")], [{"label": "(a)", "marks": 2, "text": "Draw the ray on Fig. 1."}])) == "keep"
    assert pic.mode(rec([fig("A block of 2.0 kg on a slope.")], [{"label": "(a)", "marks": 2, "text": "Draw an arrow on the diagram."}])) is None
    assert pic.mode(rec([fig("a"), fig("b"), fig("c"), fig("d"), fig("e")])) is None          # too many pictures (the limit is four)
    assert pic.mode(rec([fig("a"), fig("b"), fig("c")])) == "keep"


def test_the_ai_box_is_snapped_to_the_drawing_and_cached(tmp_path, monkeypatch):
    page = ROOT / "site" / "images" / "physics" / "p4" / "512_1.png"
    if not page.exists():
        pytest.skip("page image not present")
    (tmp_path / "site" / "images" / "physics" / "p4").mkdir(parents=True)
    shutil.copy(page, tmp_path / "site" / "images" / "physics" / "p4" / "512_1.png")
    monkeypatch.setattr(pic, "ROOT", tmp_path)
    monkeypatch.setattr(pic, "SITE", tmp_path / "site")

    class Eng:
        asked = 0
        upload = lambda self, path, mime: ("upload", path)

        def ask(self, contents, schema):
            Eng.asked += 1
            return pic.Boxes(figures=[pic.Box(n=1, page=1, x0=0.35, y0=0.35, x1=0.55, y1=0.47)])     # a sloppy, tight box

    prep = {"mode": "keep", "figures": ["smoke detector"], "_src": {"qid": "p4-512", "dir": "site/data/physics/p4",
                                                                  "pages": [{"image": "images/physics/p4/512_1.png", "w_mm": 163.0, "h_mm": 244.0}]}}
    assert pic.ensure(Eng(), prep) and Eng.asked == 1
    spec = prep["pictures"][0]
    assert spec["kind"] == "keep" and spec["image"] == "site/data/physics/p4/figures/p4-512-1.png" and (tmp_path / spec["image"]).exists()
    assert 50 < spec["w_mm"] < 70 and spec["description"] == "smoke detector"      # snapped out to the whole drawing, labels included
    again = dict(prep)
    again.pop("pictures")
    assert pic.ensure(Eng(), again) and Eng.asked == 1            # the crop exists: no second AI call


def test_a_box_that_covers_the_whole_page_is_refused(tmp_path):
    from PIL import Image
    img = Image.new("L", (400, 600), 255)
    for y in range(0, 600, 12):
        for x in range(10, 390, 3):
            img.putpixel((x, y), 0)
    assert pic.snap(img, (0.0, 0.0, 1.0, 1.0)) is None


def test_a_kept_question_gets_the_original_pictures_back_and_a_words_question_none():
    orig = {"mode": "keep", "pictures": [{"kind": "keep", "source": 1, "image": "x.png", "w_mm": 50, "h_mm": 40, "description": "d"}]}
    var = {"context": "Fig. 1 shows it.", "figures": [{"kind": "circuit"}], "parts": [{"label": "(a)", "text": "Use Fig. 1.", "figure": 0}]}
    out = sv.fix_figures(var, orig)
    assert [f["kind"] for f in out["figures"]] == ["keep"] and out["parts"][0]["figure"] == 1
    words = sv.fix_figures({"figures": [{"kind": "graph"}], "parts": []}, {"mode": "words"})
    assert words["figures"] == []
    assert sp.figure_text(out["figures"][0]) == "d"


def test_the_prompts_for_the_two_modes_differ():
    keep, words = sp.rules("numbers", "Physics", True, "keep"), sp.rules("numbers", "Physics", True, "words")
    assert "UNCHANGED" in keep and "NO PICTURE" in words and "circuit:" not in keep and "circuit:" not in words


def test_a_words_variant_that_still_mentions_a_figure_is_rejected():
    orig = {"mode": "words", "context": "Water falls 15 m.", "tables": [], "figures": ["cliff, 15 m"], "class": "W",
            "parts": [{"label": "(a)", "marks": 1, "text": "Show that the speed is 17 m/s."}],
            "scheme": [{"label": "(a)", "marks": 1, "points": ["B1 v = sqrt(2 x 10 x 15) = 17"]}]}
    var = {"context": "Fig. 1 shows water falling 22 m.", "table": [], "figures": [], "setting": "",
           "parts": [{"label": "(a)", "marks": 1, "text": "Show that the speed is 21 m/s.", "answer": "lines", "lines": 2, "figure": 0,
                      "working": "(2*10*22)**0.5", "mark_points": ["B1 v = sqrt(2 x 10 x 22) = 21"], "unit": ""}]}
    problems, _ = sv.check_structure(orig, var)
    assert any("Fig. 1" in p for p in problems)


def test_tiny_numbers_are_not_all_rounded_to_zero():
    orig = {"context": "Light of wavelength 6.6e-7 m and slit 4.5e-9 m, speed 8.0 m/s and 5.0 s and 12 kg.", "tables": [], "figures": [], "scheme": [],
            "parts": [{"label": "(a)", "marks": 1, "text": "Calculate."}]}
    var = {"context": "Light of wavelength 5.1e-7 m and slit 2.2e-9 m, speed 9.0 m/s and 6.0 s and 14 kg.", "table": [], "figures": [],
           "parts": [{"label": "(a)", "marks": 1, "text": "Calculate.", "working": "", "mark_points": ["x"]}]}
    assert sv.check_numbers(orig, var) == []


def test_ellipses_are_dropped_from_the_wording_when_the_original_has_none():
    orig = {"context": "A car moves.", "tables": [], "figures": [], "class": "A",
            "parts": [{"label": "(a)", "marks": 1, "text": "Calculate the speed."}],
            "scheme": [{"label": "(a)", "marks": 1, "points": ["B1 12 m/s"]}]}
    var = {"context": "A car moves ... along a road at 20 m/s.", "table": [], "figures": [], "setting": "",
           "parts": [{"label": "(a)", "marks": 1, "text": "Calculate the speed ... in m/s.", "answer": "lines", "lines": 2, "figure": 0,
                      "working": "20", "mark_points": ["B1 20 m/s"], "unit": ""}]}
    problems, fixed = sv.check_structure(orig, var)
    assert not any("..." in p for p in problems) and "..." not in fixed["context"] and "..." not in fixed["parts"][0]["text"]


def test_a_kept_picture_goes_to_the_solver_with_the_question():
    sent = []

    class Eng:
        upload = lambda self, path, mime: ("img", Path(path).name)

        def ask(self, contents, schema):
            sent.append(contents)
            return None

    prep = {"context": "c", "tables": [], "figures": ["d"], "parts": [{"label": "(a)", "marks": 1, "text": "t"}], "scheme": [],
            "pictures": [{"kind": "keep", "image": "site/data/physics/p4/figures/p4-1-1.png"}]}
    sg.solve_one(Eng(), prep, "Physics")
    assert ("img", "p4-1-1.png") in sent[0]
    sg.solve_one(Eng(), {**prep, "pictures": []}, "Physics")
    assert not any(isinstance(c, tuple) for c in sent[1])


def test_a_label_with_or_without_a_full_stop_is_the_same_part():
    assert sv.lab("(a)(ii)1.") == sv.lab("(a)(ii)1") == sv.lab("(a) (ii) 1")

    class M:
        awarded = 2
        reason = ""

    prep = {"parts": [{"label": "(a)(ii)1.", "marks": 2, "text": "t"}]}
    tot, mx, per = sg._score(prep, {sv.lab("(a)(ii)1"): M()})
    assert (tot, mx) == (2, 2)                      # the marker's label lacked the full stop: the mark was not lost


def test_table_headings_are_put_in_quantity_slash_unit_form():
    orig = {"tables": [[["time / s", "length / cm", "mass / kg"], ["1", "2", "3"]]]}
    var = {"table": [["time (s)", "length in cm", "mass"], ["1.0", "2.0", "3.0"], ["2.0", "4.0", "5.0"]]}
    out = sv.fix_table_headings(var, orig)["table"][0]
    assert out == ["time / s", "length / cm", "mass / kg"]
    cols = {"table": [["trial", "x"], ["1", "5"], ["2", "6"]]}
    assert sv.fix_table_headings(cols, None)["table"][0] == ["trial", "x"]       # a column with no unit, or no known unit, is left alone


def test_a_words_variant_must_keep_every_value_the_picture_showed():
    orig = {"mode": "words", "context": "Water falls over a cliff.", "tables": [], "figures": ["Cliff, a vertical arrow labelled 15 m and a pool 4.0 m deep."],
            "parts": [{"label": "(a)", "marks": 1, "text": "Calculate the speed."}], "scheme": []}
    keep = {"context": "Water falls 15 m into a pool 4.0 m deep.", "table": [], "figures": [], "parts": [{"label": "(a)", "marks": 1, "text": "Calculate."}]}
    lose = {"context": "Water falls into a pool.", "table": [], "figures": [], "parts": [{"label": "(a)", "marks": 1, "text": "Calculate."}]}
    assert sv.check_picture_words("context", orig, keep) == []
    assert "15" in sv.check_picture_words("context", orig, lose)[0]
    new = {"context": "Water falls 22 m into a pool 5.5 m deep.", "table": [], "figures": [], "parts": [{"label": "(a)", "marks": 1, "text": "Calculate."}]}
    assert sv.check_picture_words("numbers", orig, new) == [] and sv.check_picture_words("numbers", orig, lose)
    assert sv.check_picture_words("numbers", {**orig, "mode": "keep"}, lose) == []


def test_a_not_to_scale_caption_is_not_an_instruction_to_measure():
    assert pic.mode(rec([fig("A balloon on a string. Not to scale.")])) == "keep"
    assert pic.mode(rec([fig("A balloon, not to scale, with a 0.40 N arrow.")])) == "words"
    assert pic.mode(rec([fig("Scale drawing of light waves at a slit.")])) is None
    assert pic.mode(rec([fig("A ruler placed to scale beside a spring.")])) is None


MIXED = [fig("Speed-time graph. y-axis: speed / m/s, 0 to 10. x-axis: time / s, 0 to 5. A straight line from the origin."),
         fig("A drag car with a parachute trailing behind it."),
         fig("A balloon with a 0.40 N force arrow to the right.")]


def test_a_question_with_a_graph_and_other_pictures_is_mixed():
    r = rec(MIXED)
    assert pic.mode(r) == "mixed" and pic.fig_modes(r) == ["draw", "keep", "words"]
    prep = sg.prepare(r)
    assert prep["class"] == "M" and prep["fig_modes"] == ["draw", "keep", "words"]
    assert pic.keep_idx(prep) == [2]
    assert pic.mode(rec(MIXED, [{"label": "(a)", "marks": 2, "text": "Draw an arrow on the diagram."}])) is None   # draws on a picture that is left out


def test_mixed_variant_gets_its_own_drawing_then_the_kept_pictures():
    orig = {"mode": "mixed", "fig_modes": ["draw", "keep", "words"],
            "pictures": [{"kind": "keep", "source": 2, "image": "x.png", "w_mm": 50, "h_mm": 40, "description": "car"}]}
    var = {"figures": [{"kind": "graph", "x_label": "t"}], "parts": [{"label": "(a)", "text": "Use Fig. 1 and Fig. 2.", "marks": 1}]}
    out = sv.fix_figures(var, orig)
    assert [f["kind"] for f in out["figures"]] == ["graph", "keep"] and out["parts"][0].get("figure") == 2
    bad, _, _ = sv.check_variant("numbers", orig, {"figures": [], "parts": []})
    assert bad and "exactly 1 drawing" in bad[0]


def test_mixed_prompt_names_every_figure_and_its_role():
    orig = {"mode": "mixed", "fig_modes": ["draw", "keep", "words"], "figures": ["graph", "car", "balloon 0.40 N"]}
    note = sp.mixed_note(orig)
    assert "REDRAW it as your Fig. 1" in note and "printed by code as your Fig. 2" in note and "LEFT OUT" in note and "exactly 1 drawing" in note
    assert "PICTURES." in sp.rules("numbers", "Physics", True, "mixed") and "circuit:" in sp.rules("numbers", "Physics", True, "mixed")
    assert sv.words_descs(orig) == ["balloon 0.40 N"]


def test_chemistry_numbers_ignore_formulas_and_data_sheet_values():
    t = "Calculate the mass of H2SO4 (Mr = 98) in 25.0 cm3 of 0.25 mol/dm3 acid. Use 2H2 + O2 -> 2H2O. C4H10 and Cu2+ at 25 °C; 24 dm3 per mole. 6.0 g of CH4."
    q = {"context": t, "parts": [], "tables": []}
    assert sv._numbers({**q, "subject": "Chemistry"}) == [25.0, 0.25, 25.0, 6.0]
    assert 98.0 in sv._numbers({**q, "subject": "Physics"}) and 24.0 in sv._numbers(q)       # other subjects are unchanged
    assert "CHEMISTRY." in sp.rules("numbers", "Chemistry") and "CHEMISTRY." not in sp.rules("numbers", "Physics")


def test_a_table_as_long_as_the_originals_and_its_blank_cells_are_allowed():
    rows = [["metal", "mass / g"]] + [[f"m{i}", str(i)] for i in range(10)]
    orig = {"mode": "", "context": "c", "tables": [rows], "figures": [], "scheme": [{"label": "(a)", "marks": 1, "points": ["B1 5"]}],
            "parts": [{"label": "(a)", "marks": 1, "text": "Explain."}]}
    var = {"context": "A longer table.", "table": [list(r) for r in rows], "figures": [], "setting": "x",
           "parts": [{"label": "(a)", "marks": 1, "text": "Explain.", "mark_points": ["B1 5"], "answer": "lines", "lines": 2}]}
    problems, _ = sv.check_structure(orig, var)
    assert not any("at most" in p for p in problems)
    var["table"] = [list(r) for r in rows] + [["m11", "11"]]
    assert any("at most" in p for p in sv.check_structure(orig, var)[0])      # only up to the original's length is allowed


def test_dotted_answer_blanks_are_kept_when_the_original_has_them():
    mk = lambda txt: {"context": "A solution.", "table": [], "figures": [], "setting": "x",
                      "parts": [{"label": "(a)", "marks": 1, "text": txt, "mark_points": ["B1 5"], "answer": "lines", "lines": 1}]}
    orig = {"context": "A solution.", "tables": [], "figures": [], "scheme": [{"label": "(a)", "marks": 1, "points": ["B1 5"]}],
            "parts": [{"label": "(a)", "marks": 1, "text": "Concentration ... mol/dm3"}]}
    assert not any("..." in p for p in sv.check_structure(orig, mk("Concentration ... mol/dm3"))[0])
    plain = {**orig, "parts": [{"label": "(a)", "marks": 1, "text": "Concentration"}]}
    out = sv.check_structure(plain, mk("Concentration ... mol/dm3"))
    assert not any("..." in p for p in out[0]) and "..." not in out[1]["parts"][0]["text"]      # not in the original: quietly dropped


def test_a_numeric_column_headed_as_in_the_original_needs_no_unit():
    rows = [["year", "number of hydrocarbons"], ["1990", "4"], ["2000", "6"]]
    orig = {"context": "c", "tables": [rows], "figures": [], "scheme": [{"label": "(a)", "marks": 1, "points": ["B1 5"]}],
            "parts": [{"label": "(a)", "marks": 1, "text": "Explain."}]}
    var = {"context": "c2", "table": [["year", "number of hydrocarbons"], ["1991", "5"], ["2001", "7"]], "figures": [], "setting": "x",
           "parts": [{"label": "(a)", "marks": 1, "text": "Explain.", "mark_points": ["B1 5"], "answer": "lines", "lines": 1}]}
    assert not any("heading" in p for p in sv.check_structure(orig, var)[0])
    var["table"][0][0] = "decade"
    assert any("heading 'decade'" in p for p in sv.check_structure(orig, var)[0])


def test_a_plot_part_with_no_grid_is_fixed_in_code():
    var = {"figures": [{"kind": "graph", "x_label": "t"}],
           "parts": [{"label": "(a)", "text": "On Fig. 1 sketch the graph.", "marks": 1, "answer": "grid", "figure": 1},
                     {"label": "(b)", "text": "Plot the points.", "marks": 1, "answer": "grid"},
                     {"label": "(c)", "text": "Explain.", "marks": 1, "answer": "lines", "figure": 5}]}
    out = sv.fix_figures(var, {"mode": ""})
    assert out["parts"][0]["answer"] == "none" and out["parts"][0]["figure"] == 1      # sketches on the printed graph
    assert out["parts"][1]["answer"] == "space"                                         # nothing to draw on: a blank box
    assert out["parts"][2]["figure"] == 0                                               # a figure that is not there
    var = {"figures": [{"kind": "grid", "x_label": "t", "y_label": "v", "x_max": 5, "y_max": 5}],
           "parts": [{"label": "(a)", "text": "Plot.", "marks": 1, "answer": "grid"}]}
    assert sv.fix_figures(var, {"mode": ""})["parts"][0] == {"label": "(a)", "text": "Plot.", "marks": 1, "answer": "grid", "figure": 1}


def test_a_question_whose_numbers_are_all_in_its_picture_can_have_new_numbers():
    orig = {"mode": "words", "context": "Energy needs are shown in a bar chart.", "tables": [], "class": "W",
            "figures": ["Bar chart. Y axis: energy / MJ, scale 0.0 to 12.0 with labels at 0.0, 4.0, 8.0, 12.0. Bars: males about 8.2; females about 7.3."],
            "parts": [{"label": "(a)", "marks": 1, "text": "Compare the males and the females."}],
            "scheme": [{"label": "(a)", "marks": 1, "points": ["B1 males need more"]}]}
    var = {"context": "Energy needs of two groups: males 9.1 MJ and females 6.4 MJ.", "table": [], "figures": [], "setting": "",
           "parts": [{"label": "(a)", "marks": 1, "text": "Compare the males and the females.", "mark_points": ["B1 males need more"], "answer": "lines", "lines": 1}]}
    assert "no numbers" not in " ".join(sv.check_numbers(orig, var))
    assert sv._picture_numbers(orig) == [8.2, 7.3]               # the axis scale is not a value to restate


def test_a_working_with_several_labelled_results_uses_the_one_the_scheme_shows():
    assert sv.clean_working("dog: 126 / 90.0 = 1.40; hamster: 1.13 / 0.80 = 1.4125 (1.41)", ["dog 1.40"])[1] == "126 / 90.0"
    val, expr = sv.clean_working("5.4/150*250; 60-(5.4/150*250)", ["51 g"])
    assert round(val) == 51 and expr == "60-(5.4/150*250)"


def test_two_row_table_headings_and_label_columns_are_as_in_the_original():
    old = [["country", "hectares of forest per 1000 hectares", "", ""], ["", "1990", "2000", "2005"]]
    assert sv._heading_as_original("1990", old, [["", "1990", "2000"], ["", "5", "6"]])
    assert sv._heading_as_original("zone", [["zone in Fig. 3.2", "flow rate"]], [["zone", "flow"], ["1", "2"]]) and sv._heading_as_original("zone", [["x"]], [["zone", "f"], ["1", "2"], ["2", "3"]])
    assert not sv._heading_as_original("decade", old, [["country", "decade"], ["x", "1"]])
