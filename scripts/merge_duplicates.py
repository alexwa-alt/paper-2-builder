"""Merge duplicate multiple-choice questions into one question that lists every paper it appeared in.

Many Cambridge questions are printed more than once: the same question is in the Core paper and the Extended paper of a
session, and some are reused in later sessions. The older banks already hold such repeats as ONE question with several
"refs" (one per paper). This script does the same for repeats that were imported as separate questions.

Two questions are merged only when ALL of these agree (so nothing is merged on a guess):
  * the transcribed text, including the answer options, is identical (ignoring case and punctuation);
  * the answer letter is the same;
  * they sit in the same topic section;
  * the two question images look the same: either extract.visually_identical (the import's own check) or, for copies
    scanned at a different size, a scaled comparison (same_picture_scaled): no diagram in either, or the diagrams match.
The lowest id is kept. Its refs gain the other questions' refs (so every paper still shows), its levels become the
union (Core + Extended) and the other questions are removed with their tags, placements and image files.

Usage:
  python scripts/merge_duplicates.py --bank chemistry-p2            # report only
  python scripts/merge_duplicates.py --bank chemistry-p2 --apply    # make the change
"""
import argparse
import os
import re
import sys

import numpy as np
from PIL import Image

from common import bank_paths, get_bank, load_config, load_json, save_json, write_manifest

TOKEN = re.compile(r"[a-z0-9]+")
MIN_CHARS = 25


# ---------------------------------------------------------------- comparing pictures that are scaled differently
# Older images are about 20% smaller than newer ones and the newer ones carry the question number, so a pixel-for-pixel
# match fails even for the same question. The text is already known to be identical, so what could still differ is a
# DIAGRAM (or table). So: bring both images to the same text size, call any band of ink much taller than a line of
# text a "graphic", and require (a) neither image has a graphic, or (b) the graphics match when scaled.
GRAPHIC_TIMES_LINE = 2.2      # a band this many times taller than the median text line is a graphic
SCALED_MAX_DIFF = 0.02        # fraction of a graphic's ink allowed to differ after scaling


def _ink(path):
    """Boolean ink array, cropped to the ink, with a lone question number at the left removed."""
    a = np.asarray(Image.open(path).convert("L")) < 160
    xs = np.where(a.any(axis=0))[0]
    a = a[:, xs[0]:]
    cols = a.any(axis=0)
    x = int(np.argmin(cols)) if not cols.all() else len(cols)       # width of the leading ink
    g = x
    while g < len(cols) and not cols[g]:
        g += 1
    if 0 < x < 30 and g - x >= 25 and g < len(cols):                # a short mark, then a clear gap: the number
        a = a[:, g:]
    ys, xs = np.where(a.any(axis=1))[0], np.where(a.any(axis=0))[0]
    return a[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]


def _bands(a):
    rows, out, y = a.any(axis=1), [], 0
    while y < len(rows):
        if rows[y]:
            start = y
            while y < len(rows) and rows[y]:
                y += 1
            out.append((start, y))
        else:
            y += 1
    return out


def _graphics(path):
    a = _ink(path)
    bands = _bands(a)
    line = float(np.median([e - s for s, e in bands]))
    return a, line, [(s, e) for s, e in bands if e - s > GRAPHIC_TIMES_LINE * line]


def _normalised(a, line, s, e, target=30.0):
    c = a[s:e]
    xs = np.where(c.any(axis=0))[0]
    c = c[:, xs[0]:xs[-1] + 1]
    k = target / line
    im = Image.fromarray((~c * 255).astype("uint8")).resize(
        (max(1, round(c.shape[1] * k)), max(1, round((e - s) * k))), Image.LANCZOS)
    return np.asarray(im) < 170


def _grow(a, times=2):
    for _ in range(times):
        p = np.pad(a, 1)
        h, w = a.shape
        a = np.logical_or.reduce([p[dy:dy + h, dx:dx + w] for dy in range(3) for dx in range(3)])
    return a


def same_picture_scaled(path_a, path_b):
    """True if two images of one question differ only in scale / question number (see the notes above)."""
    a, la, ga = _graphics(path_a)
    b, lb, gb = _graphics(path_b)
    if not ga and not gb:
        return True
    if len(ga) != len(gb):
        return False
    for x, y in zip(ga, gb):
        p, q = _normalised(a, la, *x), _normalised(b, lb, *y)
        if abs(p.shape[0] - q.shape[0]) > max(4, 0.06 * p.shape[0]) or abs(p.shape[1] - q.shape[1]) > max(4, 0.06 * p.shape[1]):
            return False
        h, w = min(p.shape[0], q.shape[0]), min(p.shape[1], q.shape[1])
        p, q = p[:h, :w], q[:h, :w]
        diff = (p & ~_grow(q)) | (q & ~_grow(p))
        if diff.sum() / max(1, int(q.sum())) > SCALED_MAX_DIFF:
            return False
    return True


def normalise(text):
    return " ".join(TOKEN.findall((text or "").lower()))


def find_groups(questions, tags, same_picture):
    """Groups (lists of ids, lowest first) of questions that can safely be merged.
    same_picture(question_a, question_b) -> bool is the image comparison (passed in so tests need no images)."""
    buckets = {}
    for q in questions:
        text = normalise((tags.get(q["id"]) or {}).get("text"))
        if len(text) >= MIN_CHARS and q.get("answer"):
            buckets.setdefault((text, q["answer"], q.get("section")), []).append(q)
    groups = []
    for members in buckets.values():
        clusters = []
        for q in sorted(members, key=lambda m: int(m["id"][1:])):
            for c in clusters:
                if same_picture(c[0], q):
                    c.append(q)
                    break
            else:
                clusters.append([q])
        groups += [[m["id"] for m in c] for c in clusters if len(c) > 1]
    return groups


def merge(questions, tags, placements, groups):
    """Returns (new question list, removed ids). Tags and placements are edited in place."""
    by_id = {q["id"]: q for q in questions}
    removed = set()
    for ids in groups:
        keep = by_id[ids[0]]
        refs = list(keep["refs"])
        levels = set(keep.get("levels", []))
        for other_id in ids[1:]:
            other = by_id[other_id]
            have = {(r["paper"], r["q"]) for r in refs}
            refs += [r for r in other["refs"] if (r["paper"], r["q"]) not in have]
            levels |= set(other.get("levels", []))
            removed.add(other_id)
            tags.pop(other_id, None)
            placements.pop(other_id, None)
        keep["refs"] = sorted(refs, key=lambda r: r["sn"])
        keep["levels"] = sorted(levels)
    return [q for q in questions if q["id"] not in removed], removed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True)
    ap.add_argument("--apply", action="store_true", help="write the change (default: report only)")
    args = ap.parse_args()
    cfg = load_config()
    if get_bank(cfg, args.bank).get("kind") != "mcq":
        sys.exit("Only multiple-choice banks can be merged.")
    paths = bank_paths(cfg, args.bank)
    qdata = load_json(paths["questions"], {"questions": []})
    tags, placements = load_json(paths["tags"], {}), load_json(paths["placements"], {})
    from extract import visually_identical
    d = cfg["dedupe"]
    site = paths["questions"].parent
    while site.name != "site":
        site = site.parent

    def same_picture(a, b):
        pa, pb = site / a["image"], site / b["image"]
        return (visually_identical(pa, pb, d["max_diff_pixels"], d["max_diff_per_patch"])
                or same_picture_scaled(pa, pb))

    before = qdata["questions"]
    groups = find_groups(before, tags, same_picture)
    papers = sum(len(q["refs"]) for q in before)      # counted before merging: merge() edits the questions in place
    images = {q["id"]: q["image"] for q in before}
    kept, removed = merge(before, tags, placements, groups)
    print(f"{args.bank}: {len(groups)} groups -> {len(removed)} duplicate questions removed "
          f"({len(before)} -> {len(kept)}); paper references unchanged at {papers}")
    if not args.apply:
        print("Report only. Add --apply to make the change.")
        return
    assert sum(len(q["refs"]) for q in kept) == papers, "a paper reference was lost"
    qdata["questions"] = kept
    save_json(paths["questions"], qdata, compact=True)
    save_json(paths["tags"], tags)
    save_json(paths["placements"], placements)
    for rid in removed:
        f = site / images[rid]
        if f.exists():
            os.remove(f)
    write_manifest(cfg)


if __name__ == "__main__":
    main()
