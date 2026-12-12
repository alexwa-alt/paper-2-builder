# Structured questions: rewriting pilot (physics-p4, 50 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$4.21** (937,914 tokens in, 328,150 out, 363 calls) in 9.9 minutes.

## numbers

- Tried 30; the AI judged 26 applicable (not applicable: {'The question is a recall of measuring technique and device choice with no numerical values': 1, 'The question is entirely recall and description with no input values to change except the ': 1, 'Part (a) needs the student to draw a magnetic field pattern on a solenoid diagram, and a s': 1, 'Fig. 1 is a diode current-voltage sketch that depends on the negative-voltage region (zero': 1}).
- Variants written: 81; passed every check: **45**; blind solver agreed: 34; uncertain (it lost marks on the original): 15; questions where it did: 6.
- Questions with at least one good variant: 23 of 26.
- Cost US$9.171 for 205 calls (about US$0.306 per question).
- Why variants failed:
  - 5 x the question refers to a picture or diagram, but only text, Table 1 and graphs can be printed: describe the apparatus an
  - 3 x part (c)(i) is worth 2 marks but has 3 mark points: give one mark point per mark
  - 3 x part (c)(ii) is worth 3 marks but has 4 mark points: give one mark point per mark
  - 2 x most of the original's numbers are still there (150, 200, 300): change the inputs
  - 2 x the blind solver lost marks on calculation part (a)
  - 2 x part (a): the working 'a = Δv ÷ Δt from tangent at t = 0, e.g. 15 m/s^2 (points fit v = 15t + 0.125t^2, so gradient at t
  - 2 x most of the original's numbers are still there (5, 10, 15, 25): change the inputs
  - 2 x part (a)(iii): the working '0.55 × 0.45 × (100 – 15)' is not a plain arithmetic expression
  - 2 x part (a)(i) asks the student to complete Table 1, but the table has no empty cells
  - 2 x the text contains '...': write everything out in full
  - 2 x keep Table 1 to at most 8 data rows
  - 2 x most of the original's numbers are still there (4.6, 3e+08): change the inputs

## context

- Tried 12; the AI judged 9 applicable (not applicable: {'The question tests one specific named process, boron neutron capture therapy (boron-10 plu': 1, 'Part (b)(i) needs a circuit diagram with an empty gap in parallel with the lamp for the st': 1, 'The question tests the details of named devices (the liquid-in-glass thermometer and the t': 1}).
- Variants written: 22; passed every check: **18**; blind solver agreed: 10; uncertain (it lost marks on the original): 6; questions where it did: 2.
- Questions with at least one good variant: 9 of 9.
- Cost US$3.612 for 69 calls (about US$0.301 per question).
- Why variants failed:
  - 1 x Fig. 1 shows a reading of 26, but the mark scheme of the part using it doesn't give that value
  - 1 x Fig. 1 shows a reading of 62, but the mark scheme of the part using it doesn't give that value
  - 1 x the mark scheme is still wrong after one repair: (a)(i) says 5.2 × 10^6 × 10 = 5.2 × 10^7 N, which is correct, but the a
  - 1 x the mark scheme is still wrong after one repair: (b)(ii) The tangent at t = 300 s: the points show speed rising from 500

## both

- Tried 8; the AI judged 8 applicable (not applicable: none).
- Variants written: 27; passed every check: **13**; blind solver agreed: 7; uncertain (it lost marks on the original): 12; questions where it did: 4.
- Questions with at least one good variant: 7 of 8.
- Cost US$3.619 for 89 calls (about US$0.452 per question).
- Why variants failed:
  - 2 x part (b)(i) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x every calculated answer is the same as the original's: the values did not change
  - 1 x the blind solver lost marks on calculation part (c)
  - 1 x the mark scheme is still wrong after one repair: Direction given as '27.5° to 31.5° north of east (about 29.4°)' is wron
  - 1 x the mark scheme is still wrong after one repair: Direction: tan⁻¹(2.5/5.5) = 24.4° east of north is correct, but the bea
  - 1 x the mark scheme is still wrong after one repair: (b)(iii) The extension 7.5 / 0.15 = 50 mm is correct, but k = 150 N/m m
  - 1 x the mark scheme is still wrong after one repair: (b)(ii) k = 18 N / 90 mm = 0.20 N/mm = 200 N/m is correct, but the grad
  - 1 x the mark scheme is still wrong after one repair: (b)(ii) k = 12 N / 150 mm = 0.080 N/mm = 80 N/m is right. (b)(iii) exte
  - 1 x part (c): the working 'R_Q = 3.0 × (1/0.50^2) × 220 = 3.0 × 4.0 × 220 = 2640 Ω' is not a plain arithmetic expression
  - 1 x part (c): the working 'R_Q = 150 × 8.0 × (1/0.50^2) = 150 × 8.0 × 4.0 = 4800 Ω' is not a plain arithmetic expression
  - 1 x part (c): the working '175 * 9.0 / 0.60^2 = 4375' is not a plain arithmetic expression
  - 1 x the mark scheme is still wrong after one repair: (c) is wrong: 233+1 = 234; 234 - 139 - 2 = 93, so nucleon number 93 is 

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 5 | 5 | 13 | 10 | 77% |
| A | context | 4 | 4 | 8 | 8 | 100% |
| A | numbers | 14 | 12 | 44 | 24 | 55% |
| B | both | 3 | 2 | 14 | 3 | 21% |
| B | context | 5 | 5 | 14 | 10 | 71% |
| B | numbers | 12 | 11 | 37 | 21 | 57% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 7 | 5 | the blind solver lost marks on calculation part (P) |
| 7 | 3 | part (P): the working '_' is not a plain arithmetic expression |
| 6 | 1 | part (P) is worth N marks but has N mark points: give one mark point per mark |
| 5 | 1 | the question refers to a picture or diagram, but only text, Table N and graphs can be printed: describe the ap |
| 4 | 2 | most of the original's numbers are still there (N ): change the inputs |
| 2 | 1 | part (P) asks the student to complete Table N but the table has no empty cells |
| 2 | 1 | the text contains '_': write everything out in full |
| 2 | 1 | keep Table N to at most N data rows |
| 2 | 1 | most of the original's numbers are still there (N e+N ): change the inputs |
| 2 | 1 | Fig. N shows a reading of N but the mark scheme of the part using it doesn't give that value |
| 2 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 2 | 1 | every calculated answer is the same as the original's: the values did not change |
| 1 | 1 | the mark scheme is still wrong after one repair: Part (P): N /N × N × N ^N = N J, so N is fine. h = N /(N ×N ) |
| 1 | 1 | duplicate of another variant |
| 1 | 1 | the mark scheme is still wrong after one repair: The final answer is given as N (%) with N accepted; check: N  |
| 1 | 1 | most of the original's numbers are still there (P): change the inputs |
| 1 | 1 | Fig. N : keep the circuit small: at most N series components, N branches of up to N components |
| 1 | 1 | the mark scheme is still wrong after one repair: Original total current is N +N +N =N A; here N /N =N A, total |
| 1 | 1 | the mark scheme is still wrong after one repair: Half-life range is wrong. Graph: N falls to N between about N |
| 1 | 1 | the mark scheme is still wrong after one repair: Half-life N s is wrong. From the graph, N halves to N at abou |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) says N × N ^N × N = N × N ^N which is correct, but the al |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) The tangent at t = N s: the points show speed rising from |
| 1 | 1 | the mark scheme is still wrong after one repair: Direction given as '_' is wrong: tan⁻¹(N /N ) = N ° is correc |
| 1 | 1 | the mark scheme is still wrong after one repair: Direction: tan⁻¹(N /N ) = N ° east of north is correct, but t |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) The extension N / N = N mm is correct, but k = N /m means |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) k = N / N mm = N /mm = N /m is correct, but the gradient  |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) k = N / N mm = N /mm = N /m is right. (P) extension N /N  |
| 1 | 1 | the mark scheme is still wrong after one repair: (P) is wrong: N +N = N ; N - N - N = N so nucleon number N is |

## Questions that never got a good variant (4): numbers p4-18, numbers p4-355, numbers p4-554, both p4-45

## Judged not applicable by the AI

- 1 x The question is a recall of measuring technique and device choice with no numerical values to change, so a dif
- 1 x The question is entirely recall and description with no input values to change except the N W heater rating, w
- 1 x Part (P) needs the student to draw a magnetic field pattern on a solenoid diagram, and a solenoid with a drawa
- 1 x Fig. N is a diode current-voltage sketch that depends on the negative-voltage region (zero current), and the g
- 1 x The question tests one specific named process, boron neutron capture therapy (boronN plus a neutron giving lit
- 1 x Part (P) needs a circuit diagram with an empty gap in parallel with the lamp for the student to draw the LDR s
- 1 x The question tests the details of named devices (the liquid-in-glass thermometer and the thermocouple thermome

