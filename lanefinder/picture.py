"""Read a gel picture into one 2D array."""

import numpy as np
from PIL import Image, ImageOps, PngImagePlugin

PngImagePlugin.MAX_TEXT_CHUNK = max(PngImagePlugin.MAX_TEXT_CHUNK, 64 * 1024 * 1024)  # some imagers save huge color profiles


def read(path) -> np.ndarray:
    im = ImageOps.exif_transpose(Image.open(path))
    if im.mode.startswith(("I", "F")):
        return np.asarray(im, np.float32)
    if "A" in im.getbands() or "transparency" in im.info:  # clear pixels count as white paper
        im = im.convert("RGBA")
        im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im)
    return np.asarray(im.convert("RGB").convert("L"))


def guess_bright(pixels: np.ndarray) -> bool:
    """Whether bands look brighter than the gel. A guess: most of a picture is plain gel, so bands are the rarer side."""
    low, middle, high = np.percentile(pixels, [0.5, 50, 99.5])
    return bool(high - middle >= middle - low)
