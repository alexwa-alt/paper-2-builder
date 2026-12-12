# Structured questions: rewriting pilot (physics-p4, 80 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$6.53** (1,489,702 tokens in, 513,115 out, 589 calls) in 15.3 minutes.

## numbers

- Tried 50; the AI judged 46 applicable (not applicable: {'The question depends on a 3-position pivoting switch (contacts A, B and C, with A unconnec': 1, 'Part (a) needs an incomplete circuit with a gap between P and Q and a voltmeter across tha': 1, 'The question needs one graph with three different curves (resistor, thermistor and filamen': 1, 'The question depends on one graph showing two different lines (a straight resistor line an': 1}).
- Variants written: 131; passed every check: **83**; blind solver agreed: 66; uncertain (it lost marks on the original): 23; questions where it did: 11.
- Questions with at least one good variant: 42 of 46.
- 363 calls (about US$0.080 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 10 x the original has no numbers to change
  - 4 x keep Table 1 to at most 8 data rows
  - 3 x most of the original's numbers are still there (5, 15, 30, 45, 55): change the inputs
  - 3 x every calculated answer is the same as the original's: the values did not change
  - 2 x part (b) is worth 2 marks but has 3 mark points: give one mark point per mark
  - 2 x part (a) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (c) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (a): the working 'efficiency = 100 × (300 × 12) / (960 000 / 60) = 100 × 3600 / 16 000 = 22.5 %' is not a plain ari
  - 2 x part (b): the working 'floor(3.0e6*0.024/(1.0e5*0.014))' is not a plain arithmetic expression
  - 2 x part (b): the working 'floor(1.6e6*0.035/(1.0e5*0.018))' is not a plain arithmetic expression
  - 2 x the blind solver lost marks on calculation part (c)
  - 2 x Fig. 1: the voltmeter is across 'R', which is not a labelled component in the circuit

## context

- Tried 18; the AI judged 14 applicable (not applicable: {'The question tests the structure, sensitivity and range of a liquid-in-glass thermometer, ': 1, 'The question is built around one named therapy, boron neutron capture, and its specific nu': 1, 'The question tests details of named devices (the liquid-in-glass thermometer and the therm': 1, 'Part (b)(i) needs a current-p.d. graph with two separate curves (R and G) to be read and a': 1}).
- Variants written: 42; passed every check: **28**; blind solver agreed: 21; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 14 of 14.
- 119 calls (about US$0.073 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 3 x the wording is too close to the original: change the setting more
  - 2 x part (a) is worth 4 marks but has 5 mark points: give one mark point per mark
  - 2 x part (a)(i): the working 'a = (v - u)/t = gradient of tangent at t = 0, about (0 - 60)/1.5 in magnitude, giving 40 m/s^2
  - 2 x part (a) is worth 4 marks but has 6 mark points: give one mark point per mark
  - 1 x Fig. 1: the voltmeter is across 'thermistor', which is not a labelled component in the circuit
  - 1 x Fig. 1: the voltmeter is across 'ldr', which is not a labelled component in the circuit
  - 1 x the blind solver lost marks on calculation part (d) ((d): Conversion and 2πr/T method are correct, but the final answer 
  - 1 x part (b)(ii): the working gives 9, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(ii): the working gives 0.96, which no mark point shows: check the science and the arithmetic
  - 1 x the mark scheme is still wrong after one repair: (a)(i) the example (50 - 43)/0.20 = 35 is correct, but the range 30 to 

## both

- Tried 12; the AI judged 12 applicable (not applicable: none).
- Variants written: 38; passed every check: **22**; blind solver agreed: 18; uncertain (it lost marks on the original): 6; questions where it did: 3.
- Questions with at least one good variant: 12 of 12.
- 107 calls (about US$0.099 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x part (b)(i) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (b) has no text
  - 2 x part (b)(iii): the working 'P = E / t = 1 089 000 / (4.0 × 60) = 1 089 000 / 240 = 4537.5 W' is not a plain arithmetic e
  - 2 x Fig. 1: the voltmeter is across 'thermistor', which is not a labelled component in the circuit
  - 2 x part (d) is worth 2 marks but has 3 mark points: give one mark point per mark
  - 2 x every calculated answer is the same as the original's: the values did not change
  - 1 x the mark scheme is still wrong after one repair: (b)(ii) Gradient: 18 N / 90 mm = 0.20 N/mm, which is correct, but the d
  - 1 x the mark scheme is still wrong after one repair: (c)(ii) The mark scheme's final answer is wrong: F = 3200 x 5.0 / 1.6 =
  - 1 x the mark scheme is still wrong after one repair: (b)(ii) 1.8 × 3600 × 50 = 324 000 J, which is 3.2 × 10^5 J to 2 s.f. Th
  - 1 x the mark scheme is still wrong after one repair: (b) The final answer is given as 48 Ω with 'accept 47.6 to 47.7'. The c
  - 1 x the text refers to Fig. 2, which is not given

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 7 | 7 | 22 | 12 | 55% |
| A | context | 8 | 8 | 22 | 16 | 73% |
| A | numbers | 27 | 26 | 75 | 51 | 68% |
| B | both | 5 | 5 | 16 | 10 | 62% |
| B | context | 6 | 6 | 20 | 12 | 60% |
| B | numbers | 19 | 16 | 60 | 32 | 53% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 16 | 5 | part (P): the working '_' is not a plain arithmetic expression |
| 10 | 2 | the original has no numbers to change |
| 8 | 4 | part (P) is worth N marks but has N mark points: give one mark point per mark |
| 7 | 2 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 6 | 2 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 6 | 3 | Fig. N : the voltmeter is across '_', which is not a labelled component in the circuit |
| 5 | 3 | every calculated answer is the same as the original's: the values did not change |
| 4 | 2 | keep Table N to at most N data rows |
| 3 | 1 | most of the original's numbers are still there (N ): change the inputs |
| 3 | 2 | the wording is too close to the original: change the setting more |
| 2 | 1 | the blind solver lost marks on calculation part (P) |
| 2 | 1 | the blind solver lost marks on calculation part (P) ((P): Current N A and same current in series gained; no la |
| 2 | 1 | part (P) has no text |
| 1 | 1 | the mark scheme is still wrong after one repair: Accepted alternative "N g or N × N ^N g" is not a correct N s |
| 1 | 1 | the mark scheme is still wrong after one repair: Accepted answers are inconsistent with the working: N × N = N |
| 1 | 1 | the mark scheme is still wrong after one repair: (P): N × N = N W, which is correct, but N / N = N %, so N % i |
| 1 | 1 | the mark scheme is still wrong after one repair: Accepted alternative "N (%) (N ) if N × N ^N is used" is wron |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) The scheme is wrong: N × N ^N × N / (N × N ^N × N ) = N i |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) VN = N × N ^N × N / N × N ^N = N m^N is correct, but N /  |
| 1 | 1 | duplicate of another variant |
| 1 | 1 | the blind solver lost marks on calculation part (P), (P) ((P): Resistor current should be N A, but an assumed  |
| 1 | 1 | the blind solver lost marks on calculation part (P), (P) ((P): Lamp current N A is correct, but the resistor c |
| 1 | 1 | the mark scheme is still wrong after one repair: Half-life range is wrong: the graph curve halves from N to N  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Used mv correctly (P) but with N m/s gave N not N ;  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Conversion and N πr/T method are correct, but the fi |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) the example (N - N )/N = N is correct, but the range N to |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) Gradient: N / N mm = N /mm, which is correct, but the dat |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) The mark scheme'_'N or N scores N as it comes from... |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) N × N × N = N J, which is N × N ^N J to N s.f. This is co |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) The final answer is given as N Ω with '_'. The correct va |
| 1 | 1 | the text refers to Fig. N which is not given |

## Questions that never got a good variant (4): numbers p4-14, numbers p4-19, numbers p4-35, numbers p4-651

## Judged not applicable by the AI

- 1 x The question depends on a N -position pivoting switch (contacts A, B and C, with A unconnected) in Fig. N .N .
- 1 x Part (P) needs an incomplete circuit with a gap between P and Q and a voltmeter across that gap, which the cir
- 1 x The question needs one graph with three different curves (resistor, thermistor and filament lamp) read against
- 1 x The question depends on one graph showing two different lines (a straight resistor line and a curved lamp line
- 1 x The question tests the structure, sensitivity and range of a liquid-in-glass thermometer, so the named device 
- 1 x The question is built around one named therapy, boron neutron capture, and its specific nuclide equation (boro
- 1 x The question tests details of named devices (the liquid-in-glass thermometer and the thermocouple), so changin
- 1 x Part (P) needs a current-p.d. graph with two separate curves (R and G) to be read and added, but a graph figur

