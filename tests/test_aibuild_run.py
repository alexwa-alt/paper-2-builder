"""scripts/aibuild/run.py: the request, the daily cap, errors that reach the teacher, and the encrypted result."""
import datetime
import json

import pytest

import store
import vault
from aibuild import fulltext, run
from conftest import FakeEngine
from gemini import QuotaError

KEY = vault.key_from_lock(vault.new_lock("a long staff password"), "a long staff password")
AB = {"model": "m", "max_calls": 6, "max_per_day": 3, "max_shortlist": 5, "allow_reserved": True, "prices": [{"input": 0, "output": 0}]}


@pytest.fixture
def staff(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "STAFF", tmp_path / "data" / "staff")
    return tmp_path


def item(qid):
    return {"id": qid, "bank": "physics-p2", "source": "past", "kind": "mcq", "section": "1.1", "chapter": 1, "marks": 1,
            "difficulty": 2, "type": "conceptual", "subpoints": ["1.1.1"], "answer": "A", "scheme": "", "quality": "full",
            "warnings": [], "text": f"Question {qid}?\nA a\nB b\nC c\nD d"}


def request(**changes):
    base = {"ticket": "abc123", "bank": "physics-p2", "mode": "build", "shortlist": ["q1", "q2", "q3"], "target": {"count": 2}}
    base.update(changes)
    return base


def test_validate_cleans_a_good_request():
    out = run.validate(request(note="n" * 2000, quotas={"1.1": {"min": 1}}, target={"count": "2", "evil": 9}), AB)
    assert out["target"] == {"count": 2} and out["quotas"] == {"1.1": {"min": 1, "max": None}} and len(out["note"]) == 1000


@pytest.mark.parametrize("changes, message", [
    ({"ticket": "../x"}, "ticket"), ({"mode": "wipe"}, "mode"), ({"shortlist": list("abcdef")}, "more than 5"),
    ({"shortlist": []}, "shortlist"), ({"target": {}}, "target"), ({"mode": "check", "order": ["q1"]}, "at least two")])
def test_validate_refuses_a_bad_request(changes, message):
    with pytest.raises(ValueError, match=message):
        run.validate(request(**changes), AB)


def test_run_builds_and_the_result_is_saved_encrypted(staff, monkeypatch):
    monkeypatch.setattr(fulltext, "load_pool", lambda cfg, bank, key, include_reserved: {q: item(q) for q in ("q1", "q2", "q3")})
    engine = FakeEngine([{"order": ["q1", "q3"], "reasons": [{"id": "q1", "reason": "r"}, {"id": "q3", "reason": "s"}],
                          "concerns": [], "unfixed": []}, {"concerns": []}])
    result = run.run(run.validate(request(), AB), AB, KEY, engine_factory=lambda ab: (engine, AB["prices"]))
    assert result["order"] == ["q1", "q3"] and not result["fallback"] and "error" not in result and result["usage"]["calls"] == 2
    run.save_result(KEY, result)
    saved = store.read_sealed(KEY, run.builds_dir() / "abc123.enc")
    assert saved["order"] == ["q1", "q3"]
    raw = (run.builds_dir() / "abc123.enc").read_bytes()
    assert b"Question" not in raw and b"q1" not in raw                   # nothing readable in the repository
    assert store.read_sealed(KEY, run.builds_dir() / "index.enc")[0]["ticket"] == "abc123"


def test_reserved_questions_reach_the_pool_only_when_allowed(staff, monkeypatch):
    seen = []
    monkeypatch.setattr(fulltext, "load_pool", lambda cfg, bank, key, include_reserved: seen.append(include_reserved) or {})
    for allowed in (True, False):
        run.run(run.validate(request(), AB), dict(AB, allow_reserved=allowed), KEY,
                engine_factory=lambda ab: (FakeEngine([]), AB["prices"]))
    assert seen == [True, False]


def test_an_ai_failure_is_returned_as_a_message_and_keeps_the_conventional_paper(staff, monkeypatch):
    monkeypatch.setattr(fulltext, "load_pool", lambda cfg, bank, key, include_reserved: {q: item(q) for q in ("q1", "q2", "q3")})

    class Broke(FakeEngine):
        def ask(self, *a, **k):
            raise QuotaError("Claude credit used up")
    result = run.run(run.validate(request(), AB), AB, KEY, engine_factory=lambda ab: (Broke([]), AB["prices"]))
    assert result["fallback"] and "out of quota or credit" in result["error"] and result["order"] == []


def test_the_daily_cap_stops_a_run_before_any_ai_call(staff):
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    store.write_sealed(KEY, run.builds_dir() / "index.enc", [{"ticket": f"t{i}", "date": now, "bank": "b", "mode": "build"} for i in range(3)])

    def never(ab):
        raise AssertionError("the AI must not be called")
    result = run.run(run.validate(request(), AB), AB, KEY, engine_factory=never)
    assert result["fallback"] and "daily limit" in result["error"]


def test_old_results_are_forgotten(staff):
    old = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=5)).isoformat(timespec="seconds")
    store.write_sealed(KEY, run.builds_dir() / "index.enc", [{"ticket": "old111", "date": old, "bank": "b", "mode": "build"}])
    store.write_sealed(KEY, run.builds_dir() / "old111.enc", {"x": 1})
    result = {"ticket": "new222", "bank": "b", "mode": "check", "finished": store.now(), "order": [], "usage": {"usd": 0.04}}
    run.save_result(KEY, result)
    assert not (run.builds_dir() / "old111.enc").exists() and (run.builds_dir() / "new222.enc").exists()
    assert [b["ticket"] for b in store.read_sealed(KEY, run.builds_dir() / "index.enc")] == ["new222"]


def test_main_reads_a_sealed_request_and_saves(staff, monkeypatch, capsys):
    monkeypatch.setattr(store, "load_lock", lambda: vault.new_lock("a long staff password"))
    monkeypatch.setattr(run.vault, "key_from_lock", lambda lock: KEY)
    monkeypatch.setattr(fulltext, "load_pool", lambda cfg, bank, key, include_reserved: {q: item(q) for q in ("q1", "q2", "q3")})
    engine = FakeEngine([{"order": ["q2", "q3"], "reasons": [], "concerns": [], "unfixed": []}, {"concerns": []}])
    monkeypatch.setattr(run, "make_engine", lambda ab: (engine, AB["prices"]))
    sealed = vault.seal_request(KEY, dict(request(), kind="aibuild", sent=datetime.datetime.now().timestamp() * 1000))
    assert run.main(["--request", sealed]) == 0
    out = capsys.readouterr().out
    assert "AI build for physics-p2: 2 question(s)" in out and "Question" not in out and "q2" not in out    # counts only
    assert store.read_sealed(KEY, run.builds_dir() / "abc123.enc")["order"] == ["q2", "q3"]


def test_main_refuses_a_request_of_the_wrong_kind(staff, monkeypatch):
    monkeypatch.setattr(store, "load_lock", lambda: vault.new_lock("a long staff password"))
    monkeypatch.setattr(run.vault, "key_from_lock", lambda lock: KEY)
    sealed = vault.seal_request(KEY, dict(request(), kind="generate", sent=datetime.datetime.now().timestamp() * 1000))
    with pytest.raises(SystemExit, match="not a aibuild or clashes request"):
        run.main(["--request", sealed])


# ---------------------------------------------------------------- mixed papers
def mixed_request(**changes):
    base = {"ticket": "abc123", "mode": "build", "parts": [
        {"bank": "physics-p2", "shortlist": ["q1", "q2", "q3"], "target": {"count": 2}},
        {"bank": "physics-p4", "shortlist": ["q1", "q2"], "target": {"marks": 4}, "quotas": {"2.1": {"min": 1}}}]}
    base.update(changes)
    return base


def test_validate_a_mixed_build_and_a_mixed_check():
    out = run.validate(mixed_request(), AB)
    assert out["banks"] == ["physics-p2", "physics-p4"] and out["bank"] == "mixed:physics-p2+physics-p4"
    assert out["parts"][1]["quotas"] == {"2.1": {"min": 1, "max": None}}
    chk = run.validate({"ticket": "abc123", "mode": "check", "order": ["physics-p2/q1", "physics-p4/q1"]}, AB)
    assert chk["banks"] == ["physics-p2", "physics-p4"]


@pytest.mark.parametrize("changes, message", [
    ({"parts": [{"bank": "physics-p2", "shortlist": ["q1"], "target": {"count": 1}}]}, "2 to 4"),
    ({"mode": "check"}, "2 to 4"),
    ({"parts": [{"bank": "physics-p2", "shortlist": ["q1"], "target": {"count": 1}}] * 2}, "only one part"),
    ({"parts": [{"bank": "physics-p2", "shortlist": [], "target": {"count": 1}},
                {"bank": "physics-p4", "shortlist": ["q1"], "target": {"marks": 1}}]}, "shortlist and a target"),
    ({"parts": [{"bank": "physics-p2", "shortlist": list("abcd"), "target": {"count": 1}},
                {"bank": "physics-p4", "shortlist": list("abcd"), "target": {"marks": 1}}]}, "more than 5")])
def test_validate_refuses_a_bad_mixed_request(changes, message):
    with pytest.raises(ValueError, match=message):
        run.validate(mixed_request(**changes), AB)


def test_run_builds_a_mixed_paper_from_a_combined_pool(staff, monkeypatch):
    def pool_for(cfg, banks, key, include_reserved):
        out = {}
        for b in banks:
            for q in ("q1", "q2", "q3"):
                it = dict(item(q), id=f"{b}/{q}", bank=b, section=f"{b}:1.1")
                if b == "physics-p4":
                    it.update(kind="structured", marks=2, scheme="(a): ok")
                out[it["id"]] = it
        return out
    monkeypatch.setattr(fulltext, "load_mixed_pool", pool_for)
    sel = lambda ids: {"order": ids, "reasons": [{"id": i, "reason": "r"} for i in ids], "concerns": [], "unfixed": []}   # noqa: E731
    engine = FakeEngine([sel(["physics-p2/q1", "physics-p2/q2"]), sel(["physics-p4/q2", "physics-p4/q1"]), {"concerns": []}])
    req = mixed_request(parts=[
        {"bank": "physics-p2", "shortlist": ["q1", "q2", "q3"], "target": {"count": 2}, "quotas": {"1.1": {"min": 1, "max": 3}}},
        {"bank": "physics-p4", "shortlist": ["q1", "q2"], "target": {"marks": 4}}])
    result = run.run(run.validate(req, AB), AB, KEY, engine_factory=lambda ab: (engine, AB["prices"]))
    assert result["order"] == ["physics-p2/q1", "physics-p2/q2", "physics-p4/q2", "physics-p4/q1"]
    assert not result["fallback"] and result["banks"] == ["physics-p2", "physics-p4"] and result["bank"] == "mixed:physics-p2+physics-p4"
