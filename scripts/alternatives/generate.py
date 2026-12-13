"""Write and check alternative versions of one multiple-choice question.

For each question and kind ("numbers" or "context"):
  1. ask the AI for n variants (one call);
  2. code checks (verify.py): structure, the arithmetic of the AI's expression, whether the question really changed;
  3. a second, independent AI call solves the surviving variants WITHOUT seeing the intended answers (the original question is
     included as a control: if the solver gets that wrong, the check is unreliable for this question and variants only
     get "uncertain" instead of "agree");
  4. variants that fail are dropped and, once, the AI is asked again for the shortfall, told why the first ones failed.
Only variants that pass everything are returned as ok; the rest are kept (ok = False, with reasons) for the report.
"""
import hashlib

from . import prompts, schema, verify

SPARE = "not needed (enough variants already)"
REPAIR_EFFORT = "high"
PROMPT_VERSION = 1           # bump when prompts.py changes meaning: cached variants of an older version are marked "older"


def fixed(text):
    """Mark the rules as the part of the prompt that is identical in every call (the Claude wrapper caches it)."""
    try:
        from claude import Fixed       # scripts/generator/claude.py, on sys.path when run by the workflow
        return Fixed(text)
    except ImportError:
        return text


def fingerprint(stem, options, answer):
    """A short id of a question's content: a changed question gets a new fingerprint, so cached variants of it are not reused."""
    raw = "\x1f".join([str(stem).strip(), *[str(o).strip() for o in options], str(answer)])
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12]


def _contents(rules, rest):
    return [fixed(rules), *rest]


def ask_variants(engine, kind, orig, n, extra="", subject="Physics"):
    rules = prompts.numbers_rules(subject) if kind == "numbers" else prompts.context_rules(subject)
    sch = schema.NumberBatch if kind == "numbers" else schema.ContextBatch
    _, body = prompts.generate_prompt(rules, orig["stem"], orig["options"], orig["answer"], n, extra)
    return engine.ask(_contents(rules, [body]), sch)


def solve(engine, items, subject="Physics"):
    """Blind-solve [(stem, options)]: a list of schema.Solved in the same order (missing ones are None)."""
    rules, body = prompts.solve_prompt(items, subject)
    got = engine.ask(_contents(rules, [body]), schema.SolveBatch, light=False)
    by = {a.n: a for a in got.answers}
    return [by.get(i) for i in range(1, len(items) + 1)]


NOT_REPAIRABLE = ("duplicate of another variant",)


def _has_inputs(orig, subject):
    """False when the question's numbers are all inside formulas or are data-book values: nothing to change, nothing to pay for."""
    from . import structured_verify as sv
    return bool(sv._numbers({"context": str(orig["stem"]), "parts": [], "subject": subject}))


def _repair(engine, orig, rec, subject):
    """One repair call at high effort for a numeric variant that failed a code check, then the checks again. The problems of the last try stay."""
    import json
    var = {k: rec[k] for k in ("stem", "options", "answer", "quantities", "expression")}
    try:
        rules, body = prompts.repair_prompt(subject, orig["stem"], orig["options"], orig["answer"],
                                            json.dumps(var, ensure_ascii=False), rec["problems"])
        got = engine.ask(_contents(rules, [body]), schema.NumberFixed, effort=REPAIR_EFFORT)
    except Exception:  # noqa: BLE001 - a failed repair leaves the variant as it was
        return False
    if not got.applicable:
        return True
    d = got.variant.model_dump()
    problems, notes = verify.check_numbers(orig, d, subject=subject)
    first = list(rec["problems"])
    rec.update(stem=d["stem"].strip(), options=[o.strip() for o in d["options"]], answer=d["answer"], quantities=d["quantities"],
               expression=d["expression"], problems=problems, notes=list(rec["notes"]) + notes)
    if not problems:
        rec["notes"].append("check: corrected after the checks found: " + "; ".join(first)[:160])
    return True


def _record(kind, v, base):
    d = v.model_dump()
    return {"kind": kind, "stem": d["stem"].strip(), "options": [o.strip() for o in d["options"]], "answer": d["answer"],
            "setting": d.get("setting", ""), "quantities": d.get("quantities", []), "expression": d.get("expression", ""),
            "base": base, "prompt_v": PROMPT_VERSION, "problems": [], "notes": [], "solve": "", "ok": False}


def make_variants(engine, kind, orig, n, retry=True, subject="Physics"):
    """orig: {stem, options, answer}. Returns {"applicable", "reason", "variants": [record...], "control": bool|None} where
    records have ok True only if every check passed. Never raises for a bad AI answer (those become failed records)."""
    base = fingerprint(orig["stem"], orig["options"], orig["answer"])
    out = {"applicable": True, "reason": "", "variants": [], "control": None, "base": base}
    check = (lambda o, v: verify.check_numbers(o, v, subject=subject)) if kind == "numbers" else verify.check_context
    if kind == "numbers" and subject != "Physics" and not _has_inputs(orig, subject):
        out.update(applicable=False, reason="the question has no input numbers to change (its numbers are inside formulas or are data-book values)")
        return out
    asked, extra, good = 0, "", []
    for attempt in range(2 if retry else 1):
        want = n - len(good)
        if want <= 0:
            break
        got = ask_variants(engine, kind, orig, want if attempt == 0 else want + 1, extra, subject)
        asked += 1
        if not got.applicable:
            out.update(applicable=False, reason=got.reason.strip()[:200])
            return out
        batch = []
        for v in got.variants[: want + 1]:
            rec = _record(kind, v, base)
            rec["problems"], rec["notes"] = check(orig, v.model_dump())
            if kind == "numbers" and rec["problems"] and not any(p.startswith(NOT_REPAIRABLE) for p in rec["problems"]):
                _repair(engine, orig, rec, subject)
            if any(rec["stem"] == g["stem"] or (kind == "numbers" and rec["options"] == g["options"]) for g in out["variants"]):
                rec["problems"].append("duplicate of another variant")
            out["variants"].append(rec)
            if not rec["problems"]:
                batch.append(rec)
        if batch:
            items = [(orig["stem"], orig["options"])] + [(r["stem"], r["options"]) for r in batch]
            solved = solve(engine, items, subject)
            ctrl = solved[0]
            out["control"] = bool(ctrl and ctrl.answer == orig["answer"] and not ctrl.problem.strip())
            for rec, s in zip(batch, solved[1:]):
                if s is not None and s.unrealistic.strip() and not (ctrl and ctrl.unrealistic.strip()):
                    rec["notes"].append(f"check: {s.unrealistic.strip()[:120]}")      # for the teacher, not a failure
                if s is None:
                    rec["problems"].append("the solver gave no answer")
                elif s.problem.strip():
                    rec["problems"].append(f"solver: {s.problem.strip()[:160]}")
                    rec["solve"] = "problem"
                elif s.answer != rec["answer"]:
                    rec["problems"].append(f"the solver chose {s.answer}, not {rec['answer']}")
                    rec["solve"] = "disagree"
                else:
                    rec["solve"] = "agree" if out["control"] else "uncertain"
                if not rec["problems"] and len(good) >= n:
                    rec["problems"].append(SPARE)               # passed, but more than were asked for
                elif not rec["problems"]:
                    rec["ok"] = True
                    good.append(rec)
        failed = [r for r in out["variants"] if r["problems"] and r["problems"] != [SPARE]]
        extra = ("Earlier attempts were rejected for these reasons, so avoid them: "
                 + "; ".join(sorted({p for r in failed for p in r["problems"]}))[:600]) if failed else ""
        if not retry:
            break
    out["calls"] = asked
    return out
