"""When the hourly tagging run (scripts/tag.py) finds nothing left to tag, it calls run() here to write a few draft
questions with Gemini instead, for the bank that needs them most.

  - Which bank: of the banks AI can write for, the one holding the fewest AI questions (drafts + released +
    reserved, as fill.have counts them). Ties go to the bank listed first in config.yaml.
  - Which topic: left to the generator, exactly like "Whatever the bank needs most" on the website
    (context.choose_targets): the syllabus section with the fewest questions per objective.
  - How much: settings under gemini: auto_generate: in config.yaml (questions per run, runs per day).

Drafts go into the encrypted draft bank and wait for a teacher's approval, as usual. These runs are marked
fill: "auto" in the draft bank's run log, so they don't use up the website's daily limit of generation runs.
The log shows counts only, never question text.
"""
import datetime
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import context  # noqa: E402
import fill  # noqa: E402
import generate  # noqa: E402
import store  # noqa: E402
import vault  # noqa: E402
from gemini import QuotaError  # noqa: E402

FILL_ID = "auto"


def settings(cfg):
    s = dict((cfg.get("gemini") or {}).get("auto_generate") or {})
    s.setdefault("enabled", False)
    s.setdefault("count", 8)
    s.setdefault("max_runs_per_day", 3)
    return s


def runs_today(data_store, today=None):
    today = today or datetime.date.today().isoformat()
    return [r for r in data_store["runs"] if r.get("fill") == FILL_ID and str(r.get("date", "")).startswith(today)]


def neediest_bank(cfg, key, data_store):
    """(bank id, AI questions it holds) for the bank with the fewest, or None if AI can't write for any yet."""
    best = None
    for bank_id in fill.ai_banks(cfg):
        try:
            context.load_bank_data(cfg, bank_id)       # skips banks with no questions or syllabus yet
        except context.NoData:
            continue
        n = fill.have(cfg, data_store, bank_id, store.load_private(key, bank_id)["questions"])
        if best is None or n < best[1]:
            best = (bank_id, n)
    return best


def run(cfg, push=False, key=None, make_engines=None):
    """Write one round of drafts. Returns how many were added (0 if skipped). Never raises for expected problems,
    so the tagging job still finishes cleanly."""
    s = settings(cfg)
    if not s["enabled"]:
        print("Writing new questions when tagging is finished is switched off (gemini: auto_generate: in config.yaml).")
        return 0
    try:
        key = key or vault.key_from_lock(store.load_lock())
    except (vault.BadRequest, SystemExit) as e:
        print(f"Can't open the draft bank, so no new questions this time ({e}).")
        return 0
    data_store = store.load(key)
    done = len(runs_today(data_store))
    if done >= int(s["max_runs_per_day"]):
        print(f"Already wrote new questions {done} time(s) today (the limit); nothing more until tomorrow.")
        return 0
    pick = neediest_bank(cfg, key, data_store)
    if not pick:
        print("No bank is ready for AI questions yet.")
        return 0
    bank_id, have = pick
    print(f"Writing up to {s['count']} draft question(s) for {bank_id}, the bank with the fewest AI questions "
          f"({have}).", flush=True)
    writer, reviewer, prices = (make_engines or generate.make_engines)(cfg["generator"], "gemini")
    private = store.load_private(key, bank_id)["questions"]
    request = {"bank": bank_id, "count": int(s["count"])}       # no section: whatever the bank needs most
    try:
        drafts, stats = generate.generate(cfg, request, writer, reviewer, data_store, private=private)
    except context.NoData as e:
        print(f"Couldn't write for {bank_id}: {e}")
        return 0
    except QuotaError as e:
        print(f"Gemini is busy or out of quota ({e}); the next run will try again.")
        return 0
    used = generate.usage([writer, reviewer], prices)
    if not drafts and used["calls"] == 0:
        return 0
    stamp, model = store.now(), getattr(writer, "model", "")
    for q in drafts:
        q.update({"engine": "gemini", "model": model, "created": stamp})
    record = {"date": stamp, "bank": bank_id, "engine": "gemini", "model": model, "fill": FILL_ID,
              "asked": sum(x["written"] for x in stats), "drafted": len(drafts), **used}
    generate.save_drafts(key, bank_id, drafts, record, push=push)
    print(f"Added {len(drafts)} draft(s) to {bank_id} for a teacher to review. {used['calls']} calls, "
          f"about ${used['usd']:.3f}.", flush=True)
    return len(drafts)
