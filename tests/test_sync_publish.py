"""sync.publish (scripts/generator/sync.py): when another job pushes first, our change is made again on top of theirs, and the
NEW FILES we had made (such as the encrypted pictures of new variants, which apply() cannot make again) are not lost."""
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts" / "generator"))
import sync  # noqa: E402


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


@pytest.fixture
def repos(tmp_path, monkeypatch):
    origin = tmp_path / "origin.git"
    git(tmp_path, "init", "--quiet", "--bare", "-b", "main", str(origin))
    clones = {}
    for name in ("seed", "job", "other"):
        git(tmp_path, "clone", "--quiet", str(origin), str(tmp_path / name))
        for c in (["user.name", "t"], ["user.email", "t@example.com"]):
            git(tmp_path / name, "config", *c)
        clones[name] = tmp_path / name
    (clones["seed"] / "bank.txt").write_text("v1\n")
    git(clones["seed"], "add", "-A")
    git(clones["seed"], "commit", "--quiet", "-m", "seed")
    git(clones["seed"], "push", "--quiet", "origin", "HEAD:main")
    git(clones["job"], "pull", "--quiet", "origin", "main")
    git(clones["other"], "pull", "--quiet", "origin", "main")
    monkeypatch.chdir(clones["job"])
    return clones


def test_a_collision_keeps_the_new_files_the_job_made_earlier(repos, monkeypatch):
    job, other = repos["job"], repos["other"]
    (job / "pics").mkdir()
    (job / "pics" / "new-q1.enc").write_bytes(b"picture made while the job ran")       # not made again by apply()
    tries = []

    def apply():
        tries.append(1)
        (job / "bank.txt").write_text((job / "bank.txt").read_text().splitlines()[0] + f"+job{len(tries)}\n")
        if len(tries) == 1:                       # another job saves just before our first push
            (other / "bank.txt").write_text("v1+other\n")
            git(other, "commit", "--quiet", "-am", "other job")
            git(other, "push", "--quiet", "origin", "HEAD:main")

    sync.publish(apply, ["bank.txt", "pics"], "ours", branch="main", sleep=lambda s: None)
    assert len(tries) == 2, "one collision, one more try"
    git(job, "fetch", "--quiet", "origin", "main")
    assert git(job, "show", "origin/main:bank.txt") == "v1+other+job2\n", "built on the other job's version"
    assert git(job, "show", "origin/main:pics/new-q1.enc") == "picture made while the job ran", "and the picture is still saved"


def test_a_file_someone_else_saved_meanwhile_is_not_overwritten(repos):
    job, other = repos["job"], repos["other"]
    (job / "pics").mkdir()
    (job / "pics" / "same.enc").write_bytes(b"ours")
    tries = []

    def apply():
        tries.append(1)
        if len(tries) == 1:
            (other / "pics").mkdir()
            (other / "pics" / "same.enc").write_bytes(b"theirs")
            git(other, "add", "-A")
            git(other, "commit", "--quiet", "-m", "other job")
            git(other, "push", "--quiet", "origin", "HEAD:main")
        (job / "bank.txt").write_text(f"v{len(tries)}\n")

    sync.publish(apply, ["bank.txt", "pics"], "ours", branch="main", sleep=lambda s: None)
    git(job, "fetch", "--quiet", "origin", "main")
    assert git(job, "show", "origin/main:pics/same.enc") == "theirs"
