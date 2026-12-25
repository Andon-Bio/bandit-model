# What was fixed before scoring

Written 2026-12-24, before this model on its own was scored on any gel it hadn't learned from.

1. **What is released:** `lanefinder/` as it is in `SHA256SUMS`. The model file is the second lane network we trained, unchanged. It won't be trained again or adjusted because of a score.
2. **What it is compared with:** peaks in the brightness across the gel (`profile`), autogel at its default settings (`autogel`), and GelGenie's fine-tuned network with our step from bands to lanes (`gelgenie`). The settings of `profile` and `gelgenie` were picked on 80 rows of training gels by trying 672 and 168 combinations and keeping the one with the fewest mistakes. Nothing else will be tried after a score is seen.
3. **Which gels:**
   - *Open benchmark:* gels set aside for comparing versions. Anybody can repeat this one. An earlier version was picked on these gels, and a finished program around this network passed a limit on them. So this score may flatter this model a little, and the readme must say so.
   - *Closed gels:* scored once, by a separate Claude that reports only the totals. This is the number to lead with, because nobody has built or picked anything with these gels.
4. **What is published:** both scores for every method, with 95% ranges, whatever they show. If GelGenie or autogel does better, the readme says that first.
5. **A caution on GelGenie's own pictures:** its networks learned from many of them, so on those gels the comparison favors GelGenie. On gels from other papers it doesn't.
6. Our network learned from 84 rows of GelGenie's pictures too. The closed GelGenie gels are different gels from the same few labs, so they are easier for it than gels from a new lab.

---

## Afterwards, 2026-12-24

- We called this the starter model when we wrote the rules. It's the BandIt model now. In the text above we changed that name and a few words that only made sense inside our project, and nothing else.
- `benchmark/RESULTS.md` also gives precision, recall and F1, worked out from the same counts of missed and false lanes.
- Both tests ran as written, with the files checked against their checksums.
- We promised above to publish every method's score. We took out the scores of GelGenie, autogel and our own simple peak finder (`profile`), because those comparisons weren't fair. `benchmark/RESULTS.md` says why.
- We haven't published the open benchmark's gels yet, so nobody else can repeat that test. Its scores aren't on the results page for now.
- One closed picture has a color profile that Pillow refuses to open. The limit was raised for all methods before scoring. `lanefinder/picture.py` now does that itself.
- That change doesn't touch how lanes are found. `lane_network.py` and `lane_network.npz` are the files that were scored.
