"""Set up (or change) the staff password for the website's Generate questions and Draft bank tools.

Normally run by the workflow "0. Set up staff tools" (Actions tab), from two repository secrets:
  SITE_PASSWORD        the staff password
  GEN_DISPATCH_TOKEN   a fine-grained GitHub token that can only start workflows on this repository
and, only when changing the password, OLD_SITE_PASSWORD (the previous one, to re-encrypt the drafts).

It writes site/data/staff/lock.json (a password check and the token, encrypted with the password; nothing in it
reveals either) and the encrypted draft bank, re-encrypting any drafts already there.

You can also run it on your own computer: python scripts/staff_setup.py --ask   (prompts for everything).
"""
import argparse
import getpass
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "generator"))

from common import load_json, save_json  # noqa: E402

import store  # noqa: E402
import vault  # noqa: E402


def existing_drafts(passwords):
    """The current draft bank, opened with the first password that works (None if there is none yet)."""
    old_lock = load_json(store.LOCK)
    if not (old_lock and store.DRAFTS.exists()):
        return None
    for pw in passwords:
        if pw:
            try:
                return store.load(vault.key_from_lock(old_lock, pw))
            except vault.BadRequest:
                continue
    sys.exit("::error::The draft bank is encrypted with a different password. To change the password, add the "
             "old one as the repository secret OLD_SITE_PASSWORD and run this again (README).")


def setup(password, token, repo, ref, old_passwords=()):
    if len(password) < 10:
        sys.exit("::error::Use a staff password of at least 10 characters: anyone can download the encrypted files "
                 "and try passwords.")
    if not token:
        sys.exit("::error::A GitHub token is needed so the website can start the generate and review workflows "
                 "(secret GEN_DISPATCH_TOKEN, README).")
    drafts = existing_drafts([*old_passwords, password])
    lock = vault.new_lock(password, token, repo, ref)
    save_json(store.LOCK, lock)
    store.save(vault.key_from_lock(lock, password), drafts if drafts is not None else store.empty())
    n = sum(len(b["drafts"]) for b in (drafts or store.empty())["banks"].values())
    print(f"Staff tools set up for {repo} ({n} draft(s) kept).")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Set the staff password and GitHub token for the website.")
    ap.add_argument("--ask", action="store_true", help="type the passwords and token instead of using secrets")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "alexwa-alt/paper-2-builder"))
    ap.add_argument("--ref", default="main", help="branch the workflows run on")
    args = ap.parse_args(argv)
    if args.ask:
        old = getpass.getpass("Current staff password (Enter if there is none yet): ") if store.DRAFTS.exists() else ""
        password = getpass.getpass("New staff password: ")
        if getpass.getpass("Type it again: ") != password:
            sys.exit("The passwords don't match. Nothing was changed.")
        token = getpass.getpass("GitHub fine-grained token (Actions: read and write, this repository only): ").strip()
        setup(password, token, args.repo, args.ref, [old])
        print("Now set the repository secret SITE_PASSWORD to the same password, then commit and push.")
    else:
        setup(os.environ.get("SITE_PASSWORD", ""), os.environ.get("GEN_DISPATCH_TOKEN", "").strip(), args.repo,
              args.ref, [os.environ.get("OLD_SITE_PASSWORD", "")])


if __name__ == "__main__":
    main()
