"""16-shade pictures for the extra versions (scripts/common.py png_16_grey, scripts/alternatives_compress_images.py)."""
import io
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "generator"))
import alternatives_compress_images as ac  # noqa: E402
import common  # noqa: E402
import vault  # noqa: E402


def _png(arr, mode="L"):
    out = io.BytesIO()
    Image.fromarray(arr, mode).save(out, "PNG")
    return out.getvalue()


def _smooth():
    x = np.tile(np.linspace(0, 255, 400).astype(np.uint8), (200, 1))
    x[::7, :] = 0                                     # lines, so it is not trivially compressible
    return x


def test_grey_picture_becomes_16_shades_same_size_smaller_file():
    src = _png(_smooth())
    small = common.png_16_grey(src)
    img = Image.open(io.BytesIO(small))
    assert img.size == (400, 200) and img.mode == "L"
    assert all(int(v) % 17 == 0 for v in np.unique(np.asarray(img)))
    assert len(small) < len(src)


def test_already_16_shades_colour_and_transparent_are_left_alone():
    sixteen = common.png_16_grey(_png(_smooth()))
    assert common.png_16_grey(sixteen) == sixteen
    colour = np.zeros((50, 50, 3), np.uint8)
    colour[..., 0] = 255
    raw = _png(colour, "RGB")
    assert common.png_16_grey(raw) == raw
    raw = _png(np.dstack([np.full((50, 50), 120, np.uint8)] * 2), "LA")
    assert common.png_16_grey(raw) == raw


def test_compress_script_rewrites_a_sealed_file_in_place_and_is_repeatable(tmp_path):
    lock = vault.new_lock("pw", "", "o/r")
    key = vault.key_from_lock(lock, "pw")
    src = _png(_smooth())
    f = tmp_path / "x-q1.enc"
    f.write_bytes(vault.seal(key, src))
    old, new = ac.process(f, key, dry=True)
    assert new < old and f.read_bytes() != b"" and len(f.read_bytes()) == old, "dry run changes nothing"
    old, new = ac.process(f, key, dry=False)
    assert len(f.read_bytes()) == new < old
    assert Image.open(io.BytesIO(vault.unseal(key, f.read_bytes()))).size == (400, 200)
    again = ac.process(f, key, dry=False)
    assert again[0] == again[1], "a second run leaves it alone"
    assert not list(tmp_path.glob("*.tmp"))
