"""enrich_claude.py: request labels, checking and saving a batch's answers, and comparing two pilots (no API calls)."""
import json
from types import SimpleNamespace as NS

import enrich_claude as ec

GOOD = {"context": "A student heats water.", "tables": [{"label": "Table 1.1", "rows": [["t / s", "T / C"], ["0", "20"]]}],
        "figures": [{"label": "Fig. 1.1", "description": "a graph of T against t, straight line"}],
        "parts": [{"label": "(a)", "marks": 2, "text": "State two sources of error."},
                  {"label": "(b)", "marks": 1, "text": "Calculate the rate."}],
        "mark_scheme": [{"label": "(a)", "marks": 2, "points": ["heat loss", "thermometer reading"]},
                        {"label": "(b)", "marks": 1, "points": ["0.5 C/s"]}],
        "concepts": ["specific heat capacity"]}


def test_label_round_trip():
    assert ec.split_label(ec.make_label("biology-p4", "p4-12")) == ("biology-p4", "p4-12")
    assert len(ec.make_label("chemistry-p6", "p6-1234")) <= 64


def test_check_entry_accepts_a_good_answer():
    entry, warnings = ec.check_entry(GOOD, "p6-1", tag_marks=3)
    assert warnings == [] and entry["parts"][0]["marks"] == 2 and entry["tables"][0]["rows"][1] == ["0", "20"]


def test_check_entry_warns_but_keeps_inconsistent_marks():
    bad = json.loads(json.dumps(GOOD))
    bad["mark_scheme"][0]["points"] = ["heat loss"]            # 2 marks, 1 point
    entry, warnings = ec.check_entry(bad, "p6-1", tag_marks=5)
    assert entry is not None
    assert any("tagged 5" in w for w in warnings)
    assert any("only 1 mark points" in n for n in entry["notes"]) and not any("mark points" in w for w in warnings)


def test_check_entry_warns_about_a_blank_label():
    bad = json.loads(json.dumps(GOOD))
    bad["parts"][0]["label"] = ""
    assert any("no label" in w for w in ec.check_entry(bad, "p6-1")[1])


def test_check_entry_keeps_a_zero_mark_lead_in():
    lead = json.loads(json.dumps(GOOD))
    lead["parts"].insert(0, {"label": "(a)", "marks": 0, "text": "State the type of emission that causes"})
    lead["parts"][1]["label"] = "(a)(i)"
    lead["mark_scheme"][0]["label"] = "(a)(i)"
    entry, warnings = ec.check_entry(lead, "p6-1", tag_marks=3)
    assert warnings == [] and entry["parts"][0]["marks"] == 0


def test_check_entry_refuses_unusable_answers():
    assert ec.check_entry("text", "p6-1")[0] is None
    assert ec.check_entry({"parts": []}, "p6-1")[0] is None
    assert ec.check_entry({"parts": [{"label": "(a)", "marks": 1, "text": " "}]}, "p6-1")[0] is None


def test_pilot_sample_is_stable_and_spread():
    qs = [{"id": f"q{i}"} for i in range(100)]
    a = ec.pilot_sample(qs, 5)
    assert a == ec.pilot_sample(qs, 5) and len(a) == 5 and a[0]["id"] == "q0" and a[-1]["id"] == "q80"
    assert len(ec.pilot_sample(qs[:3], 5)) == 3


def fake_client(items):
    class Client:
        class messages:
            class batches:
                @staticmethod
                def results(batch_id):
                    return items
    return Client


def test_apply_saves_to_the_variant_file(tmp_path, monkeypatch):
    bank = {"id": "physics-p6", "paths": {"data": tmp_path}, "tags": {"p6-1": {"marks": 3}}, "questions": [{"id": "p6-1"}]}
    usage = NS(input_tokens=2000, output_tokens=900, cache_read_input_tokens=0, cache_creation_input_tokens=0)
    msg = NS(model="claude-test", usage=usage, content=[NS(type="thinking"), NS(type="text", text=json.dumps(GOOD))])
    item = NS(custom_id=ec.make_label("physics-p6", "p6-1"), result=NS(type="succeeded", message=msg))
    failed = NS(custom_id=ec.make_label("physics-p6", "p6-2"), result=NS(type="expired"))
    monkeypatch.setattr(ec, "make_client", lambda: fake_client([item, failed]))
    monkeypatch.setattr(ec, "structured_banks", lambda cfg, only=None: [bank])
    ec.apply(NS(batch="msgbatch_1", variant="pilot-low", effort="low"))
    saved = json.loads((tmp_path / "enriched_pilot-low.json").read_text())
    assert list(saved) == ["p6-1"]
    e = saved["p6-1"]
    assert e["status"] == "done" and e["effort"] == "low" and e["tokens_out"] == 900 and e["model"] == "claude-test"
    assert not (tmp_path / "enriched.json").exists()


def test_compare_two_variants(tmp_path, monkeypatch, capsys):
    def entry(text, out):
        e = {**GOOD, "parts": [{"label": "(a)", "marks": 3, "text": text}], "mark_scheme": [],
             "tokens_in": 2000, "tokens_out": out, "warnings": [], "status": "done"}
        return e
    (tmp_path / "enriched_pilot-low.json").write_text(json.dumps({"p6-1": entry("State two sources of error.", 500)}))
    (tmp_path / "enriched_pilot-medium.json").write_text(json.dumps({"p6-1": entry("State two sources of errors.", 1500)}))
    monkeypatch.setattr(ec, "iter_banks", lambda cfg: [("physics-p6", {})])
    monkeypatch.setattr(ec, "bank_paths", lambda cfg, b: {"data": tmp_path})
    out = tmp_path / "report.md"
    ec.compare(NS(a="pilot-low", b="pilot-medium", show=3, out=str(out)))
    report = out.read_text()
    assert "1 questions read at both settings" in report and "500" in report and "1,500" in report


def test_apply_keeps_the_raw_reply_of_an_unparseable_answer(tmp_path, monkeypatch):
    bank = {"id": "physics-p6", "paths": {"data": tmp_path}, "tags": {}, "questions": [{"id": "p6-1"}]}
    usage = NS(input_tokens=2000, output_tokens=16000, cache_read_input_tokens=0, cache_creation_input_tokens=0)
    cut = '{"context": "A student", "parts": [{"label": "(a)", "marks": 1, "text": "Read the'      # cut off mid-answer
    msg = NS(model="claude-test", usage=usage, stop_reason="max_tokens", content=[NS(type="text", text=cut)])
    item = NS(custom_id=ec.make_label("physics-p6", "p6-1"), result=NS(type="succeeded", message=msg))
    monkeypatch.setattr(ec, "make_client", lambda: fake_client([item]))
    monkeypatch.setattr(ec, "structured_banks", lambda cfg, only=None: [bank])
    ec.apply(NS(batch="msgbatch_1", variant="", effort="low"))
    saved = json.loads((tmp_path / "enriched.json").read_text())["p6-1"]
    assert saved["status"] == "unusable" and saved["stop_reason"] == "max_tokens" and saved["raw"] == cut
    # an unusable entry is not "done", so the question is sent again, and compare skips it
    monkeypatch.setattr(ec, "load_json", lambda path, default=None: {"p6-1": saved})
    assert ec.pending({"questions": [{"id": "p6-1", "pages": [1]}], "paths": {"data": tmp_path}}, "") != []


def test_check_entry_drops_a_bare_heading_part_but_not_a_marked_empty_one():
    heading = json.loads(json.dumps(GOOD))
    heading["parts"].insert(1, {"label": "(a)(i)", "marks": 0, "text": ""})
    entry, _ = ec.check_entry(heading, "p6-1")
    assert [p["label"] for p in entry["parts"]] == ["(a)", "(b)"]
    marked = json.loads(json.dumps(GOOD))
    marked["parts"][0]["text"] = ""                       # 2 marks but no wording: still refused
    assert ec.check_entry(marked, "p6-1")[0] is None


def test_recheck_rescues_unusable_answers_and_moves_old_warnings(tmp_path, monkeypatch, capsys):
    raw = json.loads(json.dumps(GOOD))
    raw["parts"].insert(1, {"label": "(a)(i)", "marks": 0, "text": ""})
    bank = {"id": "physics-p6", "paths": {"data": tmp_path}, "tags": {"p6-1": {"marks": 3}}, "questions": [{"id": "p6-1"}, {"id": "p6-2"}]}
    old = {"p6-1": {"status": "unusable", "reason": "a part has no text", "model": "claude-test", "tokens_in": 10,
                    "tokens_out": 20, "raw": "```json\n" + json.dumps(raw) + "\n```"},
           "p6-2": {"status": "done", "parts": [], "warnings": ["(a): 2 marks but only 1 mark points", "no mark scheme text"]}}
    (tmp_path / "enriched.json").write_text(json.dumps(old))
    monkeypatch.setattr(ec, "structured_banks", lambda cfg, only=None: [bank])
    ec.recheck(NS(bank=None, variant="", effort="low"))
    saved = json.loads((tmp_path / "enriched.json").read_text())
    assert saved["p6-1"]["status"] == "done" and "raw" not in saved["p6-1"] and saved["p6-1"]["effort"] == "low"
    assert saved["p6-1"]["tokens_out"] == 20
    assert saved["p6-2"]["warnings"] == ["no mark scheme text"] and saved["p6-2"]["notes"] == ["(a): 2 marks but only 1 mark points"]
    assert "Rescued 1 unusable answers; 0 still unusable" in capsys.readouterr().out
    ec.recheck(NS(bank=None, variant="", effort="low"))      # safe to run again: nothing more to do
    assert "Rescued 0" in capsys.readouterr().out
