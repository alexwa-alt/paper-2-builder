"""Apply teachers' decisions from the website's draft bank to the questions (run by review.yml).

The request (encrypted, vault.py) holds:
  {"kind": "review", "sent": ms, "decisions": [
      {"bank": "physics-p2", "id": "gen-0003", "action": "approve" | "reject" | "hide" | "restore",
       "reason": "...",                      # reject / hide: fed back to the writer as things to avoid
       "edit": {"stem", "options", "answer", "explanation", "table"}}]}   # approve only, optional

approve: the draft (with any small edits) is drawn as a PNG and added to the bank's public generated.json, so
         students see it; it leaves the draft bank.
reject:  the draft is deleted.
hide / restore: a released question is taken off the site or put back (it stays in generated.json).
"""
import argparse
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import bank_paths, get_bank, load_config  # noqa: E402

import render  # noqa: E402
import store  # noqa: E402
import vault  # noqa: E402

EDITABLE = ("stem", "options", "answer", "explanation", "table")


def apply_edit(draft, edit):
    """Copy a teacher's edits onto the draft, refusing anything that would break the question."""
    if not edit:
        return
    new = {k: edit[k] for k in EDITABLE if k in edit}
    if "options" in new:
        opts = [str(o).strip() for o in new["options"]]
        if len(opts) != 4 or not all(opts):
            raise ValueError("an edited question needs four non-empty options")
        new["options"] = opts
    if "answer" in new and new["answer"] not in ("A", "B", "C", "D"):
        raise ValueError("the answer must be A, B, C or D")
    if "stem" in new and not str(new["stem"]).strip():
        raise ValueError("the question text is empty")
    if "table" in new:
        new["table"] = [[str(c) for c in row] for row in new["table"] or [] if any(str(c).strip() for c in row)]
    draft.update(new)


def released_entry(cfg, draft):
    """The public generated.json entry for an approved draft (and its image on disk)."""
    bank_id = draft["bank"]
    paths = bank_paths(cfg, bank_id)
    image = paths["images"] / "gen" / f"{draft['id']}.png"
    w, h = render.save(draft, image, dpi=cfg.get("render_dpi", 200))
    text = draft["stem"] + "".join(f"\n{x} {o}" for x, o in zip("ABCD", draft["options"]))
    level = draft.get("level") if draft.get("level") in ("core", "extended") else "extended"
    return {
        "id": draft["id"], "image": f"{paths['image_prefix']}/gen/{draft['id']}.png", "w_mm": w, "h_mm": h,
        "chapter": draft["chapter"], "section": draft["section"], "levels": [level], "answer": draft["answer"],
        "status": "live", "generated": True, "engine": draft.get("engine", ""), "model": draft.get("model", ""),
        "created": draft.get("created", ""), "approved": store.now(), "explanation": draft.get("explanation", ""),
        "tag": {"status": "done", "subpoints": draft.get("subpoints") or [], "section_ok": True,
                "difficulty": draft.get("difficulty", 2),
                "type": "calculation" if draft.get("working") else "conceptual", "text": text},
    }


def apply(cfg, data_store, decisions):
    """Apply decisions; returns (counts, changed banks). Raises nothing for a single bad decision: it is skipped."""
    counts = {"approved": 0, "rejected": 0, "hidden": 0, "restored": 0, "skipped": 0}
    generated = {}
    changed = set()

    def gen(bank_id):
        if bank_id not in generated:
            get_bank(cfg, bank_id)                       # exits with a clear message for an unknown bank
            generated[bank_id] = store.load_generated(cfg, bank_id)
        return generated[bank_id]

    for d in decisions:
        bank_id, qid, action = d.get("bank", ""), d.get("id", ""), d.get("action", "")
        reason = str(d.get("reason") or "").strip()[:300]
        try:
            if action in ("approve", "reject"):
                drafts = store.bank_store(data_store, bank_id)["drafts"]
                draft = next((q for q in drafts if q["id"] == qid), None)
                if draft is None:
                    raise LookupError("not in the draft bank (already decided?)")
                if action == "approve":
                    apply_edit(draft, d.get("edit"))
                    entry = released_entry(cfg, draft)
                    g = gen(bank_id)
                    g["questions"] = [q for q in g["questions"] if q["id"] != qid] + [entry]
                    counts["approved"] += 1
                    changed.add(bank_id)
                else:
                    counts["rejected"] += 1
                    if reason:
                        data_store["notes"].append({"date": store.now(), "bank": bank_id, "reason": reason,
                                                    "stem": draft["stem"][:120]})
                drafts.remove(draft)
            elif action in ("hide", "restore"):
                g = gen(bank_id)
                q = next((x for x in g["questions"] if x["id"] == qid), None)
                if q is None:
                    raise LookupError("not a released question")
                q["status"] = "hidden" if action == "hide" else "live"
                counts["hidden" if action == "hide" else "restored"] += 1
                changed.add(bank_id)
                if action == "hide" and reason:
                    data_store["notes"].append({"date": store.now(), "bank": bank_id, "reason": reason,
                                                "stem": q["tag"]["text"][:120]})
            else:
                raise ValueError(f"unknown action {action!r}")
        except (LookupError, ValueError) as e:
            counts["skipped"] += 1
            print(f"::warning::Skipped a decision ({action} {qid}): {e}", flush=True)
    for bank_id in changed:
        store.save_generated(cfg, bank_id, generated[bank_id])
    return counts, changed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--request", required=True, help="encrypted request from the website")
    ap.add_argument("--push", action="store_true", help="commit and push the changes (GitHub Actions only)")
    args = ap.parse_args(argv)
    cfg = load_config()
    key = vault.key_from_lock(store.load_lock())
    try:
        req = vault.open_request(key, args.request, "review")
    except vault.BadRequest as e:
        sys.exit(f"::error::{e}")

    def run():
        data_store = store.load(key)
        result = apply(cfg, data_store, req.get("decisions") or [])
        store.save(key, data_store)
        return result
    if args.push:
        import sync
        counts, changed = sync.publish(run, ["site/data", "site/images"], "Apply staff decisions on AI questions")
    else:
        counts, changed = run()
    print(", ".join(f"{v} {k}" for k, v in counts.items()), flush=True)
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"changed={len(changed)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
