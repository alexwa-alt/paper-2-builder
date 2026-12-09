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
