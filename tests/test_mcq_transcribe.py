"""scripts/mcq_transcribe.py: the rules that decide whether a re-typeset question is safe to print.
Two independent AI readings must agree; anything that needs a picture or depends on option order is left as its picture."""
import json

import mcq_transcribe as m

OLD = "Which quantity is a vector? A distance B speed C mass D force"


def new(**kw):
    base = {"stem": "Which quantity is a vector?", "options": {"A": "distance", "B": "speed", "C": "mass", "D": "force"},
            "stem_needs_picture": False, "options_need_picture": False}
    base.update(kw)
    return base


def test_parse_old_splits_one_line_and_many_lines():
    assert m.parse_old(OLD) == ("Which quantity is a vector?", ["distance", "speed", "mass", "force"])
    assert m.parse_old("Stem?\nA one\nB two\nC three\nD four")[1] == ["one", "two", "three", "four"]


def test_parse_old_refuses_pictures_tables_and_unclear_wording():
    assert m.parse_old("See [Diagram of a circuit] A 1 B 2 C 3 D 4") is None
    assert m.parse_old("Stem A x | y B 1 C 2 D 3") is None
    assert m.parse_old("No options here") is None
    assert m.parse_old("") is None
    assert m.parse_old("Is [H+] high? A yes B no C maybe D never") is not None       # a short chemical bracket is not a picture note


def test_two_matching_readings_are_safe():
    assert m.verify(OLD, new()) == (True, "")


def test_markup_and_formatting_differences_do_not_matter_but_numbers_do():
    old = "Which is water? A H2O B CO2 C m/s² D 10⁻³ s"
    ok = new(stem="Which is water?", options={"A": "H_{2}O", "B": "CO_{2}", "C": "m/s^{2}", "D": "10^{-3} s"})
    assert m.verify(old, ok)[0]
    assert not m.verify(old, new(stem="Which is water?", options={"A": "H_{2}O", "B": "CO_{2}", "C": "m/s^{2}", "D": "103 s"}))[0]
    assert m.norm("−5 °C.") == m.norm("-5 °C")


def test_a_difference_in_any_option_rejects_the_question():
    ok, why = m.verify(OLD, new(options={"A": "distance", "B": "speed", "C": "mass", "D": "forces"}))
    assert not ok and "options differ" in why
    ok, why = m.verify(OLD, new(stem="Which quantity is a scalar?"))
    assert not ok and "stem" in why


def test_pictures_tables_and_order_references_are_never_safe():
    assert m.verify(OLD, new(stem_needs_picture=True)) == (False, "stem needs a picture")
    assert m.verify(OLD, new(options_need_picture=True)) == (False, "options need a picture")
    assert not m.verify(OLD, new(options={"A": "[picture]", "B": "speed", "C": "mass", "D": "force"}))[0]
    for bad in ("A and B", "Both A and C", "all of the above", "none of the above", "the same as option B", "B, C and D", "point C"):
        assert m.order_dependent([bad]), bad
    for fine in ("A very small current", "a student", "force", "10 cm", "Ca^{2+}"):
        assert not m.order_dependent([fine]), fine
    ok, why = m.verify("Q? A x B A and B C z D w", new(stem="Q?", options={"A": "x", "B": "A and B", "C": "z", "D": "w"}))
    assert not ok and "refer" in why


def test_duplicate_or_missing_options_rejected():
    assert not m.verify(OLD, new(options={"A": "force", "B": "speed", "C": "mass", "D": "force"}))[0]
    assert not m.verify(OLD, new(options={"A": "distance", "B": "speed", "C": "mass"}))[0]
    assert not m.verify(OLD, {"error": "boom"})[0]
    assert not m.verify(OLD, new(stem=""))[0]


def test_needs_markup_flags_flat_formulas():
    assert m.needs_markup("H2O") and m.needs_markup("m/s^2") and m.needs_markup("Ca2+")
    assert not m.needs_markup("a ruler", "10 cm", "x = 3")


def test_results_are_saved_sorted_and_a_later_pass_clears_a_rejection(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "bank_dir", lambda key: tmp_path)
    m.save_results("physics-p2", {"q10": {"stem": "s", "options": list("abcd")}}, {"q2": "stem needs a picture"})
    m.save_results("physics-p2", {"q2": {"stem": "s", "options": list("abcd")}}, {})
    text = json.loads((tmp_path / m.TEXT_FILE).read_text())
    assert list(text) == ["q2", "q10"]
    assert json.loads((tmp_path / m.REJECT_FILE).read_text()) == {}


def test_real_banks_have_candidates_and_never_reserved_ones():
    for key in m.BANKS:
        _, qs, tags = m.load_bank(key)
        assert qs and tags, key
        assert not any(q.get("reserved") for q in qs), f"{key}: a reserved question is in the public bank"
