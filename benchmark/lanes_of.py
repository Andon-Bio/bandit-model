"""Run one method on one picture and print the lanes as boxes, for scoring with somebody else's scorer.

    python lanes_of.py METHOD PICTURE bright|dark [--box X0 Y0 X1 Y1]

Prints JSON, a list of {"x", "x0", "x1"} in pixels of the whole picture. Methods give middles only, so for every method the
sides are the middle plus or minus 0.4 of the usual space between the lanes it found (0.03 of the width for one lane).
Uses no network connection.
"""

import argparse
import importlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parents[1])]
from lanefinder import read  # noqa: E402


def boxes(middles, width):
    middles = sorted(float(x) for x in middles)
    half = 0.4 * float(np.median(np.diff(middles))) if len(middles) > 1 else 0.03 * width
    return [{"x": x, "x0": max(0.0, x - half), "x1": min(float(width), x + half)} for x in middles]


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("method")
    a.add_argument("picture")
    a.add_argument("bands", choices=["bright", "dark"])
    a.add_argument("--box", type=int, nargs=4)
    a = a.parse_args()
    pixels = read(a.picture)
    x0, y0, x1, y1 = a.box or (0, 0, pixels.shape[1], pixels.shape[0])
    part = pixels[y0:y1, x0:x1]
    found = importlib.import_module(f"methods.{a.method}").lanes(part, a.bands == "bright")
    print(json.dumps([{k: round(v + x0, 1) for k, v in b.items()} for b in boxes(found, part.shape[1])]))
