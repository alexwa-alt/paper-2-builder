"""tag_claude.py --mode place: filing section-less questions with Claude's batch API (no API calls: faked)."""
import json
from types import SimpleNamespace as NS

import pytest
from PIL import Image

import place
import tag_claude

SECTIONS = [{"code": "1.4", "title": "Density", "chapter": 1}, {"code": "3.2", "title": "Light", "chapter": 3}]


def make_bank(tmp_path, with_section=("p6-3",)):
    questions = []
    for i in (1, 2, 3):
        img = tmp_path / f"{i}_1.png"
        Image.new("L", (60, 80), 255).save(img)
        has = f"p6-{i}" in with_section
        questions.append({"id": f"p6-{i}", "section": "1.4" if has else None, "chapter": 1 if has else None,
                          "pages": [{"image": str(img)}]})
    paths = {"tags": tmp_path / "tags.json", "placements": tmp_path / "placements.json",
             "questions": tmp_path / "questions.json", "syllabus": tmp_path / "syllabus.json"}
    return {"id": "physics-p6", "cfg": {"id": "physics-p6", "kind": "structured", "subject_name": "Physics",
                                         "code": "0625", "focus": "practical", "questions_per_request": 2,
                                         "syllabus": {}},
            "questions": questions, "sections": SECTIONS, "chapter_titles": {}, "tags": {}, "placements": {},
            "qdata": {"questions": questions, "sections": SECTIONS}, "paths": paths}


CFG = {"gemini": {"placement_per_request": 2, "max_attempts": 3}}


def reply(*items):
    usage = NS(input_tokens=500, output_tokens=60, cache_read_input_tokens=0, cache_creation_input_tokens=0)
    text = json.dumps({"results": [dict(zip(("id", "section", "confidence", "reason"), i)) for i in items]})
    return NS(type="succeeded", message=NS(model="claude-test", usage=usage, content=[NS(type="text", text=text)]))


def fake_client(items):
    class Client:
        class messages:
            class batches:
                @staticmethod
                def results(batch_id):
                    return items
    return Client


@pytest.fixture
def run_apply(tmp_path, monkeypatch):
    bank = make_bank(tmp_path)

    def go(items):
        monkeypatch.setattr(tag_claude, "make_client", lambda: fake_client(items))
        monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: bank)
        monkeypatch.setattr(tag_claude, "load_json", lambda path, default=None: None)
        monkeypatch.setattr(tag_claude, "load_config", lambda: {"gemini": {"max_attempts": 3}})
        tag_claude.apply(NS(batch="msgbatch_1"))
        return bank
    return go


# ---- labels ----

def test_placement_labels_round_trip_and_fit():
    batch = [{"id": f"p6-{270 + i}"} for i in range(4)]
    cid = tag_claude.place_custom_id("chemistry-p6", batch)
    assert cid.startswith("place_") and len(cid) <= 64
    assert tag_claude.split_label(cid) == ("place", "chemistry-p6", [q["id"] for q in batch])


def test_tagging_labels_are_unchanged():
    cid = tag_claude.custom_id("biology-p4", [{"id": "p4-12"}, {"id": "p4-13"}])
    assert tag_claude.split_label(cid) == ("tag", "biology-p4", ["p4-12", "p4-13"])


# ---- choosing and building requests ----

def test_only_banks_with_sectionless_questions_are_ready(tmp_path, monkeypatch):
    done = make_bank(tmp_path, with_section=("p6-1", "p6-2", "p6-3"))
    waiting = make_bank(tmp_path)
    monkeypatch.setattr(tag_claude, "iter_banks", lambda cfg: [("physics-p6", None)])
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: done)
    assert tag_claude.ready_banks({}, None, False, "place") == []
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: waiting)
    assert tag_claude.ready_banks({}, None, False, "place") == [waiting]


def test_retry_failed_reopens_failed_placements(tmp_path, monkeypatch):
    bank = make_bank(tmp_path, with_section=("p6-1", "p6-2"))
    bank["placements"] = {"p6-3": {"status": "failed", "attempts": 3}}
    monkeypatch.setattr(tag_claude, "iter_banks", lambda cfg: [("physics-p6", None)])
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: bank)
    assert tag_claude.ready_banks({}, None, False, "place") == []          # failed stays settled
    assert tag_claude.ready_banks({}, None, True, "place") == [bank]       # unless asked


def test_placement_requests_are_cheap_and_complete(tmp_path):
    bank = make_bank(tmp_path)                                              # p6-1 and p6-2 need a section
    cs = tag_claude.settings({})
    requests, tokens = tag_claude.build_requests(CFG, [bank], cs, mode="place")
    assert len(requests) == 1 and tokens > 0
    r = requests[0]
    assert r["custom_id"] == "place_physics-p6_p6-1_p6-2"
    assert r["params"]["output_config"] == {"effort": "low"}
    content = r["params"]["messages"][0]["content"]
    assert "1.4 Density" in content[0]["text"] and "3.2 Light" in content[0]["text"]
    assert sum(1 for c in content if c["type"] == "image") == 2             # one page each; p6-3 left out
    assert "p6-3" not in r["custom_id"]


def test_an_explicit_effort_overrides_the_placement_default(tmp_path):
    requests, _ = tag_claude.build_requests(CFG, [make_bank(tmp_path)], tag_claude.settings({}),
                                            effort="high", mode="place")
    assert requests[0]["params"]["output_config"] == {"effort": "high"}


def test_dry_run_prices_placement_without_sending(tmp_path, monkeypatch, capsys):
    bank = make_bank(tmp_path)
    monkeypatch.setattr(tag_claude, "load_config", lambda: CFG)
    monkeypatch.setattr(tag_claude, "iter_banks", lambda cfg: [("physics-p6", None)])
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: bank)
    monkeypatch.setattr(tag_claude, "make_client", lambda: pytest.fail("a dry run must not contact Claude"))
    tag_claude.submit(NS(mode="place", bank=None, retry_failed=False, effort=None, limit=None, max_usd=None,
                         dry_run=True, force=False))
    out = capsys.readouterr().out
    assert "2 questions to file under a section" in out and "Estimated cost" in out and "Dry run" in out


def test_nothing_to_place_sends_nothing(tmp_path, monkeypatch, capsys):
    bank = make_bank(tmp_path, with_section=("p6-1", "p6-2", "p6-3"))
    monkeypatch.setattr(tag_claude, "load_config", lambda: CFG)
    monkeypatch.setattr(tag_claude, "iter_banks", lambda cfg: [("physics-p6", None)])
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: bank)
    tag_claude.submit(NS(mode="place", bank=None, retry_failed=False, effort=None, limit=None, max_usd=None,
                         dry_run=False, force=False))
    assert "Nothing to place" in capsys.readouterr().out


# ---- saving answers ----

def test_apply_files_questions_and_saves_both_files(tmp_path, run_apply):
    item = NS(custom_id="place_physics-p6_p6-1_p6-2",
              result=reply(("p6-1", "1.4", "high", "Density"), ("p6-2", "3.2", "medium", "Mirror")))
    bank = run_apply([item])
    assert [(q["section"], q["chapter"]) for q in bank["questions"]] == [("1.4", 1), ("3.2", 3), ("1.4", 1)]
    saved = json.loads((tmp_path / "placements.json").read_text())
    assert saved["p6-2"]["status"] == "placed" and saved["p6-2"]["confidence"] == "medium"
    assert json.loads((tmp_path / "questions.json").read_text())["questions"][1]["section"] == "3.2"
    assert not (tmp_path / "tags.json").exists()           # placement must not touch the tag file


def test_apply_leaves_a_question_that_already_has_a_section(run_apply):
    item = NS(custom_id="place_physics-p6_p6-2_p6-3",
              result=reply(("p6-2", "3.2", "high", "x"), ("p6-3", "3.2", "high", "x")))   # p6-3 has 1.4 already
    bank = run_apply([item])
    assert [q["section"] for q in bank["questions"]] == [None, "3.2", "1.4"]


def test_apply_records_unplaced_and_bad_answers(run_apply):
    item = NS(custom_id="place_physics-p6_p6-1_p6-2",
              result=reply(("p6-1", None, "high", "Not in the syllabus"), ("p6-2", "9.9", "high", "x")))
    bank = run_apply([item])
    assert bank["placements"]["p6-1"]["status"] == "unplaced"
    assert bank["placements"]["p6-2"]["status"] == "retry"
    assert [q["section"] for q in bank["questions"]][:2] == [None, None]


def test_apply_leaves_questions_alone_when_a_request_errored(run_apply):
    errored = NS(custom_id="place_physics-p6_p6-1_p6-2", result=NS(type="expired"))
    bank = run_apply([errored])
    assert bank["placements"] == {} and [q["section"] for q in bank["questions"]][:2] == [None, None]


def test_apply_counts_a_refused_request_as_a_failed_attempt(run_apply):
    refused = NS(custom_id="place_physics-p6_p6-1_p6-2",
                 result=NS(type="errored", error=NS(error=NS(type="invalid_request_error", message="too big"))))
    bank = run_apply([refused])
    assert bank["placements"]["p6-1"]["status"] == "retry" and bank["placements"]["p6-1"]["attempts"] == 1


def test_a_mixed_batch_places_and_tags(tmp_path, monkeypatch):
    """One apply can hold placement and tagging results; each goes where it belongs."""
    bank = make_bank(tmp_path)
    bank["syllabus"] = {"objectives": [{"code": "1.4.1", "section": "1.4", "level": "core", "text": "x"}]}
    tagged = NS(custom_id="physics-p6_p6-3", result=reply(
        ("p6-3", "1.4", "high", "ignored")))        # not a valid tag answer: must count as a failed tag, not crash
    placed = NS(custom_id="place_physics-p6_p6-1_p6-2", result=reply(("p6-1", "1.4", "high", "x")))
    monkeypatch.setattr(tag_claude, "make_client", lambda: fake_client([placed, tagged]))
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: bank)
    monkeypatch.setattr(tag_claude, "load_json", lambda path, default=None: bank["syllabus"])
    monkeypatch.setattr(tag_claude, "load_config", lambda: {"gemini": {"max_attempts": 3}})
    tag_claude.apply(NS(batch="msgbatch_1"))
    assert bank["questions"][0]["section"] == "1.4"
    assert bank["tags"]["p6-3"]["status"] == "retry"
    assert (tmp_path / "placements.json").exists() and (tmp_path / "tags.json").exists()


def test_apply_places_questions_when_claude_adds_a_sentence_before_the_json(run_apply):
    """Run 48217406169: two of three requests were rejected because the JSON had a lead-in sentence."""
    good = reply(("p6-1", "1.4", "high", "Density"), ("p6-2", "3.2", "high", "Mirror"))
    good.message.content[0].text = "Looking at both experiments, here are the sections:\n\n" + good.message.content[0].text
    bank = run_apply([NS(custom_id="place_physics-p6_p6-1_p6-2", result=good)])
    assert [q["section"] for q in bank["questions"]][:2] == ["1.4", "3.2"]


def test_apply_reports_what_an_unreadable_answer_looked_like(run_apply, capsys):
    bad = reply()
    bad.message.content[0].text = "I could not read the page images."
    bank = run_apply([NS(custom_id="place_physics-p6_p6-1_p6-2", result=bad)])
    assert bank["placements"]["p6-1"]["status"] == "retry"
    assert "I could not read the page images." in capsys.readouterr().out


def test_apply_says_what_came_back_when_the_ids_do_not_match(run_apply, capsys):
    """Run 48218557125: answers parsed but 8 questions got none; the log must show what the reply held."""
    odd = reply(("278", "1.4", "high", "x"), ("279", "3.2", "high", "y"))     # ids without the "p6-" prefix
    run_apply([NS(custom_id="place_physics-p6_p6-1_p6-2", result=odd)])
    out = capsys.readouterr().out
    assert "no answer found for p6-1, p6-2" in out and "'278'" in out
