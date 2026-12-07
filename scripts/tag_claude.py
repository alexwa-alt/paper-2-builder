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

from common import get_bank, iter_banks, load_config, load_json, parse_json_text, save_json
from tag import (_physics_done, apply_results, batch_prompt, load_bank, mark_repeats,
                 pending_in, record_failure, reopen_failed)

KEY_VAR = "CLAUDE_API_KEY"
MAX_BATCH_BYTES = 200_000_000     # Anthropic's limit is 256 MB per batch; leave room for the JSON around it
ID_RE = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")
SEP = "_"                         # bank ids and question ids never contain an underscore


def settings(cfg):
    c = dict(cfg.get("claude_tagging") or {})
    c.setdefault("model", "claude-sonnet-5-5")
    c.setdefault("effort", "medium")
    c.setdefault("max_tokens", 16000)
    c.setdefault("max_usd", 60)
    c.setdefault("prices", {"input": 1.0, "output": 5.0})   # US$ per million tokens, batch (half) price
    c.setdefault("output_tokens_per_question", 800)         # for the estimate only; includes thinking
    c.setdefault("max_image_edge", {"mcq": 0, "structured": 1200})   # pixels; 0 = send as scanned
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
def ready_banks(cfg, only=None, retry_failed=False):
    """Banks with untagged questions whose subject's syllabus has already been read."""
    ids = [get_bank(cfg, only)["id"]] if only else [i for i, _ in iter_banks(cfg)]
    out = []
    for bank_id in ids:
        b = load_bank(cfg, bank_id)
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


def build_requests(cfg, banks, cs, effort=None, limit=None):
    """Every request (or `limit` from each bank), plus an estimate of the input tokens."""
    requests, tokens = [], 0
    for b in banks:
        max_edge = cs["max_image_edge"].get(b["cfg"]["kind"], 0)
        groups = batches_of(b)
        if limit is not None:   # a pilot: spread over the bank's topics, not just its first one
            groups = groups[::max(1, len(groups) // limit)][:limit]
        for chapter, batch in groups:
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
                "custom_id": custom_id(b["id"], batch),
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
    banks = ready_banks(cfg, args.bank, args.retry_failed)
    if not banks:
        print("Nothing to tag: every question whose syllabus has been read is already tagged.")
        gh_output(batch="")
        return
    for b in banks:
        print(f"{b['id']}: {len(pending_in(b))} questions to tag")
    requests, in_tokens = build_requests(cfg, banks, cs, args.effort, args.limit)
    questions = sum(len(parse_custom_id(r["custom_id"])[1]) for r in requests)
    out_tokens = questions * cs["output_tokens_per_question"]
    p = cs["prices"]
    estimate = (in_tokens * p["input"] + out_tokens * p["output"]) / 1e6
    groups = split_by_size(requests)
    mb = sum(len(json.dumps(r)) for r in requests) / 1e6
    print(f"\n{len(requests)} requests for {questions} questions, in {len(groups)} batch(es) ({mb:.0f} MB), "
          f"using {cs['model']} at effort {args.effort or cs['effort']}.")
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


def apply(args):
    cfg = load_config()
    cs = settings(cfg)
    max_attempts = cfg["gemini"]["max_attempts"]
    client = make_client()
    banks = {}
    counts = {"saved": 0, "invalid": 0, "errored": 0, "skipped": 0}
    usage = {"in": 0, "out": 0}
    for batch_id in [i for i in args.batch.split(",") if i]:
        for item in client.messages.batches.results(batch_id):
            bank_id, qids = parse_custom_id(item.custom_id)
            if bank_id not in banks:
                banks[bank_id] = load_bank(cfg, bank_id)
                banks[bank_id]["syllabus"] = load_json(banks[bank_id]["paths"]["syllabus"])
            b = banks[bank_id]
            by_id = {q["id"]: q for q in b["questions"]}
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
    for b in banks.values():
        extra = ""
        if b["cfg"]["kind"] == "mcq":
            extra = f", {mark_repeats(b['questions'], b['tags'])} marked as repeats"
        save_json(b["paths"]["tags"], b["tags"])
        tags = b["tags"]
        tagged = sum(1 for t in tags.values() if t.get("status") == "done")
        print(f"{b['id']}: tagged {tagged}/{len(b['questions'])} questions{extra}.")
    p = cs["prices"]
    cost = (usage["in"] * p["input"] + usage["out"] * p["output"]) / 1e6
    print(f"\nSaved tags for {counts['saved']} questions. {counts['invalid']} answers failed the checks "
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
