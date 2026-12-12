"""Merge the variant bank of another git revision into the bank here (needs SITE_PASSWORD, as workflow 9 does).
  python scripts/alternatives_merge_banks.py --from REV --banks physics-p4,physics-p2 --push
Two branches that both changed the encrypted bank file cannot be merged by git; this adds the other side's variants by id."""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "generator"))
sys.path.insert(0, str(HERE))

import store  # noqa: E402
import sync  # noqa: E402
import vault  # noqa: E402
from alternatives import cache, importer  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--from", dest="rev", required=True, help="a git revision that holds the other bank files")
    ap.add_argument("--banks", default="physics-p4,physics-p2")
    ap.add_argument("--push", action="store_true")
    args = ap.parse_args()
    key = vault.key_from_lock(store.load_lock())
    others = {}
    for bank in args.banks.split(","):
        rel = cache.path(bank).resolve().relative_to(HERE.parent).as_posix()
        blob = subprocess.run(["git", "show", f"{args.rev}:{rel}"], capture_output=True, cwd=HERE.parent)
        if blob.returncode:
            print(f"{bank}: not in {args.rev}, skipped")
            continue
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "bank.enc"
            f.write_bytes(blob.stdout)
            others[bank] = store.read_sealed(key, f, None) or cache.empty()

    def apply():
        total = 0
        for bank, other in others.items():
            n = importer.merge_book(key, bank, other)
            print(f"{bank}: {n} variant(s) added from {args.rev}", flush=True)
            total += n
        return total

    n = sync.publish(apply, ["site/data/staff"], "Merge variant banks") if args.push else apply()
    print(f"Added {n} variant(s) in total.")


if __name__ == "__main__":
    main()
