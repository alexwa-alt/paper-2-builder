"""Stage 2c, paid: read every Paper 4 / Paper 6 question (and its mark scheme) with Claude and save a full text version.

Why: the AI paper builder needs to read what each question actually says (its wording, table values, figure
descriptions and mark scheme answers) to spot one question giving away another's answer, or two questions testing the
same thing. tags.json only holds a ~500 character summary, and the mark schemes are only pictures.

It works like tag_claude.py (same Message Batches API, half price, same three steps), except that each request is ONE
question, so its pages and mark scheme pages are read together and the real token cost per question is exact.

  python scripts/enrich_claude.py submit  [--bank B] [--effort low|medium|high] [--limit N] [--variant V]
  python scripts/enrich_claude.py wait    --batch ID
  python scripts/enrich_claude.py apply   --batch ID [--variant V]
  python scripts/enrich_claude.py recheck [--bank B] [--variant V]   # run the checks again over saved results (no API calls)
  python scripts/enrich_claude.py compare --a V1 --b V2         # two pilot runs side by side (no API calls)

Results go in each bank's data folder:  enriched.json  (a full run)  or  enriched_<variant>.json  (a pilot).
A pilot (--limit N) picks the same N questions from each bank every time, spread across the bank, and saves under
the variant "pilot-<effort>", so a pilot at low effort and one at medium can be compared question by question.

The key is read from the environment variable CLAUDE_API_KEY (the repository secret).
"""
import argparse
import difflib
import json
import re
import sys
import time
from pathlib import Path

from common import SITE, bank_paths, iter_banks, load_config, load_json, parse_json_text, save_json
from tag_claude import (SEP, gh_output, image_block, image_tokens, make_client, split_by_size,
                        wait)

SECTION = "enrich"
FIELDS = ("context", "tables", "figures", "parts", "mark_scheme", "concepts")

PROMPT = """You are making an exact text copy of one Cambridge IGCSE {subject} ({code}) {paper} question and its mark scheme from page images, \
so that a program can read it without seeing the pictures. Accuracy matters more than style: copy, never improve, summarise \
or correct. The images are first the QUESTION pages (in order), then the MARK SCHEME pages (if any).

Reply with one JSON object and nothing else, in exactly this shape:
{{
 "context": "the opening text before part (a), copied word for word ('' if none)",
 "tables": [ {{"label": "Table 1.1", "rows": [["heading", "heading"], ["cell", "cell"]]}} ],
 "figures": [ {{"label": "Fig. 1.1", "description": "what is drawn: type, axis labels and units, every labelled point/component/value you can read, shape of any line"}} ],
 "parts": [ {{"label": "(a)", "marks": 2, "text": "the part's wording word for word, including any numbers and data it gives"}} ],
 "mark_scheme": [ {{"label": "(a)", "marks": 2, "points": ["each mark point as printed, with its accept / ignore / ecf notes"]}} ],
 "concepts": ["up to 6 short phrases: the ideas, laws, terms or values this question needs or introduces"]
}}

Rules:
- Part labels exactly as printed: (a), (b)(i), (b)(ii) ... One entry per lettered or numbered part or sub-part that has its own mark total.
- A lead-in sentence that sits under a label of its own and is continued by sub-parts (e.g. "(a) State the type of emission that causes" \
followed by (i), (ii), (iii)) is its own entry with that label and "marks": 0. Never copy it into the sub-parts: each sub-part is only \
the words printed beside its own label, even if it reads as an unfinished sentence. Never add, complete or reword anything.
- Every part needs a label. If the question has no lettering at all, use "(a)".
- "marks" is the number printed in square brackets at the end of the part. If a part shows none, use 0.
- Tables: every cell as printed. An empty cell the student must fill in is "". Keep units in the headings.
- Figures: describe only what you can see. Read values carefully; if you cannot read one, write "unclear" rather than guess. \
Never invent data. Photographs of apparatus: say what is shown and any labels. Tables are copied in "tables", not described again here.
- Words that were typed into answer spaces (dotted lines, boxes) are not part of the question: leave them out.
- Mark scheme: one entry per part. Keep a separate list item for each mark point; a line with several alternative \
answers is one item. If there are no mark scheme images, use [].
- Use plain text. Write chemical formulae, powers and units as they read (e.g. H2O, 10^3, m/s^2). Do not use LaTeX.
- Ignore running headers and footers, barcodes, copyright lines and page numbers.

Question id {qid} is filed under {section}.{marks_note}"""


def settings(cfg):
    c = dict(cfg.get("claude_enrich") or {})
    c.setdefault("model", "claude-sonnet-5-5")
    c.setdefault("effort", "medium")
    c.setdefault("max_tokens", 16000)
    c.setdefault("max_usd", 40)
    c.setdefault("prices", {"input": 1.0, "output": 5.0})   # US$ per million tokens, batch (half) price
    c.setdefault("output_tokens_per_question", 1500)        # for the estimate only; includes thinking
    c.setdefault("instruction_tokens", 650)
    c.setdefault("max_image_edge", 1200)                     # pixels; 0 = as scanned
    return c


def out_name(variant):
    return "enriched.json" if not variant else f"enriched_{variant}.json"


def out_path(paths, variant):
    return Path(paths["data"]) / out_name(variant)


def make_label(bank_id, qid):
    return SEP.join([SECTION, bank_id, qid])


def split_label(label):
    _, bank_id, qid = label.split(SEP, 2)
    return bank_id, qid


def structured_banks(cfg, only=None):
    out = []
    for bank_id, b in iter_banks(cfg):
        if b.get("kind") == "mcq" or (only and bank_id != only):
            continue
        paths = bank_paths(cfg, bank_id)
        qdata = load_json(paths["questions"])
        if qdata:
            out.append({"id": bank_id, "cfg": b, "paths": paths, "questions": qdata["questions"],
                        "tags": load_json(paths["tags"], {})})
    return out


def paper_name(b):
    return "Paper 4 (Theory)" if b["cfg"].get("focus") == "theory" else "Paper 6 (Alternative to Practical)"


def pending(b, variant, retry=False):
    done = load_json(out_path(b["paths"], variant), {})
    return [q for q in b["questions"] if q.get("pages")
            and done.get(q["id"], {}).get("status") != "done"
            and (retry or done.get(q["id"], {}).get("status") != "failed")]


def pilot_sample(questions, limit):
    """The same `limit` questions every time: evenly spread over the bank's (stable) order."""
    return questions[::max(1, len(questions) // limit)][:limit]


# ---------------------------------------------------------------- building requests
def build_request(cfg, cs, b, q, effort):
    marks = (b["tags"].get(q["id"]) or {}).get("marks")
    note = f" Its total is {marks} marks." if marks else ""
    prompt = PROMPT.format(subject=b["cfg"]["subject_name"], code=b["cfg"]["code"], paper=paper_name(b),
                           qid=q["id"], section=q.get("section", "?"), marks_note=note)
    content, tokens = [{"type": "text", "text": prompt}], cs["instruction_tokens"]
    for heading, pages in (("QUESTION PAGES:", q["pages"]), ("MARK SCHEME PAGES:", q.get("ms") or [])):
        if not pages:
            continue
        content.append({"type": "text", "text": heading})
        for p in pages:
            block, size = image_block(SITE / p["image"], cs["max_image_edge"])
            content.append(block)
            tokens += image_tokens(*size)
    request = {"custom_id": make_label(b["id"], q["id"]),
               "params": {"model": cs["model"], "max_tokens": cs["max_tokens"],
                          "output_config": {"effort": effort},
                          "messages": [{"role": "user", "content": content}]}}
    return request, tokens


# ---------------------------------------------------------------- checking an answer
def check_entry(result, qid, tag_marks=None):
    """(entry fields, warnings) for one parsed answer, or (None, [reason]) if it cannot be used at all."""
    if not isinstance(result, dict):
        return None, ["the answer was not a JSON object"]
    if isinstance(result.get("results"), list) and result["results"]:
        result = result["results"][0]
    parts, ms = result.get("parts"), result.get("mark_scheme")
    if not isinstance(parts, list) or not parts:
        return None, ["no parts"]
    notes = []
    entry = {"context": str(result.get("context") or "").strip(),
             "tables": [], "figures": [], "parts": [], "mark_scheme": [],
             "concepts": [str(c).strip() for c in (result.get("concepts") or []) if str(c).strip()][:6]}
    warnings = []
    for t in result.get("tables") or []:
        rows = [[str(c) for c in r] for r in (t.get("rows") or []) if isinstance(r, list)] if isinstance(t, dict) else []
        if rows:
            entry["tables"].append({"label": str(t.get("label") or ""), "rows": rows})
    for f in result.get("figures") or []:
        if isinstance(f, dict) and str(f.get("description") or "").strip():
            entry["figures"].append({"label": str(f.get("label") or ""), "description": str(f["description"]).strip()})
    for p in parts:
        # a bare heading label ("(d)" before "(d)(i)") has no wording and no marks: it carries nothing, so leave it out
        if isinstance(p, dict) and not str(p.get("text") or "").strip() and not _int(p.get("marks")):
            continue
        if not isinstance(p, dict) or not str(p.get("text") or "").strip():
            return None, ["a part has no text"]
        entry["parts"].append({"label": str(p.get("label") or ""), "marks": _int(p.get("marks")),
                               "text": str(p["text"]).strip()})
    for m in (ms if isinstance(ms, list) else []):
        if isinstance(m, dict):
            pts = [str(x).strip() for x in (m.get("points") or []) if str(x).strip()]
            entry["mark_scheme"].append({"label": str(m.get("label") or ""), "marks": _int(m.get("marks")), "points": pts})
    if any(not p["label"] for p in entry["parts"]):
        warnings.append("a part has no label")
    total = sum(p["marks"] for p in entry["parts"])
    if tag_marks and total != tag_marks:
        warnings.append(f"the parts add up to {total} marks but the question is tagged {tag_marks}")
    if entry["mark_scheme"]:
        ms_total = sum(m["marks"] for m in entry["mark_scheme"])
        if ms_total != total:
            warnings.append(f"the mark scheme adds up to {ms_total} marks but the parts to {total}")
        for m in entry["mark_scheme"]:
            if m["marks"] and len(m["points"]) < m["marks"]:
                notes.append(f"{m['label']}: {m['marks']} marks but only {len(m['points'])} mark points")
        labels = {p["label"] for p in entry["parts"]}
        gone = [m["label"] for m in entry["mark_scheme"] if m["label"] not in labels]
        if gone:
            warnings.append("mark scheme labels with no matching part: " + ", ".join(gone))
    else:
        warnings.append("no mark scheme text")
    entry["notes"] = notes
    return entry, warnings


# A mark scheme line often covers several marks ("M2 and M3 all points plotted (2 marks)", or one answer line worth 2), so
# "N marks but fewer mark points" is a note about the scheme's layout, not a sign that the copy is wrong.
NOTE_RE = re.compile(r"^\S+: \d+ marks but only \d+ mark points$")


def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


# ---------------------------------------------------------------- steps
def submit(args):
    cfg = load_config()
    cs = settings(cfg)
    effort = args.effort or cs["effort"]
    variant = args.variant if args.variant is not None else (f"pilot-{effort}" if args.limit else "")
    requests, in_tokens, n = [], 0, 0
    for b in structured_banks(cfg, args.bank):
        todo = pending(b, variant, args.retry_failed)
        if args.limit:
            todo = pilot_sample(todo, args.limit)
        print(f"{b['id']}: {len(todo)} questions to read")
        for q in todo:
            r, t = build_request(cfg, cs, b, q, effort)
            requests.append(r)
            in_tokens += t
            n += 1
    if not requests:
        print("Nothing to read: every question already has its text version.")
        gh_output(batch="", variant=variant)
        return
    out_tokens = n * cs["output_tokens_per_question"]
    p = cs["prices"]
    estimate = (in_tokens * p["input"] + out_tokens * p["output"]) / 1e6
    groups = split_by_size(requests)
    mb = sum(len(json.dumps(r)) for r in requests) / 1e6
    print(f"\n{len(requests)} requests (one per question) in {len(groups)} batch(es) ({mb:.0f} MB), using "
          f"{cs['model']} at effort {effort}. Results will be saved as {out_name(variant)}.")
    print(f"Estimated cost: about ${estimate:.2f} (~{in_tokens / 1e6:.1f}M tokens in, ~{out_tokens / 1e6:.1f}M out, "
          f"batch prices).")
    max_usd = args.max_usd if args.max_usd is not None else cs["max_usd"]
    if args.dry_run:
        print("Dry run: nothing sent.")
        return
    if estimate > max_usd:
        sys.exit(f"The estimate is above the spending cap of ${max_usd}. Raise max_usd to go ahead.")
    client = make_client()
    running = [x.id for x in client.messages.batches.list(limit=20) if x.processing_status in ("in_progress", "canceling")]
    if running and not args.force:
        sys.exit("A Claude batch is already being processed (" + ", ".join(running) + "). Nothing was sent, so that "
                 "the same questions are not paid for twice. Collect it first, or wait for it to finish.")
    ids = []
    for group in groups:
        batch = client.messages.batches.create(requests=group)
        ids.append(batch.id)
        print(f"Sent batch {batch.id} ({len(group)} requests).")
    print(f"\nBatch id(s): {','.join(ids)}  (keep this: it is needed to collect the results)")
    gh_output(batch=",".join(ids), variant=variant)


def apply(args):
    cfg = load_config()
    cs = settings(cfg)
    client = make_client()
    banks, files = {}, {}
    counts = {"saved": 0, "warned": 0, "invalid": 0, "errored": 0}
    usage = {"in": 0, "out": 0}
    effort_note = args.effort or ""
    for batch_id in [i for i in args.batch.split(",") if i]:
        for item in client.messages.batches.results(batch_id):
            bank_id, qid = split_label(item.custom_id)
            if bank_id not in banks:
                banks[bank_id] = next(b for b in structured_banks(cfg, bank_id))
                files[bank_id] = load_json(out_path(banks[bank_id]["paths"], args.variant), {})
            b, saved = banks[bank_id], files[bank_id]
            r = item.result
            if r.type != "succeeded":
                counts["errored"] += 1
                if r.type == "errored":
                    print(f"  {qid}: {getattr(r.error.error, 'type', 'error')}: {getattr(r.error.error, 'message', '')[:200]}")
                continue
            msg = r.message
            used_in = (msg.usage.input_tokens or 0) + (msg.usage.cache_read_input_tokens or 0) \
                + (msg.usage.cache_creation_input_tokens or 0)
            used_out = msg.usage.output_tokens or 0
            usage["in"] += used_in
            usage["out"] += used_out
            text = "".join(blk.text for blk in msg.content if blk.type == "text")
            parse_error = ""
            try:
                result = parse_json_text(text)
            except ValueError as e:
                result, parse_error = None, str(e)
            entry, warnings = check_entry(result, qid, (b["tags"].get(qid) or {}).get("marks"))
            if entry is None:
                counts["invalid"] += 1
                reason = parse_error or warnings[0]
                stop = getattr(msg, "stop_reason", "") or ""
                print(f"  {qid}: unusable ({reason}; stop reason: {stop or 'unknown'}, {used_out:,} tokens out); "
                      f"the reply began {text.strip()[:160]!r} and ended {text.strip()[-120:]!r}")
                if saved.get(qid, {}).get("status") != "done":   # kept so the cause can be found; it is sent again next run
                    saved[qid] = {"status": "unusable", "reason": reason[:300], "stop_reason": stop, "model": msg.model,
                                  "tokens_in": used_in, "tokens_out": used_out, "raw": text[:30000],
                                  "updated": time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime())}
                continue
            entry.update({"status": "done", "warnings": warnings, "model": msg.model, "effort": effort_note,
                          "tokens_in": used_in, "tokens_out": used_out,
                          "updated": time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime())})
            saved[qid] = entry
            counts["saved"] += 1
            counts["warned"] += bool(warnings)
    print()
    for bank_id, b in banks.items():
        save_json(out_path(b["paths"], args.variant), files[bank_id])
        done = sum(1 for e in files[bank_id].values() if e.get("status") == "done")
        print(f"{bank_id}: {done} of {len(b['questions'])} questions now have a text version ({out_name(args.variant)}).")
    p = cs["prices"]
    cost = (usage["in"] * p["input"] + usage["out"] * p["output"]) / 1e6
    print(f"\nSaved {counts['saved']} questions ({counts['warned']} with warnings). {counts['invalid']} answers were unusable, "
          f"{counts['errored']} requests failed.")
    print(f"Tokens: {usage['in']:,} in, {usage['out']:,} out - about ${cost:.2f} at batch prices.")
    if counts["saved"]:
        n = counts["saved"]
        print(f"Per question: {usage['in'] // n:,} tokens in, {usage['out'] // n:,} out "
              f"(set output_tokens_per_question in config.yaml to this for better estimates).")


def recheck(args):
    """No API calls. Run the current checks again over what is already saved: an answer kept as 'unusable' is read again
    from its stored raw reply (and saved if it now passes), and the old 'N marks but only N mark points' warnings on saved
    questions become notes."""
    cfg = load_config()
    rescued = migrated = still = 0
    for b in structured_banks(cfg, args.bank):
        path = out_path(b["paths"], args.variant)
        saved = load_json(path, {})
        changed = False
        for qid, e in saved.items():
            if e.get("status") == "unusable" and e.get("raw"):
                try:
                    result = parse_json_text(e["raw"])
                except ValueError:
                    still += 1
                    continue
                entry, warnings = check_entry(result, qid, (b["tags"].get(qid) or {}).get("marks"))
                if entry is None:
                    still += 1
                    continue
                entry.update({"status": "done", "warnings": warnings, "model": e.get("model", ""), "effort": args.effort,
                              "tokens_in": e.get("tokens_in", 0), "tokens_out": e.get("tokens_out", 0),
                              "updated": time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime())})
                saved[qid] = entry
                rescued += 1
                changed = True
            elif e.get("status") == "done":
                old = e.get("warnings") or []
                moved = [w for w in old if NOTE_RE.match(w)]
                if moved:
                    e["warnings"] = [w for w in old if not NOTE_RE.match(w)]
                    e["notes"] = sorted(set(e.get("notes") or []) | set(moved))
                    migrated += 1
                    changed = True
        if changed:
            save_json(path, saved)
        done = sum(1 for e in saved.values() if e.get("status") == "done")
        print(f"{b['id']}: {done} of {len(b['questions'])} questions now have a text version.")
    print(f"\nRescued {rescued} unusable answers; {still} still unusable; moved the mark-points message to notes on "
          f"{migrated} questions.")


# ---------------------------------------------------------------- comparing two pilot runs
def flat_text(e):
    parts = [e.get("context", "")] + [f"{p['label']} {p['text']}" for p in e.get("parts", [])]
    parts += [" ".join(" ".join(r) for r in t["rows"]) for t in e.get("tables", [])]
    parts += [f["description"] for f in e.get("figures", [])]
    return "\n".join(parts)


def flat_ms(e):
    return "\n".join(f"{m['label']} " + " | ".join(m["points"]) for m in e.get("mark_scheme", []))


def similarity(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio() if (a or b) else 1.0


def compare(args):
    cfg = load_config()
    cs = settings(cfg)
    p = cs["prices"]
    rows, totals = [], {args.a: [0, 0, 0, 0], args.b: [0, 0, 0, 0]}   # in, out, warned, n
    for bank_id, _ in iter_banks(cfg):
        paths = bank_paths(cfg, bank_id)
        A, B = load_json(out_path(paths, args.a), {}), load_json(out_path(paths, args.b), {})
        for qid in sorted(set(A) & set(B)):
            a, bb = A[qid], B[qid]
            if a.get("status") != "done" or bb.get("status") != "done":
                continue          # an unusable answer has no text to compare
            for v, e in ((args.a, a), (args.b, bb)):
                t = totals[v]
                t[0] += e.get("tokens_in", 0)
                t[1] += e.get("tokens_out", 0)
                t[2] += bool(e.get("warnings"))
                t[3] += 1
            rows.append({"bank": bank_id, "id": qid, "a": a, "b": bb,
                         "text_sim": similarity(flat_text(a), flat_text(bb)),
                         "ms_sim": similarity(flat_ms(a), flat_ms(bb)),
                         "same_parts": [x["label"] for x in a["parts"]] == [x["label"] for x in bb["parts"]],
                         "same_marks": [x["marks"] for x in a["parts"]] == [x["marks"] for x in bb["parts"]]})
    if not rows:
        sys.exit(f"No question has results in both {out_name(args.a)} and {out_name(args.b)}.")
    lines = [f"# Pilot comparison: {args.a} vs {args.b}", "", f"{len(rows)} questions read at both settings.", "",
             "| | " + args.a + " | " + args.b + " |", "|---|---|---|"]
    for label, i in (("tokens in per question", 0), ("tokens out per question", 1)):
        lines.append(f"| {label} | " + " | ".join(f"{totals[v][i] // max(1, totals[v][3]):,}" for v in (args.a, args.b)) + " |")
    lines.append("| cost per question (batch price) | " + " | ".join(
        f"${(totals[v][0] * p['input'] + totals[v][1] * p['output']) / 1e6 / max(1, totals[v][3]):.4f}" for v in (args.a, args.b)) + " |")
    lines.append("| answers with check warnings | " + " | ".join(f"{totals[v][2]} of {totals[v][3]}" for v in (args.a, args.b)) + " |")
    n = len(rows)
    lines += ["", f"- Same part labels: {sum(r['same_parts'] for r in rows)} of {n}; same marks per part: "
              f"{sum(r['same_marks'] for r in rows)} of {n}.",
              f"- Average text similarity: question {sum(r['text_sim'] for r in rows) / n:.1%}, "
              f"mark scheme {sum(r['ms_sim'] for r in rows) / n:.1%} (100% = identical).",
              "", "## Questions where the two differ most (read these first)", ""]
    for r in sorted(rows, key=lambda r: min(r["text_sim"], r["ms_sim"]))[:args.show]:
        lines += [f"### {r['bank']} {r['id']}  (question {r['text_sim']:.0%} alike, mark scheme {r['ms_sim']:.0%} alike)", ""]
        for v, e in ((args.a, r["a"]), (args.b, r["b"])):
            lines += [f"**{v}** ({e.get('tokens_out', 0):,} tokens out; warnings: {'; '.join(e.get('warnings') or []) or 'none'})", "",
                      "```", flat_text(e), "--- mark scheme ---", flat_ms(e), "```", ""]
    text = "\n".join(lines)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Wrote {args.out}")
    print(text if not args.out else "\n".join(lines[:16]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="step", required=True)
    s = sub.add_parser("submit")
    s.add_argument("--bank")
    s.add_argument("--effort", choices=["low", "medium", "high"], help="override config.yaml")
    s.add_argument("--limit", type=int, help="a pilot: only this many questions from each bank")
    s.add_argument("--variant", help="where to save: enriched_<variant>.json (default: enriched.json, or pilot-<effort> for a pilot)")
    s.add_argument("--max-usd", type=float)
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--retry-failed", action="store_true")
    s.add_argument("--force", action="store_true", help="send even if another batch is still running")
    w = sub.add_parser("wait")
    w.add_argument("--batch", required=True)
    w.add_argument("--max-minutes", type=float, default=330)
    a = sub.add_parser("apply")
    a.add_argument("--batch", required=True)
    a.add_argument("--variant", default="")
    a.add_argument("--effort", default="", help="recorded with each result")
    r = sub.add_parser("recheck", help="re-run the checks over saved results (free: no API calls)")
    r.add_argument("--bank")
    r.add_argument("--variant", default="")
    r.add_argument("--effort", default="low", help="recorded with each rescued result")
    c = sub.add_parser("compare")
    c.add_argument("--a", required=True)
    c.add_argument("--b", required=True)
    c.add_argument("--show", type=int, default=6, help="how many of the most different questions to print in full")
    c.add_argument("--out", help="write the report to this Markdown file")
    args = ap.parse_args()
    {"submit": submit, "wait": wait, "apply": apply, "recheck": recheck, "compare": compare}[args.step](args)


if __name__ == "__main__":
    main()
