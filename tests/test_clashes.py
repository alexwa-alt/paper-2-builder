"""scripts/aibuild/clashes.py: the remembered list of clashing pairs, and how builds, checks and decisions use it."""
import datetime

import pytest

import store
import vault
from aibuild import build, choose, clashes, fulltext, run
from conftest import FakeEngine

KEY = vault.key_from_lock(vault.new_lock("a long staff password"), "a long staff password")
AB = {"model": "m", "max_calls": 8, "max_per_day": 30, "max_shortlist": 50, "allow_reserved": True,
      "prices": [{"input": 0, "output": 0}]}


def item(qid, bank="physics-p2", text=None, **kw):
    base = {"id": qid, "bank": bank, "source": "past", "kind": "mcq", "section": "1.1", "chapter": 1, "marks": 1,
            "difficulty": 2, "type": "conceptual", "subpoints": ["1.1.1"], "answer": "A", "scheme": "", "quality": "full",
            "warnings": [], "text": text or f"Question {qid}?\nA a\nB b\nC c\nD d"}
    base.update(kw)
    return base


def pool_of(*ids, **kw):
    return {i: item(i, **kw) for i in ids}


def found(a, b, kind="overlap", why="same idea", pool=None):
    pool = pool or pool_of(a, b)
    return clashes.found_records([{"ids": [a, b], "kind": kind, "explanation": why, "replace": ""}], pool)


@pytest.fixture
def staff(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "STAFF", tmp_path / "data" / "staff")
    return tmp_path


# ---------------------------------------------------------------- the list itself
def test_a_pair_is_one_record_whichever_way_round_and_ids_are_canonical():
    assert clashes.pair_key("overlap", "b/q2", "b/q1") == clashes.pair_key("overlap", "b/q1", "b/q2") == "overlap|b/q1|b/q2"
    pool = {"q1": item("q1"), "physics-p4/q2": item("physics-p4/q2", bank="physics-p4")}
    assert clashes.canon_map(pool) == {"physics-p2/q1": "q1", "physics-p4/q2": "physics-p4/q2"}


def test_found_records_keep_only_pairs_once_and_not_flow_problems():
    pool = pool_of("q1", "q2", "q3")
    concerns = [{"ids": ["q1", "q2"], "kind": "overlap", "explanation": "a"},
                {"ids": ["q2", "q1"], "kind": "overlap", "explanation": "again"},       # same pair, other way round
                {"ids": ["q1", "q3"], "kind": "flow", "explanation": "order"},            # about order, not a pair
                {"ids": ["q3"], "kind": "giveaway", "explanation": "one question"},
                {"ids": ["q1", "q9"], "kind": "overlap", "explanation": "unknown id"}]
    out = clashes.found_records(concerns, pool)
    assert [(f["ids"], f["kind"]) for f in out] == [(["physics-p2/q1", "physics-p2/q2"], "overlap")]
    assert set(out[0]["hashes"]) == {"physics-p2/q1", "physics-p2/q2"}


def test_record_counts_runs_and_the_ai_confirms_only_after_several():
    book = clashes.empty()
    f = found("q1", "q2")
    assert clashes.record(book, f, confirm_after=3, now="2026-12-01") == 1
    rec = next(iter(book["pairs"].values()))
    assert rec["status"] == "suggested" and rec["seen"] == 1 and rec["source"] == "ai"
    assert clashes.record(book, f, confirm_after=3, now="2026-12-02") == 0
    assert rec["status"] == "suggested" and rec["seen"] == 2 and rec["last_seen"] == "2026-12-02"
    clashes.record(book, f, confirm_after=3)
    assert rec["status"] == "confirmed"
    solo = clashes.empty()
    for _ in range(5):
        clashes.record(solo, f, confirm_after=0)
    assert next(iter(solo["pairs"].values()))["status"] == "suggested"      # 0 = the AI never confirms alone


def test_a_teacher_decision_beats_the_ai_and_can_be_forgotten():
    book = clashes.empty()
    f = found("q1", "q2")
    clashes.record(book, f, now="2026-12-01")
    ids = ["physics-p2/q1", "physics-p2/q2"]
    out = clashes.decide(book, [{"ids": ids, "kind": "overlap", "status": "dismissed"}], now="2026-12-03")
    rec = next(iter(book["pairs"].values()))
    assert out == {"applied": 1, "skipped": []} and rec["status"] == "dismissed" and rec["decided"] == "2026-12-03"
    for _ in range(5):                                    # the AI reporting it again does not undo the teacher
        clashes.record(book, f, confirm_after=2)
    assert rec["status"] == "dismissed"
    clashes.decide(book, [{"ids": ids[::-1], "kind": "overlap", "status": "forget"}])
    assert book["pairs"] == {}


def test_a_teacher_can_add_a_clash_the_ai_never_found_and_bad_decisions_are_skipped():
    book = clashes.empty()
    pool = pool_of("q1", "q2")
    out = clashes.decide(book, [
        {"ids": ["physics-p2/q1", "physics-p2/q2"], "kind": "giveaway", "status": "confirmed", "explanation": "q2 states q1"},
        {"ids": ["physics-p2/q1", "physics-p2/q1"], "kind": "giveaway", "status": "confirmed"},     # the same question twice
        {"ids": ["q1", "q2"], "kind": "giveaway", "status": "confirmed"},                           # not canonical
        {"ids": ["physics-p2/q1", "physics-p2/q2"], "kind": "flow", "status": "confirmed"},         # not a pair kind
        {"ids": ["physics-p2/q1", "physics-p2/q2"], "kind": "overlap", "status": "delete"},         # unknown status
        {"ids": "nope", "kind": "overlap", "status": "confirmed"}],
        hashes_for=lambda ids: {i: clashes.fingerprint(pool[i.split("/")[1]]) for i in ids})
    assert out["applied"] == 1 and len(out["skipped"]) == 5
    rec = book["pairs"]["giveaway|physics-p2/q1|physics-p2/q2"]
    assert rec["source"] == "teacher" and rec["status"] == "confirmed" and len(rec["hashes"]) == 2


def test_the_list_is_capped_and_drops_old_suggestions_before_decisions():
    book = clashes.empty()
    for n, day in enumerate(["2026-01-01", "2026-02-01", "2026-03-01"]):
        clashes.record(book, found(f"a{n}", f"b{n}"), now=day, max_pairs=10)
    clashes.decide(book, [{"ids": ["physics-p2/a0", "physics-p2/b0"], "kind": "overlap", "status": "confirmed"}])
    clashes.trim(book, 2)
    assert sorted(r["ids"][0] for r in book["pairs"].values()) == ["physics-p2/a0", "physics-p2/a2"]


# ---------------------------------------------------------------- reading it for one paper
def test_active_ignores_pairs_outside_the_pool_and_pairs_whose_questions_were_edited():
    pool = pool_of("q1", "q2", "q3")
    book = clashes.empty()
    clashes.record(book, found("q1", "q2", pool=pool))
    clashes.record(book, found("q1", "q3", pool=pool))
    assert len(clashes.active(book, pool)) == 2
    assert len(clashes.active(book, {k: v for k, v in pool.items() if k != "q3"})) == 1          # q3 is not on offer
    edited = dict(pool, q2=item("q2", text="A completely different question?\nA a\nB b\nC c\nD d"))
    keys = list(clashes.active(book, edited))
    assert keys == ["overlap|physics-p2/q1|physics-p2/q3"]                                         # q1-q2 is stale


def test_a_stale_record_starts_again_as_a_suggestion_when_the_ai_reports_it_again():
    book = clashes.empty()
    old = pool_of("q1", "q2")
    clashes.record(book, found("q1", "q2", pool=old))
    clashes.decide(book, [{"ids": ["physics-p2/q1", "physics-p2/q2"], "kind": "overlap", "status": "confirmed"}])
    new = dict(old, q2=item("q2", text="Rewritten?\nA a\nB b\nC c\nD d"))
    clashes.record(book, found("q1", "q2", pool=new))
    rec = next(iter(book["pairs"].values()))
    assert rec["status"] == "suggested" and rec["seen"] == 1 and len(clashes.active(book, new)) == 1


def test_problems_partners_and_dropped_dismissals():
    pool = pool_of("q1", "q2", "q3")
    book = clashes.empty()
    for pair, status in ((("q1", "q2"), "confirmed"), (("q2", "q3"), "dismissed")):
        clashes.record(book, found(*pair, pool=pool))
        clashes.decide(book, [{"ids": [f"physics-p2/{x}" for x in pair], "kind": "overlap", "status": status}])
    recs = clashes.active(book, pool)
    assert clashes.problems(["q1", "q3"], recs) == [] and len(clashes.problems(["q3", "q2", "q1"], recs)) == 1
    assert clashes.partners(recs, "q1") == {"q2"} and clashes.partners(recs, "q3") == set()
    concerns = [{"ids": ["q3", "q2"], "kind": "overlap"}, {"ids": ["q3", "q2"], "kind": "giveaway"}, {"ids": ["q1"], "kind": "flow"}]
    assert clashes.drop_dismissed(concerns, recs) == concerns[1:]            # only the dismissed KIND of clash is dropped


def test_annotate_tells_the_website_what_to_send():
    pool = pool_of("q1", "q2", "q3")
    book = clashes.empty()
    clashes.record(book, found("q1", "q2", pool=pool))
    out = clashes.annotate([{"ids": ["q2", "q1"], "kind": "overlap"}, {"ids": ["q1", "q3"], "kind": "giveaway"},
                            {"ids": ["q1"], "kind": "flow"}], pool, book)
    assert out[0]["cids"] == ["physics-p2/q2", "physics-p2/q1"] and out[0]["status"] == "suggested"
    assert out[0]["key"] == "overlap|physics-p2/q1|physics-p2/q2"
    assert out[1]["status"] == "" and "cids" in out[1] and "cids" not in out[2]


# ---------------------------------------------------------------- builds and checks use it
def confirmed(book, a, b, kind="overlap", why="same idea"):
    clashes.decide(book, [{"ids": [f"physics-p2/{a}", f"physics-p2/{b}"], "kind": kind, "status": "confirmed", "explanation": why}])


def selection(order):
    return {"order": order, "reasons": [{"id": i, "reason": "r"} for i in order], "concerns": [], "unfixed": []}


def test_the_choosing_prompt_lists_confirmed_clashes_and_a_choice_with_both_is_refused():
    pool = pool_of("q1", "q2", "q3", "q4")
    book = clashes.empty()
    confirmed(book, "q1", "q2", why="both ask for F = ma")
    engine = FakeEngine([selection(["q1", "q2"]), selection(["q1", "q3"]), {"concerns": []}])
    result = build.build(engine, pool, list(pool), {"count": 2}, clash_book=book)
    assert result["order"] == ["q1", "q3"] and not result["fallback"]
    first = engine.sent[0]["contents"]
    assert any("KNOWN CLASHES" in str(c) and "[q1] and [q2]: both ask for F = ma" in str(c) for c in first)
    assert any("confirmed overlap clash" in str(c) for c in engine.sent[1]["contents"])      # the repair says why


def test_two_choices_with_the_clash_keep_the_conventional_paper():
    pool = pool_of("q1", "q2", "q3")
    book = clashes.empty()
    confirmed(book, "q1", "q2")
    engine = FakeEngine([selection(["q1", "q2"]), selection(["q2", "q1"])])
    result = build.build(engine, pool, list(pool), {"count": 2}, clash_book=book)
    assert result["fallback"] and "confirmed overlap clash" in result["why"][0]


def test_a_swap_can_never_bring_a_confirmed_pair_together():
    pool = pool_of("q1", "q2", "q3", "q4")
    book = clashes.empty()
    confirmed(book, "q1", "q4")                                       # q4 would be the nearest replacement for q2
    engine = FakeEngine([selection(["q1", "q2"]),
                         {"concerns": [{"ids": ["q1", "q2"], "kind": "overlap", "explanation": "same", "replace": "q2"}]},
                         {"concerns": []}])
    result = build.build(engine, pool, list(pool), {"count": 2}, clash_book=book)
    assert result["order"] == ["q1", "q3"] and result["swaps"][0]["in"] == "q3"


def test_a_dismissed_pair_is_told_to_the_reviewer_and_dropped_from_its_answer():
    pool = pool_of("q1", "q2")
    book = clashes.empty()
    clashes.record(book, found("q1", "q2", pool=pool))
    clashes.decide(book, [{"ids": ["physics-p2/q1", "physics-p2/q2"], "kind": "overlap", "status": "dismissed"}])
    engine = FakeEngine([{"concerns": [{"ids": ["q1", "q2"], "kind": "overlap", "explanation": "same", "replace": "q2"},
                                       {"ids": ["q1", "q2"], "kind": "giveaway", "explanation": "q2 states q1", "replace": "q2"}]}])
    result = build.build(engine, pool, [], {}, mode="check", order=["q1", "q2"], clash_book=book)
    assert [c["kind"] for c in result["concerns"]] == ["giveaway"]
    assert any("ALREADY" in str(c).upper() or "judged these pairs" in str(c) or "judged" in str(c) for c in engine.sent[0]["contents"])
    assert "[q1] and [q2]" in str(engine.sent[0]["contents"])


def test_a_check_reports_confirmed_clashes_for_free_without_repeating_the_ais_own():
    pool = pool_of("q1", "q2", "q3")
    book = clashes.empty()
    confirmed(book, "q1", "q2", why="same idea")
    confirmed(book, "q2", "q3", kind="giveaway", why="q3 states q2's answer")
    ai = {"concerns": [{"ids": ["q2", "q3"], "kind": "giveaway", "explanation": "q3 gives away q2", "replace": "q3"}]}
    result = build.build(FakeEngine([ai]), pool, [], {}, mode="check", order=["q1", "q2", "q3"], clash_book=book)
    known = [c for c in result["concerns"] if c.get("known")]
    assert len(result["concerns"]) == 2 and len(known) == 1 and known[0]["ids"] == ["q1", "q2"]
    assert known[0]["explanation"].startswith("Known clash: same idea")


def test_every_round_s_concerns_are_collected_for_the_list_even_when_a_swap_fixed_them():
    pool = pool_of("q1", "q2", "q3")
    engine = FakeEngine([selection(["q1", "q2"]),
                         {"concerns": [{"ids": ["q1", "q2"], "kind": "overlap", "explanation": "same", "replace": "q2"}]},
                         {"concerns": []}])
    result = build.build(engine, pool, list(pool), {"count": 2})
    assert result["concerns"] == [] and [c["ids"] for c in result["found_concerns"]] == [["q1", "q2"]]


def test_a_mixed_paper_uses_qualified_ids_and_the_part_choice_is_checked_against_earlier_parts():
    pool = {}
    for bank in ("physics-p2", "physics-p4"):
        for q in ("q1", "q2"):
            pool[f"{bank}/{q}"] = item(f"{bank}/{q}", bank=bank, section=f"{bank}:1.1")
    book = clashes.empty()
    clashes.decide(book, [{"ids": ["physics-p2/q1", "physics-p4/q1"], "kind": "giveaway", "status": "confirmed"}])
    parts = [{"bank": b, "shortlist": [f"{b}/q1", f"{b}/q2"], "target": {"count": 1}} for b in ("physics-p2", "physics-p4")]
    engine = FakeEngine([selection(["physics-p2/q1"]), selection(["physics-p4/q1"]), selection(["physics-p4/q2"]),
                         {"concerns": []}])
    result = build.build(engine, pool, [], {}, parts=parts, clash_book=book)
    assert result["order"] == ["physics-p2/q1", "physics-p4/q2"]
    assert "KNOWN CLASHES" in str(engine.sent[1]["contents"]) and "KNOWN CLASHES" not in str(engine.sent[0]["contents"])


# ---------------------------------------------------------------- the job, end to end
def request(**changes):
    base = {"ticket": "abc123", "bank": "physics-p2", "mode": "build", "shortlist": ["q1", "q2", "q3"], "target": {"count": 2}}
    base.update(changes)
    return base


def test_a_run_adds_what_the_ai_found_to_the_encrypted_list_and_the_result_carries_buttons_data(staff, monkeypatch):
    monkeypatch.setattr(fulltext, "load_pool", lambda cfg, bank, key, include_reserved: pool_of("q1", "q2", "q3"))
    engine = FakeEngine([selection(["q1", "q2"]),
                         {"concerns": [{"ids": ["q1", "q2"], "kind": "overlap", "explanation": "same idea", "replace": "q2"}]},
                         {"concerns": [{"ids": ["q1", "q3"], "kind": "giveaway", "explanation": "q3 states q1", "replace": ""}]}])
    result = run.run(run.validate(request(), AB), AB, KEY, engine_factory=lambda ab: (engine, AB["prices"]))
    assert [c["key"] for c in result["concerns"]] == ["giveaway|physics-p2/q1|physics-p2/q3"]
    assert result["concerns"][0]["cids"] == ["physics-p2/q1", "physics-p2/q3"] and result["concerns"][0]["status"] == ""
    assert sorted(f["kind"] for f in result["clashes_found"]) == ["giveaway", "overlap"]          # the swapped one too
    assert run.record_found(KEY, result, AB) == 2
    book = clashes.load(KEY)
    assert sorted(book["pairs"]) == ["giveaway|physics-p2/q1|physics-p2/q3", "overlap|physics-p2/q1|physics-p2/q2"]
    raw = clashes.path().read_bytes()
    assert b"physics-p2" not in raw and b"same idea" not in raw                       # nothing readable in the public repository
    run.save_result(KEY, result)
    assert "clashes_found" not in store.read_sealed(KEY, run.builds_dir() / "abc123.enc")


def test_a_second_run_sees_what_the_first_one_recorded(staff, monkeypatch):
    monkeypatch.setattr(fulltext, "load_pool", lambda cfg, bank, key, include_reserved: pool_of("q1", "q2", "q3"))
    book = clashes.empty()
    confirmed(book, "q1", "q2")
    clashes.save(KEY, book)
    engine = FakeEngine([selection(["q1", "q3"]), {"concerns": []}])
    result = run.run(run.validate(request(), AB), AB, KEY, engine_factory=lambda ab: (engine, AB["prices"]))
    assert result["order"] == ["q1", "q3"] and "KNOWN CLASHES" in str(engine.sent[0]["contents"])


def test_validate_decisions():
    out = run.validate_decisions({"ticket": "abc123", "decisions": [{"ids": ["a/b", "a/c"], "kind": "overlap", "status": "confirmed"}, "junk"]})
    assert len(out["decisions"]) == 1
    for bad, message in (({"ticket": "../x", "decisions": [{}]}, "ticket"), ({"ticket": "abc123", "decisions": []}, "no decisions"),
                         ({"ticket": "abc123", "decisions": [{}] * 51}, "more than 50")):
        with pytest.raises(ValueError, match=message):
            run.validate_decisions(bad)


def test_main_saves_a_sealed_decision_request_with_no_ai_call(staff, monkeypatch, capsys):
    monkeypatch.setattr(store, "load_lock", lambda: vault.new_lock("a long staff password"))
    monkeypatch.setattr(run.vault, "key_from_lock", lambda lock: KEY)
    monkeypatch.setattr(fulltext, "load_pool", lambda cfg, bank, key, include_reserved: pool_of("q1", "q2"))
    monkeypatch.setattr(run, "load_config", lambda: {"ai_build": AB})
    monkeypatch.setattr(run, "make_engine", lambda ab: (_ for _ in ()).throw(AssertionError("no AI call for decisions")))
    sealed = vault.seal_request(KEY, {"kind": "clashes", "ticket": "dec123", "sent": datetime.datetime.now().timestamp() * 1000,
                                      "decisions": [{"ids": ["physics-p2/q1", "physics-p2/q2"], "kind": "overlap",
                                                     "status": "confirmed", "explanation": "same"},
                                                    {"ids": ["physics-p2/q1", "physics-p2/q2"], "kind": "bogus", "status": "confirmed"}]})
    assert run.main(["--request", sealed]) == 0
    out = capsys.readouterr().out
    assert "1 decision(s) saved, 1 skipped" in out and "q1" not in out and "same" not in out          # counts only
    rec = clashes.load(KEY)["pairs"]["overlap|physics-p2/q1|physics-p2/q2"]
    assert rec["status"] == "confirmed" and rec["source"] == "teacher" and len(rec["hashes"]) == 2     # fingerprints from the pool


def test_deciding_about_an_unreadable_question_still_saves_without_fingerprints(staff, monkeypatch):
    monkeypatch.setattr(fulltext, "load_pool", lambda *a, **k: (_ for _ in ()).throw(SystemExit("no such bank")))
    out = run.apply_decisions(KEY, {"ticket": "dec123", "decisions": [
        {"ids": ["gone/q1", "gone/q2"], "kind": "overlap", "status": "dismissed", "explanation": ""}]}, AB, cfg={})
    assert out["applied"] == 1 and clashes.load(KEY)["pairs"]["overlap|gone/q1|gone/q2"]["hashes"] == {}


def test_select_prompt_without_clashes_is_unchanged():
    items = [item("q1")]
    assert not any("KNOWN CLASHES" in str(c) for c in choose.select_prompt(items, {"count": 1}, None))
    assert not any("judged" in str(c) for c in choose.review_prompt(items, [], []))
