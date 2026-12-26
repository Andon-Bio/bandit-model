# How well the BandIt model finds lanes

The BandIt model finds the lanes in a picture of a gel. We scored versions 0.1.5 and 0.1 on December 26, 2026, on the same published gels, which neither had learned from.

## Version 0.1.5 beside version 0.1

60 gels with 753 lanes, from 40 labs. The model got the published picture and nothing else.

| | Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|---|
| Version 0.1.5 | 96.5% | 92.7% | 94.6% (90.5 to 97.9) | 55 | 25 | 39 of 60 |
| Version 0.1 | 94.7% | 83.5% | 88.8% (82.8 to 93.9) | 124 | 35 | 32 of 60 |

- **Precision:** of the lanes the model reported, the share that were right.
- **Recall:** of the lanes on the gels, the share that the model found.
- **F1** combines the two.

Version 0.1.5 is better: its F1 is 5.8 points higher (2.3 to 10.3). The ranges on this page are 95% confidence intervals.

| Kind of gel | Gels | Lanes | F1, version 0.1.5 | F1, version 0.1 | Difference in points |
|---|---|---|---|---|---|
| Protein | 26 | 294 | 95.7% | 91.5% | 4.2 (-0.0 to 8.6) |
| DNA or RNA on agarose | 24 | 324 | 97.7% | 90.3% | 7.4 (0.3 to 16.9) |
| DNA or RNA on polyacrylamide | 10 | 135 | 84.3% | 78.7% | 5.6 (2.3 to 9.9) |
| Any kind, 15 lanes or more | 20 | 390 | 92.4% | 84.6% | 7.8 (2.0 to 16.3) |

18 of the 60 pictures show more than the row of lanes that we scored. Nobody has located the lanes to the left or right of that row, so we didn't count what the model reported there: 29 lanes for version 0.1.5 and 32 for version 0.1.

Version 0.1.5 was right about bright or dark bands on 60 of the 60 gels, and version 0.1 on 59. A program worked out the right answers from the pixels in the lane boxes, and Claude, an AI, corrected one of them. No person has checked them.

The scores first published for version 0.1 were higher. For those, Claude had cropped some of the pictures, and the model had been told whether the bands were bright or dark.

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

To see what each change adds, we made them one after another and tried them on 171 other published gels with 1,695 lanes. The model got the published picture and nothing else. As above, lanes to the left or right of the scored row weren't counted:

| | Lanes missed | False lanes | F1 |
|---|---|---|---|
| Version 0.1 | 114 | 78 | 94.3% |
| With the new training | 87 | 61 | 95.6% |
| With the second look as well | 68 | 63 | 96.1% |
| Version 0.1.5, with the step for bright or dark bands as well | 39 | 63 | 97.0% |

The step for bright or dark bands also learned from these 171 gels, so the last row may be a little too good. We tested the finished step once on 236 other published gels, each from a different lab that it had never seen: it was right on 233, and version 0.1's way was right on 218.

Claude, an AI, located the lanes and read bright or dark on all these gels and on the gels the model learned from. No person has checked them.

### The same help for both versions

This table only compares the two versions. Before the test, Claude, an AI, had cropped 18 of the 60 pictures to one gel with one row of wells. Both versions got the same pictures and nothing else. The table at the top shows what the model does without that help.

| | Precision | Recall | F1 | Lanes missed | False lanes | Gels with every lane right |
|---|---|---|---|---|---|---|
| Version 0.1.5 | 98.8% | 96.7% | 97.7% (96.4 to 98.8) | 25 | 9 | 41 of 60 |
| Version 0.1 | 97.1% | 93.0% | 95.0% (92.3 to 97.2) | 53 | 21 | 36 of 60 |

The F1 of version 0.1.5 is 2.7 points higher here (0.9 to 5.1).

## Which gels it finds hardest

Look at the lanes before you rely on them, above all in these cases:

- **Several rows of wells, or two gels side by side.** Crop to one row of one gel first. On the 171 gels above, version 0.1.5 made 102 mistakes, and 58 of them were on the 23 pictures that showed more than the row we scored.
- **Polyacrylamide gels of DNA or RNA.** On the 60 gels at the top, version 0.1.5 made 40 mistakes on 135 lanes, against 15 on 324 lanes for agarose.
- **Many narrow lanes in a small part of the picture, and overloaded lanes that run together.** On the 171 gels, three such gels held 16 of the 39 lanes that it missed. Crop the picture to the gel first.
- **Tilted gels.** When we turned 36 of the 171 gels by 5 degrees, its mistakes on them rose from 22 to 94. Version 0.1 made 125. Straighten the picture first.
- **Empty gel.** It reported 3 lanes on 50 computer-drawn pictures that have none. Version 0.1 reported 6.
- **A small gel on a white page, or a very dark picture.** Here it sometimes takes bright bands for dark ones. You can tell it with `--bands bright` or `--bands dark`.

Claude, an AI, located the lanes on the gels for these checks, except on the 60 at the top. No person has checked them.

## How we scored it

- **Gels.** The 60 gels are 26 of protein, 24 agarose and 10 polyacrylamide gels of DNA or RNA. None comes from a paper that the model learned from, or from one with the same last or corresponding author. We couldn't compare the authors with those of GelGenie's gels.
- **Input.** Both versions got the published picture and nothing else: not whether the bands were bright or dark, not the number of lanes and not the kind of gel. Two of the 60 files hold a note that turns the picture sideways. We scored both without that note.
- **Scored before.** We had scored both versions on these gels a day earlier, with Claude's crops, and had told them whether the bands were bright or dark. We added the step for bright or dark bands after that. It learned nothing from these gels.
- **Correct lanes.** A molecular biologist with >15 years of hands-on experience boxed the lanes. For some gels they boxed the outer lanes, a program that looks for lanes in the picture placed the boxes between them, and they checked those. That program isn't the BandIt model.
- **Found lanes.** The model gives one position for each lane it finds. We counted a lane as found if that position was close enough to the middle of its box: within 40% of the usual distance between neighboring lanes. If lanes are 50 pixels apart, that's 20 pixels.
- **False lanes.** Every position that didn't match a lane counted as a false lane. That includes a second position on the same lane, and a position on a lane with nothing in it.
- **Very unclear lanes**, 43 of them, didn't count for or against the model.
- **Confidence interval.** Gels from one lab are alike, so we worked it out by picking whole labs at random 10,000 times, the same labs for both versions.

[scores-0.1.5.json](scores-0.1.5.json) holds these numbers for programs to read. You can [score the model on your own gels](README.md) with the same program.
