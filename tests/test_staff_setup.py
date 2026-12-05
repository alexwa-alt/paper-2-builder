import pytest
import staff_setup
import store
import vault


@pytest.fixture
def paths(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "LOCK", tmp_path / "lock.json")
    monkeypatch.setattr(store, "DRAFTS", tmp_path / "drafts.enc")
    return tmp_path


def drafts_with(password, n):
    key = vault.key_from_lock(store.load_lock(), password)
    data = store.load(key)
    for _ in range(n):
        store.bank_store(data, "physics-p2")["drafts"].append({"id": store.new_id(data, "physics-p2")})
    store.save(key, data)


def test_first_setup_from_secrets(paths, monkeypatch):
    monkeypatch.setenv("SITE_PASSWORD", "first password")
    monkeypatch.setenv("GEN_DISPATCH_TOKEN", "ghp_one")
    staff_setup.main(["--repo", "owner/repo"])
    lock = store.load_lock()
    assert lock["repo"] == "owner/repo" and "ghp_one" not in (paths / "lock.json").read_text()
    assert store.load(vault.key_from_lock(lock, "first password"))["banks"] == {}


def test_new_token_keeps_drafts(paths):
    staff_setup.setup("first password", "ghp_one", "o/r", "main")
    drafts_with("first password", 2)
    staff_setup.setup("first password", "ghp_two", "o/r", "main")
    data = store.load(vault.key_from_lock(store.load_lock(), "first password"))
    assert len(data["banks"]["physics-p2"]["drafts"]) == 2


def test_password_change_needs_the_old_password(paths):
    staff_setup.setup("first password", "ghp_one", "o/r", "main")
    drafts_with("first password", 1)
    with pytest.raises(SystemExit) as e:
        staff_setup.setup("second password", "ghp_one", "o/r", "main")
    assert "OLD_SITE_PASSWORD" in str(e.value)
    staff_setup.setup("second password", "ghp_one", "o/r", "main", ["first password"])
    data = store.load(vault.key_from_lock(store.load_lock(), "second password"))
    assert len(data["banks"]["physics-p2"]["drafts"]) == 1


def test_refuses_short_password_or_missing_token(paths):
    with pytest.raises(SystemExit):
        staff_setup.setup("short", "ghp", "o/r", "main")
    with pytest.raises(SystemExit):
        staff_setup.setup("long enough password", "", "o/r", "main")
