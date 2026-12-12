# Structured questions: rewriting pilot (physics-p4, 80 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$6.66** (1,552,073 tokens in, 514,278 out, 630 calls) in 15.7 minutes.

## numbers

- Tried 50; the AI judged 46 applicable (not applicable: {'The question depends on a circuit with a 3-position switch that has three contacts and one': 1, 'The question depends on one graph showing three current-p.d. curves (resistor, thermistor,': 1, 'The question depends on one graph showing two different lines (a straight resistor line an': 1, 'The question needs one graph showing two different lines (a straight resistor line and a l': 1}).
- Variants written: 128; passed every check: **83**; blind solver agreed: 58; uncertain (it lost marks on the original): 24; questions where it did: 10.
- Questions with at least one good variant: 43 of 46.
- 409 calls (about US$0.086 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 10 x the original has no numbers to change
  - 9 x every calculated answer is the same as the original's: the values did not change
  - 3 x the text contains '...': write everything out in full
  - 2 x part (a) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (c) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x the blind solver lost marks on calculation part (c)
  - 2 x keep Table 1 to at most 8 data rows
  - 1 x the blind solver lost marks on calculation part (c) ((c): Size 9.2 m/s is within the accepted range, but the scheme's 'c
  - 1 x the blind solver lost marks on calculation part (c) ((c): Scale 1 cm : 0.5 m/s is not at least 1 cm : 1 m/s, so the scal
  - 1 x the mark scheme is still wrong after 2 repairs: In (c), the claim that the area is 'greater than the triangle (75 m)' is
  - 1 x the mark scheme is still wrong after 2 repairs: In (c), the scheme accepts 25 to 30 m/s as an area estimate, but the cur
  - 1 x duplicate of another variant

## context

- Tried 18; the AI judged 14 applicable (not applicable: {'The question tests the structure, sensitivity and range of a liquid-in-glass thermometer, ': 1, 'The question is built on boron neutron capture therapy, where the specific nuclide, its re': 1, 'The question tests the details of named devices (a liquid-in-glass thermometer and a therm': 1, 'Fig. 3 needs two separate current-p.d. curves (R and G) on one set of axes, and the graph ': 1}).
- Variants written: 33; passed every check: **28**; blind solver agreed: 19; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 14 of 14.
- 107 calls (about US$0.063 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x part (b) uses Fig. 1, which is not given
  - 2 x the points of Fig. 1 are not on a straight line, but the line is 'straight'
  - 1 x the mark scheme is still wrong after 2 repairs: Part (b): 3.1 / 0.030 = 103.33 Ω, so '103 Ω' is correct to 3 s.f., but t

## both

- Tried 12; the AI judged 12 applicable (not applicable: none).
- Variants written: 36; passed every check: **21**; blind solver agreed: 14; uncertain (it lost marks on the original): 7; questions where it did: 4.
- Questions with at least one good variant: 11 of 12.
- 114 calls (about US$0.100 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 4 x every calculated answer is the same as the original's: the values did not change
  - 3 x the points of Fig. 1 are not on a straight line, but the line is 'straight'
  - 2 x the blind solver lost marks on calculation part (a)(i) ((a)(i): Correct method (area under graph, s = vt) earns both C m
  - 1 x the mark scheme is still wrong after 2 repairs: Accepted alternatives are inconsistent: 1012.5 rounds to 1010 (3 s.f.) o
  - 1 x the mark scheme is still wrong after 2 repairs: (b) The scheme gives 63.7 Ω. 32 × 1.4 × 1.4222 = 63.71, so 63.7 is fine,
  - 1 x the blind solver lost marks on calculation part (c) ((c): Method mark earned (48 kWh seen and ×0.35), but the answer 16.
  - 1 x the blind solver lost marks on calculation part (b) ((b): Ratio of 4.5 is correct but the final answer 36 Ω is wrong; 4.
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii) The mark scheme is internally inconsistent. It gives 1 mark for 
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii) The marking is inconsistent. The list rule as worded gives 3 cor

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 7 | 7 | 21 | 13 | 62% |
| A | context | 8 | 8 | 18 | 16 | 89% |
| A | numbers | 27 | 27 | 69 | 53 | 77% |
| B | both | 5 | 4 | 15 | 8 | 53% |
| B | context | 6 | 6 | 17 | 12 | 71% |
| B | numbers | 19 | 16 | 59 | 30 | 51% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 13 | 4 | every calculated answer is the same as the original's: the values did not change |
| 10 | 2 | the original has no numbers to change |
| 5 | 3 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 5 | 2 | the points of Fig. N are not on a straight line, but the line is '_' |
| 4 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 3 | 1 | the text contains '_': write everything out in full |
| 2 | 1 | the blind solver lost marks on calculation part (P) |
| 2 | 1 | keep Table N to at most N data rows |
| 2 | 1 | Fig. N shows a reading of N but the mark scheme of the part using it doesn't give that value |
| 2 | 1 | part (P) uses Fig. N which is not given |
| 2 | 1 | the blind solver lost marks on calculation part (P) ((P): Correct method (area under graph, s = vt) earns both |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Size N m/s is within the accepted range, but the sch |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Scale N cm : N m/s is not at least N cm : N m/s, so  |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), the claim that the area is '_' is right, but the accep |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), the scheme accepts N to N m/s as an area estimate, but |
| 1 | 1 | duplicate of another variant |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The total is wrong: N + N + N = N J is correct, but the '_ |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Latent heat term: N × N × N ^N = N J is correct, and N + N |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), the total is wrong: N + N + N = N J is correct, but th |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N Ω is correct, but the accepted '_' is fine while '_' is  |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P) half-life range is wrong: the graph gives N to N coun |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P) N to N counts/min: the graph reaches N at about N min |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), the accepted alternative '_' is wrong: N /m = N /cm, w |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N /N = N is fine. But the accepted alternative '_' is corr |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): N / N = N Ω, so '_' is correct to N s.f., but the ac |
| 1 | 1 | the mark scheme is still wrong after N repairs: Accepted alternatives are inconsistent: N rounds to N (N s.f.) |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The scheme gives N Ω. N × N × N = N so N is fine, but the  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Method mark earned (N kWh seen and ×N ), but the ans |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Ratio of N is correct but the final answer N Ω is wr |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The mark scheme is internally inconsistent. It gives N mar |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The marking is inconsistent. The list rule as worded gives |

## Questions that never got a good variant (4): numbers p4-2, numbers p4-14, numbers p4-35, both p4-10

## Judged not applicable by the AI

- 1 x The question depends on a circuit with a N -position switch that has three contacts and one of them is unconne
- 1 x The question depends on one graph showing three current-p.d. curves (resistor, thermistor, filament lamp) read
- 1 x The question depends on one graph showing two different lines (a straight resistor line and a thermistor curve
- 1 x The question needs one graph showing two different lines (a straight resistor line and a lamp curve) on the sa
- 1 x The question tests the structure, sensitivity and range of a liquid-in-glass thermometer, so the device is the
- 1 x The question is built on boron neutron capture therapy, where the specific nuclide, its reaction and its medic
- 1 x The question tests the details of named devices (a liquid-in-glass thermometer and a thermocouple thermometer)
- 1 x Fig. N needs two separate current-p.d. curves (R and G) on one set of axes, and the graph figure can only draw

