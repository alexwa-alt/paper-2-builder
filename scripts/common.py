"""Shared helpers for the extraction and tagging scripts.

Also usable from the command line:
  python scripts/common.py asset biology-p6   # prints the release file name
  python scripts/common.py manifest           # rewrites site/data/manifest.json
"""
import json
import os
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
MANIFEST_FILE = SITE / "data" / "manifest.json"

PAPER_RE = re.compile(r"(\d{4})_([a-z])(\d{2})_qp_(\d{2})")


def to_16_grey(img):
    """A question image as 16-shade greyscale (mode "L", values 0, 17, 34 ... 255). Exam papers are black on white,
    so this is about a third of the size of a full render and looks the same (checked on fine graph grids). Still
    an ordinary greyscale PNG, so the PDF and Word exports read it like any other."""
    return img.convert("L").point(lambda v: min(255, round(v / 17) * 17))


# Allowed difference between the red, green and blue values for an image to count as "grey" (scanner/JPEG noise).
GREY_TOLERANCE = 24


def classify(img):
    """'done' (already 16 shades), 'convert', or a reason to skip."""
    import numpy as np          # imported here so the jobs that never touch pictures need neither numpy nor Pillow
    if img.mode in ("RGBA", "LA") or "transparency" in img.info:
        return "has transparency"
    if img.mode == "P":
        img = img.convert("RGB")
    if img.mode == "RGB":
        a = np.asarray(img, dtype=np.int16)
        if np.abs(a[..., 0] - a[..., 1]).max() > GREY_TOLERANCE or np.abs(a[..., 1] - a[..., 2]).max() > GREY_TOLERANCE:
            return "has colour"
        return "convert"
    if img.mode != "L":
        return f"unusual mode {img.mode}"
    levels = np.unique(np.asarray(img))
    return "done" if all(int(v) % 17 == 0 for v in levels) else "convert"


def png_16_grey(png_bytes):
    """PNG bytes of a picture as 16-shade greyscale (see to_16_grey), or the original bytes when it is already 16 shades, has
    colour or transparency that 16 greys would lose, or would not get smaller. Width and height never change."""
    import io
    from PIL import Image
    with Image.open(io.BytesIO(png_bytes)) as img:
        img.load()
        if classify(img) != "convert":
            return png_bytes
        out = io.BytesIO()
        to_16_grey(img).save(out, format="PNG", optimize=True)
    return out.getvalue() if out.tell() < len(png_bytes) else png_bytes


def load_config():
    with open(ROOT / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


# ---------------------------------------------------------------- subjects and banks
def iter_banks(cfg):
    """Yield (bank_id, bank) for every bank, in config order."""
    for skey in cfg["subjects"]:
        for bkey in cfg["subjects"][skey]["banks"]:
            yield f"{skey}-{bkey}", get_bank(cfg, f"{skey}-{bkey}")


def get_bank(cfg, bank_id):
    """A bank's settings plus its subject's name, code and syllabus."""
    if "-" not in bank_id:
        bank_id = f"physics-{bank_id}"          # old short names: p2, p6
    skey, bkey = bank_id.split("-", 1)
    try:
        subject = cfg["subjects"][skey]
        bank = dict(subject["banks"][bkey])
    except KeyError:
        ids = ", ".join(i for i, _ in iter_banks(cfg))
        sys.exit(f"Unknown bank {bank_id!r}. Choose from: {ids}")
    bank.update({"id": bank_id, "subject": skey, "subject_name": subject["name"],
                 "code": subject["code"], "data_root": subject["data_root"],
                 "syllabus": subject.get("syllabus", {})})
    return bank


def bank_paths(cfg, bank_id):
    """Where a bank's data and images live (all inside site/)."""
    b = get_bank(cfg, bank_id)
    data = SITE / b["data_dir"]
    return {
        "data": data,
        "images": SITE / b["image_dir"],
        "image_prefix": b["image_dir"].strip("/"),
        "questions": data / "questions.json",
        "tags": data / "tags.json",
        "placements": data / "placements.json",
        "review": data / "review.json",
        "syllabus": SITE / b["data_root"] / "syllabus.json",
    }


def write_manifest(cfg):
    """Tell the website which subjects and banks exist and which have questions."""
    subjects = []
    ai_structured = set(((cfg.get("generator") or {}).get("structured") or {}).get("banks") or [])
    for skey, s in cfg["subjects"].items():
        banks = []
        for bkey, b in s["banks"].items():
            bid = f"{skey}-{bkey}"
            banks.append({
                "key": bid, "label": b["label"], "kind": b["kind"],
                # Paper 4 holds Core (Paper 3) and Extended questions, so the site's name for it has no "(Extended)"
                "long": b["long"].replace(" (Extended)", "") if b["kind"] == "structured" else b["long"],
                "focus": b.get("focus", "practical" if b["kind"] == "structured" else None),
                "minutes_per_mark": b.get("minutes_per_mark"),
                "data": b["data_dir"],
                "available": (SITE / b["data_dir"] / "questions.json").exists(),
                # the staff tools can write questions for it with AI
                "ai": b["kind"] == "mcq" or bid in ai_structured,
                # its topics are numbered differently from the syllabus: AI questions are asked for by syllabus section
                **({"own_sections": True} if b.get("own_sections") else {}),
            })
        subjects.append({"key": skey, "name": s["name"], "code": s["code"],
                         "syllabus": f'{s["data_root"]}/syllabus.json', "banks": banks})
    save_json(MANIFEST_FILE, {"subjects": subjects, "skills": cfg.get("skills", {}),
                              "theory_types": cfg.get("theory_types", {})})


# ---------------------------------------------------------------- files
def load_json(path, default=None):
    path = Path(path)
    if not path.exists():
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, obj, compact=False):
    """Write JSON atomically so an interrupted run never leaves a broken file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        if compact:
            json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        else:
            json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


# ---------------------------------------------------------------- text
def norm(text):
    """Normalise extracted text: rejoin paper codes split around underscores."""
    text = re.sub(r"\s*_\s*", "_", text)
    text = re.sub(r"_([a-z])\s+(\d{2})_", r"_\1\2_", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_paper(code):
    """'0625_s20_qp_23' -> session, year, component, tier."""
    m = PAPER_RE.fullmatch(code)
    if not m:
        return None
    _, session, yy, comp = m.groups()
    # Papers 1 and 3 are the Core versions of 2 and 4; Paper 6 (alternative to practical) is sat by both tiers
    level = {"1": "core", "2": "extended", "3": "core", "4": "extended"}.get(comp[0], "both")
    return {
        "paper": code,
        "session": session,
        "year": 2000 + int(yy),
        "component": int(comp),
        "level": level,
    }


def section_ranges(bank_cfg):
    """Sections from a bank's contents page with their printed page ranges.
    Sections with no questions (same start page as the next) get an empty range.
    Returns [] when the bank has no contents page in the config."""
    secs = bank_cfg.get("sections") or []
    if not secs:
        return []
    last = bank_cfg.get("answers_start_page") or 10 ** 6
    last -= 1
    out = []
    for i, s in enumerate(secs):
        end = secs[i + 1]["start_page"] - 1 if i + 1 < len(secs) else last
        out.append({
            "code": s["code"],
            "title": s["title"],
            "chapter": int(s["code"].split(".")[0]),
            "start": s["start_page"],
            "end": end,
        })
    return out


# Where a JSON document plausibly begins: "{" then a quote, or "[" then a value. Prose like "[the diagram]" doesn't match.
_JSON_START = re.compile(r'\{\s*"|\[\s*[{\["\d-]')


def repair_json_text(text):
    """Fix the one slip seen in model answers: a missing closing quote after an "id" value, as in
    {"id": "p6-278, "section": "1.4"} (Claude workflow run 48218557125, in both requests that failed).
    Callers still check every id against the real question ids, so a wrong repair cannot misfile anything."""
    return re.sub(r'("id"\s*:\s*"[^",\n{}]*),(\s*"\w+"\s*:)', r'\1",\2', text)


def parse_json_text(text):
    """Parse a model response that should be JSON. Tolerates code fences, a sentence before or after the JSON
    (a model that is not thinking sometimes opens with "Here are the results:"), and a missing quote after an id.
    Only the JSON that starts where the first JSON-looking text starts is accepted, never a fragment found
    further in. Raises ValueError otherwise."""
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    try:
        return json.loads(text)
    except ValueError as first:
        error = first
    for attempt in (text, repair_json_text(text)):
        m = _JSON_START.search(attempt)
        if not m:
            continue
        try:
            value, _ = json.JSONDecoder().raw_decode(attempt, m.start())
        except ValueError:
            continue
        if isinstance(value, (dict, list)) and value:
            return value
    raise error


if __name__ == "__main__":
    cmd = sys.argv[1:2]
    if cmd == ["asset"] and len(sys.argv) == 3:
        print(get_bank(load_config(), sys.argv[2])["release_asset"])
    elif cmd == ["manifest"]:
        write_manifest(load_config())
        print(f"Wrote {MANIFEST_FILE.relative_to(ROOT)}")
    else:
        sys.exit(__doc__)


# --- Dropped ligatures -----------------------------------------------------------------------
# Some PDF fonts draw "ff", "fi", "fl", "ffi" and "ffl" as one joined glyph (a ligature) with no
# text behind it, so extraction silently loses it: "Diffusion" arrives as "Di usion", "flow" as "ow".
# The lost letters cannot be recovered in general, so fix_ligatures() repairs the words that turn up
# in science syllabuses and ligature_suspects() flags anything else that looks damaged for a human.
_LIGATURE_FIXES = {  # word with the gap -> repaired word (matched as a whole word, ignoring case)
    "di usion": "diffusion", "di use": "diffuse", "di uses": "diffuses", "di erent": "different",
    "di erence": "difference", "di erences": "differences", "di erentiation": "differentiation",
    "di cult": "difficult", "e ect": "effect", "e ects": "effects", "e ective": "effective",
    "e ector": "effector", "e ciency": "efficiency", "e cient": "efficient", "e uent": "effluent",
    "a ect": "affect", "a ects": "affects", "a ected": "affected", "su er": "suffer",
    "su cient": "sufficient", "insu cient": "insufficient", "o spring": "offspring",
    "tra c": "traffic", "classi cation": "classification", "classi ed": "classified",
    "modi cation": "modification", "modi ed": "modified", "speci c": "specific",
    "speci cally": "specifically", "identi cation": "identification", "identi ed": "identified",
    "signi cant": "significant", "puri cation": "purification", "bene t": "benefit",
    "bene ts": "benefits", "bene cial": "beneficial", "arti cial": "artificial",
    "in uence": "influence", "in uenza": "influenza", "in ammation": "inflammation",
    "re ex": "reflex", "re ect": "reflect", "re ected": "reflected", "re ection": "reflection",
    "con ict": "conflict", "exible": "flexible", "uorescent": "fluorescent",
    "uorine": "fluorine", "uoride": "fluoride",
}
# Tails that are never a word on their own, so "<word> ow" is safely rejoined as "<word> flow".
_FL_TAILS = {"ow": "flow", "ows": "flows", "owing": "flowing", "uid": "fluid", "uids": "fluids",
             "ower": "flower", "owers": "flowers", "owering": "flowering"}
_SHORT_WORDS = {"a", "an", "as", "at", "be", "by", "do", "go", "he", "i", "if", "in", "is", "it", "me", "my",
                "no", "of", "on", "or", "so", "to", "up", "us", "we", "am", "ph", "dna", "rna", "co", "de"}


def _keep_case(original, repaired):
    return repaired[:1].upper() + repaired[1:] if original[:1].isupper() else repaired


def fix_ligatures(text):
    """Repair the dropped-ligature words listed above, wherever they sit in `text`."""
    for broken, good in _LIGATURE_FIXES.items():
        pat = r"(?<![A-Za-z])" + re.escape(broken).replace(r"\ ", " ") + r"(?![A-Za-z])"
        text = re.sub(pat, lambda m, g=good: _keep_case(m.group(0), g), text, flags=re.I)
    # "Energy ow" -> "Energy flow": the tail is not a word, so only a preceding word is needed.
    # The first letter of the repaired word is in the tail's slot, so its case never changes.
    tails = "|".join(sorted(_FL_TAILS, key=len, reverse=True))
    return re.sub(r"(?<=[A-Za-z]) (" + tails + r")(?![A-Za-z])", lambda m: " " + _FL_TAILS[m.group(1)], text)


def ligature_suspects(text):
    """Pieces of `text` that still look like a dropped ligature, for the extraction report."""
    found = []
    for m in re.finditer(r"(?<![A-Za-z])([A-Za-z]+)(?= ([a-z]+)(?![A-Za-z]))", text):
        a, b = m.group(1), m.group(2)
        if len(a) <= 2 and a.islower() and a not in _SHORT_WORDS:
            found.append(f"{a} {b}")          # e.g. "e ects": a lone fragment before the gap
        elif b in _FL_TAILS or b in ("ects", "ect", "erent", "erence", "cult", "cient", "ciency"):
            found.append(f"{a} {b}")          # e.g. "modi cation": a fragment that is no word after it
    return found
