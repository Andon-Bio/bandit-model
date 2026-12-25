<p align="center"><img src="images/bandit-square.svg" width="300" alt="Bandit, a ringtail cut out of paper, sits in front of a gel. One lane of the gel is Bandit's striped tail."></p>

# The BandIt model

**Version 0.1, December 24, 2026**

Labeling a gel figure by hand is slow: you find every lane, line up the names and match the ladder, and then do it again for the next gel. The BandIt model finds the lanes for you. Give it a picture of a nucleic acid or protein gel, with bright or dark bands, and it marks the middle of each lane and says how sure it is. It's free for noncommercial use.

We're building the model into a gel labeling tool, also called BandIt, where you drop in a gel, type your lane names and get a labeled figure. We want to combine scientists' expertise with AI to automate more of the tedium of lab work, so that scientists can focus on the creative parts.

You can help train later versions of the model by playing [Gel CAPTCHA](https://gel-captcha.pages.dev), a game where you mark the lanes and bands on published gels. Bandit, the ringtail above, is its mascot.

This model was partly inspired by [GelGenie](https://github.com/mattaq31/GelGenie), which showed that AI can find bands on gel images. We believe the community can take gel tools even further together.

## Run it

    pip install -r requirements.txt
    python -m lanefinder gel.tif --marked lanes.png

The first line installs numpy and Pillow, which are all the model needs. The second finds the lanes in `gel.tif` and draws them in `lanes.png`, so you can check them. It takes about a third of a second for each picture, and your gel stays on your computer.

## How well it works

We tested the BandIt model once, on 75 published gels that it had never seen. They hold 792 lanes and come from 32 labs.

| | Precision | Recall | F1 |
|---|---|---|---|
| Finding lanes | 95.0% | 96.3% | 95.7% |

Of the lanes the model marked, 95.0% were right (precision). Of the lanes on the gels, it found 96.3% (recall). F1 combines the two.

Claude, an AI, marked the correct lanes, and no person has checked their positions yet. [Methods and all results](benchmark/RESULTS.md) explains how we scored the model and shows which gels it finds hardest.

## What it learned from

The BandIt model learned from 1,473 lanes on 148 published gel pictures, all marked by Claude, an AI, and from about 11,000 gels drawn by a program. Of the pictures, 67 are from GelGenie's collection and 81 are from 44 other papers. [trained_on.json](trained_on.json) lists them all, and [CREDITS.md](CREDITS.md) credits the authors.

## License

You can use, change and share the BandIt model for noncommercial purposes under the [PolyForm Noncommercial license](LICENSE.md). Every version we release stays free for noncommercial use. [LICENSES.md](LICENSES.md) covers the code, the model, the lane marks and the pictures.

If you work at a company and want to run your own copy or build it into a product, write to bandit@andon.bio.

## Cite it

Andon Bio (2026). The BandIt model. Give the version number and the address of this repository. Claude, an AI model, did most of this work, directed by people.

Please cite GelGenie too. Matthew Aquilina, Katherine Dunn and their colleagues at the University of Edinburgh made it. They openly shared their own gel pictures, and some from other labs, and the BandIt model learned from them. [Their paper](https://doi.org/10.1038/s41467-025-59189-0):

> Aquilina, M., Wu, N. J. W., Kwan, K., Bušić, F., Dodd, J., Nicolás-Sáenz, L., O'Callaghan, A., Bankhead, P. & Dunn, K. E. GelGenie: an AI-powered framework for gel electrophoresis image analysis. *Nature Communications* 16, 4087 (2025).
