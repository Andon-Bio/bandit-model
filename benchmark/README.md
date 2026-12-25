# Score a lane finder on your own gels

`score.py` is the program that scored the BandIt model. The scoring rules are at the top of the file, and [RESULTS.md](RESULTS.md) has the scores.

To score the model on gels of your own, make a folder with your pictures and a file called `set.json`, with one entry for each row of wells:

    [{"id": "gel1", "picture": "gel1.png", "box": [0, 0, 600, 400], "bands": "dark",
      "lanes_x": [100, 180, 260], "unsure_lanes_x": [], "empty_labeled_x": [],
      "lane_width": 60, "kind": "protein", "lab": "ours"}]

`box` is the part of the picture to use, as left, top, right and bottom. `lanes_x` holds the middle of each lane, `unsure_lanes_x` the middle of each lane that's too unclear to count, and `empty_labeled_x` the middle of each empty lane. All positions are in pixels. `kind` and `lab` are names you choose, to group the gels.

Then run, from this folder:

    pip install -r requirements.txt
    python score.py /path/to/folder bandit_model --out results.json
    python precision_recall.py /path/to/folder/set.json results.json

**Score another method:** put a file in `methods/` with a line `ABOUT = "..."` and a function `lanes(pixels, bright)` that returns the middle of each lane in pixels. Then give its name to `score.py`.
