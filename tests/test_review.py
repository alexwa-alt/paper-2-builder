"""The review queue's ordering (site/review.js): runs tests/review_check.mjs. Needs Node.js and the libraries in tests/package.json."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

TESTS = Path(__file__).parent


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
@pytest.mark.skipif(not (TESTS / "node_modules" / "jspdf").exists(), reason="run `npm ci --prefix tests` first")
def test_review_queue_order():
    out = subprocess.run(["node", str(TESTS / "review_check.mjs")], capture_output=True, text=True, timeout=120)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout
