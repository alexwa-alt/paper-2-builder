import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import ingest_mcq  # noqa: E402


def make_paper(tmp_path):
    doc = pymupdf.open()
    for first in (1, 3):
        page = doc.new_page(width=595, height=842)
        for n, y in ((first, 80), (first + 1, 400)):
            page.insert_text((52, y), str(n), fontsize=11)
            page.insert_text((74, y), "Which statement is correct?", fontsize=11)
            page.insert_text((74, y + 30), "A  one   B  two   C  three   D  four", fontsize=11)
        page.insert_text((50, 800), "© UCLES 2025", fontsize=8)
    return doc


def test_questions_are_found_by_their_margin_numbers(tmp_path):
    doc = make_paper(tmp_path)
    warn = []
    segs = ingest_mcq.split_paper(doc, 0, 1, warn, "x")
    assert sorted(segs) == [1, 2, 3, 4]
    assert warn == []
    # question 1 ends where question 2 begins, question 2 stops above the footer
    (pno, y0, y1), = segs[1]
    assert pno == 0 and y1 < 400
    (pno, y0, y1), = segs[2]
    assert y1 < 800


def test_a_stray_number_that_is_not_next_in_order_is_ignored(tmp_path):
    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    page.insert_text((52, 80), "1", fontsize=11)
    page.insert_text((74, 80), "Question text", fontsize=11)
    page.insert_text((52, 300), "0", fontsize=11)      # an axis label in the margin
    warn = []
    segs = ingest_mcq.split_paper(doc, 0, 0, warn, "x")
    assert sorted(segs) == [1]


def test_answer_key_is_read_from_the_mark_scheme_table(tmp_path):
    doc = pymupdf.open()
    page = doc.new_page()
    y = 60
    for n, letter in ((1, "C"), (2, "B"), (3, "D")):
        page.insert_text((60, y), str(n), fontsize=10)
        page.insert_text((200, y), letter, fontsize=10)
        page.insert_text((400, y), "1", fontsize=10)
        y += 20
    assert ingest_mcq.answer_key(doc, 0, 0) == {1: "C", 2: "B", 3: "D"}


# ---- Core and Extended share banks ----

def test_core_papers_get_the_core_tier_and_share_the_extended_banks():
    import common
    import ingest_papers
    assert common.parse_paper("0620_s25_qp_11")["level"] == "core"
    assert common.parse_paper("0620_s25_qp_22")["level"] == "extended"
    assert common.parse_paper("0620_s25_qp_33")["level"] == "core"
    assert common.parse_paper("0620_s25_qp_42")["level"] == "extended"
    assert common.parse_paper("0620_s25_qp_61")["level"] == "both"
    p2, p4, p6 = ({"code": "0620", "id": f"chemistry-{k}"} for k in ("p2", "p4", "p6"))
    assert [ingest_papers.wanted_paper(p2, f"0620_s25_qp_{n}") for n in (11, 22, 33, 42, 61)] == [True, True, False, False, False]
    assert [ingest_papers.wanted_paper(p4, f"0620_s25_qp_{n}") for n in (11, 22, 33, 42, 61)] == [False, False, True, True, False]
    assert [ingest_papers.wanted_paper(p6, f"0620_s25_qp_{n}") for n in (11, 42, 61)] == [False, False, True]
    assert not ingest_papers.wanted_paper(p2, "0610_s25_qp_21")      # another subject


def test_a_core_theory_question_matching_an_extended_one_is_marked_a_repeat(tmp_path, monkeypatch):
    import tag
    from PIL import Image
    img = tmp_path / "a.png"
    Image.new("L", (200, 100), 255).save(img)
    monkeypatch.setattr(tag, "SITE", tmp_path)
    page = {"image": "a.png", "w_mm": 100, "h_mm": 50}
    text = "Explain why the rate of reaction increases when the temperature is raised, using the particle model."
    qs = [{"id": "p4-1", "pages": [page], "levels": ["extended"]}, {"id": "p4-2", "pages": [page], "levels": ["core"]},
          {"id": "p4-3", "pages": [page], "levels": ["extended"]}]
    tags = {q["id"]: {"status": "done", "text": text, "marks": 6} for q in qs}
    assert tag.mark_repeats(qs, tags) == 1
    assert tags["p4-2"]["repeat_of"] == "p4-1"          # core copy points at the earlier question
    assert "repeat_of" not in tags["p4-3"]               # a same-tier re-sit is left alone


# ---- missing mark schemes ----

def test_unanswered_questions_are_counted_by_paper_and_reported(capsys, tmp_path, monkeypatch):
    questions = [{"id": "q1", "answer": "A", "refs": [{"paper": "p1", "q": 1, "answer": "A"}]},
                 {"id": "q2", "answer": None, "refs": [{"paper": "p2", "q": 1, "answer": None}]},
                 {"id": "q3", "answer": None, "refs": [{"paper": "p2", "q": 2, "answer": None}]}]
    assert ingest_mcq.unanswered_by_paper(questions) == {"p2": 2}
    summary = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))
    ingest_mcq.report_missing(["p2"], questions)
    out = capsys.readouterr().out
    assert "MISSING MARK SCHEMES" in out and "p2 (2)" in out and "NO mark scheme" in out
    assert "p2 (2)" in summary.read_text()
    ingest_mcq.report_missing([], [questions[0]])          # nothing missing: silent
    assert capsys.readouterr().out == ""


def test_a_mark_scheme_that_arrives_later_fills_in_only_missing_answers():
    q = {"id": "q1", "answer": None, "refs": [{"paper": "p1", "q": 3, "answer": None}, {"paper": "p2", "q": 9, "answer": None}]}
    assert ingest_mcq.fill_answer(q, "p1", 3, "C") is True
    assert q["answer"] == "C" and q["refs"][0]["answer"] == "C" and q["refs"][1]["answer"] is None
    assert ingest_mcq.fill_answer(q, "p1", 3, "D") is False and q["answer"] == "C"      # never overwrites an answer
    assert ingest_mcq.fill_answer({"id": "q2", "refs": []}, "p1", 1, None) is False       # no mark scheme: nothing to fill
