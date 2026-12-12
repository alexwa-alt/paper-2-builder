"""The structured-question audit (scripts/alternatives/structured_audit.py): which questions could be rewritten."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from alternatives import structured_audit as sa  # noqa: E402


def test_figure_kinds():
    assert sa.figure_kind("Circuit diagram: a battery in series with a lamp") == "circuit"
    assert sa.figure_kind("Distance-time graph for the car. x-axis: time / s") == "graph"
    assert sa.figure_kind("Blank graph grid. y-axis: current / A") == "graph"
    assert sa.figure_kind("A thermometer scale from -10 to 110 degrees C, labelled every 10") == "scale"
    assert sa.figure_kind("Photograph of a thermometer with a scale labelled in degrees") == "other"
    assert sa.figure_kind("Not to scale. A source next to a block of lead") == "other"
    assert sa.figure_kind("Full-scale diagram of a converging lens on a principal axis") == "other"
    assert sa.figure_kind("Diagram of a respirometer with a bung") == "other"


def test_classes():
    assert sa.classify({"figures": []})[0] == "A"
    assert sa.classify({"figures": [{"description": "Line graph. x-axis: time / s"}]})[0] == "B"
    assert sa.classify({"figures": [{"description": "Line graph. x-axis: time / s"}, {"description": "Drawing of a leaf"}]})[0] == "C"


def test_calculation_words():
    assert sa.has_calculation({"parts": [{"text": "Calculate the density."}]})
    assert not sa.has_calculation({"parts": [{"text": "Explain what is meant by mass."}]})


def test_real_banks_are_sorted_without_text():
    from common import iter_banks, load_config
    cfg = load_config()
    banks = [b for b, v in iter_banks(cfg) if v.get("kind") == "structured"]
    res = sa.audit(cfg, banks)
    assert res and all(sum(len(r["classes"][k]) for k in "ABC") > 0 for r in res.values())
    # ids only: the report must not carry question text
    assert all(isinstance(i, str) and len(i) < 20 for r in res.values() for ids in r["classes"].values() for i in ids)
