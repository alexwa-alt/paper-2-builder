"""textversion.py and the text stored with released AI questions (read by the AI paper builder)."""
import copy
import json
from pathlib import Path

import review_apply
import textversion

GOOD = json.loads((Path(__file__).parent / "data_p6_sample.json").read_text(encoding="utf-8"))


def test_text_version_has_the_enriched_shape():
    tv = textversion.text_version(GOOD)
    assert set(tv) == {"context", "tables", "figures", "parts", "mark_scheme", "concepts"}
    assert tv["tables"][0]["rows"][0][0] == "l / cm" and tv["tables"][0]["label"] == "Table 1"
    assert [p["label"] for p in tv["parts"]] == [p["label"] for p in GOOD["parts"]]
    assert [m["marks"] for m in tv["mark_scheme"]] == [p["marks"] for p in GOOD["parts"]]
    assert all(len(m["points"]) == m["marks"] for m in tv["mark_scheme"])


def test_figures_are_described_from_their_values():
    graph = {"kind": "graph", "x_label": "l / cm", "y_label": "T / s", "x_max": 100, "y_max": 2.5,
             "points": [[20, 0.9], [40, 1.3]], "line": "curve"}
    _, text = textversion.describe_figure(graph, 2)
    assert "T / s (y-axis, 0 to 2.5) against l / cm" in text and "(20, 0.9); (40, 1.3)" in text and "curve" in text
    _, circuit = textversion.describe_figure({"kind": "circuit", "supply": "battery", "series": ["switch", "ammeter"],
                                              "parallel": [["resistor R1"], ["lamp"]], "voltmeters": ["R1"]})
    assert "battery" in circuit and "switch, ammeter" in circuit and "parallel branch 2: lamp" in circuit
    _, scale = textversion.describe_figure({"kind": "scale", "instrument": "measuring_cylinder", "scale_min": 0,
                                            "scale_max": 50, "major_step": 10, "minor_per_major": 5, "reading": 23, "unit": "cm3"})
    assert "measuring cylinder" in scale and "reading of 23 cm3" in scale


def test_a_released_structured_entry_keeps_the_full_text(tmp_path, monkeypatch):
    cfg = review_apply.load_config()
    monkeypatch.setattr(review_apply, "bank_paths", lambda c, b: {"images": tmp_path, "image_prefix": "images/p6"})
    draft = dict(copy.deepcopy(GOOD), id="gen-p6-77", bank="physics-p6", section="1.1", chapter=1)
    entry = review_apply.released_entry(cfg, draft)
    assert entry["text_version"]["parts"][0]["text"] == GOOD["parts"][0]["text"].strip()
    assert len(entry["text_version"]["context"]) > 0


def test_a_released_mcq_text_includes_its_table(monkeypatch):
    cfg = review_apply.load_config()
    monkeypatch.setattr(review_apply.render, "save", lambda draft, image, dpi=200: (100, 50))
    draft = {"id": "gen-9", "bank": "physics-p2", "chapter": 1, "section": "1.1", "stem": "Which row is correct?",
             "options": ["a", "b", "c", "d"], "answer": "B", "level": "extended", "subpoints": ["1.1.1"], "difficulty": 2,
             "table": [["quantity", "unit"], ["speed", "m/s"]], "working": "", "explanation": "x"}
    entry = review_apply.draw_entry(cfg, draft)
    assert "quantity | unit" in entry["tag"]["text"] and "speed | m/s" in entry["tag"]["text"]
    assert entry["tag"]["text"].endswith("D d")
