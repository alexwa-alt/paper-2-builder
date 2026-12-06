"""Kahoot export (site/kahoot.js): runs tests/kahoot_check.mjs, which checks which Paper 2 questions fit Kahoot's
limits (plain text, question 95 characters, answers 60), that nothing is ever cut short, and the rows for the real
Physics and Biology Paper 2 banks."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_kahoot_rows_fit_kahoots_limits():
    out = subprocess.run(["node", str(Path(__file__).with_name("kahoot_check.mjs"))],
                         capture_output=True, text=True, timeout=120)
    assert out.stdout, out.stderr
    result = json.loads(out.stdout)
    assert not result["problems"], "\n".join(result["problems"][:30])
