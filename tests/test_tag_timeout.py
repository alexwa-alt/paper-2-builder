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
