"""extract.py: files questions by the book's chapter title pages, and ignores references the book got wrong."""
import extract
from common import load_config, get_bank


def test_chapter_title_line_starts_a_section_only_for_topic_numbered_banks():
    topics = {"15", "16", "17"}
    assert extract.chapter_opening("Chapter 16", topics) == "16"
    assert extract.chapter_opening("  Chapter 7 ", {"7"}) == "7"
    assert extract.chapter_opening("Chapter 16", {"1.1", "1.2"}) is None        # sections like 1.1: not used
    assert extract.chapter_opening("Chapter 21", topics) is None                # not one of the bank's topics
    assert extract.chapter_opening("CHAPTER 16. INHERITANCE", topics) is None   # the running header is read elsewhere
    assert extract.chapter_opening("Chapter 16 Inheritance", topics) is None
    assert extract.chapter_opening("Chapter 16", None) is None                  # no contents page in the config


def test_dropped_references_are_parsed_and_always_leave_one():
    dropped = extract.parse_dropped_refs({"drop_refs": ["0610_m17_qp_22 Q10"]})
    assert dropped == {("0610_m17_qp_22", 10)}
    assert extract.parse_dropped_refs({}) == set()
    refs = [{"paper": "0610_m17_qp_22", "q": 10, "answer": "B"}, {"paper": "0610_m17_qp_22", "q": 11, "answer": "D"}]
    kept, gone = extract.drop_wrong_refs(refs, dropped)
    assert [r["q"] for r in kept] == [11] and [r["q"] for r in gone] == [10]
    only = [refs[0]]
    assert extract.drop_wrong_refs(only, dropped) == (only, [])     # never drop the last reference


def test_biology_p4_contents_pages_are_in_order_and_match_the_title_pages():
    sections = get_bank(load_config(), "biology-p4")["sections"]
    pages = [s["start_page"] for s in sections]
    assert pages == sorted(pages) and len(set(pages)) == len(pages)
    start = {s["code"]: s["start_page"] for s in sections}
    assert start["16"] == 465 and start["20"] == 817      # "Chapter 16" and "Chapter 20" title pages in the PDF


def test_biology_p2_wrong_references_are_configured():
    bank = get_bank(load_config(), "biology-p2")
    assert extract.parse_dropped_refs(bank) == {("0610_m17_qp_22", 10), ("0610_s17_qp_21", 38)}
