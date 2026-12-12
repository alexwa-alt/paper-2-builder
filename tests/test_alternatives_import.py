"""Storing valid variants from earlier tests in the variant bank (scripts/alternatives/importer.py)."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import store  # noqa: E402
import vault  # noqa: E402
from alternatives import cache, importer, run  # noqa: E402
from common import load_config  # noqa: E402

pytest.importorskip("fitz")
KEY = vault.key_from_lock(vault.new_lock("a long staff password"), "a long staff password")


@pytest.fixture
def staff(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "STAFF", tmp_path / "data" / "staff")
    return tmp_path


def test_valid_structured_variants_are_stored_once_with_encrypted_pictures(staff):
    cfg = load_config()
    rows = importer.load_rows(ROOT / "pilot-reports" / "alternatives-figures-pilot4.json")
    stored, skipped = importer.store_variants(KEY, cfg, "physics-p4", rows, "m")
    assert stored > 5
    book = cache.load(KEY, "physics-p4")
    v = next(v for e in book["questions"].values() for v in e["variants"])
    assert v["structured"] and v["status"] == "unreviewed" and v["pages"] and v["ms"]
    png = vault.unseal(KEY, (store.STAFF.parent.parent / v["pages"][0]["image"]).read_bytes())
    assert png[:4] == b"\x89PNG"
    again, skipped2 = importer.store_variants(KEY, cfg, "physics-p4", rows, "m")
    assert again == 0 and skipped2.get("already in the bank", 0) == stored


def test_failed_or_disagreeing_variants_are_never_stored(staff):
    cfg = load_config()
    rows = importer.load_rows(ROOT / "pilot-reports" / "alternatives-figures-pilot4.json")
    for r in rows:
        for v in r["variants"]:
            v["solve"] = "disagree"
    assert importer.store_variants(KEY, cfg, "physics-p4", rows, "m")[0] == 0


def test_a_changed_question_is_skipped(staff):
    cfg = load_config()
    rows = importer.load_rows(ROOT / "pilot-reports" / "alternatives-figures-pilot4.json")
    for r in rows:
        for v in r["variants"]:
            v["base"] = "000000000000"
    stored, skipped = importer.store_variants(KEY, cfg, "physics-p4", rows, "m")
    assert stored == 0 and skipped.get("the question text has changed since", 0) > 0


def test_mcq_variants_are_stored(staff):
    cfg = load_config()
    rows = importer.load_rows(ROOT / "pilot-reports" / "alternatives-pilot3.json")
    stored, _ = importer.store_variants(KEY, cfg, "physics-p2", rows, "m")
    assert stored > 10
    assert all(v["status"] == "unreviewed" for e in cache.load(KEY, "physics-p2")["questions"].values() for v in e["variants"])


def test_merging_another_bank_adds_only_the_variants_this_one_lacks(staff):
    book = {"version": 1, "questions": {"q1": {"variants": [{"id": "a", "status": "approved"}]}}}
    cache.save(KEY, "physics-p4", book)
    other = {"version": 1, "questions": {"q1": {"variants": [{"id": "a", "status": "unreviewed"}, {"id": "b"}], "na": {"numbers": "x"}},
                                         "q2": {"variants": [{"id": "c"}]}}}
    assert importer.merge_book(KEY, "physics-p4", other) == 2
    got = cache.load(KEY, "physics-p4")["questions"]
    assert [v["id"] for v in got["q1"]["variants"]] == ["a", "b"]
    assert got["q1"]["variants"][0]["status"] == "approved"          # this bank's own record wins
    assert got["q1"]["na"] == {"numbers": "x"} and [v["id"] for v in got["q2"]["variants"]] == ["c"]
    assert importer.merge_book(KEY, "physics-p4", other) == 0         # again: nothing new
