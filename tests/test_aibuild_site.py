"""The website side of the AI paper builder (site/aibuild.js): runs tests/aibuild_check.mjs in Node."""
import shutil
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_aibuild_site_logic():
    script = Path(__file__).with_name("aibuild_check.mjs")
    out = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stdout + out.stderr
