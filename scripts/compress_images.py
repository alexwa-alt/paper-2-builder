"""Shrink the existing question images to 16-shade greyscale, the same format new questions are saved in.

Why: the older banks were saved with 256 shades of grey (or, for a few, three colour channels that are all grey).
Exam papers are black on white, so 16 shades look identical and the files are roughly half the size (about a third
for images that were never greyscale). See to_16_grey() in common.py.

What it does, for every PNG under site/images (the encrypted staff copies in site/data are not touched):
  - skips an image that is already 16-shade greyscale, so it is safe to run again and again;
  - skips an image that really has colour or transparency, and lists it, because 16 greys would lose that;
  - keeps the new file only if it is smaller; never changes the image's width or height, so the sizes stored in the
    question lists stay correct;
  - writes through a temporary file, so an interrupted run never leaves a half-written image.

Usage:
  python scripts/compress_images.py --dry-run             # report the saving, change nothing
  python scripts/compress_images.py                       # convert everything
  python scripts/compress_images.py --only biology/p4     # just one folder under site/images
"""
import argparse
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from common import SITE, to_16_grey  # noqa: E402

# Allowed difference between the red, green and blue values for an image to count as "grey" (scanner/JPEG noise).
GREY_TOLERANCE = 24


def classify(img):
    """'done' (already 16 shades), 'convert', or a reason to skip."""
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


def process(path, dry):
    """Returns (status, old_bytes, new_bytes)."""
    old = path.stat().st_size
    with Image.open(path) as im:
        im.load()
        status = classify(im)
        if status != "convert":
            return status, old, old
        out = to_16_grey(im)
    tmp = path.with_name(path.name + ".tmp")
    out.save(tmp, format="PNG", optimize=True)
    new = tmp.stat().st_size
    if new >= old or dry:
        tmp.unlink()
        return ("not smaller" if new >= old else "convert"), old, min(new, old)
    os.replace(tmp, path)
    return "convert", old, new


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="report the saving; change nothing")
    ap.add_argument("--only", help="only images under this folder of site/images, e.g. biology/p4")
    ap.add_argument("--root", default=str(SITE / "images"), help="image folder (default site/images)")
    args = ap.parse_args()

    root = Path(args.root)
    base = root / args.only if args.only else root
    files = sorted(p for p in base.rglob("*.png") if p.is_file())
    if not files:
        sys.exit(f"No PNG files under {base}")

    per_folder, skipped = {}, {}
    for i, p in enumerate(files, 1):
        try:
            status, old, new = process(p, args.dry_run)
        except Exception as e:  # one unreadable file must not stop the run
            status, old, new = f"error: {e}", p.stat().st_size, p.stat().st_size
        folder = "/".join(p.relative_to(root).parts[:-1]) or "(top level)"
        f = per_folder.setdefault(folder, [0, 0, 0, 0])  # files, converted, bytes before, bytes after
        f[0] += 1
        f[2] += old
        f[3] += new
        if status == "convert":
            f[1] += 1
        elif status != "done":
            skipped.setdefault(status, []).append(str(p.relative_to(root)))
        if i % 500 == 0:
            print(f"  ...{i}/{len(files)} images checked", flush=True)

    verb = "would convert" if args.dry_run else "converted"
    print(f"\n{'folder':28} {'files':>6} {verb:>14} {'before MB':>10} {'after MB':>9}")
    tb = ta = tc = 0
    for folder, (n, c, b, a) in sorted(per_folder.items()):
        print(f"{folder:28} {n:>6} {c:>14} {b / 1e6:>10.1f} {a / 1e6:>9.1f}")
        tb, ta, tc = tb + b, ta + a, tc + c
    print(f"{'TOTAL':28} {len(files):>6} {tc:>14} {tb / 1e6:>10.1f} {ta / 1e6:>9.1f}"
          f"   saving {(tb - ta) / 1e6:.1f} MB ({(1 - ta / tb) * 100:.0f}%)" if tb else "")
    for reason, names in skipped.items():
        print(f"\nLeft alone ({reason}): {len(names)}")
        for n in names[:20]:
            print("  ", n)
        if len(names) > 20:
            print(f"   ... and {len(names) - 20} more")


if __name__ == "__main__":
    main()
