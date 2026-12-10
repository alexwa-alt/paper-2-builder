"""Apply teachers' decisions from the website to the AI-written questions (run by review.yml).

The request (encrypted, vault.py) holds:
  {"kind": "review", "sent": ms,
   "groups": [{"bank": "physics-p2", "action": "approve", "ids": ["gen-0003", "gen-0004"]}],   # many at once
   "decisions": [                                                                            # one at a time
      {"bank": "physics-p2", "id": "gen-0003", "action": "...",
       "reason": "...",                      # reject / hide / remove: fed back to the writer as things to avoid
       "edit": {"stem", "options", "answer", "explanation", "table"}}]}   # approve / reserve only, optional
       (a structured draft's edit: {"context", "table", "parts": [{"text", "marks", "mark_points"}, ...]})

Drafts:
  approve (release): drawn as images and added to the bank's public generated.json, so students see it.
  reserve:           drawn as images and kept ENCRYPTED in the private store, for staff only (unseen tests).
  reject:            deleted.
Released questions:
  hide:              taken off the site: moved into the private store (images encrypted, public copies deleted).
Private questions:
  restore:           a hidden question goes back on the site.
  release:           a reserved question is released to students (one way: it can never be made private again,
                     because the repository's history keeps every public file).
  remove:            a reserved or hidden question is deleted.
  schedule:          a teacher exported a test containing a reserved question: the date they plan to use it
                     ("use") and, optionally, the date it should be released to students ("release"), both
                     YYYY-MM-DD. A release date that has already arrived releases the question at once. Otherwise
                     the daily workflow 7 (release_due below) releases it once its date comes. An earlier release
                     date, set by anyone, is never pushed back by a later one.

Many teachers may send at once (PLAN-concurrency.md). sync.py then retries the whole change on top of whatever
the others saved, so the slow part, drawing images, happens once before the first try (predraw) and each try reuses
the drawings. Each job also leaves a receipt in the draft bank (store.py) listing which of its decisions were
applied and which were skipped and why, so the website can tell the teacher exactly what happened.
"""
import argparse
import copy
import datetime
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import bank_paths, get_bank, load_config  # noqa: E402

import context  # noqa: E402
import render  # noqa: E402
import store  # noqa: E402
import textversion  # noqa: E402
import vault  # noqa: E402

SCHOOL_TZ = "Asia/Bangkok"      # "today" for release dates is the school's date, not UTC's
EDITABLE = ("stem", "options", "answer", "explanation", "table")


def apply_structured_edit(draft, edit):
    """A structured draft's edits: the context, Table 1, and each part's text, marks and mark points (matched by
    position; labels, answer spaces and figures stay as written)."""
    if "context" in edit:
        if not str(edit["context"]).strip():
            raise ValueError("the question's opening text is empty")
        draft["context"] = str(edit["context"]).strip()
    if "table" in edit:
        rows = [[str(c) for c in row] for row in edit["table"] or []]
        if len({len(r) for r in rows}) > 1:
            raise ValueError("every table row needs the same number of cells")
        draft["table"] = rows
    for part, new in zip(draft["parts"], edit.get("parts") or []):
        if "text" in new:
            if not str(new["text"]).strip():
                raise ValueError(f"part {part['label']} has no text")
            part["text"] = str(new["text"]).strip()
        if "mark_points" in new:
            part["mark_points"] = [str(m).strip() for m in new["mark_points"] if str(m).strip()]
        if "marks" in new:
            part["marks"] = int(new["marks"])
        if part["marks"] < 1 or part["marks"] != len(part["mark_points"]):
            raise ValueError(f"part {part['label']}: the marks must equal the number of mark points")


def apply_edit(draft, edit):
    """Copy a teacher's edits onto the draft, refusing anything that would break the question."""
    if not edit:
        return
    if "parts" in draft:
        return apply_structured_edit(draft, edit)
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


def structured_entry(cfg, draft):
    """The generated.json entry for an approved structured draft: question pages and mark scheme pages drawn like
    the extracted past-paper ones, so the site and its PDF builder show it with no changes."""
    paths = bank_paths(cfg, draft["bank"])
    pages, ms = render.save_structured(draft, paths["images"] / "gen", draft["id"], f"{paths['image_prefix']}/gen",
                                       dpi=cfg.get("render_dpi", 200))
    marks = sum(p["marks"] for p in draft["parts"])
    text = draft.get("summary") or draft["context"]
    section, chapter = context.bank_section(cfg, draft["bank"], draft["section"], draft["chapter"])
    return {
        "id": draft["id"], "pages": pages, "ms": ms, "ms_status": "ok",
        "chapter": chapter, "section": section, "levels": [], "answer": None,
        **({"syllabus_section": draft["section"]} if section != draft["section"] else {}),
        "status": "live", "generated": True, "engine": draft.get("engine", ""), "model": draft.get("model", ""),
        "created": draft.get("created", ""), "approved": store.now(),
        "tag": {"status": "done", "subpoints": draft.get("subpoints") or [], "section_ok": True,
                "difficulty": draft.get("difficulty", 2), "marks": marks,
                ("types" if get_bank(cfg, draft["bank"]).get("focus") == "theory" else "skills"): draft.get("skills") or [],
                "text": f"{text} {draft['context']}"[:900]},
        # the whole question as text (not cut at 900 characters), in the same shape as enriched.json: read by the AI
        # paper builder (scripts/aibuild/)
        "text_version": textversion.text_version(draft),
    }


# Drawings already made in this job: (image folder, bank, id, the draft as JSON) -> (entry, {image path: PNG bytes}).
DRAWN = {}


def released_entry(cfg, draft):
    """The public generated.json entry for an approved draft (and its images on disk). A draft drawn earlier in the
    same job is not drawn again: its images are written back from memory (a retry starts from a clean copy)."""
    folder = bank_paths(cfg, draft["bank"])["images"] / "gen"            # where render.py writes the images
    k = (str(folder), draft["bank"], draft["id"], json.dumps(draft, sort_keys=True, ensure_ascii=False))
    if k in DRAWN:
        entry, files = DRAWN[k]
        for path, data in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        entry = copy.deepcopy(entry)
        entry["approved"] = store.now()
        return entry
    entry = draw_entry(cfg, draft)
    files = {folder / Path(img["image"]).name: (folder / Path(img["image"]).name).read_bytes()
             for img in store.entry_images(entry)}
    DRAWN[k] = (copy.deepcopy(entry), files)
    return entry


def predraw(cfg, data_store, decisions):
    """Draw every draft that will be released or reserved, before the first save attempt. Returns how many."""
    n = 0
    for d in decisions:
        if d.get("action") not in ("approve", "reserve"):
            continue
        draft = next((x for x in store.bank_store(data_store, d.get("bank", ""))["drafts"] if x["id"] == d.get("id")), None)
        if draft is None:
            continue
        try:
            draft = copy.deepcopy(draft)
            apply_edit(draft, d.get("edit"))
            released_entry(cfg, draft)
            n += 1
        except Exception as e:  # noqa: BLE001 - apply() reports the problem properly later
            print(f"Could not draw {d.get('id')} in advance: {e}", flush=True)
    return n


def draw_entry(cfg, draft):
    if "parts" in draft:
        return structured_entry(cfg, draft)
    bank_id = draft["bank"]
    paths = bank_paths(cfg, bank_id)
    image = paths["images"] / "gen" / f"{draft['id']}.png"
    w, h = render.save(draft, image, dpi=cfg.get("render_dpi", 200))
    text = draft["stem"]
    if draft.get("table"):       # the table's values are part of the question: the AI paper builder reads this text
        text += "\n" + "\n".join(" | ".join(str(c) for c in row) for row in draft["table"])
    text += "".join(f"\n{x} {o}" for x, o in zip("ABCD", draft["options"]))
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


DRAFT_ACTIONS = ("approve", "reserve", "reject")
COUNT_NAMES = {"approve": "released", "reserve": "reserved", "reject": "rejected", "hide": "hidden",
               "restore": "restored", "release": "released", "remove": "removed", "schedule": "scheduled"}


def school_today():
    from zoneinfo import ZoneInfo
    return datetime.datetime.now(ZoneInfo(SCHOOL_TZ)).date()


def parse_date(value, what):
    """A YYYY-MM-DD string as a date; ValueError (so the decision is skipped) for anything else."""
    try:
        return datetime.date.fromisoformat(str(value))
    except ValueError:
        raise ValueError(f"{what} is not a date (YYYY-MM-DD)") from None


def expand(req):
    """The request's decisions as one list: grouped ones (no reason or edit) first, then the individual ones."""
    out = []
    for g in req.get("groups") or []:
        out += [{"bank": g.get("bank", ""), "id": qid, "action": g.get("action", "")} for qid in g.get("ids") or []]
    return out + list(req.get("decisions") or [])


def note(data_store, bank_id, reason, text):
    if reason:
        data_store["notes"].append({"date": store.now(), "bank": bank_id, "reason": reason, "stem": text[:120]})


def entry_text(q):
    return (q.get("tag") or {}).get("text") or ""


def apply(cfg, data_store, decisions, key=None, ticket=""):
    """Apply decisions; returns (counts, changed banks). Raises nothing for a single bad decision: it is skipped.
    key: the staff key, needed for anything that touches the private store (reserve, hide and the rest).
    ticket: the website's reference for this job; a receipt of what happened is added to data_store under it.
    A skipped decision's "why" is "decided" when the question had already been decided (by a colleague, or by an
    earlier send) and "error" otherwise, with the message in "detail"."""
    counts = {"released": 0, "reserved": 0, "rejected": 0, "hidden": 0, "restored": 0, "removed": 0, "scheduled": 0,
              "skipped": 0}
    applied, skipped = [], []
    generated, private = {}, {}
    changed, changed_private = set(), set()

    def gen(bank_id):
        if bank_id not in generated:
            get_bank(cfg, bank_id)                       # exits with a clear message for an unknown bank
            generated[bank_id] = store.load_generated(cfg, bank_id)
        return generated[bank_id]

    def priv(bank_id):
        if key is None:
            raise ValueError("the private store needs the staff key")
        if bank_id not in private:
            get_bank(cfg, bank_id)
            private[bank_id] = store.load_private(key, bank_id)
        return private[bank_id]

    def find(questions, qid):
        return next((x for x in questions if x["id"] == qid), None)

    def release_private(bank_id, p, q):
        """Move a reserved question out of the private store `p` into the bank's public questions."""
        p["questions"].remove(q)
        changed_private.add(bank_id)
        store.to_public(key, q)
        q["released"] = store.now()
        g = gen(bank_id)
        g["questions"] = [x for x in g["questions"] if x["id"] != q["id"]] + [q]
        changed.add(bank_id)

    for d in decisions:
        bank_id, qid, action = d.get("bank", ""), d.get("id", ""), d.get("action", "")
        reason = str(d.get("reason") or "").strip()[:300]
        try:
            if action in DRAFT_ACTIONS:
                drafts = store.bank_store(data_store, bank_id)["drafts"]
                draft = find(drafts, qid)
                if draft is None:
                    raise LookupError("not in the draft bank (already decided by someone else?)")
                if action == "reject":
                    note(data_store, bank_id, reason,
                         draft.get("stem") or draft.get("summary") or draft.get("context") or "")
                else:
                    p = priv(bank_id) if action == "reserve" else None
                    apply_edit(draft, d.get("edit"))
                    entry = released_entry(cfg, draft)
                    if action == "approve":
                        g = gen(bank_id)
                        g["questions"] = [q for q in g["questions"] if q["id"] != qid] + [entry]
                        changed.add(bank_id)
                    else:
                        store.to_private(key, bank_id, entry, "reserved")
                        p["questions"] = [q for q in p["questions"] if q["id"] != qid] + [entry]
                        changed_private.add(bank_id)
                drafts.remove(draft)
            elif action == "hide":
                g = gen(bank_id)
                q = find(g["questions"], qid)
                if q is None:
                    raise LookupError("not a question on the site")
                p = priv(bank_id)
                store.to_private(key, bank_id, q, "hidden")
                g["questions"].remove(q)
                p["questions"] = [x for x in p["questions"] if x["id"] != qid] + [q]
                changed.add(bank_id)
                changed_private.add(bank_id)
                note(data_store, bank_id, reason, entry_text(q))
            elif action == "schedule":
                p = priv(bank_id)
                q = find(p["questions"], qid)
                if q is None or q.get("status") != "reserved":
                    raise LookupError("not a reserved question (already released?)")
                use = parse_date(d.get("use"), "the date of use")
                rel = parse_date(d["release"], "the release date") if d.get("release") else None
                if rel and rel <= school_today():
                    release_private(bank_id, p, q)
                    q["use_date"] = use.isoformat()
                    counts["released"] += 1
                else:
                    q["use_date"] = min(use, parse_date(q["use_date"], "")).isoformat() if q.get("use_date") else use.isoformat()
                    if rel:
                        q["release_on"] = min(rel, parse_date(q["release_on"], "")).isoformat() if q.get("release_on") else rel.isoformat()
                    changed_private.add(bank_id)
            elif action in ("restore", "release", "remove"):
                p = priv(bank_id)
                q = find(p["questions"], qid)
                wanted = {"restore": ("hidden",), "release": ("reserved",), "remove": ("reserved", "hidden")}[action]
                if q is None or q.get("status") not in wanted:
                    raise LookupError("not a " + " or ".join(wanted) + " question")
                if action == "release":
                    release_private(bank_id, p, q)
                elif action == "remove":
                    p["questions"].remove(q)
                    changed_private.add(bank_id)
                    store.delete_private_images(q)
                    note(data_store, bank_id, reason, entry_text(q))
                else:                                           # restore
                    p["questions"].remove(q)
                    changed_private.add(bank_id)
                    store.to_public(key, q)
                    g = gen(bank_id)
                    g["questions"] = [x for x in g["questions"] if x["id"] != qid] + [q]
                    changed.add(bank_id)
            else:
                raise ValueError(f"unknown action {action!r}")
            counts[COUNT_NAMES[action]] += 1
            applied.append(f"{bank_id}/{qid}")
        except (LookupError, ValueError) as e:
            counts["skipped"] += 1
            skipped.append({"key": f"{bank_id}/{qid}", "why": "decided" if isinstance(e, LookupError) else "error",
                            "detail": str(e)[:200]})
            print(f"::warning::Skipped a decision ({action} {qid}): {e}", flush=True)
    for bank_id in changed:
        store.save_generated(cfg, bank_id, generated[bank_id])
    for bank_id in changed_private:
        store.save_private(key, bank_id, private[bank_id])
    if ticket:
        data_store.setdefault("receipts", []).append({"ticket": ticket, "date": store.now(), "applied": applied,
                                                      "skipped": skipped})
    return counts, changed | changed_private


def due_releases(key, banks, today):
    """Release decisions for every reserved question whose release date has arrived (daily workflow 7)."""
    out = []
    for bank_id in banks:
        for q in store.load_private(key, bank_id)["questions"]:
            try:
                due = q.get("status") == "reserved" and q.get("release_on") and \
                    datetime.date.fromisoformat(q["release_on"]) <= today
            except ValueError:
                due = False
            if due:
                out.append({"bank": bank_id, "id": q["id"], "action": "release"})
    return out


def all_banks(cfg):
    return [f"{s}-{b}" for s, subj in cfg["subjects"].items() for b in subj["banks"]]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--request", default="", help="encrypted request from the website")
    ap.add_argument("--release-due", action="store_true",
                    help="instead of a request: release the reserved questions whose release date has arrived")
    ap.add_argument("--push", action="store_true", help="commit and push the changes (GitHub Actions only)")
    ap.add_argument("--ticket", default="", help="the website's reference for this job (for its receipt)")
    args = ap.parse_args(argv)
    if bool(args.request) == args.release_due:
        ap.error("give either --request or --release-due")
    cfg = load_config()
    key = vault.key_from_lock(store.load_lock())
    if args.release_due:
        decisions = None                                   # worked out on the newest data inside run()
    else:
        try:
            req = vault.open_request(key, args.request, "review")
        except vault.BadRequest as e:
            sys.exit(f"::error::{e}")
        decisions = expand(req)
        drawn = predraw(cfg, store.load(key), decisions)   # the slow part, once, before any save attempt
        if drawn:
            print(f"Drew {drawn} question(s).", flush=True)

    def run():
        moved = store.move_hidden(cfg, key, all_banks(cfg))    # questions hidden before the private store existed
        if moved:
            print(f"Moved {moved} hidden question(s) into the private store.", flush=True)
        data_store = store.load(key)
        todo = due_releases(key, all_banks(cfg), school_today()) if args.release_due else decisions
        result = apply(cfg, data_store, todo, key, ticket=args.ticket[:40])
        store.save(key, data_store)
        return result
    if args.push:
        import sync
        # Many teachers may send decisions at once: sync.py saves on top of whatever the others saved first.
        counts, changed = sync.publish(run, ["site/data", "site/images"], "Apply staff decisions on AI questions",
                                       attempts=30)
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
