import json
import shutil
import subprocess
import time
from pathlib import Path

import pytest
import store
import vault

PASSWORD = "correct horse battery"


def test_lock_and_key():
    lock = vault.new_lock(PASSWORD, "ghp_token", "owner/repo")
    key = vault.key_from_lock(lock, PASSWORD)
    assert len(key) == 32
    with pytest.raises(vault.BadRequest):
        vault.key_from_lock(lock, "wrong password")
    assert "ghp_token" not in json.dumps(lock)


@pytest.fixture
def staff(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "STAFF", tmp_path / "data" / "staff")
    monkeypatch.setattr(store, "SITE_DIR", tmp_path)
    return tmp_path / "data" / "staff"


def test_store_round_trip(staff):
    key = vault.key_from_lock(vault.new_lock(PASSWORD), PASSWORD)
    data = store.empty()
    store.bank_store(data, "physics-p2")["drafts"].append({"id": store.new_id(data, "physics-p2"), "stem": "secret?"})
    store.save(key, data)
    assert all(b"secret" not in f.read_bytes() for f in staff.glob("**/*.enc"))
    back = store.load(key)
    assert back["banks"]["physics-p2"]["drafts"][0] == {"id": "gen-0001", "stem": "secret?"}
    assert back["banks"]["physics-p2"]["next"] == 2


def test_old_and_new_request_forms():
    key = vault.key_from_lock(vault.new_lock(PASSWORD), PASSWORD)
    body = {"kind": "review", "sent": time.time() * 1000, "groups": [{"bank": "b", "action": "approve",
                                                                      "ids": [f"gen-{i:04d}" for i in range(1500)]}]}
    v1, v2 = vault.seal_request(key, body, version=1), vault.seal_request(key, body)
    assert vault.open_request(key, v1, "review") == vault.open_request(key, v2, "review")
    assert len(v2) < 60000 < len(v1) * 3            # compressed: 1,500 decisions fit in one workflow input


def test_split_draft_bank_rewrites_only_what_changed(staff):
    key = vault.key_from_lock(vault.new_lock(PASSWORD), PASSWORD)
    data = store.empty()
    for sec in ("1.1", "1.1", "2.3"):
        d = {"id": store.new_id(data, "physics-p2"), "section": sec, "stem": "q"}
        store.bank_store(data, "physics-p2")["drafts"].append(d)
    store.save(key, data)
    files = {f.name: f.read_bytes() for f in staff.glob("drafts/physics-p2/*.enc")}
    assert set(files) == {"1.1.enc", "2.3.enc"}
    back = store.load(key)
    back["banks"]["physics-p2"]["drafts"] = [d for d in back["banks"]["physics-p2"]["drafts"] if d["section"] != "2.3"]
    store.save(key, back)
    after = {f.name: f.read_bytes() for f in staff.glob("drafts/physics-p2/*.enc")}
    assert after == {"1.1.enc": files["1.1.enc"]}          # untouched file kept byte for byte; empty one deleted
    assert [d["id"] for d in store.load(key)["banks"]["physics-p2"]["drafts"]] == ["gen-0001", "gen-0002"]


def test_old_single_file_draft_bank_is_moved(staff):
    key = vault.key_from_lock(vault.new_lock(PASSWORD), PASSWORD)
    old = {"version": 1, "banks": {"physics-p2": {"next": 4, "drafts": [{"id": "gen-0003", "section": "1.1"}]}},
           "notes": [{"reason": "too easy"}], "runs": [{"usd": 1}]}
    staff.mkdir(parents=True)
    store.legacy_path().write_bytes(vault.seal(key, json.dumps(old).encode()))      # the old, uncompressed form
    data = store.load(key)
    assert data["banks"]["physics-p2"]["next"] == 4 and data["notes"] == old["notes"]
    store.save(key, data)
    assert not store.legacy_path().exists() and store.load(key) == data


def test_requests():
    key = vault.key_from_lock(vault.new_lock(PASSWORD), PASSWORD)
    req = vault.seal_request(key, {"kind": "generate", "sent": time.time() * 1000, "bank": "physics-p2"})
    assert vault.open_request(key, req, "generate")["bank"] == "physics-p2"
    with pytest.raises(vault.BadRequest):
        vault.open_request(key, req, "review")
    old = vault.seal_request(key, {"kind": "generate", "sent": (time.time() - 3 * 86400) * 1000})
    with pytest.raises(vault.BadRequest):
        vault.open_request(key, old, "generate")
    other = vault.key_from_lock(vault.new_lock("another password"), "another password")
    with pytest.raises(vault.BadRequest):
        vault.open_request(other, req, "generate")


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_browser_and_python_agree(staff, tmp_path):
    lock = vault.new_lock(PASSWORD, "ghp_example", "owner/repo")
    staff.mkdir(parents=True, exist_ok=True)
    (staff / "lock.json").write_text(json.dumps(lock))
    key = vault.key_from_lock(lock, PASSWORD)
    data = store.empty()
    store.bank_store(data, "physics-p2")["drafts"].append({"id": "gen-0001", "stem": "Which is a vector?",
                                                           "section": "1.1"})
    store.bank_store(data, "physics-p4")["drafts"].append({"id": "gen-0001", "context": "A ball falls.",
                                                           "section": "1.2"})
    store.save(key, data)
    store.save_private(key, "physics-p2", {"questions": [{"id": "gen-0007", "status": "reserved",
                                                          "image": store.private_image_url("physics-p2", "gen-0007.png")}]})
    img = store.site_file(store.private_image_url("physics-p2", "gen-0007.png"))
    img.parent.mkdir(parents=True, exist_ok=True)
    img.write_bytes(vault.seal(key, b"\x89PNG fake image"))
    store.save(key, data)                      # after the private change: meta.enc lists the banks with private files
    # Job results: one published on the site (data/staff/...), two only in the repository (read through GitHub's API).
    published = tmp_path / "data" / "staff" / "builds"
    published.mkdir(parents=True, exist_ok=True)
    (published / "pub123.enc").write_bytes(vault.seal_json(key, {"order": ["published"]}))
    repo_only = tmp_path / "api" / "site" / "data" / "staff"
    (repo_only / "builds").mkdir(parents=True)
    (repo_only / "alternatives" / "results").mkdir(parents=True)
    (repo_only / "builds" / "abc123.enc").write_bytes(vault.seal_json(key, {"order": ["fresh"]}))
    (repo_only / "alternatives" / "results" / "alt123.enc").write_bytes(vault.seal_json(key, {"items": ["fresh"]}))
    (repo_only / "alternatives" / "images" / "physics-p4").mkdir(parents=True)
    (repo_only / "alternatives" / "physics-p4.enc").write_bytes(vault.seal_json(key, {"questions": {"fresh": 1}}))
    (repo_only / "alternatives" / "images" / "physics-p4" / "aaa-q1.enc").write_bytes(vault.seal(key, b"\x89PNG repo image"))
    (tmp_path / "data" / "staff" / "alternatives").mkdir(parents=True)
    (tmp_path / "data" / "staff" / "alternatives" / "chemistry-p4.enc").write_bytes(vault.seal_json(key, {"questions": {"old": 1}}))
    (tmp_path / "data" / "staff" / "alternatives" / "images" / "physics-p4").mkdir(parents=True)
    (tmp_path / "data" / "staff" / "alternatives" / "images" / "physics-p4" / "bbb-q1.enc").write_bytes(vault.seal(key, b"\x89PNG site image"))
    script = Path(__file__).with_name("vault_interop.mjs")
    out = subprocess.run(["node", str(script), str(tmp_path), PASSWORD, str(tmp_path / "api")], capture_output=True, text=True, check=True)
    result = json.loads(out.stdout)
    assert result["wrong"] is False and result["ok"] is True
    assert result["token"] == "ghp_example"
    assert result["drafts"]["banks"]["physics-p2"]["drafts"][0]["stem"] == "Which is a vector?"
    assert result["drafts"]["banks"]["physics-p4"]["drafts"][0]["context"] == "A ball falls."
    assert result["private"]["questions"][0]["status"] == "reserved"
    assert result["image"] == "\x89PNG fake image"
    got = result["results"]
    assert got["flakyTries"] == 2, "a busy site (503) is tried again, so the drafts still load"
    assert got["onlyInRepo"] == {"order": ["fresh"]}, "a result not yet published is read through GitHub's API"
    assert got["published"] == {"order": ["published"]}
    assert got["nowhere"] is None
    assert got["bank"] == {"questions": {"fresh": 1}}, "the variant bank is read from the repository, which is ahead of the site"
    assert got["bankPublishedOnly"] == {"questions": {"old": 1}}, "no repository copy: the published one"
    assert got["altBytes"] == "\x89PNG repo image" and got["altSiteBytes"] == "\x89PNG site image"
    assert got["rawCalls"] == ["site/data/staff/alternatives/images/physics-p4/aaa-q1.enc",
                               "site/data/staff/alternatives/images/physics-p4/bbb-q1.enc"], "extra-version images come from the raw host first"
    assert not any("images" in c["rel"] and "private" not in c["rel"] for c in got["apiCalls"]), "images never use the rate-limited API"
    assert got["altOnlyInRepo"] == {"items": ["fresh"]}
    paths = [c["rel"] for c in got["apiCalls"]]
    assert paths == ["site/data/staff/builds/abc123.enc", "site/data/staff/builds/zzz999.enc",
                     "site/data/staff/alternatives/results/alt123.enc", "site/data/staff/alternatives/physics-p4.enc",
                     "site/data/staff/alternatives/chemistry-p4.enc"], "the API is asked only when the site has no copy (banks: always)"
    assert all(c["auth"] == "Bearer ghp_example" and c["cache"] == "no-store" and c["ref"] == "main" for c in got["apiCalls"])
    assert result["resumedAfterLogout"] is False and result["resumed"] is True
    req = vault.open_request(key, result["sealed"], "review")
    assert req["decisions"] == [{"id": "gen-0001", "action": "reject"}]
    assert result["sealed"].startswith("2.")
    big = vault.open_request(key, result["sealedBig"], "review")
    assert len(big["groups"][0]["ids"]) == 1500
