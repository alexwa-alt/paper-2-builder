"""Method questions (scripts/alternatives/methods.py): a Paper 6 question with one part and 6 to 8 marks, with page images and a mark
scheme. The website swaps them with no AI (and the question builder can end a test with one), so the AI generator leaves them out.
The lists in site/data/<bank>/method.json must match the rule."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from alternatives import methods  # noqa: E402
from common import load_config  # noqa: E402

Q = {"pages": [{"image": "x"}], "ms": [{"image": "y"}]}


def rec(*marks):
    return {"parts": [{"label": f"({chr(97 + i)})", "marks": m, "text": "t"} for i, m in enumerate(marks)]}


def tag(marks, status="done"):
    return {"status": status, "marks": marks, "skills": ["planning"]}


def test_a_method_question_has_one_part_and_6_to_8_marks():
    assert methods.is_method(rec(7), tag(7), Q)
    assert methods.is_method(rec(6), tag(6), Q)
    assert methods.is_method(rec(8), tag(8), Q)
    assert not methods.is_method(rec(7), tag(5), Q)                 # too few marks
    assert not methods.is_method(rec(9), tag(9), Q)                 # too many
    assert not methods.is_method(rec(3, 4), tag(7), Q)              # two parts: a whole practical, not a method question
    assert not methods.is_method(rec(), tag(7), Q)                  # no parts at all
    assert not methods.is_method(None, tag(7), Q)                   # no text version
    assert not methods.is_method(rec(7), tag(7), {"pages": [{"image": "x"}], "ms": []})      # no mark scheme: could not be printed
    assert not methods.is_method(rec(7), tag(7), {"pages": [], "ms": [{"image": "y"}]})      # no page images


def test_skill_tags_no_longer_decide_it():
    # A question tagged with extra skills (graphs, drawings...) is still a method question if it has one part
    assert methods.is_method(rec(7), {"status": "done", "marks": 7, "skills": ["planning", "graphs", "drawings"]}, Q)
    # and a multi-part question tagged "planning" only is not
    assert not methods.is_method(rec(5, 12), {"status": "done", "marks": 17, "skills": ["planning"]}, Q)


def test_marks_come_from_the_tag_else_from_the_parts():
    assert methods.marks_of(rec(7), tag(6)) == 6
    assert methods.marks_of(rec(7), tag(6, status="pending")) == 7
    assert methods.marks_of(rec(7), None) == 7


def _bank(tmp_path, monkeypatch, entries, kind="structured", focus=None):
    data = tmp_path / "d"
    data.mkdir(exist_ok=True)
    (data / "questions.json").write_text(json.dumps({"questions": [{"id": i, **Q} for i in entries]}))
    (data / "tags.json").write_text(json.dumps({"tags": {i: tag(m) for i, (m, _) in entries.items()}}))
    (data / "enriched.json").write_text(json.dumps({i: rec(*parts) for i, (_, parts) in entries.items()}))
    monkeypatch.setattr(methods, "bank_paths", lambda cfg, bank: {"data": data, "questions": data / "questions.json", "tags": data / "tags.json"})
    info = {"kind": kind, **({"focus": focus} if focus else {})}
    monkeypatch.setattr(methods, "iter_banks", lambda cfg: iter([("x-p6", info)]))
    return data


def test_the_list_and_the_swap_ids(tmp_path, monkeypatch):
    # a (6 marks) and c (8) are 2 marks apart, so neither can stand in for the other; d has two parts and e is out of range.
    _bank(tmp_path, monkeypatch, {"a": (6, [6]), "c": (8, [8]), "d": (7, [3, 4]), "e": (12, [12])})
    assert methods.method_marks({}, "x-p6") == {"a": 6, "c": 8}
    assert methods.swap_ids({}, "x-p6") == set()          # no stand-ins, so the AI may still rewrite them
    assert methods.build({}, "x-p6")["questions"] == ["a", "c"]
    # b (7 marks) is within one mark of both, so all three are swapped with no AI
    _bank(tmp_path, monkeypatch, {"a": (6, [6]), "b": (7, [7]), "c": (8, [8])})
    assert methods.swap_ids({}, "x-p6") == {"a", "b", "c"}
    assert methods.build({}, "x-p6")["questions"] == ["a", "b", "c"]


def test_a_theory_or_multiple_choice_bank_has_no_method_questions(tmp_path, monkeypatch):
    _bank(tmp_path, monkeypatch, {"a": (7, [7]), "b": (7, [7])}, focus="theory")
    assert methods.method_marks({}, "x-p6") == {}
    _bank(tmp_path, monkeypatch, {"a": (7, [7])}, kind="mcq")
    assert methods.method_marks({}, "x-p6") == {}


CFG = load_config()


@pytest.mark.parametrize("bank,expected", [("physics-p6", 55), ("chemistry-p6", 35), ("biology-p6", 7)])
def test_the_checked_in_lists_are_up_to_date_and_have_the_expected_size(bank, expected):
    p = methods.path(CFG, bank)
    assert p.exists(), f"{p} is missing: run python scripts/method_questions.py"
    checked_in = json.loads(p.read_text())
    assert checked_in == methods.build(CFG, bank), f"{bank}: method.json is out of date: run python scripts/method_questions.py"
    assert len(checked_in["questions"]) == expected


def test_only_practical_banks_get_a_list():
    assert set(methods.banks(CFG)) == {"physics-p6", "biology-p6", "chemistry-p6"}
