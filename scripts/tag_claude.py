"""Stage 2, the paid way: tag every remaining question with Claude in one go.

Instead of a few Gemini requests an hour, this sends every untagged question to Claude's
Message Batches API at once. A batch is one upload holding all the requests; Anthropic works
through it in the background (usually within an hour, at most 24 hours) and charges half the
normal price. The questions, prompts and checks are exactly those of tag.py.

Three steps (the workflow .github/workflows/tag-claude.yml runs them in order):
  python scripts/tag_claude.py submit              # build and send the batch; prints its id
  python scripts/tag_claude.py wait   --batch ID   # check every minute until it has finished
  python scripts/tag_claude.py apply  --batch ID   # save the answers into each bank's tags.json

A batch can hold at most 256 MB, so if the question images add up to more than that the
questions are split over two or more batches, and ID is a comma-separated list.

Placement mode: new questions from scripts/ingest_papers.py have no topic section, and nothing is tagged until
they have one. Run the same three steps with --mode place on submit first (the workflow has a "mode" choice):
  python scripts/tag_claude.py submit --mode place   # Claude chooses a section for each section-less question
then run it again without --mode to tag them. Requests are cheap (no thinking, short answers). The prompt and
checks are those of place.py, the same as the hourly Gemini run uses.

Other options:
  submit --dry-run          # build the requests and show the size and estimated cost, send nothing
  submit --bank biology-p4  # only one bank
  submit --max-usd 40       # refuse to send if the estimated cost is higher than this
  submit --limit 10         # a pilot: only 10 requests from each bank (to check quality and real cost)
  submit --effort low       # override the effort set in config.yaml

The key is read from the environment variable CLAUDE_API_KEY (the repository secret).
"""
import argparse
import base64
import io
import json
import math
import os
import re
import sys
import time
from pathlib import Path

from PIL import Image

import place
from common import get_bank, iter_banks, load_config, load_json, parse_json_text, save_json
from tag import (_physics_done, apply_results, batch_prompt, load_bank, mark_repeats,
                 pending_in, question_images, record_failure, reopen_failed, save_placements)

KEY_VAR = "CLAUDE_API_KEY"
MAX_BATCH_BYTES = 200_000_000     # Anthropic's limit is 256 MB per batch; leave room for the JSON around it
ID_RE = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")
SEP = "_"                         # bank ids and question ids never contain an underscore
PLACE = "place"                   # label prefix of placement requests (a bank id never starts "place_")


def settings(cfg):
    c = dict(cfg.get("claude_tagging") or {})
    c.setdefault("model", "claude-sonnet-5-5")
    c.setdefault("effort", "medium")
    c.setdefault("max_tokens", 16000)
    c.setdefault("max_usd", 60)
    c.setdefault("prices", {"input": 1.0, "output": 5.0})   # US$ per million tokens, batch (half) price
    c.setdefault("output_tokens_per_question", 800)         # for the estimate only; includes thinking
    c.setdefault("max_image_edge", {"mcq": 0, "structured": 1200})   # pixels; 0 = send as scanned
    c.setdefault("place_effort", "low")                      # placement is a simple choice, so little thinking
    c.setdefault("place_output_tokens_per_question", 150)    # for the estimate only
    return c


def make_client():
    key = os.environ.get(KEY_VAR, "").strip()
    if not key:
        sys.exit(f"{KEY_VAR} is not set. Add your Claude API key as the repository secret {KEY_VAR}.")
    import anthropic
    return anthropic.Anthropic(api_key=key, max_retries=4)


def gh_output(**values):
    """Pass values to later workflow steps (does nothing outside GitHub Actions)."""
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            for k, v in values.items():
                f.write(f"{k}={v}\n")


# ---------------------------------------------------------------- which questions
def ready_banks(cfg, only=None, retry_failed=False, mode="tag"):
    """Banks with untagged questions whose subject's syllabus has already been read.
    In place mode: banks with questions that still need a section (no syllabus needed)."""
    ids = [get_bank(cfg, only)["id"]] if only else [i for i, _ in iter_banks(cfg)]
    out = []
    for bank_id in ids:
        b = load_bank(cfg, bank_id)
        if mode == "place":
            if b and retry_failed:
                gone = [i for i, p in b["placements"].items() if p.get("status") == "failed"]
                for i in gone:           # in memory only: the answers saved later replace these records
                    del b["placements"][i]
                if gone:
                    print(f"{bank_id}: including {len(gone)} question(s) that failed before.")
            if b and place.unplaced(b):
                out.append(b)
            continue
        if b and retry_failed:
            n = reopen_failed(b["tags"])      # in memory only: the answers saved later replace these records
            if n:
                print(f"{bank_id}: including {n} question(s) that failed before.")
        if not b or not pending_in(b):
            continue
        syllabus = load_json(b["paths"]["syllabus"])
        if not syllabus or not (syllabus.get("complete") or _physics_done(cfg, b["cfg"], syllabus)):
            print(f"{bank_id}: skipped - its syllabus has not been read yet (the Gemini workflow does that).")
            continue
        b["syllabus"] = syllabus
        out.append(b)
    return out


def batches_of(bank):
    """(chapter, questions) groups of the size set by questions_per_request, as in tag.py."""
    size = bank["cfg"]["questions_per_request"]
    by_chapter = {}
    for q in pending_in(bank):
        by_chapter.setdefault(q["chapter"], []).append(q)
    return [(ch, qs[i:i + size]) for ch, qs in sorted(by_chapter.items())
            for i in range(0, len(qs), size)]


def custom_id(bank_id, batch):
    """The request's label, from which apply() works out the bank and questions again."""
    cid = SEP.join([bank_id] + [q["id"] for q in batch])
    if not ID_RE.match(cid):
        raise ValueError(f"cannot label a request {cid!r}: make questions_per_request smaller")
    return cid


def parse_custom_id(cid):
    bank_id, *qids = cid.split(SEP)
    return bank_id, qids


def place_custom_id(bank_id, batch):
    cid = PLACE + SEP + custom_id(bank_id, batch)
    if not ID_RE.match(cid):
        raise ValueError(f"cannot label a request {cid!r}: make placement_per_request smaller")
    return cid


def split_label(cid):
    """(mode, bank id, question ids) for any request label."""
    mode = "place" if cid.startswith(PLACE + SEP) else "tag"
    return (mode, *parse_custom_id(cid[len(PLACE) + 1:] if mode == "place" else cid))


def place_groups(bank, cfg):
    """(None, questions) groups of placement_per_request section-less questions."""
    size = cfg["gemini"].get("placement_per_request", place.DEFAULT_PER_REQUEST)
    todo = place.unplaced(bank)
    return [(None, todo[i:i + size]) for i in range(0, len(todo), size)]


# ---------------------------------------------------------------- building requests
def image_block(path, max_edge=0):
    """The image as a content block, shrunk first if its longer side is over max_edge pixels.
    Claude charges by image area, so a full exam page at 1200 px costs about half as much as
    at scan resolution and is still easily readable."""
    with Image.open(path) as im:
        if max_edge and max(im.size) > max_edge:
            im = im.copy()
            im.thumbnail((max_edge, max_edge), Image.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, "PNG")
            raw, size = buf.getvalue(), im.size
        else:
            raw, size = Path(path).read_bytes(), im.size
    data = base64.standard_b64encode(raw).decode("ascii")
    return {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": data}}, size


def image_tokens(w, h, max_edge=2576, max_tokens=4784):
    """Input tokens for an image of w x h pixels on current Claude models: one per 28 x 28 tile,
    after Claude shrinks anything over 2576 px or 4784 tiles."""
    scale = min(1.0, max_edge / max(w, h))
    while scale > 0 and math.ceil(w * scale / 28) * math.ceil(h * scale / 28) > max_tokens:
        scale *= 0.99
    return math.ceil(w * scale / 28) * math.ceil(h * scale / 28)


def build_requests(cfg, banks, cs, effort=None, limit=None, mode="tag"):
    """Every request (or `limit` from each bank), plus an estimate of the input tokens."""
    requests, tokens = [], 0
    effort = effort or (cs["place_effort"] if mode == "place" else None)
    for b in banks:
        max_edge = cs["max_image_edge"].get(b["cfg"]["kind"], 0)
        groups = place_groups(b, cfg) if mode == "place" else batches_of(b)
        if limit is not None:   # a pilot: spread over the bank's topics, not just its first one
            groups = groups[::max(1, len(groups) // limit)][:limit]
        for chapter, batch in groups:
            if mode == "place":
                parts, _ = place.build_request(b, batch, question_images)
            else:
                parts, _ = batch_prompt(cfg, b["cfg"], batch, chapter, b["syllabus"], b["sections"],
                                        b["chapter_titles"].get(chapter, ""))
            content = []
            for p in parts:
                if isinstance(p, Path):
                    block, size = image_block(p, max_edge)
                    content.append(block)
                    tokens += image_tokens(*size)
                else:
                    content.append({"type": "text", "text": p})
                    tokens += len(p) // 4
            requests.append({
                "custom_id": (place_custom_id if mode == "place" else custom_id)(b["id"], batch),
                "params": {
                    "model": cs["model"],
                    "max_tokens": cs["max_tokens"],
                    "output_config": {"effort": effort or cs["effort"]},
                    "messages": [{"role": "user", "content": content}],
                },
            })
    return requests, tokens


def split_by_size(requests):
    """Groups of requests that each fit in one batch."""
    groups, current, size = [], [], 0
    for r in requests:
        n = len(json.dumps(r))
        if current and size + n > MAX_BATCH_BYTES:
            groups.append(current)
            current, size = [], 0
        current.append(r)
        size += n
    if current:
        groups.append(current)
    return groups


# ---------------------------------------------------------------- steps
def submit(args):
    cfg = load_config()
    cs = settings(cfg)
    mode = args.mode
    banks = ready_banks(cfg, args.bank, args.retry_failed, mode)
    if not banks:
        print("Nothing to place: every question already has a section." if mode == "place" else
              "Nothing to tag: every question whose syllabus has been read is already tagged.")
        gh_output(batch="")
        return
    for b in banks:
        n = len(place.unplaced(b)) if mode == "place" else len(pending_in(b))
        print(f"{b['id']}: {n} questions to {'file under a section' if mode == 'place' else 'tag'}")
    requests, in_tokens = build_requests(cfg, banks, cs, args.effort, args.limit, mode)
    questions = sum(len(split_label(r["custom_id"])[2]) for r in requests)
    per_q = cs["place_output_tokens_per_question"] if mode == "place" else cs["output_tokens_per_question"]
    out_tokens = questions * per_q
    p = cs["prices"]
    estimate = (in_tokens * p["input"] + out_tokens * p["output"]) / 1e6
    groups = split_by_size(requests)
    mb = sum(len(json.dumps(r)) for r in requests) / 1e6
    print(f"\n{len(requests)} requests for {questions} questions, in {len(groups)} batch(es) ({mb:.0f} MB), "
          f"using {cs['model']} at effort "
          f"{args.effort or (cs['place_effort'] if mode == 'place' else cs['effort'])}"
          f"{' (placement)' if mode == 'place' else ''}.")
    print(f"Estimated cost: about ${estimate:.2f} "
          f"(~{in_tokens / 1e6:.1f}M tokens in, ~{out_tokens / 1e6:.1f}M out, batch prices).")
    max_usd = args.max_usd if args.max_usd is not None else cs["max_usd"]
    if args.dry_run:
        print("Dry run: nothing sent.")
        return
    if estimate > max_usd:
        sys.exit(f"The estimate is above the spending cap of ${max_usd}. Raise max_usd to go ahead.")

    client = make_client()
    running = [b.id for b in client.messages.batches.list(limit=20)
               if b.processing_status in ("in_progress", "canceling")]
    if running and not args.force:
        sys.exit("A Claude batch is already being processed (" + ", ".join(running) + "). So that the "
                 "same questions are not paid for twice, nothing was sent. Run the workflow again with "
                 "that id in 'batch' to collect it, or wait for it to finish.")
    ids = []
    for group in groups:
        batch = client.messages.batches.create(requests=group)
        ids.append(batch.id)
        print(f"Sent batch {batch.id} ({len(group)} requests).")
    print(f"\nBatch id(s): {','.join(ids)}  (keep this: it is needed to collect the results)")
    gh_output(batch=",".join(ids))


def wait(args):
    client = make_client()
    ids = [i for i in args.batch.split(",") if i]
    deadline = time.time() + args.max_minutes * 60
    while True:
        states = [client.messages.batches.retrieve(i) for i in ids]
        left = sum(s.request_counts.processing for s in states)
        if all(s.processing_status == "ended" for s in states):
            print("All batches have finished.")
            gh_output(done="true")
            return
        if time.time() > deadline:
            print(f"Still working ({left} requests left); this job will hand over to a new one.")
            gh_output(done="false")
            return
        print(f"{time.strftime('%H:%M')} {left} requests still being processed", flush=True)
        time.sleep(60)


def apply_placement(item, qids, b, by_id, max_attempts, counts, usage):
    """Save one placement request's answer into the bank (in memory; the caller saves the files)."""
    # skip questions that got a section or were settled since the batch was sent; keep "failed" ones, as for tags
    batch = [by_id[i] for i in qids if i in by_id and not by_id[i].get("section")
             and b["placements"].get(i, {}).get("status") not in ("placed", "unplaced")]
    counts["skipped"] += len(qids) - len(batch)
    if not batch:
        return
    r = item.result
    if r.type != "succeeded":
        counts["errored"] += len(batch)      # errored, expired or cancelled: leave them for another run
        if r.type == "errored" and getattr(r.error.error, "type", "") == "invalid_request_error":
            place.apply_results(None, batch, {"valid_sections": set()}, b, max_attempts)
        return
    msg = r.message
    usage["in"] += (msg.usage.input_tokens or 0) + (msg.usage.cache_read_input_tokens or 0) \
        + (msg.usage.cache_creation_input_tokens or 0)
    usage["out"] += msg.usage.output_tokens or 0
    text = "".join(blk.text for blk in msg.content if blk.type == "text")
    try:
        result = parse_json_text(text)
    except ValueError:
        result = None
        print(f"  {item.custom_id}: the answer was not valid JSON; it began {text.strip()[:160]!r}")
    check = {"valid_sections": {s["code"] for s in b["sections"]}}
    answered = result.get("results") if isinstance(result, dict) else result
    got = {str(r.get("id")) for r in answered if isinstance(r, dict)} if isinstance(answered, list) else set()
    missing = [q["id"] for q in batch if q["id"] not in got]
    if missing and result is not None:   # parsed, but not in the shape (or with the ids) we asked for
        print(f"  {item.custom_id}: no answer found for {', '.join(missing)}; "
              f"it returned {type(result).__name__} {sorted(got)[:8]}; the reply began {text.strip()[:300]!r}")
    ok = place.apply_results(result, batch, check, b, max_attempts)
    counts["saved"] += ok
    counts["invalid"] += len(batch) - ok


def apply(args):
    cfg = load_config()
    cs = settings(cfg)
    max_attempts = cfg["gemini"]["max_attempts"]
    client = make_client()
    banks, placing = {}, set()
    counts = {"saved": 0, "invalid": 0, "errored": 0, "skipped": 0}
    usage = {"in": 0, "out": 0}
    for batch_id in [i for i in args.batch.split(",") if i]:
        for item in client.messages.batches.results(batch_id):
            mode, bank_id, qids = split_label(item.custom_id)
            if bank_id not in banks:
                banks[bank_id] = load_bank(cfg, bank_id)
                banks[bank_id]["syllabus"] = load_json(banks[bank_id]["paths"]["syllabus"])
            b = banks[bank_id]
            by_id = {q["id"]: q for q in b["questions"]}
            if mode == "place":
                placing.add(bank_id)
                apply_placement(item, qids, b, by_id, cfg["gemini"]["max_attempts"], counts, usage)
                continue
            # skip only questions that are tagged (or removed) since the batch was sent. One marked "failed" is
            # kept: a --retry-failed batch is sent for exactly those, and the file on disk still says "failed".
            batch = [by_id[i] for i in qids if i in by_id and b["tags"].get(i, {}).get("status") != "done"]
            counts["skipped"] += len(qids) - len(batch)
            if not batch:
                continue
            r = item.result
            if r.type != "succeeded":
                # errored, expired or cancelled: nothing was tagged; leave the questions for another run
                counts["errored"] += len(batch)
                if r.type == "errored" and getattr(r.error.error, "type", "") == "invalid_request_error":
                    for q in batch:
                        record_failure(b["tags"], q["id"], f"request refused: {r.error.error.message}",
                                       max_attempts)
                continue
            msg = r.message
            usage["in"] += (msg.usage.input_tokens or 0) + (msg.usage.cache_read_input_tokens or 0) \
                + (msg.usage.cache_creation_input_tokens or 0)
            usage["out"] += msg.usage.output_tokens or 0
            text = "".join(blk.text for blk in msg.content if blk.type == "text")
            try:
                result = parse_json_text(text)
            except ValueError:
                result = None
            chapter = batch[0]["chapter"]
            _, check = batch_prompt(cfg, b["cfg"], batch, chapter, b["syllabus"], b["sections"],
                                    b["chapter_titles"].get(chapter, ""))
            ok = apply_results(result, batch, check, b["tags"], msg.model, max_attempts)
            counts["saved"] += ok
            counts["invalid"] += len(batch) - ok

    print()
    for bank_id in sorted(placing):
        save_placements(banks[bank_id])
        print(place.summary(banks[bank_id]))
    for bank_id, b in banks.items():
        if bank_id in placing and not b["tags"]:
            continue
        extra = ""
        if b["cfg"]["kind"] == "mcq" or b["cfg"].get("focus") == "theory":
            extra = f", {mark_repeats(b['questions'], b['tags'])} marked as repeats"
        save_json(b["paths"]["tags"], b["tags"])
        tags = b["tags"]
        tagged = sum(1 for t in tags.values() if t.get("status") == "done")
        print(f"{b['id']}: tagged {tagged}/{len(b['questions'])} questions{extra}.")
    p = cs["prices"]
    cost = (usage["in"] * p["input"] + usage["out"] * p["output"]) / 1e6
    print(f"\nSaved tags or sections for {counts['saved']} questions. {counts['invalid']} answers failed the checks "
          f"(they stay untagged for another run), {counts['errored']} questions were in requests that "
          f"failed, {counts['skipped']} were already tagged.")
    print(f"Tokens: {usage['in']:,} in, {usage['out']:,} out - about ${cost:.2f} at batch prices.")
    answered = counts["saved"] + counts["invalid"]
    if answered:
        print(f"Per question: {usage['in'] // answered:,} tokens in, {usage['out'] // answered:,} out "
              f"(set output_tokens_per_question in config.yaml to this for better estimates).")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="step", required=True)
    s = sub.add_parser("submit")
    s.add_argument("--bank")
    s.add_argument("--mode", choices=["tag", "place"], default="tag",
                   help="tag (default): tag questions; place: first give section-less questions a section")
    s.add_argument("--max-usd", type=float)
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--retry-failed", action="store_true",
                   help="also send the questions that gave up after their last attempts")
    s.add_argument("--limit", type=int, help="only send this many requests from each bank (a pilot)")
    s.add_argument("--effort", choices=["low", "medium", "high"], help="override config.yaml")
    s.add_argument("--force", action="store_true", help="send even if another batch is still running")
    w = sub.add_parser("wait")
    w.add_argument("--batch", required=True)
    w.add_argument("--max-minutes", type=float, default=330)
    a = sub.add_parser("apply")
    a.add_argument("--batch", required=True)
    args = ap.parse_args()
    {"submit": submit, "wait": wait, "apply": apply}[args.step](args)


if __name__ == "__main__":
    main()
