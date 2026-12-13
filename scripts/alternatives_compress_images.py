"""Shrink the stored page images of the extra versions (variants) to 16-shade greyscale, like every other question image.

Why: site/data/staff/alternatives/images holds one encrypted PNG per page of every drawn variant, saved with 256 shades of
grey. 16 shades look identical on black-and-white exam pages and the files are about 30% smaller (new variants are saved this way
already, see store_images in alternatives/run.py).

What it does, for every file under site/data/staff/alternatives/images:
  - opens it with the staff password (SITE_PASSWORD, or --password), converts it, and seals it again under the same name;
  - keeps the new file only if it is smaller; leaves colour pictures, transparent ones and ones already at 16 shades alone;
  - never changes a picture's width or height, so the sizes stored in the variant banks stay correct;
  - writes through a temporary file, so an interrupted run never leaves a half-written image.

Usage:
  python scripts/alternatives_compress_images.py --dry-run              # report the saving, change nothing
  python scripts/alternatives_compress_images.py --only physics-p4      # one bank's folder
"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "generator"))
import store  # noqa: E402
import vault  # noqa: E402
from common import png_16_grey  # noqa: E402


def process(path, key, dry):
    """Returns (old_bytes, new_bytes) of the file on disk."""
    old_blob = path.read_bytes()
    png = vault.unseal(key, old_blob)
    small = png_16_grey(png)
    if small is png or len(small) >= len(png):
        return len(old_blob), len(old_blob)
    new_blob = vault.seal(key, small)
    if len(new_blob) >= len(old_blob):
        return len(old_blob), len(old_blob)
    if not dry:
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes(new_blob)
        os.replace(tmp, path)
    return len(old_blob), len(new_blob)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", help="only this folder, e.g. physics-p4")
    ap.add_argument("--password", default=os.environ.get("SITE_PASSWORD"))
    args = ap.parse_args()
    if not args.password:
        sys.exit("Give the staff password with --password or SITE_PASSWORD.")
    import json
    key = vault.key_from_lock(json.loads(store.LOCK.read_text()), args.password)
    base = store.STAFF / "alternatives" / "images"
    base = base / args.only if args.only else base
    files = sorted(p for p in base.rglob("*.enc") if p.is_file())
    old = new = changed = 0
    for i, p in enumerate(files, 1):
        a, b = process(p, key, args.dry_run)
        old, new, changed = old + a, new + b, changed + (b < a)
        if i % 500 == 0:
            print(f"  {i}/{len(files)} ...", flush=True)
    print(f"{len(files)} file(s); {changed} {'would shrink' if args.dry_run else 'shrunk'}: "
          f"{old / 1048576:.1f} MB -> {new / 1048576:.1f} MB (saves {(old - new) / 1048576:.1f} MB)")


if __name__ == "__main__":
    main()
