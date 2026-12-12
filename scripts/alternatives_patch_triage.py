"""Free triage report (no AI): how much of each long question could be rewritten part by part. Prints counts only, no question text.
Usage: python scripts/alternatives_patch_triage.py [bank ...]   (default: the three Paper 6 banks)"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alternatives import methods, patch_plan  # noqa: E402
from alternatives import structured_generate as sg  # noqa: E402
from common import bank_paths, load_config, load_json  # noqa: E402


def main(banks):
    cfg = load_config()
    out = {}
    for bank in banks:
        paths = bank_paths(cfg, bank)
        swapped = methods.swap_ids(cfg, bank)
        rows = []
        for qid, rec in load_json(paths["data"] / "enriched.json", {}).items():
            prep = sg.prepare(rec)
            if not prep or prep["class"] not in sg.ELIGIBLE or qid in swapped:
                continue
            p = patch_plan.plan(prep)
            rows.append((qid, prep["class"], p))
        n = len(rows)
        stats = {"questions": n,
                 **{f"patch>={t}%": sum(1 for _, _, p in rows if p["share"] * 100 >= t and p["patch"]) for t in (20, 30, 40, 60)},
                 "no patchable part": sum(1 for _, _, p in rows if not p["patch"]),
                 "mean share of marks": round(sum(p["share"] for _, _, p in rows) / max(n, 1), 3),
                 "by class (>=30%)": dict(Counter(c for _, c, p in rows if p["share"] >= 0.3)),
                 "reasons parts stay": dict(Counter(r for _, _, p in rows for r in p["why"].values()))}
        out[bank] = stats
        print(bank, json.dumps(stats, indent=1))
    Path("pilot-reports/alternatives-patch-triage.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:] or ["physics-p6", "chemistry-p6", "biology-p6"])
