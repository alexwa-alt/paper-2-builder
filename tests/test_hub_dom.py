"""The staff home screen in the real site (site/hub.js, wz-review.js, app.js): runs tests/hub_dom_check.mjs, which
serves the site, swaps the password vault for a stand-in with a small fake draft bank, and drives it with Playwright:
students never see the screen; staff land on it after the password and on a device that remembered it; Browse leaves
it; the Review wizard opens Review mode on the chosen bank with the chosen share; Home brings it back; "straight to the
Question Bank next time" works; a linked bank skips it; logging out closes it. Skipped where Node or Playwright is
not installed."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


def _have_playwright():
    if not shutil.which("node"):
        return False
    return subprocess.run(["node", "-e", "require('playwright')"], capture_output=True).returncode == 0


@pytest.mark.skipif(not _have_playwright(), reason="Node.js with Playwright is not installed")
def test_staff_home_in_the_real_site():
    script = Path(__file__).with_name("hub_dom_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=300)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout
