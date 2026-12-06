"""Where generated questions live.

  site/data/staff/lock.json    public: salt, iterations, password check, encrypted GitHub token (vault.py)
  site/data/staff/drafts/      ENCRYPTED draft bank, split into small files so that a save only rewrites the parts
                               it changes (encrypted files can't be stored by git as differences):
      meta.enc                   next id per bank, reasons teachers gave for rejecting or hiding questions, a log of
                                 runs (cost, tokens), the list of section files with their draft counts and content
                                 fingerprints (so the website can skip unchanged files), and which
                                 banks have private questions (save() must run after any change to private/),
                                 and receipts: what each "Send decisions" job did (the website reads its own)
      <bank>/<section>.enc       the drafts of one bank and syllabus section
  site/data/staff/drafts.enc   the older single-file draft bank: read if present and replaced by drafts/ on save
  site/data/staff/private/     ENCRYPTED questions teachers approved that students must not see:
      <bank>.enc                 entries shaped like generated.json ones, with status "reserved" (staff only, for
                                 unseen tests) or "hidden" (taken off the site)
      img/<bank>/<file>.enc      their images (PNG, encrypted)
  <bank data_dir>/generated.json   public: questions released to students (status "live"), in the same shape as
                                   questions.json entries plus explanation and their tags
  <bank image_dir>/gen/<file>.png  public: the released questions drawn as images (render.py)

Every JSON file above that is encrypted is gzip-compressed first (vault.seal_json).

Draft bank (decrypted, as load() returns it and save() takes it):
  {"version": 1,
   "banks": {"physics-p2": {"next": 7, "drafts": [draft, ...]}},
   "notes": [{"date", "bank", "reason", "stem"}],      # newest last, at most MAX_NOTES
   "runs":  [{"date", "bank", "engine", "asked", "drafted", "calls", "usd", "input", "output"}],
   "receipts": [{"ticket", "date", "applied": ["bank/id"], "skipped": [{"key": "bank/id", "why"}]}]}  # newest last
A draft is a GenMCQ or structured question (schema.py) as a dict plus id, bank, section, chapter, engine, model and
created.
"""
import base64
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import SITE, bank_paths, load_json, save_json  # noqa: E402

import vault  # noqa: E402

SITE_DIR = SITE                         # site-relative image paths are resolved from here
STAFF = SITE / "data" / "staff"
LOCK = STAFF / "lock.json"
PRIVATE_URL = "data/staff/private"      # the private folder as the website sees it (relative to site/)
MAX_NOTES = 30
MAX_RUNS = 200
MAX_RECEIPTS = 300


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def empty():
    return {"version": 1, "banks": {}, "notes": [], "runs": [], "receipts": []}


def load_lock():
    lock = load_json(LOCK)
    if not lock:
        raise SystemExit("site/data/staff/lock.json is missing: run the workflow '0. Set up staff tools' first (README).")
    return lock


# ---------------------------------------------------------------- encrypted files
def canonical(obj):
    return json.loads(json.dumps(obj, ensure_ascii=False))


def write_sealed(key, path, obj):
    """Encrypt obj into path, unless the file already holds exactly this content (so git sees no change).
    Returns True if the file was written."""
    path = Path(path)
    if path.exists():
        try:
            if vault.unseal_json(key, path.read_bytes()) == canonical(obj):
                return False
        except Exception:  # noqa: BLE001 - another password or a damaged file: write it again
            pass
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(vault.seal_json(key, obj))
    tmp.replace(path)
    return True


def read_sealed(key, path, default=None):
    path = Path(path)
    return vault.unseal_json(key, path.read_bytes()) if path.exists() else default


# ---------------------------------------------------------------- draft bank
def legacy_path():
    return STAFF / "drafts.enc"


def drafts_dir():
    return STAFF / "drafts"


def section_file(section):
    return re.sub(r"[^A-Za-z0-9.-]", "_", str(section or "")) or "none"


def id_number(draft):
    m = re.search(r"(\d+)$", str(draft.get("id", "")))
    return int(m.group(1)) if m else 0


def load(key):
    """The whole draft bank, from drafts/ and (if it is still there) the older drafts.enc."""
    data = empty()
    ddir = drafts_dir()
    meta = read_sealed(key, ddir / "meta.enc")
    if meta:
        data["notes"], data["runs"] = meta.get("notes") or [], meta.get("runs") or []
        data["receipts"] = meta.get("receipts") or []
        for bank_id, n in (meta.get("next") or {}).items():
            bank_store(data, bank_id)["next"] = int(n)
    if ddir.exists():
        for f in sorted(ddir.glob("*/*.enc")):
            bank_store(data, f.parent.name)["drafts"].extend(read_sealed(key, f, {}).get("drafts") or [])
    old = legacy_path()
    if old.exists():
        legacy = vault.unseal_json(key, old.read_bytes())
        data["notes"] = (legacy.get("notes") or []) + data["notes"]
        data["runs"] = (legacy.get("runs") or []) + data["runs"]
        for bank_id, b in (legacy.get("banks") or {}).items():
            mine = bank_store(data, bank_id)
            mine["next"] = max(mine["next"], int(b.get("next") or 1))
            have = {d["id"] for d in mine["drafts"]}
            mine["drafts"].extend(d for d in b.get("drafts") or [] if d.get("id") not in have)
    for b in data["banks"].values():
        b["drafts"].sort(key=id_number)
    return data


def save(key, data):
    """Write the draft bank as small files, rewriting only those whose content changed."""
    data["notes"] = data["notes"][-MAX_NOTES:]
    data["runs"] = data["runs"][-MAX_RUNS:]
    data["receipts"] = data.get("receipts", [])[-MAX_RECEIPTS:]
    ddir = drafts_dir()
    files, counts, hashes = {}, {}, {}
    keep = set()
    for bank_id, b in sorted(data["banks"].items()):
        by_section = {}
        for d in b["drafts"]:
            by_section.setdefault(section_file(d.get("section")), []).append(d)
        for name, drafts in by_section.items():
            path = ddir / bank_id / f"{name}.enc"
            content = {"drafts": sorted(drafts, key=id_number)}
            write_sealed(key, path, content)
            keep.add(path)
            hashes.setdefault(bank_id, {})[name] = content_hash(content)
        files[bank_id] = sorted(by_section)
        counts[bank_id] = len(b["drafts"])
    if ddir.exists():
        for f in ddir.glob("*/*.enc"):
            if f not in keep:
                f.unlink()
        for d in ddir.iterdir():
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()
    meta = {"version": 2, "next": {k: b["next"] for k, b in sorted(data["banks"].items())},
            "notes": data["notes"], "runs": data["runs"], "receipts": data["receipts"], "files": files, "hashes": hashes, "counts": counts,
            "private": private_banks()}         # so the website only asks for private files that exist
    write_sealed(key, ddir / "meta.enc", meta)
    if legacy_path().exists():
        legacy_path().unlink()


def content_hash(obj):
    """A short fingerprint of a section file's content, so the website only downloads the files that changed."""
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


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


# ---------------------------------------------------------------- private (reserved and hidden) questions
def private_path(bank_id):
    return STAFF / "private" / f"{bank_id}.enc"


def load_private(key, bank_id):
    return read_sealed(key, private_path(bank_id)) or {"bank": bank_id, "questions": []}


def save_private(key, bank_id, data):
    path = private_path(bank_id)
    if not data["questions"]:
        if path.exists():
            path.unlink()
        return
    data["bank"] = bank_id
    write_sealed(key, path, data)


def private_banks():
    folder = STAFF / "private"
    return sorted(p.stem for p in folder.glob("*.enc")) if folder.exists() else []


def entry_images(entry):
    """Every image of a generated.json-style entry, as the dicts that hold its "image" path."""
    if entry.get("pages"):
        return list(entry["pages"]) + list(entry.get("ms") or [])
    return [entry] if entry.get("image") else []


def site_file(rel):
    """A site-relative path (as the website uses it) on disk. Private files always live under STAFF/private."""
    if rel.startswith(PRIVATE_URL + "/"):
        return STAFF / "private" / rel[len(PRIVATE_URL) + 1:]
    return SITE_DIR / rel


def private_image_url(bank_id, name):
    return f"{PRIVATE_URL}/img/{bank_id}/{name}.enc"


def to_private(key, bank_id, entry, status):
    """Encrypt an entry's public images into the private folder, delete the public ones and point the entry at the
    encrypted copies. Returns the entry (changed in place)."""
    for img in entry_images(entry):
        if img["image"].endswith(".enc"):
            continue
        src = site_file(img["image"])
        url = private_image_url(bank_id, Path(img["image"]).name)
        dest = site_file(url)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.exists():
            dest.write_bytes(vault.seal(key, src.read_bytes()))
            src.unlink()
        img["public_image"] = img["image"]
        img["image"] = url
    entry["status"] = status
    return entry


def to_public(key, entry):
    """Decrypt an entry's private images back to their public places and make it live again."""
    for img in entry_images(entry):
        if not img["image"].endswith(".enc"):
            continue
        src = site_file(img["image"])
        public = img.pop("public_image")
        dest = site_file(public)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(vault.unseal(key, src.read_bytes()))
        src.unlink()
        img["image"] = public
    entry["status"] = "live"
    return entry


def delete_private_images(entry):
    for img in entry_images(entry):
        if img["image"].endswith(".enc"):
            site_file(img["image"]).unlink(missing_ok=True)


def move_hidden(cfg, key, bank_ids):
    """Move any question still marked "hidden" in a public generated.json into the encrypted private store (questions
    hidden before private storage existed). Safe to run any number of times. Returns how many were moved."""
    moved = 0
    for bank_id in bank_ids:
        gen = load_generated(cfg, bank_id)
        hidden = [q for q in gen["questions"] if q.get("status") == "hidden"]
        if not hidden:
            continue
        priv = load_private(key, bank_id)
        for q in hidden:
            to_private(key, bank_id, q, "hidden")
            priv["questions"] = [x for x in priv["questions"] if x["id"] != q["id"]] + [q]
        gen["questions"] = [q for q in gen["questions"] if q.get("status") != "hidden"]
        save_private(key, bank_id, priv)
        save_generated(cfg, bank_id, gen)
        moved += len(hidden)
    return moved


def reencrypt_private(old_key, new_key):
    """After a password change: encrypt every private file and image again with the new key."""
    folder = STAFF / "private"
    if not folder.exists():
        return 0
    n = 0
    for f in sorted(folder.glob("*.enc")):
        f.write_bytes(vault.seal_json(new_key, vault.unseal_json(old_key, f.read_bytes())))
        n += 1
    for f in sorted(folder.glob("img/*/*.enc")):
        f.write_bytes(vault.seal(new_key, vault.unseal(old_key, f.read_bytes())))
    return n


def runs_today(data, today=None):
    today = today or datetime.date.today().isoformat()
    return [r for r in data["runs"] if str(r.get("date", "")).startswith(today) and not r.get("fill")]


def b64(b):
    return base64.b64encode(b).decode()
