"""place.py and its hook in tag.py: filing section-less questions under a topic section."""
import json
from pathlib import Path

import pytest

import place
import tag

SECTIONS = [{"code": "1.1", "title": "Physical quantities", "chapter": 1},
            {"code": "1.4", "title": "Density", "chapter": 1},
            {"code": "2.3", "title": "Transfer of thermal energy", "chapter": 2}]


def make_bank(tmp_path, questions=None, placements=None):
    questions = questions if questions is not None else [
        {"id": "p6-1", "section": None, "chapter": None, "pages": [{"image": "images/p6/1_1.png"}]},
        {"id": "p6-2", "section": None, "chapter": None, "pages": [{"image": "images/p6/2_1.png"}]},
        {"id": "p6-3", "section": "1.1", "chapter": 1, "pages": [{"image": "images/p6/3_1.png"}]},
    ]
    paths = {"questions": tmp_path / "questions.json", "placements": tmp_path / "placements.json"}
    qdata = {"questions": questions, "sections": SECTIONS}
    return {"id": "physics-p6", "cfg": {"subject_name": "Physics", "code": "0625", "focus": "practical"},
            "paths": paths, "qdata": qdata, "questions": questions, "sections": SECTIONS,
            "placements": placements or {}}


def answer(*items):
    return {"results": [dict(zip(("id", "section", "confidence", "reason"), i)) for i in items]}


def test_only_sectionless_unsettled_questions_are_waiting(tmp_path):
    bank = make_bank(tmp_path, placements={"p6-2": {"status": "unplaced"}})
    assert [q["id"] for q in place.unplaced(bank)] == ["p6-1"]     # p6-2 is settled, p6-3 has a section


def test_retry_questions_are_waiting_again(tmp_path):
    bank = make_bank(tmp_path, placements={"p6-1": {"status": "retry", "attempts": 1}})
    assert [q["id"] for q in place.unplaced(bank)] == ["p6-1", "p6-2"]


def test_request_lists_every_section_and_every_question(tmp_path):
    bank = make_bank(tmp_path)
    parts, check = place.build_request(bank, place.unplaced(bank), lambda q: [Path(q["pages"][0]["image"])])
    prompt = parts[0]
    assert all(f'{s["code"]} {s["title"]}' in prompt for s in SECTIONS)
    assert "Paper 6" in prompt
    assert "Question id p6-1." in parts and "Question id p6-2." in parts
    assert Path("images/p6/1_1.png") in parts
    assert check["valid_sections"] == {"1.1", "1.4", "2.3"}


def test_a_valid_answer_sets_section_and_chapter(tmp_path):
    bank = make_bank(tmp_path)
    batch = place.unplaced(bank)
    n = place.apply_results(answer(("p6-1", "2.3", "high", "Cooling water"), ("p6-2", "1.4", "medium", "Density")),
                            batch, {"valid_sections": {"1.1", "1.4", "2.3"}}, bank, 3)
    assert n == 2
    q1 = bank["questions"][0]
    assert (q1["section"], q1["chapter"]) == ("2.3", 2)
    assert bank["placements"]["p6-1"]["status"] == "placed"
    assert bank["placements"]["p6-1"]["confidence"] == "high"
    assert place.unplaced(bank) == []


def test_unknown_confidence_is_recorded_as_low(tmp_path):
    bank = make_bank(tmp_path)
    place.apply_results(answer(("p6-1", "1.4", "certain!", "x")), [bank["questions"][0]],
                        {"valid_sections": {"1.4"}}, bank, 3)
    assert bank["placements"]["p6-1"]["confidence"] == "low"


def test_null_section_is_settled_without_a_section(tmp_path):
    bank = make_bank(tmp_path)
    place.apply_results(answer(("p6-1", None, "high", "Content removed from the syllabus")),
                        [bank["questions"][0]], {"valid_sections": {"1.4"}}, bank, 3)
    assert bank["questions"][0]["section"] is None
    assert bank["placements"]["p6-1"]["status"] == "unplaced"
    assert [q["id"] for q in place.unplaced(bank)] == ["p6-2"]      # never asked about again


def test_a_section_not_in_the_list_is_retried_then_given_up(tmp_path):
    bank = make_bank(tmp_path)
    check = {"valid_sections": {"1.1", "1.4", "2.3"}}
    for expected in ("retry", "retry", "failed"):
        place.apply_results(answer(("p6-1", "9.9", "high", "x")), [bank["questions"][0]], check, bank, 3)
        assert bank["placements"]["p6-1"]["status"] == expected
    assert bank["questions"][0]["section"] is None
    assert bank["placements"]["p6-1"]["attempts"] == 3


@pytest.mark.parametrize("junk", [None, "nonsense", [], {"results": "no"}, {"results": [1, "a"]}])
def test_unusable_replies_count_as_a_failed_attempt(tmp_path, junk):
    bank = make_bank(tmp_path)
    n = place.apply_results(junk, [bank["questions"][0]], {"valid_sections": {"1.4"}}, bank, 3)
    assert n == 0
    assert bank["placements"]["p6-1"]["status"] == "retry"


def test_a_question_missing_from_the_reply_is_retried_but_others_are_placed(tmp_path):
    bank = make_bank(tmp_path)
    n = place.apply_results(answer(("p6-1", "1.4", "high", "x")), place.unplaced(bank),
                            {"valid_sections": {"1.4"}}, bank, 3)
    assert n == 1
    assert bank["placements"]["p6-2"]["status"] == "retry"


def test_a_bare_list_reply_is_accepted(tmp_path):
    bank = make_bank(tmp_path)
    reply = [{"id": "p6-1", "section": "1.4", "confidence": "high", "reason": "x"}]
    assert place.apply_results(reply, [bank["questions"][0]], {"valid_sections": {"1.4"}}, bank, 3) == 1


# ---- the hook in tag.py ----

@pytest.fixture
def fake_model(monkeypatch):
    """Replace the Gemini call and image loading; return the list of requests made."""
    calls = []

    def fake_ask(client, models, parts):
        ids = [p.split()[-1].rstrip(".") for p in parts if isinstance(p, str) and p.startswith("Question id")]
        calls.append(ids)
        return {"results": [{"id": i, "section": "1.4", "confidence": "high", "reason": "x"} for i in ids]}, "m"

    monkeypatch.setattr(tag, "ask", fake_ask)
    monkeypatch.setattr(tag, "image_part", lambda p: p)
    monkeypatch.setattr(tag, "model_list", lambda g: ["m"])
    monkeypatch.setattr(tag, "out_of_time", lambda: False)
    monkeypatch.setattr(tag, "question_images", lambda q: [Path(q["pages"][0]["image"])])
    return calls


CFG = {"gemini": {"placement_per_request": 1, "seconds_between_requests": 0, "max_attempts": 3}}


def test_place_bank_files_questions_and_saves_both_files(tmp_path, fake_model):
    bank = make_bank(tmp_path)
    used = tag.place_bank(None, CFG, bank, 0, 10)
    assert used == 2 and fake_model == [["p6-1"], ["p6-2"]]      # one request per question here
    saved = json.loads((tmp_path / "questions.json").read_text())
    assert [q["section"] for q in saved["questions"]] == ["1.4", "1.4", "1.1"]
    assert json.loads((tmp_path / "placements.json").read_text())["p6-1"]["status"] == "placed"


def test_place_bank_stops_at_the_request_limit(tmp_path, fake_model):
    bank = make_bank(tmp_path)
    assert tag.place_bank(None, CFG, bank, 0, 1) == 1
    assert [q["id"] for q in place.unplaced(bank)] == ["p6-2"]      # the next hourly run does the rest


def test_place_bank_survives_a_failed_request(tmp_path, monkeypatch, fake_model):
    def boom(client, models, parts):
        raise ValueError("bad JSON")
    monkeypatch.setattr(tag, "ask", boom)
    bank = make_bank(tmp_path)
    tag.place_bank(None, CFG, bank, 0, 10)
    assert bank["placements"]["p6-1"]["status"] == "retry"
    assert bank["questions"][0]["section"] is None


def test_place_bank_lets_quota_errors_stop_the_run(tmp_path, monkeypatch, fake_model):
    def quota(client, models, parts):
        raise tag.QuotaExhausted("429")
    monkeypatch.setattr(tag, "ask", quota)
    with pytest.raises(tag.QuotaExhausted):
        tag.place_bank(None, CFG, make_bank(tmp_path), 0, 10)


def test_placed_questions_become_ready_for_tagging(tmp_path, fake_model):
    bank = make_bank(tmp_path)
    bank["tags"] = {}
    assert tag.pending_in(bank) == [bank["questions"][2]]             # only p6-3 had a section
    tag.place_bank(None, CFG, bank, 0, 10)
    assert {q["id"] for q in tag.pending_in(bank)} == {"p6-1", "p6-2", "p6-3"}


# ---- parse_json_text: a model that is not thinking may add a sentence around the JSON ----

import common


@pytest.mark.parametrize("text", [
    '{"results": [{"id": "p6-1", "section": "1.4"}]}',
    '```json\n{"results": [{"id": "p6-1", "section": "1.4"}]}\n```',
    'Here are the results:\n\n{"results": [{"id": "p6-1", "section": "1.4"}]}',
    'Here are the results:\n```json\n{"results": [{"id": "p6-1", "section": "1.4"}]}\n```\nLet me know if you need more.',
    'Looking at [the diagram] first.\n{"results": [{"id": "p6-1", "section": "1.4"}]}',
])
def test_parse_json_text_finds_the_json(text):
    assert common.parse_json_text(text) == {"results": [{"id": "p6-1", "section": "1.4"}]}


def test_valid_but_empty_json_is_returned_as_before():
    assert common.parse_json_text("{}") == {} and common.parse_json_text("[]") == []


def test_parse_json_text_still_rejects_text_with_no_json():
    for text in ("I could not read these pages.", "", "Sorry [no] answer {here}", "Result: {not json}"):
        with pytest.raises(ValueError):
            common.parse_json_text(text)


# ---- the real malformed reply from Claude workflow run 48218557125 ----

BROKEN = ('{"results": [{"id": "p6-278, "section": "1.4", "confidence": "low", "reason": "Volume measurement with a '
          'measuring cylinder."}, {"id": "p6-279", "section": "4.3", "confidence": "high", "reason": "LDR circuit."}]}')


def test_a_missing_quote_after_an_id_is_repaired():
    got = common.parse_json_text(BROKEN)
    assert [r["id"] for r in got["results"]] == ["p6-278", "p6-279"]
    assert got["results"][0]["section"] == "1.4"


def test_the_repair_also_works_with_a_lead_in_sentence_and_code_fence():
    got = common.parse_json_text("Here you go:\n```json\n" + BROKEN + "\n```")
    assert [r["id"] for r in got["results"]] == ["p6-278", "p6-279"]


def test_a_fragment_is_never_returned_when_the_whole_reply_is_broken():
    broken_elsewhere = '{"results": [{"id": "p6-1", "section": "1.4" "confidence": "high"}, {"id": "p6-2", "section": "3.2"}]}'
    with pytest.raises(ValueError):
        common.parse_json_text(broken_elsewhere)      # the inner {"id": "p6-2", ...} must not be handed back alone
