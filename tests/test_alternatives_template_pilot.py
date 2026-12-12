"""The template pilot's solver comparison: labels are matched however the solver writes them."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import alternatives_template_pilot as pil  # noqa: E402


def test_the_solvers_answer_is_found_whatever_the_label_style():
    answers = [NS(label="a(i)", answer="E = 68.6 J"), NS(label="(b)", answer="17 W")]
    assert pil.compare({"(a)(i)": 68.6, "(b)": 17.0}, answers) == {"(a)(i)": True, "(b)": True}
    assert pil.compare({"(b)": 25.0}, answers) == {"(b)": False}
    assert pil.compare({"(c)": 1.0}, answers) == {"(c)": False}
