"""Kahoot export (site/kahoot.js): runs tests/kahoot_check.mjs, which checks which Paper 2 questions fit Kahoot's
limits (plain text, question 120 characters, answers 75, as in Kahoot's template), that nothing is ever cut short,
and the rows for the real Physics and Biology Paper 2 banks. It also writes a sample quiz into the template and
this test reads that file back with openpyxl to check Kahoot's layout is intact.

Needs Node.js and the libraries in tests/package.json (`npm ci --prefix tests`); the file check also needs openpyxl."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

TESTS = Path(__file__).parent


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
@pytest.mark.skipif(not (TESTS / "node_modules" / "jszip").exists(), reason="run `npm ci --prefix tests`")
def test_kahoot_rows_fit_kahoots_limits_and_file_matches_template(tmp_path):
    out_file = tmp_path / "quiz.xlsx"
    out = subprocess.run(["node", str(TESTS / "kahoot_check.mjs")], capture_output=True, text=True, timeout=120,
                         env={**__import__("os").environ, "KAHOOT_OUT": str(out_file)})
    assert out.stdout, out.stderr
    result = json.loads(out.stdout)
    assert not result["problems"], "\n".join(result["problems"][:30])

    openpyxl = pytest.importorskip("openpyxl")
    rows = json.loads(Path(str(out_file) + ".json").read_text())
    ws = openpyxl.load_workbook(out_file)["Sheet1"]
    # Kahoot's own layout is untouched: headers on row 8, question numbers in column A, dropdowns, notes, picture.
    assert [ws.cell(8, c).value for c in range(2, 9)] == [
        "Question - 120 max length", "Answer 1 - 75 max length", "Answer 2 - 75 max length",
        "Answer 3 - 75 max length", "Answer 4 - 75 max length", "Time limit", "Correct answer(s)"]
    assert ws["A9"].value == 1 and ws["A208"].value == 200
    assert "G9:G208" in [str(d.sqref) for d in ws.data_validations.dataValidation]
    assert ws["B3"].value.startswith("Add questions")
    assert len(ws._images) == 1
    # Our rows replace the example question and follow it down the sheet.
    for i, r in enumerate(rows):
        n = 9 + i
        assert ws.cell(n, 2).value == r["question"]
        assert [ws.cell(n, c).value for c in range(3, 7)] == r["answers"]
        assert ws.cell(n, 7).value == r["time"]
        assert str(ws.cell(n, 8).value) == str(r["correct"])
    assert ws.cell(9 + len(rows), 2).value is None
    assert ws.cell(9, 2).value.startswith("Is 5 < 6 &")      # special characters survive
