# Methods and results

How well the BandIt model, version 0.1, finds the lanes on published gels. We fixed the model and the scoring rules first, then scored it on December 24, 2026.

## The main test

75 gels with 792 lanes, from 32 labs. The model had never seen these gels, or any others from the same labs.

| Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|
| 95.0% | 96.3% (94.0 to 98.8) | 95.7% | 29 | 40 | 52 of 75 |

- **Precision:** of the lanes the model reported, the share that were right.
- **Recall:** of the lanes on the gels, the share that the model found. The range in brackets is a 95% confidence interval. Gels from one lab are alike, so we worked it out by picking whole labs at random 10,000 times.
- **F1** combines the two.

## How we scored it

- **The task.** The model gets a picture of a gel, and whether its bands are bright or dark, and finds the middle of each lane. A picture with two rows of wells counts as two gels.
- **A lane is found** when a position the model reports lies at most 40% of the gel's usual lane spacing from the middle of the real lane. Each lane can be matched once, and every position left over is a false lane. So is a position on an empty lane. Lanes too unclear to be sure of count neither way.
- **The correct lanes.** Claude, an AI, located every lane by eye, using the authors' own lane labels. A second Claude located the lanes on 111 gels again without seeing the first answers, and no gel's lane count truly differed. One person counted the lanes on 20 gels. 14 counts were the same, 5 more were the same once the lanes Claude called unsure were included, and 1 differed. No person has checked the positions yet.

You can [score the model on your own gels](README.md) with the same program.

## A test on more familiar gels

433 lanes on gels from GelGenie's collection. The model had never seen these gels, but it learned from others by the same labs, so this test is easier. Here a lane counted as found when its middle lay inside the lane that the model reported.

| Precision | Recall | F1 | Lanes missed | False lanes |
|---|---|---|---|---|
| 98.4% | 98.2% | 98.3% | 8 | 7 |

## Which gels it finds hardest

Look at the lanes before you rely on them, above all in cases like these:

- **Faint lanes.** In another test, on 72 gels with 706 lanes, the model missed 17 lanes. 12 of them are DNA lanes from one paper, and the other 5 are from one paper on proteins. It also found only 5 of 16 lanes that Claude called unsure.
- **Stained protein gels.** They held 10 of the 18 false lanes in that same test of 72 gels.
- **Lanes that touch.** On drawn gels with lanes 3 pixels apart and the same bands in each, the model missed 65 of 209 lanes.
- **Bare gel beside the outer lanes.** The model sometimes calls it a lane.
- **Pictures with no lanes.** The model found 3 lanes on 50 empty drawn pictures.
- **Small changes to the picture.** Cutting 1% off every side changed the number of lanes on 15 of 165 gels.
- **Several rows of wells, or two gels side by side.** Cut them apart first.
- **Bright or dark bands.** The model guesses when you don't say. It guessed wrong on 1 of 80 rows of wells from the gels it learned from.
