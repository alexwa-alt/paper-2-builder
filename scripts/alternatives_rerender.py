"""Free: draw the question pages of every stored structured variant again with the current page layout (for example after a change
to the working space left under calculations). The variant text, mark scheme, ids and review status are untouched; only the question
page images are replaced. Needs SITE_PASSWORD (the staff password), as workflow 9 does. Run through workflow 9b with merge_from = rerender.
  python scripts/alternatives_rerender.py [--bank chemistry-p4] [--push]"""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "generator"))
sys.path.insert(0, str(HERE))

import store  # noqa: E402
import sync  # noqa: E402
import vault  # noqa: E402
from alternatives import cache, run  # noqa: E402
from alternatives import structured_generate as sgen  # noqa: E402
from common import load_config  # noqa: E402


def rerender_bank(key, cfg, bank):
    """Returns (redrawn, failed)."""
    book = cache.load(key, bank)
    folder = store.STAFF / "alternatives" / "images" / bank
    done = failed = 0
    for qid, entry in (book.get("questions") or {}).items():
        for v in entry.get("variants") or []:
            q = v.get("variant")
            if not q or not v.get("pages"):
                continue
            try:
                pics = sgen.render(q, dpi=150)["pages"]
            except Exception:  # noqa: BLE001 - keep the old pages of a variant that cannot be drawn again
                failed += 1
                continue
            vid, old = v["id"], len(v["pages"])
            new = []
            for n, (png, w, h) in enumerate(pics, 1):
                name = f"{vid}-q{n}.enc"
                (folder / name).write_bytes(vault.seal(key, png))
                new.append({"image": f"data/staff/alternatives/images/{bank}/{name}", "w_mm": w, "h_mm": h})
            for n in range(len(new) + 1, old + 1):          # fewer pages than before: remove the leftovers
                (folder / f"{vid}-q{n}.enc").unlink(missing_ok=True)
            v["pages"] = new
            done += 1
    cache.save(key, bank, book)
    return done, failed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bank", default="", help="one bank; empty = every structured bank that has variants")
    ap.add_argument("--push", action="store_true")
    args = ap.parse_args()
    cfg = load_config()
    key = vault.key_from_lock(store.load_lock())
    banks = [args.bank] if args.bank else [b for b in (cfg.get("alternatives") or {}).get("banks", []) if run.is_structured(cfg, b)]

    def apply():
        total = 0
        for bank in banks:
            d, f = rerender_bank(key, cfg, bank)
            total += d
            print(f"{bank}: {d} variant(s) redrawn, {f} could not be drawn again (left as they were)", flush=True)
        return total

    n = sync.publish(apply, ["site/data/staff"], "Redraw stored variants with working space under calculations") if args.push else apply()
    print(f"Redrawn {n} variant(s) in total.")


if __name__ == "__main__":
    main()
