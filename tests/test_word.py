"""Word export (site/word.js): runs tests/word_check.mjs, which builds .docx files from small sample papers
(Paper 2, Paper 4, a mixed test, with and without cover, answer key and references) and checks the pictures,
headings, Word sections and cover wording inside them.

Needs Node.js and the libraries in tests/package.json (run `npm ci --prefix tests` once)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

TESTS = Path(__file__).parent


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
@pytest.mark.skipif(not (TESTS / "node_modules" / "docx").exists(),
                    reason="run `npm ci --prefix tests` to install the docx and jsPDF libraries")
def test_word_files_have_the_right_contents():
    out = subprocess.run(["node", str(TESTS / "word_check.mjs")], capture_output=True, text=True, timeout=300)
    assert out.stdout, out.stderr
    result = json.loads(out.stdout)
    assert result["summary"], "no Word files were built"
    assert not result["problems"], "\n".join(result["problems"])
