"""Paper length and time (site/timing.js): runs tests/timing_check.mjs.

Checks the real exam ratios (40 MCQ in 45 min, Paper 4 at 1.0 and Paper 6 at 1.5 minutes a mark), that a length
chosen on the site gives a size that takes about that long, and that mixed tests share the time sensibly.
"""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_timing_rules():
    script = Path(__file__).with_name("timing_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=60)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout
