import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import merge_duplicates as md

TEXT = "Which statement about the reactivity of metals is correct? A one B two C three D four"


def q(n, paper, level, answer="A", section="9.1", sn=None):
    return {"id": f"q{n}", "image": f"images/{n}.png", "section": section, "levels": [level], "answer": answer,
            "refs": [{"sn": sn or n, "q": 5, "paper": paper, "level": level, "answer": answer}]}


def tags(*ids, text=TEXT):
    return {i: {"text": text} for i in ids}


def test_core_and_extended_copy_are_grouped():
    qs = [q(1, "p21", "extended"), q(2, "p11", "core"), q(3, "p21", "extended", answer="B")]
    assert md.find_groups(qs, tags("q1", "q2", "q3"), lambda a, b: True) == [["q1", "q2"]]


def test_different_text_section_or_picture_is_not_merged():
    qs = [q(1, "a", "core"), q(2, "b", "core", section="9.2"), q(3, "c", "core"), q(4, "d", "core")]
    t = tags("q1", "q2", "q3", "q4")
    t["q4"]["text"] = TEXT.replace("one", "uno")
    assert md.find_groups(qs, t, lambda a, b: a["id"] == "q1" and b["id"] == "q3") == [["q1", "q3"]]
    assert md.find_groups(qs, t, lambda a, b: False) == []


def test_short_or_unanswered_text_is_left_alone():
    qs = [q(1, "a", "core"), q(2, "b", "core")]
    assert md.find_groups(qs, tags("q1", "q2", text="Short"), lambda a, b: True) == []
    qs[0]["answer"] = qs[1]["answer"] = None
    assert md.find_groups(qs, tags("q1", "q2"), lambda a, b: True) == []


def test_merge_keeps_lowest_id_and_every_paper():
    qs = [q(1, "p21", "extended", sn=10), q(2, "p11", "core", sn=3), q(3, "p23", "extended", sn=11)]
    t, p = tags("q1", "q2", "q3"), {"q1": {}, "q2": {}, "q3": {}}
    kept, removed = md.merge(qs, t, p, [["q1", "q2", "q3"]])
    assert removed == {"q2", "q3"} and [x["id"] for x in kept] == ["q1"]
    assert kept[0]["levels"] == ["core", "extended"]
    assert [r["paper"] for r in kept[0]["refs"]] == ["p11", "p21", "p23"]      # sorted by sn
    assert set(t) == {"q1"} and set(p) == {"q1"}


def test_merge_does_not_repeat_a_paper_reference():
    a, b = q(1, "p21", "extended"), q(2, "p21", "extended")
    kept, _ = md.merge([a, b], tags("q1", "q2"), {}, [["q1", "q2"]])
    assert len(kept[0]["refs"]) == 1


def _page(path, scale=1.0, number=False, diagram=None):
    """A fake question image: three text lines (and optionally a diagram) drawn at a given scale."""
    from PIL import Image, ImageDraw
    w, h = round(600 * scale), round(240 * scale)
    img = Image.new("L", (w, h), 255)
    d = ImageDraw.Draw(img)
    x0 = round(80 * scale) if number else 0
    if number:
        d.rectangle([4, 4, 4 + round(10 * scale), 4 + round(14 * scale)], fill=0)
    for i in range(3):
        d.rectangle([x0, round((6 + i * 30) * scale), x0 + round(400 * scale), round((20 + i * 30) * scale)], fill=0)
    if diagram == "circle":
        d.ellipse([x0, round(100 * scale), x0 + round(120 * scale), round(220 * scale)], fill=0)
    elif diagram == "square":
        d.rectangle([x0, round(100 * scale), x0 + round(120 * scale), round(220 * scale)], fill=0)
    img.save(path)
    return path


def test_scaled_check_ignores_size_and_question_number(tmp_path):
    a = _page(tmp_path / "a.png")
    b = _page(tmp_path / "b.png", scale=1.25, number=True)
    assert md.same_picture_scaled(a, b)


def test_scaled_check_accepts_matching_diagram_and_rejects_different_one(tmp_path):
    a = _page(tmp_path / "a.png", diagram="circle")
    assert md.same_picture_scaled(a, _page(tmp_path / "b.png", scale=1.25, number=True, diagram="circle"))
    assert not md.same_picture_scaled(a, _page(tmp_path / "c.png", scale=1.25, number=True, diagram="square"))
    assert not md.same_picture_scaled(a, _page(tmp_path / "d.png"))        # one has a diagram, the other none
