# Structured questions: rewriting pilot (chemistry-p4, 100 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$9.32** (2,246,410 tokens in, 645,972 out, 611 calls) in 18.2 minutes.

## numbers

- Tried 60; the AI judged 42 applicable (not applicable: {'The required changes include the relative formula masses 142 (Na_{2}SO_{4}) and 18 (H_{2}O': 1, 'The required changes include the relative formula masses 208 (BaCl_{2}) and 18 (H_{2}O), w': 1, 'The calculated answers (Mr of PbCO3 = 267, 86.6% lead in PbS and 77.5% lead in PbCO3) are ': 1, 'The only numbers in the question are the atom counts in C_{3}H_{6}Cl_{2} (and the fixed ba': 1, 'the original has no numbers to change': 5, 'The question depends on a partly completed dot-and-cross diagram that the student must fin': 1, 'Part (b) requires the student to complete a dot-and-cross diagram by drawing electrons on ': 1, 'The only given value that can change is the enthalpy change of -92 kJ/mol, which is the re': 1, 'Part (a)(i) requires the student to draw a circle on the displayed formula, and (a)(ii) de': 1, 'The numbers 46 and 6 come from fixed chemistry (2 × 23 from the formula Na_{2}Cr_{2}C_{10}': 1, 'The numbers are fixed by the chemistry: 46 is 2 × 23 from the formula Na_{2}S_{2}O_{7}, an': 1, 'The required inputs include the relative formula masses 155 (CoSO_{4}) and 18 (H_{2}O), wh': 1, 'Part (c) needs the student to complete a printed electron-shell diagram, which cannot be r': 1}).
- Variants written: 90; passed every check: **82**; blind solver agreed: 48; uncertain (it lost marks on the original): 24; questions where it did: 11.
- Questions with at least one good variant: 41 of 42. Variants corrected by a repair call after failing a check: 14.
- 367 calls (about US$0.098 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 4 x most of the original's numbers are still there (4, 18, 161): change the inputs
  - 1 x the mark scheme is still wrong after 2 repairs: (a) Data: 22 cm3 at 20 s and 28 cm3 at 30 s, so 24 cm3 is reached at abo
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(i) 'oxides of nitrogen / nitrogen oxides / NOx' is wrong: the questi
  - 1 x the mark scheme is still wrong after 2 repairs: (d)(ii) M1: 0.403 ÷ 161 = 0.002503, which rounds to 0.0025, so that is f
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(i) 16FeS2 + 44O2 → 32SO2 + 8Fe2O3 is not balanced: oxygen on the lef

## context

- Tried 25; the AI judged 14 applicable (not applicable: {'The question tests recall of one named industrial process (the Haber process, its conditio': 1, 'The question tests the electrolysis of aqueous sodium chloride, which is shown and labelle': 1, 'The question tests the blast furnace extraction of iron, iron ore, rusting and iron(II) ch': 1, 'The pictures fix the substances (a methane dot-and-cross outline and a sulfur dioxide gas ': 1, 'The question tests recall of the named Haber process and the manufacture of nitric acid (s': 1, 'This is a recall question whose setting (the blast furnace, photosynthesis, acid-base indi': 1, 'The question tests recall about named substances and processes (glucose, photosynthesis, f': 1, 'The question is a recall task on a fixed list of named substances, so the substances are t': 1, 'The question tests named details of aluminium extraction (bauxite, cryolite, carbon electr': 1, 'Every part tests specific substances (the sulfur-34 atom, sulfur dioxide, the compound S_{': 1, 'The question is about specific substances (the alkali metals, rubidium isotopes, Na_{2}S),': 1}).
- Variants written: 30; passed every check: **28**; blind solver agreed: 17; uncertain (it lost marks on the original): 11; questions where it did: 6.
- Questions with at least one good variant: 14 of 14. Variants corrected by a repair call after failing a check: 2.
- 114 calls (about US$0.073 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: (f) The order calcium, magnesium, zinc, copper, silver is wrong. Calcium
  - 1 x the mark scheme is still wrong after 2 repairs: In (f), the 1-mark alternative 'sodium, aluminium, copper, iron, gold' i

## both

- Tried 15; the AI judged 12 applicable (not applicable: {'the original has no numbers to change': 2, 'Part (b) has a fixed answer of 14 (the CH2 difference between C2H4 and C3H6), which cannot': 1}).
- Variants written: 27; passed every check: **24**; blind solver agreed: 11; uncertain (it lost marks on the original): 10; questions where it did: 4.
- Questions with at least one good variant: 12 of 12. Variants corrected by a repair call after failing a check: 0.
- 100 calls (about US$0.107 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: (e) The scheme is contradictory: 'reverse order scores 0' conflicts with
  - 1 x the mark scheme is still wrong after 2 repairs: (d) 0.125 g is wrong. 30/72 × 0.30 = 0.125 g, which is arithmetically co
  - 1 x every calculated answer is the same as the original's: the values did not change

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 8 | 8 | 16 | 16 | 100% |
| A | context | 5 | 5 | 10 | 10 | 100% |
| A | numbers | 21 | 20 | 46 | 40 | 87% |
| B | both | 1 | 1 | 4 | 2 | 50% |
| B | context | 2 | 2 | 4 | 4 | 100% |
| B | numbers | 4 | 4 | 9 | 8 | 89% |
| K | both | 3 | 3 | 7 | 6 | 86% |
| K | context | 4 | 4 | 10 | 8 | 80% |
| K | numbers | 11 | 11 | 23 | 22 | 96% |
| M | numbers | 1 | 1 | 2 | 2 | 100% |
| W | context | 3 | 3 | 6 | 6 | 100% |
| W | numbers | 5 | 5 | 10 | 10 | 100% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 4 | 1 | most of the original's numbers are still there (N ): change the inputs |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Data: N cmN at N s and N cmN at N s, so N cmN is reached a |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is wrong: the question asks for the oxide pollutant wi |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) MN : N ÷ N = N which rounds to N so that is fine. MN : N ÷ |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N FeSN + N ON → N SON + N FeN ON is not balanced: oxygen o |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The order calcium, magnesium, zinc, copper, silver is wron |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), the N -mark alternative '_' is not a single adjacent s |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The scheme is contradictory: '_' conflicts with the origin |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N g is wrong. N /N × N = N g, which is arithmetically corr |
| 1 | 1 | every calculated answer is the same as the original's: the values did not change |

## Questions that never got a good variant (1): numbers p4-352

## Judged not applicable by the AI

- 7 x the original has no numbers to change
- 1 x The required changes include the relative formula masses N (N a_{N }SO_{N }) and N (H_{N }O), which are fixed 
- 1 x The required changes include the relative formula masses N (BaCl_{N }) and N (H_{N }O), which are fixed by the
- 1 x The calculated answers (Mr of PbCON = N % lead in PbS and N % lead in PbCON ) are fixed by the relative atomic
- 1 x The only numbers in the question are the atom counts in C_{N }H_{N }Cl_{N } (and the fixed balancing coefficie
- 1 x The question depends on a partly completed dot-and-cross diagram that the student must finish by drawing on it
- 1 x Part (P) requires the student to complete a dot-and-cross diagram by drawing electrons on a printed figure. Th
- 1 x The only given value that can change is the enthalpy change of N kJ/mol, which is the real value for this reac
- 1 x Part (P) requires the student to draw a circle on the displayed formula, and (P) depends on reading that struc
- 1 x The numbers N and N come from fixed chemistry (N × N from the formula N a_{N }Cr_{N }C_{N }O_{N }, and N as th
- 1 x The numbers are fixed by the chemistry: N is N × N from the formula N a_{N }S_{N }O_{N }, and N is N × N so ne
- 1 x The required inputs include the relative formula masses N (CoSO_{N }) and N (H_{N }O), which are fixed by the 
- 1 x Part (P) needs the student to complete a printed electron-shell diagram, which cannot be redrawn or replaced b
- 1 x The question tests recall of one named industrial process (the Haber process, its conditions and iron catalyst
- 1 x The question tests the electrolysis of aqueous sodium chloride, which is shown and labelled in the unchanged F

