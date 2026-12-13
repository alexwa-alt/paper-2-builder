"""Write and check alternative versions of one STRUCTURED question (see PLAN-alternative-structured.md).

For each question and kind ("numbers", "context" or "both"):
  1. ask the AI for n variants (one call), as drawable question + mark scheme;
  2. code checks (structured_verify.py): shape, marks, every calculation part re-run, did it really change;
  3. blind solve and mark: an AI answers each surviving variant WITHOUT its mark scheme (one call each, the original is the control),
     then one examiner call marks every sheet against its own scheme. A variant must score like the control: calculation parts in
     full, and no more than one mark below the control's total. Otherwise it fails;
  4. one equivalence audit call (same skills, same difficulty) adds notes for the teacher;
  5. failed variants are asked for once more, told why. Only variants that pass everything are returned as ok.
"""
import hashlib
import json
import random
import re

from . import structured_prompts as sp
from . import structured_schema as ss
from . import structured_verify as sv
from .generate import fixed

PROMPT_VERSION = 2
CALL_CAP = 18         # AI calls one kind of one question may use: a hard question stops here instead of looping through repairs
RETRY_CAP = 11        # a second attempt at writing variants is not started once this many calls are spent
SPARE = "not needed (enough variants already)"
GOOD_FIG = {"graph", "grid", "circuit", "scale"}
ELIGIBLE = ("A", "B", "K", "W", "M")     # A no figure; B figures code redraws; K the original picture is kept; W the picture is put into words


def prepare(record):
    """The `prep` dict of an enriched.json record (workflow 2c), or None if it can't be rewritten: only questions whose figures
    the code can redraw, at most one table, and every part with marks and a mark scheme entry."""
    from .structured_audit import classify
    if record.get("status") not in (None, "done") or not record.get("parts"):
        return None
    cls, _ = classify(record)
    how = None
    if cls == "C":
        from .pictures import fig_modes, mode
        how = mode(record)
        cls = {"keep": "K", "words": "W", "mixed": "M"}.get(how, "C")
    tables = [t.get("rows") for t in record.get("tables") or [] if t.get("rows")]
    if cls == "C" or len(tables) > 1:
        return None
    scheme = [{"label": s["label"], "marks": int(s.get("marks") or 0), "points": [str(x) for x in s.get("points") or []]}
              for s in record.get("mark_scheme") or []]
    parts = [{"label": p["label"], "marks": int(p.get("marks") or 0), "text": p["text"]} for p in record["parts"]]
    have = {s["label"] for s in scheme}
    if any(p["marks"] > 0 and p["label"] not in have for p in parts):
        return None
    return {"context": record.get("context", ""), "tables": tables,
            "figures": [f.get("description", "") for f in record.get("figures") or []], "parts": parts, "scheme": scheme,
            "class": cls, **({"mode": how} if how else {}), **({"fig_modes": fig_modes(record)} if how == "mixed" else {})}


def fingerprint(prep):
    raw = json.dumps({k: prep[k] for k in ("context", "tables", "figures", "parts", "scheme")}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12]


def _contents(rules, rest):
    return [fixed(rules), *rest]


def ask_variants(engine, kind, orig, n, subject, extra=""):
    rules = sp.rules(kind, subject, bool(orig.get("figures")), orig.get("mode", ""))
    old = (orig.get("tables") or [[]])[0]
    if len(old) > 9:
        extra = ((extra + "\n") if extra else "") + f"The original's Table 1 has {len(old) - 1} data rows: your Table 1 may have the same number (no more)."
    if orig.get("mode") == "mixed":
        extra = ((extra + "\n") if extra else "") + sp.mixed_note(orig)
    if orig.get("scope"):
        extra = ((extra + "\n") if extra else "") + sp.chain_note(orig)
    if kind in ("numbers", "both"):
        view = sv.scoped(orig)           # part by part: only the rewritten parts' numbers and answers must change
        nums = sv._numbers(view) + sv.verify.numbers_in(" ".join(sv.words_descs(orig)))
        extra = ((extra + "\n") if extra else "") + sp.change_these(nums) + "\n" + sp.change_answers(view, sv.verify.numbers_in)
        if orig.get("seeded", True) and not orig.get("scope"):
            for i in range(n):                    # code chooses new input values, a different set for every variant
                line = sp.suggest_values(nums, random.Random(f"{fingerprint(orig)}-{n}-{i}-{extra[:20]}"))
                if line:
                    extra += f"\nVariant {i + 1}: " + line
    return engine.ask(_contents(rules, [sp.generate_prompt(orig, n, extra)]), ss.SBatch)


def solve_one(engine, prep, subject, control=False):
    """Solve one sheet blind. A question whose original picture is kept is solved with that picture in view (the description alone left
    the solver short of what the picture shows)."""
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent.parent
    pics = [engine.upload(str(root / f["image"]), "image/png") for f in prep.get("pictures") or []]
    rest = [sp.solve_prompt(prep)] + ([*pics, "The image(s) above are the figure(s) of the question."] if pics else [])
    if control and prep.get("_src", {}).get("pages") and prep.get("figures"):
        # the original is solved once (then kept), so it gets the printed question pages and the highest effort: a control that
        # cannot read the pictures would make every variant look uncertain
        pages = [engine.upload(str(root / "site" / p["image"]), "image/png") for p in prep["_src"]["pages"][:3]]
        rest += [*pages, "The image(s) above are the question as printed, with its pictures: read values from them."]
    return engine.ask(_contents(sp.SOLVE_RULES.format(subject=subject), rest), ss.SolveSheet, **({"effort": "high"} if control else {}))


def mark_all(engine, items, subject):
    """items: [(prep, answers)] -> {n: {label: PartMark}}, problem text per sheet."""
    got = engine.ask(_contents(sp.MARK_RULES.format(subject=subject), [sp.mark_prompt(items)]), ss.MarkSheet)
    by = {}
    for m in got.marks:
        by.setdefault(m.n, {})[sv.lab(m.label)] = m
    return by, (got.problem or "").strip()


def _score(prep, marks, scope=None):
    """(total awarded, max, {label: (awarded, max)}) from a {label: PartMark} for one sheet. scope: only these parts count (part-by-part)."""
    per = {}
    keep = {sv.lab(x) for x in scope} if scope else None
    for p in prep["parts"]:
        if keep is not None and sv.lab(p["label"]) not in keep:
            continue
        m = marks.get(sv.lab(p["label"]))
        per[p["label"]] = (max(0, min(p["marks"], m.awarded)) if m else 0, p["marks"])
    return sum(a for a, _ in per.values()), sum(b for _, b in per.values()), per


def _record(kind, var, base):
    return {"kind": kind, "variant": var, "base": base, "prompt_v": PROMPT_VERSION, "setting": var.get("setting", ""),
            "problems": [], "notes": [], "solve": "", "score": None, "ok": False}


def make_variants(engine, kind, orig, n, subject="Physics", retry=True):
    """orig: a `prep` dict. Returns {"applicable", "reason", "variants": [record], "control": bool|None, "base", "calls"}.
    Never raises for a bad AI answer (those become failed records)."""
    orig.setdefault("subject", subject)          # the number checks depend on the subject (chemistry constants and formulas)
    base = fingerprint(orig)
    out = {"applicable": True, "reason": "", "variants": [], "control": None, "base": base, "calls": 0, "repaired": 0}
    good, extra = [], ""
    if orig.get("scope") and kind != "numbers":
        out.update(applicable=False, reason="part-by-part rewriting is for new numbers only")
        return out
    if kind in ("numbers", "both") and not sv._numbers(sv.scoped(orig)) and not sv._numbers({"context": " ".join(orig.get("figures") or []), "parts": [], "subject": orig.get("subject")}):
        out.update(applicable=False, reason="the original has no numbers to change")      # asked for new numbers: nothing to change, nothing to pay for
        return out
    if orig.get("mode") in ("keep", "mixed"):            # the original picture is printed unchanged: cut it out of the page first (once, then cached)
        from . import pictures
        try:
            ready = pictures.ensure(engine, orig)
        except Exception as e:  # noqa: BLE001 - a picture that cannot be cut out only makes this question not applicable
            orig["picture_problem"], ready = f"could not cut out the picture ({type(e).__name__})", False
        if not ready:
            out.update(applicable=False, reason=orig.get("picture_problem", "no picture"))
            return out
    for attempt in range(2 if retry else 1):
        want = n - len(good)
        if want <= 0 or (attempt and out["calls"] >= RETRY_CAP):
            break
        got = ask_variants(engine, kind, orig, want if attempt == 0 else want + 1, subject, extra)
        out["calls"] += 1
        if not got.applicable:
            out.update(applicable=False, reason=got.reason.strip()[:200])
            return out
        batch = []
        for v in got.variants[: want + 1]:
            rec = _record(kind, v.model_dump(), base)
            rec["problems"], rec["notes"], rec["variant"] = sv.check_variant(kind, orig, rec["variant"])
            if repairable(rec["problems"]) and out["calls"] < CALL_CAP:
                _repair_variant(engine, orig, rec, subject, out)
            if orig.get("scope"):
                rec["notes"].append("part by part: only " + ", ".join(orig["scope"]) + " rewritten; everything else is as in the original")
            if orig.get("mode") == "words":
                rec["notes"].append("the original's picture is left out and described in words")
            elif orig.get("mode") == "keep":
                rec["notes"].append("the original's picture is printed unchanged")
            elif orig.get("mode") == "mixed":
                rec["notes"].append(sp.mixed_summary(orig))
            if any(sp.question_text(sv.prep_of(rec["variant"]), False) == sp.question_text(sv.prep_of(g["variant"]), False)
                   for g in out["variants"]):
                rec["problems"].append("duplicate of another variant")
            out["variants"].append(rec)
            if not rec["problems"]:
                batch.append(rec)
        if batch:
            _blind(engine, orig, batch, out, subject)
            fixable = [r for r in batch if repairable(r["problems"])] if out["calls"] < CALL_CAP else []
            for r in fixable:                                      # the solver lost marks: one repair, then the solver looks again
                _repair_variant(engine, orig, r, subject, out, rounds=1)
            again = [r for r in fixable if not r["problems"]]
            if again:
                _blind(engine, orig, again, out, subject)
            passed = [r for r in batch if not r["problems"]]
            if passed:
                _audit(engine, orig, passed, subject, out)
                passed = [r for r in passed if not r["problems"]]
            for rec in passed:
                if len(good) >= n:
                    rec["problems"].append(SPARE)
                else:
                    rec["ok"] = True
                    good.append(rec)
        failed = [r for r in out["variants"] if r["problems"] and r["problems"] != [SPARE]]
        extra = ("Earlier attempts were rejected for these reasons, so avoid them: "
                 + "; ".join(sorted({p for r in failed for p in r["problems"]}))[:700]) if failed else ""
    out.pop("_ctrl", None)
    return out


NOT_REPAIRABLE = ("the original has no numbers", "duplicate of another variant")


def repairable(problems):
    """True if the problems of a variant can be put right by asking the AI to correct it (not: nothing to change, or a copy of another)."""
    return bool(problems) and problems != [SPARE] and not any(p.startswith(NOT_REPAIRABLE) for p in problems)


def _repair_variant(engine, orig, rec, subject, out, rounds=2):
    """Ask the AI to correct a variant that failed the code checks (or whose solve failed), shown the reasons, then check it again.
    Cheaper than writing a new variant, and it keeps what was already right. Up to `rounds` tries; the problems of the last try stay."""
    first = list(rec["problems"])
    for _ in range(rounds):
        problems = rec["problems"]
        extra = []
        if any("same as the original" in p or "numbers are still there" in p for p in problems):
            extra += [sp.change_these(sv._numbers(orig)), sp.change_answers(orig, sv.verify.numbers_in)]
        rules = sp.rules(rec["kind"], subject, bool(orig.get("figures")), orig.get("mode", "")) + sp.REPAIR
        note = "\n".join(x for x in [sp.mixed_note(orig) if orig.get("mode") == "mixed" else "", sp.chain_note(orig) if orig.get("scope") else ""] if x)
        hints = sv.data_hints(rec["variant"])
        if hints:
            extra.append("VALUES COMPUTED BY CODE (use these; do not work readings out by eye):\n- " + "\n- ".join(hints))
        try:
            got = engine.ask(_contents(rules, [sp.repair_prompt(orig, json.dumps(rec["variant"], ensure_ascii=False), problems,
                                                                "\n".join(x for x in [*extra, note] if x))]), ss.SFixed, effort=REPAIR_EFFORT)
        except Exception as e:                  # noqa: BLE001 - a failed repair leaves the variant as it was
            rec["notes"].append("check: repair failed: " + _clip(str(e), 80))
            return
        out["calls"] += 1
        if not got.applicable:
            return
        problems_now, notes, var = sv.check_variant(rec["kind"], orig, got.variant.model_dump())
        rec["variant"], rec["problems"] = var, problems_now
        rec["notes"] = [n for n in rec["notes"] if n not in notes] + notes
        if not problems_now:
            break
    if not rec["problems"]:
        out["repaired"] = out.get("repaired", 0) + 1
        rec["notes"].append("check: corrected after the checks found: " + _clip("; ".join(first), 160))


def _clip(text, n):
    """Cut at a word boundary and mark the cut, so a note never ends mid-sentence silently."""
    text = " ".join(str(text).split())
    if len(text) <= n:
        return text
    return text[:n].rsplit(" ", 1)[0].rstrip(",;: ") + "..."


def _about_sheet(problem, n):
    """The marking call returns one free-text problem for the whole batch. Keep it only when it
    names this sheet (and not another one, such as the original, which is sheet 1)."""
    if not problem or not problem.strip():
        return ""
    named = {int(x) for x in re.findall(r"[Ss]heets?\s*(\d+)", problem)}
    return problem.strip() if named == {n} else ""


def _control_answers(engine, orig, out, subject):
    """(answers, problem) of the blind solve of the ORIGINAL (the control). It depends only on the question, so it is solved once and
    kept in orig["_control"] (the live job saves it in the variant bank): the numbers, context and both kinds, and every repair
    round, share one solve instead of paying for it again."""
    fp = fingerprint(orig) + ("|" + ",".join(orig["scope"]) if orig.get("scope") else "")
    ctrl = orig.get("_control")
    if ctrl and ctrl.get("base") == fp:
        return ctrl["answers"], ctrl["problem"]
    a = solve_one(engine, orig, subject, control=True)
    out["calls"] += 1
    answers = [{"label": x.label, "answer": x.answer} for x in a.answers]
    orig["_control"] = {"base": fp, "answers": answers, "problem": a.problem.strip()}
    return answers, a.problem.strip()


def _blind(engine, orig, batch, out, subject):
    """Solve the original (control) and every variant blind, mark them all, and set rec['solve'] / problems."""
    sheets = [orig] + [sv.prep_of(r["variant"]) for r in batch]
    c_answers, c_problem = _control_answers(engine, orig, out, subject)
    answers, concerns = [c_answers], [c_problem]
    for s in sheets[1:]:
        a = solve_one(engine, s, subject)
        out["calls"] += 1
        answers.append([{"label": x.label, "answer": x.answer} for x in a.answers])
        concerns.append(a.problem.strip())
    marks, mark_problem = mark_all(engine, list(zip(sheets, answers)), subject)
    out["calls"] += 1
    scope = orig.get("scope")
    c_tot, c_max, c_per = _score(orig, marks.get(1, {}), scope)
    c_all = _score(orig, marks.get(1, {}))
    out["control"] = bool(c_max and c_tot >= c_max - 1 and not concerns[0])
    out["_ctrl"] = (c_tot, c_max)
    for i, rec in enumerate(batch, 2):
        prep = sheets[i - 1]
        # an opening text that changed may have broken a part that stays: then every part is scored, not just the rewritten ones
        wide = None if (scope and sv.context_changed(orig, rec["variant"])) else scope
        tot, mx, per = _score(prep, marks.get(i, {}), wide)
        rec["score"] = [tot, mx]
        concern = concerns[i - 1]
        if concern and not concerns[0]:
            rec["notes"].append(f"check: the solver raised a concern: {_clip(concern, 200)}")     # for the teacher, not a failure
        calc = {p["label"] for p in rec["variant"]["parts"] if (p.get("working") or "").strip() and (not wide or sv.lab(p["label"]) in {sv.lab(x) for x in wide})}
        short = [lab for lab in calc if per.get(lab, (0, 1))[0] < per[lab][1]]
        also = [lab for lab in short if lab in c_per and c_per[lab][0] < c_per[lab][1]]       # the solver lost marks on the ORIGINAL's part too
        if also:
            rec["notes"].append(f"check: the solver also lost marks on part {', '.join(also)} of the ORIGINAL, so this is not held against the variant: please check that part")
        short = [lab for lab in short if lab not in also]
        if short:
            why = "; ".join(f"{lab}: {_clip(marks.get(i, {}).get(lab.replace(' ', '')).reason, 110)}" for lab in short
                            if marks.get(i, {}).get(sv.lab(lab)) is not None and marks[i][sv.lab(lab)].reason.strip())
            rec["problems"].append(f"the blind solver lost marks on calculation part {', '.join(short)}" + (f" ({why})" if why else ""))
            rec["solve"] = "disagree"
        elif tot < (c_all[0] if (scope and wide is None) else c_tot) - 1 and out["control"]:
            rec["problems"].append(f"the blind solver scored {tot}/{mx}, well below the original's {c_all[0] if (scope and wide is None) else c_tot}/{c_all[1] if (scope and wide is None) else c_max}")
            rec["solve"] = "disagree"
        elif also:
            rec["solve"] = "uncertain"
        else:
            rec["solve"] = "concern" if concern and not concerns[0] else ("agree" if out["control"] else "uncertain")
        mine = _about_sheet(mark_problem, i)
        if mine and rec["solve"] == "agree":
            rec["notes"].append("check: examiner said: " + _clip(mine, 200))


MAX_REPAIRS = 2
REPAIR_EFFORT = "high"            # repairs and the final arbitration think harder than the first draft (the draft runs at the configured effort)


def _audit(engine, orig, recs, subject, out=None):
    """Equivalence audit. A variant whose mark scheme is wrong is not thrown away: only its scheme is rewritten
    (the question text stays), then the scheme is checked again, up to MAX_REPAIRS times; it fails only if the last check still finds a fault.
    (The trial showed a second repair, shown the second fault, rescues schemes that one repair left half-wrong.)"""
    faulty = _audit_once(engine, orig, recs, subject, out)
    for _ in range(MAX_REPAIRS):
        live = [(r, f) for r, f in faulty if not r["problems"]]
        if not live:
            break
        for rec, fault in live:
            _repair_scheme(engine, orig, rec, fault, subject, out)
        faulty = _audit_once(engine, orig, [r for r, _ in live if not r["problems"]], subject, out, quiet=True)
    for rec, fault in faulty:
        _arbitrate(engine, orig, rec, fault, subject, out)


def _arbitrate(engine, orig, rec, fault, subject, out=None):
    """The reviewer still finds a fault after the repairs. Reviewers often raise false alarms (the trials' fault texts often say 'correct, but ...'),
    so one final call at high effort recomputes the flagged values itself: not a real fault = the variant stands (and says so in its notes);
    a real one = the scheme is corrected, the code checks run again and the reviewer looks once more."""
    var = rec["variant"]
    try:
        got = engine.ask(_contents(sp.ARBITER_RULES.format(subject=subject), [sp.arbiter_prompt(sv.prep_of(var), fault, sv.data_hints(var))]),
                         ss.Arbitration, effort=REPAIR_EFFORT)
    except Exception as e:                      # noqa: BLE001 - without an answer the reviewer's report stands
        rec["problems"].append(f"the mark scheme is still wrong after {MAX_REPAIRS} repairs: " + _clip(fault, 160))
        rec["notes"].append("check: final check failed: " + _clip(str(e), 80))
        return
    _tick(out)
    if not got.real:
        rec["notes"].append("check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (" + _clip(got.reason, 140) + ")")
        return
    by = {f.label.replace(" ", ""): f for f in got.parts}
    for part in var["parts"]:
        f = by.get(part["label"].replace(" ", ""))
        if f and len(f.mark_points) == part["marks"]:
            part["mark_points"] = [m.strip() for m in f.mark_points]
            if f.working.strip() and (part.get("working") or "").strip():
                part["working"] = f.working.strip()
    problems, notes, rec["variant"] = sv.check_variant(rec["kind"], orig, var)
    if problems:
        rec["problems"] += problems
        return
    rec["notes"].append("check: the mark scheme was corrected in a final check (" + _clip(got.reason, 120) + ")")
    again = _audit_once(engine, orig, [rec], subject, out, quiet=True)
    for r, f in again:
        r["problems"].append(f"the mark scheme is still wrong after the final check: " + _clip(f, 160))


FAULT_WORDS = re.compile(r"wrong|incorrect|should be|should read|error|mistake|inconsisten|contradict|does not match|doesn't match|not equal|"
                         r"instead of|actually|too (high|low|large|small)|miscalculat", re.I)


def is_fault(text):
    """A scheme_fault note counts only if it names something wrong; a note that just says values are correct is ignored."""
    text = (text or "").strip()
    return bool(text) and bool(FAULT_WORDS.search(text))


def _tick(out):
    if out is not None:
        out["calls"] += 1


def _audit_once(engine, orig, recs, subject, out=None, quiet=False):
    """Adds notes to each rec; returns [(rec, fault text)] for variants whose mark scheme is wrong."""
    if not recs:
        return []
    got = engine.ask(_contents(sp.AUDIT_RULES.format(subject=subject),
                               [sp.audit_prompt(orig, [sv.prep_of(r["variant"]) for r in recs])]), ss.Audit)
    _tick(out)
    by = {v.n: v for v in got.verdicts}
    faulty = []
    for i, rec in enumerate(recs, 1):
        v = by.get(i)
        if v is None:
            continue
        if is_fault(v.scheme_fault):
            faulty.append((rec, v.scheme_fault.strip()))
        if quiet:
            continue
        if not v.same_skills:
            rec["notes"].append("check: skills or steps differ from the original" + (f" ({_clip(v.note, 140)})" if v.note.strip() else ""))
        elif v.difficulty.strip().lower() in ("easier", "harder"):
            rec["notes"].append(f"check: judged {v.difficulty.strip().lower()} than the original" + (f" ({_clip(v.note, 140)})" if v.note.strip() else ""))
        elif v.note.strip():
            rec["notes"].append(f"check: {_clip(v.note, 200)}")
    return faulty


def _repair_scheme(engine, orig, rec, fault, subject, out=None):
    """Rewrite only the wrong mark points of one variant, keeping the question as it is."""
    var = rec["variant"]
    try:
        fix = engine.ask(_contents(sp.FIX_RULES.format(subject=subject), [sp.fix_prompt(sv.prep_of(var), fault, sv.data_hints(var))]), ss.SchemeFix,
                         effort=REPAIR_EFFORT)
    except Exception as e:                      # a failed repair just leaves the fault in place; the second audit will reject it
        rec["notes"].append("check: mark scheme repair failed: " + _clip(str(e), 80))
        return
    _tick(out)
    by = {f.label.replace(" ", ""): f for f in fix.parts}
    for part in var["parts"]:
        f = by.get(part["label"].replace(" ", ""))
        if f and len(f.mark_points) == part["marks"]:
            part["mark_points"] = [m.strip() for m in f.mark_points]
            if f.working.strip() and (part.get("working") or "").strip():
                part["working"] = f.working.strip()
    problems, notes, rec["variant"] = sv.check_variant(rec["kind"], orig, var)
    rec["problems"] += problems
    rec["notes"].append("check: the mark scheme was corrected after review (" + _clip(fault, 120) + ")")


# ---------------------------------------------------------------- drawing
def render(var, dpi=200):
    """Question pages and mark scheme pages for a variant: {"pages": [(png, w_mm, h_mm)], "ms": [...]} (needs pymupdf)."""
    import render as grender            # scripts/generator/render.py
    var = sv.unicodeize_all(var)
    q = {"context": var["context"], "table": var.get("table") or [], "figures": var.get("figures") or [], "parts": var["parts"]}
    return {"pages": grender.structured_pages(q, dpi), "ms": grender.mark_scheme_pages(q, dpi)}
