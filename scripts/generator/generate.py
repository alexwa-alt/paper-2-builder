"""Write new IGCSE Paper 2 multiple-choice questions with an AI and add them to the encrypted draft bank, where a
teacher approves or rejects each one on the website (review_apply.py).

Token-saving design (see README "Generating questions"):
  - questions are written in batches (generator.batch_size per call), all on one syllabus section, and the whole
    batch is reviewed in one call;
  - the writer gets only the target objectives and a few existing questions as short text, never images;
  - the fixed rules come first in every prompt (cached by Gemini automatically, and by Claude when a run makes
    several calls), the details of this batch last;
  - free code checks (checks.py) run before the paid review, and only questions that fail are sent back for one
    repair; a question that still fails is dropped.

Usage:
  python scripts/generator/generate.py --bank physics-p2 --count 8 [--section 1.5] [--level core] [--difficulty 2]
  python scripts/generator/generate.py --request "<encrypted request from the website>"
  python scripts/generator/generate.py --bank physics-p2 --count 4 --dry-run --out /tmp/gen   (no draft bank needed)

Keys: GEMINI_API_KEY (and optional GEMINI_API_KEY2) or CLAUDE_API_KEY (--engine claude); SITE_PASSWORD to open
the draft bank.
"""
import argparse
import json
import os
import random
import sys
from collections import Counter
from pathlib import Path
from string import Template

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import load_config  # noqa: E402

import checks  # noqa: E402
import context  # noqa: E402
import store  # noqa: E402
import vault  # noqa: E402
from claude import Fixed  # noqa: E402
from gemini import QuotaError  # noqa: E402
from schema import BatchReview, GenBatch, GenStructuredBatch  # noqa: E402

PROMPTS = HERE / "prompts"
NOTES_IN_PROMPT = 6
STRUCTURED_FIELDS = ("context", "table", "figures", "parts", "skills", "subpoints", "difficulty", "summary")
STEMS_IN_PROMPT = 10


def prompt(name):
    return (PROMPTS / name).read_text(encoding="utf-8")


def log(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- engines
def make_engines(gcfg, engine):
    """(writer, reviewer, prices). The reviewer can be a cheaper model or a lower effort than the writer."""
    max_calls = int(gcfg.get("max_calls_per_run", 12))
    if engine == "claude":
        from claude import Claude
        c = gcfg["claude"]
        writer = Claude(model=c["model"], effort=c.get("effort", "medium"), max_calls=max_calls,
                        revision_effort=c.get("repair_effort", "low"), max_output_tokens=c.get("max_output_tokens", 32000),
                        fallbacks=c.get("fallbacks", "default"))
        reviewer = Claude(model=c.get("review_model", c["model"]), effort=c.get("review_effort", "low"),
                          max_calls=max_calls, revision_effort=c.get("review_effort", "low"),
                          max_output_tokens=c.get("max_output_tokens", 32000), fallbacks=c.get("fallbacks", "default"))
        return writer, reviewer, c.get("prices") or [{"input": 0, "output": 0}]
    from gemini import Gemini
    g = gcfg["gemini"]
    common = dict(temperature=g.get("temperature", 0.8), max_output_tokens=g.get("max_output_tokens", 16000),
                  max_calls=max_calls, backup_model=g.get("backup_model"), timeout_s=g.get("timeout_s", 300),
                  light_thinking_level=g.get("light_thinking_level"))
    writer = Gemini(model=g["model"], busy_fallback=g.get("busy_fallback"),
                    backup_busy_fallback=g.get("busy_fallback"), **common)
    reviewer = Gemini(model=g.get("review_model", g["model"]), busy_fallback=g.get("busy_fallback"),
                      backup_busy_fallback=g.get("busy_fallback"), **common)
    return writer, reviewer, g.get("prices") or [{"input": 0, "output": 0}]


def usage(engines, prices):
    calls = sum(e.calls for e in engines)
    return {"calls": calls, "input": sum(e.input_tokens for e in engines),
            "output": sum(e.output_tokens for e in engines),
            "cached": sum(getattr(e, "cached_tokens", 0) for e in engines),
            "usd": round(sum(e.cost(prices) for e in engines), 4)}


# ---------------------------------------------------------------- prompt text
def objectives_text(target):
    return "\n".join(f"- {o['code']} ({'Core' if o.get('level') == 'core' else 'Supplement'}) {o['text']}"
                     for o in target["objectives"])


def level_text(level):
    return {"core": "core (Core objectives only)",
            "extended": "extended (most questions use Supplement objectives)"}.get(
        level, "a mix: about two thirds extended, one third core")


def difficulty_text(d):
    return {"1": "1 (easier)", "2": "2 (standard)", "3": "3 (harder)"}.get(str(d or ""), "a mix, mostly 2")


def structured_cfg(gcfg):
    """Settings for structured (Paper 6) questions, with defaults."""
    s = dict(gcfg.get("structured") or {})
    s.setdefault("batch_size", 2)
    s.setdefault("max_questions_per_run", 6)
    s["marks"] = tuple(s.get("marks") or (5, 12))                  # Paper 6
    s["theory_marks"] = tuple(s.get("theory_marks") or (5, 11))    # Paper 4
    return s


def task_text(bank, target, n, request, examples, notes, stems, extra_subs=None, name="writer_task.md"):
    ex = ""
    if examples:
        ex = "\nEXAMPLE QUESTIONS (style only; do not copy)\n" + "\n".join(f"- {e}" for e in examples) + "\n"
    avoid = ""
    if stems:
        avoid += "\nALREADY WRITTEN FOR THIS SECTION (don't repeat)\n" + "\n".join(f"- {s}" for s in stems) + "\n"
    if notes:
        avoid += "\nTEACHERS REJECTED EARLIER AI QUESTIONS FOR\n" + "\n".join(f"- {r}" for r in notes) + "\n"
    subs = dict(extra_subs or {})
    subs.update(count=n, subject=bank["subject_name"], code=bank["code"], section=target["section"],
                section_title=target["section_title"], level_text=level_text(target["level"]),
                difficulty_text=difficulty_text(request.get("difficulty")), objectives=objectives_text(target),
                examples=ex, avoid=avoid)
    return Template(prompt(name)).substitute(subs)


def numbered(qs, problems=None):
    """Compact JSON of drafts for the reviewer or a repair, numbered from 1."""
    out = []
    for i, q in enumerate(qs, 1):
        if "parts" in q:      # structured: the draft as written (it is already compact)
            item = {"n": i, **{k: v for k, v in q.items() if k in STRUCTURED_FIELDS}}
            if problems:
                item["problems"] = problems[i - 1]
            out.append(json.dumps(item, ensure_ascii=False, separators=(",", ":")))
            continue
        item = {"n": i, "stem": q["stem"], **({"table": q["table"]} if q.get("table") else {}),
                "options": [f"{x}: {o}" for x, o in zip("ABCD", q["options"])], "answer": q["answer"],
                "subpoints": q["subpoints"], "level": q.get("level"), "difficulty": q.get("difficulty"),
                **({"working": q["working"]} if q.get("working") else {}), "explanation": q.get("explanation", "")}
        if problems:
            item["problems"] = problems[i - 1]
        out.append(json.dumps(item, ensure_ascii=False, separators=(",", ":")))
    return "\n".join(out)


def strip_letters(q):
    """Options come back as 'A: text' from a repair if the model copies the numbered format: remove the letter."""
    import re
    q["options"] = [re.sub(r"^\s*[A-D]\s*[:.)]\s+", "", o) for o in q.get("options") or []]
    return q


# ---------------------------------------------------------------- one batch
class Batch:
    def __init__(self, writer, reviewer, bank, target, data, extra, request, notes, cfg):
        self.writer, self.reviewer, self.bank, self.target = writer, reviewer, bank, target
        self.valid = {o["code"] for o in data["objectives"]}
        self.existing = context.section_texts(data, target["section"], [q for q in extra
                                                                        if context.sec_of(q) == target["section"]])
        self.request, self.notes, self.cfg = request, notes, cfg
        self.stats = {"written": 0, "failed_checks": 0, "failed_review": 0, "kept": 0}
        self.reasons = Counter()        # why drafts failed the code checks, without any question text
        self.structured = bank["kind"] != "mcq"
        self.theory = self.structured and bank.get("focus") == "theory"
        pre = ("p4_" if self.theory else "p6_") if self.structured else ""
        self.pre = pre
        self.schema = GenStructuredBatch if self.structured else GenBatch
        self.rules = Fixed(prompt(rules_file(bank, pre, "writer_rules.md")))
        self.review_rules = Fixed(prompt(rules_file(bank, pre, "reviewer_rules.md")))
        self.skills = (allowed_types(cfg, data) if self.theory else allowed_skills(cfg, data, bank)) if self.structured else []
        self.focus = []
        self.marks = bank.get("ai_marks") or structured_cfg(cfg.get("generator") or {})[
            "theory_marks" if self.theory else "marks"]

    def subs(self):
        out = dict(subject=self.bank["subject_name"], code=self.bank["code"], section=self.target["section"],
                   section_title=self.target["section_title"], objectives=objectives_text(self.target))
        if self.structured:
            out.update(skills=", ".join(self.skills), focus=", ".join(self.focus) or "a range of skills",
                       marks_text=f"{self.marks[0]} to {self.marks[1]}")
        return out

    def check_one(self, q, others):
        if self.structured:
            return checks.check_structured(q, self.valid, set(self.skills), self.existing, others, self.marks,
                                           theory=self.theory)
        return checks.check(strip_letters(q), self.valid, self.existing, others)

    def check_all(self, qs, kept):
        good, bad = [], []
        for q in qs:
            errs = self.check_one(q, kept + good)
            (bad if errs else good).append((q, errs) if errs else q)
            self.reasons.update(safe_reason(e) for e in errs)
        return good, bad

    def checked_repair(self, failed, kept):
        """Repair, then check again. Structured questions are long and cost more to write, so they get a second
        repair if the first one still fails the checks."""
        good, bad = self.check_all(self.repair(failed), kept)
        if bad and self.structured and self.writer.has_budget(2):
            more, _ = self.check_all(self.repair(bad), kept + good)
            good += more
        return good

    def repair(self, failed):
        """failed: [(draft, [problems])]. One light call for all of them; returns the corrected drafts."""
        if not failed or not self.writer.has_budget():
            return []
        text = Template(prompt(self.pre + "repair_task.md")).substitute(
            count=len(failed), questions=numbered([q for q, _ in failed], [p for _, p in failed]), **self.subs())
        reply = self.writer.ask([self.rules, text], self.schema, light=True)
        return [q.model_dump() for q in reply.questions][: len(failed)]

    def review(self, qs, light=False):
        """[(draft, problems)] for each draft (problems empty = passed)."""
        if not qs:
            return []
        text = Template(prompt(self.pre + "reviewer_task.md")).substitute(questions=numbered(qs), **self.subs())
        reply = self.reviewer.ask([self.review_rules, text], BatchReview, temperature=0.2, light=light)
        verdicts = {v.n: v for v in reply.verdicts}
        out = []
        for i, q in enumerate(qs, 1):
            v = verdicts.get(i)
            if v is None:
                out.append((q, ["the reviewer gave no verdict"]))
            else:
                out.append((q, [] if v.ok else (v.problems or ["the reviewer rejected it"])))
        return out

    def run(self, n, examples, stems):
        text = task_text(self.bank, self.target, n, self.request, examples, self.notes, stems,
                         self.subs(), self.pre + "writer_task.md")
        drafts = [q.model_dump() for q in self.writer.ask([self.rules, text], self.schema).questions][:n]
        self.stats["written"] = len(drafts)
        good, bad = self.check_all(drafts, [])
        self.stats["failed_checks"] = len(bad)
        if bad:
            good += self.checked_repair(bad, good)
        if not good or not self.reviewer.has_budget():
            return []
        verdicts = self.review(good)
        kept = [q for q, p in verdicts if not p]
        failed = [(q, p) for q, p in verdicts if p]
        self.stats["failed_review"] = len(failed)
        if self.structured:
            return self.finish_structured(kept, failed)
        if failed and self.writer.has_budget():
            fixed = self.checked_repair(failed, kept)
            if fixed and self.reviewer.has_budget():
                kept += [q for q, p in self.review(fixed, light=True) if not p]
        self.stats["kept"] = len(kept)
        return kept


    def finish_structured(self, kept, failed):
        """Structured drafts the reviewer rejects get one repair and a light re-review. Any still rejected are kept
        with the reviewer's concerns attached (review_concerns), for a teacher to judge in the Draft bank: these
        questions are long and costly, and the reviewer can be stricter than a teacher would be."""
        flagged = []
        if failed and self.writer.has_budget():
            repaired = self.repair(failed)
            fixed = []
            for k, (orig, problems) in enumerate(failed):
                new = repaired[k] if k < len(repaired) else None
                if new is None or self.check_one(new, kept + [q for q, _ in fixed]):
                    flagged.append((orig, problems))
                else:
                    fixed.append((new, problems))
            if fixed and self.reviewer.has_budget():
                for q, problems in self.review([q for q, _ in fixed], light=True):
                    (flagged.append((q, problems)) if problems else kept.append(q))
            else:
                flagged += fixed
        else:
            flagged = failed
        for q, problems in flagged:
            # Kept whole: a teacher needs the reviewer's full reasoning to judge it (cutting it mid-sentence hides it).
            q["review_concerns"] = [str(p).strip() for p in problems if str(p).strip()]
        self.stats["kept"] = len(kept)
        self.stats["flagged"] = len(flagged)
        return kept + [q for q, _ in flagged]


def add_previews(drafts):
    """Drawings of circuits and scales for the staff draft view (SVG text, kept in the encrypted draft bank)."""
    import figures
    for q in drafts:
        figs = q.get("figures") or []
        if any(f.get("kind") in ("circuit", "scale") for f in figs):
            try:
                q["fig_svg"] = [figures.preview_svg(f) for f in figs]
            except Exception as e:      # a preview must never lose a draft
                log(f"::warning::Could not draw a figure preview ({type(e).__name__})")


def safe_reason(error):
    """A check message with anything taken from the question removed (quoted text, numbers, part labels), so it
    can go in the public Actions log."""
    import re
    error = re.sub(r"'[^']*'", "'…'", error)
    error = re.sub(r"\bpart \S+", "a part", error)
    error = re.sub(r"\bFig\. \d+", "a figure", error)
    error = re.sub(r"\d+(?:\.\d+)?(?:e[-+]?\d+)?", "N", error)
    return error.split(":")[0][:90]


# ---------------------------------------------------------------- the run
def batch_sizes(count, size):
    sizes = [size] * (count // size)
    if count % size:
        sizes.append(count % size)
    return sizes


def rules_file(bank, pre, name):
    """A subject's own rules (e.g. chemistry_p6_writer_rules.md) if it has them, else the shared ones."""
    own = f"{bank.get('subject', '')}_{pre}{name}"
    return own if pre and (PROMPTS / own).exists() else pre + name


def allowed_types(cfg, data):
    """Paper 4 question types a draft may cite (in its "skills" field): those past papers of this bank use."""
    every = list(cfg.get("theory_types") or {})
    used = {s for t in data["tags"].values() for s in t.get("types") or []}
    return [s for s in every if s in used] if used else every


def allowed_skills(cfg, data, bank=None):
    """Practical skills a draft may cite: the bank's "ai_skills" list from config.yaml if it has one (e.g. to leave
    out drawings, which need a photograph), else those past papers of this bank use (all but tests for a bank with
    no tagged past papers)."""
    every = list(cfg.get("skills") or {})
    own = (bank or {}).get("ai_skills")
    if own:
        return [s for s in every if s in own]
    used = {s for t in data["tags"].values() for s in t.get("skills") or []}
    return [s for s in every if s in used] if used else [s for s in every if s != "tests"]


def recent_notes(data_store, bank_id):
    return [n["reason"] for n in data_store["notes"] if n.get("bank") == bank_id and n.get("reason")][-NOTES_IN_PROMPT:]


def stems_for(extra, section):
    return [context.shorten(q.get("stem") or q.get("summary") or context.text_of(q), 90)
            for q in extra if context.sec_of(q) == section][-STEMS_IN_PROMPT:]


def generate(cfg, request, writer, reviewer, data_store, rng=None, private=()):
    """Write questions for one request. Returns (drafts, per-batch stats). Drafts are not yet in the store.

    private: the bank's reserved and hidden questions (store.load_private). They count when choosing what the bank
    needs and in the free near-duplicate check, but are never sent to the AI: reserved questions must stay unseen."""
    rng = rng or random.Random()
    gcfg = cfg["generator"]
    bank_id = request["bank"]
    data = context.load_bank_data(cfg, bank_id)
    bank = data["bank"]
    released = store.load_generated(cfg, bank_id)["questions"]
    shown = list(store.bank_store(data_store, bank_id)["drafts"]) + list(released)   # may appear in prompts
    extra = shown + list(private)                                                     # checked by code only
    if bank["kind"] == "mcq":
        size, most = int(gcfg.get("batch_size", 8)), int(gcfg.get("max_questions_per_run", 24))
    else:
        scfg = structured_cfg(gcfg)
        size, most = int(scfg["batch_size"]), int(scfg["max_questions_per_run"])
    count = max(1, min(int(request.get("count") or size), most))
    sizes = batch_sizes(count, size)
    if len(sizes) > 1 and hasattr(writer, "cache_fixed"):
        writer.cache_fixed = reviewer.cache_fixed = True       # the same rules are sent several times
    notes = recent_notes(data_store, bank_id)
    out, stats = [], []
    for n in sizes:
        target = context.choose_targets(data, request, extra, rng)
        log(f"Batch of {n}: section {target['section']} ({len(target['objectives'])} objectives)")
        examples = context.examples_for(data, target, int(gcfg.get("examples", 4)), rng, released)
        b = Batch(writer, reviewer, bank, target, data, extra, request, notes, cfg)
        if b.structured:
            wanted = [x for x in request.get("skills") or [] if x in b.skills]
            b.focus = wanted or context.focus_skills(data, [q for q in extra if "parts" in q or q.get("pages")],
                                                     b.skills, 2, rng, "types" if b.theory else "skills")
        try:
            kept = b.run(n, examples, stems_for(shown, target["section"]))
        except QuotaError as e:
            log(f"::warning::Stopped early: {e}")
            stats.append(b.stats)
            break
        for q in kept:
            q.update({"bank": bank_id, "section": target["section"], "chapter": target["chapter"],
                      "requested_level": target["level"]})
        if not b.structured:
            checks.balance_answers(kept, seed=f"{bank_id}-{len(extra)}")
        else:
            add_previews(kept)
        out += kept
        extra += kept
        shown += kept
        stats.append(b.stats)
        log(f"  written {b.stats['written']}, failed checks {b.stats['failed_checks']}, failed review "
            f"{b.stats['failed_review']}, kept {b.stats['kept']}"
            + (f", kept with the reviewer's concerns for a teacher to judge {b.stats['flagged']}"
               if b.stats.get("flagged") else ""))
        if b.reasons:
            log("  check problems: " + "; ".join(f"{r} (x{n})" for r, n in b.reasons.most_common(8)))
        if not writer.has_budget(2):
            log("::warning::This run's call limit is nearly used up; stopping.")
            break
    return out, stats


def add_drafts(data_store, bank_id, drafts, run):
    """Give drafts their ids and add them, with the run's log entry, to a (decrypted) draft bank."""
    for q in drafts:
        q["id"] = store.new_id(data_store, bank_id)
    store.bank_store(data_store, bank_id)["drafts"].extend(drafts)
    data_store["runs"].append(run)


def save_drafts(key, bank_id, drafts, run, push=False):
    """Add drafts to the draft bank on disk; with push, on top of the newest main branch (sync.py)."""
    def apply():
        data_store = store.load(key)
        add_drafts(data_store, bank_id, [dict(q) for q in drafts], run)
        store.save(key, data_store)
    if push:
        import sync
        sync.publish(apply, [str(store.STAFF)], "Add AI draft questions (encrypted)")
    else:
        apply()


def request_from_args(args):
    return {"bank": args.bank, "count": args.count, "section": args.section or "",
            "subpoints": [c for c in (args.subpoints or "").split(",") if c.strip()],
            "level": args.level or "", "difficulty": args.difficulty or "",
            "skills": [x for x in (args.skills or "").split(",") if x.strip()]}


def set_output(name, value):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")


def summary(lines):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--bank")
    ap.add_argument("--count", type=int)
    ap.add_argument("--section")
    ap.add_argument("--subpoints", help="comma-separated objective codes, e.g. 1.5.1,1.5.3")
    ap.add_argument("--level", choices=["", "core", "extended"])
    ap.add_argument("--difficulty", choices=["", "1", "2", "3"])
    ap.add_argument("--skills", help="Paper 6: comma-separated skills to include, e.g. graphs,planning")
    ap.add_argument("--engine", choices=["gemini", "claude"])
    ap.add_argument("--request", help="encrypted request from the website")
    ap.add_argument("--dry-run", action="store_true", help="don't touch the draft bank; write to --out")
    ap.add_argument("--out", help="folder for --dry-run output (JSON and rendered PNGs)")
    ap.add_argument("--push", action="store_true", help="commit and push the draft bank (GitHub Actions only)")
    args = ap.parse_args(argv)

    cfg = load_config()
    gcfg = cfg["generator"]
    engine = args.engine or gcfg.get("engine", "gemini")
    key = data_store = None
    if args.request and engine == "claude" and not gcfg.get("allow_claude_from_site"):
        sys.exit("::error::Claude can't be chosen from the website: set generator: allow_claude_from_site: "
                 "true in config.yaml first (README).")
    if args.dry_run:
        if args.request:
            sys.exit("--dry-run cannot be used with --request")
        data_store = store.empty()
    else:
        key = vault.key_from_lock(store.load_lock())
        data_store = store.load(key)
    if args.request:
        try:
            request = vault.open_request(key, args.request, "generate")
        except vault.BadRequest as e:
            sys.exit(f"::error::{e}")
    else:
        if not args.bank:
            sys.exit("Give --bank (e.g. physics-p2) or --request")
        request = request_from_args(args)

    if not args.dry_run:
        today = store.runs_today(data_store)
        limit = int(gcfg.get("max_runs_per_day", 6))
        if len(today) >= limit:
            log(f"::error::The daily limit of {limit} generation runs has been reached; try again tomorrow.")
            set_output("added", 0)
            return 1

    writer, reviewer, prices = make_engines(gcfg, engine)
    try:
        private = store.load_private(key, request["bank"])["questions"] if key else []
        drafts, stats = generate(cfg, request, writer, reviewer, data_store, private=private)
    except context.NoData as e:
        log(f"::error::{e}")
        set_output("added", 0)
        return 1
    used = usage([writer, reviewer], prices)
    model = getattr(writer, "model", "")
    stamp = store.now()
    for q in drafts:
        q.update({"engine": engine, "model": model, "created": stamp})

    if args.dry_run:
        out = Path(args.out or "generated-dry-run")
        out.mkdir(parents=True, exist_ok=True)
        import render
        for i, q in enumerate(drafts, 1):
            q["id"] = f"dry-{i:02d}"
            if "parts" in q:
                render.save_structured(q, out, q["id"], ".", dpi=cfg.get("render_dpi", 200))
            else:
                render.save(q, out / f"{q['id']}.png", dpi=cfg.get("render_dpi", 200))
        (out / "drafts.json").write_text(json.dumps({"drafts": drafts, "stats": stats, "usage": used},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
        log(f"Wrote {len(drafts)} questions to {out}")
    else:
        run = {"date": stamp, "bank": request["bank"], "engine": engine, "model": model,
               "asked": sum(s["written"] for s in stats), "drafted": len(drafts), **used}
        save_drafts(key, request["bank"], drafts, run, push=args.push)

    # Counts only: the Actions log of this public repository must never show question text.
    asked = int(request.get("count") or 0) or sum(s["written"] for s in stats)
    log(f"Added {len(drafts)} draft(s) of {asked} asked for. {used['calls']} calls, {used['input']:,} input tokens "
        f"({used['cached']:,} cached), {used['output']:,} output tokens, about ${used['usd']:.3f}.")
    summary([f"### Generated {len(drafts)} draft question(s) for {request['bank']}",
             f"- Engine: {engine} ({model})", f"- Calls: {used['calls']}",
             f"- Tokens: {used['input']:,} in ({used['cached']:,} cached), {used['output']:,} out",
             f"- Estimated cost: ${used['usd']:.3f}"])
    set_output("added", len(drafts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
