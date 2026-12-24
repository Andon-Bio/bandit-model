"""Score lane finders on marked gels.

    python score.py SET_FOLDER METHOD [METHOD ...] [--out results.json]

METHOD names a file in methods/ with a function `lanes(pixels, bright)` that returns the middle of each lane in
pixels. Every method gets the same thing: one row of wells at full width, and whether bands are bright or dark.
None gets the number of lanes.

The rules, written before any method was scored:
1. A found lane matches a marked lane when their middles are at most 0.4 of the usual space between that row's marked
   lanes apart (0.5 of the lane's width when only one lane is marked). Closest pairs first, one to one.
2. A marked lane with no match is missed.
3. A lane marked unsure never counts as missed, and finding it once isn't false.
4. Every other found lane is false, also on a place that the authors labeled and that holds nothing. How many of the
   false lanes lie on such places is reported too.
5. A row is right when it has nothing missed and nothing false.
A method that fails on a picture has found no lanes there; the number of failures is reported.
The ranges come from drawing whole labs again with replacement, 10,000 times, because gels from one lab are alike.
"""

import os

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(name, "1")  # one thread for each picture, or the pictures slow each other down

import argparse  # noqa: E402
import importlib  # noqa: E402
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parents[1])]
from lanefinder import read  # noqa: E402

Image.MAX_IMAGE_PIXELS = None


def reach(row):
    marks = sorted(row["lanes_x"] + row["unsure_lanes_x"])
    return 0.4 * float(np.median(np.diff(marks))) if len(marks) > 1 else 0.5 * row["lane_width"]


def compare(found, row):
    """Missed and false lanes, and how many unsure lanes were found."""
    marks = [(x, True) for x in row["lanes_x"]] + [(x, False) for x in row["unsure_lanes_x"]]
    pairs = sorted((abs(f - x), not sure, i, j) for i, f in enumerate(found) for j, (x, sure) in enumerate(marks))
    a, b, limit = set(), set(), reach(row)
    for away, _, i, j in pairs:
        if away <= limit and i not in a and j not in b:
            a.add(i)
            b.add(j)
    sure = len(row["lanes_x"])
    on_empty = sum(i not in a and any(abs(f - x) <= limit for x in row["empty_labeled_x"]) for i, f in enumerate(found))
    return {"false_on_empty": on_empty, "missed": sum(j not in b for j in range(sure)), "false": len(found) - len(a), "unsure_found": sum(j >= sure for j in b)}


def total(results, rows, key):
    return sum(results[r["id"]][key] for r in rows)


def summary(results, rows, draws=10_000):
    lanes = sum(len(r["lanes_x"]) for r in rows)
    labs = sorted({r["lab"] for r in rows})
    per = np.array([[sum(len(r["lanes_x"]) for r in rows if r["lab"] == lab)] +
                    [total(results, [r for r in rows if r["lab"] == lab], k) for k in ("missed", "false")] for lab in labs], float)
    drawn = per[np.random.default_rng(0).integers(len(labs), size=(draws, len(labs)))].sum(1)
    out = {"rows": len(rows), "labs": len(labs), "lanes": lanes}
    for n, k in enumerate(("missed", "false"), 1):
        out[k] = total(results, rows, k)
        out[k + "_percent"] = round(100 * out[k] / lanes, 1)
        out[k + "_range"] = [round(float(q), 1) for q in np.percentile(100 * drawn[:, n] / drawn[:, 0], [2.5, 97.5])]
    out["rows_right"] = sum(results[r["id"]]["missed"] + results[r["id"]]["false"] == 0 for r in rows)
    out["unsure"] = [total(results, rows, "unsure_found"), sum(len(r["unsure_lanes_x"]) for r in rows)]
    out["false_on_empty"] = total(results, rows, "false_on_empty")
    out["failed"] = sum("failed" in results[r["id"]] for r in rows)
    return out


def one(job):
    folder, name, row = job
    method = importlib.import_module(f"methods.{name}")
    x0, y0, x1, y1 = row["box"]
    pixels, failed, start = read(folder / row["picture"])[y0:y1, x0:x1], {}, time.time()
    try:
        found = [float(x) + x0 for x in method.lanes(pixels, row["bands"] == "bright")]
    except Exception as exc:  # a method that can't handle a picture is scored as finding nothing
        found, failed = [], {"failed": f"{type(exc).__name__}: {exc}"}
    return {**compare(found, row), "found_x": [round(f, 1) for f in found], "seconds": round(time.time() - start, 2), **failed}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("folder", type=Path)
    a.add_argument("methods", nargs="+")
    a.add_argument("--out", type=Path)
    a.add_argument("--at-once", type=int, default=4, help="pictures at a time")
    a = a.parse_args()
    rows, saved = json.loads((a.folder / "set.json").read_text()), {}
    for name in a.methods:
        importlib.import_module(f"methods.{name}")  # stops here if something it needs is missing
        with ProcessPoolExecutor(a.at_once) as pool:
            results = dict(zip((r["id"] for r in rows), pool.map(one, [(a.folder, name, r) for r in rows])))
        method = importlib.import_module(f"methods.{name}")
        saved[name] = {"about": method.ABOUT, "all": summary(results, rows),
                       "by_kind": {k: summary(results, [r for r in rows if r["kind"] == k]) for k in sorted({r["kind"] for r in rows})},
                       "seconds_a_row": round(float(np.median([r["seconds"] for r in results.values()])), 2), "rows": results}
        s = saved[name]["all"]
        print(f"{name:12} missed {s['missed']:4} ({s['missed_percent']}%, {s['missed_range'][0]} to {s['missed_range'][1]})   "
              f"false {s['false']:4} ({s['false_percent']}%, {s['false_range'][0]} to {s['false_range'][1]})   "
              f"({s['false_on_empty']} on empty places)   rows right {s['rows_right']} of {s['rows']}   unsure found {s['unsure'][0]} of {s['unsure'][1]}   "
              f"failed {s['failed']}   {saved[name]['seconds_a_row']} s a row", flush=True)
    if a.out:
        a.out.write_text(json.dumps(saved, indent=1))


if __name__ == "__main__":
    main()
