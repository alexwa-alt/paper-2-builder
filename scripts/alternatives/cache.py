"""The variant bank: every alternative version ever written for a question, kept (encrypted, in this public repository) so
that nothing is paid for twice. One file per question bank: site/data/staff/alternatives/<bank>.enc.

  {"version": 1, "questions": {"<question id>": {"variants": [variant, ...]}}}
  variant: {id, kind: "numbers" | "context" | "both", base: fingerprint of the question it was made from, prompt_v, model,
            stem, options, answer, setting, quantities, expression, solve, source (both: the numbers variant it came from),
            status: "unreviewed" | "approved" | "retired", created, used: [{test, group, date}]}

A variant is only offered for the question text it was made from (base): if the question is edited, its old variants simply
stop matching. Teachers approve, retire and record uses (so a variant students have seen is the last one to be reused).
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "generator"))

import store  # noqa: E402

from . import generate  # noqa: E402
from . import structured_generate as sgen  # noqa: E402


def current(structured=False):
    """The prompt version that written variants must carry to count as current."""
    return sgen.PROMPT_VERSION if structured else generate.PROMPT_VERSION

KINDS = ("numbers", "context", "both")
STATUSES = ("unreviewed", "approved", "retired")
MAX_USED = 40


def path(bank):
    return store.STAFF / "alternatives" / f"{bank}.enc"


def empty():
    return {"version": 1, "questions": {}}


def load(key, bank):
    return store.read_sealed(key, path(bank), None) or empty()


def save(key, bank, book):
    return store.write_sealed(key, path(bank), book)


def variant_id(kind, stem, options):
    raw = "\x1f".join([kind, str(stem).strip(), *[str(o).strip() for o in options]])
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10]


def variant_id_structured(kind, variant):
    """Id of a structured variant: from its text (context, table and every part with its mark points)."""
    raw = json.dumps([kind, variant.get("context", ""), variant.get("table", []),
                      [[p["label"], p["text"], p["marks"], p["mark_points"]] for p in variant.get("parts", [])]],
                     ensure_ascii=False, sort_keys=True)
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10]


def variants(book, qid):
    return book["questions"].get(qid, {}).get("variants", [])


def _last_used(v):
    return max((u.get("date", "") for u in v.get("used", [])), default="")


def not_applicable(book, qid, base, kind, structured=False):
    """The reason this kind can't be made for the question as it is now (remembered, so the AI is not asked again), or None."""
    e = book["questions"].get(qid, {}).get("na", {}).get(kind)
    return e["reason"] if e and e["base"] == base and e.get("prompt_v") == current(structured) else None


def mark_not_applicable(book, qid, base, kind, reason, structured=False):
    book["questions"].setdefault(qid, {"variants": []}).setdefault("na", {})[kind] = {
        "base": base, "reason": str(reason)[:200], "prompt_v": current(structured)}


def control(book, qid, base, structured=False):
    """The saved blind solve of the ORIGINAL question (answers, problem) if it is for the question as it is now and was made with the
    current prompts, else None. Saving it means no later request pays for solving the original again."""
    e = book["questions"].get(qid, {}).get("control")
    return {"base": e["base"], "answers": e["answers"], "problem": e.get("problem", "")} if e and e.get("base") == base and e.get("prompt_v") == current(structured) else None


def set_control(book, qid, base, ctrl, structured=False):
    """Keep a blind solve of the original (ctrl = {base, answers, problem}) in the book. Returns True if the book changed."""
    if not ctrl or ctrl.get("base") != base or control(book, qid, base, structured) == {"base": base, "answers": ctrl["answers"], "problem": ctrl.get("problem", "")}:
        return False
    book["questions"].setdefault(qid, {"variants": []})["control"] = {
        "base": base, "answers": ctrl["answers"], "problem": ctrl.get("problem", ""), "prompt_v": current(structured)}
    return True


def pick(book, qid, base, kind, n, exclude=(), structured=False):
    """Up to n usable variants of this kind for the question as it is now, best first: written with the current prompts,
    approved by a teacher, never used with students, least recently used, oldest."""
    ok = [v for v in variants(book, qid)
          if v["kind"] == kind and v["base"] == base and v["status"] != "retired" and v["id"] not in set(exclude)]
    ok.sort(key=lambda v: (v.get("prompt_v") != current(structured), v["status"] != "approved", len(v.get("used", [])),
                           _last_used(v), v.get("created", ""), v["id"]))
    return ok[:max(0, n)]


def add(book, qid, records, model, now):
    """Store newly written variants (records from generate.make_variants that passed every check). Returns the stored ones."""
    entry = book["questions"].setdefault(qid, {"variants": []})
    have = {v["id"] for v in entry["variants"]}
    out = []
    for r in records:
        if r.get("variant"):                       # a structured question (pages and a mark scheme drawn by the job)
            vid = r.get("id") or variant_id_structured(r["kind"], r["variant"])
            if vid in have:
                continue
            v = {"id": vid, "kind": r["kind"], "base": r["base"], "prompt_v": r["prompt_v"], "model": model, "structured": True,
                 "variant": r["variant"], "pages": r.get("pages", []), "ms": r.get("ms", []), "setting": r.get("setting", ""),
                 "changed": r["variant"].get("changed", []), "notes": r.get("notes", []), "score": r.get("score"),
                 "solve": r.get("solve", ""), "status": "unreviewed", "created": now, "used": []}
            entry["variants"].append(v)
            have.add(vid)
            out.append(v)
            continue
        vid = variant_id(r["kind"], r["stem"], r["options"])
        if vid in have:
            continue
        v = {"id": vid, "kind": r["kind"], "base": r["base"], "prompt_v": r["prompt_v"], "model": model,
             "stem": r["stem"], "options": r["options"], "answer": r["answer"], "setting": r.get("setting", ""),
             "quantities": r.get("quantities", []), "expression": r.get("expression", ""), "solve": r.get("solve", ""),
             "source": r.get("source", ""), "status": "unreviewed", "created": now, "used": []}
        entry["variants"].append(v)
        have.add(vid)
        out.append(v)
    return out


def decide(book, decisions):
    """Apply teachers' decisions: [{qid, id, action: approve | retire | restore | used, test, group, date}].
    Returns {"applied": n, "skipped": [reason]}."""
    applied, skipped = 0, []
    for d in decisions:
        v = next((x for x in variants(book, str(d.get("qid"))) if x["id"] == d.get("id")), None)
        act = d.get("action")
        if v is None:
            skipped.append("unknown variant")
        elif act == "approve":
            v["status"] = "approved"
        elif act == "retire":
            v["status"] = "retired"
        elif act == "restore":
            v["status"] = "unreviewed"
        elif act == "used":
            v["used"] = (v.get("used", []) + [{"test": str(d.get("test") or "")[:80], "group": str(d.get("group") or "")[:40],
                                               "date": str(d.get("date") or "")[:10]}])[-MAX_USED:]
        else:
            skipped.append(f"unknown action {act!r}")
            continue
        if v is not None:
            applied += 1
    return {"applied": applied, "skipped": skipped}


def public_view(v):
    """What the website needs of a stored variant."""
    if v.get("structured"):
        out = {k: v.get(k) for k in ("id", "kind", "setting", "changed", "notes", "score", "solve", "status", "created", "pages", "ms")}
        out.update(structured=True, used=v.get("used", [])[-5:], older=v.get("prompt_v") != current(True))
        return out
    keys = ("id", "kind", "stem", "options", "answer", "setting", "quantities", "expression", "solve", "status", "source", "created")
    out = {k: v.get(k) for k in keys}
    out["used"] = v.get("used", [])[-5:]
    out["older"] = v.get("prompt_v") != current(False)
    return out
