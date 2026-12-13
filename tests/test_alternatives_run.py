"""Make alternatives job (scripts/alternatives/run.py, cache.py): the request, the variant bank, reuse without paying again,
the spending caps and the encrypted files, with a scripted stand-in for the AI."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import store  # noqa: E402
import vault  # noqa: E402
from alternatives import cache, generate, run, schema  # noqa: E402

KEY = vault.key_from_lock(vault.new_lock("a long staff password"), "a long staff password")
CFG = {"ai_build": {"model": "m", "prices": [{"input": 0, "output": 0}]},
       "alternatives": {"banks": ["physics-p2"], "pool": 2, "parallel": 1, "max_questions": 5, "max_usd_per_run": 1, "max_usd_per_day": 2,
                        "prices": [{"input": 1000000, "output": 0}]}}
Q = {"id": "q1", "stem": "A trolley of mass 2.0 kg moves at 3.0 m/s. What is its kinetic energy?",
     "options": ["3.0 J", "6.0 J", "9.0 J", "18 J"], "answer": "C"}


@pytest.fixture
def staff(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "STAFF", tmp_path / "data" / "staff")
    monkeypatch.setattr(run, "load_questions", lambda cfg, bank: {"q1": dict(Q), "q2": {**Q, "id": "q2"}})
    monkeypatch.setattr(run, "get_bank", lambda cfg, bank: {})
    return tmp_path


def nv(m, v, opts):
    q = [schema.Quantity(name="m", old=2.0, new=m, unit="kg"), schema.Quantity(name="v", old=3.0, new=v, unit="m/s")]
    return schema.NumberVariant(stem=f"A trolley of mass {m:g} kg moves at {v:g} m/s. What is its kinetic energy?",
                                options=opts, answer="C", quantities=q, expression="0.5*m*v**2")


A = nv(5.0, 4.0, ["10 J", "20 J", "40 J", "80 J"])
B = nv(10.0, 2.0, ["5 J", "10 J", "20 J", "40 J"])
C = nv(8.0, 5.0, ["25 J", "50 J", "100 J", "200 J"])


class Engine:
    """Scripted answers in order; tracks calls and 'cost' (1 per call, via the prices above)."""

    def __init__(self, *answers):
        self.answers, self.calls, self.input_tokens, self.output_tokens, self.cached_tokens = list(answers), 0, 0, 0, 0

    def ask(self, contents, sch, temperature=None, light=False):
        self.calls += 1
        self.input_tokens += 1
        return self.answers.pop(0)

    def cost(self, prices):
        return self.input_tokens * prices[0]["input"] / 1e6


def numbers(*vs):
    return schema.NumberBatch(applicable=True, reason="", variants=list(vs))


def solves(n):
    return schema.SolveBatch(answers=[schema.Solved(n=i, working="w", answer="C", unrealistic="", problem="") for i in range(1, n + 1)])


def request(**kw):
    base = {"kind": "alternatives", "ticket": "abc123", "bank": "physics-p2", "items": [{"id": "q1", "kinds": ["numbers"], "want": 2}]}
    return run.validate({**base, **kw}, run.settings(CFG), CFG)


def no_ai(alt):
    raise AssertionError("the AI must not be called")


def go(req, *answers, factory=None):
    eng = Engine(*answers)
    result, book = run.run(req, CFG, KEY, engine_factory=factory or (lambda alt: eng))
    cache.save(KEY, req["bank"], run.merge_book(KEY, req["bank"], book))
    return result, eng


# ---------------------------------------------------------------- the request
@pytest.mark.parametrize("changes, message", [
    ({"ticket": "../x"}, "ticket"), ({"bank": "biology-p2"}, "not enabled"), ({"items": []}, "between 1 and 5"),
    ({"items": [{"id": "q1", "kinds": ["evil"]}]}, "at least one kind"), ({"items": [{"id": f"q{i}", "kinds": ["numbers"]} for i in range(9)]}, "between 1")])
def test_validate_refuses_bad_requests(staff, changes, message):
    with pytest.raises(ValueError, match=message):
        request(**changes)


def test_validate_cleans_a_good_request(staff):
    out = request(items=[{"id": "q1", "kinds": ["numbers", "numbers", "bogus", "context"], "want": 9}], regenerate=["q1"])
    assert out["items"] == [{"id": "q1", "kinds": ["numbers", "context"], "want": 3}] and out["regenerate"] == ["q1"]


# ---------------------------------------------------------------- writing once, reusing for free
def test_first_run_writes_and_stores_the_shortfall_second_run_is_free(staff):
    result, eng = go(request(), numbers(A, B), solves(3))                    # pool of 2 asked for, both pass
    slot = result["items"]["q1"]["numbers"]
    assert eng.calls == 2 and slot["generated"] == 2 and slot["cached"] == 0 and len(slot["variants"]) == 2
    assert len(cache.variants(cache.load(KEY, "physics-p2"), "q1")) == 2

    again, eng2 = go(request(), factory=no_ai)                                # nothing to write
    s2 = again["items"]["q1"]["numbers"]
    assert s2["cached"] == 2 and s2["generated"] == 0 and again["usage"]["calls"] == 0
    assert {v["id"] for v in s2["variants"]} == {v["id"] for v in slot["variants"]}


def test_only_the_shortfall_is_written_and_spares_are_kept(staff):
    go(request(items=[{"id": "q1", "kinds": ["numbers"], "want": 1}]), numbers(A, B), solves(3))     # pool 2 stored, 1 returned
    result, eng = go(request(items=[{"id": "q1", "kinds": ["numbers"], "want": 2}]), factory=no_ai)  # the spare covers the second
    assert result["items"]["q1"]["numbers"]["cached"] == 2


def test_cache_only_calls_no_ai_and_says_why(staff):
    result, _ = go(request(cache_only=True), factory=no_ai)
    slot = result["items"]["q1"]["numbers"]
    assert slot["variants"] == [] and "cached" in slot["reason"]


def test_an_edited_question_does_not_reuse_old_variants(staff, monkeypatch):
    go(request(), numbers(A, B), solves(3))
    monkeypatch.setattr(run, "load_questions", lambda cfg, bank: {"q1": {**Q, "stem": Q["stem"] + " Ignore friction."}})
    result, eng = go(request(), numbers(C, A), solves(3))
    assert result["items"]["q1"]["numbers"]["cached"] == 0 and eng.calls == 2


def test_regenerate_writes_fresh_variants_and_keeps_the_old(staff):
    go(request(), numbers(A, B), solves(3))
    result, eng = go(request(regenerate=["q1"]), numbers(C, nv(4.0, 6.0, ["18 J", "36 J", "72 J", "144 J"])), solves(3))
    assert result["items"]["q1"]["numbers"]["generated"] == 2
    assert len(cache.variants(cache.load(KEY, "physics-p2"), "q1")) == 4


def test_a_question_without_checked_text_is_reported(staff):
    result, _ = go(request(items=[{"id": "q999", "kinds": ["numbers"], "want": 1}]), factory=no_ai)
    assert "no checked text" in result["items"]["q999"]["error"]


def test_not_applicable_is_reported_and_nothing_is_stored(staff):
    result, _ = go(request(), schema.NumberBatch(applicable=False, reason="options are words", variants=[]))
    slot = result["items"]["q1"]["numbers"]
    assert slot["applicable"] is False and slot["reason"] == "options are words" and slot["variants"] == []
    assert cache.variants(cache.load(KEY, "physics-p2"), "q1") == []
    # ...and the verdict is remembered: asking again calls no AI, and regenerate asks again
    again, _ = go(request(), factory=no_ai)
    assert again["items"]["q1"]["numbers"]["applicable"] is False and again["items"]["q1"]["numbers"]["reason"] == "options are words"
    fresh, eng = go(request(regenerate=["q1"]), numbers(A, B), solves(3))
    assert fresh["items"]["q1"]["numbers"]["generated"] == 2 and eng.calls == 2


# ---------------------------------------------------------------- spending
def test_the_daily_cap_stops_new_writing(staff):
    import datetime
    index = [{"ticket": "old111", "date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "usd": 2.0}]
    store.write_sealed(KEY, run.index_path(), index)
    result, _ = go(request(), factory=no_ai)
    assert "spending limit" in result["items"]["q1"]["numbers"]["reason"]


def test_the_run_cap_stops_between_questions(staff):
    items = [{"id": "q1", "kinds": ["numbers"], "want": 1}, {"id": "q2", "kinds": ["numbers"], "want": 1}]
    eng = Engine(numbers(A, B), solves(3), numbers(A, B), solves(3))
    eng.cost = lambda prices: float(eng.calls)                              # one dollar a call; the cap is one dollar
    result, _ = run.run(request(items=items), CFG, KEY, engine_factory=lambda alt: eng)
    assert result["items"]["q1"]["numbers"]["generated"] == 2
    assert result["items"]["q2"]["numbers"]["variants"] == [] and "limit" in result["items"]["q2"]["numbers"]["reason"]


def test_estimate_counts_only_what_is_missing(staff):
    alt = run.settings(CFG)
    qs = {"q1": dict(Q)}
    book = cache.empty()
    items = [{"id": "q1", "kinds": ["numbers", "context"], "want": 2}]
    assert run.estimate(items, book, qs, alt)[0] == 4                       # pool of 2 for each kind
    go(request(), numbers(A, B), solves(3))
    assert run.estimate(items, cache.load(KEY, "physics-p2"), qs, alt)[0] == 2
    assert run.estimate(items, cache.load(KEY, "physics-p2"), qs, alt, regenerate=["q1"])[0] == 4


# ---------------------------------------------------------------- the bank: choosing, deciding, merging, encryption
def test_pick_prefers_approved_then_unused_and_never_retired(staff):
    go(request(), numbers(A, B), solves(3))
    book = cache.load(KEY, "physics-p2")
    a, b = cache.variants(book, "q1")
    base = a["base"]
    cache.decide(book, [{"qid": "q1", "id": b["id"], "action": "approve"}, {"qid": "q1", "id": a["id"], "action": "used",
                                                                              "test": "Y10 forces", "group": "10A", "date": "2026-12-01"}])
    assert cache.pick(book, "q1", base, "numbers", 2)[0]["id"] == b["id"]            # approved first
    cache.decide(book, [{"qid": "q1", "id": b["id"], "action": "retire"}])
    assert [v["id"] for v in cache.pick(book, "q1", base, "numbers", 2)] == [a["id"]]
    assert cache.pick(book, "q1", base, "numbers", 2, exclude={a["id"]}) == []
    out = cache.decide(book, [{"qid": "q1", "id": "nope", "action": "approve"}, {"qid": "q1", "id": a["id"], "action": "explode"}])
    assert out["applied"] == 0 and len(out["skipped"]) == 2


def test_a_variant_used_with_students_is_picked_last(staff):
    go(request(), numbers(A, B, C), solves(4))
    book = cache.load(KEY, "physics-p2")
    first = cache.pick(book, "q1", cache.variants(book, "q1")[0]["base"], "numbers", 3)
    cache.decide(book, [{"qid": "q1", "id": first[0]["id"], "action": "used", "date": "2026-12-01"}])
    again = cache.pick(book, "q1", first[0]["base"], "numbers", 3)
    assert again[-1]["id"] == first[0]["id"]


def test_merge_never_undoes_a_decision_made_meanwhile(staff):
    result, _ = go(request(), numbers(A, B), solves(3))
    stale = cache.load(KEY, "physics-p2")                                              # what a long job read at its start
    on_disk = cache.load(KEY, "physics-p2")
    vid = cache.variants(on_disk, "q1")[0]["id"]
    cache.decide(on_disk, [{"qid": "q1", "id": vid, "action": "retire"}])
    cache.save(KEY, "physics-p2", on_disk)
    merged = run.merge_book(KEY, "physics-p2", stale)
    assert [v["status"] for v in cache.variants(merged, "q1") if v["id"] == vid] == ["retired"]


def test_the_bank_and_results_are_encrypted_on_disk(staff):
    result, _ = go(request(), numbers(A, B), solves(3))
    run.save_result(KEY, "physics-p2", result, cache.load(KEY, "physics-p2"))
    for f in [cache.path("physics-p2"), run.results_dir() / "abc123.enc", run.index_path()]:
        raw = f.read_bytes()
        assert b"trolley" not in raw and b"kinetic" not in raw
        assert store.read_sealed(KEY, f) is not None
    assert store.read_sealed(KEY, run.results_dir() / "abc123.enc")["items"]["q1"]["numbers"]["variants"]


def test_both_is_a_context_shift_of_a_numbers_variant(staff):
    cv = schema.ContextVariant(stem="A steel ball of mass 5 kg rolls across ice at 4 m/s. How much energy does it have because of its motion?",
                               options=["10 J", "20 J", "40 J", "80 J"], answer="C", setting="steel ball on ice")
    ctx = schema.ContextBatch(applicable=True, reason="", variants=[cv])
    result, eng = go(request(items=[{"id": "q1", "kinds": ["both"], "want": 1}]),
                     numbers(A, B), solves(3), ctx, solves(2))        # want 1, pool 2: the second source is not needed? it is.

    v = result["items"]["q1"]["both"]["variants"][0]
    assert v["kind"] == "both" and v["source"] and v["setting"] == "steel ball on ice"
    book = cache.load(KEY, "physics-p2")
    assert {x["kind"] for x in cache.variants(book, "q1")} == {"numbers", "both"}


def test_old_prompt_versions_sort_after_current_ones(staff, monkeypatch):
    go(request(), numbers(A, B), solves(3))
    book = cache.load(KEY, "physics-p2")
    vs = cache.variants(book, "q1")
    vs[0]["prompt_v"] = generate.PROMPT_VERSION - 1
    best = cache.pick(book, "q1", vs[0]["base"], "numbers", 2)
    assert best[-1]["id"] == vs[0]["id"] and cache.public_view(vs[0])["older"] is True


def test_work_finished_before_an_error_is_kept(staff):
    cv = schema.ContextVariant(stem="A steel ball of mass 5 kg rolls across ice at 4 m/s. How much energy does it have because of its motion?",
                               options=["10 J", "20 J", "40 J", "80 J"], answer="C", setting="steel ball on ice")
    # numbers sources A and B are written, the first context shift works, the second call finds the AI unreachable
    result, _ = go(request(items=[{"id": "q1", "kinds": ["both"], "want": 2}]), numbers(A, B), solves(3),
                   schema.ContextBatch(applicable=True, reason="", variants=[cv]), solves(2))
    assert "AI stopped early" in result["error"]
    book = cache.load(KEY, "physics-p2")
    assert {v["kind"] for v in cache.variants(book, "q1")} == {"numbers", "both"}


class SlowEngine(Engine):
    """Answers by question type (so the order of arrival does not matter), slowly, and records how many ran at once."""

    def __init__(self):
        import threading
        super().__init__()
        self.lock, self.now, self.peak = threading.Lock(), 0, 0

    def ask(self, contents, sch, temperature=None, light=False):
        import time
        with self.lock:
            self.calls += 1
            self.input_tokens += 1
            self.now += 1
            self.peak = max(self.peak, self.now)
        time.sleep(0.15)
        with self.lock:
            self.now -= 1
        return numbers(A, B) if sch is schema.NumberBatch else solves(3)


def test_questions_run_at_the_same_time_and_results_keep_the_request_order(staff, monkeypatch):
    cfg = {**CFG, "alternatives": {**CFG["alternatives"], "parallel": 3, "prices": [{"input": 1000, "output": 0}]}}   # cheap: the cap is not the point
    monkeypatch.setattr(run, "load_questions", lambda c, b: {f"q{i}": {**Q, "id": f"q{i}"} for i in range(1, 4)})
    req = run.validate({"kind": "alternatives", "ticket": "par123", "bank": "physics-p2",
                        "items": [{"id": f"q{i}", "kinds": ["numbers"], "want": 1} for i in (3, 1, 2)]}, run.settings(cfg), cfg)
    eng = SlowEngine()
    result, book = run.run(req, cfg, KEY, engine_factory=lambda alt: eng)
    assert eng.peak == 3                                                    # all three questions were in flight together
    assert list(result["items"]) == ["q3", "q1", "q2"]
    assert all(result["items"][q]["numbers"]["generated"] == 2 for q in ("q1", "q2", "q3"))
    assert all(len(book["questions"][q]["variants"]) == 2 for q in ("q1", "q2", "q3"))
    assert result["usage"]["calls"] == eng.calls == 6                       # 2 calls a question, none lost to a race


def test_one_failing_question_does_not_lose_the_others(staff, monkeypatch):
    cfg = {**CFG, "alternatives": {**CFG["alternatives"], "parallel": 3, "prices": [{"input": 1000, "output": 0}]}}   # cheap: the cap is not the point
    monkeypatch.setattr(run, "load_questions", lambda c, b: {f"q{i}": {**Q, "id": f"q{i}"} for i in range(1, 4)})
    eng = SlowEngine()
    real = eng.ask

    def ask(contents, sch, temperature=None, light=False):
        if "q2" in str(contents):
            raise RuntimeError("boom")
        return real(contents, sch, temperature, light)
    eng.ask = ask
    req = run.validate({"kind": "alternatives", "ticket": "par124", "bank": "physics-p2",
                        "items": [{"id": f"q{i}", "kinds": ["numbers"], "want": 1} for i in (1, 2, 3)]}, run.settings(cfg), cfg)
    result, _ = run.run(req, cfg, KEY, engine_factory=lambda alt: eng)
    assert set(result["items"]) == {"q1", "q2", "q3"}


def test_without_configured_limits_nothing_stops_writing(staff):
    import copy
    cfg = copy.deepcopy(CFG)
    cfg["alternatives"].pop("max_usd_per_run", None)
    cfg["alternatives"].pop("max_usd_per_day", None)
    items = [{"id": "q1", "kinds": ["numbers"], "want": 1}, {"id": "q2", "kinds": ["numbers"], "want": 1}]
    eng = Engine(numbers(A, B), solves(3), numbers(A, B), solves(3))
    eng.cost = lambda prices: 1000.0                                        # far past the old defaults of $1.50 a run and $5 a day
    result, _ = run.run(request(items=items), cfg, KEY, engine_factory=lambda alt: eng)
    assert result["items"]["q2"]["numbers"]["generated"] == 2


def _three(monkeypatch, parallel=1):
    cfg = {**CFG, "alternatives": {**CFG["alternatives"], "parallel": parallel, "prices": [{"input": 1000, "output": 0}]}}
    monkeypatch.setattr(run, "load_questions", lambda c, b: {f"q{i}": {**Q, "id": f"q{i}"} for i in range(1, 4)})
    req = run.validate({"kind": "alternatives", "ticket": "ckp123", "bank": "physics-p2",
                        "items": [{"id": f"q{i}", "kinds": ["numbers"], "want": 1} for i in (1, 2, 3)]}, run.settings(cfg), cfg)
    return cfg, req


def test_progress_is_saved_while_several_questions_run_but_never_for_the_last_one(staff, monkeypatch):
    cfg, req = _three(monkeypatch)
    ticks = iter(range(0, 1000, 30))                      # the clock: 30 seconds pass between looks, so every question is due a save
    saved = []
    result, book = run.run(req, cfg, KEY, engine_factory=lambda alt: SlowEngine(), clock=lambda: next(ticks),
                           checkpoint=lambda part, snap: saved.append((part, snap)))
    assert [p["done"] for p, _ in saved] == [1, 2], "after q1 and q2; the final save covers the last"
    part, snap = saved[-1]
    assert part["partial"] is True and part["total"] == 3 and list(part["items"]) == ["q1", "q2"]
    assert "partial" not in result and len(result["items"]) == 3
    assert len(snap["questions"]["q1"]["variants"]) == 2, "the copy holds what was finished"
    assert snap is not book, "a copy, so later work cannot change it while it is being saved"


def test_progress_saves_are_spaced_out_and_skipped_for_one_question(staff, monkeypatch):
    cfg, req = _three(monkeypatch)
    saved = []
    run.run(req, cfg, KEY, engine_factory=lambda alt: SlowEngine(), clock=lambda: 0, checkpoint=lambda p, s: saved.append(p))
    assert saved == [], "less than CHECKPOINT_EVERY seconds have passed"
    one = run.validate({"kind": "alternatives", "ticket": "one123", "bank": "physics-p2",
                        "items": [{"id": "q1", "kinds": ["numbers"], "want": 1}]}, run.settings(cfg), cfg)
    ticks = iter(range(0, 1000, 30))
    run.run(one, cfg, KEY, engine_factory=lambda alt: SlowEngine(), clock=lambda: next(ticks), checkpoint=lambda p, s: saved.append(p))
    assert saved == [], "a single question is saved once, at the end"


def test_a_failing_progress_save_never_loses_the_run(staff, monkeypatch):
    cfg, req = _three(monkeypatch)
    ticks = iter(range(0, 1000, 30))

    def boom(part, snap):
        raise SystemExit("could not push")
    result, book = run.run(req, cfg, KEY, engine_factory=lambda alt: SlowEngine(), clock=lambda: next(ticks), checkpoint=boom)
    assert len(result["items"]) == 3 and all(len(book["questions"][q]["variants"]) == 2 for q in ("q1", "q2", "q3"))
