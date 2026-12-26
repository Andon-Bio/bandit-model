# How well the BandIt model finds lanes

The BandIt model finds the lanes in a picture of a gel. We scored versions 0.1.5 and 0.1 on December 26, 2026, on the same published gels, which neither had learned from.

## Version 0.1.5 beside version 0.1

60 gels with 753 lanes, from 40 labs. The model got the picture and nothing else. Claude, an AI, had cropped 18 of the 60 pictures to one gel with one row of wells.

| | Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|---|
| Version 0.1.5 | 98.8% | 96.7% | 97.7% (96.4 to 98.8) | 25 | 9 | 41 of 60 |
| Version 0.1 | 97.1% | 93.0% | 95.0% (92.3 to 97.2) | 53 | 21 | 36 of 60 |

- **Precision:** of the lanes the model reported, the share that were right.
- **Recall:** of the lanes on the gels, the share that the model found.
- **F1** combines the two.

Version 0.1.5 is better: its F1 is 2.7 points higher (0.9 to 5.1). The ranges on this page are 95% confidence intervals.

| Kind of gel | Gels | Lanes | F1, version 0.1.5 | F1, version 0.1 | Difference in points |
|---|---|---|---|---|---|
| Protein | 26 | 294 | 98.3% | 95.5% | 2.7 (-0.2 to 6.5) |
| DNA or RNA on agarose | 24 | 324 | 98.0% | 95.9% | 2.1 (0.0 to 6.7) |
| DNA or RNA on polyacrylamide | 10 | 135 | 95.9% | 91.5% | 4.4 (2.0 to 6.2) |
| Any kind, 15 lanes or more | 20 | 390 | 97.4% | 95.7% | 1.7 (0.4 to 3.4) |

Version 0.1.5 was right about bright or dark bands on 60 of the 60 gels, and version 0.1 on 59. A program worked out the right answers from the pixels in the lane boxes, and Claude, an AI, corrected one of them. No person has checked them.

## On uncropped pictures

The model expects one gel with one row of wells. Claude, an AI, had cropped 18 of the 60 pictures to that. Here both versions got those 18 pictures uncropped:

| | Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|---|
| Version 0.1.5 | 96.5% | 92.7% | 94.6% (90.5 to 97.9) | 55 | 25 | 39 of 60 |
| Version 0.1 | 94.7% | 83.5% | 88.8% (82.8 to 93.9) | 124 | 35 | 32 of 60 |

Nobody has located the lanes to the left or right of the scored part, so we didn't count what the model reported there: 29 lanes for version 0.1.5 and 32 for version 0.1. Two of the 60 picture files from the authors hold a note that turns the picture sideways. We scored both without that note, in both tables. Version 0.1.5 has the higher F1 here too, by 5.8 points (2.3 to 10.3). Crop your picture to one gel with one row of wells first.

## What changed since version 0.1

| | Version 0.1 | Version 0.1.5 |
|---|---|---|
| Published gels it learned lanes from | 1,473 lanes on 148 pictures | 2,467 lanes on 254 pictures |
| Where they come from | GelGenie and 44 papers | GelGenie and 150 papers and data sets |
| Gels drawn by a program | about 11,000 | about 19,000. The new ones have up to 60 lanes, and more of them lean, bend, or have comb teeth, printed labels or dirt |
| Training | 3,100 steps, the last 300 with published gels | the same, then 4,000 more steps, all with published gels |
| Close-ups in training | none | more than half of the practice pictures in the new steps |
| How it looks at a picture | once, at the whole picture | once at the whole picture, then again at the part that holds the lanes |
| How it tells bright from dark bands | it compares the brightest and darkest parts of the picture | the network reads the picture as it is and as a negative, and a small rule picks the one that looks like a gel. The rule learned from 359 published gels |

The design and size of the network are the same. Each step used 16 pictures.

To see what each change adds, we made them one after another and tried them on 172 other published gels with 1,702 lanes. The model got the picture and nothing else. Claude had cropped 24 of the pictures to one gel with one row of wells:

| | Lanes missed | False lanes | F1 |
|---|---|---|---|
| Version 0.1 | 74 | 64 | 95.9% |
| With the new training | 67 | 29 | 97.1% |
| With the second look as well | 57 | 24 | 97.6% |
| Version 0.1.5, with the step for bright or dark bands as well | 23 | 24 | 98.6% |

The step for bright or dark bands also learned from these 172 gels, so the last row may be a little too good. When we left out each gel's lab while it learned, it was still right on all 172. We tested the finished step once on 236 other published gels, each from a different lab that it had never seen: it was right on 233, and version 0.1's way was right on 218.

Claude, an AI, located the lanes and read bright or dark on all these gels and on the gels the model learned from. No person has checked them.

## Which gels it finds hardest

Look at the lanes before you rely on them, above all in these cases:

- **Polyacrylamide gels of DNA or RNA.** Version 0.1.5 made 11 mistakes on 135 lanes, against 13 on 324 lanes for agarose.
- **Many narrow lanes in a small part of the picture, and overloaded lanes that run together.** On another 60 published gels, three such gels held 16 of the 20 lanes that it missed. Crop the picture to the gel first.
- **Tilted gels.** When we turned those 60 gels by 5 degrees, its mistakes rose from 25 to 111. Version 0.1 made 155. Straighten the picture first.
- **Empty gel.** It reported 3 lanes on 50 computer-drawn pictures that have none. Version 0.1 reported 6.
- **Several rows of wells, or two gels side by side.** Crop to one row of one gel first. On 172 published gels with 1,702 lanes, its mistakes rose from 47 to 114 when it got 24 of the pictures uncropped.
- **A small gel on a white page, or a very dark picture.** Here it sometimes takes bright bands for dark ones. You can tell it with `--bands bright` or `--bands dark`.

Claude, an AI, located the lanes on the gels for these checks, except in the first line. No person has checked them.

## How we scored it

- **Gels.** The 60 gels are 26 of protein, 24 agarose and 10 polyacrylamide gels of DNA or RNA. None comes from a paper that the model learned from, or from one with the same last or corresponding author. We couldn't compare the authors with those of GelGenie's gels.
- **Input.** Both versions got the picture and nothing else: not whether the bands were bright or dark, not the number of lanes and not the kind of gel. Claude had cropped 18 of the 60 pictures to one gel with one row of wells.
- **Scored before.** We first scored both versions on these 60 gels on December 25, 2026, and told them whether the bands were bright or dark. F1 was then 97.7% for version 0.1.5 and 94.9% for version 0.1. We added the new step after that, and it learned nothing from these gels.
- **Correct lanes.** A molecular biologist with >15 years of hands-on experience boxed the lanes. For some gels they boxed the outer lanes, a program that looks for lanes in the picture placed the boxes between them, and they checked those. That program isn't the BandIt model.
- **Found lanes.** The model gives one position for each lane it finds. We counted a lane as found if that position was close enough to the middle of its box: within 40% of the usual distance between neighboring lanes. If lanes are 50 pixels apart, that's 20 pixels.
- **False lanes.** Every position that didn't match a lane counted as a false lane. That includes a second position on the same lane, and a position on a lane with nothing in it.
- **Very unclear lanes**, 43 of them, didn't count for or against the model.
- **Confidence interval.** Gels from one lab are alike, so we worked it out by picking whole labs at random 10,000 times, the same labs for both versions.

[scores-0.1.5.json](scores-0.1.5.json) holds these numbers for programs to read. You can [score the model on your own gels](README.md) with the same program.

## Version 0.1, December 24, 2026

These are the scores that version 0.1 came out with, on other gels. Compare the two versions only on the 60 gels above.

In these tests, version 0.1 was told whether the bands were bright or dark. For the 74 gels, Claude had also cropped 10 pictures to remove handwriting or white margins, and cut one picture with two rows of wells into one piece per row. On the 172 gels above, version 0.1 made 106 mistakes when it was told about the bands and 138 when it wasn't.

### On gels from labs new to the model

74 gels with 784 lanes, from 32 labs.

| Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|
| 95.4% (90.5 to 98.2) | 96.2% (93.9 to 98.6) | 95.8% (93.2 to 97.4) | 30 | 36 | 51 of 74 |

| Kind of gel | Gels | Lanes | Lanes missed | False lanes |
|---|---|---|---|---|
| RNA gels and polyacrylamide gels | 20 | 248 | 5 | 3 |
| Stained protein | 17 | 167 | 10 | 11 |
| Fluorescence | 16 | 186 | 11 | 0 |
| DNA on agarose | 13 | 128 | 4 | 9 |
| Northern blots | 6 | 36 | 0 | 6 |
| Fluorescent northern blots | 2 | 19 | 0 | 7 |

A molecular biologist checked the lanes on December 25, 2026, and we scored version 0.1 again. Before the check, on 75 gels, precision was 95.0%, recall 96.3% and F1 95.7%.

### On gels from labs the model has learned from

433 lanes on gels from [GelGenie](https://github.com/mattaq31/GelGenie)'s collection. The model learned from other gels by the same labs, so these are easier for it. A picture with two rows of wells counted as two gels here too.

| Precision | Recall | F1 | Lanes missed | False lanes |
|---|---|---|---|---|
| 98.4% | 98.2% | 98.3% | 8 | 7 |

On these gels, a lane counted as found if its true middle lay between the left and right edges that the model reported for it.

Claude, an AI, first located every lane by eye, using the labels that the authors gave their lanes. A molecular biologist with >15 years of hands-on experience then checked the lanes on the 75 gels, with Claude's lanes drawn on the pictures. They added 5 lanes, moved 4 and left out one gel whose lanes they couldn't tell. No person has checked the other 433 lanes.
