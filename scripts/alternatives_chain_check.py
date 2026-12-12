"""Free check (no AI): how many long questions split into separate chains of dependent parts. Counts only, no question text.
Usage: python scripts/alternatives_chain_check.py [bank ...]"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alternatives import methods, patch_plan  # noqa: E402
from alternatives import structured_generate as sg  # noqa: E402
from common import bank_paths, load_config, load_json  # noqa: E402


def main(banks):
    cfg, out = load_config(), {}
    for bank in banks:
        paths, swapped = bank_paths(cfg, bank), None
        swapped = methods.swap_ids(cfg, bank)
        rows = []
        for qid, rec in load_json(paths["data"] / "enriched.json", {}).items():
            prep = sg.prepare(rec)
            if not prep or prep["class"] not in sg.ELIGIBLE or qid in swapped:
                continue
            ch = patch_plan.chains(prep)
            tot = sum(c["marks"] for c in ch) or 1
            rw = [c for c in ch if c["kind"] == "rewritable"]
            rows.append({"n": len(ch), "rw_n": len(rw), "share": sum(c["marks"] for c in rw) / tot,
                         "biggest": max(c["marks"] for c in ch) / tot, "fixed": sum(c["marks"] for c in ch if c["kind"] == "fixed") / tot,
                         "cls": prep["class"], "rw_biggest": max([c["marks"] for c in rw] or [0]) / tot})
        n = len(rows) or 1
        stats = {"questions": len(rows), "mean chains per question": round(sum(r["n"] for r in rows) / n, 1),
                 "one chain holds >=80% of the marks": sum(1 for r in rows if r["biggest"] >= 0.8),
                 "has 2+ separate rewritable chains": sum(1 for r in rows if r["rw_n"] >= 2),
                 "rewritable chains hold >=30% of marks": sum(1 for r in rows if r["share"] >= 0.3),
                 "rewritable chains hold >=50% of marks": sum(1 for r in rows if r["share"] >= 0.5),
                 "mean share of marks in rewritable chains": round(sum(r["share"] for r in rows) / n, 2),
                 "mean share in kept-picture (fixed) chains": round(sum(r["fixed"] for r in rows) / n, 2),
                 "whole question is one rewritable chain (nothing to split)": sum(1 for r in rows if r["rw_n"] == 1 and r["share"] >= 0.8)}
        out[bank] = stats
        print(bank, json.dumps(stats, indent=1))
    Path("pilot-reports/alternatives-chain-check.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:] or ["physics-p6", "chemistry-p6", "biology-p6"])
