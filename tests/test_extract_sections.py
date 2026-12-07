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


def _scan(pages, bank_id="physics-p4"):
    """Run scan_pdf on a tiny PDF: pages = [[(y, size, text), ...], ...]; returns {sn: section}."""
    import collections
    import pymupdf
    doc = pymupdf.open()
    for lines in pages:
        page = doc.new_page(width=595, height=842)
        for y, size, text in lines:
            page.insert_text((72, y), text, fontsize=size)
    cfg = load_config()
    review = collections.defaultdict(list)
    stats = {"pages": 0, "text_lines": 0, "sample": [], "sections": {}, "chapters": {}}
    raw, *_ = extract.scan_pdf(doc, cfg, get_bank(cfg, bank_id), review, stats)
    return {q["sn"]: q["section"] for q in raw}


def test_running_header_does_not_pull_questions_above_a_heading_into_the_next_section():
    got = _scan([
        [(40, 10, "CHAPTER 1. MOTION, FORCES AND ENERGY"), (100, 14.3, "1.5 Forces"),
         (130, 9, "65. 0625_w17_qp_42 Q: 2")],
        # the header names 1.6, but 1.6 only starts at y=600: question 66 above it still belongs to 1.5
        [(40, 10, "1.6. MOMENTUM"), (70, 9, "66. 0625_w17_qp_43 Q: 1"),
         (600, 14.3, "1.6 Momentum"), (640, 9, "67. 0625_w17_qp_43 Q: 2")],
    ])
    assert got == {65: "1.5", 66: "1.5", 67: "1.6"}


def test_running_header_still_files_a_page_that_shows_no_heading():
    got = _scan([
        [(40, 10, "CHAPTER 1. MOTION, FORCES AND ENERGY"), (100, 14.3, "1.5 Forces"),
         (130, 9, "65. 0625_w17_qp_42 Q: 2")],
        [(40, 10, "1.6. MOMENTUM"), (70, 9, "66. 0625_w17_qp_43 Q: 1")],       # new section, heading not found
    ])
    assert got[66] == "1.6"      # the header is used when the page has no heading of its own
    assert got[65] == "1.5"


def test_chapter_title_page_files_questions_in_a_topic_numbered_bank():
    got = _scan([
        [(40, 10, "CHAPTER 15. REPRODUCTION"), (70, 9, "164. 0610_s20_qp_42 Q: 2")],
        [(130, 20, "Chapter 16"), (180, 25, "Inheritance"), (300, 9, "165. 0610_s24_qp_43 Q: 3")],
    ], "biology-p4")
    assert got[165] == "16"
