"""End-of-unit tests (site/unittest.js): runs tests/unit_test_check.mjs on the real question banks.

For every unit and every test length on the site it checks: only that unit's questions, no repeats, the exact
number of questions (multiple choice) or the closest total of marks the unit's questions can make (structured),
every section covered where there is room, syllabus order, and a second version with no questions in common
unless the unit is too small.
"""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_unit_tests_are_balanced():
    script = Path(__file__).with_name("unit_test_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=600)
    assert out.stdout, out.stderr
    result = json.loads(out.stdout)
    assert result["summary"], "no question banks were found"
    assert not result["problems"], "\n".join(result["problems"])
