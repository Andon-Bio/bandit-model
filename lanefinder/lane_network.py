"""Lanes from a small network, in numpy only. Trained on drawn gels, then on published ones.

    lanes = find(signal)   # signal: 2D array of pixel values. The model works out whether bands are bright or dark

Each lane is {"x": middle, "x0": left, "x1": right, "score": 0 to 1} in pixels of `signal`.
The network gives middles only. x0 and x1 are the middle plus or minus 0.4 of the usual spacing.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

HEIGHT, WIDTH = 120, 512  # what the network looks at
CUT = 0.4  # a lane is reported from this score on
LOOKS = 0, 0.015, -0.015  # looks at the picture whole, trimmed and with a margin, so a small trim rarely matters
CLOSE = 0.4  # of the usual space between lanes; nearer than this to a surer lane, it is the same lane
AROUND, MOST = 1.5, 0.85  # how much a second look takes in
APART = 7  # columns of the small picture; closer peaks count as one lane


def beside(shape: tuple[int, int]) -> int:
    """Columns of plain gel to add on each side, so that a tall, narrow picture isn't stretched sideways.

    Stretched, a speck of dust in a picture of one lane looks like a band.
    """
    return max(0, (shape[0] - shape[1] + 1) // 2)


def small(signal: np.ndarray, bright: bool) -> np.ndarray:
    a = np.asarray(signal, np.float32) * (1 if bright else -1)
    step = max(1, int((a.size / 500_000) ** 0.5))  # every second or third pixel is enough on a large picture
    low, high = np.percentile(a[::step, ::step], [0.5, 99.7])
    a = np.clip((a - low) / (high - low + 1e-6), 0, 1)
    more = beside(a.shape)
    if more:
        left, right = (np.full((len(a), more), np.median(a[:, i]), np.float32) for i in (0, -1))
        a = np.hstack([left, a, right])
    a = Image.fromarray((a * 255).astype(np.uint8)).resize((WIDTH, HEIGHT), Image.BOX)
    return np.asarray(a, np.float32) / 255


def _mean(a: np.ndarray, n: int, axis: int) -> np.ndarray:
    """Average over n (odd) neighbors, over fewer at the edges."""
    a = np.moveaxis(a.astype(np.float64), axis, 0)
    total = np.concatenate([np.zeros_like(a[:1]), np.cumsum(a, 0)])
    i = np.arange(len(a))
    lo, hi = np.maximum(i - n // 2, 0), np.minimum(i + n // 2 + 1, len(a))
    return np.moveaxis((total[hi] - total[lo]) / (hi - lo).reshape(-1, *[1] * (a.ndim - 1)), 0, axis)


def _looks(p: np.ndarray) -> np.ndarray:
    """Three views of the picture: brighter shadows, local contrast, and as it is."""
    around = lambda q: _mean(_mean(q, 15, 0), 31, 1)
    away = p - around(p)
    local = np.clip(away / (np.sqrt(np.maximum(around(away * away), 0)) + 0.02), -3, 3) / 2
    return np.stack([np.sqrt(p), local, p]).astype(np.float32)


def _conv(x, w, b, stride=(1, 1), each=False):
    """A 3 by 3 or 1 by 1 filter over (channels, rows, columns). `each`: one filter per channel."""
    k = w.shape[-1]
    if k == 1:
        return np.tensordot(w[:, :, 0, 0], x, 1) + b[:, None, None]
    x = np.pad(x, ((0, 0), (1, 1), (1, 1)))
    rows, cols = (x.shape[1] - 3) // stride[0] + 1, (x.shape[2] - 3) // stride[1] + 1
    out = np.zeros((len(w), rows, cols), np.float32)
    for i in range(3):
        for j in range(3):
            part = x[:, i:i + stride[0] * (rows - 1) + 1:stride[0], j:j + stride[1] * (cols - 1) + 1:stride[1]]
            out += w[:, 0, i, j, None, None] * part if each else np.tensordot(w[:, :, i, j], part, 1)
    return out + b[:, None, None]


def _along(x, w, b, gap):
    """A filter of 5 columns, `gap` apart, over (channels, columns)."""
    n = x.shape[1]
    x = np.pad(x, ((0, 0), (2 * gap, 2 * gap)))
    return sum(w[:, :, k] @ x[:, k * gap:k * gap + n] for k in range(w.shape[2])) + b[:, None]


def _inner(p: np.ndarray, net: dict) -> np.ndarray:
    """What the network has made of the small picture just before its answer, over (values, half the columns)."""
    x = _looks(p)
    for i in range(4):
        x = np.maximum(_conv(x, net[f"a{i}w"], net[f"a{i}b"], (2, 2 if i == 0 else 1)), 0)
        x = _conv(x, net[f"d{i}w"], np.zeros(len(x), np.float32), each=True)
        x = np.maximum(_conv(x, net[f"m{i}w"], net[f"m{i}b"]), 0)
    z = net["pw"][:, :, 0] @ np.concatenate([x.mean(1), x.max(1)]) + net["pb"][:, None]
    for i, gap in enumerate((1, 2, 4, 8, 16, 1)):
        z = z + np.maximum(_along(z, net[f"t{i}w"], net[f"t{i}b"], gap), 0)
    return z


def scores(p: np.ndarray, net: dict) -> np.ndarray:
    """How much each column of the small picture looks like the middle of a lane."""
    z = _inner(p, net)
    out = np.zeros(2 * z.shape[1] + 2, np.float32)
    for k in range(4):
        out[k:k + 2 * z.shape[1]:2] += net["ow"][:, 0, k] @ z
    return 1 / (1 + np.exp(-(out[1:-1] + net["ob"])))


@lru_cache(maxsize=1)
def load(path: Path = Path(__file__).with_name("lane_network.npz")) -> dict:
    with np.load(path, allow_pickle=False) as f:
        return {k: f[k] for k in f.files}


@lru_cache(maxsize=1)
def _weights(path: Path = Path(__file__).with_name("bright_or_dark.npz")) -> np.ndarray:
    with np.load(path, allow_pickle=False) as f:
        return f["w"]


def guess_bright(signal: np.ndarray, net: dict | None = None) -> bool:
    """Whether the bands are brighter than the gel.

    The network reads the picture as it is and turned negative. A small rule, learned from published gels, compares the two readings.
    """
    net = net or load()
    signal = np.asarray(signal)
    a, b = (_inner(small(signal, bright), net) for bright in (True, False))
    a, b = (np.concatenate([z.mean(1), z.max(1), z.std(1)]) for z in (a, b))
    return bool((a - b) @ _weights() > 0)


def _look(signal: np.ndarray, bright: bool, net: dict, share: float) -> np.ndarray:
    """Scores for the columns of the small picture, after trimming or adding this share at every side."""
    rows, cols = (round(share * n) for n in signal.shape)
    if share > 0:
        a = signal[rows:-rows or None, cols:-cols or None]
    else:
        a = np.pad(signal, ((-rows, -rows), (-cols, -cols)), mode="edge")
    p = small(a, bright)
    h = (scores(p, net) + scores(p[:, ::-1], net)[::-1]) / 2  # the picture and its mirror image
    if not share:
        return h
    whole = signal.shape[1] + 2 * beside(signal.shape)
    x = (np.arange(WIDTH) + 0.5) * whole / WIDTH - beside(signal.shape) - cols + beside(a.shape)
    return np.interp(x, (np.arange(WIDTH) + 0.5) * (a.shape[1] + 2 * beside(a.shape)) / WIDTH, h)


def _found(signal: np.ndarray, bright: bool, net: dict, cut: float) -> list[dict]:
    """The lanes in one look at a picture."""
    width, more = signal.shape[1], beside(signal.shape)
    h = np.mean([_look(signal, bright, net, share) for share in LOOKS], 0)
    h = np.round(h, 4)  # so that rounding on another computer rarely matters
    peaks = [i for i in range(1, WIDTH - 1) if h[i] >= cut and h[i] >= h[i - 1] and h[i] > h[i + 1]]
    kept: list[int] = []
    for i in sorted(peaks, key=lambda i: (-h[i], i)):
        if all(abs(i - j) >= APART for j in kept):
            kept.append(i)
    if len(kept) > 2:  # two positions on one lane lie much closer than lanes do
        usual, best = CLOSE * float(np.median(np.diff(sorted(kept)))), kept
        kept = [i for n, i in enumerate(best) if all(abs(i - j) >= usual for j in best[:n])]
    kept.sort()
    half = 0.4 * (min(float(np.median(np.diff(kept))), 60) if len(kept) > 1 else 30)
    scale = (width + 2 * more) / WIDTH
    where = lambda i: (i + 0.5) * scale - more  # noqa: E731
    return [{"x": where(i), "x0": max(0, round(where(i - half))), "x1": min(width, round(where(i + half))),
             "score": float(h[i])} for i in kept if 0 < where(i) < width]


def find(signal: np.ndarray, bright: bool | None = None, net: dict | None = None, cut: float = CUT) -> list[dict]:
    """The lanes of a picture. When they fill only a part of its width, the network looks again at that part alone.

    The part reaches AROUND times the usual lane spacing past the outer lanes. No second look when it would take in more than MOST of the width.
    """
    net = net or load()
    signal = np.asarray(signal)
    bright = guess_bright(signal, net) if bright is None else bright
    lanes, width = _found(signal, bright, net, cut), signal.shape[1]
    if len(lanes) < 3:
        return lanes
    middles = [lane["x"] for lane in lanes]
    more = AROUND * float(np.median(np.diff(middles)))
    left, right = int(max(0, middles[0] - more)), int(min(width, middles[-1] + more))
    if right - left > MOST * width:
        return lanes
    again = _found(signal[:, left:right], bright, net, cut)
    return [{**lane, "x": lane["x"] + left, "x0": lane["x0"] + left, "x1": lane["x1"] + left} for lane in again] or lanes
