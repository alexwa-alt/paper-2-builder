# Structured questions: rewriting pilot (physics-p4, 80 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$7.48** (1,724,355 tokens in, 577,364 out, 712 calls) in 17.6 minutes.

## numbers

- Tried 50; the AI judged 48 applicable (not applicable: {'The question depends on a circuit diagram with a 3-position pivoting switch (contacts A, B': 1, 'The question depends on one graph showing three different curves (resistor, thermistor and': 1}).
- Variants written: 124; passed every check: **91**; blind solver agreed: 54; uncertain (it lost marks on the original): 28; questions where it did: 12.
- Questions with at least one good variant: 46 of 48.
- 420 calls (about US$0.088 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 8 x the original has no numbers to change
  - 4 x every calculated answer is the same as the original's: the values did not change
  - 2 x part (a) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (c) asks for a plot: give it a figure of kind 'grid' and its number
  - 1 x the blind solver lost marks on calculation part (c) ((c): The direction is stated as 37 degrees west of south, but the s
  - 1 x the mark scheme is still wrong after 2 repairs: Accepted alternative "401 g if 400.5 seen" is wrong rounding of 400.5 to
  - 1 x the mark scheme is still wrong after 2 repairs: 8.9 × 35 = 311.5, so 311.5 g, 312 g and 0.3115 kg are correct, but '310 
  - 1 x part (c)(ii): the working gives 18, which no mark point shows: check the science and the arithmetic
  - 1 x part (c)(ii): the working gives 27, which no mark point shows: check the science and the arithmetic
  - 1 x the blind solver lost marks on calculation part (c) ((c): Gave the correct method (0+45)/2 = 22.5 m/s, but the final ans
  - 1 x the blind solver lost marks on calculation part (b) ((b): 9.0/5 = 1.8 V is what the student calculated, and it matches t
  - 1 x the blind solver lost marks on calculation part (b) ((b): Final answer 0.1125 A is correctly given as 0.11 A per the sch

## context

- Tried 18; the AI judged 15 applicable (not applicable: {'The question tests the structure, sensitivity and range of a liquid-in-glass thermometer, ': 1, "The question tests the details of named devices (the liquid-in-glass thermometer's bore an": 1, 'Fig. 3 needs two separate curves (R and G) on one set of axes, and the graph figure can on': 1}).
- Variants written: 43; passed every check: **29**; blind solver agreed: 20; uncertain (it lost marks on the original): 8; questions where it did: 4.
- Questions with at least one good variant: 15 of 15.
- 148 calls (about US$0.086 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x the wording is too close to the original: change the setting more
  - 1 x the blind solver lost marks on calculation part (d) ((d): Time conversion and 2πr/T method are correct, but the answer 4
  - 1 x the mark scheme is still wrong after 2 repairs: Part (d) final answer: 2π×227.9×10^6 km / 5.936×10^7 s = 24.1 km/s is co
  - 1 x part (b)(ii): the working gives 0.224, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(ii): the working gives 2.24, which no mark point shows: check the science and the arithmetic
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Method mark for the tangent and Δy/Δx is earned, but 1
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(i) The gradient from (50 – 43)/0.20 = 35 m/s^2 is correct, but the a
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(ii) 6120 N is wrong for 41 m/s^2: 120 × (41 + 10) = 6120 is correct,
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(ii) 75 N is inconsistent with the stated range. 2.5 × (17 + 10) = 67
  - 1 x the mark scheme is still wrong after 2 repairs: (b) 3.1 / 0.030 = 103.3 Ω, not 100 Ω; the original answer is 100 Ω (103 

## both

- Tried 12; the AI judged 12 applicable (not applicable: none).
- Variants written: 35; passed every check: **21**; blind solver agreed: 18; uncertain (it lost marks on the original): 7; questions where it did: 5.
- Questions with at least one good variant: 11 of 12.
- 144 calls (about US$0.126 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x every calculated answer is the same as the original's: the values did not change
  - 1 x the blind solver lost marks on calculation part (a)(i) ((a)(i): Method marks earned, but the answer 10.8 km is not 10 km
  - 1 x the blind solver lost marks on calculation part (a)(i) ((a)(i): Method marks earned, but 11.4 km is outside the accepted
  - 1 x the blind solver lost marks on calculation part (a)(ii), (a)(i) ((a)(ii): Correct method (distance / time) scores C1; 9.
  - 1 x the blind solver lost marks on calculation part (a)(ii), (a)(i) ((a)(ii): Correct method (distance / time) scores C1; th
  - 1 x the blind solver lost marks on calculation part (b)(iii), (b)(ii) ((b)(iii): See problem.; (b)(ii): Scheme answer 0.30 N
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iii) The alternative "2208 W if 530 000 J used" is correct (530 000/
  - 1 x the mark scheme is still wrong after 2 repairs: (a) 'ignore 12.7 A as incorrect' is odd (12.649 rounds to 12.6, so 12.7 
  - 1 x the mark scheme is still wrong after 2 repairs: (c) Accepting $16 as '2 s.f.' is wrong: 16.2 to 2 s.f. is 16, but the ex
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(i) The scheme's 'C1 Current... A1' route is fine, but the mark schem

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 7 | 6 | 20 | 12 | 60% |
| A | context | 9 | 9 | 22 | 18 | 82% |
| A | numbers | 27 | 27 | 65 | 53 | 82% |
| B | both | 5 | 5 | 15 | 9 | 60% |
| B | context | 6 | 6 | 21 | 11 | 52% |
| B | numbers | 21 | 19 | 59 | 38 | 64% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 10 | 5 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 9 | 2 | every calculated answer is the same as the original's: the values did not change |
| 8 | 2 | the original has no numbers to change |
| 5 | 4 | the wording is too close to the original: change the setting more |
| 4 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): The direction is stated as N degrees west of south,  |
| 1 | 1 | the mark scheme is still wrong after N repairs: Accepted alternative "N g if N seen" is wrong rounding of N to |
| 1 | 1 | the mark scheme is still wrong after N repairs: N × N = N so N g, N g and N kg are correct, but '_' and '_' ar |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Gave the correct method (N +N )/N = N m/s, but the f |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): N /N = N V is what the student calculated, and it ma |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Final answer N A is correctly given as N A per the s |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): the graph halves from N to N at about N s, so N s is |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): N K - N = N °C is correct, so no fault there. In (P) |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Method correct, but N x N ^N J is not N x N ^N J or  |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): N × N = N kg m/s, so N is correct. Part (P): N / N = |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), N ×N ^N − N ×N ^N ×N = N − N = N so N is fine, but the |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Time conversion and N πr/T method are correct, but t |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P) final answer: N π×N ×N ^N km / N ×N ^N s = N km/s is  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Method mark for the tangent and Δy/Δx is earned, but |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The gradient from (N – N )/N = N m/s^N is correct, but the |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N is wrong for N m/s^N : N × (N + N ) = N is correct, but  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N is inconsistent with the stated range. N × (N + N ) = N  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N / N = N Ω, not N Ω; the original answer is N Ω (N Ω is n |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Method marks earned, but the answer N km is not N km |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Method marks earned, but N km is outside the accepte |
| 1 | 1 | the blind solver lost marks on calculation part (P), (P) ((P): Correct method (distance / time) scores CN ; N  |
| 1 | 1 | the blind solver lost marks on calculation part (P), (P) ((P): Correct method (distance / time) scores CN ; th |
| 1 | 1 | the blind solver lost marks on calculation part (P), (P) ((P): See problem.; (P): Scheme answer N /mm is match |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The alternative "N W if N J used" is correct (N /N = N ).  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is odd (N rounds to N so N is wrong to N s.f.; fine) b |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Accepting $N as '_' is wrong: N to N s.f. is N but the exa |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The scheme'_'CN Current... AN ' route is fine, but the mar |

## Questions that never got a good variant (3): numbers p4-14, numbers p4-35, both p4-547

## Judged not applicable by the AI

- 1 x The question depends on a circuit diagram with a N -position pivoting switch (contacts A, B and C), which the 
- 1 x The question depends on one graph showing three different curves (resistor, thermistor and filament lamp) on t
- 1 x The question tests the structure, sensitivity and range of a liquid-in-glass thermometer, so the device is the
- 1 x The question tests the details of named devices (the liquid-in-glass thermometer'_'s hot junction), so changin
- 1 x Fig. N needs two separate curves (R and G) on one set of axes, and the graph figure can only draw one curve, s

