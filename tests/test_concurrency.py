"""15 teachers' "Send decisions" jobs saving at the same moment (PLAN-concurrency.md).

Each job runs in its own process and its own clone of a shared repository, and saves with sync.publish exactly as
workflow 5 does: fetch the newest version, apply its decisions, commit, push, and start again if another job pushed
first. Every job decides two drafts of its own plus one draft that all of them decide, as if colleagues clashed.
"""
import json
import subprocess
import sys
import textwrap
from pathlib import Path

import store
import vault
from conftest import ROOT, mcq

PASSWORD = "a long staff password"
JOBS = 15

WORKER = textwrap.dedent("""
    import json, sys, time
    from pathlib import Path
    sys.path[:0] = [sys.argv[1] + "/scripts", sys.argv[1] + "/scripts/generator"]
    import review_apply, store, sync, vault
    from common import load_config
    n = int(sys.argv[2])
    store.STAFF = Path("site/data/staff")
    store.LOCK = store.STAFF / "lock.json"
    key = vault.key_from_lock(store.load_lock(), sys.argv[3])
    decisions = [{"bank": "physics-p2", "id": f"gen-{i:04d}", "action": "reject"} for i in (2 * n + 1, 2 * n + 2)]
    decisions.append({"bank": "physics-p2", "id": "gen-0099", "action": "reject"})     # everyone's clash
    tries = []
    def run():
        tries.append(1)
        data = store.load(key)
        result = review_apply.apply(load_config(), data, decisions, key, ticket=f"job{n}")
        store.save(key, data)
        return result
    sync.publish(run, ["site/data"], f"job {n}", attempts=30, branch="main",
                 sleep=lambda s: time.sleep(s / 10))      # the real waits, ten times shorter
    print(json.dumps({"job": n, "tries": len(tries)}))
""")


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def test_fifteen_jobs_saving_at_once(tmp_path, monkeypatch):
    origin = tmp_path / "origin.git"
    git(tmp_path, "init", "--quiet", "--bare", "-b", "main", str(origin))
    seed = tmp_path / "seed"
    git(tmp_path, "clone", "--quiet", str(origin), str(seed))
    for c in (["user.name", "test"], ["user.email", "test@example.com"]):
        git(seed, "config", *c)

    # A draft bank with every draft the jobs will decide, encrypted like the real one.
    staff = seed / "site" / "data" / "staff"
    monkeypatch.setattr(store, "STAFF", staff)
    lock = vault.new_lock(PASSWORD)
    staff.mkdir(parents=True)
    (staff / "lock.json").write_text(json.dumps(lock))
    key = vault.key_from_lock(lock, PASSWORD)
    data = store.empty()
    for i in list(range(1, 2 * JOBS + 3)) + [99]:
        d = mcq(stem=f"Question {i}?")
        d.update({"id": f"gen-{i:04d}", "bank": "physics-p2", "section": f"1.{i % 4 + 1}", "chapter": 1})
        store.bank_store(data, "physics-p2")["drafts"].append(d)
    store.bank_store(data, "physics-p2")["next"] = 100
    store.save(key, data)
    git(seed, "add", "-A")
    git(seed, "commit", "--quiet", "-m", "seed")
    git(seed, "push", "--quiet", "origin", "main")

    script = tmp_path / "worker.py"
    script.write_text(WORKER)
    procs = []
    for n in range(JOBS):
        clone = tmp_path / f"job{n}"
        git(tmp_path, "clone", "--quiet", str(origin), str(clone))
        for c in (["user.name", f"job{n}"], ["user.email", "job@example.com"]):
            git(clone, "config", *c)
        procs.append(subprocess.Popen([sys.executable, str(script), str(ROOT), str(n), PASSWORD], cwd=clone,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
    results = []
    for p in procs:
        out, err = p.communicate(timeout=300)
        assert p.returncode == 0, err
        results.append(json.loads(out.strip().splitlines()[-1]))

    # Everything every job did is in the newest version: nothing was overwritten.
    final = tmp_path / "final"
    git(tmp_path, "clone", "--quiet", str(origin), str(final))
    monkeypatch.setattr(store, "STAFF", final / "site" / "data" / "staff")
    data = store.load(key)
    left = [d["id"] for d in data["banks"]["physics-p2"]["drafts"]]
    assert left == [f"gen-{2 * JOBS + 1:04d}", f"gen-{2 * JOBS + 2:04d}"]       # only the two nobody decided
    receipts = {r["ticket"]: r for r in data["receipts"]}
    assert len(receipts) == JOBS
    clash = [t for t, r in receipts.items() if "physics-p2/gen-0099" in r["applied"]]
    assert len(clash) == 1                                                       # the first job's decision stands
    for t, r in receipts.items():
        n = int(t[3:])
        mine = {f"physics-p2/gen-{2 * n + 1:04d}", f"physics-p2/gen-{2 * n + 2:04d}"}
        assert mine <= set(r["applied"])
        if t not in clash:
            assert r["skipped"] == [{"key": "physics-p2/gen-0099", "why": "decided",
                                     "detail": "not in the draft bank (already decided by someone else?)"}]
    tries = sorted(r["tries"] for r in results)
    print("save attempts per job:", tries)
    assert sum(tries) < JOBS * 6                                                 # retries stay modest
