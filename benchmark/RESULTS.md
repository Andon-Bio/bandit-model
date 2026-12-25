# How well the BandIt model finds lanes

The BandIt model finds the lanes in a picture of a gel. We scored version 0.1 on December 24, 2026, on published gels that it had never seen.

## On gels from labs new to the model

74 gels with 784 lanes, from 32 labs.

| Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|
| 95.4% (90.5 to 98.2) | 96.2% (93.9 to 98.6) | 95.8% (93.2 to 97.4) | 30 | 36 | 51 of 74 |

- **Precision:** of the lanes the model reported, the share that were right.
- **Recall:** of the lanes on the gels, the share that the model found.
- **F1** combines the two.

The ranges are 95% confidence intervals.

| Kind of gel | Gels | Lanes | Lanes missed | False lanes |
|---|---|---|---|---|
| RNA gels and polyacrylamide gels | 20 | 248 | 5 | 3 |
| Stained protein | 17 | 167 | 10 | 11 |
| Fluorescence | 16 | 186 | 11 | 0 |
| DNA on agarose | 13 | 128 | 4 | 9 |
| Northern blots | 6 | 36 | 0 | 6 |
| Fluorescent northern blots | 2 | 19 | 0 | 7 |

A molecular biologist checked the lanes on December 25, 2026, and we scored version 0.1 again. Before the check, on 75 gels, precision was 95.0%, recall 96.3% and F1 95.7%.

## On gels from labs the model has learned from

433 lanes on gels from [GelGenie](https://github.com/mattaq31/GelGenie)'s collection. The model learned from other gels by the same labs, so these are easier for it.

| Precision | Recall | F1 | Lanes missed | False lanes |
|---|---|---|---|---|
| 98.4% | 98.2% | 98.3% | 8 | 7 |

On these gels, a lane counted as found if its true middle lay between the left and right edges that the model reported for it.

## Which gels it finds hardest

Look at the lanes before you rely on them, above all in these cases:

- **Faint lanes.** It often misses lanes that are almost invisible.
- **Tilted gels.** On one protein gel photographed at an angle, it missed 4 of 8 lanes.
- **Lanes that touch.** On computer-drawn gels with almost no space between the lanes, it missed 65 of 209 lanes.
- **Empty gel.** It sometimes reports a lane beside the outer lanes, or in a picture that has no lanes.
- **Cropping.** Cutting 1% off every side changed the number of lanes it found on 15 of 165 gels.
- **Several rows of wells, or two gels side by side.** Cut them apart first.
- **Bright or dark bands.** The model guesses which you have, and is occasionally wrong. You can tell it with `--bands bright` or `--bands dark`.

## How we scored it

- **Input.** The model got each picture and whether the bands were bright or dark. A picture with two rows of wells counted as two gels.
- **Correct lanes.** Claude, an AI, first located every lane by eye, using the labels that the authors gave their lanes. A molecular biologist with >15 years of hands-on experience then checked the lanes on the 75 gels, with Claude's lanes drawn on the pictures. They added 5 lanes, whose bands sit high up and which Claude had taken for empty, and moved 4. Seeing Claude's lanes can make it easier to agree with them. On the other 433 lanes, no person has checked the positions yet.
- **One gel left out.** On one of the 75 gels, the molecular biologist couldn't tell where the lanes were. On the other 74, Claude's first lanes gave precision 94.9%, recall 96.3% and F1 95.6%.
- **Found lanes.** The model gives one position for each lane it finds. On the 74 gels, we counted a lane as found if that position was close enough to the lane's true middle: within 40% of the usual distance between neighboring lanes. If lanes are 50 pixels apart, that's 20 pixels.
- **False lanes.** Every position that didn't match a lane counted as a false lane. That includes a second position on the same lane, and a position on a lane with nothing in it.
- **Very unclear lanes** didn't count for or against the model.
- **Confidence interval.** Gels from one lab are alike, so we worked it out by picking whole labs at random 10,000 times.

You can [score the model on your own gels](README.md) with the same program.
