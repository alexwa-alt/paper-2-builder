"""Parametric-template pilot: one AI call per question writes a TEMPLATE (see alternatives/template.py), code makes the variants, and an
independent blind solve of two of them checks the formulas. Runs through the Message Batches API (half price) or live (full price).

  python scripts/alternatives_template_pilot.py --bank physics-p4 --questions 30 --batch --max-usd 3 --store-out pilot-store.json

Writes pilot-reports/<name>.md and .json (no question text) and, with --store-out, the valid variants for the real variant bank."""
import argparse
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "generator"))

from alternatives import batch as batchmod  # noqa: E402
from alternatives import methods, pictures  # noqa: E402
from alternatives import structured_generate as sg  # noqa: E402
from alternatives import structured_prompts as sp  # noqa: E402
from alternatives import structured_schema as ss  # noqa: E402
from alternatives import structured_verify as sv  # noqa: E402
from alternatives import template as tp  # noqa: E402
from alternatives import verify  # noqa: E402
from alternatives.structured_audit import has_calculation  # noqa: E402
from common import bank_paths, get_bank, load_config, load_json  # noqa: E402
from alternatives.generate import fixed as Fixed  # noqa: E402

OUT = HERE.parent / "pilot-reports"
SUBJECTS = {"physics": "Physics", "chemistry": "Chemistry", "biology": "Biology"}
REPAIR = ("\n\nYour template had these problems when it was checked. Reply with the corrected complete template (same structure), "
          "changing only what the problems require:\n")


def candidates(cfg, bank, subject, classes="A"):
    paths = bank_paths(cfg, bank)
    swapped = methods.swap_ids(cfg, bank)
    questions = {q["id"]: q for q in load_json(paths["questions"], {"questions": []})["questions"]}
    out = []
    for qid, rec in load_json(paths["data"] / "enriched.json", {}).items():
        prep = sg.prepare(rec)
        if prep and prep["class"] in classes.split(",") and qid not in swapped and has_calculation(rec) and len(prep["tables"]) <= 1:
            prep["subject"] = subject
            pictures.attach(prep, paths["data"], qid, questions.get(qid))
            out.append((qid, prep))
    return sorted(out, key=lambda x: (len(x[0]), x[0]))


def spread(items, k, offset=0.0):
    if k >= len(items):
        return items
    step = len(items) / k
    return [items[int((i + offset) * step) % len(items)] for i in range(k)]


def safe(qid):
    return "t_" + "".join(ch if ch.isalnum() else "_" for ch in qid)


def part_values(var):
    """{label: value} of the calculation parts of an instance (what the code computed)."""
    out = {}
    for p in var["parts"]:
        if (p.get("working") or "").strip():
            try:
                out[sv.lab(p["label"])] = verify.evaluate(p["working"], {})
            except Exception:  # noqa: BLE001
                pass
    return out


def solve_prompt(prep):
    return [Fixed(sp.SOLVE_RULES.format(subject=prep["subject"])), sp.solve_prompt(prep)]


def compare(values, answers):
    """({label: bool matched}) for each calculation part: does the solver's answer text contain the computed value?"""
    got = {sv.lab(a.label): a.answer for a in answers}

    def find(lab):
        if lab in got:
            return got[lab]
        bare = re.sub(r"[()\s]", "", lab)
        for k, v in got.items():                    # the solver may write a(i) or (a)(i) or (a) (i)
            if re.sub(r"[()\s]", "", k) == bare:
                return v
        return ""
    return {lab: sv.has_value(v, [find(lab)], rel=0.05) for lab, v in values.items()}


def control_values(orig):
    """What the original's own mark scheme gives for each part (the last number of its last mark point)."""
    out = {}
    for s in orig["scheme"]:
        nums = verify.numbers_in(" ".join(s["points"][-1:])) if s["points"] else []
        if nums:
            out[sv.lab(s["label"])] = nums[-1]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", default="physics-p4")
    ap.add_argument("--questions", type=int, default=20)
    ap.add_argument("--variants", type=int, default=6, help="variants made from each good template")
    ap.add_argument("--solve", type=int, default=2, help="variants of each template that an independent solver answers")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high"])
    ap.add_argument("--max-usd", type=float, default=3.0)
    ap.add_argument("--batch", action="store_true", help="Message Batches API (half price, slower)")
    ap.add_argument("--repairs", type=int, default=1, help="rounds in which a faulty template is sent back with its problems")
    ap.add_argument("--classes", default="A", help="question classes: A no figure, W picture put into words, K picture kept (e.g. A,W,K)")
    ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--ids", default="")
    ap.add_argument("--store-out")
    ap.add_argument("--name", default="alternatives-template-pilot")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cfg = load_config()
    ab = cfg["ai_build"]
    subject = SUBJECTS.get(get_bank(cfg, args.bank)["subject"], "Physics")
    cand = candidates(cfg, args.bank, subject, args.classes)
    if args.ids:
        want = {i.strip() for i in args.ids.split(",") if i.strip()}
        chosen = [c for c in cand if c[0] in want]
    else:
        chosen = spread(cand, args.questions, args.offset)
    print(f"{args.bank}: {len(cand)} calculation questions of classes {args.classes}; sample {len(chosen)}, {args.variants} variants each, "
          f"{'batch' if args.batch else 'live'}, effort {args.effort}, cap US${args.max_usd:.2f}.")
    if args.dry_run:
        print(" ".join(q for q, _ in chosen))
        return
    from claude import Claude
    engine = Claude(model=ab["model"], effort=args.effort, max_calls=len(chosen) * 12, revision_effort=args.effort,
                    max_output_tokens=int(ab.get("max_output_tokens", 16000)), fallbacks=None if args.batch else ab.get("fallbacks", "default"))
    engine.cache_fixed = True
    prices = ab["prices"]
    runner = (batchmod.Batch if args.batch else batchmod.Live)(engine, prices)
    t0 = time.time()
    for qid, prep in list(chosen):                    # a kept picture is cut out of the page first (once; cached in the repository)
        if prep.get("mode") in ("keep", "mixed"):
            try:
                if not pictures.ensure(engine, prep):
                    chosen.remove((qid, prep))
            except Exception as e:  # noqa: BLE001
                print(f"::warning::{qid}: picture: {type(e).__name__}: {str(e)[:80]}")
                chosen.remove((qid, prep))
    rows = {qid: {"id": qid, "prep": prep, "tpl": None, "status": "", "problems": [], "variants": [], "solve": [], "rounds": 0} for qid, prep in chosen}

    # ---- stage 1: the templates
    rules0 = {}
    jobs = {}
    for qid, row in rows.items():
        rules, body = tp.prompt(row["prep"], subject)
        rules0[qid] = (rules, body)
        jobs[safe(qid)] = ([Fixed(rules), body], tp.Template, args.effort)
    got = runner.run(jobs)
    for qid, row in rows.items():
        row["tpl"] = got.get(safe(qid))
        row["rounds"] = 1
    for rnd in range(args.repairs + 1):
        retry = {}
        for qid, row in rows.items():
            t = row["tpl"]
            if t is None:
                row["status"] = row["status"] or "no answer"
                continue
            if not t.applicable:
                row["status"] = "not applicable: " + t.reason[:100]
                row["tpl"] = None
                continue
            row["problems"] = tp.static_problems(t) + (tp.roundtrip_problems(t, row["prep"]) if not tp.static_problems(t) else [])
            if not row["problems"]:
                row["status"] = "template ok"
            elif rnd < args.repairs and runner.usd < args.max_usd:
                rules, body = rules0[qid]
                retry[safe(qid)] = ([Fixed(rules), body + "\n\nYOUR TEMPLATE\n" + t.model_dump_json() + REPAIR + "\n".join("- " + p for p in row["problems"])],
                                    tp.Template, args.effort)
                row["rounds"] += 1
            else:
                row["status"] = "template rejected: " + row["problems"][0][:100]
        if not retry:
            break
        back = runner.run(retry)
        for qid, row in rows.items():
            if safe(qid) in back:
                row["tpl"] = back[safe(qid)]
    # ---- variants made by code
    for qid, row in rows.items():
        if row["status"] != "template ok":
            continue
        made, last = tp.make_instances(row["tpl"], row["prep"], args.variants, seed=abs(hash(qid)) % 10**6)
        row["variants"] = made
        row["why_few"] = last
        if len(made) < 2:
            row["status"] = "could not make variants: " + (last[0][:170] if last else "constraints too tight")
    # ---- stage 2: an independent solve of the original and two variants
    jobs = {}
    for qid, row in rows.items():
        if row["status"] != "template ok":
            continue
        row["prep"]["subject"] = subject
        jobs[safe(qid) + "_c"] = (solve_prompt(row["prep"]), ss.SolveSheet, args.effort)
        for k, (var, _, _) in enumerate(row["variants"][:args.solve]):
            jobs[f"{safe(qid)}_v{k}"] = (solve_prompt({**sv.prep_of(var), "subject": subject}), ss.SolveSheet, args.effort)
    answers = runner.run(jobs) if runner.usd < args.max_usd * 1.5 else {}
    for qid, row in rows.items():
        if row["status"] != "template ok":
            continue
        ctrl = answers.get(safe(qid) + "_c")
        cv = control_values(row["prep"])
        c_ok = compare(cv, ctrl.answers) if ctrl else {}
        bad, checked = [], 0
        for k, (var, _, _) in enumerate(row["variants"][:args.solve]):
            s = answers.get(f"{safe(qid)}_v{k}")
            if s is None:
                continue
            res = compare(part_values(var), s.answers)
            for lab, okp in res.items():
                checked += 1
                if not okp and c_ok.get(lab, True):          # the solver got the original's part right but not this one
                    bad.append(lab)
        row["checked"], row["bad"] = checked, sorted(set(bad))
        if ctrl is None:
            row["status"] = "not solved (no answer)"
        elif checked == 0:
            row["status"] = "valid, not checked (no calculation part could be compared with the solver's answers)"
        elif bad:
            row["status"] = "solver disagrees on " + ", ".join(sorted(set(bad)))
        else:
            row["status"] = "valid"
    report(args, rows, runner, engine, prices, time.time() - t0)
    if args.store_out:
        keep = []
        for qid, row in rows.items():
            if not row["status"].startswith("valid"):
                continue
            base = sg.fingerprint(row["prep"])
            recs = []
            for var, notes, vals in row["variants"]:
                rec = sg._record("numbers", var, base)
                rec.update(ok=True, solve="agree" if row["status"] == "valid" else "uncertain", notes=["parametric: made by code from a template; every answer is computed from the formulas"] + notes,
                           score=None)
                recs.append(rec)
            keep.append({"id": qid, "kind": "numbers", "variants": recs})
        Path(args.store_out).write_text(json.dumps(keep, ensure_ascii=False, default=dict), encoding="utf-8")
        print(f"Valid variants for the real bank: {sum(len(r['variants']) for r in keep)} from {len(keep)} questions")


def report(args, rows, runner, engine, prices, secs):
    OUT.mkdir(exist_ok=True)
    n = len(rows)
    tried = Counter(r["status"].split(":")[0].split(" on ")[0].split(" (")[0] for r in rows.values())
    valid = [r for r in rows.values() if r["status"] == "valid"]
    unchecked = [r for r in rows.values() if r["status"].startswith("valid, not checked")]
    nv = sum(len(r["variants"]) for r in valid)
    usd = runner.usd
    batched = args.batch
    md = [f"# Parametric templates: {args.bank}, {n} questions ({'batch, half price' if batched else 'live, full price'})", "",
          f"- Real cost **US${usd:.2f}** ({engine.input_tokens:,} tokens in, {engine.output_tokens:,} out, {engine.calls} answers) in {secs / 60:.1f} minutes.",
          f"- Templates valid: **{len(valid)} of {n}** ({len(valid) / max(n, 1):.0%}), plus {len(unchecked)} valid but not checkable by the solver. Variants made by code from the valid ones: **{nv}** ({args.variants} each).",
          f"- Cost per valid template US${usd / max(len(valid), 1):.3f}; per variant US${usd / max(nv, 1):.4f}; per question tried US${usd / max(n, 1):.3f}.",
          f"- Whole-question AI rewriting for comparison: about US$0.05 to 0.10 per passing variant at 66 to 90% pass rate (Physics P4 A-class).", "",
          "## Outcome per question", "", "| outcome | questions |", "|---|---|"]
    md += [f"| {k} | {v} |" for k, v in tried.most_common()]
    reasons = Counter(r["status"][:180] for r in rows.values() if r["status"] != "valid")
    md += ["", "## Why not valid", ""] + [f"- {v} x {k}" for k, v in reasons.most_common()]
    probs = Counter(p[:130] for r in rows.values() for p in r["problems"] if r["status"] != "valid")
    md += ["", "## Template problems found by the checks (first attempt of the questions that failed)", ""] + [f"- {v} x {k}" for k, v in probs.most_common(15)]
    (OUT / f"{args.name}-templates.json").write_text(json.dumps({r["id"]: {"status": r["status"], "template": json.loads(r["tpl"].model_dump_json())}
                                                                   for r in rows.values() if r["tpl"] is not None}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    (OUT / f"{args.name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    js = {"stats": {"questions": n, "valid": len(valid), "variants": nv, "usd": round(usd, 3), "batch": batched, "outcomes": dict(tried)},
          "rows": [{"id": r["id"], "status": r["status"], "rounds": r["rounds"], "variants": len(r["variants"]), "problems": r["problems"][:4],
                    "params": len(r["tpl"].params) if r["tpl"] else 0} for r in rows.values()]}
    (OUT / f"{args.name}.json").write_text(json.dumps(js, indent=1) + "\n", encoding="utf-8")
    print("\n".join(md[:12]))
    print(f"Report: pilot-reports/{args.name}.md")


if __name__ == "__main__":
    main()
