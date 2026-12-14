"""The "Build a test" wizard (site/wz-build.js), first stage: the quick draft with no AI.
- test_build_wizard_definition: the screens, defaults (Paper 2 = 0, Paper 4 = 40 marks, Paper 6 = 0), checks, and what the
  builder is asked for, in Node with a stand-in page (tests/buildwiz_check.mjs).
- test_build_wizard_in_a_browser: the real site in Chromium with a stand-in vault: subject, topics (waiting for the questions
  to load), sizes, the method question, and the paper arriving in the Your paper panel (tests/build_dom_check.mjs)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest


def _have_playwright():
    if not shutil.which("node"):
        return False
    return subprocess.run(["node", "-e", "require('playwright')"], capture_output=True, text=True).returncode == 0


def _run(name, timeout):
    out = subprocess.run(["node", str(Path(__file__).with_name(name))], capture_output=True, text=True, timeout=timeout)
    assert out.stdout, out.stderr
    assert not json.loads(out.stdout.strip().splitlines()[-1])["problems"], out.stdout


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_build_wizard_definition():
    _run("buildwiz_check.mjs", 60)


@pytest.mark.skipif(not _have_playwright(), reason="Node.js with Playwright is not installed")
def test_build_wizard_in_a_browser():
    _run("build_dom_check.mjs", 240)


@pytest.mark.skipif(not _have_playwright(), reason="Node.js with Playwright is not installed")
def test_topic_list_counts_every_paper_even_when_paper_6_is_showing():
    _run("topics_all_papers_dom_check.mjs", 240)


@pytest.mark.skipif(not _have_playwright(), reason="Node.js with Playwright is not installed")
def test_loading_screen_shows_until_the_site_has_started():
    _run("boot_dom_check.mjs", 240)
