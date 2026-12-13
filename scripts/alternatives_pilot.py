"""Pilot, paid (a few US dollars at most): try "Make alternatives" phase 2 on real Physics Paper 2 questions and report what
works. For each sampled question it writes alternative versions with Claude (new numbers, or a new context), runs the code
checks and an independent blind solve (scripts/alternatives/), and records cost, pass rates and every reason a variant failed.

  python scripts/alternatives_pilot.py [--numbers 10] [--context 10] [--variants 2] [--effort medium] [--max-usd 2] [--dry-run]

The questions are past-paper questions already published on the site, so the report (which quotes them and the variants, so
the prompts can be judged) can be committed: pilot-reports/alternatives-pilot.md and .json. Never use this on reserved
(staff-only) questions: they are excluded. Needs CLAUDE_API_KEY. --dry-run only lists the sample and the cost estimate.
"""
import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "generator"))      # claude.py (the Claude wrapper) lives there

from alternatives import generate, verify  # noqa: E402
from common import SITE, bank_paths, get_bank, load_config, load_json  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "pilot-reports"
HARD_CAP_USD = 3.0       # no run may spend more than this, whatever was asked


def candidates(cfg=None, bank="physics-p2"):
    """Paper 2 questions of the bank with a checked text version and no picture: (numeric ones, the others)."""
    paths = bank_paths(cfg or load_config(), bank)
    qs = {q["id"]: q for q in load_json(paths["questions"], {"questions": []})["questions"]}
    texts = load_json(paths["data"] / "mcq_text.json", {})
    numeric, other = [], []
    for qid, t in texts.items():
        q = qs.get(qid)
        if not q or not q.get("answer") or q.get("reserved") or q.get("generated") or len(t.get("options", [])) != 4:
            continue
        item = {"id": qid, "stem": t["stem"], "options": t["options"], "answer": q["answer"]}
        if (all(verify.parse_number(o) for o in t["options"]) and verify.numbers_in(t["stem"])
                and (bank.startswith("physics") or generate._has_inputs(item, bank.split("-")[0].capitalize()))):
            numeric.append(item)
        else:
            other.append(item)
    return numeric, other


def spread(items, k):
    """k items spread evenly through the list (the same ones every run)."""
    if k <= 0:
        return []
    if k >= len(items):
        return items
    step = len(items) / k
    return [items[int(i * step)] for i in range(k)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--numbers", type=int, default=10, help="questions for the new-numbers test")
    ap.add_argument("--context", type=int, default=10, help="questions for the new-context test")
    ap.add_argument("--variants", type=int, default=2, help="variants wanted per question")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high"])
    ap.add_argument("--max-usd", type=float, default=2.0, help="stop starting new questions once this much is spent")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--bank", default="physics-p2", help="the multiple-choice bank (physics-p2, chemistry-p2, biology-p2)")
    ap.add_argument("--store-out", help="write the questions and their storable variants here, for scripts/alternatives_import.py")
    ap.add_argument("--e2e", type=int, default=0, help="also run the real job (scripts/alternatives/run.py) on this many "
                                                       "questions twice, to check the variant bank saves paid-for work")
    ap.add_argument("--name", default="alternatives-pilot", help="report file name (without extension)")
    ap.add_argument("--request", help="a JSON file with any of these options (numbers, context, variants, effort, max_usd, "
                                      "name); used when the workflow starts from a push to the development branch")
    args = ap.parse_args()
    if args.request:
        for k, v in json.loads(Path(args.request).read_text()).items():
            if k in ("numbers", "context", "variants", "max_usd", "effort", "name", "e2e"):
                setattr(args, k, type(getattr(args, k))(v))
    args.max_usd = min(args.max_usd, HARD_CAP_USD)
    cfg = load_config()
    ab = cfg["ai_build"]
    numeric, other = candidates(cfg, args.bank)
    subject = {"physics": "Physics", "chemistry": "Chemistry", "biology": "Biology"}.get(get_bank(cfg, args.bank).get("subject"), "Physics")
    plan = [("numbers", q) for q in spread(numeric, args.numbers)] + \
           [("context", q) for q in spread(numeric[1::2] + other, args.context)]
    prices = ab["prices"]
    est = len(plan) * (0.05 + 0.02 * args.variants)
    print(f"{len(numeric)} numeric and {len(other)} other candidate questions. Sample: {args.numbers} numbers + {args.context} "
          f"context, {args.variants} variants each, model {ab['model']}, effort {args.effort}: rough estimate US${est:.2f}.")
    if args.dry_run:
        for kind, q in plan:
            print(f"  {kind:8} {q['id']}")
        return
    from claude import Claude
    engine = Claude(model=ab["model"], effort=args.effort, max_calls=len(plan) * 6, revision_effort=args.effort,
                    max_output_tokens=int(ab.get("max_output_tokens", 16000)), fallbacks=ab.get("fallbacks", "default"))
    engine.cache_fixed = True
    rows, started = [], time.time()
    for kind, q in plan:
        spent = engine.cost(prices)
        if spent >= args.max_usd:
            print(f"::warning::Stopped at US${spent:.2f} (cap {args.max_usd:.2f}) after {len(rows)} of {len(plan)} questions.")
            break
        before = engine.cost(prices)
        try:
            res = generate.make_variants(engine, kind, q, args.variants, subject=subject)
        except Exception as e:  # noqa: BLE001 - report it and go on with the next question
            res = {"applicable": None, "reason": f"error: {type(e).__name__}: {str(e)[:150]}", "variants": [], "control": None, "calls": 0}
        rows.append({"kind": kind, "id": q["id"], "original": {k: q[k] for k in ("stem", "options", "answer")},
                     "usd": round(engine.cost(prices) - before, 4), **res})
        ok = sum(1 for v in res["variants"] if v["ok"])
        print(f"{kind:8} {q['id']:6} applicable={res['applicable']} variants ok {ok}/{args.variants} "
              f"control={res['control']} ${rows[-1]['usd']:.3f}", flush=True)
    write_report(args, rows, engine, prices, time.time() - started, ab)
    if args.store_out:                       # every question's variants; the importer keeps only the usable ones and re-checks them
        keep = [{"id": r["id"], "kind": r["kind"], "variants": r["variants"]} for r in rows if any(v["ok"] for v in r["variants"])]
        Path(args.store_out).write_text(json.dumps(keep, ensure_ascii=False, default=dict), encoding="utf-8")
        print(f"Variants for the real bank: {sum(1 for r in keep for v in r['variants'] if v['ok'])} from {len(keep)} questions")
    if args.e2e:
        e2e(args, cfg, numeric)


def e2e(args, cfg, numeric):
    """Run the real job twice on a few questions with a throw-away staff key and folder: the second run must find everything in
    the variant bank and call no AI. Then a third with `regenerate`. Prints counts and cost only."""
    import tempfile

    import store
    import vault
    from alternatives import cache, run

    password = "pilot only password"
    key = vault.key_from_lock(vault.new_lock(password), password)
    store.STAFF = Path(tempfile.mkdtemp()) / "data" / "staff"
    alt = run.settings(cfg)
    ids = [q["id"] for q in spread(numeric, args.e2e)]
    items = [{"id": i, "kinds": ["numbers", "context", "both"], "want": 2} for i in ids]
    for label, extra in (("first run", {}), ("second run (should be free)", {}), ("regenerate one question", {"regenerate": ids[:1]})):
        request = run.validate({"kind": "alternatives", "ticket": "e2etest1", "bank": "physics-p2", "items": items, **extra}, alt, cfg)
        result, book = run.run(request, cfg, key)
        cache.save(key, "physics-p2", run.merge_book(key, "physics-p2", book))
        got = {k: sum(len(s.get("variants", [])) for it in result["items"].values() for kk, s in it.items() if kk == k)
               for k in ("numbers", "context", "both")}
        cached = sum(s.get("cached", 0) for it in result["items"].values() for s in it.values() if isinstance(s, dict))
        new = sum(s.get("generated", 0) for it in result["items"].values() for s in it.values() if isinstance(s, dict))
        u = result["usage"]
        print(f"E2E {label}: {len(ids)} questions; variants returned {got}; from the bank {cached}, new {new}; "
              f"{u['calls']} calls, US${u['usd']:.3f}; error: {result.get('error') or 'none'}", flush=True)
        (OUT / f"{args.name}-e2e.txt").parent.mkdir(exist_ok=True)
        with open(OUT / f"{args.name}-e2e.txt", "a", encoding="utf-8") as f:
            f.write(f"{label}: variants {got}; from the bank {cached}, new {new}; {u['calls']} calls, US${u['usd']:.3f}\n")


def stats(rows, kind):
    mine = [r for r in rows if r["kind"] == kind]
    ok_rows = [r for r in mine if r["applicable"]]
    vs = [v for r in ok_rows for v in r["variants"] if v["problems"] != [generate.SPARE]]
    reasons = Counter(p[:110] for v in vs for p in v["problems"])
    return {"questions": len(mine), "applicable": len(ok_rows),
            "not_applicable": Counter(r["reason"][:80] for r in mine if r["applicable"] is False),
            "got_enough": sum(1 for r in ok_rows if sum(v["ok"] for v in r["variants"]) >= 1),
            "variants_written": len(vs), "variants_ok": sum(v["ok"] for v in vs),
            "solver_agree": sum(1 for v in vs if v["solve"] == "agree"),
            "solver_uncertain": sum(1 for v in vs if v["solve"] == "uncertain"),
            "control_wrong": sum(1 for r in ok_rows if r["control"] is False),
            "usd": round(sum(r["usd"] for r in mine), 3), "reasons": reasons.most_common(12)}


def write_report(args, rows, engine, prices, secs, ab):
    OUT.mkdir(exist_ok=True)
    total = engine.cost(prices)
    s = {k: stats(rows, k) for k in ("numbers", "context")}
    md = [f"# Make alternatives, phase 2 pilot ({args.bank}, {len(rows)} questions, effort {args.effort})", "",
          f"- Model {ab['model']}; real cost **US${total:.2f}** ({engine.input_tokens:,} tokens in, {engine.output_tokens:,} out, "
          f"{engine.calls} calls) in {secs / 60:.1f} minutes.", ""]
    for kind, st in s.items():
        if not st["questions"]:
            continue
        md += [f"## {kind}", "", f"- Questions tried: {st['questions']}; the AI judged {st['applicable']} applicable "
               f"(not applicable: {dict(st['not_applicable']) or 'none'}).",
               f"- Variants written (excluding spares): {st['variants_written']}; passed every check: **{st['variants_ok']}**; "
               f"solver agreed: {st['solver_agree']}; solver-uncertain (it got the original wrong): {st['solver_uncertain']}; "
               f"questions where the solver got the original wrong: {st['control_wrong']}.",
               f"- Questions with at least one good variant: {st['got_enough']} of {st['applicable']}.",
               f"- Cost: US${st['usd']:.3f} (about US${st['usd'] / max(1, st['questions']):.3f} per question).",
               "- Reasons variants failed:"] + [f"  - {n} x {r}" for r, n in st["reasons"]] + [""]
    md.append("## Every question")
    for r in rows:
        md += ["", f"### {r['kind']} {r['id']} (applicable: {r['applicable']}, control right: {r['control']}, ${r['usd']:.3f})",
               "**Original**", "```", r["original"]["stem"], *[f"{'ABCD'[i]}  {o}" for i, o in enumerate(r["original"]["options"])],
               f"answer {r['original']['answer']}", "```"]
        if r["applicable"] is False:
            md.append(f"Not applicable: {r['reason']}")
        for i, v in enumerate(r["variants"], 1):
            status = "OK" if v["ok"] else "FAILED: " + "; ".join(v["problems"])
            md += [f"**Variant {i}: {status}** (solver: {v['solve'] or 'n/a'}{', ' + v['setting'] if v['setting'] else ''})", "```",
                   v["stem"], *[f"{'ABCD'[j]}  {o}" for j, o in enumerate(v["options"])], f"answer {v['answer']}"]
            if v["expression"]:
                md.append("expression: " + v["expression"] + "   " + ", ".join(f"{q['name']}: {q['old']:g} -> {q['new']:g} {q['unit']}"
                                                                              for q in v["quantities"]))
            if v["notes"]:
                md.append("notes: " + "; ".join(v["notes"]))
            md.append("```")
    (OUT / f"{args.name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (OUT / f"{args.name}.json").write_text(json.dumps({"stats": s, "rows": rows, "usd": round(total, 4)}, ensure_ascii=False,
                                                       indent=1, default=dict), encoding="utf-8")
    print(f"Real cost US${total:.2f}. Report: pilot-reports/{args.name}.md")


if __name__ == "__main__":
    sys.exit(main())
