# Structured questions: rewriting pilot (physics-p4, 90 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$8.02** (2,109,679 tokens in, 558,493 out, 744 calls) in 17.8 minutes.

## numbers

- Tried 50; the AI judged 47 applicable (not applicable: {'The focal length (2.1 cm) is read from the unchanged printed diagram, so it cannot be chan': 1, 'Parts (a) and (c) need the student to draw rays on printed lens and glass-block diagrams, ': 1, 'Parts (a)(i) and (a)(ii) require the student to draw rays and mark the lens and focus dire': 1}).
- Variants written: 125; passed every check: **83**; blind solver agreed: 57; uncertain (it lost marks on the original): 33; questions where it did: 16.
- Questions with at least one good variant: 42 of 47.
- 439 calls (about US$0.100 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 10 x the original has no numbers to change
  - 5 x the blind solver lost marks on calculation part (b)(ii)2.
  - 5 x the blind solver lost marks on calculation part (a)(ii)1.
  - 5 x write the Table 1 heading '0' as 'quantity / unit' (numbers only in the cells)
  - 2 x the question refers to a picture or diagram, but only text, Table 1 and graphs can be printed: describe the apparatus an
  - 1 x the blind solver lost marks on calculation part (a) ((a): Correct method (C1) but 0.092 kg is not the required 0.094 kg.
  - 1 x the mark scheme is still wrong after 2 repairs: (c) The scheme gives 6.5 J as the loss, but the working does not match. 
  - 1 x the mark scheme is still wrong after 2 repairs: In (c), the accept values are inconsistent. The final KE of the object i
  - 1 x the mark scheme is still wrong after 2 repairs: (b) depth: 3.0 × 10^5 / (1100 × 10) = 27.27 m, which is correct to 27 m;
  - 1 x the mark scheme is still wrong after 2 repairs: (b) 1.5 × 10^5 / (1250 × 10) = 12 m is correct. (a)(ii) 21.6/0.0144 = 15
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii) area = 0.060^2 = 3.6 × 10^-3 m^2 is correct, but the force is 28
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(i) 1.35 × 0.052 = 0.0702 J, so 0.070 J is fine, but 1.4 × 0.052 = 0.

## context

- Tried 25; the AI judged 18 applicable (not applicable: {'Parts (a)(i), (a)(ii) and (b) require the student to draw wavefronts on a given diagram an': 1, 'The question depends on a fixed wavefront diagram at an air-glass boundary, and parts (b)(': 1, 'The printed picture shows a fetal ultrasound scan and an X-ray of a hand, and the question': 1, 'Parts (a) and (b)(i) require the student to draw field arrows and charge distribution dire': 1, 'Part (b) requires the student to draw the beta and gamma paths on the supplied figure, and': 1, 'The unchanged picture shows a fork-lift truck lifting a box, so the setting cannot change ': 1, "Fig. 1 is printed unchanged and is labelled 'sand' in a plastic cup with a heater and ther": 1}).
- Variants written: 52; passed every check: **28**; blind solver agreed: 17; uncertain (it lost marks on the original): 10; questions where it did: 5.
- Questions with at least one good variant: 15 of 18.
- 148 calls (about US$0.068 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x the blind solver lost marks on calculation part (b)(ii)2.
  - 3 x part (c) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x the wording is too close to the original: change the setting more
  - 2 x write the Table 1 heading '0' as 'quantity / unit' (numbers only in the cells)
  - 1 x the blind solver lost marks on calculation part (b)(i) ((b)(i): Did not show the conversion 1 kW h = 1000 × 60 × 60 J = 
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Subtracted background, recognised two half-lives and s
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Gives 27.5 measured and 20 observed, but no clear A1 l
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Does not compute the expected measured reading of 25 o
  - 1 x part (b): the working gives -3420, which no mark point shows: check the science and the arithmetic
  - 1 x part (b): the working gives -3040, which no mark point shows: check the science and the arithmetic
  - 1 x part (b): the working gives -3471, which no mark point shows: check the science and the arithmetic
  - 1 x part (b): the working gives -2790, which no mark point shows: check the science and the arithmetic

## both

- Tried 15; the AI judged 11 applicable (not applicable: {'Fig. 1 is a fixed drawing of a waterfall falling over a cliff into a pool, so the setting ': 1, 'The focal length in (b) is read from the fixed, unchanged diagram, so the answer 2.1 cm ca': 1, 'Part (b)(ii) asks the student to draw a ray on the curved optical fibre in Fig. 5.1. That ': 1, 'Part (b)(i) requires the student to draw an arrow on the given plan view of the circular t': 1}).
- Variants written: 30; passed every check: **22**; blind solver agreed: 11; uncertain (it lost marks on the original): 13; questions where it did: 6.
- Questions with at least one good variant: 11 of 11.
- 114 calls (about US$0.087 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x the blind solver lost marks on calculation part (b)
  - 1 x the wording is too close to the original: change the setting more
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(ii) sin^-1(1/1.7) = 36.03°, but the scheme says sin C = 0.588 (1/1.7
  - 1 x the blind solver lost marks on calculation part (c)(i) ((c)(i): 340/4250 = 0.0800 m is correct arithmetic? No: 340/4250 
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(i) 42 x 9.8 x 1.6 = 658.56 J is correct, but the 'accept 659.2 J if 
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(i) 80 x 9.8 x 3.5 = 2744 J, so the main answer '2700 J' is acceptabl
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(i) 42 x 9.8 x 1.6 = 658.56 J, which is fine at 659 J. However, the a

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| K | both | 7 | 7 | 20 | 14 | 70% |
| K | context | 15 | 13 | 41 | 25 | 61% |
| K | numbers | 33 | 30 | 81 | 60 | 74% |
| W | both | 4 | 4 | 10 | 8 | 80% |
| W | context | 3 | 2 | 11 | 3 | 27% |
| W | numbers | 14 | 12 | 44 | 23 | 52% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 15 | 2 | the blind solver lost marks on calculation part (P). |
| 10 | 2 | the original has no numbers to change |
| 7 | 1 | write the Table N heading '_' as '_' (numbers only in the cells) |
| 6 | 2 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 3 | 2 | the wording is too close to the original: change the setting more |
| 3 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 2 | 1 | the question refers to a picture or diagram, but only text, Table N and graphs can be printed: describe the ap |
| 2 | 1 | the blind solver lost marks on calculation part (P) |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Correct method (P) but N kg is not the required N kg |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The scheme gives N J as the loss, but the working does not |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), the accept values are inconsistent. The final KE of th |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) depth: N × N ^N / (N × N ) = N m, which is correct to N m; |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N × N ^N / (N × N ) = N m is correct. (P) N /N = N Pa is c |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) area = N ^N = N × N ^N m^N is correct, but the force is N  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N × N = N J, so N J is fine, but N × N = N J, which is cor |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), sin N ° × N = N so r = N ° is correct, but the scheme  |
| 1 | 1 | the mark scheme is still wrong after N repairs: The accepted range in (P) is wrong. N /N = N and N /N = N so i |
| 1 | 1 | every calculated answer is the same as the original's: the values did not change |
| 1 | 1 | the mark scheme is still wrong after N repairs: Final answer N × N ^N m is stated as the main answer, but N ×  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): CN is earned for the light-year value, but the final |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The '_' note is wrong and contradicts the original, which  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The accepted alternative '_' is fine, but the '_' is corre |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Did not show the conversion N kW h = N × N × N J = N |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Subtracted background, recognised two half-lives and |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Gives N measured and N observed, but no clear AN lin |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Does not compute the expected measured reading of N  |
| 1 | 1 | the text refers to Fig. N which is not given |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): The scheme'_'s N J is correct...) |
| 1 | 1 | the mark scheme is still wrong after N repairs: Mid-point N GHz is correct, but N × N ^N / N × N ^N = N m, so  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) sin^N (N /N ) = N °, but the scheme says sin C = N (N /N = |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): N /N = N m is correct arithmetic? N o: N /N = N m, s |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N x N x N = N J is correct, but the '_' note is fine; howe |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N x N x N = N J, so the main answer '_' is acceptable as N |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N x N x N = N J, which is fine at N J. However, the accept |

## Questions that never got a good variant (8): numbers p4-43, numbers p4-53, numbers p4-213, numbers p4-345, numbers p4-542, context p4-53, context p4-197, context p4-542

## Judged not applicable by the AI

- 1 x The focal length (N cm) is read from the unchanged printed diagram, so it cannot be changed. The only number i
- 1 x Parts (P) and (P) need the student to draw rays on printed lens and glass-block diagrams, and without a pictur
- 1 x Parts (P) and (P) require the student to draw rays and mark the lens and focus directly on the printed grid fi
- 1 x Parts (P), (P) and (P) require the student to draw wavefronts on a given diagram and to draw a labelled diagra
- 1 x The question depends on a fixed wavefront diagram at an air-glass boundary, and parts (P) and (P) ask the stud
- 1 x The printed picture shows a fetal ultrasound scan and an X-ray of a hand, and the question is about medical sc
- 1 x Parts (P) and (P) require the student to draw field arrows and charge distribution directly on the printed sph
- 1 x Part (P) requires the student to draw the beta and gamma paths on the supplied figure, and no figure can be pr
- 1 x The unchanged picture shows a fork-lift truck lifting a box, so the setting cannot change without the picture 
- 1 x Fig. N is printed unchanged and is labelled '_' in a plastic cup with a heater and thermometer, so the setting
- 1 x Fig. N is a fixed drawing of a waterfall falling over a cliff into a pool, so the setting cannot be substantia
- 1 x The focal length in (P) is read from the fixed, unchanged diagram, so the answer N cm cannot be changed, and t
- 1 x Part (P) asks the student to draw a ray on the curved optical fibre in Fig. N .N . That is a drawing on a pict
- 1 x Part (P) requires the student to draw an arrow on the given plan view of the circular track, so it depends on 

