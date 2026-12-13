"""Pilot, paid (a few US dollars): try rewriting STRUCTURED (Paper 4) questions with Claude and report what works.
For each sampled question it writes variants (new numbers, new context, or both), runs the code checks, the blind solve and
mark, and the equivalence audit (scripts/alternatives/structured_*.py), then draws the passing variants as pages and a mark scheme.

  python scripts/alternatives_structured_pilot.py [--bank physics-p4] [--numbers 4] [--context 2] [--both 0] [--variants 2]
         [--effort medium] [--max-usd 2.5] [--images 6] [--dry-run] [--name alternatives-structured-pilot]

The questions are past-paper questions already published on the site, so the report (which quotes them, the variants and their mark
schemes, so a teacher can judge them) can be committed: pilot-reports/<name>.md, .json and <name>-images/. Reserved questions are not
in these banks' text files. Needs CLAUDE_API_KEY. --dry-run only lists the sample.
"""
import argparse
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "generator"))

from alternatives import methods, patch_plan, pictures  # noqa: E402
from alternatives import structured_generate as sg  # noqa: E402
from alternatives import structured_prompts as sp  # noqa: E402
from alternatives.structured_audit import classify, has_calculation  # noqa: E402
from common import bank_paths, get_bank, load_config, load_json  # noqa: E402

OUT = HERE.parent / "pilot-reports"
HARD_CAP_USD = 12.0
SUBJECTS = {"physics": "Physics", "chemistry": "Chemistry", "biology": "Biology"}


def _is_new(prep):
    """A question that only the newer picture rules allow: mixed pictures, three or four pictures, or a 'not to scale' caption."""
    import re
    figs = prep.get("figures") or []
    return prep["class"] == "M" or (prep["class"] in ("K", "W") and (len(figs) > 2 or any(re.search(r"not (drawn )?to scale", d, re.I) for d in figs)))


def candidates(cfg, bank, figures="none", chains="none"):
    """(with a calculation, without) sorted question ids whose records can be rewritten. figures: 'none' = no figure at all,
    'redrawable' = also questions whose figures the code can draw, 'only' = only those, 'pictures' = only questions whose original picture is
    kept (K), put into words (W) or mixed (M), 'all' = every kind."""
    paths = bank_paths(cfg, bank)
    rec = load_json(paths["data"] / "enriched.json", {})
    questions = {q["id"]: q for q in load_json(paths["questions"], {"questions": []})["questions"]}
    calc, other = [], []
    swapped = methods.swap_ids(cfg, bank)       # method questions are swapped in with no AI, so they are never rewritten
    for qid in sorted(rec, key=lambda i: (len(i), i)):
        r = rec[qid]
        if qid in swapped:
            continue
        prep = sg.prepare(r)
        if not prep:
            continue
        cls = prep["class"]
        if chains != "none":                       # part by part: rewrite only the chains of dependent parts that can change
            prep = patch_plan.chain_prep(prep, chains)
            if not prep:
                continue
            pictures.attach(prep, paths["data"], qid, questions.get(qid))
            calc.append((qid, prep))
            continue
        if (figures == "none" and cls != "A") or (figures == "only" and cls != "B") or (figures == "redrawable" and cls not in ("A", "B")) \
                or (figures == "pictures" and cls not in ("K", "W", "M")) or (figures == "mixed" and cls != "M") or (figures == "new" and not _is_new(prep)):
            continue
        pictures.attach(prep, paths["data"], qid, questions.get(qid))
        (calc if has_calculation(r) else other).append((qid, prep))
    return calc, other


def spread(items, k, offset=0.0):
    """k items spread evenly through the list; offset (0 to 1, a fraction of one step) shifts the choice to other questions."""
    if k <= 0:
        return []
    if k >= len(items):
        return items
    step = len(items) / k
    return [items[int((i + offset) * step) % len(items)] for i in range(k)]


def md_question(q, title):
    out = [f"**{title}**", "```"]
    if q["context"]:
        out.append(q["context"])
    for t in q["tables"]:
        out.append(sp.table_text(t))
    for f in q["figures"]:
        out.append(f"[figure] {f[:160]}")
    out += [f"{p['label']} [{p['marks']}] {p['text']}" for p in q["parts"]]
    out.append("-- mark scheme --")
    out += [f"{s['label']} [{s['marks']}] " + " | ".join(s["points"]) for s in q["scheme"]]
    out.append("```")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", default="physics-p4")
    ap.add_argument("--numbers", type=int, default=4)
    ap.add_argument("--context", type=int, default=2)
    ap.add_argument("--both", type=int, default=0)
    ap.add_argument("--variants", type=int, default=2)
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high"])
    ap.add_argument("--max-usd", type=float, default=2.5)
    ap.add_argument("--images", type=int, default=6, help="draw this many passing variants into the report folder")
    ap.add_argument("--figures", default="none", choices=["none", "redrawable", "only", "pictures", "mixed", "new", "all"])
    ap.add_argument("--chains", default="none", choices=["none", "plain", "all"],
                    help="part-by-part rewriting (new numbers only): rewrite just the chains of dependent parts, 'plain' = calculations that use no "
                         "figure, graph or table, 'all' = every chain the code can handle; the rest of the question is copied unchanged")
    ap.add_argument("--e2e", type=int, default=0, help="also run the real website job (alternatives/run.py) on this many questions, twice "
                                                       "(the second run must be free), and export the variants and their pictures decrypted into "
                                                       "pilot-reports/<name>-e2e/ for testing the review screen")
    ap.add_argument("--bench", type=int, default=0, help="speed test of the real website job: this many questions (numbers) written with "
                    "1 worker and then with --parallel workers, each into an empty variant bank; reports the time of each")
    ap.add_argument("--parallel", type=int, default=4)
    ap.add_argument("--offset", type=float, default=0.0, help="0 to 1: pick other questions than the same spread with offset 0")
    ap.add_argument("--store-out", help="write every valid variant (with its question record) to this JSON file, to be stored in the real bank")
    ap.add_argument("--workers", type=int, default=1, help="questions written at the same time in the main trial")
    ap.add_argument("--compact", action="store_true", help="large trial: no question text in the report, an error taxonomy instead")
    ap.add_argument("--ids", default="", help="comma-separated question ids: test only these (numbers and context for each; --numbers/--context are ignored)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--name", default="alternatives-structured-pilot")
    ap.add_argument("--request", help="a JSON file with any of these options (used when started by a push to the development branch)")
    args = ap.parse_args()
    if args.request:
        for k, v in json.loads(Path(args.request).read_text()).items():
            if k.replace("-", "_") in vars(args) and k != "request":
                setattr(args, k.replace("-", "_"), type(getattr(args, k.replace("-", "_")))(v))
    args.max_usd = min(args.max_usd, HARD_CAP_USD)
    cfg = load_config()
    ab = cfg["ai_build"]
    bank = get_bank(cfg, args.bank)
    subject = SUBJECTS.get(bank["subject"], "Physics")
    calc, other = candidates(cfg, args.bank, args.figures, args.chains)
    if args.chains != "none":
        args.context = args.both = 0
    if args.ids:
        want = {i.strip() for i in args.ids.split(",") if i.strip()}
        calc, other = [c for c in calc if c[0] in want], [c for c in other if c[0] in want]
        args.numbers, args.context = len(calc), len(other) + len(calc)
    plan = ([("numbers", i, p) for i, p in spread(calc, args.numbers, args.offset)]
            + [("context", i, p) for i, p in spread(other + calc[1::2], args.context, args.offset)]
            + [("both", i, p) for i, p in spread(calc[1::3], args.both, args.offset)])
    print(f"{args.bank}: {len(calc)} rewritable questions with a calculation and {len(other)} without. Sample: {args.numbers} numbers, "
          f"{args.context} context, {args.both} both, {args.variants} variants each, effort {args.effort}, cap US${args.max_usd:.2f}.")
    if args.dry_run:
        for kind, qid, _ in plan:
            print(f"  {kind:8} {qid}")
        return
    if args.bench:
        bench(args, cfg, calc)
        return
    from claude import Claude
    engine = Claude(model=ab["model"], effort=args.effort, max_calls=len(plan) * 30, revision_effort=args.effort,
                    max_output_tokens=int(ab.get("max_output_tokens", 16000)), fallbacks=ab.get("fallbacks", "default"))
    engine.cache_fixed = True
    prices = ab["prices"]
    rows, started, drawn = [], time.time(), 0
    img_dir = OUT / f"{args.name}-images"
    import threading
    from concurrent.futures import ThreadPoolExecutor
    lock = threading.Lock()

    def work(item):
        kind, qid, prep = item
        with lock:
            if engine.cost(prices) >= args.max_usd:
                return None                                   # the cap: nothing new is started
            before = engine.cost(prices)
        try:
            res = sg.make_variants(engine, kind, prep, args.variants, subject)
        except Exception as e:  # noqa: BLE001 - report it and go on
            res = {"applicable": None, "reason": f"error: {type(e).__name__}: {str(e)[:150]}", "variants": [], "control": None, "calls": 0}
        # with several workers the cost between two readings includes other questions' calls, so this is only an estimate
        row = {"kind": kind, "id": qid, "prep": prep, "usd": round(engine.cost(prices) - before, 4), **res}
        ok = sum(1 for v in res["variants"] if v["ok"])
        print(f"{kind:8} {qid:8} applicable={res['applicable']} ok {ok}/{args.variants} control={res['control']} calls={res.get('calls')}", flush=True)
        return row

    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as pool_:
            done = list(pool_.map(work, plan))
    else:
        done = [work(i) for i in plan]
    rows = [r for r in done if r]
    if len(rows) < len(plan):
        print(f"::warning::Stopped at the cap (US${args.max_usd:.2f}) after {len(rows)} of {len(plan)} questions.")
    for row in rows:                                       # drawing is done here, one at a time
        for k, v in enumerate(row["variants"], 1):
            if v["ok"] and drawn < args.images:
                try:
                    pics = sg.render(v["variant"], dpi=110)
                    img_dir.mkdir(parents=True, exist_ok=True)
                    v["images"] = []
                    for tag, pages in (("q", pics["pages"]), ("ms", pics["ms"])):
                        for n, (png, _, _) in enumerate(pages, 1):
                            name = f"{args.bank}-{row['id']}-{row['kind']}-{k}-{tag}{n}.png"
                            (img_dir / name).write_bytes(png)
                            v["images"].append(f"{args.name}-images/{name}")
                    drawn += 1
                except Exception as e:  # noqa: BLE001
                    v["notes"].append(f"check: drawing failed: {type(e).__name__}: {str(e)[:100]}")
    if rows:
        report(args, rows, engine, prices, time.time() - started, ab)
    if rows and args.store_out:
        keep = [{"id": r["id"], "kind": r["kind"], "variants": [v for v in r["variants"] if v["ok"]]} for r in rows]
        Path(args.store_out).write_text(json.dumps([r for r in keep if r["variants"]], ensure_ascii=False, default=dict), encoding="utf-8")
        print(f"Valid variants for the real bank: {sum(len(r['variants']) for r in keep)} (in {args.store_out})")
    if args.e2e:
        e2e(args, cfg, calc, other)


def e2e(args, cfg, calc, other):
    """Run the real job (what workflow 9 runs) with a throw-away staff key and folder: first run, then a second that must find
    everything in the variant bank. Exports the bank and the decrypted pictures so the review screen can be tried on real variants."""
    import shutil
    import tempfile

    import store
    import vault
    from alternatives import cache, run

    key = vault.key_from_lock(vault.new_lock("pilot only password"), "pilot only password")
    root = Path(tempfile.mkdtemp())
    store.STAFF = root / "data" / "staff"
    alt = run.settings(cfg)
    ids = [i for i, _ in spread(calc, args.e2e)]
    items = [{"id": i, "kinds": ["numbers"], "want": 2} for i in ids] + [{"id": spread(other, 1)[0][0], "kinds": ["context"], "want": 2}]
    items += [{"id": ids[0], "kinds": ["both"], "want": 2}]
    out = OUT / f"{args.name}-e2e"
    for label in ("first run", "second run (should be free)"):
        req = run.validate({"kind": "alternatives", "ticket": "e2etest1", "bank": args.bank, "items": items}, alt, cfg)
        result, book = run.run(req, cfg, key)
        cache.save(key, args.bank, run.merge_book(key, args.bank, book))
        new = sum(s.get("generated", 0) for it in result["items"].values() for s in it.values() if isinstance(s, dict))
        got = sum(s.get("cached", 0) for it in result["items"].values() for s in it.values() if isinstance(s, dict))
        u = result["usage"]
        print(f"E2E {label}: {len(items)} requests; from the bank {got}, new {new}; {u['calls']} calls, US${u['usd']:.3f}; error: {result.get('error') or 'none'}", flush=True)
        with open(OUT / f"{args.name}-e2e.txt", "a", encoding="utf-8") as f:
            f.write(f"{label}: from the bank {got}, new {new}; {u['calls']} calls, US${u['usd']:.3f}\n")
    # export, decrypted: images next to a bank.json whose image paths point at them
    book = cache.load(key, args.bank)
    (out / "images").mkdir(parents=True, exist_ok=True)
    for qid, entry in book["questions"].items():
        for v in entry["variants"]:
            for kind in ("pages", "ms"):
                for pg in v.get(kind, []):
                    src = store.STAFF.parent.parent / pg["image"]
                    name = Path(pg["image"]).name.replace(".enc", ".png")
                    (out / "images" / name).write_bytes(vault.unseal(key, src.read_bytes()))
                    pg["file"] = f"pilot-reports/{args.name}-e2e/images/{name}"
    (out / "bank.json").write_text(json.dumps(book, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Exported {sum(len(e['variants']) for e in book['questions'].values())} variants to pilot-reports/{args.name}-e2e/")
    shutil.rmtree(root, ignore_errors=True)


def bench(args, cfg, calc):
    """Time the real website job on the same questions with 1 worker and with N, each into an empty variant bank. The AI's answers
    differ a little from run to run, so the calls and cost are shown too; the parallel run goes first so any prompt-cache benefit
    to the later run counts against the parallel result, not for it."""
    import tempfile

    import store
    import vault
    from alternatives import cache, run

    key = vault.key_from_lock(vault.new_lock("pilot only password"), "pilot only password")
    ids = [i for i, _ in spread(calc, args.bench)]
    items = [{"id": i, "kinds": ["numbers"], "want": 2} for i in ids]
    rows = []
    for workers in (args.parallel, 1):
        store.STAFF = Path(tempfile.mkdtemp()) / "data" / "staff"
        alt = {**run.settings(cfg), "parallel": workers, "max_usd_per_run": args.max_usd, "max_usd_per_day": 100, "max_calls": 400}
        c = {**cfg, "alternatives": alt}
        req = run.validate({"kind": "alternatives", "ticket": "bench001", "bank": args.bank, "items": items}, run.settings(c), c)
        t0 = time.time()
        result, book = run.run(req, c, key)
        secs = time.time() - t0
        new = sum(s.get("generated", 0) for it in result["items"].values() for s in it.values() if isinstance(s, dict))
        u = result["usage"]
        rows.append((workers, secs, new, u["calls"], u["usd"], result.get("error") or "none"))
        print(f"BENCH workers={workers}: {len(items)} questions, {new} variants stored, {u['calls']} calls, US${u['usd']:.3f}, {secs:.0f} s; error: {rows[-1][5]}", flush=True)
    OUT.mkdir(exist_ok=True)
    (a, b) = rows
    md = [f"# Speed test: {len(items)} structured questions, 1 worker against {a[0]}", "", "| workers | seconds | variants stored | AI calls | US$ |", "|---|---|---|---|---|"]
    md += [f"| {w} | {s:.0f} | {n} | {c_} | {u:.3f} |" for w, s, n, c_, u, _ in rows]
    md += ["", f"Speed-up: **{b[1] / a[1]:.1f}x** ({b[1]:.0f} s down to {a[1]:.0f} s).", ""]
    (OUT / f"{args.name}.md").write_text("\n".join(md), encoding="utf-8")


def stats(rows, kind):
    mine = [r for r in rows if r["kind"] == kind]
    app = [r for r in mine if r["applicable"]]
    vs = [v for r in app for v in r["variants"] if v["problems"] != [sg.SPARE]]
    return {"questions": len(mine), "applicable": len(app),
            "not_applicable": Counter(r["reason"][:90] for r in mine if r["applicable"] is False),
            "got_enough": sum(1 for r in app if any(v["ok"] for v in r["variants"])),
            "variants": len(vs), "ok": sum(v["ok"] for v in vs),
            "agree": sum(v["solve"] == "agree" for v in vs), "uncertain": sum(v["solve"] == "uncertain" for v in vs),
            "control_wrong": sum(r["control"] is False for r in app),
            "usd": round(sum(r["usd"] for r in mine), 3), "calls": sum(r.get("calls", 0) for r in mine), "repaired": sum(r.get("repaired", 0) for r in mine),
            "reasons": Counter(p[:120] for v in vs for p in v["problems"]).most_common(12)}


def reason_key(reason):
    """A failure reason with the particulars removed, so the same kind of failure counts together."""
    r = re.sub(r"'[^']*'", "'_'", reason)
    r = re.sub(r"\(\w+\)(\(\w+\))?\d?", "(P)", r)            # part labels
    r = re.sub(r"Fig\. \d+", "Fig. N", r)
    r = re.sub(r"-?\d+(\.\d+)?(e-?\d+)?", "N", r)
    r = re.sub(r"(N[ ,]*)+", "N ", r)
    return r.strip()[:110]


def taxonomy(rows):
    """Markdown tables: failure kinds by frequency, pass rate by class and kind, and the questions that never got a good variant."""
    import collections
    fails = collections.Counter()
    by_q = collections.defaultdict(set)
    cells = collections.defaultdict(lambda: [0, 0, 0, 0])        # (class, kind) -> variants, ok, questions, questions with a good one
    for r in rows:
        key = (r["prep"].get("class", "?"), r["kind"])
        if r["applicable"]:
            cells[key][2] += 1
            cells[key][3] += any(v["ok"] for v in r["variants"])
        for v in r["variants"]:
            if v["problems"] == [sg.SPARE]:
                continue
            cells[key][0] += 1
            cells[key][1] += v["ok"]
            for p in v["problems"]:
                k = reason_key(p)
                fails[k] += 1
                by_q[k].add(r["id"])
    md = ["## Pass rate by class and kind (A = no figure, B = redrawable figure)", "",
          "| class | kind | questions | with a good variant | variants | passed | pass rate |", "|---|---|---|---|---|---|---|"]
    for (c, k), (nv, ok, nq, good) in sorted(cells.items()):
        md.append(f"| {c} | {k} | {nq} | {good} | {nv} | {ok} | {ok / max(1, nv):.0%} |")
    md += ["", "## Failure reasons (particulars removed), most frequent first", "", "| times | questions | reason |", "|---|---|---|"]
    md += [f"| {n} | {len(by_q[k])} | {k} |" for k, n in fails.most_common(40)]
    never = [f"{r['kind']} {r['id']}" for r in rows if r["applicable"] and not any(v["ok"] for v in r["variants"])]
    na = collections.Counter(reason_key(r["reason"]) for r in rows if r["applicable"] is False)
    md += ["", f"## Questions that never got a good variant ({len(never)}): " + (", ".join(never) or "none"), "",
           "## Judged not applicable by the AI", ""] + [f"- {n} x {k}" for k, n in na.most_common(15)] + [""]
    return md


def compact_rows(rows):
    """The rows without question text: what the JSON keeps for a large trial."""
    return [{"kind": r["kind"], "id": r["id"], "class": r["prep"].get("class"), "figures": len(r["prep"].get("figures") or []),
             "applicable": r["applicable"], "reason": r.get("reason", ""), "control": r.get("control"), "calls": r.get("calls", 0), "repaired": r.get("repaired", 0),
             "variants": [{"ok": v["ok"], "problems": v["problems"], "solve": v["solve"], "score": v.get("score"), "notes": v["notes"],
                           "kind": v["kind"]} for v in r["variants"]]} for r in rows]


def report(args, rows, engine, prices, secs, ab):
    OUT.mkdir(exist_ok=True)
    total = engine.cost(prices)
    st = {k: stats(rows, k) for k in ("numbers", "context", "both")}
    md = [f"# Structured questions: rewriting pilot ({args.bank}, {len(rows)} questions, effort {args.effort})", "",
          f"- Model {ab['model']}; real cost **US${total:.2f}** ({engine.input_tokens:,} tokens in, {engine.output_tokens:,} out, "
          f"{engine.calls} calls) in {secs / 60:.1f} minutes.", ""]
    for kind, s in st.items():
        if not s["questions"]:
            continue
        md += [f"## {kind}", "", f"- Tried {s['questions']}; the AI judged {s['applicable']} applicable (not applicable: {dict(s['not_applicable']) or 'none'}).",
               f"- Variants written: {s['variants']}; passed every check: **{s['ok']}**; blind solver agreed: {s['agree']}; "
               f"uncertain (it lost marks on the original): {s['uncertain']}; questions where it did: {s['control_wrong']}.",
               f"- Questions with at least one good variant: {s['got_enough']} of {s['applicable']}. Variants corrected by a repair call after failing a check: {s['repaired']}.",
               (f"- {s['calls']} calls (about US${total * s['calls'] / max(1, sum(x['calls'] for x in st.values())) / max(1, s['questions']):.3f} per question; "
                "with several workers the cost is split by calls)." if args.workers > 1 else
                f"- Cost US${s['usd']:.3f} for {s['calls']} calls (about US${s['usd'] / max(1, s['questions']):.3f} per question)."),
               "- Why variants failed:"] + [f"  - {n} x {r}" for r, n in s["reasons"]] + [""]
    md += taxonomy(rows)
    if args.compact:
        (OUT / f"{args.name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        (OUT / f"{args.name}.json").write_text(json.dumps({"stats": st, "rows": compact_rows(rows), "usd": round(total, 4)}, ensure_ascii=False, indent=1, default=dict), encoding="utf-8")
        print(f"Real cost US${total:.2f}. Report: pilot-reports/{args.name}.md")
        return
    md.append("## Every question")
    for r in rows:
        md += ["", f"### {r['kind']} {r['id']} (applicable: {r['applicable']}, control right: {r['control']}, {r.get('calls', 0)} calls, ${r['usd']:.3f})"]
        md += md_question(r["prep"], "Original")
        if r["applicable"] is False:
            md.append(f"Not applicable: {r['reason']}")
        for i, v in enumerate(r["variants"], 1):
            status = "OK" if v["ok"] else "FAILED: " + "; ".join(v["problems"])
            score = f", blind score {v['score'][0]}/{v['score'][1]}" if v.get("score") else ""
            md.append(f"**Variant {i}: {status}** (solver: {v['solve'] or 'n/a'}{score}{', ' + v['setting'] if v['setting'] else ''})")
            md += md_question(sv_prep(v["variant"]), "Rewritten")
            md.append("changed: " + "; ".join(v["variant"].get("changed") or []))
            if v["notes"]:
                md.append("notes: " + "; ".join(v["notes"]))
            md += [f"![{n}]({n})" for n in v.get("images", [])]
    (OUT / f"{args.name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (OUT / f"{args.name}.json").write_text(json.dumps({"stats": st, "rows": rows, "usd": round(total, 4)}, ensure_ascii=False, indent=1, default=dict), encoding="utf-8")
    print(f"Real cost US${total:.2f}. Report: pilot-reports/{args.name}.md")


def sv_prep(var):
    from alternatives.structured_verify import prep_of
    return prep_of(var)


if __name__ == "__main__":
    sys.exit(main())
