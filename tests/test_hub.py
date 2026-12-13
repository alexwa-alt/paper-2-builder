"""The staff home screen and the Review wizard (site/hub.js, site/wz-review.js): runs tests/hub_check.mjs, which checks
the Review wizard's screens and rules with the wizard step machine in Node: only banks with drafts are offered, the
share boxes appear only when splitting, a reviewer number above the total is refused, the last share is remembered,
and an empty pile explains itself."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_review_wizard_definition():
    script = Path(__file__).with_name("hub_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=60)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout)["problems"], out.stdout
