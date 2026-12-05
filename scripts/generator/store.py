"""Where generated questions live.

  site/data/staff/lock.json    public: salt, iterations, password check, encrypted GitHub token (vault.py)
  site/data/staff/drafts.enc   ENCRYPTED: the draft bank (questions waiting for a teacher), reasons teachers gave
                               for rejecting or hiding questions, and a log of runs (cost, tokens). Text only.
  <bank data_dir>/generated.json   public: questions a teacher approved, in the same shape as questions.json
                                   entries plus status (live/hidden), explanation and their tags
  <bank image_dir>/gen/<id>.png    public: the approved question drawn as an image (render.py)

Draft bank (decrypted):
  {"version": 1,
   "banks": {"physics-p2": {"next": 7, "drafts": [draft, ...]}},
   "notes": [{"date", "bank", "reason", "stem"}],      # newest last, at most MAX_NOTES
   "runs":  [{"date", "bank", "engine", "asked", "drafted", "calls", "usd", "input", "output"}]}
A draft is a GenMCQ (schema.py) as a dict plus id, bank, section, chapter, engine, model and created.
"""
import base64
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import SITE, bank_paths, load_json, save_json  # noqa: E402

import vault  # noqa: E402

STAFF = SITE / "data" / "staff"
LOCK = STAFF / "lock.json"
DRAFTS = STAFF / "drafts.enc"
MAX_NOTES = 30
MAX_RUNS = 200


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def empty():
    return {"version": 1, "banks": {}, "notes": [], "runs": []}


def load_lock():
    lock = load_json(LOCK)
    if not lock:
        raise SystemExit("site/data/staff/lock.json is missing: run the workflow '0. Set up staff tools' first (README).")
    return lock


def load(key, path=None):
    path = Path(path or DRAFTS)
    if not path.exists():
        return empty()
    data = json.loads(vault.unseal(key, path.read_bytes()))
    for k, v in empty().items():
        data.setdefault(k, v)
    return data


def save(key, data, path=None):
    data["notes"] = data["notes"][-MAX_NOTES:]
    data["runs"] = data["runs"][-MAX_RUNS:]
    path = Path(path or DRAFTS)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(vault.seal(key, json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()))
    tmp.replace(path)


def bank_store(data, bank_id):
    return data["banks"].setdefault(bank_id, {"next": 1, "drafts": []})


def new_id(data, bank_id):
    b = bank_store(data, bank_id)
    n = b["next"]
    b["next"] = n + 1
    return f"gen-{n:04d}"


# ---------------------------------------------------------------- released (public) questions
def generated_path(cfg, bank_id):
    return bank_paths(cfg, bank_id)["data"] / "generated.json"


def load_generated(cfg, bank_id):
    return load_json(generated_path(cfg, bank_id), None) or {"bank": bank_id, "questions": []}


def save_generated(cfg, bank_id, data):
    data["updated"] = now()
    save_json(generated_path(cfg, bank_id), data)


def runs_today(data, today=None):
    today = today or datetime.date.today().isoformat()
    return [r for r in data["runs"] if str(r.get("date", "")).startswith(today) and not r.get("fill")]


def b64(b):
    return base64.b64encode(b).decode()
