# How well the BandIt model finds lanes

The BandIt model finds the lanes in a picture of a gel. We scored version 0.1 on December 24, 2026, on published gels that it had never seen.

## On gels from labs new to the model

75 gels with 792 lanes, from 32 labs.

| Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|
| 95.0% | 96.3% (94.0 to 98.8) | 95.7% | 29 | 40 | 52 of 75 |

- **Precision:** of the lanes the model reported, the share that were right.
- **Recall:** of the lanes on the gels, the share that the model found, with a 95% confidence interval.
- **F1** combines the two.

## On gels from labs the model has learned from

433 lanes on gels from [GelGenie](https://github.com/mattaq31/GelGenie)'s collection. The model learned from other gels by the same labs, so these are easier for it.

| Precision | Recall | F1 | Lanes missed | False lanes |
|---|---|---|---|---|
| 98.4% | 98.2% | 98.3% | 8 | 7 |

On these gels, a lane counted as found if its true middle lay between the left and right edges that the model reported for it.

## Which gels it finds hardest

Look at the lanes before you rely on them, above all in these cases:

- **Faint lanes.** Many of the lanes it misses are faint DNA lanes, and it often misses lanes that are almost invisible.
- **Tilted gels.** On one protein gel photographed at an angle, it missed 4 of 8 lanes.
- **Stained protein gels.** They get more false lanes than other kinds of gels.
- **Lanes that touch.** On computer-drawn gels with almost no space between the lanes, it missed 65 of 209 lanes.
- **Empty gel.** It sometimes reports a lane beside the outer lanes, or in a picture that has no lanes.
- **Cropping.** Cutting 1% off every side changed the number of lanes it found on 15 of 165 gels.
- **Several rows of wells, or two gels side by side.** Cut them apart first.
- **Bright or dark bands.** The model guesses which you have, and is occasionally wrong. You can tell it with `--bands bright` or `--bands dark`.

## How we scored it

- **Input.** The model got each picture and whether the bands were bright or dark. A picture with two rows of wells counted as two gels.
- **Correct lanes.** Claude, an AI, located every lane by eye, using the labels that the authors gave their lanes. As a check, a person counted the lanes on 20 gels. The counts matched on 14 gels, on 5 more once very unclear lanes were included, and differed on 1. No person has checked the positions yet.
- **Found lanes.** The model gives one position for each lane it finds. On the 75 gels, we counted a lane as found if that position was close enough to the lane's true middle: within 40% of the usual distance between neighboring lanes. If lanes are 50 pixels apart, that's 20 pixels.
- **False lanes.** Every position that didn't match a lane counted as a false lane. That includes a second position on the same lane, and a position on a lane with nothing in it.
- **Very unclear lanes** didn't count for or against the model.
- **Confidence interval.** Gels from one lab are alike, so we worked it out by picking whole labs at random 10,000 times.

You can [score the model on your own gels](README.md) with the same program.
