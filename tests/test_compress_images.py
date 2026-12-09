"""compress_images.py: converts 256-shade greyscale to 16 shades, and leaves everything else alone."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import compress_images as ci  # noqa: E402


def _grey(path, w=200, h=100):
    rng = np.random.default_rng(0)
    a = rng.integers(0, 256, (h, w), dtype=np.uint8)
    Image.fromarray(a, "L").save(path)


def test_converts_and_keeps_size(tmp_path):
    p = tmp_path / "1.png"
    _grey(p)
    before = p.stat().st_size
    status, old, new = ci.process(p, dry=False)
    assert status == "convert" and new < before
    im = Image.open(p)
    assert im.size == (200, 100) and im.mode == "L"
    assert {int(v) % 17 for v in np.unique(np.asarray(im))} == {0}


def test_second_run_skips(tmp_path):
    p = tmp_path / "1.png"
    _grey(p)
    ci.process(p, dry=False)
    assert ci.process(p, dry=False)[0] == "done"


def test_dry_run_writes_nothing(tmp_path):
    p = tmp_path / "1.png"
    _grey(p)
    data = p.read_bytes()
    assert ci.process(p, dry=True)[0] == "convert"
    assert p.read_bytes() == data and not list(tmp_path.glob("*.tmp"))


def test_near_grey_rgb_is_converted_but_colour_is_not(tmp_path):
    g = tmp_path / "grey.png"
    Image.new("RGB", (50, 50), (200, 201, 199)).save(g)
    c = tmp_path / "colour.png"
    Image.new("RGB", (50, 50), (255, 0, 0)).save(c)
    assert ci.process(g, dry=True)[0] == "convert"
    assert ci.process(c, dry=False)[0] == "has colour"
    assert Image.open(c).mode == "RGB"


def test_transparency_is_left_alone(tmp_path):
    p = tmp_path / "t.png"
    Image.new("RGBA", (20, 20), (0, 0, 0, 0)).save(p)
    assert ci.process(p, dry=False)[0] == "has transparency"
