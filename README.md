<p align="center"><img src="images/bandit-square.svg" width="300" alt="Bandit, a ringtail cut out of paper, sits in front of a gel. One lane of the gel is Bandit's striped tail."></p>

# The BandIt model

**Version 0.1.5, December 26, 2026**

Labeling a gel figure by hand is slow: you find every lane, line up the names and annotate the ladder, then start over with the next gel. The BandIt model finds the lanes for you. Give it a picture of a nucleic acid or protein gel. It works out whether the bands are bright or dark, finds the middle of each lane and says how sure it is. It's free for noncommercial use.

Gel software often tries to do everything, so labeling one figure means finding your way around the rest. We're building a tool for one workflow: drop in your gel, identify your lanes, quantify bands (if desired), and get a labeled figure. The BandIt model will find the lanes for it. We want to combine human expertise with AI to automate more of the tedium of lab work, so that scientists can focus on the creative parts.

This model was partly inspired by [GelGenie](https://github.com/mattaq31/GelGenie), which showed that AI can find bands on gel images. We believe the community can take gel tools even further together.

## Start with the game

[Play Gel CAPTCHA](https://bandit.andon.bio) in your browser. You draw a box around each lane and click the bands on published gels, and your answers help train later versions of the BandIt model. Bandit, the ringtail above, is the game's mascot.

## How well it works

**The task:** look at a picture of a gel and mark the middle of every lane, with no other help. A mark is right if it lands close to the middle of a real lane.

**The test:** 60 published gels from 40 labs, with 753 lanes. The model hadn't learned from any of them. A molecular biologist with >15 years of hands-on experience boxed or checked every lane, and we compared the model's marks with those boxes.

**The result:** version 0.1.5 found 698 of the 753 lanes and missed 55. It also marked 25 places that weren't lanes. On 39 of the 60 gels, it got every lane right.

| | Lanes found | Lanes missed | False lanes | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| Version 0.1.5 | 698 | 55 | 25 | 96.5% | 92.7% | 94.6% |
| Version 0.1 | 629 | 124 | 35 | 94.7% | 83.5% | 88.8% |

Precision is the share of its marks that were right. Recall is the share of real lanes it found. F1 combines the two.

**It works best on one gel with one row of wells.** If your picture shows more, crop it first.

[Methods and results](benchmark/RESULTS.md) explains how we scored the model and shows which gels it finds hardest.

## What's new in version 0.1.5

- **It tells bright from dark bands by itself.** Some gels have bright bands and some have dark ones, and the model has to know which. On 236 other published gels, version 0.1.5 got 233 right and version 0.1 got 218.
- **More published gels.** It learned lanes from 254 pictures instead of 148.
- **More difficult practice gels.** A program drew 8,000 more, with up to 60 lanes and with leaning or bent lanes.
- **A second look.** Version 0.1 looked once, at the whole picture. Version 0.1.5 then looks again at the part that holds the lanes, so it misses fewer narrow ones.

[What changed since version 0.1](benchmark/RESULTS.md#what-changed-since-version-01) shows how much each change adds.

## Use the model in your own analysis

If you analyze gels with your own scripts, the BandIt model can replace the step where you draw lanes by hand. It gives you the position of each lane in pixels, so your script can cut out the lanes, plot their profiles or measure their bands, for one gel or a folder of them.

    git clone https://github.com/Andon-Bio/bandit-model
    cd bandit-model
    pip install -r requirements.txt
    python -m lanefinder gel.tif --marked lanes.png

The last line prints the lanes in `gel.tif` as JSON and draws them in `lanes.png`, so you can check them. Each picture takes about half a second and stays on your computer.

## What it learned from

The BandIt model learned where lanes are from 2,467 lanes on 254 published gel pictures, and from about 19,000 gels drawn by a program. Of these pictures, 67 are from GelGenie's collection and 187 are from 150 papers and data sets. The step that tells bright from dark bands learned from those 187 and 172 more. Together that's 426 published gel pictures, from GelGenie and 302 other papers and data sets. Claude, an AI, located the lanes and worked out, by eye or with a program, whether bands are bright or dark. [trained_on.json](trained_on.json) lists them all, and [CREDITS.md](CREDITS.md) credits the authors.

## License

You can use, change and share the BandIt model for noncommercial purposes under the [PolyForm Noncommercial license](LICENSE.md). Every version we release stays free for noncommercial use. [LICENSES.md](LICENSES.md) covers the code, the model and the pictures.

If you work at a company and want to run your own copy or build on this work, write to bandit@andon.bio.

## Cite it

> Andon Bio (2026). The BandIt model, version 0.1.5. https://github.com/Andon-Bio/bandit-model

## Try GelGenie too

[GelGenie](https://github.com/mattaq31/GelGenie) finds the bands on gel images. Matthew Aquilina, Katherine Dunn and their colleagues at the University of Edinburgh made it. They also openly shared gel pictures, some from other labs, that the BandIt model learned from. [Their paper](https://doi.org/10.1038/s41467-025-59189-0) describes how it works:

> Aquilina, M., Wu, N. J. W., Kwan, K., Bušić, F., Dodd, J., Nicolás-Sáenz, L., O'Callaghan, A., Bankhead, P. & Dunn, K. E. GelGenie: an AI-powered framework for gel electrophoresis image analysis. *Nature Communications* 16, 4087 (2025).
