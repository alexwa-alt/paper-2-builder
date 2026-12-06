"""The one-off repair of reviewer comments that were cut off at 400 characters (complete_concerns.py)."""
import copy

import complete_concerns as cc
import store
from conftest import FakeEngine

CUT = "(c) the gradient range is wrong because " + "x" * 400
CUT = CUT[:400]
SHORT = "(a) fine but vague"


def draft(i, concerns):
    return {"id": f"gen-{i:04d}", "bank": "physics-p6", "context": "ctx", "parts": [], "review_concerns": list(concerns)}


def bank(*drafts):
    data = store.empty()
    store.bank_store(data, "physics-p6")["drafts"].extend(drafts)
    return data


def test_only_cut_off_drafts_are_candidates():
    data = bank(draft(1, [SHORT]), draft(2, [SHORT, CUT]), draft(3, []))
    assert [d["id"] for _, d in cc.candidates(data)] == ["gen-0002"]
    assert cc.candidates(data, "physics-p4") == []


def test_completion_must_start_with_the_original_words():
    d = draft(2, [SHORT, CUT])
    good = cc.CompletedBatch.model_validate({"questions": [{"n": 1, "concerns": [
        {"concern": 2, "full_text": CUT + " so the range 1.4-1.6 excludes the true value."}]}]})
    assert cc.accept(d, good.questions[0]) == {1: CUT + " so the range 1.4-1.6 excludes the true value."}
    reworded = cc.CompletedBatch.model_validate({"questions": [{"n": 1, "concerns": [
        {"concern": 2, "full_text": "Something else entirely."}, {"concern": 1, "full_text": SHORT + " more"}]}]})
    assert cc.accept(d, reworded.questions[0]) == {}        # reworded, or not a cut-off concern: refused


def test_batch_applies_and_marks_completed_and_is_safe_to_repeat():
    data = bank(draft(1, [CUT]), draft(2, [SHORT, CUT]))
    ending = " and so on."
    claude = FakeEngine([{"questions": [
        {"n": 1, "concerns": [{"concern": 1, "full_text": CUT + ending}]},
        {"n": 2, "concerns": [{"concern": 2, "full_text": CUT + ending}]}]}])
    results = cc.complete_batch(claude, cc.candidates(data))
    assert claude.sent[0]["schema"] == "CompletedBatch"
    prompt = claude.sent[0]["contents"][0]
    assert prompt.count('"status":"TRUNCATED"') == 2 and prompt.count('"status":"complete"') == 1
    assert cc.apply_results(data, results) == 2
    d1, d2 = store.bank_store(data, "physics-p6")["drafts"]
    assert d1["review_concerns"] == [CUT + ending] and d1["review_concerns_completed"] == [0]
    assert d2["review_concerns"] == [SHORT, CUT + ending] and d2["review_concerns_completed"] == [1]
    assert cc.apply_results(data, results) == 0              # already applied: nothing changes
    assert cc.candidates(data) == [] or all(not cc.pending(d) for _, d in cc.candidates(data))


def test_changed_or_deleted_drafts_are_left_alone():
    data = bank(draft(1, [CUT]))
    results = [("physics-p6", "gen-0001", {0: (CUT, CUT + " end")}), ("physics-p6", "gen-0099", {0: (CUT, CUT + " end")})]
    later = copy.deepcopy(data)
    store.bank_store(later, "physics-p6")["drafts"][0]["review_concerns"] = ["a teacher's edit"]
    assert cc.apply_results(later, results) == 0
    assert store.bank_store(later, "physics-p6")["drafts"][0]["review_concerns"] == ["a teacher's edit"]
