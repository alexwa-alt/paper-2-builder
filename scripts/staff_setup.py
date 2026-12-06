"""Set up (or change) the staff password for the website's Generate questions and Draft bank tools.

Normally run by the workflow "0. Set up staff tools" (Actions tab), from two repository secrets:
  SITE_PASSWORD        the staff password
  GEN_DISPATCH_TOKEN   a fine-grained GitHub token that can only start workflows on this repository
and, only when changing the password, OLD_SITE_PASSWORD (the previous one, to re-encrypt the staff files).

It writes site/data/staff/lock.json (a password check and the token, encrypted with the password; nothing in it
reveals either) and the encrypted draft bank, re-encrypting any drafts already there. With a new password it also
re-encrypts the private (reserved and hidden) questions and their images. Finally it moves any question still
marked hidden in a public generated.json into the private store.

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

from common import load_config, load_json, save_json  # noqa: E402

import store  # noqa: E402
import vault  # noqa: E402


def has_staff_files():
    return (store.legacy_path().exists() or (store.drafts_dir() / "meta.enc").exists()
            or bool(store.private_banks()))


def existing(passwords):
    """(key, draft bank) opened with the first password that works, or (None, None) if there is nothing yet."""
    old_lock = load_json(store.LOCK)
    if not (old_lock and has_staff_files()):
        return None, None
    for pw in passwords:
        if pw:
            try:
                key = vault.key_from_lock(old_lock, pw)
                return key, store.load(key)
            except vault.BadRequest:
                continue
    sys.exit("::error::The staff files are encrypted with a different password. To change the password, add the "
             "old one as the repository secret OLD_SITE_PASSWORD and run this again (README).")


def setup(password, token, repo, ref, old_passwords=(), move_hidden=True):
    if len(password) < 10:
        sys.exit("::error::Use a staff password of at least 10 characters: anyone can download the encrypted files "
                 "and try passwords.")
    if not token:
        sys.exit("::error::A GitHub token is needed so the website can start the generate and review workflows "
                 "(secret GEN_DISPATCH_TOKEN, README).")
    old_key, drafts = existing([*old_passwords, password])
    lock = vault.new_lock(password, token, repo, ref)
    save_json(store.LOCK, lock)
    key = vault.key_from_lock(lock, password)
    private = store.reencrypt_private(old_key, key) if old_key else 0
    moved = 0
    if move_hidden:
        cfg = load_config()
        banks = [f"{s}-{b}" for s, subj in cfg["subjects"].items() for b in subj["banks"]]
        moved = store.move_hidden(cfg, key, banks)
    # Last, so its list of private banks is up to date. A new salt means a new key even for the same password:
    # write every draft file again.
    for f in store.drafts_dir().glob("**/*.enc"):
        f.unlink()
    store.save(key, drafts if drafts is not None else store.empty())
    n = sum(len(b["drafts"]) for b in (drafts or store.empty())["banks"].values())
    print(f"Staff tools set up for {repo} ({n} draft(s) kept, {private} bank(s) of private questions kept"
          f"{f', {moved} hidden question(s) made private' if moved else ''}).")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Set the staff password and GitHub token for the website.")
    ap.add_argument("--ask", action="store_true", help="type the passwords and token instead of using secrets")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "alexwa-alt/paper-2-builder"))
    ap.add_argument("--ref", default="main", help="branch the workflows run on")
    args = ap.parse_args(argv)
    if args.ask:
        old = getpass.getpass("Current staff password (Enter if there is none yet): ") if has_staff_files() else ""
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
