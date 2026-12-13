"""Make alternatives, AI half (workflow 9, staff only). The website sends an encrypted request (the same encryption as the other
staff jobs) and later reads an encrypted result:

  {"kind": "alternatives", "sent": ms, "ticket": "abc123", "bank": "physics-p2",
   "items": [{"id": "q45", "kinds": ["numbers", "context", "both"], "want": 2}, ...],
   "cache_only": false,          # true: use only what is already in the variant bank, call no AI (free)
   "regenerate": ["q45"]}        # questions whose cached variants should be ignored: write fresh ones as well
  {"kind": "alt-decide", "sent": ms, "ticket": "abc123", "bank": "physics-p2",
   "decisions": [{"qid": "q45", "id": "<variant id>", "action": "approve|retire|restore|used", "test", "group", "date"}]}

For each question and kind the job takes what the variant bank (cache.py) already holds, writes only the shortfall (at least
`pool` at a time, so later tests find spares waiting), checks every variant (generate.py) and stores the ones that pass.
Only past-paper questions with a checked text version are used; reserved and AI-written ones never are.

The result is saved ENCRYPTED as site/data/staff/alternatives/results/<ticket>.enc. The repository is public and so are the
Actions logs: this prints counts and cost only, never question text.

  python scripts/alternatives_run.py --request "$REQUEST" --push                     # in the workflow
Keys: CLAUDE_API_KEY, SITE_PASSWORD.
"""
import argparse
import copy
import datetime
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "generator"))

import store  # noqa: E402
import sync  # noqa: E402
import vault  # noqa: E402
from common import bank_paths, get_bank, load_config, load_json, png_16_grey  # noqa: E402

from alternatives import cache, generate, methods  # noqa: E402
from alternatives import pictures  # noqa: E402
from alternatives import structured_generate as sgen  # noqa: E402

TICKET_RE = re.compile(r"^[A-Za-z0-9_-]{6,64}$")
KEEP_DAYS = 3
KEEP_MAX = 200
KINDS = ("numbers", "context", "both")


def results_dir():
    return store.STAFF / "alternatives" / "results"


def log(msg):
    print(msg, flush=True)


def set_output(name, value):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")


# ---------------------------------------------------------------- the request
def settings(cfg):
    a = dict(cfg.get("alternatives") or {})
    a.setdefault("model", cfg["ai_build"]["model"])
    a.setdefault("prices", cfg["ai_build"]["prices"])
    return a


def validate(request, alt, cfg):
    """The request as safe values; ValueError says what is wrong."""
    ticket = str(request.get("ticket") or "")
    if not TICKET_RE.match(ticket):
        raise ValueError("the request has no valid ticket")
    bank = str(request.get("bank") or "")
    if bank not in (alt.get("banks") or ["physics-p2"]):
        raise ValueError(f"alternatives are not enabled for {bank or 'this bank'}")
    get_bank(cfg, bank)
    if request.get("kind") == "alt-decide":
        raw = request.get("decisions")
        if not isinstance(raw, list) or not raw or len(raw) > int(alt.get("max_decisions", 200)):
            raise ValueError("there are no decisions, or too many")
        return {"kind": "alt-decide", "ticket": ticket, "bank": bank, "decisions": [d for d in raw if isinstance(d, dict)]}
    raw = request.get("items")
    limit = int(alt.get("max_questions", 60))
    if not isinstance(raw, list) or not raw or len(raw) > limit:
        raise ValueError(f"send between 1 and {limit} questions")
    items = []
    for it in raw:
        kinds = [k for k in dict.fromkeys((it or {}).get("kinds") or []) if k in KINDS]
        if not kinds or not isinstance(it.get("id"), str):
            raise ValueError("every question needs an id and at least one kind")
        items.append({"id": it["id"], "kinds": kinds, "want": max(1, min(int(it.get("want", 1)), 3))})
    return {"kind": "alternatives", "ticket": ticket, "bank": bank, "items": items,
            "cache_only": bool(request.get("cache_only")),
            "regenerate": [str(i) for i in request.get("regenerate") or []][:limit]}


# ---------------------------------------------------------------- the questions that can be rewritten
def is_structured(cfg, bank):
    return get_bank(cfg, bank).get("kind") == "structured"


def base_of(q):
    """The fingerprint of a question as it is now (variants written for older wording are not offered)."""
    return q["base"] if q.get("structured") else generate.fingerprint(q["stem"], q["options"], q["answer"])


def load_structured(cfg, bank):
    """{id: prep} for structured past-paper questions with a text version and no figure or only figures the code can redraw (classes A and B of structured_audit.py)."""
    paths = bank_paths(cfg, bank)
    questions = {q["id"]: q for q in load_json(paths["questions"], {"questions": []})["questions"]}
    reserved = {i for i, q in questions.items() if q.get("reserved") or q.get("generated")} | methods.swap_ids(cfg, bank)
    out = {}
    for qid, rec in load_json(paths["data"] / "enriched.json", {}).items():
        prep = sgen.prepare(rec)
        if prep and prep["class"] in sgen.ELIGIBLE and qid not in reserved:
            pictures.attach(prep, paths["data"], qid, questions.get(qid))
            out[qid] = {**prep, "id": qid, "structured": True, "base": sgen.fingerprint(prep)}
    return out


def load_questions(cfg, bank):
    """{id: {id, stem, options, answer}} for past-paper questions with a checked text version and no picture
    (structured banks: {id: prep, structured: True, base})."""
    if is_structured(cfg, bank):
        return load_structured(cfg, bank)
    paths = bank_paths(cfg, bank)
    texts = load_json(paths["data"] / "mcq_text.json", {})
    out = {}
    for q in load_json(paths["questions"], {"questions": []})["questions"]:
        t = texts.get(q["id"])
        if (t and q.get("answer") in tuple("ABCD") and len(t.get("options") or []) == 4 and not q.get("reserved")
                and not q.get("generated") and (not q.get("pages") or len(q["pages"]) == 1)):
            out[q["id"]] = {"id": q["id"], "stem": t["stem"], "options": list(t["options"]), "answer": q["answer"]}
    return out


# ---------------------------------------------------------------- the day's spending
def index_path():
    return results_dir() / "index.enc"


def spent_today(index, today=None):
    day = (today or datetime.datetime.now(datetime.timezone.utc)).date().isoformat()
    return sum(float(b.get("usd", 0)) for b in index if str(b.get("date", ""))[:10] == day)


def estimate(items, book, questions, alt, regenerate=()):
    """(variants still to write, rough US$) for a request, from what the variant bank already holds."""
    pool = int(alt.get("pool", 3))
    need, usd = 0, 0.0
    for it in items:
        q = questions.get(it["id"])
        if not q:
            continue
        structured = bool(q.get("structured"))
        each = float(alt.get("est_usd_per_variant_structured" if structured else "est_usd_per_variant", 0.01))
        base = base_of(q)
        for kind in it["kinds"]:
            have = 0 if it["id"] in regenerate else len(cache.pick(book, it["id"], base, kind, 99, structured=structured))
            if have < it["want"]:
                n = max(pool, it["want"] - have)
                need += n
                usd += n * each
    return need, round(usd, 3)


# ---------------------------------------------------------------- the run
CHECKPOINT_EVERY = 25       # seconds: a request for several questions saves what is finished this often, so the website can show progress


def run(request, cfg, key, engine_factory=None, now=None, checkpoint=None, clock=None):   # noqa: C901
    """The result dict for a validated "alternatives" request, and the variant bank it changed (it is saved by the caller).
    Never raises for an AI problem: that is returned as an error and whatever was finished is kept.
    checkpoint(partial_result, book_copy): called now and then while a request for several questions is running (never more often
    than CHECKPOINT_EVERY seconds, never for one question, and never twice at once) so the caller can save the questions finished
    so far. partial_result has "partial": True, "done" and "total"; the final result never has "partial"."""
    alt = settings(cfg)
    stamp = now or store.now()
    bank = request["bank"]
    result = {"ticket": request["ticket"], "bank": bank, "finished": stamp, "items": {}, "usage": {}, "notes": []}
    book = cache.load(key, bank)
    questions = load_questions(cfg, bank)
    index = store.read_sealed(key, index_path(), []) or []
    regenerate = set(request["regenerate"])
    pool = int(alt.get("pool", 3))
    subject = {"physics": "Physics", "chemistry": "Chemistry", "biology": "Biology"}.get(get_bank(cfg, bank).get("subject"), "Physics")
    engine = None
    spent_before = spent_today(index)
    # No spending limit unless the config sets one (max_usd_per_run / max_usd_per_day): a budget-holder decides that.
    cap_day = float(alt["max_usd_per_day"]) if alt.get("max_usd_per_day") else float("inf")
    cap_run = float(alt["max_usd_per_run"]) if alt.get("max_usd_per_run") else float("inf")

    def usd():
        return engine.cost(alt["prices"]) if engine else 0.0

    def can_spend():
        return not request["cache_only"] and usd() < cap_run and spent_before + usd() < cap_day

    stopped = ""
    lock = threading.Lock()                 # the variant bank and the results are shared by the worker threads
    workers = max(1, int(alt.get("parallel", 4)))

    def do_item(it):
        """One question: every requested kind. Returns {id: its result}. Several run at once (alt["parallel"])."""
        nonlocal engine, stopped
        q = questions.get(it["id"])
        if not q:
            return {"error": "this question has no checked text version, so it can't be rewritten"}
        base = base_of(q)
        structured = bool(q.get("structured"))
        out = {"base": base}
        for kind in it["kinds"]:
            skip = it["id"] in regenerate
            with lock:
                have = [] if skip else cache.pick(book, it["id"], base, kind, it["want"], structured=structured)
                known = None if skip else cache.not_applicable(book, it["id"], base, kind, structured=structured)
            slot = {"cached": len(have), "generated": 0, "applicable": True, "reason": "", "variants": []}
            made = []                      # filled in as variants pass, so work finished before an error is kept
            if known and not have:
                slot.update(applicable=False, reason=known)          # the AI already said so: not asked again
            elif len(have) < it["want"] and can_spend() and not stopped:
                with lock:
                    if engine is None:
                        engine = (engine_factory or make_engine)(alt)
                need = max(pool, it["want"] - len(have))
                if structured:
                    with lock:
                        q["_control"] = cache.control(book, it["id"], base, structured=True)       # the original's blind solve, if already paid for
                try:
                    write_kind(engine, kind, it["id"], q, base, need, book, slot, made, subject=subject, bank=bank, key=key)
                except Exception as e:  # noqa: BLE001 - a quota or network problem is reported, finished work is kept
                    stopped = f"{type(e).__name__}: {str(e)[:160]}"
                    slot["reason"] = "the AI could not be reached"
            elif len(have) < it["want"] and not slot["reason"]:
                slot["reason"] = ("only cached variants were asked for" if request["cache_only"]
                                  else "the AI stopped early" if stopped else "the spending limit was reached")
            with lock:
                if structured and q.get("_control"):
                    cache.set_control(book, it["id"], base, q["_control"], structured=True)
                if slot["applicable"] is False and not made and not known:
                    cache.mark_not_applicable(book, it["id"], base, kind, slot["reason"], structured=structured)
                stored = cache.add(book, it["id"], made, alt["model"], stamp) if made else []
            slot["generated"] = len(stored)
            mine = stored if skip else have + stored          # regenerate: only the fresh ones
            slot["variants"] = [cache.public_view(v) for v in mine[: it["want"]]]
            out[kind] = slot
        return out

    items = request["items"]
    finished = {}                              # id -> result, as questions finish (for the checkpoints)
    saving, last_save = threading.Lock(), [(clock or time.monotonic)()]

    def usage_now():
        return ({"calls": engine.calls, "input": engine.input_tokens, "output": engine.output_tokens,
                 "cached": engine.cached_tokens, "usd": round(usd(), 4)} if engine else
                {"calls": 0, "input": 0, "output": 0, "cached": 0, "usd": 0})

    def tracked(it):
        res = do_item(it)
        with lock:
            finished[it["id"]] = res
        if checkpoint and len(items) > 1 and len(finished) < len(items) and saving.acquire(blocking=False):
            try:
                if (clock or time.monotonic)() - last_save[0] >= CHECKPOINT_EVERY:
                    with lock:
                        snap = copy.deepcopy(book)
                        part = {**result, "items": dict(finished), "usage": usage_now(), "partial": True,
                                "done": len(finished), "total": len(items)}
                    try:
                        checkpoint(part, snap)
                    except BaseException as e:  # noqa: BLE001 - a failed checkpoint must never lose the run (SystemExit: publish gave up)
                        print(f"Could not save progress ({type(e).__name__}); carrying on.", flush=True)
                    last_save[0] = (clock or time.monotonic)()
            finally:
                saving.release()
        return res

    if workers > 1 and len(items) > 1:
        with ThreadPoolExecutor(max_workers=min(workers, len(items))) as pool_:
            done = list(pool_.map(tracked, items))
    else:
        done = [tracked(it) for it in items]
    for it, res in zip(items, done):                       # the request's order, whichever finished first
        result["items"][it["id"]] = res
    if stopped:
        result["error"] = f"The AI stopped early ({stopped}). Variants finished before that are saved."
    result["usage"] = usage_now()
    result["engine"] = {"model": alt["model"]}
    return result, book


def store_images(key, bank, vid, pics):
    """Encrypt a drawn variant's pages and mark scheme into the staff folder. Returns ({pages: [...], ms: [...]}) of
    {image, w_mm, h_mm}, with image the site path (the website decrypts it with Vault.imageURL)."""
    folder = store.STAFF / "alternatives" / "images" / bank
    folder.mkdir(parents=True, exist_ok=True)
    out = {}
    for kind, tag in (("pages", "q"), ("ms", "ms")):
        out[kind] = []
        for n, (png, w, h) in enumerate(pics[kind], 1):
            name = f"{vid}-{tag}{n}.enc"
            (folder / name).write_bytes(vault.seal(key, png_16_grey(png)))   # 16 shades: about 30% smaller, same look
            out[kind].append({"image": f"data/staff/alternatives/images/{bank}/{name}", "w_mm": w, "h_mm": h})
    return out


def write_structured(engine, kind, qid, q, need, slot, made, subject, bank, key):
    """Structured question: variants straight from the pipeline (kind "both" is one rewrite of numbers and context together),
    each drawn as pages and a mark scheme and stored encrypted."""
    res = sgen.make_variants(engine, kind, q, need, subject)
    slot["applicable"], slot["reason"] = res["applicable"], res["reason"]
    for rec in res["variants"]:
        if not rec["ok"]:
            continue
        rec["id"] = cache.variant_id_structured(kind, rec["variant"])
        try:
            rec.update(store_images(key, bank, rec["id"], sgen.render(rec["variant"], dpi=150)))
        except Exception as e:  # noqa: BLE001 - a variant that cannot be drawn is not offered
            slot["reason"] = f"a variant could not be drawn ({type(e).__name__})"
            continue
        made.append(rec)


def write_kind(engine, kind, qid, q, base, need, book, slot, made, subject="Physics", bank="", key=None):
    """Write `need` variants of one kind for one question, appending each one that passes to `made` (so an error part-way
    loses nothing already finished). Sets slot["applicable"] and slot["reason"]."""
    if q.get("structured"):
        return write_structured(engine, kind, qid, q, need, slot, made, subject, bank, key)
    if kind != "both":
        res = generate.make_variants(engine, kind, q, need, subject=subject)
        slot["applicable"], slot["reason"] = res["applicable"], res["reason"]
        made.extend(v for v in res["variants"] if v["ok"])
        return
    # both: a context shift of a numbers variant of this question (cached ones first, else write them)
    sources = cache.pick(book, qid, base, "numbers", 3)
    if not sources:
        res = generate.make_variants(engine, "numbers", q, 2, subject=subject)
        slot["applicable"], slot["reason"] = res["applicable"], res["reason"]
        sources = [v for v in res["variants"] if v["ok"]]
        if sources:
            sources = cache.add(book, qid, sources, engine_model(engine), store.now())
    taken = {v.get("source") for v in cache.variants(book, qid) if v["kind"] == "both"}
    for src in sources:
        if len(made) >= need:
            break
        if src["id"] in taken:
            continue
        res = generate.make_variants(engine, "context", {"stem": src["stem"], "options": src["options"], "answer": src["answer"]}, 1, subject=subject)
        for v in res["variants"]:
            if v["ok"]:
                v.update(kind="both", base=base, source=src["id"], quantities=src.get("quantities", []))
                made.append(v)


def engine_model(engine):
    return getattr(engine, "model", "")


def make_engine(alt):
    from claude import Claude
    engine = Claude(model=alt["model"], effort=alt.get("effort", "medium"), max_calls=int(alt.get("max_calls", 120)),
                    revision_effort=alt.get("effort", "medium"), max_output_tokens=int(alt.get("max_output_tokens", 16000)),
                    fallbacks=alt.get("fallbacks", "default"))
    engine.cache_fixed = True
    return engine


# ---------------------------------------------------------------- saving
def save_result(key, bank, result, book):
    """Write the encrypted result, the index and the variant bank (rebuilt from the files on disk each call: sync.publish)."""
    folder = results_dir()
    index = store.read_sealed(key, index_path(), []) or []
    stamp = datetime.datetime.now(datetime.timezone.utc)
    keep_from = (stamp - datetime.timedelta(days=KEEP_DAYS)).isoformat(timespec="seconds")
    kept = [b for b in index if b.get("date", "") >= keep_from and b.get("ticket") != result["ticket"]]
    kept = (kept + [{"ticket": result["ticket"], "date": result["finished"], "bank": bank,
                     "usd": (result.get("usage") or {}).get("usd", 0)}])[-KEEP_MAX:]
    for old in {b["ticket"] for b in index} - {b["ticket"] for b in kept}:
        p = folder / f"{old}.enc"
        if p.exists():
            p.unlink()
    store.write_sealed(key, folder / f"{result['ticket']}.enc", result)
    store.write_sealed(key, index_path(), kept)


def merge_book(key, bank, mine):
    """Put this run's variants into the bank as it is on disk now (another job may have saved since we read it). Variants
    already on disk are left as they are, so a teacher's approval or retirement made meanwhile is never undone."""
    book = cache.load(key, bank)
    for qid, entry in mine["questions"].items():
        have = {v["id"] for v in cache.variants(book, qid)}
        for v in entry["variants"]:
            if v["id"] not in have:
                book["questions"].setdefault(qid, {"variants": []})["variants"].append(v)
        for kind, na in (entry.get("na") or {}).items():
            book["questions"].setdefault(qid, {"variants": []}).setdefault("na", {}).setdefault(kind, na)
    return book


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--request", required=True, help="encrypted request from the website")
    ap.add_argument("--push", action="store_true", help="commit and push the result (GitHub Actions only)")
    args = ap.parse_args(argv)
    cfg = load_config()
    alt = settings(cfg)
    key = vault.key_from_lock(store.load_lock())
    try:
        raw = vault.open_request(key, args.request, ("alternatives", "alt-decide"))
        request = validate(raw, alt, cfg)
    except (vault.BadRequest, ValueError) as e:
        sys.exit(f"::error::{e}")

    if request["kind"] == "alt-decide":
        def apply():
            book = cache.load(key, request["bank"])
            out = cache.decide(book, request["decisions"])
            cache.save(key, request["bank"], book)
            return out
        out = sync.publish(apply, ["site/data/staff"], f"Alternatives decisions {request['ticket']}") if args.push else apply()
        log(f"Variant bank: {out['applied']} decision(s) saved, {len(out['skipped'])} skipped.")
        set_output("ok", "true")
        return 0

    figs = bank_paths(cfg, request["bank"])["data"] / "figures"     # pictures cut out of the original pages (public, see pictures.py)
    keep = [figs.resolve().relative_to(Path(__file__).resolve().parent.parent.parent).as_posix()] if figs.is_dir() else []
    def save_progress(part, snap):
        def apply():
            merged = merge_book(key, request["bank"], snap)
            cache.save(key, request["bank"], merged)
            save_result(key, request["bank"], part, merged)
        sync.publish(apply, ["site/data/staff", *keep], f"Alternatives {request['ticket']} (progress {part['done']}/{part['total']})")
    result, book = run(request, cfg, key, checkpoint=save_progress if args.push else None)
    u = result["usage"]
    n = sum(s.get("generated", 0) for it in result["items"].values() for s in it.values() if isinstance(s, dict))
    c = sum(s.get("cached", 0) for it in result["items"].values() for s in it.values() if isinstance(s, dict))
    log(f"Alternatives for {request['bank']}: {len(result['items'])} question(s), {c} variant(s) from the bank, {n} new, "
        f"{u['calls']} call(s), {u['input']:,} input tokens, {u['output']:,} output tokens, about ${u['usd']:.3f}."
        + (f" {result['error']}" if result.get("error") else ""))

    def save():
        merged = merge_book(key, request["bank"], book)
        cache.save(key, request["bank"], merged)
        save_result(key, request["bank"], result, merged)
    sync.publish(save, ["site/data/staff", *keep], f"Alternatives {request['ticket']}") if args.push else save()
    set_output("ok", "false" if result.get("error") else "true")
    return 0

