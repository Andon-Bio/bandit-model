<p align="center"><img src="images/bandit-square.svg" width="300" alt="Bandit, a ringtail cut out of paper, sits in front of a gel. One lane of the gel is Bandit's striped tail."></p>

# The BandIt model

**Version 0.1, December 24, 2026**

Labeling a gel figure by hand is slow: you find every lane, line up the names and annotate the ladder, then start over with the next gel. The BandIt model finds the lanes for you. Give it a picture of a nucleic acid or protein gel, with bright or dark bands, and it finds the middle of each lane and says how sure it is. It's free for noncommercial use.

Gel software often tries to do everything, so labeling one figure means finding your way around the rest. We're building a tool for one workflow: drop in your gel, identify your lanes, quantify bands (if desired), and get a labeled figure. The BandIt model will find the lanes for it. We want to combine human expertise with AI to automate more of the tedium of lab work, so that scientists can focus on the creative parts.

This model was partly inspired by [GelGenie](https://github.com/mattaq31/GelGenie), which showed that AI can find bands on gel images. We believe the community can take gel tools even further together.

## Start with the game

[Play Gel CAPTCHA](https://bandit.andon.bio) in your browser. You draw a box around each lane and click the bands on published gels, and your answers help train later versions of the BandIt model. Bandit, the ringtail above, is the game's mascot.

## How well it works

So far we have tested the BandIt model on finding lanes from 74 published gels that it had never seen. These gels contained 784 lanes and came from 32 labs.

| | Precision | Recall | F1 |
|---|---|---|---|
| Finding lanes | 95.4% | 96.2% | 95.8% |

Of the lanes the model reported, 95.4% were right (precision). Of the lanes on the gels, it found 96.2% (recall). F1 combines the two.

Claude, an AI, located the lanes by eye. A molecular biologist with >15 years of hands-on experience then checked and corrected them. [Methods and results](benchmark/RESULTS.md) explains how we scored the model and shows which gels it finds hardest.

## Use the model in your own analysis

If you analyze gels with your own scripts, the BandIt model can replace the step where you draw lanes by hand. It gives you the position of each lane in pixels, so your script can cut out the lanes, plot their profiles or measure their bands, for one gel or a folder of them.

    git clone https://github.com/Andon-Bio/bandit-model
    cd bandit-model
    pip install -r requirements.txt
    python -m lanefinder gel.tif --marked lanes.png

The last line prints the lanes in `gel.tif` as JSON and draws them in `lanes.png`, so you can check them. Each picture takes about a third of a second and stays on your computer.

## What it learned from

The BandIt model learned from 1,473 lanes on 148 published gel pictures, all located by Claude, an AI, and from about 11,000 gels drawn by a program. Of the pictures, 67 are from GelGenie's collection and 81 are from 44 other papers. [trained_on.json](trained_on.json) lists them all, and [CREDITS.md](CREDITS.md) credits the authors.

## License

You can use, change and share the BandIt model for noncommercial purposes under the [PolyForm Noncommercial license](LICENSE.md). Every version we release stays free for noncommercial use. [LICENSES.md](LICENSES.md) covers the code, the model and the pictures.

If you work at a company and want to run your own copy or build on this work, write to bandit@andon.bio.

## Cite it

> Andon Bio (2026). The BandIt model, version 0.1. https://github.com/Andon-Bio/bandit-model

## Try GelGenie too

[GelGenie](https://github.com/mattaq31/GelGenie) finds the bands on gel images. Matthew Aquilina, Katherine Dunn and their colleagues at the University of Edinburgh made it. They also openly shared gel pictures, some from other labs, that the BandIt model learned from. [Their paper](https://doi.org/10.1038/s41467-025-59189-0) describes how it works:

> Aquilina, M., Wu, N. J. W., Kwan, K., Bušić, F., Dodd, J., Nicolás-Sáenz, L., O'Callaghan, A., Bankhead, P. & Dunn, K. E. GelGenie: an AI-powered framework for gel electrophoresis image analysis. *Nature Communications* 16, 4087 (2025).
