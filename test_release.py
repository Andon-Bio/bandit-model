"""Quick checks: python -m pytest test_release.py"""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parent / "benchmark")]
import lanefinder  # noqa: E402
from lanefinder import find, guess_bright, read  # noqa: E402
from score import compare  # noqa: E402

MIDDLES = [100, 180, 260, 340, 420, 500]


def test_readme_names_this_version():
    assert f"**Version {lanefinder.__version__}" in (Path(__file__).parent / "README.md").read_text()


def drawn(top=65535):
    y, x = np.mgrid[:400, :600]
    a = np.full(x.shape, 0.05) + np.random.default_rng(0).normal(0, 0.005, x.shape)
    for n, m in enumerate(MIDDLES):
        side = 1 / (1 + np.exp(np.clip((np.abs(x - m) - 26) / 1.5, -50, 50)))
        for row in (90 + 20 * (n % 3), 200, 300 - 15 * n):
            a += 0.6 * side * np.exp(-(((y - row) / 5) ** 2))
    return (np.clip(a, 0, 1) * top).astype(np.uint16 if top > 255 else np.uint8)


def near(lanes):
    return len(lanes) == len(MIDDLES) and all(abs(l["x"] - m) < 10 for l, m in zip(lanes, MIDDLES))


def test_bright_and_dark():
    a = drawn()
    assert near(find(a, True)) and near(find(65535 - a, False))
    assert guess_bright(a) and not guess_bright(65535 - a)


def test_command_and_formats(tmp_path):
    a = drawn(255)
    for name, picture in {"16.tif": Image.fromarray(drawn()), "8.png": Image.fromarray(a), "rgb.png": Image.fromarray(a).convert("RGB")}.items():
        picture.save(tmp_path / name)
        out = subprocess.run([sys.executable, "-m", "lanefinder", tmp_path / name, "--marked", tmp_path / "m.png"],
                             cwd=Path(__file__).parent, capture_output=True, text=True, check=True)
        assert near(json.loads(out.stdout)["lanes"])
        assert Image.open(tmp_path / "m.png").size == (600, 400)


def test_huge_color_profile(tmp_path):
    Image.fromarray(drawn(255)).save(tmp_path / "a.png", icc_profile=bytes(3_000_000))
    assert near(find(read(tmp_path / "a.png"), True))


def test_see_through_pixels_are_white(tmp_path):
    rgba = np.zeros((20, 20, 4), np.uint8)
    Image.fromarray(rgba).save(tmp_path / "a.png")
    assert read(tmp_path / "a.png").min() == 255


def test_scoring_rules():
    row = {"lanes_x": [100, 200, 300], "unsure_lanes_x": [400], "empty_labeled_x": [500], "lane_width": 60}
    result = lambda found: {k: v for k, v in compare(found, row).items() if v}
    assert result([100, 200, 300]) == {}  # an unsure lane isn't missed
    assert result([139, 200, 300, 400]) == {"unsure_found": 1}
    assert result([141, 200, 300]) == {"missed": 1, "false": 1}  # more than 0.4 of the space away
    assert result([95, 105, 200, 300]) == {"false": 1}  # one found lane for each real lane
    assert result([100, 200, 300, 395, 405]) == {"false": 1, "unsure_found": 1}
    assert result([100, 200, 300, 500]) == {"false": 1, "false_on_empty": 1}


def test_works_out_bright_or_dark_by_itself():
    a = drawn()
    assert near(find(a)) and near(find(65535 - a))  # nobody says which way round the picture is
