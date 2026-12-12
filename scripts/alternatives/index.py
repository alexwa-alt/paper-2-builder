"""The public list of structured questions that Make alternatives can rewrite: site/data/<bank>/alt_index.json = {"version": 1,
"questions": {id: fingerprint}}. Ids and fingerprints only (no question text), so it is safe in a public repository. The website uses
it to know which questions qualify and which variants in the (encrypted) variant bank belong to the question as it is now.

Regenerate after the question texts change (workflow 2c, or editing enriched.json):  python scripts/alternatives_index.py
tests/test_alternatives_structured_run.py fails if the checked-in files are out of date."""
import json
from pathlib import Path

from common import bank_paths, iter_banks, load_config, load_json

from . import methods
from . import structured_generate as sg


def build(cfg, bank):
    paths = bank_paths(cfg, bank)
    skip = {q["id"] for q in load_json(paths["questions"], {"questions": []})["questions"] if q.get("reserved") or q.get("generated")}
    skip |= methods.swap_ids(cfg, bank)     # "write a method" questions are swapped for other past questions with no AI
    out = {}
    for qid, rec in load_json(paths["data"] / "enriched.json", {}).items():
        prep = sg.prepare(rec)
        if prep and prep["class"] in sg.ELIGIBLE and qid not in skip:
            out[qid] = sg.fingerprint(prep)
    return {"version": 1, "questions": dict(sorted(out.items()))}


def path(cfg, bank):
    return bank_paths(cfg, bank)["data"] / "alt_index.json"


def banks(cfg):
    return [b for b in (cfg.get("alternatives") or {}).get("banks", []) if dict(iter_banks(cfg)).get(b, {}).get("kind") == "structured"]


def write_all(cfg=None):
    cfg = cfg or load_config()
    for bank in banks(cfg):
        p = path(cfg, bank)
        text = json.dumps(build(cfg, bank), indent=0, sort_keys=True) + "\n"
        if not p.exists() or p.read_text() != text:
            p.write_text(text)
        print(f"{bank}: {len(json.loads(text)['questions'])} questions -> {Path(p).name}")
