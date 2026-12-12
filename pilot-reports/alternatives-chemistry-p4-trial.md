# Structured questions: rewriting pilot (chemistry-p4, 55 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$5.00** (1,096,075 tokens in, 365,650 out, 285 calls) in 10.1 minutes.

## numbers

- Tried 40; the AI judged 26 applicable (not applicable: {"Part (c) depends on strontium's atomic number (38) and the mass number of one of its isoto": 1, 'Parts (c) and (d) need the student to draw electrons and charges onto the printed dot-and-': 1, 'The question contains no measured or calculated quantities (only a structural formula, rec': 1, 'The only given number that could change is ΔH = -92 kJ/mol, which is the fixed enthalpy ch': 1, 'Part (a)(i) asks the student to circle the C=C group on the displayed formula, which canno': 1, 'The only numbers are fixed facts (the 450 °C and 200 kPa conditions, the 200 million tonne': 1, 'The only numbers are the 4 carbon atoms and 4 × 12 = 48 in the C_{4}H_{6}O_{6} calculation': 1, 'The required numbers include Mr values 155 (NiSO4) and 18 (H2O), which are fixed by the Pe': 1, 'The question is entirely recall (electrode products, alloy definition, indicator colours) ': 1, 'The task requires changing the Mr values 155 (CoSO4) and 18 (H2O), but these are fixed by ': 1, 'The question is pure recall of process names and contains no numbers or data that can be c': 1, 'The relative atomic mass of thallium must lie between 203 and 205 because the isotopes 203': 1, 'The only numbers are fixed by the chemistry (the carbon count of dodecane, the formulas C_': 1, 'Part (c) needs the student to complete a printed electron-shell diagram, which cannot be r': 1}).
- Variants written: 91; passed every check: **40**; blind solver agreed: 34; uncertain (it lost marks on the original): 8; questions where it did: 6.
- Questions with at least one good variant: 20 of 26.
- 199 calls (about US$0.092 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 18 x keep Table 1 to at most 8 data rows
  - 18 x Table 1 has empty cells but no part asks the student to complete it
  - 6 x the text contains '...': write everything out in full
  - 3 x the blind solver lost marks on calculation part (c)(iv)
  - 3 x the blind solver lost marks on calculation part (g)
  - 3 x the text refers to Table 1, but no table is given
  - 2 x part (d)(ii) is worth 2 marks but has 1 mark points: give one mark point per mark
  - 2 x every calculated answer is the same as the original's: the values did not change
  - 2 x part (a)(i) is worth 2 marks but has 1 mark points: give one mark point per mark
  - 2 x write the Table 1 heading 'year' as 'quantity / unit' (numbers only in the cells)
  - 2 x part (b)(iii) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (d)(i) uses Fig. 1, which is not given

## context

- Tried 15; the AI judged 9 applicable (not applicable: {'The question tests specific named compounds and reactions (cyclic compounds F and G, the d': 1, 'the picture of Fig. 1 could not be cut out of the page': 1, 'The question tests the details of one named process (the Contact process for sulfuric acid': 1, 'The question is about the blast furnace extraction of iron and its picture (Fig. 1) shows ': 1, 'The question tests recall of specific halogens (their data trends, displacement reactions,': 1, 'The question is pure recall about named substances (bauxite, rust, strontium with hydrochl': 1}).
- Variants written: 25; passed every check: **18**; blind solver agreed: 11; uncertain (it lost marks on the original): 7; questions where it did: 3.
- Questions with at least one good variant: 9 of 9.
- 71 calls (about US$0.088 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x the picture's values (4, 5, 6) are missing from the text: state every value the picture showed in words
  - 2 x keep Table 1 to at most 8 data rows
  - 2 x Table 1 has empty cells but no part asks the student to complete it
  - 1 x the picture's values (7) are missing from the text: state every value the picture showed in words
  - 1 x the mark scheme is still wrong after 2 repairs: In (a), the per-gram values are wrong for L and M. L gives 8/4 = 2.0 °C/
  - 1 x the wording is too close to the original: change the setting more

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | context | 4 | 4 | 8 | 8 | 100% |
| A | numbers | 14 | 11 | 43 | 22 | 51% |
| B | numbers | 2 | 2 | 6 | 4 | 67% |
| K | context | 3 | 3 | 9 | 6 | 67% |
| K | numbers | 7 | 4 | 31 | 8 | 26% |
| W | context | 2 | 2 | 8 | 4 | 50% |
| W | numbers | 3 | 3 | 11 | 6 | 55% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 20 | 7 | keep Table N to at most N data rows |
| 20 | 8 | Table N has empty cells but no part asks the student to complete it |
| 6 | 3 | the text contains '_': write everything out in full |
| 6 | 2 | the blind solver lost marks on calculation part (P) |
| 4 | 2 | part (P) is worth N marks but has N mark points: give one mark point per mark |
| 4 | 2 | write the Table N heading '_' as '_' (numbers only in the cells) |
| 3 | 1 | the text refers to Table N but no table is given |
| 2 | 2 | every calculated answer is the same as the original's: the values did not change |
| 2 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 2 | 1 | part (P) uses Fig. N which is not given |
| 2 | 1 | the picture's values (N ) are missing from the text: state every value the picture showed in words |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N g is wrong. N g in N cmN gives N × N /N = N g, which is  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) MN '_' is wrong. n(P) = N × N ^N mol, so V = N / N = N dmN |
| 1 | 1 | the picture's values (P) are missing from the text: state every value the picture showed in words |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), the per-gram values are wrong for L and M. L gives N / |
| 1 | 1 | the wording is too close to the original: change the setting more |

## Questions that never got a good variant (6): numbers p4-16, numbers p4-32, numbers p4-141, numbers p4-223, numbers p4-308, numbers p4-406

## Judged not applicable by the AI

- 1 x Part (P) depends on strontium's atomic number (P) and the mass number of one of its isotopes (P), and these ca
- 1 x Parts (P) and (P) need the student to draw electrons and charges onto the printed dot-and-cross outlines, whic
- 1 x The question contains no measured or calculated quantities (only a structural formula, recall and naming answe
- 1 x The only given number that could change is ΔH = N kJ/mol, which is the fixed enthalpy change of the Haber reac
- 1 x Part (P) asks the student to circle the C=C group on the displayed formula, which cannot be redrawn here, and 
- 1 x The only numbers are fixed facts (the N °C and N kPa conditions, the N million tonnes figure) and the oxidatio
- 1 x The only numbers are the N carbon atoms and N × N = N in the C_{N }H_{N }O_{N } calculation. They are fixed by
- 1 x The required numbers include Mr values N (P) and N (P), which are fixed by the Periodic Table and cannot chang
- 1 x The question is entirely recall (electrode products, alloy definition, indicator colours) with no measured or 
- 1 x The task requires changing the Mr values N (P) and N (P), but these are fixed by the Periodic Table, so changi
- 1 x The question is pure recall of process names and contains no numbers or data that can be changed, so a numbers
- 1 x The relative atomic mass of thallium must lie between N and N because the isotopes N Tl and N Tl are fixed, so
- 1 x The only numbers are fixed by the chemistry (the carbon count of dodecane, the formulas C_{N }H_{N } and C_{N 
- 1 x Part (P) needs the student to complete a printed electron-shell diagram, which cannot be redrawn or described 
- 1 x The question tests specific named compounds and reactions (cyclic compounds F and G, the diacid H, ethanoic ac

