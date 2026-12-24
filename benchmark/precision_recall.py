"""Precision, recall and F1 for lanes, from a results.json that score.py saved. Runs no model and opens no picture.

    python precision_recall.py SET_FOLDER/set.json results.json

Prints totals only: no gel, paper or lab is named.
Unsure lanes count neither way, as in score.py. Ranges: 95%, from drawing whole labs again 10,000 times.
"""
import json
import sys

import numpy as np

rows, saved = (json.load(open(p)) for p in sys.argv[1:3])
labs = sorted({r["lab"] for r in rows})
pick = np.random.default_rng(0).integers(len(labs), size=(10_000, len(labs)))


def stats(counts):
    right, false, missed = np.moveaxis(np.asarray(counts, float), -1, 0)
    return 100 * np.stack([right / np.maximum(right + false, 1), right / (right + missed), 2 * right / (2 * right + false + missed)], -1)


def text(value, drawn):
    low, high = np.percentile(drawn, [2.5, 97.5], axis=0)
    return "   ".join(f"{n} {v:.1f} ({a:.1f} to {b:.1f})" for n, v, a, b in zip(("precision", "recall", "F1"), value, low, high))


print(f"{len(rows)} rows of wells, {len({r['picture'] for r in rows})} pictures, {len(labs)} labs, {sum(len(r['lanes_x']) for r in rows)} lanes")
for name, method in saved.items():
    per = np.zeros((len(labs), 3))
    for r in rows:
        got = method["rows"][r["id"]]
        per[labs.index(r["lab"])] += [len(r["lanes_x"]) - got["missed"], got["false"], got["missed"]]
    drawn = stats(per[pick].sum(1))
    print(f"{name:12} right {per[:, 0].sum():.0f} false {per[:, 1].sum():.0f} missed {per[:, 2].sum():.0f}   {text(stats(per.sum(0)), drawn)}")
