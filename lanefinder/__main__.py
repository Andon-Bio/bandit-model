"""Find the lanes in a gel picture.

    python -m lanefinder gel.tif                     prints the lanes as JSON
    python -m lanefinder gel.tif --marked out.png    also saves the picture with the lanes drawn on
    python -m lanefinder gel.tif --bands dark        says that bands are dark; left out, the model works it out
"""

import argparse
import json

import numpy as np
from PIL import Image, ImageDraw

from . import find, guess_bright, read


def main():
    a = argparse.ArgumentParser(prog="lanefinder", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("picture")
    a.add_argument("--bands", choices=["bright", "dark"], help="left out, the model works it out")
    a.add_argument("--marked", help="save the picture here with the lanes drawn on")
    a = a.parse_args()
    pixels = read(a.picture)
    bright = a.bands == "bright" if a.bands else guess_bright(pixels)
    lanes = find(pixels, bright)
    print(json.dumps({"bands": "bright" if bright else "dark", "bands_guessed": not a.bands, "lanes": lanes}, indent=1))
    if a.marked:
        low, high = np.percentile(pixels, [0.5, 99.7])
        im = Image.fromarray((np.clip((pixels - low) / (high - low + 1e-6), 0, 1) * 255).astype(np.uint8)).convert("RGB")
        draw, thick = ImageDraw.Draw(im), max(1, im.width // 500)
        for lane in lanes:
            draw.line([lane["x"], 0, lane["x"], im.height], fill=(230, 159, 0), width=thick)  # Okabe-Ito orange
        im.save(a.marked)


if __name__ == "__main__":
    main()
