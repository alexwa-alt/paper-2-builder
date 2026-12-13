"""Counts only (no question text): per variant bank, how many questions there are, how many can be rewritten, and how many of those hold at
least one usable variant. Needs SITE_PASSWORD (the staff password), as workflow 9 does. Run through workflow 9b with merge_from = count.
  python scripts/alternatives_bank_counts.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "generator"))
sys.path.insert(0, str(HERE))

import store  # noqa: E402
import vault  # noqa: E402
from alternatives import cache  # noqa: E402
from common import bank_paths, iter_banks, load_config, load_json  # noqa: E402


def main():
    cfg = load_config()
    key = vault.key_from_lock(store.load_lock())
    banks = (cfg.get("alternatives") or {}).get("banks", [])
    tot = {"questions": 0, "eligible": 0, "with": 0, "variants": 0}
    print("bank | questions | can be rewritten | hold a usable variant | variants (approved / unreviewed / retired) | from templates | out of date")
    for bank, info in iter_banks(cfg):
        if bank not in banks:
            continue
        p = bank_paths(cfg, bank)
        n = len(load_json(p["questions"], {"questions": []})["questions"])
        if info.get("kind") == "structured":
            elig = load_json(p["data"] / "alt_index.json", {"questions": {}})["questions"]      # {qid: fingerprint}
        else:
            elig = {qid: None for qid in load_json(p["data"] / "mcq_text.json", {})}            # checked text; the fingerprint is made in the browser
        book = cache.load(key, bank)
        have, st, tpl, stale, nvar = set(), {"approved": 0, "unreviewed": 0, "retired": 0}, 0, 0, 0
        for qid, rec in (book.get("questions") or {}).items():
            for v in rec.get("variants") or []:
                nvar += 1
                st[v.get("status") if v.get("status") in st else "unreviewed"] += 1
                if str((v.get("notes") or [""])[0]).startswith("parametric:"):
                    tpl += 1
                cur = elig.get(qid)
                if qid in elig and (cur is None or v.get("base") == cur) and v.get("status") != "retired":
                    have.add(qid)
                elif qid in elig and cur is not None and v.get("base") != cur:
                    stale += 1
        print(f"{bank} | {n} | {len(elig)} | {len(have)} | {nvar} ({st['approved']} / {st['unreviewed']} / {st['retired']}) | {tpl} | {stale}")
        tot["questions"] += n; tot["eligible"] += len(elig); tot["with"] += len(have); tot["variants"] += nvar
    print(f"TOTAL (alternatives-enabled banks) | {tot['questions']} | {tot['eligible']} | {tot['with']} | {tot['variants']}")


if __name__ == "__main__":
    main()
