"""Build or check a paper with AI (workflow 8, staff only).

Started from the website, which sends an encrypted request (the same encryption as Generate and Review):
  {"kind": "aibuild", "sent": ms, "ticket": "abc123", "bank": "physics-p4", "mode": "build" | "check",
   "shortlist": [ids]      # build: the questions the conventional builder shortlisted
   "order": [ids]          # check: the paper to check, in order
   "parts": [{"bank", "shortlist", "target", "quotas"}, ...]   # a MIXED build: one part per paper, in paper order
                           # (a mixed check sends "order" as "<bank>/<id>" instead; results then use qualified ids too)
   "target": {"count": 40} or {"marks": 80, "min_marks": 78, "max_marks": 80},
   "quotas": {"1.1": {"min": 2, "max": 4}},      # optional, per syllabus section, in questions
   "note": "free text from the teacher"}          # optional

The result is saved ENCRYPTED as site/data/staff/builds/<ticket>.enc (the website polls the published site for it and opens
it with the staff password). The repository is public and so are the Actions logs: this script prints counts and cost only,
never question text or ids of reserved questions.

  python scripts/aibuild/run.py --request "$REQUEST" --push          # in the workflow
  python scripts/aibuild/run.py --bank physics-p4 --mode check --ids p4-1,p4-2,p4-3 --show     # by hand, prints the result
Keys: CLAUDE_API_KEY, SITE_PASSWORD (to open reserved questions and seal the result).
"""
import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "generator"))

import store  # noqa: E402
import sync  # noqa: E402
import vault  # noqa: E402
from common import get_bank, load_config  # noqa: E402

from aibuild import build, fulltext  # noqa: E402

TICKET_RE = re.compile(r"^[A-Za-z0-9_-]{6,64}$")
KEEP_DAYS = 3
KEEP_MAX = 300
MODES = ("build", "check")


def builds_dir():
    return store.STAFF / "builds"


def log(msg):
    print(msg, flush=True)


def set_output(name, value):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")


# ---------------------------------------------------------------- the request
def _ids(v):
    return [str(i) for i in (v or []) if isinstance(i, (str, int))]


def _target(raw):
    return {k: int(v) for k, v in (raw or {}).items()
            if k in ("count", "marks", "min_count", "max_count", "min_marks", "max_marks")}


def _quotas(raw):
    return {str(s): {"min": int(q.get("min", 0)), "max": None if q.get("max") is None else int(q["max"])}
            for s, q in (raw or {}).items() if isinstance(q, dict)}


def validate(request, ab):
    """The request as safe values; ValueError says what is wrong.
    A MIXED paper (several papers' questions in sections) has "parts": [{"bank", "shortlist", "target", "quotas"}] in paper
    order, and a mixed check has "order" ids written "<bank>/<id>"; then the result lists qualified ids the same way."""
    ticket = str(request.get("ticket") or "")
    if not TICKET_RE.match(ticket):
        raise ValueError("the request has no valid ticket")
    mode = request.get("mode", "build")
    if mode not in MODES:
        raise ValueError(f"unknown mode {mode!r}")
    cfg = load_config()
    limit = int(ab.get("max_shortlist", 300))
    out = {"ticket": ticket, "mode": mode, "bank": str(request.get("bank") or ""),
           "shortlist": _ids(request.get("shortlist")), "order": _ids(request.get("order")),
           "target": _target(request.get("target")), "quotas": _quotas(request.get("quotas")),
           "note": str(request.get("note") or "")[:1000]}
    parts_in = request.get("parts")
    if parts_in:
        if mode != "build" or not isinstance(parts_in, list) or not 2 <= len(parts_in) <= 4:
            raise ValueError("a mixed build needs 2 to 4 parts")
        parts = []
        for p in parts_in:
            part = {"bank": str((p or {}).get("bank") or ""), "shortlist": _ids((p or {}).get("shortlist")),
                    "target": _target((p or {}).get("target")), "quotas": _quotas((p or {}).get("quotas"))}
            get_bank(cfg, part["bank"])
            if not (part["shortlist"] and part["target"]):
                raise ValueError("every part of a mixed build needs a shortlist and a target")
            parts.append(part)
        banks = [p["bank"] for p in parts]
        if len(set(banks)) != len(banks):
            raise ValueError("each paper can be only one part of a mixed build")
        if sum(len(p["shortlist"]) for p in parts) > limit:
            raise ValueError(f"more than {limit} questions sent")
        out.update(parts=parts, banks=banks, bank="mixed:" + "+".join(banks))
        return out
    if mode == "check" and any("/" in i for i in out["order"]):
        banks = list(dict.fromkeys(i.split("/", 1)[0] for i in out["order"] if "/" in i))
        if any("/" not in i for i in out["order"]):
            raise ValueError("a mixed check needs every question written <bank>/<id>")
        for b in banks:
            get_bank(cfg, b)
        out.update(banks=banks, bank="mixed:" + "+".join(banks))
    else:
        get_bank(cfg, out["bank"])                              # exits with a list of banks if unknown
    if len(out["shortlist"]) > limit or len(out["order"]) > limit:
        raise ValueError(f"more than {limit} questions sent")
    if mode == "build" and not (out["shortlist"] and out["target"]):
        raise ValueError("a build needs a shortlist and a target")
    if mode == "check" and len(out["order"]) < 2:
        raise ValueError("a check needs at least two questions")
    return out


# ---------------------------------------------------------------- the engine
def make_engine(ab):
    from claude import Claude
    engine = Claude(model=ab["model"], effort=ab.get("effort", "medium"), max_calls=int(ab.get("max_calls", 6)),
                    revision_effort=ab.get("review_effort", "low"), max_output_tokens=int(ab.get("max_output_tokens", 16000)),
                    fallbacks=ab.get("fallbacks", "default"))
    engine.cache_fixed = True              # the rules are sent in every call of the run
    return engine, ab.get("prices") or [{"input": 0, "output": 0}]


# ---------------------------------------------------------------- saving
def today_count(index, today=None):
    day = (today or datetime.datetime.now(datetime.timezone.utc)).date().isoformat()
    return sum(1 for b in index if str(b.get("date", ""))[:10] == day)


def save_result(key, result, now=None):
    """Write the encrypted result and update the index (rebuilt from the files on disk each call, as sync.publish needs)."""
    folder = builds_dir()
    index = store.read_sealed(key, folder / "index.enc", []) or []
    stamp = now or datetime.datetime.now(datetime.timezone.utc)
    keep_from = (stamp - datetime.timedelta(days=KEEP_DAYS)).isoformat(timespec="seconds")
    kept = [b for b in index if b.get("date", "") >= keep_from and b.get("ticket") != result["ticket"]]
    kept = (kept + [{"ticket": result["ticket"], "date": result["finished"], "bank": result["bank"], "mode": result["mode"],
                     "usd": (result.get("usage") or {}).get("usd", 0)}])[-KEEP_MAX:]
    for old in {b["ticket"] for b in index} - {b["ticket"] for b in kept}:         # forget results that have expired
        path = folder / f"{old}.enc"
        if path.exists():
            path.unlink()
    store.write_sealed(key, folder / f"{result['ticket']}.enc", result)
    store.write_sealed(key, folder / "index.enc", kept)


# ---------------------------------------------------------------- the run
def run(request, ab, key, engine_factory=None):
    """The result dict for a validated request (never raises for an AI or data problem: it is returned as an error)."""
    stamp = store.now()
    result = {"ticket": request["ticket"], "bank": request["bank"], "mode": request["mode"], "finished": stamp, "order": [],
              "reasons": {}, "concerns": [], "swaps": [], "unfixed": [], "data_notes": [], "fallback": False, "why": [],
              "rounds": 0}
    cfg = load_config()
    index = store.read_sealed(key, builds_dir() / "index.enc", []) or []
    if today_count(index) >= int(ab.get("max_per_day", 30)):
        result.update(error="The daily limit of AI paper builds has been reached; try again tomorrow.", fallback=True)
        return result
    reserved = bool(ab.get("allow_reserved", True))
    parts = None
    if request.get("banks"):          # a mixed paper: one pool over every bank, ids and sections qualified by bank
        pool = fulltext.load_mixed_pool(cfg, request["banks"], key, include_reserved=reserved)
        if request.get("parts"):
            parts = [{"bank": p["bank"], "shortlist": [fulltext.qualified(p["bank"], i) for i in p["shortlist"]],
                      "target": p["target"],
                      "quotas": {f"{p['bank']}:{sec}": q for sec, q in p["quotas"].items()}} for p in request["parts"]]
        result["banks"] = request["banks"]
    else:
        pool = fulltext.load_pool(cfg, request["bank"], key, include_reserved=reserved)
    try:
        engine, prices = (engine_factory or make_engine)(ab)
        from generate import usage
        out = build.build(engine, pool, request["shortlist"], request["target"], request["quotas"], request["note"],
                          max_rounds=int(ab.get("max_rounds", 2)), mode=request["mode"], order=request["order"],
                          usage_fn=lambda: usage([engine], prices), parts=parts)
        result.update(out)
    except Exception as e:      # noqa: BLE001 - a quota or network problem must reach the teacher as a message
        from gemini import QuotaError
        kind = "The AI is out of quota or credit" if isinstance(e, QuotaError) else "The AI could not be reached"
        result.update(error=f"{kind}: {str(e)[:200]}", fallback=True)
    result["engine"] = {"model": ab["model"]}
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--request", help="encrypted request from the website")
    ap.add_argument("--bank")
    ap.add_argument("--mode", choices=MODES)
    ap.add_argument("--ids", help="check: comma-separated ids in order; build: the shortlist")
    ap.add_argument("--count", type=int)
    ap.add_argument("--marks", type=int)
    ap.add_argument("--ticket", default="by-hand")
    ap.add_argument("--show", action="store_true", help="print the result (by hand only: it contains question wording)")
    ap.add_argument("--push", action="store_true", help="commit and push the result (GitHub Actions only)")
    args = ap.parse_args(argv)

    cfg = load_config()
    ab = cfg["ai_build"]
    key = vault.key_from_lock(store.load_lock())
    try:
        if args.request:
            raw = vault.open_request(key, args.request, "aibuild")
        else:
            if not (args.bank and args.mode and args.ids):
                sys.exit("Give --request, or --bank, --mode and --ids")
            ids = [i.strip() for i in args.ids.split(",") if i.strip()]
            raw = {"ticket": args.ticket if TICKET_RE.match(args.ticket) else "by-hand-run", "bank": args.bank, "mode": args.mode,
                   "shortlist": ids if args.mode == "build" else [], "order": ids if args.mode == "check" else [],
                   "target": {k: v for k, v in (("count", args.count), ("marks", args.marks)) if v}}
        request = validate(raw, ab)
    except (vault.BadRequest, ValueError) as e:
        sys.exit(f"::error::{e}")

    result = run(request, ab, key)
    u = result.get("usage") or {}
    outcome = result.get("error") or ("kept the conventional paper (the AI's choice broke the rules)" if result["fallback"]
                                      else f"{len(result['order'])} question(s), {len(result['swaps'])} swap(s), "
                                           f"{len(result['concerns'])} concern(s) left")
    # Counts only: the Actions log of this public repository must never show question text.
    log(f"AI {request['mode']} for {request['bank']}: {outcome}. {u.get('calls', 0)} call(s), {u.get('input', 0):,} input tokens "
        f"({u.get('cached', 0):,} cached), {u.get('output', 0):,} output tokens, about ${u.get('usd', 0):.3f}.")
    if args.show:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    if args.push:
        sync.publish(lambda: save_result(key, result), ["site/data/staff/builds"], f"AI paper {request['mode']} {request['ticket']}")
    else:
        save_result(key, result)
    set_output("ok", "false" if result.get("error") else "true")
    return 0


if __name__ == "__main__":
    sys.exit(main())
