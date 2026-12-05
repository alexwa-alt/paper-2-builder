"""Set up (or change) the staff password for the website's Generate questions and Draft bank tools.

Run on your own computer, in the repository folder:
    python scripts/staff_setup.py

It asks for:
  - the staff password (also save it as the repository secret SITE_PASSWORD, exactly the same);
  - a fine-grained GitHub token that can only start workflows on this repository (README: "Generating questions").

It writes site/data/staff/lock.json: the password check and the token, encrypted with the password. Nothing in it
reveals the password or the token. If a draft bank already exists, it asks for the old password and re-encrypts the
drafts with the new one. Commit and push both files afterwards.
"""
import argparse
import getpass
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "generator"))

from common import load_json, save_json  # noqa: E402

import store  # noqa: E402
import vault  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description="Set the staff password and GitHub token for the website.")
    ap.add_argument("--repo", default="alexwa-alt/paper-2-builder", help="owner/name of this GitHub repository")
    ap.add_argument("--ref", default="main", help="branch the workflows run on")
    args = ap.parse_args(argv)

    old_lock = load_json(store.LOCK)
    drafts = None
    if old_lock and store.DRAFTS.exists():
        old = getpass.getpass("Current staff password (to re-encrypt the draft bank): ")
        try:
            drafts = store.load(vault.key_from_lock(old_lock, old))
        except vault.BadRequest:
            sys.exit("That is not the current password. Nothing was changed.")

    password = getpass.getpass("New staff password: ")
    if len(password) < 10:
        sys.exit("Use at least 10 characters: anyone can download the encrypted files and try passwords.")
    if getpass.getpass("Type it again: ") != password:
        sys.exit("The passwords don't match. Nothing was changed.")
    token = getpass.getpass("GitHub fine-grained token (Actions: read and write, this repository only): ").strip()
    if not token:
        sys.exit("A token is needed so the website can start the generate and review workflows.")

    lock = vault.new_lock(password, token, args.repo, args.ref)
    save_json(store.LOCK, lock)
    key = vault.key_from_lock(lock, password)
    store.save(key, drafts if drafts is not None else store.empty())
    print(f"Wrote {store.LOCK.relative_to(HERE.parent)} and {store.DRAFTS.relative_to(HERE.parent)}.")
    print("Now: 1) set the repository secret SITE_PASSWORD to the same password; 2) commit and push both files.")


if __name__ == "__main__":
    main()
