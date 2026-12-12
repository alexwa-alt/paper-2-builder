# Structured questions: rewriting pilot (chemistry-p4, 55 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$4.46** (1,001,800 tokens in, 328,452 out, 285 calls) in 8.7 minutes.

## numbers

- Tried 40; the AI judged 26 applicable (not applicable: {'Part (c) needs the mass number 87 and atomic number 38 of strontium changed by at least 10': 1, 'Parts (c) and (d) require the student to complete printed dot-and-cross outlines (NCl3 and': 1, 'The question contains no measured or calculable quantities to change: it is a structure-ba': 1, 'The only numbers are fixed facts: the typical Haber conditions (450 °C, 20 000 kPa), the M': 1, 'Part (a)(i) requires the student to circle the C=C group on the printed displayed formula ': 1, 'The question is almost entirely recall, and its only changeable number (200 million tonnes': 1, 'The only numbers (4 carbon atoms, 4 × 12 = 48, and the answer for C_{4}H_{6}O_{6}) come fr': 1, 'The required changes include the Mr values 155 (NiSO4) and 18 (H2O), which are fixed by th': 1, 'The question is entirely qualitative recall (electrolysis products, alloy definition, acid': 1, 'The task requires changing the Mr values 155 (CoSO4) and 18 (H2O), but these are fixed by ': 1, 'The question is pure recall of process names with no numbers or data, so there are no inpu': 1, 'The numbers to change (17 for the proton number of Cl, 37 and 38 for nucleon and neutron n': 1, 'The question is recall and structure work with no measured or given quantities that can ch': 1, 'Part (c) needs the student to complete a printed electron-shell diagram, which cannot be r': 1}).
- Variants written: 76; passed every check: **47**; blind solver agreed: 33; uncertain (it lost marks on the original): 12; questions where it did: 7.
- Questions with at least one good variant: 24 of 26.
- 224 calls (about US$0.088 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 10 x the text contains '...': write everything out in full
  - 5 x the blind solver lost marks on calculation part (b), (c)
  - 3 x write the Table 1 heading 'hydrocarbons' as 'quantity / unit' (numbers only in the cells)
  - 2 x every calculated answer is the same as the original's: the values did not change
  - 2 x part (a)(i) is worth 2 marks but has 1 mark points: give one mark point per mark
  - 2 x write the Table 1 heading 'year' as 'quantity / unit' (numbers only in the cells)
  - 2 x part (b)(iii) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (d)(i) uses Fig. 1, which is not given
  - 2 x part (e): the working 'C: 64.62/12 = 5.385; H: 10.77/1 = 10.77; O: 24.62/16 = 1.539; ratio 5.385/1.539 : 10.77/1.539 : 1
  - 2 x part (e): the working 'C: 62.07/12 = 5.17; H: 10.34/1 = 10.34; O: 27.59/16 = 1.72; ratio 5.17/1.72 : 10.34/1.72 : 1.72/1
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) The scheme adds 'yellow to red' and 'yellow to pink/red' as acce
  - 1 x part (b)(i) uses Fig. 1, which is not given

## context

- Tried 15; the AI judged 8 applicable (not applicable: {'The question tests specific named compounds (F, G, H, J, ethanoic acid) and a fixed kept s': 1, 'the picture of Fig. 1 could not be cut out of the page': 1, 'The question is about the Contact process for sulfuric acid, a named industrial process wh': 1, 'The question is about the extraction of iron in the blast furnace, shown in a fixed pictur': 1, 'The question tests specific halogen properties and reactions (halogen data, displacement, ': 1, 'The question tests recall of specific named processes and substances (carbon and chlorinat': 1, 'The question is about specific substances (aluminium ore, iron rusting, strontium with hyd': 1}).
- Variants written: 20; passed every check: **16**; blind solver agreed: 9; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 8 of 8.
- 60 calls (about US$0.063 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x the picture's values (4, 5, 6) are missing from the text: state every value the picture showed in words
  - 2 x the picture's values (7) are missing from the text: state every value the picture showed in words

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | context | 3 | 3 | 6 | 6 | 100% |
| A | numbers | 14 | 12 | 50 | 23 | 46% |
| B | numbers | 2 | 2 | 7 | 4 | 57% |
| K | context | 3 | 3 | 6 | 6 | 100% |
| K | numbers | 7 | 7 | 15 | 14 | 93% |
| W | context | 2 | 2 | 8 | 4 | 50% |
| W | numbers | 3 | 3 | 8 | 6 | 75% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 10 | 5 | the text contains '_': write everything out in full |
| 6 | 4 | every calculated answer is the same as the original's: the values did not change |
| 5 | 1 | write the Table N heading '_' as '_' (numbers only in the cells) |
| 5 | 1 | the blind solver lost marks on calculation part (P), (P) |
| 4 | 1 | part (P): the working '_' is not a plain arithmetic expression |
| 3 | 2 | part (P) uses Fig. N which is not given |
| 2 | 1 | part (P) is worth N marks but has N mark points: give one mark point per mark |
| 2 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 2 | 1 | the picture's values (N ) are missing from the text: state every value the picture showed in words |
| 2 | 1 | the picture's values (P) are missing from the text: state every value the picture showed in words |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The scheme adds '_' and '_' as accepted answers. Methyl or |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Mark scheme answer of N g is wrong; the correct valu |

## Questions that never got a good variant (2): numbers p4-259, numbers p4-478

## Judged not applicable by the AI

- 1 x Part (P) needs the mass number N and atomic number N of strontium changed by at least N %, but N defines stron
- 1 x Parts (P) and (P) require the student to complete printed dot-and-cross outlines (N ClN and LiCl with partly d
- 1 x The question contains no measured or calculable quantities to change: it is a structure-based and recall quest
- 1 x The only numbers are fixed facts: the typical Haber conditions (N °C, N kPa), the Mr of (P)SON and its nitroge
- 1 x Part (P) requires the student to circle the C=C group on the printed displayed formula of compound E, and (P) 
- 1 x The question is almost entirely recall, and its only changeable number (N million tonnes) is not used in any a
- 1 x The only numbers (N carbon atoms, N × N = N and the answer for C_{N }H_{N }O_{N }) come from the fixed formula
- 1 x The required changes include the Mr values N (P) and N (P), which are fixed by the Periodic Table, so changing
- 1 x The question is entirely qualitative recall (electrolysis products, alloy definition, acid ion, indicator colo
- 1 x The task requires changing the Mr values N (P) and N (P), but these are fixed by the Periodic Table, so changi
- 1 x The question is pure recall of process names with no numbers or data, so there are no input values that can be
- 1 x The numbers to change (N for the proton number of Cl, N and N for nucleon and neutron numbers) are fixed by th
- 1 x The question is recall and structure work with no measured or given quantities that can change; the only numbe
- 1 x Part (P) needs the student to complete a printed electron-shell diagram, which cannot be redrawn here, and the
- 1 x The question tests specific named compounds (F, G, H, J, ethanoic acid) and a fixed kept structure picture, so

