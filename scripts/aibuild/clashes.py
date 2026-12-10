"""The clash list: which pairs of questions should not share a paper, remembered between builds.

Why it exists. The AI reviewer finds give-aways and overlaps afresh on every build or check, then forgets them. This module
remembers them, so a pair that was found once (or that a teacher has judged) is handled by code the next time, without
paying for the AI to rediscover it and without it being flagged again when a teacher has said it is fine.

Where it lives: site/data/staff/clashes.enc, ENCRYPTED with the staff key like the build results. (This repository is
public, and a clash record holds the ids of reserved questions and an explanation that can quote their wording.) The file
is gzip-compressed JSON, shaped:

  {"version": 1,
   "pairs": {"<kind>|<id>|<id>": {
       "ids":        ["physics-p4/p4-12", "physics-p4/p4-31"],   the two questions; for a give-away the earlier one first
       "kind":       "giveaway" | "overlap",
       "status":     "suggested" | "confirmed" | "dismissed",
       "explanation": "one or two sentences",
       "source":     "ai" | "teacher",                           who first recorded it
       "seen":       3,                                          how many separate runs the AI reported it
       "first_seen": "2026-12-10", "last_seen": "2026-12-12",
       "decided":    "2026-12-11" | null,                        when a teacher last chose confirmed / dismissed
       "hashes":     {"physics-p4/p4-12": "a1b2c3d4e5f6", ...}}}}   fingerprints of the questions' text when recorded

The ids are always "canonical": "<bank>/<id>" (the way a mixed paper writes them), so a clash found in a single-paper
build is the same clash in a mixed paper. The key is the kind and the two ids sorted, so A-B and B-A are one record.

What each status does:
  suggested  the AI reported it once or twice. Shown to teachers, changes nothing.
  confirmed  a teacher agreed (or the AI reported it in `confirm_after` separate runs). Code keeps the pair out of one
             paper: the AI is told, a choice containing both is refused, and no swap may bring them together.
  dismissed  a teacher said it is fine. The AI is told not to report it and any such report is dropped.
A record whose questions have since been edited (a hash no longer matches) is STALE: it is ignored until the AI reports the
pair again, which starts it over as a fresh suggestion.

Only the two kinds that are about a pair of questions are kept: "giveaway" and "overlap". "flow" (order) problems depend on
the whole paper, not a pair, so they are not remembered.
"""
import datetime
import hashlib
import re

KINDS = ("giveaway", "overlap")
STATUSES = ("suggested", "confirmed", "dismissed")
DECISIONS = ("confirmed", "dismissed", "suggested", "forget")     # what a teacher may send: forget deletes the record
CONFIRM_AFTER = 3          # separate runs that report a pair before it counts as confirmed (0 = the AI never confirms alone)
MAX_PAIRS = 2000
MAX_EXPLANATION = 400
CANON_RE = re.compile(r"^[\w.\-]{1,60}/[\w.\-]{1,60}$")


def empty():
    return {"version": 1, "pairs": {}}


def today():
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


# ---------------------------------------------------------------- ids and fingerprints
def canon(item):
    """The canonical id of a pool item: '<bank>/<id>' (a mixed pool's ids already are)."""
    return item["id"] if "/" in item["id"] else f"{item['bank']}/{item['id']}"


def canon_map(pool):
    """{canonical id: pool id} for every question in a pool."""
    return {canon(i): qid for qid, i in pool.items()}


def pair_key(kind, a, b):
    x, y = sorted((a, b))
    return f"{kind}|{x}|{y}"


def fingerprint(item):
    """A short hash of what a clash depends on: the question's text and its answer or mark scheme."""
    raw = "\n".join((item.get("text") or "", item.get("answer") or "", item.get("scheme") or ""))
    return hashlib.sha256(raw.encode()).hexdigest()[:12]


# ---------------------------------------------------------------- reading the list for one paper
def active(book, pool):
    """The records that apply to this pool: both questions are in it and neither has changed since the record was made.
    Returns {key: record}, each with an extra "pids" (the two POOL ids, in the record's order)."""
    out = {}
    by_canon = canon_map(pool)
    for key, rec in ((book or {}).get("pairs") or {}).items():
        ids = rec.get("ids") or []
        if len(ids) != 2 or any(c not in by_canon for c in ids):
            continue
        hashes = rec.get("hashes") or {}
        if any(c in hashes and hashes[c] != fingerprint(pool[by_canon[c]]) for c in ids):
            continue                                       # stale: a question was edited after this was recorded
        out[key] = dict(rec, pids=[by_canon[c] for c in ids])
    return out


def with_status(recs, status):
    return [r for r in recs.values() if r.get("status") == status]


def in_paper(recs, order, status):
    """Records of this status whose two questions are both in `order`."""
    here = set(order)
    return [r for r in with_status(recs, status) if all(p in here for p in r["pids"])]


def problems(order, recs):
    """Rule-breaking text for each confirmed clash with both questions in `order` (empty = fine). Code uses this to refuse
    an AI choice or a swap, exactly as it does for a wrong question count."""
    return [f"{r['pids'][0]} and {r['pids'][1]} are a confirmed {r['kind']} clash, so they cannot be in one paper"
            for r in in_paper(recs, order, "confirmed")]


def partners(recs, qid):
    """Ids that are in a confirmed clash with qid."""
    out = set()
    for r in with_status(recs, "confirmed"):
        if qid in r["pids"]:
            out.update(p for p in r["pids"] if p != qid)
    return out


def drop_dismissed(concerns, recs):
    """The concerns minus any two-question one a teacher has dismissed (the AI is also told, but code does not rely on it)."""
    gone = {(r["kind"], frozenset(r["pids"])) for r in with_status(recs, "dismissed")}
    return [c for c in concerns if not (len(c["ids"]) == 2 and (c["kind"], frozenset(c["ids"])) in gone)]


def known_concerns(order, recs, existing=()):
    """Free 'concerns' for confirmed clashes inside a paper being checked, skipping pairs the AI already reported."""
    reported = {(c["kind"], frozenset(c["ids"])) for c in existing if len(c["ids"]) == 2}
    out = []
    for r in in_paper(recs, order, "confirmed"):
        if (r["kind"], frozenset(r["pids"])) in reported:
            continue
        ids = sorted(r["pids"], key=order.index) if r["kind"] == "overlap" else list(r["pids"])
        out.append({"ids": ids, "kind": r["kind"], "known": True, "replace": "",
                    "explanation": f"Known clash: {r.get('explanation') or 'recorded earlier'}"})
    return out


def annotate(concerns, pool, book):
    """Add to each two-question concern what the website needs to act on it: "cids" (canonical ids), "key", and "status"
    (suggested / confirmed / dismissed from the list, '' if the pair is not in it). Returns new dicts."""
    by_pool = {qid: canon(i) for qid, i in pool.items()}
    recs = active(book, pool)
    out = []
    for c in concerns:
        c = dict(c)
        if len(c["ids"]) == 2 and c["kind"] in KINDS and all(i in by_pool for i in c["ids"]):
            cids = [by_pool[i] for i in c["ids"]]
            key = pair_key(c["kind"], *cids)
            rec = recs.get(key)                      # active() keeps each record under the same key made here
            c.update(cids=cids, key=key, status=rec["status"] if rec else "")
        out.append(c)
    return out


# ---------------------------------------------------------------- writing the list
def found_records(concerns, pool):
    """What a run found, ready for record(): [{ids (canonical), kind, explanation, hashes}], one per pair."""
    out, seen = [], set()
    for c in concerns:
        if len(c["ids"]) != 2 or c["kind"] not in KINDS or any(i not in pool for i in c["ids"]) or c["ids"][0] == c["ids"][1]:
            continue
        cids = [canon(pool[i]) for i in c["ids"]]
        key = pair_key(c["kind"], *cids)
        if key in seen:
            continue
        seen.add(key)
        out.append({"ids": cids, "kind": c["kind"], "explanation": str(c.get("explanation") or "")[:MAX_EXPLANATION],
                    "hashes": {canon(pool[i]): fingerprint(pool[i]) for i in c["ids"]}})
    return out


def record(book, found, confirm_after=CONFIRM_AFTER, max_pairs=MAX_PAIRS, now=None):
    """Add what one run found to the list (changed in place; returns how many pairs are new). Each pair counts once per run,
    however many review rounds reported it."""
    book.setdefault("version", 1)
    pairs = book.setdefault("pairs", {})
    day = now or today()
    new = 0
    for f in found:
        key = pair_key(f["kind"], *f["ids"])
        rec = pairs.get(key)
        hashes = f.get("hashes") or {}
        stale = rec is not None and any(c in (rec.get("hashes") or {}) and rec["hashes"][c] != h for c, h in hashes.items())
        if rec is None or stale:
            pairs[key] = {"ids": list(f["ids"]), "kind": f["kind"], "status": "suggested", "explanation": f["explanation"],
                          "source": "ai", "seen": 1, "first_seen": day, "last_seen": day, "decided": None, "hashes": hashes}
            new += rec is None
            rec = pairs[key]
        else:
            rec["seen"] = int(rec.get("seen", 0)) + 1
            rec["last_seen"] = day
            rec["hashes"] = dict(rec.get("hashes") or {}, **hashes)
            if not rec.get("explanation"):
                rec["explanation"] = f["explanation"]
        if rec["status"] == "suggested" and confirm_after and rec["seen"] >= confirm_after:
            rec["status"] = "confirmed"
    trim(book, max_pairs)
    return new


def decide(book, decisions, hashes_for=None, max_pairs=MAX_PAIRS, now=None):
    """Apply a teacher's decisions: [{"ids": [a, b], "kind", "status": confirmed|dismissed|suggested|forget, "explanation"?}].
    A pair that is not in the list yet (the teacher spotted it themselves) is added. hashes_for(ids) -> {id: hash} gives a
    new record its fingerprints. Returns {"applied": n, "skipped": [why, ...]}."""
    pairs = book.setdefault("pairs", {})
    book.setdefault("version", 1)
    day = now or today()
    applied, skipped = 0, []
    for d in decisions:
        ids, kind, status = d.get("ids"), d.get("kind"), d.get("status")
        if (not isinstance(ids, list) or len(ids) != 2 or not all(isinstance(i, str) and CANON_RE.match(i) for i in ids)
                or ids[0] == ids[1] or kind not in KINDS or status not in DECISIONS):
            skipped.append("a decision was not valid")
            continue
        key = pair_key(kind, *ids)
        if status == "forget":
            applied += pairs.pop(key, None) is not None
            continue
        rec = pairs.get(key)
        if rec is None:
            rec = pairs[key] = {"ids": list(ids), "kind": kind, "status": "suggested", "source": "teacher", "seen": 0,
                                "first_seen": day, "last_seen": day, "decided": None,
                                "explanation": str(d.get("explanation") or "")[:MAX_EXPLANATION],
                                "hashes": (hashes_for(ids) if hashes_for else {}) or {}}
        elif not rec.get("hashes") and hashes_for:
            rec["hashes"] = hashes_for(ids) or {}
        if d.get("explanation") and rec.get("source") == "teacher":
            rec["explanation"] = str(d["explanation"])[:MAX_EXPLANATION]        # a teacher's own wording replaces nothing the AI wrote
        rec["status"] = status
        rec["decided"] = day if status != "suggested" else None
        applied += 1
    trim(book, max_pairs)
    return {"applied": applied, "skipped": skipped}


def trim(book, max_pairs=MAX_PAIRS):
    """Keep the list to max_pairs: the oldest-seen suggestions go first, a teacher's decisions last."""
    pairs = book.get("pairs") or {}
    extra = len(pairs) - max_pairs
    if extra <= 0:
        return
    order = sorted(pairs, key=lambda k: (pairs[k]["status"] != "suggested", pairs[k].get("last_seen") or ""))
    for k in order[:extra]:
        del pairs[k]


# ---------------------------------------------------------------- the file
def path():
    import store
    return store.STAFF / "clashes.enc"


def load(key):
    import store
    book = store.read_sealed(key, path(), None) or empty()
    book.setdefault("pairs", {})
    return book


def save(key, book):
    import store
    if book.get("pairs"):
        store.write_sealed(key, path(), book)
    elif path().exists():
        path().unlink()
