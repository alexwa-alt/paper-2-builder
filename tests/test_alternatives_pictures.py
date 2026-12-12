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
    assert pic.mode(rec([fig("a"), fig("b"), fig("c")])) is None          # too many pictures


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
