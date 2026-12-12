"""The Make alternatives job for STRUCTURED banks: variants are drawn, stored encrypted with their pages and mark scheme, reused
without calling the AI again, and shown to the website as pictures. The AI pipeline itself is stood in for (it has its own tests)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import store  # noqa: E402
import vault  # noqa: E402
from alternatives import cache, run  # noqa: E402
from test_alternatives_structured import ORIG, variant  # noqa: E402

KEY = vault.key_from_lock(vault.new_lock("a long staff password"), "a long staff password")
CFG = {"ai_build": {"model": "m", "prices": [{"input": 0, "output": 0}]},
       "alternatives": {"banks": ["physics-p4"], "pool": 2, "max_questions": 5, "max_usd_per_run": 1, "max_usd_per_day": 2,
                        "prices": [{"input": 1000000, "output": 0}]}}


class Engine:
    model = "m"

    def __init__(self):
        self.calls = self.input_tokens = self.output_tokens = self.cached_tokens = 0

    def cost(self, prices):
        return 0.0


@pytest.fixture
def staff(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "STAFF", tmp_path / "data" / "staff")
    from alternatives import structured_generate as sg
    q = {**ORIG, "id": "p4-9", "structured": True, "base": sg.fingerprint(ORIG)}
    monkeypatch.setattr(run, "load_questions", lambda cfg, bank: {"p4-9": dict(q)})
    monkeypatch.setattr(run, "get_bank", lambda cfg, bank: {"kind": "structured", "subject": "physics"})
    calls = []

    def fake(engine, kind, orig, n, subject="Physics", retry=True):
        calls.append((kind, n, subject))
        recs = [{"kind": kind, "variant": variant(), "base": sg.fingerprint(orig), "prompt_v": sg.PROMPT_VERSION, "setting": "",
                 "problems": [], "notes": ["check: judged easier"], "solve": "agree", "score": [3, 3], "ok": True}]
        return {"applicable": True, "reason": "", "variants": recs, "control": True, "base": sg.fingerprint(orig), "calls": 5}
    monkeypatch.setattr(run.sgen, "make_variants", fake)
    return calls


def request(**kw):
    return run.validate({"kind": "alternatives", "ticket": "tick0001", "bank": "physics-p4",
                         "items": [{"id": "p4-9", "kinds": ["numbers"], "want": 1}], **kw}, run.settings(CFG), CFG)


def test_a_structured_variant_is_drawn_stored_and_reused(staff):
    calls = staff
    result, book = run.run(request(), CFG, KEY, engine_factory=lambda alt: Engine())
    slot = result["items"]["p4-9"]["numbers"]
    assert slot["generated"] == 1 and calls == [("numbers", 2, "Physics")]       # pool of 2 written at once (the stand-in returns 1)
    v = slot["variants"][0]
    assert v["structured"] and v["pages"] and v["ms"] and v["score"] == [3, 3] and "stem" not in v
    stored = cache.variants(book, "p4-9")[0]
    assert stored["variant"]["parts"][1]["mark_points"] and stored["status"] == "unreviewed"
    # the pictures are encrypted files the website can open with the staff key
    path = store.STAFF.parent.parent / v["pages"][0]["image"]
    assert path.exists() and path.read_bytes()[:4] != b"\x89PNG"
    assert vault.unseal(KEY, path.read_bytes())[:4] == b"\x89PNG"
    cache.save(KEY, "physics-p4", book)
    # a second request finds it in the bank and does not call the AI
    result2, _ = run.run(request(), CFG, KEY, engine_factory=lambda alt: Engine())
    assert result2["items"]["p4-9"]["numbers"]["cached"] == 1 and len(calls) == 1


def test_estimate_uses_the_structured_price(staff):
    alt = {**run.settings(CFG), "est_usd_per_variant_structured": 0.05, "est_usd_per_variant": 0.001}
    need, usd = run.estimate(request()["items"], cache.empty(), run.load_questions(CFG, "physics-p4"), alt)
    assert need == 2 and usd == 0.1


def test_not_applicable_is_remembered_for_structured(staff, monkeypatch):
    from alternatives import structured_generate as sg
    monkeypatch.setattr(run.sgen, "make_variants", lambda *a, **k: {"applicable": False, "reason": "recall", "variants": [],
                                                                    "control": None, "base": sg.fingerprint(ORIG), "calls": 1})
    result, book = run.run(request(), CFG, KEY, engine_factory=lambda alt: Engine())
    assert result["items"]["p4-9"]["numbers"]["applicable"] is False
    assert cache.not_applicable(book, "p4-9", sg.fingerprint(ORIG), "numbers", structured=True) == "recall"


def test_the_public_index_is_up_to_date():
    import json

    from alternatives import index
    from common import load_config
    cfg = load_config()
    for bank in index.banks(cfg):
        have = json.loads(index.path(cfg, bank).read_text())
        assert have == json.loads(json.dumps(index.build(cfg, bank), sort_keys=True)), f"run python scripts/alternatives_index.py ({bank})"
        assert have["questions"] and all(len(v) == 12 for v in have["questions"].values())
