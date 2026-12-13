"""The wizard engine (site/wizard.js): runs tests/wizard_check.mjs, which checks the step machine in Node: defaults,
checking each kind of field, going forward and back, skipping screens, and saved progress (including that progress
from an older version of a wizard, or an unknown step, is thrown away). The page part is checked by
tests/wizard_dom_check.mjs through test_wizard_dom.py."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_wizard_machine():
    script = Path(__file__).with_name("wizard_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=60)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_wizard_background_tasks():
    """The task manager (site/wiztasks.js): start, finish, fail, time out, go stale, resume, cost, using fake jobs and a fake clock."""
    script = Path(__file__).with_name("wiztasks_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=60)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout
