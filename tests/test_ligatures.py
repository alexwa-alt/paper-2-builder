"""Dropped-ligature repair: PDF text that lost "ff", "fi", "fl" glyphs ("Di usion", "Energy ow")."""
import json

import pytest

from common import fix_ligatures, ligature_suspects  # noqa: F401  (conftest puts scripts/ on the path)
from conftest import ROOT


@pytest.mark.parametrize("broken,fixed", [
    ("Di usion", "Diffusion"),
    ("Energy ow", "Energy flow"),
    ("Electromagnetic e ects", "Electromagnetic effects"),
    ("Genetic modi cation", "Genetic modification"),
    ("Concept and uses of classi cation systems", "Concept and uses of classification systems"),
    ("Flow of energy", "Flow of energy"),       # already fine: left alone
    ("Cations and anions", "Cations and anions"),
])
def test_fix_ligatures(broken, fixed):
    assert fix_ligatures(broken) == fixed


def test_suspects_flagged_but_real_text_is_not():
    assert ligature_suspects("Heat e xyz") == ["e xyz"]
    assert ligature_suspects("a very speci c idea ow") == ["c idea", "idea ow"]
    assert ligature_suspects("Energy flow in the cation test") == []


def test_no_dropped_ligatures_in_committed_topic_titles():
    for path in (ROOT / "site" / "data").glob("**/questions.json"):
        data = json.loads(path.read_text())
        titles = [s["title"] for s in data.get("sections", [])] + [c["title"] for c in data.get("chapters", [])]
        for t in titles:
            assert fix_ligatures(t) == t and not ligature_suspects(t), f"{path}: {t!r}"
