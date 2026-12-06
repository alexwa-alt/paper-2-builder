"""Fill a question bank with AI-written drafts, round after round, until it holds a target number of questions
or a spending cap is reached. Started by the workflow "6. Fill a bank (staff)".

  python scripts/generator/fill.py --bank chemistry-p2 --target 1470 --max-usd 40 --engine claude --push
  python scripts/generator/fill.py --bank all --target 150 --max-usd 100 --engine claude --push

With --bank all it fills every bank AI can write for, one after another, each to the same target. The spending cap
and the job's time are shared by all of them; banks already at the target are skipped in seconds.

Each round writes ROUND questions with generate.generate() (batches, checks, review and repairs as usual), then
saves them to the encrypted draft bank (sync.py, so it never overwrites teachers' decisions made meanwhile). The
bank counts as full when its drafts plus its live released and reserved questions reach the target. Spending is added up from
the draft bank's run log (runs marked with this fill's id), so a restarted job carries on with the same cap.
Fill runs don't count towards the website's daily run limit. Drafts still need a teacher's approval.

The job stops before GitHub's 6-hour limit; the workflow then starts itself again while there is work and money left.
"""
import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import get_bank, load_config  # noqa: E402

import generate  # noqa: E402
import store  # noqa: E402
import vault  # noqa: E402
from gemini import QuotaError  # noqa: E402

STRUCTURED_ROUND = 12      # Paper 6 questions per round
ROUND = 48                 # questions per round (one save per round keeps the repository history small)
PAGES_EVERY_S = 30 * 60    # republish the site this often, so teachers can start approving


def have(cfg, data_store, bank_id, private=()):
    """Drafts, live released questions and reserved (staff-only) questions."""
    live = [q for q in store.load_generated(cfg, bank_id)["questions"] if q.get("status") == "live"]
    reserved = [q for q in private if q.get("status") == "reserved"]
    return len(store.bank_store(data_store, bank_id)["drafts"]) + len(live) + len(reserved)


def spent(data_store, fill_id):
    return sum(float(r.get("usd") or 0) for r in data_store["runs"] if r.get("fill") == fill_id)


def republish():
    if os.environ.get("GH_TOKEN"):
        subprocess.run(["gh", "workflow", "run", "pages.yml", "--ref", "main"], check=False)


def fill(cfg, key, bank_id, target, max_usd, engine, fill_id, hours, push=False, make_engines=None,
         clock=time.monotonic, on_round=None):
    """Returns "done" (target reached), "budget" (cap reached), "time" (out of time: start again) or "stopped"."""
    make_engines = make_engines or generate.make_engines
    gcfg = cfg["generator"]
    start = last_pages = clock()
    while True:
        data_store = store.load(key)
        private = store.load_private(key, bank_id)["questions"]
        n, usd = have(cfg, data_store, bank_id, private), spent(data_store, fill_id)
        print(f"{bank_id}: {n}/{target} questions (drafts + released + reserved); ${usd:.2f} of ${max_usd:.2f} spent.",
              flush=True)
        if n >= target:
            return "done"
        if usd >= max_usd:
            return "budget"
        if clock() - start > hours * 3600:
            return "time"
        if get_bank(cfg, bank_id)["kind"] == "mcq":
            count = min(ROUND, target - n)
            batches = len(generate.batch_sizes(count, int(gcfg.get("batch_size", 8))))
            round_gcfg = {**gcfg, "max_questions_per_run": count}
        else:                                    # structured: a few long questions per batch
            scfg = generate.structured_cfg(gcfg)
            count = min(STRUCTURED_ROUND, target - n)
            batches = len(generate.batch_sizes(count, int(scfg["batch_size"])))
            round_gcfg = {**gcfg, "structured": {**scfg, "max_questions_per_run": count}}
        round_cfg = {**cfg, "generator": {**round_gcfg, "max_calls_per_run": 3 * batches + 2}}
        writer, reviewer, prices = make_engines(round_cfg["generator"], engine)
        request = {"bank": bank_id, "count": count}
        try:
            drafts, stats = generate.generate(round_cfg, request, writer, reviewer, data_store, private=private)
        except QuotaError as e:
            print(f"::warning::{e}", flush=True)
            return "stopped"
        used = generate.usage([writer, reviewer], prices)
        stamp = store.now()
        model = getattr(writer, "model", "")
        for q in drafts:
            q.update({"engine": engine, "model": model, "created": stamp})
        run = {"date": stamp, "bank": bank_id, "engine": engine, "model": model, "fill": fill_id,
               "asked": sum(s["written"] for s in stats), "drafted": len(drafts), **used}
        generate.save_drafts(key, bank_id, drafts, run, push=push)
        print(f"  round: {len(drafts)} kept of {count}, {used['calls']} calls, ${used['usd']:.3f}", flush=True)
        if on_round:
            on_round(drafts, run)
        if not drafts and used["calls"] == 0:
            return "stopped"
        if push and clock() - last_pages > PAGES_EVERY_S:
            republish()
            last_pages = clock()


def ai_banks(cfg):
    """Every bank AI can write for: all multiple-choice banks and the structured ones listed in config.yaml."""
    structured = ((cfg.get("generator") or {}).get("structured") or {}).get("banks") or []
    return [f"{s}-{b}" for s, subj in cfg["subjects"].items() for b, bank in subj["banks"].items()
            if bank["kind"] == "mcq" or f"{s}-{b}" in structured]


def fill_many(cfg, key, bank_ids, target, max_usd, engine, fill_id, hours, push=False, clock=time.monotonic, **kw):
    """Fill banks in turn. Returns the overall result and each bank's result."""
    start, results = clock(), {}
    for bank_id in bank_ids:
        left = hours - (clock() - start) / 3600
        if left <= 0:
            return "time", results
        results[bank_id] = r = fill(cfg, key, bank_id, target, max_usd, engine, fill_id, left, push=push,
                                    clock=clock, **kw)
        if r in ("time", "budget"):
            return r, results
    return ("stopped" if "stopped" in results.values() else "done"), results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--bank", required=True, help='a bank id, or "all" for every bank AI can write for')
    ap.add_argument("--target", type=int, required=True, help="drafts + released questions to aim for")
    ap.add_argument("--max-usd", type=float, required=True, help="stop once this fill has spent this many dollars")
    ap.add_argument("--engine", choices=["gemini", "claude"], default="claude")
    ap.add_argument("--fill-id", required=True, help="the same id across restarts of one fill (the spending cap)")
    ap.add_argument("--hours", type=float, default=5.3, help="stop and hand over to a new job after this long")
    ap.add_argument("--push", action="store_true", help="commit and push after each round (GitHub Actions only)")
    args = ap.parse_args(argv)
    cfg = load_config()
    key = vault.key_from_lock(store.load_lock())
    banks = ai_banks(cfg) if args.bank == "all" else [args.bank]
    result, results = fill_many(cfg, key, banks, args.target, args.max_usd, args.engine, args.fill_id, args.hours,
                                push=args.push)
    if len(banks) > 1:
        print("Banks: " + ", ".join(f"{b} {r}" for b, r in results.items()), flush=True)
    messages = {"done": "The bank has reached its target.", "budget": "The spending cap is reached.",
                "time": "Out of time for this job: a new one will carry on.",
                "stopped": "Stopped: the AI service refused or ran out of quota (see above)."}
    if len(banks) > 1 and result == "done":
        messages["done"] = "Every bank has reached its target."
    print(messages[result], flush=True)
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"result={result}\n")
    with open(os.environ.get("GITHUB_STEP_SUMMARY", os.devnull), "a", encoding="utf-8") as f:
        f.write(f"### Fill {args.bank}: {messages[result]}\n")
    return 0 if result in ("done", "budget", "time") else 1


if __name__ == "__main__":
    sys.exit(main())
