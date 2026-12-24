"""Turn a folder of marked gels (gels.json and pictures/) into a benchmark set: one entry for each row of wells.

    python make_set.py MARKED_FOLDER SET_FOLDER

Left out, by rules fixed before any method was scored: gels an earlier lane finder had already run on
(`seen_before_sorting`), and second pictures of the same membrane or gel.
"""

import json
import shutil
import sys
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = None


def used(gels):
    seen, out = set(), []
    for g in gels:
        same = g.get("same_membrane_or_scan_as") or []
        same = [str(s) for s in (same if isinstance(same, list) else [same])]
        me = str(g["id"]).split("-")[-1]
        if g.get("seen_before_sorting") or any(s in seen or s.split("-")[-1] in seen for s in same):
            continue
        seen |= {str(g["id"]), me}
        out.append(g)
    return out


def rows(g, height):
    """Each row of wells, cut halfway between one row's lanes and the next row's."""
    marked = [r for r in g["rows"] if r["lanes"]]
    span = lambda r: (min(p[1] for l in r["lanes"] for p in l["outline"]), max(p[1] for l in r["lanes"] for p in l["outline"]))
    marked.sort(key=lambda r: span(r)[0])
    spans = [span(r) for r in marked]
    for n, r in enumerate(marked):
        top = int((spans[n - 1][1] + spans[n][0]) / 2) if n else 0
        foot = int((spans[n][1] + spans[n + 1][0]) / 2) if n < len(marked) - 1 else height
        middles = [l["middle_x"] for l in r["lanes"]]
        # a picture with one row keeps all its marks; with more rows, each mark goes to the row that holds it
        pick = lambda xs: sorted({x for x in xs if len(marked) == 1 or min(abs(x - m) for m in middles) < 2})
        widths = [max(p[0] for p in l["outline"]) - min(p[0] for p in l["outline"]) for l in r["lanes"]]
        yield n, top, foot, pick(g["lanes_x"]), pick(g["unsure_lanes_x"]), pick(g["empty_labeled_x"]), sorted(widths)[len(widths) // 2]


def main(source, target):
    source, target = Path(source), Path(target)
    (target / "pictures").mkdir(parents=True, exist_ok=True)
    out = []
    for g in used(json.loads((source / "gels.json").read_text())):
        name = Path(g["picture"]).name
        shutil.copyfile(source / g["picture"], target / "pictures" / name)
        with Image.open(source / g["picture"]) as im:
            width, height = im.size
        for n, top, foot, lanes, unsure, empty, lane_width in rows(g, height):
            out.append({
                "id": f"{g['id']}-row{n + 1}", "picture": f"pictures/{name}", "box": [0, top, width, foot], "bands": g["bands"],
                "lanes_x": lanes, "unsure_lanes_x": unsure, "empty_labeled_x": empty, "lane_width": round(lane_width, 1),
                "kind": g["kind"], "lab": g.get("lab_group") or g["group"], "paper": g["title"], "doi": g["doi"],
                "license": g["license"], "source_file": g["source_file"], "file_in_zip": g.get("file_in_zip"),
                "changed": "cropped" if g.get("cropped") else None, "retouched": g.get("retouched"), "marked_by": g["marked_by"],
            })
    (target / "set.json").write_text(json.dumps(out, indent=1))
    print(len({r["picture"] for r in out}), "pictures,", len(out), "rows of wells,", sum(len(r["lanes_x"]) for r in out), "lanes,",
          len({r["lab"] for r in out}), "labs")


if __name__ == "__main__":
    main(*sys.argv[1:])
