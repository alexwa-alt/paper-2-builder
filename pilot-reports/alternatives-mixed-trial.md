# Structured questions: rewriting pilot (physics-p4, 50 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$4.41** (1,112,070 tokens in, 309,008 out, 360 calls) in 9.5 minutes.

## numbers

- Tried 40; the AI judged 32 applicable (not applicable: {'the picture of Fig. 1 could not be cut out of the page': 2, 'The focal length in (b)(i) is read from the unchanged full-scale Fig. 2 and stays 7.2 cm, ': 1, 'Parts (a)(i), (a)(ii) and (a)(iv) require the student to draw a ray, mark an X and draw cl': 1, 'Part (c) requires the student to draw the reflected and refracted rays on the printed pris': 1, 'Part (c) asks the student to complete a circuit diagram by drawing on the supplied picture': 1, 'Fig. 1 is a sinusoidal graph with negative voltages, and the drawable graph figure only ha': 1, 'The matching diagram (original Fig. 4) shows coil orientations in boxes joined by drawn li': 1}).
- Variants written: 91; passed every check: **57**; blind solver agreed: 31; uncertain (it lost marks on the original): 29; questions where it did: 13.
- Questions with at least one good variant: 29 of 32.
- 290 calls (about US$0.094 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 6 x every calculated answer is the same as the original's: the values did not change
  - 5 x the original has no numbers to change
  - 5 x part (b) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x the question refers to a picture or diagram, but only text, Table 1 and graphs can be printed: describe the apparatus an
  - 2 x Fig. 1: a circuit needs at least one component besides the supply
  - 2 x the blind solver lost marks on calculation part (e), (b)
  - 1 x the mark scheme is still wrong after 2 repairs: The marks are split C1, A1, C1, A1 in (a)(i) rather than the original's 
  - 1 x part (c)(ii): the working gives 356.5, which no mark point shows: check the science and the arithmetic
  - 1 x part (c)(ii): the working gives 418.7, which no mark point shows: check the science and the arithmetic
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) T = 480 / (1.4 × sin 50°) = 480 / (1.4 × 0.7660) = 480 / 1.0724 
  - 1 x the blind solver lost marks on calculation part (c)(ii) ((c)(ii): Used moment and a perpendicular-distance method, but t
  - 1 x the blind solver lost marks on calculation part (c)(ii) ((c)(ii): Magnitude 10 N is within the 9.8 to 10.2 N range, and 

## context

- Tried 10; the AI judged 5 applicable (not applicable: {'The question depends on the weather balloon picture, which is printed unchanged as Fig. 2 ': 1, 'Every part asks the student to draw or label directly on a diagram (a point Y on the road,': 1, "The pictures carry labels such as 'paint sprayer', 'paint particles' and 'positively charg": 1, 'The question is about an electric bell, and its kept Fig. 2 picture shows a bell that cann': 1, 'The question needs a graph and a sketch grid with negative voltage and current axes (-8 to': 1}).
- Variants written: 18; passed every check: **7**; blind solver agreed: 5; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 4 of 5.
- 49 calls (about US$0.064 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 4 x the picture's values (2.7) are missing from the text: state every value the picture showed in words
  - 3 x the picture's values (4) are missing from the text: state every value the picture showed in words
  - 2 x the question refers to a picture or diagram, but only text, Table 1 and graphs can be printed: describe the apparatus an
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(iii) is wrong: at 6.0 N each spring extends 12 cm (k = 0.50 N/cm), s
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(iii): the working '2 x 12 = 24 cm' is correct, but '2 x (12 - 8) = 8

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| K | context | 1 | 1 | 2 | 2 | 100% |
| K | numbers | 8 | 8 | 20 | 16 | 80% |
| M | context | 2 | 1 | 7 | 2 | 29% |
| M | numbers | 9 | 7 | 27 | 14 | 52% |
| W | context | 2 | 2 | 9 | 3 | 33% |
| W | numbers | 15 | 14 | 46 | 28 | 61% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 7 | 3 | every calculated answer is the same as the original's: the values did not change |
| 5 | 1 | the original has no numbers to change |
| 5 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 4 | 1 | the question refers to a picture or diagram, but only text, Table N and graphs can be printed: describe the ap |
| 4 | 1 | the picture's values (N ) are missing from the text: state every value the picture showed in words |
| 3 | 2 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 3 | 1 | the picture's values (P) are missing from the text: state every value the picture showed in words |
| 2 | 1 | Fig. N : a circuit needs at least one component besides the supply |
| 2 | 1 | the blind solver lost marks on calculation part (P), (P) |
| 1 | 1 | the mark scheme is still wrong after N repairs: The marks are split CN AN CN AN in (P) rather than the origina |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) T = N / (N × sin N °) = N / (N × N ) = N / N = N which is  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Used moment and a perpendicular-distance method, but |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Magnitude N is within the N to N range, and the righ |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Resultant = sqrt(N ² + N ²) = sqrt(P) = N so N to N is fin |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Magnitude: sqrt(N ) = N so N is correct. Direction N |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Uses W = F × d with the resultant force (N × N ) and |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Method mark for F × x is earned; the answer is not c |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): N ×N ^N × N × N = N J, so N J is fine. But N × N is wrong |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) is wrong: at N each spring extends N cm (k = N /cm), so th |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): the working '_' is correct, but '_' should be N x (N - N  |

## Questions that never got a good variant (4): numbers p4-38, numbers p4-398, numbers p4-541, context p4-111

## Judged not applicable by the AI

- 2 x the picture of Fig. N could not be cut out of the page
- 1 x The focal length in (P) is read from the unchanged full-scale Fig. N and stays N cm, so it cannot be changed. 
- 1 x Parts (P), (P) and (P) require the student to draw a ray, mark an X and draw clock hands on a given diagram, s
- 1 x Part (P) requires the student to draw the reflected and refracted rays on the printed prism diagram, so it dep
- 1 x Part (P) asks the student to complete a circuit diagram by drawing on the supplied picture of the relay, and t
- 1 x Fig. N is a sinusoidal graph with negative voltages, and the drawable graph figure only has axes starting at N
- 1 x The matching diagram (original Fig. N ) shows coil orientations in boxes joined by drawn lines. It cannot be d
- 1 x The question depends on the weather balloon picture, which is printed unchanged as Fig. N and labelled '_' and
- 1 x Every part asks the student to draw or label directly on a diagram (a point Y on the road, mirror ray paths, a
- 1 x The pictures carry labels such as '_', '_' and '_' and contain no numbers, so the paint-spraying setting canno
- 1 x The question is about an electric bell, and its kept Fig. N picture shows a bell that cannot be changed. The s
- 1 x The question needs a graph and a sketch grid with negative voltage and current axes (N to N V, N to N A), but 

