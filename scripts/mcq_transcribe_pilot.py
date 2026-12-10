"""Pilot, paid (about US$0.40 for 50 questions at normal price): re-read 50 Paper 2 questions from their pictures into
structured text (stem, four options, figures) so we can see whether shuffling the A-D options of a paper is feasible.

Why: the "Add MCQ shuffled copy" print option shuffles the ORDER of questions. Shuffling the options too means
rebuilding each question from text, which only works if the text is accurate and the question has no diagram that
the options depend on. This pilot measures both, on a spread of questions from every subject, before anyone pays for
the whole bank (about 7,900 questions, estimated at US$25-50).

  python scripts/mcq_transcribe_pilot.py [--n 50] [--effort low|medium|high] [--dry-run]

Needs the environment variable CLAUDE_API_KEY (same as the other scripts). --dry-run lists the questions and the
estimated cost without calling the API. Writes pilot-reports/mcq-transcribe-pilot.json and a readable .md next to it.
Questions are sent one at a time (not the half-price batch service) so the answer comes back in minutes.
"""
import argparse
import difflib
import json
import re
import sys
import time
from pathlib import Path

from common import SITE, load_config, parse_json_text
from tag_claude import image_block, image_tokens, make_client

OUT = Path(__file__).resolve().parent.parent / "pilot-reports"
BANKS = {"physics": ("questions.json", "tags.json"),
         "biology": ("biology/p2/questions.json", "biology/p2/tags.json"),
         "chemistry": ("chemistry/p2/questions.json", "chemistry/p2/tags.json")}
PRICES = {"input": 2.0, "output": 10.0}          # US$ per million tokens at normal (not batch) price; batch is half

PROMPT = """You are making an exact text copy of one Cambridge IGCSE multiple-choice question from its picture, so that a \
program can re-lay it out with the four options in a different order. Copy, never improve, summarise or correct.

Reply with one JSON object and nothing else:
{
 "stem": "the question wording before the options, word for word; write subscripts/superscripts plainly (H2O, m/s^2)",
 "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
 "stem_needs_picture": true or false,
 "options_need_picture": true or false,
 "picture_note": "what the picture shows, in one short sentence ('' if none)"
}

Rules:
- stem_needs_picture is true if the stem refers to a diagram, graph, table, photo or apparatus that words cannot replace.
- options_need_picture is true if ANY option is itself a drawing, graph, labelled diagram, circuit, ray diagram or a table \
cell layout you cannot write as plain text. If options_need_picture is true, still copy what text you can, and write \
"[picture]" for an option that is only a drawing.
- A table that is just a list of "option | value | value" rows is text: copy each row as that option's text, with " | " between cells.
- If you cannot read something, write "unclear" for that part. Never guess a number or unit."""


def sample(n):
    """The same n questions every run: an even spread through each subject's bank, split by subject."""
    out = []
    per = [n // 3 + (1 if i < n % 3 else 0) for i in range(3)]
    for (subject, (qf, tf)), k in zip(BANKS.items(), per):
        qs = json.loads((SITE / "data" / qf).read_text())["questions"]
        tags = json.loads((SITE / "data" / tf).read_text())
        step = len(qs) / k
        for i in range(k):
            q = qs[int(i * step)]
            out.append({"subject": subject, "id": q["id"], "image": q.get("image") or q["pages"][0]["image"],
                        "answer": q.get("answer"), "old_text": (tags.get(q["id"]) or {}).get("text", "")})
    return out


def norm(t):
    return re.sub(r"\s+", " ", t.lower()).strip()


def new_text(r):
    return norm(" ".join([r.get("stem", "")] + [f"{k} {v}" for k, v in (r.get("options") or {}).items()]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--effort", default="low", choices=["low", "medium", "high"])
    ap.add_argument("--max-usd", type=float, default=2.0, help="stop before sending if the estimate is higher")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cfg = load_config()
    model = (cfg.get("claude_tagging") or {}).get("model", "claude-sonnet-5-5")
    items = sample(args.n)
    est_in = est_out = 0
    blocks = {}
    for it in items:
        blocks[(it["subject"], it["id"])], size = image_block(SITE / it["image"], 0)
        est_in += image_tokens(*size) + 450
        est_out += 450
    est = (est_in * PRICES["input"] + est_out * PRICES["output"]) / 1e6
    print(f"{len(items)} questions, model {model}, effort {args.effort}: estimated US${est:.2f} "
          f"({est_in:,} tokens in, about {est_out:,} out) at normal prices.")
    if est > args.max_usd:
        sys.exit(f"The estimate is above the cap of US${args.max_usd:.2f}; nothing was sent.")
    if args.dry_run:
        for it in items:
            print(f"  {it['subject']:9} {it['id']}")
        return
    client = make_client()
    rows, tin, tout = [], 0, 0
    for k, it in enumerate(items, 1):
        try:
            msg = client.messages.create(
                model=model, max_tokens=4000, output_config={"effort": args.effort},
                messages=[{"role": "user", "content": [{"type": "text", "text": PROMPT}, blocks[(it["subject"], it["id"])]]}])
            text = "".join(b.text for b in msg.content if b.type == "text")
            result = parse_json_text(text)
            tin += msg.usage.input_tokens
            tout += msg.usage.output_tokens
        except Exception as e:           # one bad answer must not lose the rest of a paid run
            result = {"error": f"{type(e).__name__}: {str(e)[:200]}"}
        opts = result.get("options") if isinstance(result.get("options"), dict) else {}
        rows.append({**it, "result": result,
                     "complete": sorted(opts) == ["A", "B", "C", "D"] and all(str(v).strip() for v in opts.values()),
                     "unclear": "unclear" in json.dumps(result).lower(),
                     "similarity_to_old_text": round(difflib.SequenceMatcher(None, norm(it["old_text"]), new_text(result)).ratio(), 3)})
        print(f"  {k}/{len(items)} {it['subject']} {it['id']}")
        time.sleep(0.2)
    OUT.mkdir(exist_ok=True)
    (OUT / "mcq-transcribe-pilot.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    ok = [r for r in rows if "error" not in r["result"]]
    shufflable = [r for r in ok if r["complete"] and not r["result"].get("options_need_picture")]
    # The stem may need a picture (a figure above the options); that is fine only if the picture can be kept with the
    # re-laid-out question, which the site cannot do yet, so it is counted separately.
    text_only = [r for r in shufflable if not r["result"].get("stem_needs_picture")]
    cost = (tin * PRICES["input"] + tout * PRICES["output"]) / 1e6
    lines = [f"# Paper 2 transcription pilot ({len(rows)} questions, effort {args.effort})", "",
             f"- Real cost: US${cost:.2f} ({tin:,} tokens in, {tout:,} out), US${cost / len(rows):.4f} per question at normal price "
             f"(half that in a batch). Whole bank (7,932 questions) at batch price: about US${cost / len(rows) * 7932 / 2:.0f}.",
             f"- Answers that could not be used: {len(rows) - len(ok)}",
             f"- Four complete text options and no option pictures (could be option-shuffled): {len(shufflable)} of {len(ok)}",
             f"- ...of which the stem also needs no picture (can be re-typeset entirely as text): {len(text_only)} of {len(ok)}",
             f"- Contained the word 'unclear': {sum(r['unclear'] for r in ok)}",
             f"- Average similarity to the earlier transcription: "
             f"{sum(r['similarity_to_old_text'] for r in ok) / max(1, len(ok)):.0%}",
             "", "## Read these first (lowest similarity to the earlier transcription)", ""]
    for r in sorted(ok, key=lambda r: r["similarity_to_old_text"])[:8]:
        lines += [f"### {r['subject']} {r['id']} (similarity {r['similarity_to_old_text']:.0%}, answer {r['answer']})",
                  f"**Image:** `site/{r['image']}`", "", "New:", "```", json.dumps(r["result"], indent=1, ensure_ascii=False), "```",
                  "Earlier:", "```", r["old_text"], "```", ""]
    (OUT / "mcq-transcribe-pilot.md").write_text("\n".join(lines))
    print("\n".join(lines[:12]))


if __name__ == "__main__":
    sys.exit(main())
