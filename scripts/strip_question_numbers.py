"""Erase the old exam-paper question number from the left edge of Paper 2 question pictures.

Why: most Paper 2 pictures were cut from the original exam page with the question's number still in the left margin
("7", "22", "39"). The paper builder prints its own number beside every question, so a printed paper showed two
numbers, and in a shuffled copy (Version B) the old one no longer matched anything.

What the picture looks like: the number is bold, at the left of the first line starting about 8 px from the edge,
then a clear gap, then the stem starting about 66-71 px from the edge. Pictures cut without the number start at the
left edge (0-4 px) instead. So a number is only erased when ALL of these hold (otherwise the picture is left exactly
as it is):
  - the first line starts with a small mark (at most 60 px wide and 70 px tall) that begins 3-15 px from the left edge,
  - the next ink on that line (the stem) starts 50-90 px from the left edge, at least 25 px right of the mark (a gap
    wider than the spaces between words).
Only the mark's own rows and columns (plus 3 px either side) are painted, so nothing below or beside it is touched.

The mark is painted white, never cropped, so the picture keeps its width and height and the sizes stored in the
question lists stay correct. Images are saved the same way as new ones (16-shade greyscale PNG), through a temporary
file, only when something was erased, so it is safe to run again (a second run finds nothing to do).

  python scripts/strip_question_numbers.py --dry-run            # count what would change, write nothing
  python scripts/strip_question_numbers.py --sheet out.png      # also save a before/after picture of some examples
  python scripts/strip_question_numbers.py                      # do it
  python scripts/strip_question_numbers.py --only biology/p2    # one folder under site/images

Only the three Paper 2 banks are touched; Paper 4 and 6 pictures (and encrypted staff copies) are left alone.
"""
import argparse
import os
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from common import SITE, to_16_grey  # noqa: E402

FOLDERS = [("physics", None), ("biology/p2", None), ("chemistry/p2", None)]   # physics Paper 2 is the top level
INK = 200            # a pixel darker than this is ink
EDGE = (3, 15)       # the mark must start this far from the left edge
MARK_W, MARK_H = 60, 70
WORD_GAP = 25        # the stem starts at least this far right of the mark
STEM = (50, 90)      # the stem starts this far from the left edge
PAD = 3              # painted a little beyond the mark's own pixels


def runs(mask):
    """Start and end (exclusive) of each stretch of True."""
    d = np.diff(np.concatenate(([0], mask.astype(np.int8), [0])))
    return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def find_number(a):
    """(top, bottom, left, right) of the old number in an array of grey values, or (None, reason)."""
    ink = a < INK
    if not ink.any():
        return None, "blank"
    rows = runs(ink.any(axis=1))
    top, bottom = rows[0]                                   # the first line of the picture
    band = ink[top:bottom]
    cols = np.where(band.any(axis=0))[0]
    if not EDGE[0] <= cols[0] <= EDGE[1]:
        return None, "no number (starts at the edge or away from it)"
    # first cluster of columns: the mark, up to the first gap wider than a space between words
    end = 0
    for i in range(1, len(cols)):
        if cols[i] - cols[i - 1] > WORD_GAP:
            end = i
            break
    else:
        return None, "no number (no gap after the first mark)"
    left, right = int(cols[0]), int(cols[end - 1]) + 1
    if right - left > MARK_W or bottom - top > MARK_H:
        return None, "no number (first mark too big)"
    if cols[end] - right < WORD_GAP or not STEM[0] <= cols[end] <= STEM[1]:
        return None, "unsure (stem not where a stem usually starts)"
    return (top, bottom, left, right), "number"


def erase(a, box):
    top, bottom, left, right = box
    out = a.copy()
    out[top:bottom, max(0, left - PAD):right + PAD] = 255
    return out


def images(base):
    out = []
    for folder, _ in FOLDERS:
        if folder == "physics":
            out += sorted(p for p in base.glob("*.png"))                  # top level only: physics Paper 2
        else:
            out += sorted((base / folder).glob("*.png"))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="report only; change nothing")
    ap.add_argument("--root", default=str(SITE / "images"))
    ap.add_argument("--only", help="only this folder under site/images, e.g. biology/p2 (physics = '.')")
    ap.add_argument("--sheet", help="save a before/after picture of some examples here (a .png)")
    args = ap.parse_args()
    base = Path(args.root)
    files = sorted((base / args.only).glob("*.png")) if args.only else images(base)
    if not files:
        sys.exit("No images found")

    counts, changed_bytes, examples = {}, 0, []
    for i, p in enumerate(files, 1):
        with Image.open(p) as im:
            im.load()
            if im.mode != "L":
                counts["skipped: not greyscale"] = counts.get("skipped: not greyscale", 0) + 1
                continue
            a = np.asarray(im)
        box, why = find_number(a)
        if box is None:
            counts[why] = counts.get(why, 0) + 1
            continue
        counts["number erased" if not args.dry_run else "number found"] = counts.get("number erased" if not args.dry_run else "number found", 0) + 1
        new = to_16_grey(Image.fromarray(erase(a, box)))
        if len(examples) < 4000:
            examples.append((p, a, np.asarray(new)))
        if not args.dry_run:
            tmp = p.with_name(p.name + ".tmp")
            new.save(tmp, format="PNG", optimize=True)
            changed_bytes += p.stat().st_size
            os.replace(tmp, p)
        if i % 1000 == 0:
            print(f"  ...{i}/{len(files)}", flush=True)
    print(f"{len(files)} Paper 2 images checked:")
    for k, v in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"  {v:6}  {k}")
    if args.sheet and examples:
        random.seed(1)
        pick = random.sample(examples, min(14, len(examples)))
        W = max(max(a.shape[1] for _, a, _ in pick), 1)
        crops = []
        for _, before, after in pick:
            h = min(before.shape[0], 140)
            crops.append(np.vstack([before[:h, :], np.full((4, before.shape[1]), 128, np.uint8), after[:h, :]]))
        H = sum(c.shape[0] + 12 for c in crops)
        sheet = np.full((H, W), 235, np.uint8)
        y = 0
        for c in crops:
            sheet[y:y + c.shape[0], :c.shape[1]] = c
            y += c.shape[0] + 12
        Image.fromarray(sheet).save(args.sheet)
        print(f"example sheet (top = before, bottom = after): {args.sheet}")


if __name__ == "__main__":
    main()
