# Methods and all results

Version 0.1, scored on December 24, 2026, for finding lanes. [RULES.md](../RULES.md) says what was fixed before scoring, and the [benchmark readme](README.md) says how to repeat it.

## Methods

- **The task.** Each method gets a picture of a gel and whether its bands are bright or dark, and finds the middle of each lane. A picture with two rows of wells counts as two gels.
- **A lane is found** when a position the method gives lies at most 40% of the gel's usual lane spacing from the middle of the real lane, one position to one lane. Every other position is false. Empty lanes aren't in the answer key, so finding one counts as false. Lanes that the answer key calls unsure count neither way.
- **Intervals**, in brackets, are 95% confidence intervals. We picked whole labs at random 10,000 times and scored each pick, because gels from one lab are alike.
- **The answer key.** Claude, an AI model, located every lane by eye, using the authors' own lane labels. A second Claude located the lanes on 111 of the gels again without seeing the first answers, and no gel's lane count truly differed. One person counted the lanes on 20 gels: 14 counts were the same, 5 more were the same once the lanes Claude called unsure were included, and 1 differed. No person has checked the positions.

## Gels kept aside for one final test

75 gels, 792 lanes, 32 labs. These gels are used up now. No later version will be scored on them.

| Method | Missed | False | Precision | Recall | F1 | Gels with every lane right |
|---|---|---|---|---|---|---|
| **BandIt model 0.1** | 29 | 40 | 95.0 | 96.3 (94.0 to 98.8) | 95.7 | 52 of 75 |
| An earlier network, never released | 54 | 43 | 94.5 | 93.2 (85.9 to 98.5) | 93.8 | 44* |
| Rules written by hand | 107 | 161 | 81.0 | 86.5 (77.6 to 92.9) | 83.6 | 14* |

*Counted with a slightly different rule: the middle of the real lane has to lie inside the found lane's box.

Trust this test the most: nobody built or chose a model with these gels. To keep them secret we saved only totals and the interval for recall, so the other intervals can't be worked out.

## A second set, to test it yourself

72 gels, 706 lanes, 18 labs. We plan to put them on Zenodo, and the link will be here. The model wasn't trained on any of them, or on any gel from the same papers or labs. But we used them to choose an earlier version of it, so its score here may run a little high. For how well it works on new gels, trust the final test above.

| Method | Missed | False | Precision | Recall | F1 |
|---|---|---|---|---|---|
| **BandIt model 0.1** | 17 | 18 | 97.5 (94.9 to 99.0) | 97.6 (93.3 to 100.0) | 97.5 (94.7 to 99.2) |
| An earlier network, never released | 40 | 16 | 97.7 (95.8 to 99.0) | 94.3 (85.4 to 99.0) | 96.0 (91.0 to 98.8) |
| Rules written by hand | 58 | 187 | 77.6 (68.3 to 86.1) | 91.8 (81.6 to 98.4) | 84.1 (75.8 to 90.4) |

- The gap between our two networks may be chance.
- The earlier network and the rules written by hand were never released, so you can't repeat those rows.

## More gels from the labs in GelGenie's collection

433 lanes from pictures that GelGenie's authors published, which no model of ours had seen. This test is easier for our model, which learned from other gels of the same labs. A lane counted as found when the middle of the real lane lay inside the found lane's box.

| Method | Missed | False | Precision | Recall | F1 |
|---|---|---|---|---|---|
| **BandIt model 0.1** | 8 | 7 | 98.4 | 98.2 | 98.3 |

## Which gels it finds hardest

- **Faint lanes.** On the 72 gels above, 12 of the 17 missed lanes are DNA lanes from one paper, and the other 5 are from one paper on proteins. It found 5 of the 16 lanes that Claude called unsure.
- **Stained protein gels.** They hold 10 of the 18 false lanes on those 72.
- **Lanes that touch.** On drawn gels with lanes 3 pixels apart and the same bands in each, it sometimes found none (65 of 209 lanes missed).
- **Bare gel beside the outer lanes** is sometimes called a lane.
- **Pictures with no gel lanes.** It found 3 lanes on 50 empty drawn pictures. Our own limit was 2.
- **Trimming.** Cutting 1% off every side changed the number of lanes on 15 of 165 gels.
- **Several rows of wells, or two gels side by side,** need to be cut apart first.
- **Bright or dark** is guessed when you don't say. The guess was wrong on 1 of 80 rows of training gels.

Look at the lanes before you rely on them.

## What we took out

We had also scored three other methods. We removed their scores because the comparisons weren't fair.

- **GelGenie** finds bands, not lanes. We turned its bands into lanes with a step of our own, and that step often counted one lane twice. The fault was in our step, not in GelGenie. We plan to compare the two on bands once we have a model that finds them.
- **autogel** is made to be told how many lanes a gel has. We didn't tell it.
- **A simple peak finder of our own** often counted one lane twice too, so it was a poor yardstick.
