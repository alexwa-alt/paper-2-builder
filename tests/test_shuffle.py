"""Shuffled copy ("Version B", site/paper.js): runs tests/shuffle_check.mjs, which checks the shuffle (nothing stays
in place, answer letters rarely line up, structured sections untouched) and the page counts of the PDFs it makes.
The Word version is checked in test_word.py.

Needs Node.js and the libraries in tests/package.json (run `npm ci --prefix tests` once)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

TESTS = Path(__file__).parent


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
@pytest.mark.skipif(not (TESTS / "node_modules" / "jspdf").exists(),
                    reason="run `npm ci --prefix tests` to install the docx and jsPDF libraries")
def test_shuffled_copy():
    out = subprocess.run(["node", str(TESTS / "shuffle_check.mjs")], capture_output=True, text=True, timeout=300)
    assert out.stdout, out.stderr
    result = json.loads(out.stdout)
    assert not result["problems"], "\n".join(result["problems"])


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
@pytest.mark.skipif(not (TESTS / "node_modules" / "jspdf").exists(),
                    reason="run `npm ci --prefix tests` to install the docx and jsPDF libraries")
def test_option_shuffling():
    """site/mcqtext.js: re-typeset questions get a new option order and answer letter, and the PDF and Word builders use them."""
    out = subprocess.run(["node", str(TESTS / "mcqtext_check.mjs")], capture_output=True, text=True, timeout=300)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout
