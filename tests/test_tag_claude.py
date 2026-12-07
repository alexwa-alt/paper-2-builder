"""tag_claude.py: request labels, and saving a batch's answers (no API calls: the client is faked)."""
import json
from types import SimpleNamespace as NS

import tag
import tag_claude


def make_bank(tmp_path):
    cfg_bank = {"id": "biology-p2", "kind": "mcq", "subject_name": "Biology", "code": "0610",
                "questions_per_request": 8, "syllabus": {}}
    img = tmp_path / "1.png"
    from PIL import Image
    Image.new("L", (40, 30), 255).save(img)
    questions = [{"id": f"q{i}", "chapter": 2, "section": "2.1", "answer": "B", "image": str(img),
                  "w_mm": 100, "h_mm": 50} for i in (1, 2)]
    syllabus = {"objectives": [{"code": f"2.1.{n}", "section": "2.1", "level": "core", "text": "x"}
                               for n in (1, 2, 3)]}
    return {"id": "biology-p2", "cfg": cfg_bank, "questions": questions,
            "sections": [{"code": "2.1", "title": "Cells"}, {"code": "2.2", "title": "Tissues"}],
            "chapter_titles": {2: "Cells"}, "tags": {}, "syllabus": syllabus,
            "paths": {"tags": tmp_path / "tags.json", "syllabus": tmp_path / "syllabus.json"}}


def test_custom_id_round_trip():
    batch = [{"id": "p4-12"}, {"id": "p4-13"}]
    cid = tag_claude.custom_id("biology-p4", batch)
    assert tag_claude.parse_custom_id(cid) == ("biology-p4", ["p4-12", "p4-13"])
    eight = [{"id": f"q{1400 + i}"} for i in range(8)]
    assert len(tag_claude.custom_id("chemistry-p2", eight)) <= 64


def test_apply_saves_valid_answers_and_counts_bad_ones(tmp_path, monkeypatch):
    bank = make_bank(tmp_path)
    (tmp_path / "syllabus.json").write_text(json.dumps(bank["syllabus"]))
    answer = {"results": [
        {"id": "q1", "subpoints": ["2.1.2"], "section_ok": True, "suggested_section": None,
         "type": "conceptual", "difficulty": 2, "text": "Which part of a cell ... A B C D"},
        {"id": "q2", "subpoints": ["9.9.9"], "section_ok": True, "type": "nonsense", "difficulty": 7, "text": ""},
    ]}
    usage = NS(input_tokens=1000, output_tokens=200, cache_read_input_tokens=0, cache_creation_input_tokens=0)
    msg = NS(model="claude-test", usage=usage,
             content=[NS(type="thinking"), NS(type="text", text="```json\n" + json.dumps(answer) + "\n```")])
    item = NS(custom_id="biology-p2_q1_q2", result=NS(type="succeeded", message=msg))

    class Client:
        class messages:
            class batches:
                @staticmethod
                def results(batch_id):
                    assert batch_id == "msgbatch_1"
                    return [item]

    monkeypatch.setattr(tag_claude, "make_client", lambda: Client)
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: bank)
    monkeypatch.setattr(tag_claude, "load_json", lambda path, default=None: bank["syllabus"])
    monkeypatch.setattr(tag, "mark_repeats", lambda q, t: 0)
    monkeypatch.setattr(tag_claude, "mark_repeats", lambda q, t: 0)
    tag_claude.apply(NS(batch="msgbatch_1"))

    saved = json.loads((tmp_path / "tags.json").read_text())
    assert saved["q1"]["status"] == "done" and saved["q1"]["subpoints"] == ["2.1.2"]
    assert saved["q1"]["model"] == "claude-test"
    assert saved["q2"]["status"] == "retry"


def test_split_by_size(monkeypatch):
    monkeypatch.setattr(tag_claude, "MAX_BATCH_BYTES", 100)
    reqs = [{"custom_id": "x", "params": {"pad": "a" * 40}} for _ in range(5)]
    groups = tag_claude.split_by_size(reqs)
    assert sum(len(g) for g in groups) == 5 and len(groups) > 1


def test_image_tokens_match_claude_tiles():
    assert tag_claude.image_tokens(28 * 10, 28 * 20) == 200
    assert tag_claude.image_tokens(1288, 2171) <= 4784          # capped, as Claude does


def test_large_pages_are_shrunk(tmp_path):
    from PIL import Image
    big = tmp_path / "page.png"
    Image.new("L", (1300, 2200), 255).save(big)
    _, size = tag_claude.image_block(big, 1200)
    assert max(size) == 1200
    _, size = tag_claude.image_block(big, 0)
    assert size == (1300, 2200)


def test_apply_results_accepts_a_bare_list(monkeypatch):
    # A fallback model once sent [...] instead of {"results": [...]} and crashed the scheduled run.
    monkeypatch.setattr(tag, "validate", lambda item, *a, **k: dict(item) if item.get("ok") else None)
    monkeypatch.setattr(tag, "record_failure", lambda tags, qid, why, n: tags.setdefault(qid, {"failed": why}))
    batch = [{"id": "q1"}, {"id": "q2"}]
    for result in ([{"id": "q1", "ok": True}], {"results": [{"id": "q1", "ok": True}]}):
        tags = {}
        assert tag.apply_results(result, batch, {"kind": "mcq", "valid_codes": set(), "valid_sections": set(),
                                                 "skills_allowed": [], "focus": "practical"},
                                 tags, "m", 3) == 1
        assert "failed" in tags["q2"] and tags["q1"]["model"] == "m"
    tags = {}
    assert tag.apply_results("nonsense", batch, {"kind": "mcq", "valid_codes": set(), "valid_sections": set(),
                                                 "skills_allowed": [], "focus": "practical"}, tags, "m", 3) == 0


def test_apply_saves_answers_for_questions_that_had_failed(tmp_path, monkeypatch):
    """--retry-failed sends failed questions; the save step reads the file again, where they still say failed."""
    bank = make_bank(tmp_path)
    bank["tags"] = {"q1": {"status": "failed", "attempts": 3, "error": "x"},
                    "q2": {"status": "done", "subpoints": ["2.1.1"], "text": "kept as it was"}}
    (tmp_path / "syllabus.json").write_text(json.dumps(bank["syllabus"]))
    answer = {"results": [
        {"id": q, "subpoints": ["2.1.2"], "section_ok": True, "suggested_section": None,
         "type": "conceptual", "difficulty": 2, "text": "Which part of a cell ... A B C D"} for q in ("q1", "q2")]}
    usage = NS(input_tokens=10, output_tokens=5, cache_read_input_tokens=0, cache_creation_input_tokens=0)
    msg = NS(model="claude-test", usage=usage, content=[NS(type="text", text=json.dumps(answer))])
    item = NS(custom_id="biology-p2_q1_q2", result=NS(type="succeeded", message=msg))

    class Client:
        class messages:
            class batches:
                @staticmethod
                def results(batch_id):
                    return [item]

    monkeypatch.setattr(tag_claude, "make_client", lambda: Client)
    monkeypatch.setattr(tag_claude, "load_bank", lambda cfg, bank_id: bank)
    monkeypatch.setattr(tag_claude, "load_json", lambda path, default=None: bank["syllabus"])
    monkeypatch.setattr(tag_claude, "mark_repeats", lambda q, t: 0)
    tag_claude.apply(NS(batch="msgbatch_1"))

    saved = json.loads((tmp_path / "tags.json").read_text())
    assert saved["q1"]["status"] == "done" and saved["q1"]["model"] == "claude-test"   # retried question saved
    assert saved["q2"]["text"] == "kept as it was"                                       # done one untouched
