"""Chemistry has no past papers: its Paper 2 bank holds only AI-written questions (ai_only in config.yaml)."""
import random
import re
from collections import defaultdict

import context
import generate
import store
import syllabus_from_pdf
from common import ROOT, load_config
from conftest import FakeEngine, mcq

CHEM = mcq(stem="Which gas turns limewater milky?", options=["oxygen", "hydrogen", "carbon dioxide", "chlorine"],
           answer="C", subpoints=["12.5.3"], explanation="Carbon dioxide forms insoluble calcium carbonate; the "
           "others do not react with limewater in this way.")


def test_syllabus_read_from_pdf():
    chapters, sections, objectives = syllabus_from_pdf.read(ROOT / "input" / "chemistry_syllabus.pdf")
    assert [c["num"] for c in chapters] == list(range(1, 13))
    assert len(sections) == 49 and len({s["code"] for s in sections}) == 49
    assert len(objectives) == 252
    numbers = defaultdict(list)
    for o in objectives:
        numbers[o["section"]].append(int(o["code"].split(".")[2]))
    assert all(sorted(v) == list(range(1, len(v) + 1)) for v in numbers.values())   # no point missed or merged
    assert not any(re.search(r"(?:\b[A-Z]\b ){5,}", o["text"]) for o in objectives)


def test_empty_bank_can_generate(chemistry_p2_empty):
    """A bank with no past papers (the way Chemistry started) can still be written for. Chemistry now holds real
    papers, so the test empties the loaded data to stand in for a bank that has none."""
    cfg = load_config()
    cfg["subjects"]["chemistry"]["banks"]["p2"]["ai_only"] = True
    data = context.load_bank_data(cfg, "chemistry-p2")
    data["questions"] = []
    writer = FakeEngine([{"questions": [CHEM]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}])
    request = {"bank": "chemistry-p2", "count": 1, "section": "12.5"}
    drafts, _ = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(1))
    assert len(drafts) == 1 and drafts[0]["bank"] == "chemistry-p2"
    assert "EXAMPLE QUESTIONS" not in writer.sent[0]["contents"][1]       # nothing to show yet


def test_approved_questions_become_examples(chemistry_p2_empty):
    cfg = load_config()
    data = context.load_bank_data(cfg, "chemistry-p2")
    target = context.choose_targets(data, {"section": "12.5"}, rng=random.Random(1))
    approved = [{"status": "live", "section": "12.5", "tag": {"text": "Which gas relights a glowing splint?",
                                                              "subpoints": ["12.5.3"]}},
                {"status": "hidden", "section": "12.5", "tag": {"text": "hidden one", "subpoints": ["12.5.3"]}}]
    assert context.examples_for(data, target, 4, random.Random(1), approved) == ["Which gas relights a glowing splint?"]
