"""tag.py: a stalled Gemini request must not hang the run (run #197 was cancelled after 30 minutes)."""
import pytest

import tag


def test_client_has_request_timeout(monkeypatch):
    seen = {}

    class FakeClient:
        def __init__(self, **kw):
            seen.update(kw)

    import google.genai as genai
    monkeypatch.setenv("GEMINI_API_KEY", "x")
    monkeypatch.setattr(genai, "Client", FakeClient)
    tag.make_client()
    assert seen["http_options"]["timeout"] == tag.REQUEST_TIMEOUT_S * 1000


def test_ask_stops_cleanly_when_time_budget_is_used(monkeypatch):
    monkeypatch.setattr(tag, "_DEADLINE", [0])          # budget already spent
    tag.UNAVAILABLE.clear()

    class Boom:
        class models:
            @staticmethod
            def generate_content(**kw):
                raise AssertionError("no request may start after the deadline")

    with pytest.raises(tag.QuotaExhausted):
        tag.ask(Boom, ["m1", "m2"], ["hi"])


def _enums(node, path=""):
    if isinstance(node, dict):
        if "enum" in node:
            yield path, node["enum"]
        for k, v in node.items():
            yield from _enums(v, f"{path}/{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _enums(v, f"{path}[{i}]")


def test_generator_schema_has_no_empty_enum_choice():
    """Gemini rejects "" as an enum value (400 INVALID_ARGUMENT), which failed run #201."""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "generator"))
    import schema
    from pydantic import BaseModel
    models = [v for v in vars(schema).values()
              if isinstance(v, type) and issubclass(v, BaseModel) and v is not BaseModel]
    assert models
    for m in models:
        for path, values in _enums(m.model_json_schema()):
            assert "" not in values, f"{m.__name__}{path} allows an empty string"


def _item(**kw):
    base = {"section_ok": True, "subpoints": ["1.1"], "difficulty": 2, "text": "A question about cells.",
            "type": "conceptual"}
    base.update(kw)
    return base


def test_validate_says_why_it_rejected_an_answer():
    for bad, expect in [({"section_ok": "yes"}, "section_ok"), ({"subpoints": ["9.9"]}, "subpoint"),
                        ({"difficulty": 7}, "difficulty"), ({"difficulty": None}, "difficulty"),
                        ({"text": "hi"}, "text"), ({"type": "nonsense"}, "type")]:
        why = []
        assert tag.validate(_item(**bad), "mcq", {"1.1"}, {"1"}, [], "practical", why) is None
        assert expect in why[0], (bad, why)


def test_failed_questions_are_only_retried_when_asked():
    tags = {"q1": {"status": "failed", "attempts": 3}, "q2": {"status": "done"}, "q3": {"status": "retry"}}
    bank = {"questions": [{"id": i, "section": "1"} for i in ("q1", "q2", "q3", "q4")], "tags": tags}
    assert [q["id"] for q in tag.pending_in(bank)] == ["q3", "q4"]      # the failed one stays out
    assert tag.reopen_failed(tags) == 1
    assert [q["id"] for q in tag.pending_in(bank)] == ["q1", "q3", "q4"]
    assert tags["q2"]["status"] == "done"
