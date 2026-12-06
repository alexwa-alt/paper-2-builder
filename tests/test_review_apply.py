import json

import pytest
import review_apply
import store
import vault
from common import load_config
from conftest import mcq

KEY = vault.key_from_lock(vault.new_lock("a long staff password"), "a long staff password")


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
    monkeypatch.setattr(store, "STAFF", tmp_path / "data" / "staff")
    monkeypatch.setattr(store, "SITE_DIR", tmp_path)
    assert real(cfg, "physics-p2")["image_prefix"] == "images"     # so site-relative paths resolve inside tmp_path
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
    assert counts["released"] == 1 and counts["rejected"] == 1 and counts["skipped"] == 1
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


def public(tmp):
    return json.loads((tmp / "data" / "generated.json").read_text())["questions"]


def test_hide_moves_the_question_into_encrypted_storage_and_restore_brings_it_back(setup):
    cfg, data, tmp = setup
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "approve"}], KEY)
    png = tmp / "images" / "gen" / "gen-0001.png"
    original = png.read_bytes()
    counts, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "hide",
                                                "reason": "wrong unit"}], KEY)
    assert counts["hidden"] == 1 and public(tmp) == [] and not png.exists()
    assert data["notes"][-1]["reason"] == "wrong unit"
    priv = store.load_private(KEY, "physics-p2")["questions"]
    assert priv[0]["status"] == "hidden" and priv[0]["image"].endswith(".enc")
    enc = store.site_file(priv[0]["image"])
    assert b"vector" not in (tmp / "data" / "staff" / "private" / "physics-p2.enc").read_bytes()
    assert vault.unseal(KEY, enc.read_bytes()) == original
    counts, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "restore"}], KEY)
    assert counts["restored"] == 1 and png.read_bytes() == original and not enc.exists()
    q = public(tmp)[0]
    assert q["status"] == "live" and q["image"] == "images/gen/gen-0001.png" and "public_image" not in q
    assert not (tmp / "data" / "staff" / "private" / "physics-p2.enc").exists()


def test_reserve_keeps_the_question_private_until_it_is_released(setup):
    cfg, data, tmp = setup
    counts, _ = review_apply.apply(cfg, data, [
        {"bank": "physics-p2", "id": "gen-0001", "action": "reserve", "edit": {"answer": "C"}},
        {"bank": "physics-p2", "id": "gen-0002", "action": "restore"},          # not hidden: skipped
    ], KEY)
    assert counts["reserved"] == 1 and counts["skipped"] == 1
    assert not (tmp / "data" / "generated.json").exists()                     # nothing public at all
    assert not list((tmp / "images").glob("**/*.png"))
    q = store.load_private(KEY, "physics-p2")["questions"][0]
    assert q["status"] == "reserved" and q["answer"] == "C" and q["tag"]["text"].startswith("Which quantity")
    assert [d["id"] for d in data["banks"]["physics-p2"]["drafts"]] == ["gen-0002"]
    counts, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "release"}], KEY)
    assert counts["released"] == 1
    live = public(tmp)[0]
    assert live["status"] == "live" and live["released"] and (tmp / "images" / "gen" / "gen-0001.png").exists()
    assert store.load_private(KEY, "physics-p2")["questions"] == []


def test_remove_deletes_a_private_question_and_its_images(setup):
    cfg, data, tmp = setup
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "reserve"}], KEY)
    enc = store.site_file(store.load_private(KEY, "physics-p2")["questions"][0]["image"])
    assert enc.exists()
    counts, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "remove",
                                                "reason": "ambiguous"}], KEY)
    assert counts["removed"] == 1 and not enc.exists() and data["notes"][-1]["reason"] == "ambiguous"


def test_a_draft_decided_twice_is_skipped_the_second_time(setup):
    cfg, data, _ = setup
    first, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "reject"}], KEY)
    second, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "approve"}], KEY)
    assert first["rejected"] == 1 and second["skipped"] == 1


def test_grouped_requests_expand():
    req = {"groups": [{"bank": "b", "action": "approve", "ids": ["gen-0001", "gen-0002"]}],
           "decisions": [{"bank": "b", "id": "gen-0003", "action": "reject", "reason": "x"}]}
    assert review_apply.expand(req) == [
        {"bank": "b", "id": "gen-0001", "action": "approve"}, {"bank": "b", "id": "gen-0002", "action": "approve"},
        {"bank": "b", "id": "gen-0003", "action": "reject", "reason": "x"}]


def test_questions_hidden_the_old_way_are_moved(setup):
    cfg, data, tmp = setup
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "approve"},
                                   {"bank": "physics-p2", "id": "gen-0002", "action": "approve"}], KEY)
    gen = json.loads((tmp / "data" / "generated.json").read_text())
    gen["questions"][0]["status"] = "hidden"                                # as the old site left it
    (tmp / "data" / "generated.json").write_text(json.dumps(gen))
    assert store.move_hidden(cfg, KEY, ["physics-p2"]) == 1
    assert [q["id"] for q in public(tmp)] == ["gen-0002"] and not (tmp / "images" / "gen" / "gen-0001.png").exists()
    assert store.load_private(KEY, "physics-p2")["questions"][0]["status"] == "hidden"
    assert store.move_hidden(cfg, KEY, ["physics-p2"]) == 0                 # safe to run again


def test_images_are_drawn_once_however_many_times_the_save_is_retried(setup, monkeypatch):
    import copy
    import shutil
    cfg, data, tmp = setup
    review_apply.DRAWN.clear()
    calls = []
    real_save = review_apply.render.save
    monkeypatch.setattr(review_apply.render, "save", lambda *a, **k: calls.append(1) or real_save(*a, **k))
    decisions = [{"bank": "physics-p2", "id": "gen-0001", "action": "approve", "edit": {"answer": "C"}},
                 {"bank": "physics-p2", "id": "gen-0002", "action": "reserve"}]
    assert review_apply.predraw(cfg, data, decisions) == 2 and len(calls) == 2
    for _ in range(3):                                  # three save attempts, each from a clean copy
        shutil.rmtree(tmp / "images", ignore_errors=True)
        shutil.rmtree(tmp / "data", ignore_errors=True)
        attempt = copy.deepcopy(data)
        counts, _ = review_apply.apply(cfg, attempt, decisions, KEY)
        assert counts["released"] == 1 and counts["reserved"] == 1
        assert (tmp / "images" / "gen" / "gen-0001.png").exists()
        assert (tmp / "data" / "staff" / "private" / "img" / "physics-p2" / "gen-0002.png.enc").exists()
    assert len(calls) == 2                              # never drawn again
    q = json.loads((tmp / "data" / "generated.json").read_text())["questions"][0]
    assert q["answer"] == "C"


def test_receipt_lists_applied_and_skipped_decisions(setup):
    cfg, data, _ = setup
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "reject"}], KEY, ticket="t1")
    review_apply.apply(cfg, data, [
        {"bank": "physics-p2", "id": "gen-0001", "action": "approve"},          # a colleague rejected it first
        {"bank": "physics-p2", "id": "gen-0002", "action": "approve", "edit": {"answer": "Z"}},   # broken edit
    ], KEY, ticket="t2")
    r1, r2 = data["receipts"]
    assert r1["ticket"] == "t1" and r1["applied"] == ["physics-p2/gen-0001"] and r1["skipped"] == []
    assert r2["applied"] == [] and [(s["key"], s["why"]) for s in r2["skipped"]] == [
        ("physics-p2/gen-0001", "decided"), ("physics-p2/gen-0002", "error")]
    store.save(KEY, data)
    assert store.load(KEY)["receipts"][-1]["ticket"] == "t2"           # kept in the encrypted meta file
