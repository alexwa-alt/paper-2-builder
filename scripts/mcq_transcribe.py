"""Stage 2e, paid: re-read Paper 2 questions from their pictures into text, so the site can re-typeset a question with its
four options in a different order (the "Add MCQ shuffled copy" print option shuffles options as well as questions).

A printed exam must not contain a typing mistake, so a question is only kept ("safe") when TWO independent readings agree:
the older AI transcription already in tags.json (made for tagging and Kahoot) and the new one made here. If the stem is
nearly the same and all four options are identical after tidying (case, spaces, minus signs, sub/superscript marks), the
question is saved. Anything else is left as its picture, which is always exact. Questions that need a diagram or table,
whose options refer to each other ("A and B", "all of the above") or are themselves drawings are never saved.

  python scripts/mcq_transcribe.py run    [--bank B] [--limit N] [--max-usd 30] [--effort low] [--dry-run]
  python scripts/mcq_transcribe.py import-pilot pilot-reports/mcq-transcribe-pilot.json   # free: reuse a pilot's answers

Results, in each Paper 2 bank's data folder:
  mcq_text.json           {question id: {"stem", "options": [A, B, C, D], "model"}}   the safe ones, read by the site
  mcq_text_rejected.json  {question id: reason}                                       so a re-run never pays for them again
Reserved (staff-only) questions are not in these banks' public files, so they are never sent or saved here.
Needs the environment variable CLAUDE_API_KEY. Questions are sent one at a time, several at once, at normal price.
"""
import argparse
import concurrent.futures as cf
import difflib
import json
import re
import sys
import threading
import time
import unicodedata
from datetime import datetime, timezone

from common import SITE, load_config, parse_json_text, save_json
from tag_claude import image_block, image_tokens, make_client

BANKS = {"physics-p2": "", "biology-p2": "biology/p2", "chemistry-p2": "chemistry/p2"}
PRICES = {"input": 2.0, "output": 10.0}          # US$ per million tokens at normal (not batch) price
STEM_SIMILARITY = 0.92                           # stems must be at least this alike after tidying; options must be identical
TEXT_FILE, REJECT_FILE = "mcq_text.json", "mcq_text_rejected.json"

PROMPT = """You are making an exact text copy of one Cambridge IGCSE multiple-choice question from its picture, so that a \
program can re-lay it out with the four options in a different order. Copy, never improve, summarise or correct.

Reply with one JSON object and nothing else:
{
 "stem": "the question wording before the options, word for word",
 "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
 "stem_needs_picture": true or false,
 "options_need_picture": false or true
}

Rules:
- Write subscripts as _{...} and superscripts as ^{...}, exactly as printed: H_{2}O, CO_{2}, m/s^{2}, 10^{-3}, Ca^{2+}, \
V_{1}. Do not use Unicode sub/superscript characters. Write the minus sign as a plain hyphen-minus.
- stem_needs_picture is true if the stem refers to a diagram, graph, table, photo or apparatus that words cannot replace \
("as shown", "the diagram", "Fig.", a labelled picture, an apparatus drawing).
- options_need_picture is true if ANY option is itself a drawing, graph, labelled diagram, circuit, ray diagram or a table \
layout you cannot write as plain text. Then write "[picture]" for an option that is only a drawing.
- A table with rows of A, B, C, D and several columns is NOT plain text: set stem_needs_picture true.
- If you cannot read something, write "unclear" for that part. Never guess a number or unit."""

_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")
_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉₊₋", "0123456789+-")


# ---------------------------------------------------------------- reading the older transcription
# Same rules as site/kahoot.js parse() and hasNote(): "stem ... A xx B yy C zz D ww", and [notes] mean "needs its picture".
def _has_note(t):
    for m in re.finditer(r"\[([^\]]*)\]", t):
        inner = m.group(1)
        if re.search(r"\s", inner) or len(inner) > 8 or re.match(r"(table|diagram|graph|figure|drawing|photo)", inner, re.I):
            return True
    return False


def parse_old(text):
    """(stem, [4 options]) from the older transcription, or None if it has a picture note, a table or no clear A-D."""
    if not text or "|" in text or _has_note(text):
        return None
    flat = re.sub(r"\s+", " ", text).strip()
    m = re.search(r"(?:^|\s)A[\s.):]+(.+?)\s+B[\s.):]+(.+?)\s+C[\s.):]+(.+?)\s+D[\s.):]+(.+)$", flat)
    if not m:
        return None
    stem, opts = flat[:m.start()].strip(), [o.strip() for o in m.groups()]
    return (stem, opts) if stem and all(opts) else None


# ---------------------------------------------------------------- comparing two readings
def norm(t):
    """Tidy a text for comparing two readings: markup, case, spaces, minus signs. Superscripts stay marked (^), because
    10^3 and 103 are different numbers; subscripts are not (H2O and H_{2}O are the same)."""
    t = unicodedata.normalize("NFC", str(t))
    t = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+", lambda m: "^" + m.group(0).translate(_SUP), t)
    t = t.translate(_SUB)
    t = re.sub(r"\^\{([^}]*)\}", r"^\1", t)
    t = re.sub(r"_\{([^}]*)\}", r"\1", t).replace("_", "")
    t = t.replace("−", "-").replace("–", "-").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    t = re.sub(r"\s+", "", t.lower())
    return t.rstrip(".")


# An option that points at another option, or at letters of the answers, cannot survive being re-ordered.
_ORDER_REF = re.compile(r"(\b(all|none|both|neither)\s+of\s+the\b|\bthe\s+(above|below|previous)\b|\b(option|answer)s?\b|"
                        r"(^|[\s,(])[A-D](?=\s*(,|and\b|or\b|&|\)|$)))", re.I)
_PICTURE = re.compile(r"\[[^\]]*\]|\bunclear\b", re.I)


def order_dependent(options):
    return any(_ORDER_REF.search(o) for o in options)


def verify(old_text, new):
    """(ok, reason). new = {"stem", "options": {"A":...}, "stem_needs_picture", "options_need_picture"}."""
    if not isinstance(new, dict) or not isinstance(new.get("options"), dict):
        return False, "unusable reply"
    if new.get("stem_needs_picture"):
        return False, "stem needs a picture"
    if new.get("options_need_picture"):
        return False, "options need a picture"
    opts = [str(new["options"].get(k, "")).strip() for k in "ABCD"]
    stem = str(new.get("stem", "")).strip()
    if not stem or not all(opts):
        return False, "incomplete"
    if _PICTURE.search(stem + " " + " ".join(opts)):
        return False, "unclear or a picture note"
    if "|" in "".join(opts):
        return False, "table-style options"
    if len({norm(o) for o in opts}) < 4:
        return False, "repeated options"
    if order_dependent(opts):
        return False, "options refer to each other"
    old = parse_old(old_text)
    if not old:
        return False, "no clear earlier reading"
    if [norm(o) for o in old[1]] != [norm(o) for o in opts]:
        return False, "options differ from the earlier reading"
    if difflib.SequenceMatcher(None, norm(old[0]), norm(stem)).ratio() < STEM_SIMILARITY:
        return False, "stem differs from the earlier reading"
    return True, ""


# ---------------------------------------------------------------- the banks
def bank_dir(key):
    return SITE / "data" / BANKS[key] if BANKS[key] else SITE / "data"


def load_bank(key):
    d = bank_dir(key)
    qs = json.loads((d / "questions.json").read_text())["questions"]
    tags = json.loads((d / "tags.json").read_text())
    return d, qs, tags


def read_json(p):
    return json.loads(p.read_text()) if p.exists() else {}


def candidates(key):
    """Questions worth sending: an answer letter, and an earlier reading that is plain text with four clear options."""
    d, qs, tags = load_bank(key)
    done, rejected = read_json(d / TEXT_FILE), read_json(d / REJECT_FILE)
    out = []
    for q in qs:
        if q["id"] in done or q["id"] in rejected or q.get("answer") not in list("ABCD"):
            continue
        old = (tags.get(q["id"]) or {}).get("text", "")
        if parse_old(old) and not q.get("generated") and not q.get("reserved"):
            out.append({"bank": key, "id": q["id"], "image": q.get("image") or q["pages"][0]["image"], "old": old})
    return out


def stamp(model):
    return {"model": model, "updated": datetime.now(timezone.utc).isoformat(timespec="seconds")}


def save_results(key, good, bad):
    d = bank_dir(key)
    text, rej = read_json(d / TEXT_FILE), read_json(d / REJECT_FILE)
    text.update(good)
    rej.update(bad)
    for k in good:
        rej.pop(k, None)
    save_json(d / TEXT_FILE, dict(sorted(text.items(), key=lambda kv: int(re.sub(r"\D", "", kv[0]) or 0))))
    save_json(d / REJECT_FILE, dict(sorted(rej.items(), key=lambda kv: int(re.sub(r"\D", "", kv[0]) or 0))))


# ---------------------------------------------------------------- commands
def cmd_run(args):
    cfg = load_config()
    model = (cfg.get("claude_tagging") or {}).get("model", "claude-sonnet-5-5")
    items = []
    for key in ([args.bank] if args.bank else list(BANKS)):
        items += candidates(key)
    if args.limit:
        items = items[:args.limit]
    est = len(items) * 0.0050
    print(f"{len(items)} questions to read with {model} (effort {args.effort}): estimated US${est:.2f} at normal price "
          f"(the 50-question pilot cost US$0.0045 a question).")
    for key in BANKS:
        print(f"  {key}: {sum(1 for i in items if i['bank'] == key)}")
    if est > args.max_usd:
        sys.exit(f"The estimate is above the cap of US${args.max_usd:.2f}; nothing was sent.")
    if args.dry_run or not items:
        return
    client = make_client()
    lock = threading.Lock()
    good, bad, stats = {}, {}, {"in": 0, "out": 0, "done": 0, "errors": 0, "stop": False}
    why = {}

    def one(it):
        if stats["stop"]:
            return
        block, _ = image_block(SITE / it["image"], 0)
        try:
            msg = client.messages.create(model=model, max_tokens=3000, output_config={"effort": args.effort},
                                         messages=[{"role": "user", "content": [{"type": "text", "text": PROMPT}, block]}])
            new = parse_json_text("".join(b.text for b in msg.content if b.type == "text"))
            usage = (msg.usage.input_tokens, msg.usage.output_tokens)
        except Exception as e:            # one bad answer must not lose the rest of a paid run
            with lock:
                stats["errors"] += 1
                if stats["errors"] > 25:
                    stats["stop"] = True
            print(f"  {it['bank']} {it['id']}: {type(e).__name__}: {str(e)[:120]}")
            return
        ok, reason = verify(it["old"], new)
        with lock:
            stats["in"] += usage[0]
            stats["out"] += usage[1]
            stats["done"] += 1
            if ok:
                good.setdefault(it["bank"], {})[it["id"]] = {
                    "stem": new["stem"].strip(), "options": [new["options"][k].strip() for k in "ABCD"], **stamp(model)}
            else:
                bad.setdefault(it["bank"], {})[it["id"]] = reason
                why[reason] = why.get(reason, 0) + 1
            cost = (stats["in"] * PRICES["input"] + stats["out"] * PRICES["output"]) / 1e6
            if cost > args.max_usd:
                stats["stop"] = True
            if stats["done"] % 100 == 0:
                print(f"  {stats['done']}/{len(items)} read, US${cost:.2f} so far")
                for k in BANKS:                       # save as we go: a stopped run keeps what it has paid for
                    save_results(k, good.pop(k, {}), bad.pop(k, {}))

    with cf.ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(one, items))
    for k in BANKS:
        save_results(k, good.get(k, {}), bad.get(k, {}))
    cost = (stats["in"] * PRICES["input"] + stats["out"] * PRICES["output"]) / 1e6
    print(f"Read {stats['done']} questions for US${cost:.2f}; {stats['errors']} calls failed"
          f"{' (stopped early)' if stats['stop'] else ''}.")
    for reason, n in sorted(why.items(), key=lambda kv: -kv[1]):
        print(f"  not kept ({n}): {reason}")


def needs_markup(*texts):
    """True if a reading written WITHOUT sub/superscript marks could be wrong when printed flat (H2O, m/s^2, Ca2+)."""
    return any(re.search(r"[A-Za-z)]\d|\^|_|[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀₁₂₃₄₅₆₇₈₉]|\d[+-]\b", t) for t in texts)


def cmd_import_pilot(args):
    """Free: keep the pilot's answers that agree with the earlier reading. The pilot asked for plain (unmarked)
    sub/superscripts, so only questions that contain none are kept; the others are left for a full run."""
    rows = json.loads(open(args.file).read())
    seen = {}
    for r in rows:
        key = f"{r['subject']}-p2"
        d, qs, tags = load_bank(key)
        qid = r["id"]
        if qid in seen.get(key, set()):
            continue
        by_id = {q["id"]: q for q in qs}
        if "options" not in r["result"]:
            continue
        old = (tags.get(qid) or {}).get("text", "")
        ok, reason = verify(old, r["result"])
        flat = [r["result"]["stem"]] + list(r["result"]["options"].values())
        good, bad = {}, {}
        if ok and by_id[qid].get("answer") in list("ABCD") and not needs_markup(*flat):
            good[qid] = {"stem": r["result"]["stem"].strip(), "options": [r["result"]["options"][k].strip() for k in "ABCD"],
                         **stamp("pilot")}
        elif not ok:
            bad[qid] = reason
        save_results(key, good, bad)
        print(f"{key} {qid}: {'kept' if good else reason or 'left for a full run (needs sub/superscripts)'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--bank", choices=list(BANKS))
    r.add_argument("--limit", type=int)
    r.add_argument("--effort", default="low", choices=["low", "medium", "high"])
    r.add_argument("--max-usd", type=float, default=30.0, help="stop before sending, or part-way, above this")
    r.add_argument("--workers", type=int, default=8)
    r.add_argument("--dry-run", action="store_true")
    r.set_defaults(fn=cmd_run)
    i = sub.add_parser("import-pilot")
    i.add_argument("file")
    i.set_defaults(fn=cmd_import_pilot)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
