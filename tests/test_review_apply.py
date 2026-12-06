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


# ---- scheduling: a teacher exports a test containing a reserved question (PLAN-reserved-release-on-export)

def reserve_both(cfg, data):
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": i, "action": "reserve"}
                                   for i in ("gen-0001", "gen-0002")], KEY)


def private_q(qid):
    return next(q for q in store.load_private(KEY, "physics-p2")["questions"] if q["id"] == qid)


def test_schedule_records_the_dates_and_keeps_the_question_private(setup):
    cfg, data, tmp = setup
    reserve_both(cfg, data)
    counts, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "schedule",
                                                "use": "2999-01-10", "release": "2999-01-12"}], KEY)
    assert counts["scheduled"] == 1 and counts["released"] == 0
    q = private_q("gen-0001")
    assert q["status"] == "reserved" and q["use_date"] == "2999-01-10" and q["release_on"] == "2999-01-12"
    assert not (tmp / "data" / "generated.json").exists()


def test_schedule_without_a_release_date_only_notes_the_use(setup):
    cfg, data, _ = setup
    reserve_both(cfg, data)
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "schedule",
                                    "use": "2999-01-10", "release": None}], KEY)
    q = private_q("gen-0001")
    assert q["use_date"] == "2999-01-10" and "release_on" not in q


def test_a_later_schedule_never_delays_an_earlier_release(setup):
    cfg, data, _ = setup
    reserve_both(cfg, data)
    for use, rel in (("2999-02-01", "2999-02-01"), ("2999-03-01", "2999-03-05"), ("2999-01-15", "2999-01-20")):
        review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "schedule",
                                        "use": use, "release": rel}], KEY)
    q = private_q("gen-0001")
    assert q["use_date"] == "2999-01-15" and q["release_on"] == "2999-01-20"
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "schedule",
                                    "use": "2999-06-01", "release": None}], KEY)
    assert private_q("gen-0001")["release_on"] == "2999-01-20"


def test_a_release_date_that_has_arrived_releases_at_once(setup):
    cfg, data, tmp = setup
    reserve_both(cfg, data)
    counts, _ = review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0001", "action": "schedule",
                                                "use": "2000-01-01", "release": "2000-01-01"}], KEY)
    assert counts["released"] == 1 and counts["scheduled"] == 1
    live = public(tmp)
    assert [q["id"] for q in live] == ["gen-0001"] and live[0]["status"] == "live" and live[0]["released"]
    assert (tmp / "images" / "gen" / "gen-0001.png").exists()
    assert [q["id"] for q in store.load_private(KEY, "physics-p2")["questions"]] == ["gen-0002"]


def test_bad_schedules_are_skipped(setup):
    cfg, data, _ = setup
    reserve_both(cfg, data)
    review_apply.apply(cfg, data, [{"bank": "physics-p2", "id": "gen-0002", "action": "release"}], KEY)
    counts, _ = review_apply.apply(cfg, data, [
        {"bank": "physics-p2", "id": "gen-0002", "action": "schedule", "use": "2999-01-01"},      # already released
        {"bank": "physics-p2", "id": "gen-0001", "action": "schedule", "use": "soon"},            # not a date
        {"bank": "physics-p2", "id": "gen-0001", "action": "schedule", "use": "2999-01-01", "release": "31/12"},
        {"bank": "physics-p2", "id": "gen-9999", "action": "schedule", "use": "2999-01-01"},      # unknown
    ], KEY)
    assert counts["skipped"] == 4 and counts["scheduled"] == 0
    assert "use_date" not in private_q("gen-0001")


def test_daily_release_takes_only_the_questions_that_are_due(setup):
    import datetime
    cfg, data, tmp = setup
    reserve_both(cfg, data)
    review_apply.apply(cfg, data, [
        {"bank": "physics-p2", "id": "gen-0001", "action": "schedule", "use": "2999-01-10", "release": "2999-01-10"},
        {"bank": "physics-p2", "id": "gen-0002", "action": "schedule", "use": "2999-01-10", "release": "2999-02-01"},
    ], KEY)
    banks = ["physics-p2"]
    assert review_apply.due_releases(KEY, banks, datetime.date(2999, 1, 9)) == []
    due = review_apply.due_releases(KEY, banks, datetime.date(2999, 1, 10))
    assert [d["id"] for d in due] == ["gen-0001"]
    counts, _ = review_apply.apply(cfg, data, due, KEY)
    assert counts["released"] == 1
    assert [q["id"] for q in public(tmp)] == ["gen-0001"]
    assert [q["id"] for q in store.load_private(KEY, "physics-p2")["questions"]] == ["gen-0002"]
    assert review_apply.due_releases(KEY, banks, datetime.date(2999, 1, 10)) == []        # runs again: nothing to do


def test_release_due_command_releases_what_is_due_and_leaves_the_rest(setup, monkeypatch):
    import datetime
    cfg, data, tmp = setup
    reserve_both(cfg, data)
    review_apply.apply(cfg, data, [
        {"bank": "physics-p2", "id": "gen-0001", "action": "schedule", "use": "2999-01-10", "release": "2999-01-10"},
        {"bank": "physics-p2", "id": "gen-0002", "action": "schedule", "use": "2999-01-10", "release": "2999-02-01"},
    ], KEY)
    store.save(KEY, data)
    monkeypatch.setattr(store, "load_lock", lambda: vault.new_lock("a long staff password"))
    monkeypatch.setattr(review_apply.vault, "key_from_lock", lambda lock: KEY)
    monkeypatch.setattr(review_apply, "school_today", lambda: datetime.date(2999, 1, 10))
    monkeypatch.setattr(review_apply, "all_banks", lambda c: ["physics-p2"])
    assert review_apply.main(["--release-due"]) == 0
    assert [q["id"] for q in public(tmp)] == ["gen-0001"]
    assert [q["id"] for q in store.load_private(KEY, "physics-p2")["questions"]] == ["gen-0002"]
    assert review_apply.main(["--release-due"]) == 0                          # a second run changes nothing
    assert [q["id"] for q in public(tmp)] == ["gen-0001"]


def test_main_needs_exactly_one_of_request_or_release_due():
    with pytest.raises(SystemExit):
        review_apply.main([])
    with pytest.raises(SystemExit):
        review_apply.main(["--request", "x", "--release-due"])
