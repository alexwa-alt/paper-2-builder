"""Make alternatives (site/alternatives.js, and the version builder in site/paper.js): runs tests/alternatives_check.mjs,
which checks that up to three alternatives are always different from each other, that a seed gives the same versions
again, that fixed questions stay put, and the page counts of the PDF and Word files.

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
def test_alternative_versions():
    out = subprocess.run(["node", str(TESTS / "alternatives_check.mjs")], capture_output=True, text=True, timeout=300)
    assert out.stdout, out.stderr
    result = json.loads(out.stdout)
    assert not result["problems"], "\n".join(result["problems"])
