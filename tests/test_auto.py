import auto
import fill
import store
import vault
from common import load_config
from conftest import FakeEngine
from test_fill import chem


def setup(tmp_path, monkeypatch):
    cfg = load_config()
    cfg["gemini"]["auto_generate"] = {"enabled": True, "count": 2, "max_runs_per_day": 2}
    cfg["generator"]["batch_size"] = 2
    monkeypatch.setattr(store, "STAFF", tmp_path)
    monkeypatch.setattr(store, "load_generated", lambda c, b: {"questions": []})
    lock = vault.new_lock("a-long-password", "tok", "x/y", "main")
    return cfg, vault.key_from_lock(lock, "a-long-password")


def engines():
    n = iter(range(1000))

    def make(gcfg, engine):
        assert engine == "gemini"
        w = FakeEngine([lambda c: {"questions": [chem(next(n)), chem(next(n))]} for _ in range(5)])
        r = FakeEngine([{"verdicts": [{"n": 1, "ok": True}, {"n": 2, "ok": True}]} for _ in range(5)])
        return w, r, [{"input": 0, "output": 0}]
    return make


def test_writes_for_the_neediest_bank_and_stops_at_the_daily_limit(tmp_path, monkeypatch, chemistry_p2_empty):
    cfg, key = setup(tmp_path, monkeypatch)
    # every bank but chemistry-p2 already holds plenty of AI questions
    monkeypatch.setattr(fill, "have", lambda c, d, b, p=(): 0 if b == "chemistry-p2" else 50)
    make = engines()
    assert auto.run(cfg, key=key, make_engines=make) >= 1
    data = store.load(key)
    assert data["banks"]["chemistry-p2"]["drafts"]
    assert all(b == "chemistry-p2" or not s["drafts"] for b, s in data["banks"].items())
    assert data["runs"][-1]["fill"] == "auto" and store.runs_today(data) == []   # not in the website's limit
    assert auto.run(cfg, key=key, make_engines=make) >= 1
    assert auto.run(cfg, key=key, make_engines=make) == 0                        # 2 runs a day
    assert len(auto.runs_today(store.load(key))) == 2


def test_switched_off_or_no_password_does_nothing(tmp_path, monkeypatch):
    cfg, key = setup(tmp_path, monkeypatch)
    cfg["gemini"]["auto_generate"]["enabled"] = False
    assert auto.run(cfg, key=key, make_engines=engines()) == 0
    cfg["gemini"]["auto_generate"]["enabled"] = True
    monkeypatch.delenv("SITE_PASSWORD", raising=False)
    assert auto.run(cfg, make_engines=engines()) == 0
