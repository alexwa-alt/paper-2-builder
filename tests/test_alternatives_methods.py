"""Method (planning) questions are swapped in by the website with no AI, so the AI generator must leave them out."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from alternatives import methods  # noqa: E402


def tag(skills, marks=4, status="done"):
    return {"status": status, "skills": skills, "marks": marks}


def test_a_pure_planning_question_is_a_method_question():
    assert methods.is_method(tag(["planning", "precautions"]), {"ms": ["x"]})
    assert not methods.is_method(tag(["planning", "graphs"]), {"ms": ["x"]})       # also has a graph: a whole practical
    assert not methods.is_method(tag(["calculations"]), {"ms": ["x"]})
    assert not methods.is_method(tag(["planning"]), {"ms": []})                    # no mark scheme: the website would not swap it
    assert not methods.is_method(tag(["planning"], status="pending"), {"ms": ["x"]})
    assert not methods.is_method(None, {"ms": ["x"]})


def test_only_questions_with_a_stand_in_within_one_mark_are_left_to_the_swap(tmp_path, monkeypatch):
    data = tmp_path / "d"
    data.mkdir()
    qs = [{"id": i, "ms": ["m"]} for i in ("a", "b", "c", "d")]
    (data / "q.json").write_text(json.dumps({"questions": qs}))
    (data / "t.json").write_text(json.dumps({"tags": {"a": tag(["planning"], 4), "b": tag(["planning"], 5),
                                                      "c": tag(["planning"], 9), "d": tag(["calculations"], 4)}}))
    monkeypatch.setattr(methods, "bank_paths", lambda cfg, bank: {"questions": data / "q.json", "tags": data / "t.json"})
    # a and b are 1 mark apart so each stands in for the other; c has no partner so the AI may still rewrite it
    assert methods.swap_ids({}, "x") == {"a", "b"}
