# Repeat the benchmark

1. Get the test gels, `gel-lane-benchmark.zip`, and unzip them. We plan to put them on Zenodo, and the link will be here. Each picture's license and paper are in `set.json`.
2. Run, from this folder:

       pip install -r requirements.txt
       python score.py /path/to/gel-lane-benchmark bandit_model --out results.json

It takes a few minutes. The top of `score.py` states the scoring rules. Then work out precision, recall and F1:

       python precision_recall.py /path/to/gel-lane-benchmark/set.json results.json

[RESULTS.md](RESULTS.md) has every score so far.

**Add your own method:** put a file in `methods/` with a line `ABOUT = "..."` and a function `lanes(pixels, bright)` that returns the middle of each lane in pixels. Please don't train or tune on these gels, or the score means nothing.

`make_set.py` and `credits.py` show how the set and its credits were made. `lanes_of.py` runs one method on one picture.
