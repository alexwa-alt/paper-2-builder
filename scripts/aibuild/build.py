"""Build or check a paper: choose (AI) -> check (code) -> review (AI + a free scan) -> swap (code) -> review again.

build(): from a shortlist the conventional builder made, choose and order the final paper. If the AI's choice breaks a rule
         twice, give up and say so (`fallback`): the website then keeps the conventional paper it already built.
check(): review a paper someone already built by hand; nothing is changed, concerns are reported.

The AI only ever picks ids from the shortlist, and every swap is made by code from the unused shortlist questions, so the
marks, count and section limits cannot be broken by the AI. The same goes for the clash list (clashes.py): a pair a teacher
confirmed as clashing is kept out of one paper by code, and a pair they dismissed is not reported again.
"""
from aibuild import choose, clashes
from aibuild.check import check_paper, check_parts, common_tokens, leak_candidates, overlap_hints


def resolve_id(i, valid, bank=None):
    """The id the builder uses for one the AI wrote. In a MIXED paper ids carry their bank ("physics-p4/p4-12") and the AI often
    writes only the short form ("p4-12"), especially when the bank's name repeats the id's prefix. Complete it from the bank being
    chosen for, or from the one question that has that short form; otherwise return it unchanged (and so unknown)."""
    i = str(i).strip()
    if i in valid:
        return i
    if bank and f"{bank}/{i}" in valid:
        return f"{bank}/{i}"
    found = [v for v in valid if v.endswith("/" + i)]
    return found[0] if len(found) == 1 else i


def _concern_dicts(concerns, valid):
    """Concerns with every id known, as plain dicts."""
    out = []
    for c in concerns:
        ids = [resolve_id(i, valid) for i in c.ids]
        ids = [i for i in ids if i in valid]
        replace = resolve_id(c.replace, valid) if c.replace else ""
        if ids:
            out.append({"ids": ids, "kind": c.kind, "explanation": c.explanation.strip(),
                        "replace": replace if replace in valid else ""})
    return out


def find_replacement(out_id, order, pool, shortlist, target, quotas, banned, common, checker=None):
    """An unused shortlist question to put where out_id is: same section, the paper's rules still met, no new answer
    reappearing in another question. Closest in difficulty and marks first. None if there is none.
    checker(trial order) -> problems; by default the single-paper rules (a mixed paper passes its own)."""
    checker = checker or (lambda trial: check_paper(trial, pool, shortlist, target, quotas))
    spot = order.index(out_id)
    gone = pool[out_id]
    options = sorted((i for i in shortlist if i in pool and i not in order and i not in banned
                      and pool[i]["section"] == gone["section"]),
                     key=lambda i: (abs((pool[i]["difficulty"] or 2) - (gone["difficulty"] or 2)),
                                    abs(pool[i]["marks"] - gone["marks"]), i))
    fallback = None
    for cand in options:
        trial = order[:spot] + [cand] + order[spot + 1:]
        if checker(trial):
            continue
        if not any(cand in (h["from"], h["to"]) for h in leak_candidates(trial, pool, common)):
            return cand
        fallback = fallback or cand
    return fallback


def review_paper(engine, order, pool, common, recs=None):
    """(concerns, leaks). recs: the clash list's records for this pool (clashes.active). Pairs teachers dismissed are told
    to the AI and dropped from its answer."""
    recs = recs or {}
    items = [pool[i] for i in order]
    leaks, overlaps = leak_candidates(order, pool, common), overlap_hints(order, pool)
    fine = [(r["pids"][0], r["pids"][1], "") for r in in_paper(recs, order, "dismissed")]
    review = engine.ask(choose.review_prompt(items, leaks, overlaps, fine), choose.Review, light=True)
    return clashes.drop_dismissed(_concern_dicts(review.concerns, set(order)), recs), leaks


def in_paper(recs, order, status):
    return clashes.in_paper(recs, order, status)


def _avoid(recs, ids, earlier=()):
    """[(id, id, why)] confirmed clashes among `ids` (the questions on offer) and `earlier` (already chosen for earlier parts):
    pairs with at least one question on offer."""
    offer, before = set(ids), set(earlier)
    return [(r["pids"][0], r["pids"][1], r.get("explanation", "")) for r in clashes.with_status(recs, "confirmed")
            if all(p in offer | before for p in r["pids"]) and any(p in offer for p in r["pids"])]


def _data_notes(order, pool):
    """What a teacher should know about the data behind the paper's questions."""
    notes = []
    thin = [i for i in order if pool[i]["quality"] == "summary"]
    if thin:
        notes.append(f"{len(thin)} question(s) ({', '.join(thin)}) are known only from a short summary, so the AI could not "
                     "check their exact wording.")
    for i in order:
        if pool[i]["warnings"]:
            notes.append(f"{i}: the text copy had warnings ({'; '.join(pool[i]['warnings'])}).")
    return notes


def choose_parts(engine, pool, parts, note, recs=None):
    """Choose a mixed paper one part (one paper) at a time, each part told what the earlier parts already contain.
    Returns (order, reasons, unfixed, problems); problems is non-empty when a part broke its rules twice."""
    recs = recs or {}
    order, reasons, unfixed = [], {}, []
    for n, part in enumerate(parts, 1):
        short = [i for i in part["shortlist"] if i in pool]
        items = [pool[i] for i in short]
        if not items:
            return order, reasons, unfixed, [f"{part['bank']}: none of the shortlisted questions could be read"]
        earlier = [pool[i] for i in order]
        prompt = choose.select_prompt(items, part["target"], part.get("quotas"), note, part=(n, len(parts), part["bank"]),
                                      earlier=earlier, avoid=_avoid(recs, short, order))
        chosen = engine.ask(prompt, choose.Selection)
        mine = [resolve_id(i, pool, part["bank"]) for i in chosen.order]
        problems = check_paper(mine, pool, short, part["target"], part.get("quotas")) + clashes.problems(order + mine, recs)
        if problems:
            again = prompt + ["Your previous choice broke these rules, so choose again and meet every rule:\n"
                              + "\n".join(f"- {p}" for p in problems)]
            chosen = engine.ask(again, choose.Selection, light=True)
            mine = [resolve_id(i, pool, part["bank"]) for i in chosen.order]
            problems = check_paper(mine, pool, short, part["target"], part.get("quotas")) + clashes.problems(order + mine, recs)
        if problems:
            return order, reasons, unfixed, [f"{part['bank']}: {p}" for p in problems]
        order += mine
        reasons.update({resolve_id(r.id, pool, part["bank"]): r.reason for r in chosen.reasons if resolve_id(r.id, pool, part["bank"]) in mine})
        unfixed += list(chosen.unfixed)
    return order, reasons, unfixed, []


def build(engine, pool, shortlist, target, quotas=None, note="", max_rounds=2, usage_fn=None, mode="build", order=None,
          parts=None, clash_book=None):
    """Returns the result dict that is saved for the website (see run.py). mode 'check' reviews `order` unchanged.
    parts: for a MIXED paper, [{"bank", "shortlist", "target", "quotas"}] in paper order over a pool made by
    fulltext.load_mixed_pool; then shortlist, target and quotas are ignored.
    clash_book: the clash list (clashes.py), or None. The result's "found_concerns" holds every give-away and overlap any
    review round reported, including ones a swap fixed, for run.py to add to the list."""
    result = {"mode": mode, "fallback": False, "why": [], "order": [], "reasons": {}, "concerns": [], "unfixed": [],
              "swaps": [], "rounds": 0, "data_notes": [], "found_concerns": []}
    common = common_tokens(pool)
    recs = clashes.active(clash_book, pool)
    found = result["found_concerns"]

    if mode == "check":
        order = [i for i in (order or [])]
        unknown = [i for i in order if i not in pool]
        if unknown:
            result["unfixed"].append(f"Could not read {len(unknown)} question(s) of this paper ({', '.join(unknown)}): "
                                     "they are not in the builder's data, so they were not checked.")
            order = [i for i in order if i in pool]
        if len(order) >= 2:
            ai, _ = review_paper(engine, order, pool, common, recs)
            found += ai
            result["concerns"] = ai + clashes.known_concerns(order, recs, ai)
            result["rounds"] = 1
        result["order"] = order
        result["data_notes"] = _data_notes(order, pool)
        result["usage"] = usage_fn() if usage_fn else {}
        return result

    if parts:
        shortlist = [i for p in parts for i in p["shortlist"] if i in pool]
        order, reasons, unfixed, problems = choose_parts(engine, pool, parts, note, recs)
        checker = lambda trial: check_parts(trial, pool, parts) + clashes.problems(trial, recs)    # noqa: E731
        if problems:
            result.update(fallback=True, why=problems, usage=usage_fn() if usage_fn else {})
            return result
    else:
        shortlist = [i for i in shortlist if i in pool]
        checker = lambda trial: check_paper(trial, pool, shortlist, target, quotas) + clashes.problems(trial, recs)    # noqa: E731
        items = [pool[i] for i in shortlist]
        if not items:
            result.update(fallback=True, why=["none of the shortlisted questions could be read"])
            return result

        prompt = choose.select_prompt(items, target, quotas, note, avoid=_avoid(recs, shortlist))
        chosen = engine.ask(prompt, choose.Selection)
        order = list(chosen.order)
        problems = check_paper(order, pool, shortlist, target, quotas) + clashes.problems(order, recs)
        if problems:       # one repair attempt, with the problems spelled out
            again = prompt + ["Your previous choice broke these rules, so choose again and meet every rule:\n"
                              + "\n".join(f"- {p}" for p in problems)]
            chosen = engine.ask(again, choose.Selection, light=True)
            order = list(chosen.order)
            problems = check_paper(order, pool, shortlist, target, quotas) + clashes.problems(order, recs)
        if problems:
            result.update(fallback=True, why=problems, usage=usage_fn() if usage_fn else {})
            return result

        reasons = {r.id: r.reason for r in chosen.reasons if r.id in order}
        unfixed = list(chosen.unfixed)
    banned = set()
    concerns = []
    for round_no in range(1, max_rounds + 1):
        concerns, _ = review_paper(engine, order, pool, common, recs)
        found += concerns
        result["rounds"] = round_no
        todo = [c for c in concerns if c["kind"] in ("giveaway", "overlap") and c["replace"] in order]
        if not todo or round_no == max_rounds:
            break
        swapped = set()
        for c in todo:
            out = c["replace"]
            if out in swapped:
                continue
            banned.add(out)
            new = find_replacement(out, order, pool, shortlist, target, quotas, banned, common, checker)
            if new is None:
                unfixed.append(f"Could not replace {out}: no unused question in its section fits the paper's rules.")
                continue
            order[order.index(out)] = new
            swapped.add(out)
            reasons.pop(out, None)
            reasons[new] = f"Swapped in for {out}: {c['explanation']}"
            result["swaps"].append({"out": out, "in": new, "why": c["explanation"]})
    result.update(order=order, reasons={i: reasons.get(i, "") for i in order}, concerns=concerns, unfixed=unfixed,
                  data_notes=_data_notes(order, pool), usage=usage_fn() if usage_fn else {})
    return result
