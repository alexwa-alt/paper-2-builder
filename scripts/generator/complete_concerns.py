"""One-off repair: finish the AI reviewer's comments that were cut off in the draft bank (workflow 8).

Until PR #33, each reviewer concern was cut to 400 characters (and only six were kept) when a flagged draft was saved,
so a concern of exactly 400 characters is a truncated one. The full text was never stored. Instead of throwing those
drafts away, this sends each one to Claude, which reads the question and the reviewer's cut-off comment and writes the
rest of the comment.

What it does to a draft:
  - the cut-off concern is replaced by a completed one that begins with the original words, unchanged (a reply that
    does not start with them is refused and the original kept);
  - the draft gets "review_concerns_completed": [positions], and the Draft bank page marks those concerns as
    "completed by AI", so a teacher knows the ending is a reconstruction, not the reviewer's own words;
  - nothing else about the draft changes.
The log shows counts and cost only, never question text, because this repository is public.

Usage (keys: SITE_PASSWORD to open the draft bank, CLAUDE_API_KEY unless --dry-run):
  python scripts/generator/complete_concerns.py --dry-run                # how many drafts, no AI call, no changes
  python scripts/generator/complete_concerns.py --bank physics-p4 --limit 4 --push    # a small trial
  python scripts/generator/complete_concerns.py --push                   # everything
"""
import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import load_config  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402

import store  # noqa: E402
import vault  # noqa: E402
from generate import STRUCTURED_FIELDS, log, summary  # noqa: E402

CUT = 400            # the old cap on one concern's length
PER_CALL = 4         # drafts per Claude call

TASK = """A teacher is checking AI-written IGCSE exam questions. An AI reviewer wrote comments on each question
below, but its comments were CUT OFF after 400 characters when they were saved, so some end in the middle of a word or
sentence. The reviewer's full text is lost.

For each concern marked TRUNCATED, write the complete comment:
- It MUST begin with the exact text given, character for character, then carry on from where it stopped: finish the
  word or sentence and add any points that clearly follow. Never reword or shorten the part you were given.
- Work out what the reviewer was saying by reading the question, its mark scheme and the concerns around it. Redo any
  calculation it mentions. Only say what the question really shows; if you cannot tell how it continued, finish the
  sentence in the most modest way that fits and stop.
- Keep the added words short: usually one or two sentences, under 60 words. Name the part, as the reviewer did.
- If the given text already ends a complete sentence, return it unchanged.
Concerns not marked TRUNCATED are complete: they are only context.

QUESTIONS (JSON, numbered n; each has its concerns, numbered from 1)
$questions
"""


class Completed(BaseModel):
    concern: int = Field(description="Concern number as given (from 1)")
    full_text: str = Field(description="The complete comment, beginning with the exact text given")


class DraftCompleted(BaseModel):
    n: int = Field(description="Question number as given")
    concerns: list[Completed] = Field(default_factory=list, description="One entry per TRUNCATED concern")


class CompletedBatch(BaseModel):
    questions: list[DraftCompleted]


def cut_positions(draft):
    """Positions (from 0) of the concerns of a draft that were cut at the limit."""
    return [i for i, c in enumerate(draft.get("review_concerns") or []) if len(c) >= CUT]


def pending(draft):
    """Positions of the cut-off concerns that have not been completed yet."""
    return [i for i in cut_positions(draft) if i not in (draft.get("review_concerns_completed") or [])]


def candidates(data_store, bank=None):
    """[(bank_id, draft)] of drafts with a truncated concern that has not been completed yet."""
    out = []
    for bank_id, b in sorted(data_store["banks"].items()):
        if bank and bank_id != bank:
            continue
        for d in b["drafts"]:
            if pending(d):
                out.append((bank_id, d))
    return out


def numbered(drafts):
    """The drafts as compact JSON for the prompt, with their concerns marked TRUNCATED or complete."""
    lines = []
    for n, d in enumerate(drafts, 1):
        cut = set(pending(d))
        item = {"n": n, **{k: v for k, v in d.items() if k in STRUCTURED_FIELDS and k != "figures"},
                "concerns": [{"concern": i + 1, "status": "TRUNCATED" if i in cut else "complete", "text": c}
                             for i, c in enumerate(d.get("review_concerns") or [])]}
        if d.get("figures"):
            item["figures"] = d["figures"]
        lines.append(json.dumps(item, ensure_ascii=False, separators=(",", ":")))
    return "\n".join(lines)


def accept(draft, reply):
    """{position: completed text} from Claude's reply for one draft: only genuine completions (they begin with the
    original words and add something, and are for a concern that was cut)."""
    old = draft.get("review_concerns") or []
    cut = set(pending(draft))
    out = {}
    for c in reply.concerns:
        i = c.concern - 1
        text = c.full_text.strip()
        if i in cut and text.startswith(old[i].rstrip()) and len(text) > len(old[i].rstrip()):
            out[i] = text
    return out


def complete_batch(claude, batch):
    """[(bank_id, id, {position: (original, completed)})] for one call's drafts."""
    drafts = [d for _, d in batch]
    from string import Template
    reply = claude.ask([Template(TASK).substitute(questions=numbered(drafts))], CompletedBatch)
    by_n = {r.n: r for r in reply.questions}
    results = []
    for n, (bank_id, d) in enumerate(batch, 1):
        r = by_n.get(n)
        done = accept(d, r) if r else {}
        results.append((bank_id, d["id"], {i: (d["review_concerns"][i], t) for i, t in done.items()}))
    return results


def apply_results(data_store, results):
    """Put the completed concerns into the drafts. A concern is only replaced if it is still exactly as it was when
    sent (the draft may have been decided or changed since). Returns how many concerns were replaced."""
    n = 0
    for bank_id, draft_id, done in results:
        b = data_store["banks"].get(bank_id) or {}
        d = next((x for x in b.get("drafts") or [] if x.get("id") == draft_id), None)
        if not d:
            continue
        for i, (original, text) in done.items():
            concerns = d.get("review_concerns") or []
            if i < len(concerns) and concerns[i] == original:
                concerns[i] = text
                d["review_concerns_completed"] = sorted(set(d.get("review_concerns_completed") or []) | {i})
                n += 1
    return n


def save(key, results, push):
    def apply():
        data_store = store.load(key)
        apply_results(data_store, results)
        store.save(key, data_store)
    if push:
        import sync
        sync.publish(apply, [str(store.STAFF)], "Complete truncated AI reviewer comments (encrypted)")
    else:
        apply()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--bank", help="only this bank, e.g. physics-p4 (default: all)")
    ap.add_argument("--limit", type=int, help="at most this many drafts (for a trial)")
    ap.add_argument("--dry-run", action="store_true", help="count only: no AI call, no changes")
    ap.add_argument("--push", action="store_true", help="commit and push the draft bank (GitHub Actions only)")
    ap.add_argument("--save-every", type=int, default=10, help="save after this many calls, so a stopped run keeps its work")
    args = ap.parse_args(argv)

    cfg = load_config()
    key = vault.key_from_lock(store.load_lock())
    todo = candidates(store.load(key), args.bank)
    if args.limit:
        todo = todo[: args.limit]
    pieces = sum(len(pending(d)) for _, d in todo)
    log(f"{len(todo)} drafts with {pieces} truncated concerns to complete"
        + (f" (bank {args.bank})" if args.bank else ""))
    summary([f"Drafts to complete: **{len(todo)}** ({pieces} truncated concerns)"])
    if args.dry_run or not todo:
        return 0

    from claude import Claude
    c = cfg["generator"]["claude"]
    calls = -(-len(todo) // PER_CALL)
    claude = Claude(model=c["model"], effort=c.get("effort", "medium"), max_calls=calls + 5,
                    max_output_tokens=c.get("max_output_tokens", 32000), fallbacks=c.get("fallbacks", "default"))
    results, unsaved, replaced, skipped, failed = [], 0, 0, 0, 0
    for k in range(0, len(todo), PER_CALL):
        batch = todo[k:k + PER_CALL]
        try:
            got = complete_batch(claude, batch)
        except Exception as e:      # noqa: BLE001 - a bad call must not lose the others' work
            if type(e).__name__ == "QuotaError":
                log(f"::warning::Stopped early: {e}")
                break
            log(f"::warning::A call failed ({type(e).__name__}); its {len(batch)} drafts are left as they were.")
            failed += len(batch)
            continue
        results += got
        done = sum(len(r[2]) for r in got)
        replaced += done
        skipped += sum(len(pending(d)) for _, d in batch) - done
        unsaved += 1
        log(f"  drafts {k + 1}-{k + len(batch)} of {len(todo)}: completed {done} concerns")
        if unsaved >= args.save_every:
            save(key, results, args.push)
            results, unsaved = [], 0
    if results:
        save(key, results, args.push)
    cost = claude.cost(c.get("prices") or [{"input": 0, "output": 0}])
    log(f"Completed {replaced} concerns; left as they were (Claude's reply did not start with the original words, "
        f"or the call failed) {skipped}; calls {claude.calls}; about ${cost:.2f}")
    summary([f"Completed **{replaced}** concerns, left as they were **{skipped}**, failed calls covered "
             f"**{failed}** drafts. {claude.calls} calls, about ${cost:.2f}."])
    return 0


if __name__ == "__main__":
    sys.exit(main())
