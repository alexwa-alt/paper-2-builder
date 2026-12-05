import json

import pytest
import review_apply
import store
from common import load_config
from conftest import mcq


@pytest.fixture
def setup(tmp_path, monkeypatch):
    """A draft bank with two drafts; released files go to tmp_path instead of site/."""
    cfg = load_config()
    real = review_apply.bank_paths

    def paths(c, bank_id):
        p = dict(real(c, bank_id))
        p["data"], p["images"] = tmp_path / "data", tmp_path / "images"
        return p
    monkeypatch.setattr(review_apply, "bank_paths", paths)
    monkeypatch.setattr(store, "generated_path", lambda c, b: tmp_path / "data" / "generated.json")
    data = store.empty()
    for stem in ("Which quantity is a vector?", "Which quantity is a scalar?"):
        d = mcq(stem=stem)
        d.update({"id": store.new_id(data, "physics-p2"), "bank": "physics-p2", "section": "1.1", "chapter": 1,
                  "engine": "gemini", "model": "m", "created": "2026-12-05T00:00:00+00:00"})
        store.bank_store(data, "physics-p2")["drafts"].append(d)
    return cfg, data, tmp_path


def test_approve_with_edit_and_reject(setup):
    cfg, data, tmp = setup
    counts, changed = review_apply.apply(cfg, data, [
        {"bank": "physics-p2", "id": "gen-0001", "action": "approve",
         "edit": {"stem": "Which one of these quantities is a vector?", "answer": "C"}},
        {"bank": "physics-p2", "id": "gen-0002", "action": "reject", "reason": "too easy"},
        {"bank": "physics-p2", "id": "gen-0009", "action": "approve"},
    ])
    assert counts["approved"] == 1 and counts["rejected"] == 1 and counts["skipped"] == 1
    assert store.bank_store(data, "physics-p2")["drafts"] == []
    assert data["notes"][-1]["reason"] == "too easy"
    gen = json.loads((tmp / "data" / "generated.json").read_text())
    q = gen["questions"][0]
    assert q["id"] == "gen-0001" and q["status"] == "live" and q["answer"] == "C"
    assert q["image"].endswith("gen/gen-0001.png") and (tmp / "images" / "gen" / "gen-0001.png").exists()
    assert q["tag"]["text"].startswith("Which one of these quantities is a vector?\nA mass")
    assert q["w_mm"] > 20 and q["h_mm"] > 10


def test_bad_edit_is_skipped(setup):
    cfg, data, _ = setup
    counts, _ = review_apply.apply(cfg, data, [
        {"bank": "physics-p2", "id": "gen-0001", "action": "approve", "edit": {"options": ["a", "b", ""]}}])
    assert counts["skipped"] == 1 and len(store.bank_store(data, "physics-p2")["drafts"]) == 2


def test_hide_and_restore(setup):
    cfg, data, tmp = setup
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "approve"}])
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "hide", "reason": "wrong unit"}])
    gen = json.loads((tmp / "data" / "generated.json").read_text())
    assert gen["questions"][0]["status"] == "hidden" and data["notes"][-1]["reason"] == "wrong unit"
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "restore"}])
    gen = json.loads((tmp / "data" / "generated.json").read_text())
    assert gen["questions"][0]["status"] == "live"
