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


def test_store_round_trip(tmp_path):
    key = vault.key_from_lock(vault.new_lock(PASSWORD), PASSWORD)
    data = store.empty()
    store.bank_store(data, "physics-p2")["drafts"].append({"id": store.new_id(data, "physics-p2"), "stem": "secret?"})
    store.save(key, data, tmp_path / "d.enc")
    assert b"secret" not in (tmp_path / "d.enc").read_bytes()
    back = store.load(key, tmp_path / "d.enc")
    assert back["banks"]["physics-p2"]["drafts"][0] == {"id": "gen-0001", "stem": "secret?"}
    assert back["banks"]["physics-p2"]["next"] == 2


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
def test_browser_and_python_agree(tmp_path):
    lock = vault.new_lock(PASSWORD, "ghp_example", "owner/repo")
    (tmp_path / "lock.json").write_text(json.dumps(lock))
    key = vault.key_from_lock(lock, PASSWORD)
    data = store.empty()
    store.bank_store(data, "physics-p2")["drafts"].append({"id": "gen-0001", "stem": "Which is a vector?"})
    store.save(key, data, tmp_path / "drafts.enc")
    script = Path(__file__).with_name("vault_interop.mjs")
    out = subprocess.run(["node", str(script), str(tmp_path), PASSWORD], capture_output=True, text=True, check=True)
    result = json.loads(out.stdout)
    assert result["wrong"] is False and result["ok"] is True
    assert result["token"] == "ghp_example"
    assert result["drafts"]["banks"]["physics-p2"]["drafts"][0]["stem"] == "Which is a vector?"
    assert result["resumedAfterLogout"] is False and result["resumed"] is True
    req = vault.open_request(key, result["sealed"], "review")
    assert req["decisions"] == [{"id": "gen-0001", "action": "reject"}]
