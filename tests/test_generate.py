import json
import random

import generate
import store
from claude import Fixed
from common import load_config
from conftest import FakeEngine, mcq

Q1 = mcq(stem="Which instrument is most suitable for measuring the diameter of a thin wire?",
         options=["metre rule", "micrometer screw gauge", "measuring tape", "measuring cylinder"], answer="B",
         subpoints=["1.1.1"], explanation="A micrometer reads to 0.01 mm; the rule, tape and cylinder cannot.")
Q2_BAD = mcq(stem="A student times 20 swings of a pendulum as 30.0 s. What is the period?",
             options=["0.67 s", "1.5 s", "30 s", "all of the above"], answer="B", working="30.0/20",
             subpoints=["1.1.3"], explanation="Divide total time by the number of swings.")
Q2_FIXED = dict(Q2_BAD, options=["0.67 s", "1.5 s", "30 s", "600 s"])
Q3 = mcq(stem="Which list contains only scalar quantities?",
         options=["distance, mass, time", "force, mass, time", "velocity, speed, energy", "weight, distance, time"],
         answer="A", subpoints=["1.1.5"], explanation="Distance, mass and time have no direction.")
Q3_FIXED = dict(Q3, explanation="Distance, mass and time have size only; force, velocity and weight have direction.")


def test_batch_repairs_and_reviews():
    cfg = load_config()
    writer = FakeEngine([
        {"questions": [Q1, Q2_BAD, Q3]},                 # first draft: Q2 fails the code checks
        {"questions": [Q2_FIXED]},                       # repair of Q2
        {"questions": [Q3_FIXED]},                       # repair of Q3 after the review
    ])
    reviewer = FakeEngine([
        {"verdicts": [{"n": 1, "ok": True}, {"n": 2, "ok": False, "problems": ["explanation incomplete"]},
                      {"n": 3, "ok": True}]},
        {"verdicts": [{"n": 1, "ok": True}]},
    ])
    request = {"bank": "physics-p2", "count": 3, "section": "1.1", "level": ""}
    drafts, stats = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(1))
    assert len(drafts) == 3
    assert stats == [{"written": 3, "failed_checks": 1, "failed_review": 1, "kept": 3}]
    assert {d["section"] for d in drafts} == {"1.1"} and all(d["bank"] == "physics-p2" for d in drafts)
    # the fixed rules come first in every writer call (so they can be cached) and repairs are "light"
    assert all(isinstance(c["contents"][0], Fixed) for c in writer.sent)
    assert [c["light"] for c in writer.sent] == [False, True, True]
    assert "1.1.3" in writer.sent[0]["contents"][1]      # target objectives are in the task text
    assert writer.sent[1]["contents"][1].count('"n":') == 1   # only the failed question is sent back
    assert [c["light"] for c in reviewer.sent] == [False, True]


def test_question_dropped_after_failed_repair():
    cfg = load_config()
    writer = FakeEngine([{"questions": [Q1, Q2_BAD]}, {"questions": [Q2_BAD]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}])
    request = {"bank": "physics-p2", "count": 2, "section": "1.1"}
    drafts, _ = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(1))
    assert [d["stem"] for d in drafts] == [Q1["stem"]]


def test_batches_and_caching_flag():
    assert generate.batch_sizes(20, 8) == [8, 8, 4]
    cfg = load_config()
    writer = FakeEngine([{"questions": [Q1]}, {"questions": [Q3]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}, {"verdicts": [{"n": 1, "ok": True}]}])
    writer.cache_fixed = reviewer.cache_fixed = False
    cfg["generator"]["batch_size"] = 1
    request = {"bank": "physics-p2", "count": 2, "section": "1.1"}
    drafts, stats = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(1))
    assert len(stats) == 2 and writer.cache_fixed and reviewer.cache_fixed


def test_dry_run_writes_json_and_images(tmp_path, monkeypatch):
    writer = FakeEngine([{"questions": [Q1, Q3]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}, {"n": 2, "ok": True}]}])
    monkeypatch.setattr(generate, "make_engines", lambda g, e: (writer, reviewer, [{"input": 0, "output": 0}]))
    rc = generate.main(["--bank", "physics-p2", "--count", "2", "--section", "1.1", "--dry-run", "--out",
                        str(tmp_path)])
    assert rc == 0
    out = json.loads((tmp_path / "drafts.json").read_text())
    assert len(out["drafts"]) == 2 and out["usage"]["calls"] == 2
    assert (tmp_path / "dry-01.png").exists() and (tmp_path / "dry-02.png").exists()


def test_writes_to_encrypted_store(tmp_path, monkeypatch):
    import vault
    lock = vault.new_lock("correct horse battery")
    monkeypatch.setattr(store, "STAFF", tmp_path)
    monkeypatch.setattr(store, "load_lock", lambda: lock)
    monkeypatch.setenv("SITE_PASSWORD", "correct horse battery")
    writer = FakeEngine([{"questions": [Q1, Q3]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}, {"n": 2, "ok": True}]}])
    monkeypatch.setattr(generate, "make_engines", lambda g, e: (writer, reviewer, [{"input": 0, "output": 0}]))
    key = vault.key_from_lock(lock)
    req = vault.seal_request(key, {"kind": "generate", "bank": "physics-p2", "count": 2, "section": "1.1",
                                   "sent": __import__("time").time() * 1000})
    assert generate.main(["--request", req]) == 0
    raw = b"".join(f.read_bytes() for f in tmp_path.glob("**/*.enc"))
    assert raw and b"micrometer" not in raw              # unreadable without the password
    data = store.load(key)
    drafts = data["banks"]["physics-p2"]["drafts"]
    assert [d["id"] for d in drafts] == ["gen-0001", "gen-0002"]
    assert data["runs"][-1]["drafted"] == 2


def test_claude_refused_from_site_unless_enabled(monkeypatch):
    import pytest
    cfg = load_config()
    cfg["generator"]["allow_claude_from_site"] = False
    monkeypatch.setattr(generate, "load_config", lambda: cfg)
    with pytest.raises(SystemExit) as e:
        generate.main(["--request", "anything", "--engine", "claude"])
    assert "allow_claude_from_site" in str(e.value)


def test_reserved_questions_are_checked_but_never_sent_to_the_ai():
    cfg = load_config()
    reserved = {"id": "gen-0900", "section": "1.1", "status": "reserved", "chapter": 1,
                "tag": {"status": "done", "subpoints": ["1.1.1"], "difficulty": 2,
                        "text": "Which instrument is most suitable for measuring the diameter of a thin wire?\n"
                                "A metre rule\nB micrometer screw gauge\nC measuring tape\nD measuring cylinder"}}
    writer = FakeEngine([{"questions": [Q1, Q3]}, {"questions": [Q3]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}, {"verdicts": [{"n": 1, "ok": True}]}])
    request = {"bank": "physics-p2", "count": 2, "section": "1.1"}
    drafts, _ = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(1), private=[reserved])
    assert Q1["stem"] not in [d["stem"] for d in drafts]          # a near-copy of the reserved question is refused
    sent = json.dumps([str(c["contents"]) for c in writer.sent + reviewer.sent])
    assert "gen-0900" not in sent and "thin wire" not in sent.replace(Q1["stem"], "")
