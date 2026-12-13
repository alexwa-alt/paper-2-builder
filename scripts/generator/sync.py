"""Save changes to the repository from a GitHub Actions job without overwriting another job's changes.

Several jobs change the encrypted draft bank (Generate, Apply staff decisions, Fill a bank), and the draft bank is
one encrypted file, so git cannot merge two versions of it. Instead each job saves like this: fetch the newest
main branch, make its change on top of it (apply), commit, push; if another job pushed first, start again from
the new main. apply must therefore rebuild the whole change from the files on disk each time it is called.

Only used with --push (in GitHub Actions): it resets the working copy to origin/main.
"""
import os
import random
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ATTEMPTS = 8


def git(*args, check=True):
    return subprocess.run(["git", *args], check=check, capture_output=True, text=True)


def current_branch():
    """The branch the workflow runs on (main, or a throwaway branch for a rehearsal)."""
    return os.environ.get("GITHUB_REF_NAME") or "main"


def _new_files_of_last_commit():
    """The files our last (rejected) commit added: new files that exist nowhere else. A hard reset to origin deletes them from
    the disk, and apply() cannot make them again (they are made while the job runs, like the encrypted images of new variants)."""
    out = git("diff", "--name-only", "-z", "--diff-filter=A", "HEAD~1", "HEAD", check=False).stdout
    return [n for n in out.split("\0") if n]


def publish(apply, paths, message, attempts=ATTEMPTS, branch=None, sleep=time.sleep):
    """Run apply() on the newest origin/<branch>, commit paths and push. Returns what apply() returned."""
    branch = branch or current_branch()
    committed = False
    for attempt in range(1, attempts + 1):
        git("fetch", "--quiet", "origin", branch)
        kept = None
        if committed:                       # a rejected commit of ours is about to be dropped: keep the new files it holds
            kept = Path(tempfile.mkdtemp(prefix="publish-keep-"))
            names = [n for n in _new_files_of_last_commit() if Path(n).is_file()]
            for n in names:
                (kept / n).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(n, kept / n)
        git("reset", "--quiet", "--hard", f"origin/{branch}")
        if kept is not None:
            for n in names:
                if not Path(n).exists():    # someone else may have saved the same file meanwhile: theirs stays
                    Path(n).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(kept / n, n)
            shutil.rmtree(kept, ignore_errors=True)
        result = apply()
        git("add", "-A", *paths)
        if git("diff", "--staged", "--quiet", check=False).returncode == 0:
            print("Nothing to save.", flush=True)
            return result
        git("commit", "--quiet", "-m", message)
        committed = True
        if git("push", "--quiet", "origin", f"HEAD:{branch}", check=False).returncode == 0:
            return result
        print(f"Someone else saved first; trying again ({attempt}/{attempts}).", flush=True)
        sleep(2 + random.random() * min(5 * attempt, 30))     # spread out jobs that collided
    raise SystemExit("::error::Could not save the changes: the repository kept changing. Try again.")
