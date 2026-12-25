<p align="center"><img src="images/bandit-square.svg" width="300" alt="Bandit, a ringtail cut out of paper, sits in front of a gel. One lane of the gel is Bandit's striped tail."></p>

# The BandIt model

**Version 0.1, December 24, 2026.** This is the first public release. The model file is `lanefinder/lane_network.npz`, and its sha256 starts with `9329e582`.

A small network that finds the lanes in a picture of a gel. Andon Bio releases it free for noncommercial use. We're building it into BandIt, a free tool that labels gel figures. That tool isn't open yet.

Players of our game, Gel CAPTCHA, mark lanes and bands on published gels, and later versions learn from what they agree on. This version learned from no player's labels. Bandit, the ringtail above, hosts the game.

This model was partly inspired by [GelGenie](https://github.com/mattaq31/GelGenie), which showed that AI can find bands on gel images. We believe the community can take gel tools even further together.

GelGenie was made by Matthew Aquilina, Katherine Dunn and their colleagues at the University of Edinburgh. They openly shared their own pictures and some that other labs gave them. Our model learned from 67 of these, 27 of them from other labs. It uses none of GelGenie's code or networks. If you use our model, please cite [their paper](https://doi.org/10.1038/s41467-025-59189-0) too:

> Aquilina, M., Wu, N. J. W., Kwan, K., Bušić, F., Dodd, J., Nicolás-Sáenz, L., O'Callaghan, A., Bankhead, P. & Dunn, K. E. GelGenie: an AI-powered framework for gel electrophoresis image analysis. *Nature Communications* 16, 4087 (2025).

**What it does.** You give it a picture. It returns the middle of each lane, and says how sure it is. It works on DNA, RNA and protein gels, bright bands or dark.

**What it doesn't do.** It doesn't find bands, name ladders, read sizes or measure amounts. The sides it gives are estimates from the spacing between lanes.

## Run it

    pip install -r requirements.txt
    python -m lanefinder gel.tif --marked lanes.png

It needs only numpy and Pillow, took about a third of a second for each picture in our cloud computer, and sends nothing anywhere.

## How well it works

Tested once, on 75 published gels that we kept aside: 792 lanes from 32 labs. The model never learned from them.

| | Precision | Recall | F1 |
|---|---|---|---|
| Finding lanes | 95.0% | 96.3% | 95.7% |
| Finding bands | Not tested yet | | |
| Measuring bands | Not tested yet | | |

Claude, an AI, marked the correct lanes, and no person has checked their positions yet. [Methods and all results](benchmark/RESULTS.md) has the definitions, and the scores on a second set of 72 gels. We plan to put that set on Zenodo, so that you can test the model yourself.

## Versions

- **0.1, December 24, 2026.** Finds lanes.

The date is the day we finished the model and scored it. Each public release raises the second number: 0.2, then 0.3. Version 1.0 will have passed tests on lanes, bands and amounts, with answers marked by gel scientists or known from what was loaded. [Methods and all results](benchmark/RESULTS.md) says what each version was tested on.

## Where it fails

- **Faint lanes.** On the second set of gels, 12 of the 17 missed lanes are DNA lanes from one paper, and the other 5 are from one paper on proteins. It found 5 of the 16 lanes that Claude marked as unsure.
- **Stained protein gels.** They hold 10 of the 18 false lanes on that set.
- **Lanes that touch.** On drawn gels with lanes 3 pixels apart and the same bands in each, it sometimes found none (65 of 209 lanes missed).
- **Bare gel beside the outer lanes** is sometimes called a lane.
- **Pictures with no gel lanes.** It marked 3 lanes on 50 empty drawn pictures. Our own limit was 2, so it failed that test.
- **Trimming.** Cutting 1% off every side changed the number of lanes on 15 of 165 gels.
- **Several rows of wells, or two gels side by side,** need to be cut apart first.
- **Bright or dark** is guessed when you don't say. The guess was wrong on 1 of 80 rows of training gels.

Look at the lanes before you rely on them.

## What it learned from

1,473 lanes on 148 published gel pictures, all marked by Claude and checked by no person, and about 11,000 gels drawn by a program.

- 67 of the pictures are from GelGenie's published collection.
- 81 are from 44 other papers.

It started from no one else's network. `trained_on.json` lists every real gel, and `CREDITS.md` credits the authors. No gel from Andon Bio's lab was used, and no player's labels, because the game hadn't started. The program that draws the practice gels isn't included, so you can repeat the benchmark but not the training.

## What you may do with it

Free for noncommercial use. `LICENSES.md` says what covers the code, the model, the marks and the pictures.

Every model version we release stays free for noncommercial use under the license it came with, and we won’t withdraw that.

If you work at a company and want to run your own copy or build it into a product, write to bandit@andon.bio.

## How to name it in a paper

Andon Bio (2026). The BandIt model. Give the version number and the address of this repository.

Claude, an AI model, did most of this work, directed by people at Andon Bio.
