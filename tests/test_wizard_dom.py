"""The wizard engine's page part (site/wizard.js open()): runs tests/wizard_dom_check.mjs in a real browser with
Playwright. It opens a demo wizard and checks the screens, error messages, Back/Next, skipped screens, saved progress
and resuming, a failing finish that can be retried, the "all done" screen, Escape, keyboard focus and a phone-width
layout. Skipped where Node or Playwright is not installed (the step logic is covered by test_wizard.py)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


def _have_playwright():
    if not shutil.which("node"):
        return False
    probe = subprocess.run(["node", "-e", "require('playwright')"], capture_output=True, text=True)
    return probe.returncode == 0


@pytest.mark.skipif(not _have_playwright(), reason="Node.js with Playwright is not installed")
def test_wizard_in_a_browser():
    script = Path(__file__).with_name("wizard_dom_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=240)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout


@pytest.mark.skipif(not _have_playwright(), reason="Node.js with Playwright is not installed")
def test_wizard_background_tasks_in_a_browser():
    """The status strip, the gate that waits for a job, out-of-date marking, resuming after Exit, the gate's escape and retry."""
    script = Path(__file__).with_name("wiztasks_dom_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=240)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout
