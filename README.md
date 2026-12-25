<p align="center"><img src="images/bandit-square.svg" width="300" alt="Bandit, a ringtail cut out of paper, sits in front of a gel. One lane of the gel is Bandit's striped tail."></p>

# The BandIt model

**Version 0.1, December 24, 2026**

The BandIt model finds the lanes in a picture of a gel. Give it a DNA, RNA or protein gel, with bright bands or dark, and it returns the middle of each lane and how sure it is. It's free for noncommercial use.

The model will also find the lanes in BandIt, a gel labeling tool in the making: drop in a gel, type your lane names, and get a labeled figure.

You can help it learn by playing [Gel CAPTCHA](https://gel-captcha.pages.dev), a game where you mark the lanes and bands on published gels. Bandit, the ringtail above, is its mascot.

This model was partly inspired by [GelGenie](https://github.com/mattaq31/GelGenie), which showed that AI can find bands on gel images. We believe the community can take gel tools even further together.

## Run it

    pip install -r requirements.txt
    python -m lanefinder gel.tif --marked lanes.png

It needs only numpy and Pillow, takes about a third of a second for each picture, and runs entirely on your computer. `lanes.png` shows the lanes it found, so you can check them.

## How well it works

We tested the BandIt model once, on 75 published gels that we kept aside: 792 lanes from 32 labs.

| | Precision | Recall | F1 |
|---|---|---|---|
| Finding lanes | 95.0% | 96.3% | 95.7% |

Claude, an AI, marked the correct lanes, and no person has checked their positions yet. [Methods and all results](benchmark/RESULTS.md) has the definitions, the kinds of gels it finds hardest, and the scores on 72 more gels, which we used to choose an earlier version.

## What it learned from

The BandIt model learned from 1,473 lanes on 148 published gel pictures, all marked by Claude, an AI, and from about 11,000 gels drawn by a program. 67 of the pictures are from GelGenie's collection and 81 are from 44 other papers. [trained_on.json](trained_on.json) lists them all, and [CREDITS.md](CREDITS.md) credits the authors.

## Versions

- **0.1.** Finds lanes. Finished and scored on December 24, 2026.

## License

The BandIt model is free for noncommercial use under the [PolyForm Noncommercial license](LICENSE.md). Every version we release stays free for noncommercial use. [LICENSES.md](LICENSES.md) covers the code, the model, the lane marks and the pictures.

If you work at a company and want to run your own copy or build it into a product, write to bandit@andon.bio.

## Cite it

Andon Bio (2026). The BandIt model. Give the version number and the address of this repository.

Please cite GelGenie too. Matthew Aquilina, Katherine Dunn and their colleagues at the University of Edinburgh made it, and openly shared their own pictures and some that other labs gave them. [Their paper](https://doi.org/10.1038/s41467-025-59189-0):

> Aquilina, M., Wu, N. J. W., Kwan, K., Bušić, F., Dodd, J., Nicolás-Sáenz, L., O'Callaghan, A., Bankhead, P. & Dunn, K. E. GelGenie: an AI-powered framework for gel electrophoresis image analysis. *Nature Communications* 16, 4087 (2025).

Claude, an AI model, did most of this work, directed by people.
