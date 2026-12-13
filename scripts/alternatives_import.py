"""Launcher: store valid variants from tests in the real variant bank (see alternatives/importer.py).
  python scripts/alternatives_import.py --bank physics-p4 --rows pilot-store.json --push
  python scripts/alternatives_import.py --reports --push        # the full pilot reports already in pilot-reports/
Needs SITE_PASSWORD (the staff password) in the environment, as workflow 9 does."""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "generator"))
sys.path.insert(0, str(HERE))

import store  # noqa: E402
import sync  # noqa: E402
import vault  # noqa: E402
from alternatives import importer, run  # noqa: E402
from common import load_config  # noqa: E402

REPORTS = HERE.parent / "pilot-reports"
# the full (not compact) pilot reports that hold variant text, and the bank each one was made for
KNOWN = {
    "physics-p4": ["alternatives-structured-pilot2.json", "alternatives-structured-pilot3.json", "alternatives-figures-pilot.json",
                   "alternatives-figures-pilot2.json", "alternatives-figures-pilot3.json", "alternatives-figures-pilot4.json"],
    "physics-p2": ["alternatives-pilot2.json", "alternatives-pilot3.json", "alternatives-smoke.json"],
}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--bank", default="physics-p4")
    ap.add_argument("--rows", help="a JSON file of pilot rows")
    ap.add_argument("--reports", action="store_true", help="every full report listed in KNOWN")
    ap.add_argument("--push", action="store_true", help="commit and push (GitHub Actions only)")
    args = ap.parse_args()
    cfg = load_config()
    key = vault.key_from_lock(store.load_lock())
    model = run.settings(cfg)["model"]
    jobs = []                                      # (bank, rows)
    if args.rows:
        jobs.append((args.bank, importer.load_rows(args.rows)))
    if args.reports:
        for bank in (cfg.get("alternatives") or {}).get("banks", []):
            names = list(KNOWN.get(bank, [])) + sorted(p.name for p in REPORTS.glob(f"alternatives-{bank}-trial*.json"))     # every full trial report of the bank
            rows = [r for n in dict.fromkeys(names) if (REPORTS / n).exists() for r in importer.load_rows(REPORTS / n)]
            jobs.append((bank, rows))
    if not jobs:
        sys.exit("Give --rows FILE or --reports.")

    def apply():
        total = 0
        for bank, rows in jobs:
            stored, skipped = importer.store_variants(key, cfg, bank, rows, model)
            total += stored
            print(f"{bank}: {stored} variant(s) stored from {len(rows)} question record(s); skipped: {skipped or 'none'}", flush=True)
        return total

    n = sync.publish(apply, ["site/data/staff"], "Store valid test variants in the variant bank") if args.push else apply()
    print(f"Stored {n} variant(s) in total.")


if __name__ == "__main__":
    main()
