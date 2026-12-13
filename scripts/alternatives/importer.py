"""Put valid variants from tests into the real, encrypted variant bank, so nothing already paid for is paid for again.

A "row" is what the pilots record for one question: {kind, id, variants: [{ok, solve, base, prompt_v, setting, notes, ...}]}.
A variant is stored only if it
  - passed every check when it was written (ok) and the blind solver did not disagree (solve agree or concern),
  - was made from the question text as it is NOW (its base matches the current fingerprint),
  - still passes the cheap code checks as they are now (so a rule tightened since the test is respected),
  - is not already in the bank.
Structured variants are drawn again here (free: no AI) and their pictures encrypted, exactly as the website job does.
Variants are stored "unreviewed": a teacher still approves them in the review screen.

  python scripts/alternatives_import.py --bank physics-p4 --rows pilot-store.json --push
  python scripts/alternatives_import.py --reports --push          # every full report in pilot-reports/
"""
import json
from pathlib import Path

import store

from . import cache, run
from . import structured_generate as sgen
from . import structured_verify as sv

GOOD_SOLVE = ("agree", "concern", "uncertain")      # uncertain: the blind solver lost marks on the original too, so it proves nothing; the variant still passed every code check and the audit, and the review queue lists it first


def load_rows(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    return d["rows"] if isinstance(d, dict) else d


def usable(v):
    return bool(v.get("ok")) and v.get("solve") in GOOD_SOLVE and v.get("problems") in (None, [], ())


def plan_structured(rows, questions, have):
    """[(qid, record)] of variants worth storing, and a Counter-like dict of why others were skipped."""
    out, skipped = [], {}

    def skip(why):
        skipped[why] = skipped.get(why, 0) + 1

    for row in rows:
        qid, kind = row["id"], row["kind"]
        orig = questions.get(qid)
        for v in row.get("variants", []):
            if not usable(v) or not v.get("variant"):
                continue
            if orig is None:
                skip("the question is no longer rewritable")
                continue
            if v.get("base") != orig["base"]:
                skip("the question text has changed since")
                continue
            problems, _notes, clean = sv.check_variant(kind, orig, v["variant"])
            if problems:
                skip("no longer passes the code checks")
                continue
            vid = cache.variant_id_structured(kind, clean)
            if vid in have.get(qid, set()):
                skip("already in the bank")
                continue
            have.setdefault(qid, set()).add(vid)
            out.append((qid, {"kind": kind, "variant": clean, "base": v["base"], "prompt_v": v.get("prompt_v", sgen.PROMPT_VERSION),
                              "setting": v.get("setting", ""), "notes": v.get("notes", []), "score": v.get("score"),
                              "solve": v["solve"], "id": vid}))
    return out, skipped


def plan_mcq(rows, questions, have):
    out, skipped = [], {}

    def skip(why):
        skipped[why] = skipped.get(why, 0) + 1

    for row in rows:
        qid = row["id"]
        orig = questions.get(qid)
        for v in row.get("variants", []):
            if not usable(v) or not v.get("stem"):
                continue
            if orig is None or v.get("base") != run.base_of(orig):
                skip("the question text has changed since")
                continue
            vid = cache.variant_id(v["kind"], v["stem"], v["options"])
            if vid in have.get(qid, set()):
                skip("already in the bank")
                continue
            have.setdefault(qid, set()).add(vid)
            out.append((qid, {k: v[k] for k in ("kind", "stem", "options", "answer", "base", "prompt_v", "setting", "solve") if k in v}
                        | {"quantities": v.get("quantities", []), "expression": v.get("expression", ""), "source": v.get("source", "")}))
    return out, skipped


def store_variants(key, cfg, bank, rows, model, stamp=None):
    """Add the usable variants of `rows` to the bank on disk (draw and encrypt structured pages). Returns (stored, skipped)."""
    stamp = stamp or store.now()
    questions = run.load_questions(cfg, bank)
    book = cache.load(key, bank)
    have = {qid: {v["id"] for v in cache.variants(book, qid)} for qid in book["questions"]}
    structured = run.is_structured(cfg, bank)
    plan, skipped = (plan_structured if structured else plan_mcq)(rows, questions, have)
    stored = 0
    for qid, rec in plan:
        if structured:
            try:
                rec.update(run.store_images(key, bank, rec["id"], sgen.render(rec["variant"], dpi=150)))
            except Exception:  # noqa: BLE001 - a variant that cannot be drawn is not stored
                skipped["could not be drawn"] = skipped.get("could not be drawn", 0) + 1
                continue
        mine = cache.add(book, qid, [rec], model, stamp)
        stored += len(mine)
    cache.save(key, bank, book)
    return stored, skipped


def merge_book(key, bank, other):
    """Add every variant of `other` (a bank read elsewhere, e.g. from another branch) that this bank lacks, matched by variant id.
    Returns the number added. Used when two branches both changed the encrypted bank file, which git cannot merge."""
    book = cache.load(key, bank)
    added = 0
    for qid, entry in (other.get("questions") or {}).items():
        mine = book["questions"].setdefault(qid, {"variants": []})
        have = {v["id"] for v in mine.get("variants", [])}
        for v in entry.get("variants", []):
            if v["id"] not in have:
                mine.setdefault("variants", []).append(v)
                have.add(v["id"])
                added += 1
        for k, val in entry.items():
            if k != "variants" and k not in mine:
                mine[k] = val                       # e.g. "na": notes that a question cannot be rewritten
    cache.save(key, bank, book)
    return added
