"""Count draft-bank questions whose AI reviewer comments were cut short.

Before the fix, each reviewer concern was cut to 400 characters (and only six were kept), so any concern of exactly
400 characters is assumed truncated. Needs the staff password, read from SITE_PASSWORD or asked for (not echoed).
Prints counts only, never question text. Run from the repository root:  python scripts/count_truncated_concerns.py
"""
import getpass
import json
import os
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "generator"))
import store          # noqa: E402
import vault          # noqa: E402

LIMIT = 400           # the old cap on one concern's length
MAX_KEPT = 6          # the old cap on how many concerns were kept


def main():
    lock = json.loads((store.STAFF / "lock.json").read_text())
    password = os.environ.get("SITE_PASSWORD") or getpass.getpass("Staff password: ")
    key = vault.key_from_lock(lock, password)
    data = store.load(key)
    per_bank = Counter()
    flagged_total = truncated_total = at_limit_total = drafts_total = 0
    for bank_id, b in sorted(data["banks"].items()):
        for d in b["drafts"]:
            drafts_total += 1
            concerns = d.get("review_concerns") or []
            if not concerns:
                continue
            flagged_total += 1
            at_limit = sum(len(c) >= LIMIT for c in concerns)
            if at_limit:
                at_limit_total += 1
            if at_limit or len(concerns) >= MAX_KEPT:      # a full list of six may also have lost concerns
                truncated_total += 1
                per_bank[bank_id] += 1
    print(f"Drafts in the bank:                      {drafts_total}")
    print(f"Drafts with AI reviewer concerns:        {flagged_total}")
    print(f"  with a concern at the {LIMIT}-char limit:     {at_limit_total}   <- truncated comment")
    print(f"  with a concern at the limit OR 6 listed: {truncated_total}   <- possibly truncated")
    for bank_id, n in sorted(per_bank.items()):
        print(f"    {bank_id}: {n}")


if __name__ == "__main__":
    main()
