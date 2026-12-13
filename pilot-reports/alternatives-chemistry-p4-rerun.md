# Structured questions: rewriting pilot (chemistry-p4, 22 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$2.49** (548,165 tokens in, 174,976 out, 165 calls) in 5.1 minutes.

## numbers

- Tried 22; the AI judged 19 applicable (not applicable: {'The only changeable input is the production figure in the opening sentence, and the only c': 1, 'the original has no numbers to change': 2}).
- Variants written: 39; passed every check: **38**; blind solver agreed: 23; uncertain (it lost marks on the original): 8; questions where it did: 4.
- Questions with at least one good variant: 19 of 19. Variants corrected by a repair call after failing a check: 5.
- 165 calls (about US$0.113 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x every calculated answer is the same as the original's: the values did not change

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | numbers | 16 | 16 | 33 | 32 | 97% |
| B | numbers | 3 | 3 | 6 | 6 | 100% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 1 | 1 | every calculated answer is the same as the original's: the values did not change |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x The only changeable input is the production figure in the opening sentence, and the only calculated answer is 

## Every question

### numbers p4-3 (applicable: True, control right: True, 11 calls, $0.547)
**Original**
```
The table shows some properties of four halogens.
element | melting point in °C | boiling point in °C | density of liquid at melting point in g/cm3
fluorine | –220 | –188 | 
chlorine | –101 |  | 1.56
bromine | –7 | 59 | 3.12
iodine | 114 | 184 | 4.93
(a)(i) [2] Complete the table by predicting:
- the boiling point of chlorine
- the density of fluorine at its melting point.
(a)(ii) [1] Describe the trend in the melting points of the halogens down the group.
(a)(iii) [2] Deduce the physical state of iodine at 130 °C.
Explain your answer.
(b)(i) [1] Give the electronic structure of a fluorine atom.
(b)(ii) [1] Explain why a fluoride ion has a single negative charge.
(c) [1] Magnesium reacts with excess fluorine to produce magnesium fluoride.
When 2.40 g of magnesium is reacted, 6.20 g of magnesium fluoride is produced.

Calculate the mass of magnesium needed to produce 1.24 g of magnesium fluoride.

mass of magnesium = ........ g
-- mark scheme --
(a)(i) [2] boiling point of chlorine: any values between –100 and 10 (°C) (inclusive of these values) (1) | density of fluorine: any values between 0.20 and 1.55 (g / cm3) (inclusive of these values) (1)
(a)(ii) [1] increases
(a)(iii) [2] liquid (1) | 130 (°C) is between the melting and boiling point / the melting point is lower than 130 (°C) AND the boiling point is above 130 (°C) (1)
(b)(i) [1] 2,7
(b)(ii) [1] the number of electrons is one more than the number of protons / it has 9 protons and 10 electrons (1)
(c) [1] 0.48(0) (g)
```
**Variant 1: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
The table shows some properties of four halogens.
element | melting point / °C | boiling point / °C | density of liquid at melting point in g/cm^{3}
fluorine | -240 | -210 | 
chlorine | -115 |  | 1.75
bromine | -8 | 66 | 4.45
iodine | 126 | 205 | 5.73
(a)(i) [2] Complete the table by predicting:
- the boiling point of chlorine
- the density of fluorine at its melting point.
(a)(ii) [1] Describe the trend in the melting points of the halogens down the group.
(a)(iii) [2] Deduce the physical state of iodine at 160 °C.
Explain your answer.
(b)(i) [1] Give the electronic structure of a fluorine atom.
(b)(ii) [1] Explain why a fluoride ion has a single negative charge.
(c) [1] Magnesium reacts with excess fluorine to produce magnesium fluoride.
When 2.88 g of magnesium is reacted, 7.44 g of magnesium fluoride is produced.

Calculate the mass of magnesium needed to produce 1.86 g of magnesium fluoride.
-- mark scheme --
(a)(i) [2] boiling point of chlorine: any value from -100 to 10 (°C) inclusive (above the melting point of chlorine, -115 °C, and below the boiling point of bromine, 66 °C); accept the real value of about -34 (°C) | density of fluorine at its melting point: any value from 0.20 to 1.70 (g / cm^3) inclusive (less than the density of chlorine, 1.75 g / cm^3); ignore missing units
(a)(ii) [1] increases
(a)(iii) [2] liquid | 160 (°C) is above the melting point (126 °C) AND below the boiling point (205 °C) / 160 (°C) is between 126 (°C) and 205 (°C); ecf only if the state given is consistent with the reasoning shown
(b)(i) [1] 2,7
(b)(ii) [1] the number of electrons is one more than the number of protons / it has 9 protons and 10 electrons
(c) [1] 0.72 (g)
```
changed: fluorine melting point -220 -> -240 °C; fluorine boiling point -188 -> -210 °C; chlorine melting point -101 -> -115 °C; chlorine density 1.56 -> 1.75 g/cm^{3}; bromine melting point -7 -> -8 °C; bromine boiling point 59 -> 66 °C; bromine density 3.12 -> 4.45 g/cm^{3}; iodine melting point 114 -> 126 °C; iodine boiling point 184 -> 205 °C; iodine density 4.93 -> 5.73 g/cm^{3}; temperature for iodine state 130 -> 160 °C; mass of Mg 2.40 -> 2.88 g; mass of MgF_{2} 6.20 -> 7.44 g; mass of MgF_{2} required 1.24 -> 1.86 g; answer 0.48 -> 0.72 g
notes: check: the mark scheme was corrected after review ((a)(i) chlorine boiling point range -100 to 10 °C is inconsistent with the variant's own data: chlorine melts at -115...); check: the mark scheme was corrected after review (Part (c): 2.88/7.44 = 0.387; 1.86 g is 1/4 of 7.44 g, so the mass of Mg is 2.88/4 = 0.72 g, which is correct. Part...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme is correct: 1.86/7.44 = 0.25 and 0.25 × 2.88 = 0.72 g, and the (a)(i) ranges contain the real values (about -34 °C for...)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-1-q1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-1-q1.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-1-ms1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
The table shows some properties of four halogens.
element | melting point / °C | boiling point / °C | density of liquid at melting point in g/cm^{3}
fluorine | -250 | -160 | 
chlorine | -80 |  | 2.00
bromine | -5 | 50 | 3.60
iodine | 100 | 220 | 6.73
(a)(i) [2] Complete the table by predicting:
- the boiling point of chlorine
- the density of fluorine at its melting point.
(a)(ii) [1] Describe the trend in the melting points of the halogens down the group.
(a)(iii) [2] Deduce the physical state of iodine at 170 °C.
Explain your answer.
(b)(i) [1] Give the electronic structure of a fluorine atom.
(b)(ii) [1] Explain why a fluoride ion has a single negative charge.
(c) [1] Magnesium reacts with excess fluorine to produce magnesium fluoride.
When 1.80 g of magnesium is reacted, 4.65 g of magnesium fluoride is produced.

Calculate the mass of magnesium needed to produce 2.79 g of magnesium fluoride.
-- mark scheme --
(a)(i) [2] boiling point of chlorine: any value between -100 and 10 (°C) inclusive | density of fluorine: any value between 0.20 and 1.95 (g / cm^{3}) inclusive
(a)(ii) [1] increases
(a)(iii) [2] liquid | 170 (°C) is between the melting point and the boiling point / the melting point is lower than 170 (°C) AND the boiling point is above 170 (°C)
(b)(i) [1] 2,7
(b)(ii) [1] the number of electrons is one more than the number of protons / it has 9 protons and 10 electrons
(c) [1] 1.08 (g)
```
changed: fluorine melting point -220 -> -250 °C; fluorine boiling point -188 -> -160 °C; chlorine melting point -101 -> -80 °C; chlorine density 1.56 -> 2.00 g/cm^{3}; bromine melting point -7 -> -5 °C; bromine boiling point 59 -> 50 °C; bromine density 3.12 -> 3.60 g/cm^{3}; iodine melting point 114 -> 100 °C; iodine boiling point 184 -> 220 °C; iodine density 4.93 -> 6.73 g/cm^{3}; temperature for iodine state 130 -> 170 °C; mass of Mg 2.40 -> 1.80 g; mass of MgF_{2} 6.20 -> 4.65 g; mass of MgF_{2} required 1.24 -> 2.79 g; answer 0.48 -> 1.08 g
notes: check: Chlorine melting point -80 °C and boiling range -100 to 10 °C: the lower part of the accepted range (-100 to -80) lies below the melting point, so it is physically impossible. Fluorine's boiling...
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-2-q1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-2-q1.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-2-ms1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-3-numbers-2-ms1.png)

### numbers p4-48 (applicable: True, control right: True, 6 calls, $0.059)
**Original**
```
Sodium hydrogencarbonate is found in baking powder.

When sodium hydrogencarbonate is heated it forms three products.

2NaHCO3 → Na2CO3 + H2O + CO2
(a) [1] Name the type of reaction that takes place when sodium hydrogencarbonate reacts in this way.
(b) [4] Calculate the volume of carbon dioxide formed at room temperature and pressure when 12.6 g of NaHCO3 is heated using the following steps:
- determine the mass of one mole of NaHCO3 ... g
- calculate the number of moles of NaHCO3 used ... moles
- determine the number of moles of carbon dioxide formed ... moles
- calculate the volume of carbon dioxide formed at room temperature and pressure. ... dm3
(c) [2] Limewater is aqueous calcium hydroxide. Carbon dioxide turns limewater milky because a white precipitate forms.

Write the formula of:
- calcium hydroxide
- the white precipitate that forms when limewater turns milky.
-- mark scheme --
(a) [1] (thermal) decomposition
(b) [4] 84 (1) | 12.6 / 84 = 0.15(00) (1) | 0.15(00) / 2 = 0.075(00) (1) | 0.075(0) × 24.0 = 1.8 (1)
(c) [2] Ca(OH)2 (1) | CaCO3 (1)
```
**Variant 1: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
Sodium hydrogencarbonate is found in baking powder.

When sodium hydrogencarbonate is heated it forms three products.

2NaHCO_{3} → Na_{2}CO_{3} + H_{2}O + CO_{2}
(a) [1] Name the type of reaction that takes place when sodium hydrogencarbonate reacts in this way.
(b) [4] Calculate the volume of carbon dioxide formed at room temperature and pressure when 16.8 g of NaHCO_{3} is heated using the following steps:
- determine the mass of one mole of NaHCO_{3}
- calculate the number of moles of NaHCO_{3} used
- determine the number of moles of carbon dioxide formed
- calculate the volume of carbon dioxide formed at room temperature and pressure.
(c) [2] Limewater is aqueous calcium hydroxide. Carbon dioxide turns limewater milky because a white precipitate forms.

Write the formula of:
- calcium hydroxide
- the white precipitate that forms when limewater turns milky.
-- mark scheme --
(a) [1] (thermal) decomposition (1)
(b) [4] M_{r} of NaHCO_{3} = 84 (g) (1) | 16.8 / 84 = 0.20 (moles) (1) (ecf) | 0.20 / 2 = 0.10 (moles of CO_{2}) (1) (ecf) | 0.10 × 24 = 2.4 (dm^{3}) (1) (ecf)
(c) [2] Ca(OH)_{2} (1) | CaCO_{3} (1)
```
changed: mass of NaHCO_{3} 12.6 g -> 16.8 g; answers recalculated: 0.20 mol NaHCO_{3}, 0.10 mol CO_{2}, 2.4 dm^{3}
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-1-q1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-1-q1.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-1-ms1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
Sodium hydrogencarbonate is found in baking powder.

When sodium hydrogencarbonate is heated it forms three products.

2NaHCO_{3} → Na_{2}CO_{3} + H_{2}O + CO_{2}
(a) [1] Name the type of reaction that takes place when sodium hydrogencarbonate reacts in this way.
(b) [4] Calculate the volume of carbon dioxide formed at room temperature and pressure when 8.4 g of NaHCO_{3} is heated using the following steps:
- determine the mass of one mole of NaHCO_{3}
- calculate the number of moles of NaHCO_{3} used
- determine the number of moles of carbon dioxide formed
- calculate the volume of carbon dioxide formed at room temperature and pressure.
(c) [2] Limewater is aqueous calcium hydroxide. Carbon dioxide turns limewater milky because a white precipitate forms.

Write the formula of:
- calcium hydroxide
- the white precipitate that forms when limewater turns milky.
-- mark scheme --
(a) [1] (thermal) decomposition (1)
(b) [4] M_{r} of NaHCO_{3} = 84 (g) (1) | 8.4 / 84 = 0.10 (moles) (1) (ecf) | 0.10 / 2 = 0.050 (moles of CO_{2}) (1) (ecf) | 0.050 × 24 = 1.2 (dm^{3}) (1) (ecf)
(c) [2] Ca(OH)_{2} (1) | CaCO_{3} (1)
```
changed: mass of NaHCO_{3} 12.6 g -> 8.4 g; answers recalculated: 0.10 mol NaHCO_{3}, 0.050 mol CO_{2}, 1.2 dm^{3}
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-2-q1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-2-q1.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-2-ms1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-48-numbers-2-ms1.png)

### numbers p4-74 (applicable: True, control right: True, 11 calls, $0.884)
**Original**
```
A student investigated the reaction of small pieces of calcium carbonate with dilute hydrochloric acid. The hydrochloric acid was in excess.

CaCO3 + 2HCl → CaCl2 + CO2 + H2O

The rate of reaction is found by measuring the decrease in the mass of the reaction mixture with time.

The results are shown on the graph.
metal | observations
iron | bubbles produced slowly
magnesium | bubbles produced very rapidly
nickel | bubbles produced very slowly
silver | no bubbles produced
[figure] Graph of mass of reaction mixture / g (y-axis, 198 to 200 with gridlines at 198, 199, 200) against time / s (x-axis, 0 to 140, labelled every 20). Curve starts 
(a) [1] Deduce the time taken from the beginning of the experiment for the mass of the reaction mixture to decrease by 1.0 g.
(b) [2] The experiment was repeated using dilute hydrochloric acid of a higher concentration.

All other conditions stayed the same.

Draw a line on the grid to show how the mass of the reaction mixture changes with time using acid of a higher concentration.
(c) [2] Describe the effect each of the following has on the rate of reaction of calcium carbonate with hydrochloric acid.

All other conditions stay the same.

The reaction is carried out at a higher temperature.

The reaction is carried out using large pieces of calcium carbonate instead of small pieces of calcium carbonate.
(d) [1] When 0.44 g of calcium carbonate is used, 100 cm3 of carbon dioxide gas is formed.

Calculate the mass of calcium carbonate needed to produce 25 cm3 of carbon dioxide gas.
(e) [2] The table compares the reaction of four metals with dilute hydrochloric acid.

Put the four metals in order of their reactivity.
Put the least reactive metal first.

least reactive → most reactive (four empty boxes)
-- mark scheme --
(a) [1] 36 (s)
(b) [2] steeper initial gradient starting at 0–0 point (1) | levels out at original horizontal line (same decrease in mass) (1)
(c) [2] higher temperature: (rate) increases / faster (1) | large pieces of CaCO3: (rate) decreases / slower (1)
(d) [1] 0.11 g
(e) [2] silver < nickel < iron < magnesium (2) | if 2 marks not awarded, 1 mark for 1 consecutive pair reversed / magnesium < iron < nickel < silver
```
**Variant 1: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
A student investigated the reaction of small pieces of calcium carbonate with dilute hydrochloric acid. The hydrochloric acid was in excess.

CaCO_{3} + 2HCl → CaCl_{2} + CO_{2} + H_{2}O

The rate of reaction is found by measuring the decrease in the mass of the reaction mixture with time. The results are shown on the graph in Fig. 1.
metal | observations
iron | bubbles produced slowly
magnesium | bubbles produced very rapidly
nickel | bubbles produced very slowly
silver | no bubbles produced
[figure] graph, x: time / s (0 to 140), y: decrease in mass of reaction mixture / g (0 to 2), crosses at (0, 0); (20, 0.73); (40, 1.1); (48, 1.2); (60, 1.3); (80, 1.4); 
[figure] blank graph grid for the student to plot on
(a) [1] Use Fig. 1 to deduce the time taken from the beginning of the experiment for the mass of the reaction mixture to decrease by 1.2 g.
(b) [2] The experiment was repeated using dilute hydrochloric acid of a higher concentration. All other conditions stayed the same. Draw a line on the grid in Fig. 2 to show how the decrease in mass of the reaction mixture changes with time using acid of a higher concentration. The curve in Fig. 1 shows the original results.
(c) [2] Describe the effect each of the following has on the rate of reaction of calcium carbonate with hydrochloric acid. All other conditions stay the same.

The reaction is carried out at a higher temperature.

The reaction is carried out using large pieces of calcium carbonate instead of small pieces of calcium carbonate.
(d) [1] When 0.22 g of calcium carbonate is used, 50 cm^{3} of carbon dioxide gas is formed. Calculate the mass of calcium carbonate needed to produce 32 cm^{3} of carbon dioxide gas.
(e) [2] Table 1 compares the reaction of four metals with dilute hydrochloric acid. Put the four metals in order of their reactivity. Put the least reactive metal first.

least reactive → most reactive (four empty boxes)
-- mark scheme --
(a) [1] 48 (s) (accept 47–49)
(b) [2] steeper initial gradient starting at the 0,0 point (B1) | levels out at the original horizontal line / same final decrease in mass of about 1.5 g (B1)
(c) [2] higher temperature: (rate) increases / faster (B1) | large pieces of calcium carbonate: (rate) decreases / slower (B1)
(d) [1] 0.14 g (A1) (0.1408 unrounded)
(e) [2] silver, nickel, iron, magnesium in this order (all four correct = 2 marks) | if the full order is not correct, one adjacent (consecutive) pair reversed, e.g. nickel, silver, iron, magnesium or silver, iron, nickel, magnesium or silver, nickel, magnesium, iron, scores 1 mark (fully reversed order or any other order scores 0)
```
changed: mass of CaCO_{3}: 0.44 g -> 0.22 g; volume of CO_{2}: 100 cm^{3} -> 50 cm^{3} (chosen to be consistent with 0.22 g CaCO_{3}; 75 would be unrealistic); volume of CO_{2} required: 25 cm^{3} -> 32 cm^{3}; decrease in mass asked in (a): 1.0 g -> 1.2 g; answer 36 s -> 48 s; graph redrawn as decrease in mass (axes must start at 0); final decrease 1.4 g -> 1.5 g; answer (d): 0.11 g -> 0.14 g
notes: check: Fig. 1 now plots decrease in mass (0 to 1.5 g) rather than total mass, and the graph is on a separate Fig. 2 grid. Skills and steps are unchanged. The (d) answer 0.14 g is a scaled ratio, as in the...; check: the mark scheme was corrected after review ((e) The scheme's marking is internally inconsistent: it says 'silver, nickel, iron, magnesium' scores B1 then says the...)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-q1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-q1.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-q2.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-q2.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-q3.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-q3.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-ms1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-1-ms1.png)
**Variant 2: OK** (solver: concern, blind score 8/8)
**Rewritten**
```
A student investigated the reaction of small pieces of calcium carbonate with dilute hydrochloric acid. The hydrochloric acid was in excess.

CaCO_{3} + 2HCl → CaCl_{2} + CO_{2} + H_{2}O

The rate of reaction is found by measuring the decrease in the mass of the reaction mixture with time. The results are shown on the graph in Fig. 1.
metal | observations
iron | bubbles produced slowly
magnesium | bubbles produced very rapidly
nickel | bubbles produced very slowly
silver | no bubbles produced
[figure] graph, x: time / s (0 to 140), y: decrease in mass of reaction mixture / g (0 to 2.5), crosses at (0, 0); (10, 0.66); (20, 1.1); (30, 1.4); (40, 1.6); (60, 1.82
[figure] blank graph grid for the student to plot on
(a) [1] Use Fig. 1 to deduce the time taken from the beginning of the experiment for the mass of the reaction mixture to decrease by 1.4 g.
(b) [2] The experiment was repeated using dilute hydrochloric acid of a higher concentration. All other conditions stayed the same. Draw a line on the grid in Fig. 2 to show how the decrease in mass of the reaction mixture changes with time using acid of a higher concentration. The curve in Fig. 1 shows the original results.
(c) [2] Describe the effect each of the following has on the rate of reaction of calcium carbonate with hydrochloric acid. All other conditions stay the same.

The reaction is carried out at a higher temperature.

The reaction is carried out using large pieces of calcium carbonate instead of small pieces of calcium carbonate.
(d) [1] When 0.50 g of calcium carbonate is used, 120 cm^{3} of carbon dioxide gas is formed. Calculate the mass of calcium carbonate needed to produce 18 cm^{3} of carbon dioxide gas.
(e) [2] Table 1 compares the reaction of four metals with dilute hydrochloric acid. Put the four metals in order of their reactivity. Put the least reactive metal first. Write the four metals in order on the line, from least reactive to most reactive.
-- mark scheme --
(a) [1] 30 (s) (accept 29–31)
(b) [2] steeper initial gradient starting at the 0,0 point (B1) | levels out at the original horizontal line / same final decrease in mass of 2.0 g (B1)
(c) [2] higher temperature: (rate) increases / faster (B1) | large pieces of calcium carbonate: (rate) decreases / slower (B1)
(d) [1] 0.075 g (A1)
(e) [2] silver, nickel, iron, magnesium in this order = 2 marks (B1 for first mark: at most one pair of neighbouring metals reversed) | B1 for second mark: completely correct order; if only one pair of neighbouring metals is reversed, award 1 mark only; fully reversed order scores 0
```
changed: mass of CaCO_{3}: 0.44 g -> 0.50 g; volume of CO_{2}: 100 cm^{3} -> 120 cm^{3} (consistent with 0.50 g CaCO_{3} at 24 dm^{3}/mol); volume of CO_{2} required: 25 cm^{3} -> 18 cm^{3}; answer (d): 0.11 g -> 0.075 g (exact value, no rounding needed); decrease in mass asked in (a): 1.0 g -> 1.4 g; answer 36 s -> 30 s; graph redrawn as decrease in mass (axes must start at 0); final decrease 1.4 g -> 2.0 g, last points set to 1.97, 1.99, 2.0 so the plateau is clearly 2.0 g; (e) instruction and mark scheme clarified so the order is written on one line and the marking is unambiguous
notes: check: the solver raised a concern: Fig. 2 is blank and not shown, so the line in (b) can only be described, not drawn.; check: corrected after the checks found: the blind solver scored 6/8, well below the original's 8/8; check: the solver raised a concern: Fig. 2 is blank and not given, so the line in (b) can only be described, not drawn. Also Table 1 is unrelated to the calcium carbonate experiment but is used in (e).; check: The graph is now a decrease-in-mass plot, and (e) asks for the metals to be written on a line rather than in boxes. This is a trivial difference. Skills and steps are the same.
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-q1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-q1.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-q2.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-q2.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-q3.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-q3.png)
![alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-ms1.png](alternatives-chemistry-p4-rerun-images/chemistry-p4-p4-74-numbers-2-ms1.png)

### numbers p4-82 (applicable: True, control right: True, 9 calls, $0.508)
**Original**
```
A student investigated the reaction of small pieces of zinc with dilute hydrochloric acid. The hydrochloric acid was in excess.

Zn + 2HCl → ZnCl2 + H2

The rate of reaction is found by measuring the increase in volume of hydrogen gas with time.

The results are shown on the graph.
[figure] Graph of volume of hydrogen gas / cm3 (y-axis, 0 to 60, labelled every 10) against time / s (x-axis, 0 to 140, labelled every 20). A smooth curve starts at the 
(a) [1] Deduce the time taken from the beginning of the experiment to collect 30 cm3 of hydrogen gas.

time = ............ s
(b) [2] The experiment was repeated using dilute hydrochloric acid of a higher concentration.

All other conditions stayed the same.

Draw a line on the grid to show how the volume of hydrogen gas changes with time.
(c) [2] Describe the effect each of the following has on the rate of reaction of zinc with dilute hydrochloric acid.

All other conditions stay the same.

The reaction is carried out at a lower temperature.

The reaction is carried out using zinc powder instead of small pieces of zinc.
(d) [1] When 0.065 g of zinc is used, 24 cm3 of hydrogen gas is formed.

Calculate the mass of zinc needed to produce 96 cm3 of hydrogen gas.

mass of zinc = ............ g
(e) [2] Aqueous ammonia is added to aqueous zinc chloride.

Describe the observations when a few drops of aqueous ammonia are added and when excess aqueous ammonia is added.

a few drops of aqueous ammonia

excess aqueous ammonia
-- mark scheme --
(a) [1] 38 (s)
(b) [2] steeper initial gradient starting at 0-0 point (1) | line levels off at 35 cm3 (1)
(c) [2] (rate) decreases / slower (1) | (rate) increases / faster (1)
(d) [1] 0.26 (g)
(e) [2] white precipitate (1) | soluble (in excess) / precipitate dissolves (1)
```
**Variant 1: OK** (solver: agree, blind score 7/8)
**Rewritten**
```
A student investigated the reaction of small pieces of zinc with dilute hydrochloric acid. The hydrochloric acid was in excess.

Zn + 2HCl → ZnCl_{2} + H_{2}

The rate of reaction is found by measuring the increase in volume of hydrogen gas with time. The results are shown on the graph in Fig. 1.
[figure] graph, x: time / s (0 to 140), y: volume of hydrogen gas / cm^{3} (0 to 60), crosses at (0, 0); (10, 14); (20, 23); (30, 30); (40, 35); (50, 38); (60, 40); (80,
[figure] blank graph grid for the student to plot on
(a) [1] Use Fig. 1 to deduce the time taken from the beginning of the experiment to collect 23 cm^{3} of hydrogen gas.
(b) [2] The experiment was repeated using dilute hydrochloric acid of a higher concentration. All other conditions stayed the same.

Draw a line on the grid in Fig. 2 to show how the volume of hydrogen gas changes with time.
(c) [2] Describe the effect each of the following has on the rate of reaction of zinc with dilute hydrochloric acid. All other conditions stay the same.

The reaction is carried out at a lower temperature.

The reaction is carried out using zinc powder instead of small pieces of zinc.
(d) [1] When 0.036 g of zinc is used, 13 cm^{3} of hydrogen gas is formed.

Calculate the mass of zinc needed to produce 124 cm^{3} of hydrogen gas.
(e) [2] Aqueous ammonia is added to aqueous zinc chloride.

Describe the observations when a few drops of aqueous ammonia are added and when excess aqueous ammonia is added.

a few drops of aqueous ammonia

excess aqueous ammonia
-- mark scheme --
(a) [1] 20 (s)
(b) [2] steeper initial gradient starting at the 0,0 point (than the original curve) | line levels off at 40 cm^{3} (the same final volume as the original)
(c) [2] lower temperature: (rate) decreases / slower | zinc powder: (rate) increases / faster
(d) [1] 0.34 (g) (accept 0.343)
(e) [2] a few drops: white precipitate | excess: soluble in excess / precipitate dissolves (colourless solution)
```
changed: volume collected in (a) 30 cm^{3} -> 23 cm^{3}; mass of zinc in (d) 0.065 g -> 0.036 g; volume of hydrogen in (d) 24 cm^{3} -> 13 cm^{3} (consistent with 0.036 g Zn); target volume in (d) 96 cm^{3} -> 124 cm^{3}; graph data changed; final volume 35 cm^{3} -> 40 cm^{3}; answer to (a) 38 s -> 20 s; answer to (d) 0.26 g -> 0.34 g
notes: check: The (d) ratio is 124/13, not a whole-number multiple like the original's 96/24 = 4, so the arithmetic is slightly harder. The graph is given as plotted points, which is a minor presentation change.; check: the mark scheme was corrected after review ((d) 0.036 × 124/13 = 0.3434, so 0.34 is right. The point (20, 23) gives 20 s for (a), which is right. No error found.)
**Variant 2: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
A student investigated the reaction of small pieces of zinc with dilute hydrochloric acid. The hydrochloric acid was in excess.

Zn + 2HCl → ZnCl_{2} + H_{2}

The rate of reaction is found by measuring the increase in volume of hydrogen gas with time. The results are shown on the graph in Fig. 1.
[figure] graph, x: time / s (0 to 140), y: volume of hydrogen gas / cm^{3} (0 to 60), crosses at (0, 0); (10, 9); (20, 15); (30, 20); (40, 24); (60, 29); (80, 31); (100,
[figure] blank graph grid for the student to plot on
(a) [1] Use Fig. 1 to deduce the time taken from the beginning of the experiment to collect 20 cm^{3} of hydrogen gas.
(b) [2] The experiment was repeated using dilute hydrochloric acid of a higher concentration. All other conditions stayed the same.

Draw a line on the grid in Fig. 2 to show how the volume of hydrogen gas changes with time.
(c) [2] Describe the effect each of the following has on the rate of reaction of zinc with dilute hydrochloric acid. All other conditions stay the same.

The reaction is carried out at a lower temperature.

The reaction is carried out using zinc powder instead of small pieces of zinc.
(d) [1] When 0.046 g of zinc is used, 17 cm^{3} of hydrogen gas is formed.

Calculate the mass of zinc needed to produce 60 cm^{3} of hydrogen gas.
(e) [2] Aqueous ammonia is added to aqueous zinc chloride.

Describe the observations when a few drops of aqueous ammonia are added and when excess aqueous ammonia is added.

a few drops of aqueous ammonia

excess aqueous ammonia
-- mark scheme --
(a) [1] 30 (s)
(b) [2] steeper initial gradient starting at the 0,0 point (than the original curve) | line levels off at 32 cm^{3} (the same final volume as the original)
(c) [2] lower temperature: (rate) decreases / slower | zinc powder: (rate) increases / faster
(d) [1] 0.16 (g) (accept 0.162)
(e) [2] a few drops: white precipitate | excess: soluble in excess / precipitate dissolves (colourless solution)
```
changed: volume collected in (a) 30 cm^{3} -> 20 cm^{3}; mass of zinc in (d) 0.065 g -> 0.046 g; volume of hydrogen in (d) 24 cm^{3} -> 17 cm^{3} (consistent with 0.046 g Zn); target volume in (d) 96 cm^{3} -> 60 cm^{3}; graph data changed; final volume 35 cm^{3} -> 32 cm^{3}; answer to (a) 38 s -> 30 s; answer to (d) 0.26 g -> 0.16 g
notes: check: The (d) ratio is 60/17, not a whole-number multiple like the original's 4, so the arithmetic is slightly harder. The graph is given as plotted points.; check: the mark scheme was corrected after review ((d) 0.046 × 60/17 = 0.1624, so 0.16 is right. No error found.)

### numbers p4-103 (applicable: True, control right: True, 6 calls, $0.393)
**Original**
```
This question is about metals.
(a) [3] State three general physical properties common to most metals.
(b) [0] Metals are often used in the form of alloys.
(b)(i) [1] State the meaning of the term alloy.
(b)(ii) [1] Explain in terms of their properties why alloys are used instead of pure metals.
(b)(iii) [1] Stainless steel is an alloy.

Give one use of stainless steel.
(c) [2] Place these metals in order of their reactivity with oxygen.

copper
magnesium
potassium
zinc

Put the least reactive metal first.

least reactive -> most reactive (four empty boxes to fill in)
(d) [1] When 4.8 g of magnesium reacts with excess oxygen, 8.0 g of magnesium oxide is formed.

Calculate the minimum mass of magnesium needed to produce 24.0 g of magnesium oxide.

minimum mass = ............ g
-- mark scheme --
(a) [3] 1 mark each for any three of: | conduct electricity / conduct heat | malleable | ductile | shiny / lustrous | sonorous / rings when hit
(b)(i) [1] mixture of metal with another element
(b)(ii) [1] (alloy is) hard(er) / (more) resistant to corrosion / strong(er)
(b)(iii) [1] cutlery / chemical plant / surgical equipment
(c) [2] copper, zinc, magnesium, potassium (2) | if 2 marks not scored: 1 mark for one consecutive pair reversed
(d) [1] 14.4 (g)
```
**Variant 1: OK** (solver: concern, blind score 9/9)
**Rewritten**
```
This question is about metals.
(a) [3] State three general physical properties common to most metals.
(b) [0] Metals are often used in the form of alloys.
(b)(i) [1] State the meaning of the term alloy.
(b)(ii) [1] Explain in terms of their properties why alloys are used instead of pure metals.
(b)(iii) [1] Stainless steel is an alloy.

Give one use of stainless steel.
(c) [2] Place these metals in order of their reactivity with oxygen.

copper
magnesium
potassium
zinc

Put the least reactive metal first.

least reactive [   ] [   ] [   ] [   ] most reactive
(d) [1] When 7.5 g of magnesium reacts with excess oxygen, 11.0 g of magnesium oxide is formed.

Calculate the minimum mass of magnesium needed to produce 24.0 g of magnesium oxide.
-- mark scheme --
(a) [3] B1 conduct electricity (accept good electrical conductor) | B1 conduct heat (accept good thermal conductor) / malleable / ductile | B1 any other from: shiny / lustrous / sonorous / rings when hit / malleable / ductile (three different properties required in total)
(b) [0] 
(b)(i) [1] B1 mixture of a metal with another element (accept mixture of metals)
(b)(ii) [1] B1 (alloy is) harder / stronger / more resistant to corrosion than the pure metal
(b)(iii) [1] B1 cutlery / chemical plant / surgical equipment (accept sinks, cooking utensils)
(c) [2] B1 copper, zinc, magnesium, potassium in this order (2 marks) | B1 if 2 marks not scored: 1 mark for one consecutive pair reversed
(d) [1] A1 16.4 (g) (24.0 x 7.5 / 11.0 = 16.36)
```
changed: mass of magnesium 4.8 g -> 7.5 g; mass of magnesium oxide 8.0 g -> 11.0 g; answer 14.4 g -> 16.4 g
notes: check: the solver raised a concern: The data in (d) are inconsistent with real atomic masses: 7.5 g Mg should give about 12.4 g MgO, not 11.0 g (with Ar values, 24.0 g MgO needs 14.4 g Mg), so the answer depends on which method is used.; check: judged harder than the original (The original uses 4.8 g and 8.0 g, giving a clean ratio of 0.6. This variant uses 7.5 g and 11.0 g, so the answer is 16.36 and must be...)
**Variant 2: OK** (solver: concern, blind score 9/9)
**Rewritten**
```
This question is about metals.
(a) [3] State three general physical properties common to most metals.
(b) [0] Metals are often used in the form of alloys.
(b)(i) [1] State the meaning of the term alloy.
(b)(ii) [1] Explain in terms of their properties why alloys are used instead of pure metals.
(b)(iii) [1] Stainless steel is an alloy.

Give one use of stainless steel.
(c) [2] Place these metals in order of their reactivity with oxygen.

copper
magnesium
potassium
zinc

Put the least reactive metal first.

least reactive [   ] [   ] [   ] [   ] most reactive
(d) [1] When 2.5 g of magnesium reacts with excess oxygen, 12.0 g of magnesium oxide is formed.

Calculate the minimum mass of magnesium needed to produce 24.0 g of magnesium oxide.
-- mark scheme --
(a) [3] B1 conduct electricity (accept good electrical conductor) | B1 conduct heat (accept good thermal conductor) / malleable / ductile | B1 any other from: shiny / lustrous / sonorous / rings when hit / malleable / ductile (three different properties required in total)
(b) [0] 
(b)(i) [1] B1 mixture of a metal with another element (accept mixture of metals)
(b)(ii) [1] B1 (alloy is) harder / stronger / more resistant to corrosion than the pure metal
(b)(iii) [1] B1 cutlery / chemical plant / surgical equipment (accept sinks, cooking utensils)
(c) [2] B1 copper, zinc, magnesium, potassium in this order (2 marks) | B1 if 2 marks not scored: 1 mark for one consecutive pair reversed
(d) [1] A1 5.0 (g) (24.0 x 2.5 / 12.0 = 5.0)
```
changed: mass of magnesium 4.8 g -> 2.5 g; mass of magnesium oxide 8.0 g -> 12.0 g; answer 14.4 g -> 5.0 g
notes: check: the solver raised a concern: In (d) the data are unrealistic: 2.5 g of magnesium would form only about 4.2 g of magnesium oxide (Mg 24, O 16), not 12.0 g, so the real mass needed for 24.0 g MgO would be about 14.4 g, not 5.0 g.; check: Same single-step proportion calculation with a clean answer. The data are chemically unrealistic, though: 2.5 g of Mg would give about 4.1 g of MgO, not 12.0 g.

### numbers p4-130 (applicable: True, control right: True, 6 calls, $0.408)
**Original**
```
A student investigates the reaction of small pieces of calcium carbonate with dilute hydrochloric acid. The hydrochloric acid is in excess.

CaCO3 + 2HCl → CaCl2 + CO2 + H2O

The rate of reaction is found by measuring the volume of carbon dioxide gas produced as time increases.

The results are shown on the graph.
[figure] Line graph on a grid. x-axis: time / s, from 0 to 70, labelled every 10. y-axis: volume of carbon dioxide / cm3, from 0 to 60, labelled every 10. A smooth curve
(a) [1] Deduce the volume of carbon dioxide gas at 35 s.
(b) [2] The experiment is repeated at a higher temperature.

All other conditions stay the same.

Draw a line on the grid to show how the volume of carbon dioxide gas produced changes as time increases.
(c) [2] Describe the effect each of the following has on the rate of reaction of calcium carbonate with dilute hydrochloric acid.

All other conditions stay the same.

The reaction is carried out using a higher concentration of hydrochloric acid.

The reaction is carried out using powdered calcium carbonate.
(d) [1] When 0.11 g of calcium carbonate is used, 25 cm3 of carbon dioxide gas is produced.

Calculate the mass of calcium carbonate needed to produce 100 cm3 of carbon dioxide gas.
(e) [1] State one use of calcium carbonate.
-- mark scheme --
(a) [1] 44 (cm3)
(b) [2] initial gradient steeper starting at 0-0 point (1) | line ends at same final volume (1)
(c) [2] concentration: rate increases / reaction faster / rate higher / reaction speeds up (1) | smaller pieces: rate increases / reaction faster / rate higher / reaction speeds up (1)
(d) [1] 0.44 (g)
(e) [1] making iron / making cement
```
**Variant 1: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
A student investigates the reaction of small pieces of calcium carbonate with dilute hydrochloric acid. The hydrochloric acid is in excess.

CaCO_{3} + 2HCl → CaCl_{2} + CO_{2} + H_{2}O

The rate of reaction is found by measuring the volume of carbon dioxide gas produced as time increases.

The results are shown in Fig. 1.
[figure] graph, x: time / s (0 to 70), y: volume of carbon dioxide / cm^{3} (0 to 60), crosses at (0, 0); (10, 18); (20, 27); (28, 32); (40, 36); (50, 37.5); (60, 38); (
[figure] blank graph grid for the student to plot on
(a) [1] Deduce the volume of carbon dioxide gas at 28 s, using Fig. 1.
(b) [2] The experiment is repeated at a higher temperature.

All other conditions stay the same.

On the grid in Fig. 2, draw a line to show how the volume of carbon dioxide gas produced changes as time increases. The final volume of gas in Fig. 1 is 38 cm^{3}.
(c) [2] Describe the effect each of the following has on the rate of reaction of calcium carbonate with dilute hydrochloric acid.

All other conditions stay the same.

The reaction is carried out using a higher concentration of hydrochloric acid.

The reaction is carried out using powdered calcium carbonate.
(d) [1] When 0.06 g of calcium carbonate is used, 37 cm^{3} of carbon dioxide gas is produced.

Calculate the mass of calcium carbonate needed to produce 127 cm^{3} of carbon dioxide gas.
(e) [1] State one use of calcium carbonate.
-- mark scheme --
(a) [1] B1: 32 (cm^{3}) (accept 31 to 33)
(b) [2] B1: initial gradient steeper, starting at the 0,0 point | B1: line levels off at the same final volume (38 cm^{3})
(c) [2] B1: higher concentration: rate increases / reaction faster / rate higher / reaction speeds up | B1: powdered calcium carbonate: rate increases / reaction faster / rate higher / reaction speeds up
(d) [1] A1: 0.21 (g) (0.206 unrounded)
(e) [1] B1: making iron / making cement
```
changed: time for reading 35 s -> 28 s; curve plateau about 48 cm^{3} -> 38 cm^{3}; reading 44 -> 32 cm^{3}; mass of calcium carbonate 0.11 g -> 0.06 g; gas volume 25 cm^{3} -> 37 cm^{3}; target gas volume 100 cm^{3} -> 127 cm^{3}; answer 0.44 g -> 0.21 g
notes: check: Part (a) is read at 28 s, a point plotted as a cross, so it is easy to read. Part (b) now states the final volume (38 cm3), which slightly helps students. The graph is plotted points with a curve...
**Variant 2: OK** (solver: concern, blind score 7/7)
**Rewritten**
```
A student investigates the reaction of small pieces of calcium carbonate with dilute hydrochloric acid. The hydrochloric acid is in excess.

CaCO_{3} + 2HCl → CaCl_{2} + CO_{2} + H_{2}O

The rate of reaction is found by measuring the volume of carbon dioxide gas produced as time increases.

The results are shown in Fig. 1.
[figure] graph, x: time / s (0 to 70), y: volume of carbon dioxide / cm^{3} (0 to 60), crosses at (0, 0); (10, 26); (20, 40); (30, 47); (40, 50); (50, 51.5); (55, 52); (
[figure] blank graph grid for the student to plot on
(a) [1] Deduce the volume of carbon dioxide gas at 55 s, using Fig. 1.
(b) [2] The experiment is repeated at a higher temperature.

All other conditions stay the same.

On the grid in Fig. 2, draw a line to show how the volume of carbon dioxide gas produced changes as time increases. The final volume of gas in Fig. 1 is 52 cm^{3}.
(c) [2] Describe the effect each of the following has on the rate of reaction of calcium carbonate with dilute hydrochloric acid.

All other conditions stay the same.

The reaction is carried out using a higher concentration of hydrochloric acid.

The reaction is carried out using powdered calcium carbonate.
(d) [1] When 0.07 g of calcium carbonate is used, 14 cm^{3} of carbon dioxide gas is produced.

Calculate the mass of calcium carbonate needed to produce 146 cm^{3} of carbon dioxide gas.
(e) [1] State one use of calcium carbonate.
-- mark scheme --
(a) [1] B1: 52 (cm^{3}) (accept 51.5 to 52.5)
(b) [2] B1: initial gradient steeper, starting at the 0,0 point | B1: line levels off at the same final volume (52 cm^{3})
(c) [2] B1: higher concentration: rate increases / reaction faster / rate higher / reaction speeds up | B1: powdered calcium carbonate: rate increases / reaction faster / rate higher / reaction speeds up
(d) [1] A1: 0.73 (g)
(e) [1] B1: making iron / making cement
```
changed: time for reading 35 s -> 55 s; curve plateau about 48 cm^{3} -> 52 cm^{3}; reading 44 -> 52 cm^{3}; mass of calcium carbonate 0.11 g -> 0.07 g; gas volume 25 cm^{3} -> 14 cm^{3}; target gas volume 100 cm^{3} -> 146 cm^{3}; answer 0.44 g -> 0.73 g
notes: check: the solver raised a concern: In (d) the data is slightly inconsistent with the real molar volume: 0.07 g CaCO3 would give about 16.8 cm^3 CO2 at r.t.p., not 14 cm^3, but the question's given proportional data was used.; check: Part (a) is read at 55 s, where the curve has already levelled at 52 cm3, so it is a plateau reading. It is slightly easier than the original reading from the steep part of the curve. Part (b) now...

### numbers p4-147 (applicable: True, control right: True, 12 calls, $0.938)
**Original**
```
Calcium hydroxide, Ca(OH)2, is slightly soluble in water.
(a) [0] Calcium hydroxide can be made by the reaction of calcium with water.
(a)(i) [2] Write the chemical equation for this reaction.
(a)(ii) [1] Name another substance that reacts with water to form calcium hydroxide.
(b) [0] When calcium hydroxide dissolves in water, it dissociates into ions and forms a weakly alkaline solution.
(b)(i) [1] Suggest the pH of aqueous calcium hydroxide.
(b)(ii) [1] Give the formula of the ion responsible for making the solution alkaline.
(c) [0] Limewater is a saturated solution of calcium hydroxide, Ca(OH)2(aq).
(c)(i) [1] Name the gas limewater is used to test for.
(c)(ii) [2] Suggest what is meant by the term saturated solution.
(c)(iii) [2] Describe how you would make a sample of limewater starting with solid calcium hydroxide.
(c)(iv) [3] Describe how you would test for the presence of calcium ions in a sample of limewater.
test
observations
(d) [0] A 25.0 cm3 sample of limewater is placed in a conical flask. The concentration of Ca(OH)2 in the limewater is determined by titration with dilute hydrochloric acid, HCl.
(d)(i) [1] Name the item of apparatus used to measure the volume of acid in this titration.
(d)(ii) [1] State the type of reaction which takes place.
(d)(iii) [1] As well as limewater and dilute hydrochloric acid, state what other type of substance must be added to the conical flask.
(d)(iv) [5] The equation for the reaction is shown.
Ca(OH)2 + 2HCl → CaCl2 + 2H2O
20.0 cm3 of 0.0500 mol/dm3 HCl reacts with the 25.0 cm3 of Ca(OH)2.
Determine the concentration of Ca(OH)2 in g/dm3. Use the following steps.
Calculate the number of moles in 20.0 cm3 of 0.0500 mol/dm3 HCl. ... mol
Determine the number of moles of Ca(OH)2 in 25.0 cm3 of the limewater. ... mol
Calculate the concentration of Ca(OH)2 in mol/dm3. ... mol/dm3
Determine the concentration of Ca(OH)2 in g/dm3. ... g/dm3
-- mark scheme --
(a)(i) [2] Ca + 2H2O → Ca(OH)2 + H2 | M1 H2 as product | M2 Fully correct equation
(a)(ii) [1] calcium oxide
(b)(i) [1] 7 < pH ≤ 12
(b)(ii) [1] OH-
(c)(i) [1] carbon dioxide
(c)(ii) [2] (a solution that) can dissolve no more solute | at a given temperature
(c)(iii) [2] add excess (solid) calcium hydroxide (to water) | filter
(c)(iv) [3] (aqueous) sodium hydroxide | white ppt | insoluble / remains in excess
(d)(i) [1] burette
(d)(ii) [1] neutralisation
(d)(iii) [1] indicator
(d)(iv) [5] M1 Mol HCl = 0.0500 × 20.0 / 1000 = 0.001(00) | M2 Mol Ca(OH)2 = M1 / 2 = 0.00100 / 2 = 0.0005(00) | M3 M2 × 1000 / 25 = 0.0005(00) × 40 = 0.02(00) | M4 Mr Ca(OH)2 = 74 | M5 M4 × M3 = 74 × 0.02 = 1.48 (g/dm3)
```
**Variant 1: OK** (solver: agree, blind score 21/21)
**Rewritten**
```
Calcium hydroxide, Ca(OH)_{2}, is slightly soluble in water.
(a) [0] Calcium hydroxide can be made by the reaction of calcium with water.
(a)(i) [2] Write the chemical equation for this reaction.
(a)(ii) [1] Name another substance that reacts with water to form calcium hydroxide.
(b) [0] When calcium hydroxide dissolves in water, it dissociates into ions and forms a weakly alkaline solution.
(b)(i) [1] Suggest the pH of aqueous calcium hydroxide.
(b)(ii) [1] Give the formula of the ion responsible for making the solution alkaline.
(c) [0] Limewater is a saturated solution of calcium hydroxide, Ca(OH)_{2}(aq).
(c)(i) [1] Name the gas limewater is used to test for.
(c)(ii) [2] Suggest what is meant by the term saturated solution.
(c)(iii) [2] Describe how you would make a sample of limewater starting with solid calcium hydroxide.
(c)(iv) [3] Describe how you would test for the presence of calcium ions in a sample of limewater.
test
observations
(d) [0] A 30.0 cm^{3} sample of limewater is placed in a conical flask. The concentration of Ca(OH)_{2} in the limewater is determined by titration with dilute hydrochloric acid, HCl.
(d)(i) [1] Name the item of apparatus used to measure the volume of acid in this titration.
(d)(ii) [1] State the type of reaction which takes place.
(d)(iii) [1] As well as limewater and dilute hydrochloric acid, state what other type of substance must be added to the conical flask.
(d)(iv) [5] The equation for the reaction is shown.
Ca(OH)_{2} + 2HCl → CaCl_{2} + 2H_{2}O
9.00 cm^{3} of 0.0700 mol/dm^{3} HCl reacts with the 30.0 cm^{3} of Ca(OH)_{2}.
Determine the concentration of Ca(OH)_{2} in g/dm^{3}. Use the following steps.
Calculate the number of moles in 9.00 cm^{3} of 0.0700 mol/dm^{3} HCl. ........ mol
Determine the number of moles of Ca(OH)_{2} in 30.0 cm^{3} of the limewater. ........ mol
Calculate the concentration of Ca(OH)_{2} in mol/dm^{3}. ........ mol/dm^{3}
Determine the concentration of Ca(OH)_{2} in g/dm^{3}.
-- mark scheme --
(a) [0] 
(a)(i) [2] M1 H_{2} as product | M2 fully correct equation: Ca + 2H_{2}O → Ca(OH)_{2} + H_{2}
(a)(ii) [1] calcium oxide
(b) [0] 
(b)(i) [1] any pH value 7 < pH ≤ 12
(b)(ii) [1] OH^{-}
(c) [0] 
(c)(i) [1] carbon dioxide
(c)(ii) [2] a solution that can dissolve no more solute | at a given temperature
(c)(iii) [2] add excess (solid) calcium hydroxide to water (and stir) | filter (to remove the undissolved solid)
(c)(iv) [3] test: add (aqueous) sodium hydroxide | observation: white precipitate | observation: precipitate is insoluble / remains in excess sodium hydroxide
(d) [0] 
(d)(i) [1] burette
(d)(ii) [1] neutralisation
(d)(iii) [1] indicator
(d)(iv) [5] M1 mol HCl = 0.0700 × 9.00 / 1000 = 0.000630 (6.3 × 10^{-4}) | M2 mol Ca(OH)_{2} = M1 / 2 = 0.000315 (3.15 × 10^{-4}) | M3 concentration = M2 × 1000 / 30.0 = 0.0105 mol/dm^{3} | M4 M_{r} Ca(OH)_{2} = 74 | M5 M4 × M3 = 74 × 0.0105 = 0.777 g/dm^{3} (accept 0.78; ecf)
```
changed: volume of limewater 25.0 cm^{3} -> 30.0 cm^{3}; volume of HCl 20.0 cm^{3} -> 9.00 cm^{3}; concentration of HCl 0.0500 mol/dm^{3} -> 0.0700 mol/dm^{3}; all answers recalculated: final answer 1.48 g/dm^{3} -> 0.777 g/dm^{3}
**Variant 2: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: agree, blind score 21/21)
**Rewritten**
```
Calcium hydroxide, Ca(OH)_{2}, is slightly soluble in water.
(a) [0] Calcium hydroxide can be made by the reaction of calcium with water.
(a)(i) [2] Write the chemical equation for this reaction.
(a)(ii) [1] Name another substance that reacts with water to form calcium hydroxide.
(b) [0] When calcium hydroxide dissolves in water, it dissociates into ions and forms a weakly alkaline solution.
(b)(i) [1] Suggest the pH of aqueous calcium hydroxide.
(b)(ii) [1] Give the formula of the ion responsible for making the solution alkaline.
(c) [0] Limewater is a saturated solution of calcium hydroxide, Ca(OH)_{2}(aq).
(c)(i) [1] Name the gas limewater is used to test for.
(c)(ii) [2] Suggest what is meant by the term saturated solution.
(c)(iii) [2] Describe how you would make a sample of limewater starting with solid calcium hydroxide.
(c)(iv) [3] Describe how you would test for the presence of calcium ions in a sample of limewater.
test
observations
(d) [0] A 39.0 cm^{3} sample of limewater is placed in a conical flask. The concentration of Ca(OH)_{2} in the limewater is determined by titration with dilute hydrochloric acid, HCl.
(d)(i) [1] Name the item of apparatus used to measure the volume of acid in this titration.
(d)(ii) [1] State the type of reaction which takes place.
(d)(iii) [1] As well as limewater and dilute hydrochloric acid, state what other type of substance must be added to the conical flask.
(d)(iv) [5] The equation for the reaction is shown.
Ca(OH)_{2} + 2HCl → CaCl_{2} + 2H_{2}O
14.0 cm^{3} of 0.0700 mol/dm^{3} HCl reacts with the 39.0 cm^{3} of Ca(OH)_{2}.
Determine the concentration of Ca(OH)_{2} in g/dm^{3}. Use the following steps.
Calculate the number of moles in 14.0 cm^{3} of 0.0700 mol/dm^{3} HCl. ........ mol
Determine the number of moles of Ca(OH)_{2} in 39.0 cm^{3} of the limewater. ........ mol
Calculate the concentration of Ca(OH)_{2} in mol/dm^{3}. ........ mol/dm^{3}
Determine the concentration of Ca(OH)_{2} in g/dm^{3}.
-- mark scheme --
(a) [0] 
(a)(i) [2] M1 H_{2} as product | M2 fully correct equation: Ca + 2H_{2}O → Ca(OH)_{2} + H_{2}
(a)(ii) [1] calcium oxide
(b) [0] 
(b)(i) [1] any pH value 7 < pH ≤ 12
(b)(ii) [1] OH^{-}
(c) [0] 
(c)(i) [1] carbon dioxide
(c)(ii) [2] a solution that can dissolve no more solute | at a given temperature
(c)(iii) [2] add excess (solid) calcium hydroxide to water (and stir) | filter (to remove the undissolved solid)
(c)(iv) [3] test: add (aqueous) sodium hydroxide | observation: white precipitate | observation: precipitate is insoluble / remains in excess sodium hydroxide
(d) [0] 
(d)(i) [1] burette
(d)(ii) [1] neutralisation
(d)(iii) [1] indicator
(d)(iv) [5] M1 mol HCl = 0.0700 × 14.0 / 1000 = 0.000980 (9.8 × 10^-4) mol | M2 mol Ca(OH)2 = M1 / 2 = 0.000490 (4.9 × 10^-4) mol (ecf from M1) | M3 concentration = M2 × 1000 / 39.0 = 0.01256 mol/dm3 (accept 0.0126; ecf from M2) | M4 Mr Ca(OH)2 = 74 | M5 concentration = M4 × M3 = 74 × 0.01256 = 0.929 g/dm3 (accept 0.93; accept 0.930 if the unrounded value 0.012564 is used; ecf from M3 and M4)
```
changed: volume of limewater 25.0 cm^{3} -> 39.0 cm^{3}; volume of HCl 20.0 cm^{3} -> 14.0 cm^{3}; concentration of HCl 0.0500 mol/dm^{3} -> 0.0700 mol/dm^{3}; all answers recalculated: final answer 1.48 g/dm^{3} -> 0.930 g/dm^{3}
notes: check: judged harder than the original (The 39.0 cm3 sample gives a non-terminating concentration (0.01256 mol/dm3) that needs rounding, which is slightly harder than the...); check: the mark scheme was corrected after review (M5 says 74 × 0.01256 = 0.930 g/dm3. It should be 0.929 (0.92944). The accepted 0.93 is fine, but 0.930 is not the exact...)
**Variant 3: OK** (solver: agree, blind score 21/21)
**Rewritten**
```
Calcium hydroxide, Ca(OH)_{2}, is slightly soluble in water.
(a) [0] Calcium hydroxide can be made by the reaction of calcium with water.
(a)(i) [2] Write the chemical equation for this reaction.
(a)(ii) [1] Name another substance that reacts with water to form calcium hydroxide.
(b) [0] When calcium hydroxide dissolves in water, it dissociates into ions and forms a weakly alkaline solution.
(b)(i) [1] Suggest the pH of aqueous calcium hydroxide.
(b)(ii) [1] Give the formula of the ion responsible for making the solution alkaline.
(c) [0] Limewater is a saturated solution of calcium hydroxide, Ca(OH)_{2}(aq).
(c)(i) [1] Name the gas limewater is used to test for.
(c)(ii) [2] Suggest what is meant by the term saturated solution.
(c)(iii) [2] Describe how you would make a sample of limewater starting with solid calcium hydroxide.
(c)(iv) [3] Describe how you would test for the presence of calcium ions in a sample of limewater. Give the test and the observations.
(d) [0] A 30.0 cm^{3} sample of limewater is placed in a conical flask. The concentration of Ca(OH)_{2} in the limewater is determined by titration with dilute hydrochloric acid, HCl.
(d)(i) [1] Name the item of apparatus used to measure the volume of acid in this titration.
(d)(ii) [1] State the type of reaction which takes place.
(d)(iii) [1] As well as limewater and dilute hydrochloric acid, state what other type of substance must be added to the conical flask.
(d)(iv) [5] The equation for the reaction is shown.
Ca(OH)_{2} + 2HCl → CaCl_{2} + 2H_{2}O
16.0 cm^{3} of 0.0300 mol/dm^{3} HCl reacts with the 30.0 cm^{3} of Ca(OH)_{2}.
Determine the concentration of Ca(OH)_{2} in g/dm^{3}. Use the following steps.
Calculate the number of moles in 16.0 cm^{3} of 0.0300 mol/dm^{3} HCl.
Determine the number of moles of Ca(OH)_{2} in 30.0 cm^{3} of the limewater.
Calculate the concentration of Ca(OH)_{2} in mol/dm^{3}.
Determine the concentration of Ca(OH)_{2} in g/dm^{3}.
-- mark scheme --
(a) [0] 
(a)(i) [2] M1 H_{2} as product | M2 fully correct equation: Ca + 2H_{2}O → Ca(OH)_{2} + H_{2}
(a)(ii) [1] calcium oxide
(b) [0] 
(b)(i) [1] any value 7 < pH ≤ 12 (accept 8 to 12)
(b)(ii) [1] OH^{-}
(c) [0] 
(c)(i) [1] carbon dioxide
(c)(ii) [2] (a solution that) can dissolve no more solute | at a given temperature
(c)(iii) [2] add excess (solid) calcium hydroxide to water (and stir/shake) | filter (to remove the undissolved solid)
(c)(iv) [3] test: add (aqueous) sodium hydroxide | observation: white precipitate / insoluble | precipitate remains in excess (sodium hydroxide)
(d) [0] 
(d)(i) [1] burette
(d)(ii) [1] neutralisation
(d)(iii) [1] indicator
(d)(iv) [5] M1 mol HCl = 0.0300 × 16.0 / 1000 = 0.000480 | M2 mol Ca(OH)_{2} = M1 / 2 = 0.000240 | M3 concentration = M2 × 1000 / 30.0 = 0.00800 mol/dm^{3} | M4 M_{r} Ca(OH)_{2} = 74 | M5 M4 × M3 = 74 × 0.00800 = 0.592 g/dm^{3} (ecf)
```
changed: volume of limewater 25.0 cm^{3} -> 30.0 cm^{3}; volume of HCl 20.0 cm^{3} -> 16.0 cm^{3}; concentration of HCl 0.0500 -> 0.0300 mol/dm^{3}; own values chosen instead of the suggested ones, which would give a concentration above the solubility of Ca(OH)_{2}; answers: 0.000480 mol, 0.000240 mol, 0.00800 mol/dm^{3}, 0.592 g/dm^{3}
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree, blind score 21/21)
**Rewritten**
```
Calcium hydroxide, Ca(OH)_{2}, is slightly soluble in water.
(a) [0] Calcium hydroxide can be made by the reaction of calcium with water.
(a)(i) [2] Write the chemical equation for this reaction.
(a)(ii) [1] Name another substance that reacts with water to form calcium hydroxide.
(b) [0] When calcium hydroxide dissolves in water, it dissociates into ions and forms a weakly alkaline solution.
(b)(i) [1] Suggest the pH of aqueous calcium hydroxide.
(b)(ii) [1] Give the formula of the ion responsible for making the solution alkaline.
(c) [0] Limewater is a saturated solution of calcium hydroxide, Ca(OH)_{2}(aq).
(c)(i) [1] Name the gas limewater is used to test for.
(c)(ii) [2] Suggest what is meant by the term saturated solution.
(c)(iii) [2] Describe how you would make a sample of limewater starting with solid calcium hydroxide.
(c)(iv) [3] Describe how you would test for the presence of calcium ions in a sample of limewater. Give the test and the observations.
(d) [0] A 35.0 cm^{3} sample of limewater is placed in a conical flask. The concentration of Ca(OH)_{2} in the limewater is determined by titration with dilute hydrochloric acid, HCl.
(d)(i) [1] Name the item of apparatus used to measure the volume of acid in this titration.
(d)(ii) [1] State the type of reaction which takes place.
(d)(iii) [1] As well as limewater and dilute hydrochloric acid, state what other type of substance must be added to the conical flask.
(d)(iv) [5] The equation for the reaction is shown.
Ca(OH)_{2} + 2HCl → CaCl_{2} + 2H_{2}O
12.0 cm^{3} of 0.0200 mol/dm^{3} HCl reacts with the 35.0 cm^{3} of Ca(OH)_{2}.
Determine the concentration of Ca(OH)_{2} in g/dm^{3}. Use the following steps.
Calculate the number of moles in 12.0 cm^{3} of 0.0200 mol/dm^{3} HCl.
Determine the number of moles of Ca(OH)_{2} in 35.0 cm^{3} of the limewater.
Calculate the concentration of Ca(OH)_{2} in mol/dm^{3}.
Determine the concentration of Ca(OH)_{2} in g/dm^{3}.
-- mark scheme --
(a) [0] 
(a)(i) [2] M1 H_{2} as product | M2 fully correct equation: Ca + 2H_{2}O → Ca(OH)_{2} + H_{2}
(a)(ii) [1] calcium oxide
(b) [0] 
(b)(i) [1] any value 7 < pH ≤ 12 (accept 8 to 12)
(b)(ii) [1] OH^{-}
(c) [0] 
(c)(i) [1] carbon dioxide
(c)(ii) [2] (a solution that) can dissolve no more solute | at a given temperature
(c)(iii) [2] add excess (solid) calcium hydroxide to water (and stir/shake) | filter (to remove the undissolved solid)
(c)(iv) [3] test: add (aqueous) sodium hydroxide | observation: white precipitate / insoluble | precipitate remains in excess (sodium hydroxide)
(d) [0] 
(d)(i) [1] burette
(d)(ii) [1] neutralisation
(d)(iii) [1] indicator
(d)(iv) [5] M1 mol HCl = 0.0200 × 12.0 / 1000 = 0.000240 | M2 mol Ca(OH)_{2} = M1 / 2 = 0.000120 | M3 concentration = M2 × 1000 / 35.0 = 0.00343 mol/dm^{3} | M4 M_{r} Ca(OH)_{2} = 74 | M5 M4 × M3 = 74 × 0.00343 = 0.254 g/dm^{3} (ecf; accept 0.25)
```
changed: volume of limewater 25.0 cm^{3} -> 35.0 cm^{3}; volume of HCl 20.0 cm^{3} -> 12.0 cm^{3}; concentration of HCl 0.0500 -> 0.0200 mol/dm^{3}; answers: 0.000240 mol, 0.000120 mol, 0.00343 mol/dm^{3}, 0.254 g/dm^{3}
notes: check: The final step involves a non-terminating value (0.120/35 = 0.003428...), so rounding may differ slightly from the original's clean numbers, but this is a minor difference.

### numbers p4-188 (applicable: True, control right: False, 6 calls, $0.318)
**Original**
```
Diamond and graphite are different solid forms of carbon. The carbon atoms in diamond and graphite are arranged in different ways.
(a) [1] State the number of covalent bonds each carbon atom has in diamond.
(b) [1] State the term used to describe the structure of diamond.
(c) [1] Name an oxide that has a similar structure to diamond.
(d) [2] Describe the arrangement of atoms in graphite.
(e) [1] Explain how graphite conducts electricity.
(f) [1] Buckminsterfullerene is a simple molecular form of carbon.

The relative molecular mass of Buckminsterfullerene is 720.

Determine the number of carbon atoms in one molecule of Buckminsterfullerene.
(g) [1] All forms of carbon burn to produce carbon dioxide.

Name the substance used to test for carbon dioxide.
-- mark scheme --
(a) [1] 4
(b) [1] giant covalent
(c) [1] silicon dioxide
(d) [2] M1 layers | M2 hexagon(al) (rings of carbon)
(e) [1] mobile electrons
(f) [1] 60
(g) [1] limewater
```
**Variant 1: OK** (solver: uncertain, blind score 0/8)
**Rewritten**
```
Diamond and graphite are different solid forms of carbon. The carbon atoms in diamond and graphite are arranged in different ways.
(a) [1] State the number of covalent bonds each carbon atom has in diamond.
(b) [1] State the term used to describe the structure of diamond.
(c) [1] Name an oxide that has a similar structure to diamond.
(d) [2] Describe the arrangement of atoms in graphite.
(e) [1] Explain how graphite conducts electricity.
(f) [1] Buckminsterfullerene is a simple molecular form of carbon.

The relative molecular mass of this form of carbon is 840.

Determine the number of carbon atoms in one molecule.
(g) [1] All forms of carbon burn to produce carbon dioxide.

Name the substance used to test for carbon dioxide.
-- mark scheme --
(a) [1] 4
(b) [1] giant covalent
(c) [1] silicon dioxide
(d) [2] M1 layers | M2 hexagon(al) (rings of carbon)
(e) [1] mobile electrons (accept delocalised electrons)
(f) [1] 70
(g) [1] limewater (accept calcium hydroxide solution)
```
changed: relative molecular mass 720 -> 840 (chosen as a multiple of 12 so the answer is a whole number; 844 would not give a whole number of carbon atoms); number of carbon atoms 60 -> 70; (a) answer 4 is a fixed chemical fact and cannot change
notes: check: the solver raised a concern: Buckminsterfullerene is normally C60 (Mr 720); the given Mr of 840 corresponds to C70, which is a different fullerene, so the data are inconsistent with the name.; check: the solver also lost marks on part (f) of the ORIGINAL, so this is not held against the variant: please check that part; check: Part (f) no longer names Buckminsterfullerene, and Mr 840 gives C70, which is a real fullerene. The sum is the same one-step division by 12.
**Variant 2: OK** (solver: uncertain, blind score 0/8)
**Rewritten**
```
Diamond and graphite are different solid forms of carbon. The carbon atoms in diamond and graphite are arranged in different ways.
(a) [1] State the number of covalent bonds each carbon atom has in diamond.
(b) [1] State the term used to describe the structure of diamond.
(c) [1] Name an oxide that has a similar structure to diamond.
(d) [2] Describe the arrangement of atoms in graphite.
(e) [1] Explain how graphite conducts electricity.
(f) [1] Buckminsterfullerene is a simple molecular form of carbon.

The relative molecular mass of this form of carbon is 600.

Determine the number of carbon atoms in one molecule.
(g) [1] All forms of carbon burn to produce carbon dioxide.

Name the substance used to test for carbon dioxide.
-- mark scheme --
(a) [1] 4
(b) [1] giant covalent
(c) [1] silicon dioxide
(d) [2] M1 layers | M2 hexagon(al) (rings of carbon)
(e) [1] mobile electrons (accept delocalised electrons)
(f) [1] 50
(g) [1] limewater (accept calcium hydroxide solution)
```
changed: relative molecular mass 720 -> 600 (chosen as a multiple of 12 so the answer is a whole number; 499 would not give a whole number of carbon atoms); number of carbon atoms 60 -> 50; (a) answer 4 is a fixed chemical fact and cannot change
notes: check: the solver raised a concern: The relative molecular mass of 600 is unrealistic for buckminsterfullerene (C60 has Mr 720), but the question's value gives 50 atoms.; check: the solver also lost marks on part (f) of the ORIGINAL, so this is not held against the variant: please check that part; check: Part (f) no longer names Buckminsterfullerene. Mr 600 gives C50, which is not a well-known stable fullerene, but the calculation is the same single division by 12.

### numbers p4-210 (applicable: True, control right: False, 8 calls, $0.663)
**Original**
```
The Haber process is used to manufacture ammonia.
change to typical conditions | effect on the rate of the forward reaction | effect on the concentration of NH3(g) at equilibrium
temperature increases | increases | 
pressure decreases |  | 
no catalyst | decreases | 
(a) [2] State the main source of each gas used in the Haber process.
nitrogen
hydrogen
(b) [0] The equation for the Haber process is shown.
N2(g) + 3H2(g) ⇌ 2NH3(g)   ΔH = –92 kJ/mol
The reaction is reversible. The forward reaction is exothermic.
(b)(i) [1] State what is meant by the symbol ΔH.
(b)(ii) [1] ΔH for the forward reaction is –92 kJ/mol.
State why this value shows that the forward reaction is exothermic.
(b)(iii) [3] State the typical conditions and name the catalyst used in the Haber process.
temperature ........ °C
pressure ........ kPa
catalyst ........
(b)(iv) [4] Complete Table 3.1 to show the effect, if any, when the typical conditions in the Haber process are changed. Use only the words increases, decreases or no change.
(b)(v) [3] Explain in terms of collision theory why increasing the temperature increases the rate of the reaction.
(c) [0] Ammonia reacts with an acid to form ammonium sulfate, (NH4)2SO4.
(c)(i) [1] State the formula of the acid used.
(c)(ii) [1] State one use of ammonium sulfate.
(c)(iii) [2] Calculate the percentage composition by mass of nitrogen in (NH4)2SO4.
percentage of nitrogen = ........ %
-- mark scheme --
(a) [2] nitrogen: air (1) | hydrogen: methane (1)
(b)(i) [1] enthalpy change
(b)(ii) [1] (the value of) ΔH is negative
(b)(iii) [3] M1 450 (1) | M2 20 000 (1) | M3 iron (1)
(b)(iv) [4] one mark for each of: row 1 effect on NH3 concentration: decreases; row 2 rate: decreases, NH3 concentration: decreases; row 3 NH3 concentration: no change
(b)(v) [3] M1 kinetic energy of particles increases (1) | M2 frequency of collisions between particles increases (1) | M3 higher percentage / proportion / fraction of collisions / particles have energy greater than / equal to activation energy (1) or more of the collisions / particles have energy greater than / equal to activation energy
(c)(i) [1] H2SO4
(c)(ii) [1] fertiliser
(c)(iii) [2] M1 Mr of (NH4)2SO4 = 132 (1) | M2 2 × 14 = 28 and %N = 100 × 28 / 132 = 21.2% (1)
```
**Variant 1: OK** (solver: uncertain, blind score 18/18)
**Rewritten**
```
The Haber process is used to manufacture ammonia.
change to typical conditions | effect on the rate of the forward reaction | effect on the concentration of NH_{3}(g) at equilibrium
temperature increases | increases | 
pressure decreases |  | 
no catalyst | decreases | 
(a) [2] State the main source of each gas used in the Haber process.
nitrogen
hydrogen
(b) [0] The equation for the Haber process is shown.
N_{2}(g) + 3H_{2}(g) ⇌ 2NH_{3}(g)   ΔH = –141 kJ/mol
The reaction is reversible. The forward reaction is exothermic.
(b)(i) [1] State what is meant by the symbol ΔH.
(b)(ii) [1] ΔH for the forward reaction is –141 kJ/mol.
State why this value shows that the forward reaction is exothermic.
(b)(iii) [3] State the typical conditions and name the catalyst used in the Haber process.
temperature ........ °C
pressure ........ kPa
catalyst ........
(b)(iv) [4] Complete Table 1 to show the effect, if any, when the typical conditions in the Haber process are changed. Use only the words increases, decreases or no change.
(b)(v) [3] Explain in terms of collision theory why increasing the temperature increases the rate of the reaction.
(c) [0] Ammonia reacts with an acid to form ammonium sulfate, (NH_{4})_{2}SO_{4}.
(c)(i) [1] State the formula of the acid used.
(c)(ii) [1] State one use of ammonium sulfate.
(c)(iii) [2] A bag of fertiliser contains 40.0 kg of pure (NH_{4})_{2}SO_{4}.
Calculate the mass of nitrogen in the bag.
-- mark scheme --
(a) [2] nitrogen: air | hydrogen: methane / natural gas
(b) [0] 
(b)(i) [1] enthalpy change
(b)(ii) [1] (the value of) ΔH is negative
(b)(iii) [3] M1 450 (accept 400–500) | M2 20 000 (accept 10 000–30 000) | M3 iron
(b)(iv) [4] row 1 effect on NH_{3} concentration: decreases | row 2 rate: decreases | row 2 NH_{3} concentration: decreases | row 3 NH_{3} concentration: no change
(b)(v) [3] M1 kinetic energy of particles increases | M2 frequency of collisions between particles increases | M3 higher percentage / proportion / fraction of collisions / particles have energy greater than / equal to activation energy OR more of the collisions / particles have energy greater than / equal to activation energy
(c) [0] 
(c)(i) [1] H_{2}SO_{4}
(c)(ii) [1] fertiliser
(c)(iii) [2] M1 M_{r} of (NH_{4})_{2}SO_{4} = 132 | M2 2 × 14 = 28 and mass of N = 40.0 × 28 / 132 = 8.48 kg (accept 8.5)
```
changed: ΔH –92 kJ/mol -> –141 kJ/mol (in (b) and (b)(ii)); (c)(iii): the percentage of nitrogen (21.2%) is fixed by the formula and cannot be changed, so a given mass of 40.0 kg of (NH_{4})_{2}SO_{4} was added and the answer is now the mass of nitrogen, 8.48 kg
notes: check: corrected after the checks found: every calculated answer is the same as the original's: the values did not change; check: skills or steps differ from the original (Part (c)(iii) changes from percentage composition by mass to calculating the mass of N in 40.0 kg, so the final step differs (percentage vs...)
**Variant 2: OK** (solver: uncertain, blind score 18/18)
**Rewritten**
```
The Haber process is used to manufacture ammonia.
change to typical conditions | effect on the rate of the forward reaction | effect on the concentration of NH_{3}(g) at equilibrium
temperature increases | increases | 
pressure decreases |  | 
no catalyst | decreases | 
(a) [2] State the main source of each gas used in the Haber process.
nitrogen
hydrogen
(b) [0] The equation for the Haber process is shown.
N_{2}(g) + 3H_{2}(g) ⇌ 2NH_{3}(g)   ΔH = –110 kJ/mol
The reaction is reversible. The forward reaction is exothermic.
(b)(i) [1] State what is meant by the symbol ΔH.
(b)(ii) [1] ΔH for the forward reaction is –110 kJ/mol.
State why this value shows that the forward reaction is exothermic.
(b)(iii) [3] State the typical conditions and name the catalyst used in the Haber process.
temperature ........ °C
pressure ........ kPa
catalyst ........
(b)(iv) [4] Complete Table 1 to show the effect, if any, when the typical conditions in the Haber process are changed. Use only the words increases, decreases or no change.
(b)(v) [3] Explain in terms of collision theory why increasing the temperature increases the rate of the reaction.
(c) [0] Ammonia reacts with an acid to form ammonium sulfate, (NH_{4})_{2}SO_{4}.
(c)(i) [1] State the formula of the acid used.
(c)(ii) [1] State one use of ammonium sulfate.
(c)(iii) [2] Calculate the mass of nitrogen in 165 g of (NH_{4})_{2}SO_{4}.
-- mark scheme --
(a) [2] nitrogen: air | hydrogen: methane / natural gas
(b) [0] 
(b)(i) [1] enthalpy change
(b)(ii) [1] (the value of) ΔH is negative
(b)(iii) [3] M1 450 (accept 400–500) | M2 20 000 (accept 10 000–30 000) | M3 iron
(b)(iv) [4] row 1 effect on NH_{3} concentration: decreases | row 2 rate: decreases | row 2 NH_{3} concentration: decreases | row 3 NH_{3} concentration: no change
(b)(v) [3] M1 kinetic energy of particles increases | M2 frequency of collisions between particles increases | M3 higher percentage / proportion / fraction of collisions / particles have energy greater than / equal to activation energy OR more of the collisions / particles have energy greater than / equal to activation energy
(c) [0] 
(c)(i) [1] H_{2}SO_{4}
(c)(ii) [1] fertiliser
(c)(iii) [2] M1 M_{r} of (NH_{4})_{2}SO_{4} = 132 | M2 2 × 14 = 28 and mass of N = 165 × 28 / 132 = 35 g
```
changed: ΔH –92 kJ/mol -> –110 kJ/mol (in (b) and (b)(ii)); (c)(iii) now gives a 165 g sample of (NH_{4})_{2}SO_{4} and asks for the mass of nitrogen (35 g) instead of the percentage of nitrogen (21.2%), so that the calculated answer changes; marks and number of steps unchanged
notes: check: corrected after the checks found: every calculated answer is the same as the original's: the values did not change; check: skills or steps differ from the original (Part (c)(iii) asks for the mass of N in 165 g rather than a percentage, so the final step differs. The calculation has the same number of...)

### numbers p4-223 (applicable: True, control right: True, 10 calls, $0.638)
**Original**
```
name of ion | formula of ion | mass of ion present in mg/1000 cm3 of polluted water
ammonium | NH4+ | 0.5
calcium | Ca2+ | 1.8
chloride | Cl- | 2.0
copper(II) | Cu2+ | 0.3
hydrogencarbonate | HCO3- | 8.0
magnesium | Mg2+ | 1.6
 | NO3- | 0.6
potassium | K+ | 8.3
silicate | SiO3 2- | 5.0
sodium | Na+ | 5.2
sulfate | SO4 2- | 0.2
(a) [0] Water from natural sources can contain metal compounds and phosphates.
(a)(i) [2] Name two other substances found in water which are harmful to aquatic life.
(a)(ii) [1] State why phosphates are harmful to aquatic life.
(b) [0] Table 3.1 shows the masses of ions, in mg, present in a 1000 cm3 sample of polluted water. Answer these questions using information from Table 3.1.
(b)(i) [1] Name the positive ion present in the highest concentration.
(b)(ii) [1] State the name of the NO3- ion.
(b)(iii) [1] Calculate the mass of magnesium ions present in 250 cm3 of polluted water.
(c) [0] Water is produced when blue copper(II) sulfate is heated. CuSO4•5H2O(s) ⇌ CuSO4(s) + 5H2O(l) (blue copper(II) sulfate; white copper(II) sulfate)
(c)(i) [1] Describe how white copper(II) sulfate can be changed to blue copper(II) sulfate.
(c)(ii) [1] Choose a word from the list which best describes white copper(II) sulfate. Draw a circle around your chosen answer. anhydrous aqueous hydrated oxidised
(d) [2] Complete the symbol equation for the reaction of calcium with water. Ca + ......H2O → Ca(OH)2 + .............
-- mark scheme --
(a)(i) [2] 1 mark each for any two of: plastics; sewage; microbes
(a)(ii) [1] deoxygenation of water / remove oxygen from water
(b)(i) [1] potassium
(b)(ii) [1] nitrate
(b)(iii) [1] 0.4 (mg)
(c)(i) [1] add water
(c)(ii) [1] anhydrous
(d) [2] 2(H2O) (1) | H2 (1)
```
**Variant 1: OK** (solver: agree, blind score 10/10)
**Rewritten**
```
Table 1 shows the masses of ions present in polluted water.
name of ion | formula of ion | mass of ion present in mg/500 cm^{3} of polluted water
ammonium | NH_{4}^{+} | 0.4
calcium | Ca^{2+} | 0.8
chloride | Cl^{-} | 3.5
copper(II) | Cu^{2+} | 0.5
hydrogencarbonate | HCO_{3}^{-} | 4.0
magnesium | Mg^{2+} | 2.2
 | NO_{3}^{-} | 0.9
potassium | K^{+} | 12.2
silicate | SiO_{3}^{2-} | 3.0
sodium | Na^{+} | 8.1
sulfate | SO_{4}^{2-} | 0.1
(a) [0] Water from natural sources can contain metal compounds and phosphates.
(a)(i) [2] Name two other substances found in water which are harmful to aquatic life.
(a)(ii) [1] State why phosphates are harmful to aquatic life.
(b) [0] Table 1 shows the masses of ions, in mg, present in a 500 cm^{3} sample of polluted water. Answer these questions using information from Table 1.
(b)(i) [1] Name the positive ion present in the highest concentration.
(b)(ii) [1] State the name of the NO_{3}^{-} ion.
(b)(iii) [1] Calculate the mass of magnesium ions present in 300 cm^{3} of polluted water.
(c) [0] Water is produced when blue copper(II) sulfate is heated. CuSO_{4}•5H_{2}O(s) ⇌ CuSO_{4}(s) + 5H_{2}O(l) (blue copper(II) sulfate; white copper(II) sulfate)
(c)(i) [1] Describe how white copper(II) sulfate can be changed to blue copper(II) sulfate.
(c)(ii) [1] Choose a word from the list which best describes white copper(II) sulfate. Draw a circle around your chosen answer. anhydrous   aqueous   hydrated   oxidised
(d) [2] Complete the symbol equation for the reaction of calcium with water. Ca + ......H_{2}O → Ca(OH)_{2} + ............
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 any one of: plastics; sewage; microbes | B1 any second different one of: plastics; sewage; microbes
(a)(ii) [1] deoxygenation of water / removes oxygen from water
(b) [0] 
(b)(i) [1] B1 potassium
(b)(ii) [1] B1 nitrate
(b)(iii) [1] A1 1.32 (mg) (accept 1.3)
(c) [0] 
(c)(i) [1] B1 add water
(c)(ii) [1] B1 anhydrous
(d) [2] B1 2 (H_{2}O) | B1 H_{2}
```
changed: sample basis in Table 1 and (b): 1000 cm^{3} -> 500 cm^{3}; volume in (b)(iii): 250 cm^{3} -> 300 cm^{3}; NH4+ 0.5 -> 0.4; Ca2+ 1.8 -> 0.8; Cl- 2.0 -> 3.5; Cu2+ 0.3 -> 0.5; HCO3- 8.0 -> 4.0; Mg2+ 1.6 -> 2.2; NO3- 0.6 -> 0.9; K+ 8.3 -> 12.2; SiO3 2- 5.0 -> 3.0; Na+ 5.2 -> 8.1; SO4 2- 0.2 -> 0.1; answer (b)(iii): 0.4 mg -> 1.32 mg; mark points for (a)(i) split into two entries, one per mark
notes: check: corrected after the checks found: part (a)(i) is worth 2 marks but has 1 mark points: give one mark point per mark; check: judged harder than the original (The original has the table per 1000 cm3 and the volume is scaled down to 250 cm3, a simple fraction. Here the table is per 500 cm3 and the...); check: the mark scheme was corrected after review ((b)(iii) 1.32 mg is correct (2.2 × 300/500 = 1.32), and the accepted 1.3 is fine, so there is no error.)
**Variant 2: OK** (solver: agree, blind score 10/10)
**Rewritten**
```
Table 1 shows the masses of ions present in polluted water.
name of ion | formula of ion | mass of ion present in mg/800 cm^{3} of polluted water
ammonium | NH_{4}^{+} | 0.6
calcium | Ca^{2+} | 2.1
chloride | Cl^{-} | 3.0
copper(II) | Cu^{2+} | 0.5
hydrogencarbonate | HCO_{3}^{-} | 12.0
magnesium | Mg^{2+} | 1.0
 | NO_{3}^{-} | 1.0
potassium | K^{+} | 10.2
silicate | SiO_{3}^{2-} | 6.0
sodium | Na^{+} | 6.5
sulfate | SO_{4}^{2-} | 0.1
(a) [0] Water from natural sources can contain metal compounds and phosphates.
(a)(i) [2] Name two other substances found in water which are harmful to aquatic life.
(a)(ii) [1] State why phosphates are harmful to aquatic life.
(b) [0] Table 1 shows the masses of ions, in mg, present in an 800 cm^{3} sample of polluted water. Answer these questions using information from Table 1.
(b)(i) [1] Name the positive ion present in the highest concentration.
(b)(ii) [1] State the name of the NO_{3}^{-} ion.
(b)(iii) [1] Calculate the mass of magnesium ions present in 200 cm^{3} of polluted water.
(c) [0] Water is produced when blue copper(II) sulfate is heated. CuSO_{4}•5H_{2}O(s) ⇌ CuSO_{4}(s) + 5H_{2}O(l) (blue copper(II) sulfate; white copper(II) sulfate)
(c)(i) [1] Describe how white copper(II) sulfate can be changed to blue copper(II) sulfate.
(c)(ii) [1] Choose a word from the list which best describes white copper(II) sulfate. Draw a circle around your chosen answer. anhydrous   aqueous   hydrated   oxidised
(d) [2] Complete the symbol equation for the reaction of calcium with water. Ca + ......H_{2}O → Ca(OH)_{2} + ............
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 any one of: plastics; sewage; microbes | B1 any second different one of: plastics; sewage; microbes
(a)(ii) [1] deoxygenation of water / removes oxygen from water
(b) [0] 
(b)(i) [1] B1 potassium
(b)(ii) [1] B1 nitrate
(b)(iii) [1] A1 0.25 (mg)
(c) [0] 
(c)(i) [1] B1 add water
(c)(ii) [1] B1 anhydrous
(d) [2] B1 2 (H_{2}O) | B1 H_{2}
```
changed: sample basis in Table 1 and (b): 1000 cm^{3} -> 800 cm^{3}; volume in (b)(iii): 250 cm^{3} -> 200 cm^{3}; NH4+ 0.5 -> 0.6; Ca2+ 1.8 -> 2.1; Cl- 2.0 -> 3.0; Cu2+ 0.3 -> 0.5; HCO3- 8.0 -> 12.0; Mg2+ 1.6 -> 1.0; NO3- 0.6 -> 1.0; K+ 8.3 -> 10.2; SiO3 2- 5.0 -> 6.0; Na+ 5.2 -> 6.5; SO4 2- 0.2 -> 0.1; answer (b)(iii): 0.4 mg -> 0.25 mg; (a)(i) mark scheme split into two mark points, one per mark
notes: check: corrected after the checks found: part (a)(i) is worth 2 marks but has 1 mark points: give one mark point per mark; check: The table is per 800 cm3 and 200 cm3 is a quarter, so the scaling is as simple as the original (1/4). The answer is 0.25 mg.

### numbers p4-246 (applicable: False, control right: None, 1 calls, $0.006)
**Original**
```
Over 200 million tonnes of sulfuric acid are manufactured every year.
change | effect on the rate of the forward reaction | effect on the concentration of SO3(g) at equilibrium
temperature decreases | decreases | 
pressure increases |  | 
no catalyst | decreases | 
(a) [1] State the name of the process used to manufacture sulfuric acid.
(b) [0] Part of the manufacture of sulfuric acid involves converting sulfur dioxide to sulfur trioxide.
(b)(i) [2] Describe two methods by which sulfur dioxide is obtained.
(b)(ii) [2] State two features of an equilibrium.
(b)(iii) [3] State the typical conditions and name the catalyst used in the conversion of sulfur dioxide to sulfur trioxide.
temperature ... °C
pressure ... kPa
catalyst ...
(b)(iv) [4] Complete Table 3.1 to show the effect, if any, when the following changes are applied to the conversion of sulfur dioxide to sulfur trioxide.
2SO2(g) + O2(g) ⇌ 2SO3(g)
The forward reaction is exothermic.
Only use the words increases, decreases or no change.
(b)(v) [3] Explain in terms of collision theory why reducing the temperature decreases the rate of the forward reaction.
(c) [2] Sulfuric acid contains SO4^2- ions.
The oxidation number of O atoms in SO4^2- ions is –2.
Determine the oxidation number of S atoms in SO4^2- ions. Show your working.
oxidation number = ...
-- mark scheme --
(a) [1] contact (process)
(b)(i) [2] M1 burning sulfur (in air) | M2 Roasting sulfide ores (in air)
(b)(ii) [2] M1 the rate of forward reaction equals (the rate of the) reverse reaction | M2 concentrations of reactants and products are constant
(b)(iii) [3] 450 (°C) | 200 (kPa) | vanadium(V) oxide
(b)(iv) [4] temperature decreases row: concentration of SO3 = increases | pressure increases row: rate = increases; concentration of SO3 = increase | no catalyst row: concentration of SO3 = no change
(b)(v) [3] M1 kinetic energy of particles decreases | M2 frequency of collisions between particles decreases | M3 lower percentage / proportion / fraction of collisions / particles have energy greater than / equal to activation energy OR fewer of the collisions / particles have energy greater than / equal to activation energy
(c) [2] M1 4 × –2 or –8 | M2 S + (4 × –2) = –2 ∴ S = +6
```
Not applicable: The only changeable input is the production figure in the opening sentence, and the only calculated answer is the oxidation number of S in SO_{4}^{2-}, which must stay +6 for the same ion, so it canno

### numbers p4-267 (applicable: True, control right: True, 12 calls, $0.851)
**Original**
```
year | carbon monoxide | hydrocarbons | oxides of nitrogen | particulates | sulfur dioxide
2019 | 2.5 | 12.0 | 19.6 | 28.0 | 30.0
2020 | 2.0 | 13.5 | 21.8 | 30.1 | 21.7
2021 | 1.8 | 14.8 | 18.5 | 27.5 | 23.8
2022 | 1.6 | 16.0 | 22.7 | 26.2 | 25.0
(a) [0] Table 3.1 shows the average concentrations, in ng/1000 cm3, of air pollutants in four different years.
(a)(i) [1] Name the oxide pollutant that has the highest concentration in 2021.
(a)(ii) [1] Name the pollutant that shows a continuous decrease in concentration from 2019 to 2022.
(a)(iii) [1] Calculate the average mass, in ng, of particulates in a 250 cm3 sample of polluted air in 2019.
(b)(i) [1] State one adverse effect of particulates on health.
(b)(ii) [1] Particulates are formed by the incomplete combustion of hydrocarbons.

State the meaning of the term incomplete combustion.
(c)(i) [1] Oxides of nitrogen contribute to acid rain.

Choose from the list the pH value for an acidic solution.

Draw a circle around your chosen answer.

pH 5   pH 7   pH 9   pH 13
(c)(ii) [1] Complete the sentence about removing oxides of nitrogen from car exhausts by choosing two words from the list.

agent   catalytic   compound   converter   distillation   filter   oxidising   pump

The emission of oxides of nitrogen from car exhausts is reduced by using a
(c)(iii) [2] Oxides of nitrogen can be formed by the action of bacteria on nitrates.

Name the aqueous solution and the metal used in the test for nitrate ions.

aqueous solution
metal
(d) [0] Nitrogen dioxide decomposes when heated. Nitric oxide and oxygen are produced.
(d)(i) [2] Complete the symbol equation for this reaction.

.....NO2 ⇌ 2NO + ...........
(d)(ii) [1] State the meaning of the symbol ⇌.
-- mark scheme --
(a)(i) [1] sulfur dioxide
(a)(ii) [1] carbon monoxide
(a)(iii) [1] 7.0
(b)(i) [1] (lung) cancer / respiratory problems
(b)(ii) [1] combustion when oxygen / air is limiting
(c)(i) [1] pH 5
(c)(ii) [1] catalytic converter
(c)(iii) [2] aqueous solution: sodium hydroxide / potassium hydroxide (1) | metal: aluminium (1)
(d)(i) [2] 2 (NO2) (1) | O2 (1)
(d)(ii) [1] reversible (reaction)
```
**Variant 1: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Table 1 shows the average concentrations, in ng/1000 cm^{3}, of air pollutants in four different years.
year | carbon monoxide | hydrocarbons | oxides of nitrogen | particulates | sulfur dioxide
2014 | 3.9 | 4.0 | 28.1 | 34.0 | 35.0
2015 | 3.0 | 6.0 | 18.0 | 13.0 | 27.5
2016 | 1.4 | 9.2 | 37.2 | 17.6 | 29.5
2017 | 0.7 | 12.8 | 36.9 | 21.4 | 29.2
(a) [0] Table 1 shows the average concentrations, in ng/1000 cm^{3}, of air pollutants in four different years.
(a)(i) [1] Name the oxide pollutant that has the highest concentration in 2016.
(a)(ii) [1] Name the pollutant that shows a continuous decrease in concentration from 2014 to 2017.
(a)(iii) [1] Calculate the average mass, in ng, of particulates in a 400 cm^{3} sample of polluted air in 2014.
(b)(i) [1] State one adverse effect of particulates on health.
(b)(ii) [1] Particulates are formed by the incomplete combustion of hydrocarbons.

State the meaning of the term incomplete combustion.
(c)(i) [1] Oxides of nitrogen contribute to acid rain.

Choose from the list the pH value for an acidic solution.

Draw a circle around your chosen answer.

pH 3   pH 7   pH 9   pH 12
(c)(ii) [1] Complete the sentence about removing oxides of nitrogen from car exhausts by choosing two words from the list.

agent   catalytic   compound   converter   distillation   filter   oxidising   pump

The emission of oxides of nitrogen from car exhausts is reduced by using a
(c)(iii) [2] Oxides of nitrogen can be formed by the action of bacteria on nitrates.

Name the aqueous solution and the metal used in the test for nitrate ions.

aqueous solution

metal
(d) [0] Nitrogen dioxide decomposes when heated. Nitric oxide and oxygen are produced.
(d)(i) [2] Complete the symbol equation for this reaction.

.....NO_{2} ⇌ 2NO + ...........
(d)(ii) [1] State the meaning of the symbol ⇌.
-- mark scheme --
(a) [0] 
(a)(i) [1] oxides of nitrogen / nitrogen oxides / NOx (accept nitrogen dioxide / NO2 / nitric oxide / NO / nitrogen monoxide) (37.2 ng/1000 cm^3 is the highest of the oxides in 2016)
(a)(ii) [1] carbon monoxide
(a)(iii) [1] 13.6
(b)(i) [1] (lung) cancer / respiratory problems
(b)(ii) [1] combustion when oxygen / air is limiting
(c)(i) [1] pH 3
(c)(ii) [1] catalytic converter
(c)(iii) [2] aqueous solution: sodium hydroxide (accept potassium hydroxide / aqueous NaOH / aqueous KOH) | metal: aluminium (accept Devarda's alloy)
(d) [0] 
(d)(i) [2] 2 (coefficient 2 in front of NO2) | O2 (accept oxygen) (equation: 2NO2 ⇌ 2NO + O2)
(d)(ii) [1] reversible (reaction)
```
changed: years 2019-2022 -> 2014-2017; all table values changed (e.g. carbon monoxide 2.5 -> 3.9, oxides of nitrogen 19.6 -> 28.1, sulfur dioxide 30.0 -> 35.0); year asked in (a)(i) 2021 -> 2016 (answer now oxides of nitrogen); particulates 2014 28.0 -> 34.0 ng/1000 cm^{3}; sample volume 250 cm^{3} -> 400 cm^{3}; answer 7.0 -> 13.6 ng; pH list 5, 7, 9, 13 -> 3, 7, 9, 12; answer pH 5 -> pH 3
notes: check: skills or steps differ from the original (In (a)(i) the answer is the oxides-of-nitrogen column (NOx) rather than a specific oxide like the original's sulfur dioxide, so the item is...); check: the mark scheme was corrected after review ((a)(i) is wrong: in 2016 the oxide pollutants are oxides of nitrogen (37.2) and sulfur dioxide (29.5), and the highest...); check: the mark scheme was corrected after review ((a)(i) The answer is wrong for the original question's intent: the question asks for the oxide pollutant, which is...)
**Variant 2: OK** (solver: concern, blind score 12/12)
**Rewritten**
```
Table 1 shows the average concentrations, in ng/1000 cm^{3}, of air pollutants in four different years.
year | carbon monoxide | hydrocarbons | oxides of nitrogen | particulates | sulfur dioxide
2005 | 3.6 | 8.0 | 9.0 | 22.0 | 39.0
2006 | 3.0 | 10.5 | 25.8 | 21.9 | 26.3
2007 | 2.4 | 13.1 | 23.2 | 9.5 | 34.3
2008 | 1.9 | 15.4 | 14.6 | 12.0 | 31.5
(a) [0] Table 1 shows the average concentrations, in ng/1000 cm^{3}, of air pollutants in four different years.
(a)(i) [1] Name the oxide pollutant that has the highest concentration in 2007.
(a)(ii) [1] Name the pollutant that shows a continuous decrease in concentration from 2005 to 2008.
(a)(iii) [1] Calculate the average mass, in ng, of particulates in a 500 cm^{3} sample of polluted air in 2005.
(b)(i) [1] State one adverse effect of particulates on health.
(b)(ii) [1] Particulates are formed by the incomplete combustion of hydrocarbons.

State the meaning of the term incomplete combustion.
(c)(i) [1] Oxides of nitrogen contribute to acid rain.

Choose from the list the pH value for an acidic solution.

Draw a circle around your chosen answer.

pH 3   pH 7   pH 10   pH 14
(c)(ii) [1] Complete the sentence about removing oxides of nitrogen from car exhausts by choosing two words from the list.

agent   catalytic   compound   converter   distillation   filter   oxidising   pump

The emission of oxides of nitrogen from car exhausts is reduced by using a
(c)(iii) [2] Oxides of nitrogen can be formed by the action of bacteria on nitrates.

Name the aqueous solution and the metal used in the test for nitrate ions.

aqueous solution

metal
(d) [0] Nitrogen dioxide decomposes when heated. Nitric oxide and oxygen are produced.
(d)(i) [2] Complete the symbol equation for this reaction.

.....NO_{2} ⇌ 2NO + ...........
(d)(ii) [1] State the meaning of the symbol ⇌.
-- mark scheme --
(a) [0] 
(a)(i) [1] sulfur dioxide
(a)(ii) [1] carbon monoxide
(a)(iii) [1] 11.0
(b)(i) [1] (lung) cancer / respiratory problems
(b)(ii) [1] combustion when oxygen / air is limiting
(c)(i) [1] pH 3
(c)(ii) [1] catalytic converter
(c)(iii) [2] aqueous solution: sodium hydroxide (accept potassium hydroxide / NaOH(aq) / KOH(aq)) | metal: aluminium (accept Devarda's alloy; do not accept zinc)
(d) [0] 
(d)(i) [2] 2 (in front of NO_{2}), i.e. 2NO_{2} | O_{2} (as the product on the right-hand side), i.e. 2NO_{2} ⇌ 2NO + O_{2}
(d)(ii) [1] reversible (reaction)
```
changed: years 2019-2022 -> 2005-2008; all table values changed (e.g. carbon monoxide 2.5 -> 3.6, oxides of nitrogen 19.6 -> 9.0, sulfur dioxide 30.0 -> 39.0); year asked in (a)(i) 2021 -> 2007; particulates 2005 28.0 -> 22.0 ng/1000 cm^{3}; sample volume 250 cm^{3} -> 500 cm^{3}; answer 7.0 -> 11.0 ng; pH list 5, 7, 9, 13 -> 3, 7, 10, 14; answer pH 5 -> pH 3
notes: check: the solver raised a concern: In (a)(i), sulfur dioxide is an oxide but not a nitrogen oxide; the question is slightly ambiguous as to which oxides are meant (sulfur dioxide vs oxides of nitrogen). Also (c)(ii) asks for two words...; check: the mark scheme was corrected after review ((a)(iii) 22.0 x 500/1000 = 11.0, correct. (a)(ii) is wrong: carbon monoxide 3.6, 3.0, 2.4, 1.9 does decrease...); check: the mark scheme was corrected after review ((c)(iii) accepts 'zinc' as the metal for the nitrate test; this is wrong, only aluminium (or Devarda's alloy) should be...)

### numbers p4-286 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
Ethanol is manufactured by two methods:
method 1 fermentation of aqueous glucose
method 2 catalytic addition of steam to an alkene.
(a) [2] Method 1 takes place at room temperature and pressure.
State two other conditions needed in method 1.
1
2
(b)(i) [2] State the typical temperature and pressure used in method 2.
temperature ............ °C
pressure ............ kPa
(b)(ii) [1] Name the alkene used in method 2.
(b)(iii) [1] State why the reaction in method 2 is referred to as an addition reaction.
(c) [0] The catalyst in method 2 is phosphoric acid, H3PO4. Dilute phosphoric acid is a weak acid which contains phosphate ions, PO4^3-.
(c)(i) [1] State what is meant by the term acid.
(c)(ii) [1] State the meaning of weak in the term weak acid.
(c)(iii) [2] Determine the oxidation number of phosphorus in the PO4^3- ion.
Show your working.
oxidation number = ............
(d) [2] Give one advantage of each method of production of ethanol.
method 1
method 2
(e) [0] Ethanol can be converted to ethanoic acid by reacting it with an acidified oxidising agent.
(e)(i) [1] Name the acidified oxidising agent.
(e)(ii) [1] State, in terms of redox, what type of reagent ethanol is in this reaction.
(f) [0] Ethanoic acid reacts with calcium to form a salt and one other product.
(f)(i) [1] Name the salt.
(f)(ii) [1] Write the formula of the salt.
(f)(iii) [1] Identify the other product.
-- mark scheme --
(a) [2] M1 yeast | M2 absence of air
(b)(i) [2] M1 300 | M2 6000
(b)(ii) [1] ethene
(b)(iii) [1] only one product
(c)(i) [1] proton donor
(c)(ii) [1] partial dissociation
(c)(iii) [2] M1 4 × -2 or -8 | M2 P + (4 × -2) = -3 therefore P = +5
(d) [2] M1 uses renewable resources | M2 high rate of reaction
(e)(i) [1] potassium manganate(VII)
(e)(ii) [1] reducing agent
(f)(i) [1] calcium ethanoate
(f)(ii) [1] (CH3COO)2Ca
(f)(iii) [1] hydrogen
```
Not applicable: the original has no numbers to change

### numbers p4-304 (applicable: True, control right: True, 9 calls, $0.533)
**Original**
```
Sulfur is an element in Group VI of the Periodic Table.
(a) [1] State the meaning of the term element.
(b) [2] Sulfur has a relative atomic mass of 32.

Complete these sentences about the relative atomic mass of sulfur using terms from the list.

12C   electrons   1H   isotopes   neutrons   16O   protons   32S

The relative atomic mass of sulfur is the average mass of the sulfur ..............................

This average mass is compared to 1/12th of the mass of an atom of ..............................
(c) [2] Sulfur is a solid at room temperature and pressure.

Describe the motion and separation of the particles in solid sulfur.

motion

separation
(d) [0] Liquid sulfur reacts with chlorine to produce disulfur dichloride.

2S + Cl2 → S2Cl2
(d)(i) [2] Describe how the general physical properties of a liquid differ from those of a solid.
Give two differences.
(d)(ii) [1] When 6.4 g of sulfur reacts with excess chlorine, 13.5 g of disulfur dichloride is produced.

Calculate the mass of disulfur dichloride produced when 19.2 g of sulfur reacts with excess chlorine.

mass = .............................. g
(e) [0] Sulfur dioxide is formed when sulfur burns in air.
(e)(i) [1] State the percentage of oxygen in clean, dry air.
(e)(ii) [1] State one source of the pollutant sulfur dioxide in the air other than from burning sulfur.
(e)(iii) [1] State one adverse effect of sulfur dioxide in the air.
(e)(iv) [1] State one method of reducing the emissions of sulfur dioxide.
(e)(v) [1] Sulfur dioxide dissolves in water to form sulfurous acid.

Give the formula of the ion that is present in all aqueous acids.
(e)(vi) [1] Sulfur dioxide reacts with oxygen in the presence of a catalyst to form sulfur trioxide.
This is a reversible reaction.

Complete the equation for this reaction by writing the sign for a reversible reaction in the box.

2SO2 + O2 [box] 2SO3
-- mark scheme --
(a) [1] (substance where) all atoms have the same proton number / (substance where) all atoms have the same atomic number / (substance containing) only one type of atom
(b) [2] isotopes (1) | 12C (1)
(c) [2] motions: (only) vibrates (1) | separation: close together / touching (1)
(d)(i) [2] solid has a definite shape / solid has a fixed shape / liquid has no definite shape / liquid takes the shape of its container (1) | solid does not flow (over a surface easily) / liquid flows (easily over a surface) / solid does not spread out (over a surface) / liquid spreads out (over a surface) (1)
(d)(ii) [1] 40.5 (g)
(e)(i) [1] 21 (%)
(e)(ii) [1] combustion of fossil fuels (containing sulfur)
(e)(iii) [1] acid rain / stated effect of acid rain, e.g. acidification of lakes
(e)(iv) [1] flue gas desulfurisation / burning low-sulfur fuels
(e)(v) [1] H+
(e)(vi) [1] ⇌ (reversible arrow)
```
**Variant 1: OK** (solver: agree, blind score 14/14)
**Rewritten**
```
Sulfur is an element in Group VI of the Periodic Table.
(a) [1] State the meaning of the term element.
(b) [2] Sulfur has a relative atomic mass of 32.

Complete these sentences about the relative atomic mass of sulfur using terms from the list.

12C   electrons   1H   isotopes   neutrons   16O   protons   32S

The relative atomic mass of sulfur is the average mass of the sulfur ..............................

This average mass is compared to 1/12th of the mass of an atom of ..............................
(c) [2] Sulfur is a solid at room temperature and pressure.

Describe the motion and separation of the particles in solid sulfur.

motion

separation
(d) [0] Liquid sulfur reacts with chlorine to produce disulfur dichloride.

2S + Cl_{2} → S_{2}Cl_{2}
(d)(i) [2] Describe how the general physical properties of a liquid differ from those of a solid.
Give two differences.
(d)(ii) [1] When 9.9 g of sulfur reacts with excess chlorine, 20.9 g of disulfur dichloride is produced.

Calculate the mass of disulfur dichloride produced when 12.9 g of sulfur reacts with excess chlorine.
(e) [0] Sulfur dioxide is formed when sulfur burns in air.
(e)(i) [1] State the percentage of oxygen in clean, dry air.
(e)(ii) [1] State one source of the pollutant sulfur dioxide in the air other than from burning sulfur.
(e)(iii) [1] State one adverse effect of sulfur dioxide in the air.
(e)(iv) [1] State one method of reducing the emissions of sulfur dioxide.
(e)(v) [1] Sulfur dioxide dissolves in water to form sulfurous acid.

Give the formula of the ion that is present in all aqueous acids.
(e)(vi) [1] Sulfur dioxide reacts with oxygen in the presence of a catalyst to form sulfur trioxide.
This is a reversible reaction.

Complete the equation for this reaction by writing the sign for a reversible reaction in the box.

2SO_{2} + O_{2} [box] 2SO_{3}
-- mark scheme --
(a) [1] (substance where) all atoms have the same proton number OR same atomic number OR (substance containing) only one type of atom
(b) [2] isotopes | 12C
(c) [2] motion: (only) vibrates | separation: close together OR touching
(d) [0] 
(d)(i) [2] solid has a definite OR fixed shape OR liquid has no definite shape OR liquid takes the shape of its container | solid does not flow (over a surface easily) OR liquid flows (easily over a surface) OR solid does not spread out OR liquid spreads out (over a surface)
(d)(ii) [1] 27.2 (g) (accept 27.23)
(e) [0] 
(e)(i) [1] 21 (%)
(e)(ii) [1] combustion of fossil fuels (containing sulfur)
(e)(iii) [1] acid rain OR stated effect of acid rain, e.g. acidification of lakes
(e)(iv) [1] flue gas desulfurisation OR burning low-sulfur fuels
(e)(v) [1] H^{+}
(e)(vi) [1] ⇌ (reversible arrow)
```
changed: mass of sulfur in the first reaction 6.4 g -> 9.9 g; mass of disulfur dichloride produced 13.5 g -> 20.9 g (kept realistic, since 9.9 g of sulfur cannot give 9.9 g of product); mass of sulfur in the question 19.2 g -> 12.9 g; answer to (d)(ii) 40.5 g -> 27.2 g
notes: check: judged harder than the original (Original used a simple whole-number ratio (19.2 g is 3 x 6.4 g). Here 12.9/9.9 is not a simple multiple, so a calculator is needed for the...); check: the mark scheme was corrected after review ((d)(ii) 27.2 (accept 27.23) is wrong. 20.9 x 12.9 / 9.9 = 27.233, so it should be 27.2 (accept 27.23), which is...)
**Variant 2: OK** (solver: agree, blind score 14/14)
**Rewritten**
```
Sulfur is an element in Group VI of the Periodic Table.
(a) [1] State the meaning of the term element.
(b) [2] Sulfur has a relative atomic mass of 32.

Complete these sentences about the relative atomic mass of sulfur using terms from the list.

12C   electrons   1H   isotopes   neutrons   16O   protons   32S

The relative atomic mass of sulfur is the average mass of the sulfur ..............................

This average mass is compared to 1/12th of the mass of an atom of ..............................
(c) [2] Sulfur is a solid at room temperature and pressure.

Describe the motion and separation of the particles in solid sulfur.

motion

separation
(d) [0] Liquid sulfur reacts with chlorine to produce disulfur dichloride.

2S + Cl_{2} → S_{2}Cl_{2}
(d)(i) [2] Describe how the general physical properties of a liquid differ from those of a solid.
Give two differences.
(d)(ii) [1] When 4.7 g of sulfur reacts with excess chlorine, 9.9 g of disulfur dichloride is produced.

Calculate the mass of disulfur dichloride produced when 10.3 g of sulfur reacts with excess chlorine.
(e) [0] Sulfur dioxide is formed when sulfur burns in air.
(e)(i) [1] State the percentage of oxygen in clean, dry air.
(e)(ii) [1] State one source of the pollutant sulfur dioxide in the air other than from burning sulfur.
(e)(iii) [1] State one adverse effect of sulfur dioxide in the air.
(e)(iv) [1] State one method of reducing the emissions of sulfur dioxide.
(e)(v) [1] Sulfur dioxide dissolves in water to form sulfurous acid.

Give the formula of the ion that is present in all aqueous acids.
(e)(vi) [1] Sulfur dioxide reacts with oxygen in the presence of a catalyst to form sulfur trioxide.
This is a reversible reaction.

Complete the equation for this reaction by writing the sign for a reversible reaction in the box.

2SO_{2} + O_{2} [box] 2SO_{3}
-- mark scheme --
(a) [1] (substance where) all atoms have the same proton number OR same atomic number OR (substance containing) only one type of atom
(b) [2] isotopes | 12C
(c) [2] motion: (only) vibrates | separation: close together OR touching
(d) [0] 
(d)(i) [2] solid has a definite OR fixed shape OR liquid has no definite shape OR liquid takes the shape of its container | solid does not flow (over a surface easily) OR liquid flows (easily over a surface) OR solid does not spread out OR liquid spreads out (over a surface)
(d)(ii) [1] 21.7 (g) (accept 21.69 or 21.696; calculation gives 21.6957 )
(e) [0] 
(e)(i) [1] 21 (%)
(e)(ii) [1] combustion of fossil fuels (containing sulfur)
(e)(iii) [1] acid rain OR stated effect of acid rain, e.g. acidification of lakes
(e)(iv) [1] flue gas desulfurisation OR burning low-sulfur fuels
(e)(v) [1] H^{+}
(e)(vi) [1] ⇌ (reversible arrow)
```
changed: mass of sulfur in the first reaction 6.4 g -> 4.7 g; mass of disulfur dichloride produced 13.5 g -> 9.9 g (kept realistic, since 19.1 g cannot come from 4.7 g of sulfur); mass of sulfur in the question 19.2 g -> 10.3 g; answer to (d)(ii) 40.5 g -> 21.7 g
notes: check: judged harder than the original (Original used a simple whole-number ratio (3x). Here 10.3/4.7 is not a simple multiple, so the arithmetic is harder. The answer line 'mass...); check: the mark scheme was corrected after review ((d)(ii) 21.7 (accept 21.70) is wrong. 9.9 x 10.3 / 4.7 = 21.694, so it should be 21.7 (accept 21.69), which is correct...)

### numbers p4-308 (applicable: True, control right: True, 8 calls, $0.532)
**Original**
```
This question is about acids, bases and alkalis.

Table 3.1 shows the pH values of some substances.
substance | pH
NaOH(aq) | 14
Ca(OH)2(aq) | 10
H2O(l) | 7
CH3COOH(aq) | 4
HNO3(aq) | 1
(a) [1] Define the term base.
(b) [1] State what is meant by the term alkali.
(c) [2] Thymolphthalein is an indicator.

State the colour of thymolphthalein in:
- NaOH(aq)
- CH3COOH(aq).
(d)(i) [2] Use the information in Table 3.1 to identify the substance with the highest concentration of H+(aq) ions.

Explain your answer.

substance
explanation
(d)(ii) [1] Name an indicator which can be used to identify the substance with the highest concentration of H+(aq) ions.
(e) [3] Complete the equation to show the dissociation of ethanoic acid, CH3COOH, in aqueous solution.

CH3COOH(aq)
(f) [1] Write the ionic equation which represents a neutralisation reaction between any acid and any alkali.
(g) [5] Dilute nitric acid, HNO3(aq), reacts with aqueous calcium hydroxide, Ca(OH)2(aq), as shown.

2HNO3(aq) + Ca(OH)2(aq) → Ca(NO3)2(aq) + 2H2O(l)

20.0 cm3 of 0.0150 mol/dm3 Ca(OH)2(aq) reacts with 25.0 cm3 of HNO3(aq).

Calculate the concentration of HNO3(aq) in g/dm3.

Use the following steps.
- Calculate the number of moles of Ca(OH)2(aq) used. ... mol
- Determine the number of moles of HNO3(aq) which react with the Ca(OH)2(aq). ... mol
- Calculate the concentration of HNO3(aq) in mol/dm3. ... mol/dm3
- Calculate the concentration of HNO3(aq) in g/dm3. ... g/dm3
-- mark scheme --
(a) [1] proton acceptor
(b) [1] a soluble base
(c) [2] M1 blue | M2 colourless
(d)(i) [2] M1 HNO3 | M2 lowest pH
(d)(ii) [1] universal indicator
(e) [3] (CH3COOH) ⇌ CH3COO- + H+ | M1 H+ | M2 CH3COO- | M3 ⇌
(f) [1] H+ + OH- → H2O
(g) [5] M1 (0.0150 × 20.0/1000 =) 0.0003(00) / 3.00 × 10^-4 (mol) | M2 (M1 × 2 = 3.00 × 10^-4 × 2 =) 0.0006(00) / 6.00 × 10^-4 (mol) | M3 (M2 × 1000/25.0 = 6.00 × 10^-4 × 1000 / 25.0 =) 0.0240 (mol / dm3) | M4 63 (g / mol) | M5 (M3 × M4 = 0.0240 × 63 =) 1.51(2) (g / dm3)
```
**Variant 1: OK** (solver: agree, blind score 16/16)
**Rewritten**
```
This question is about acids, bases and alkalis.

Table 1 shows the pH values of some substances.
substance | pH
NaOH(aq) | 14
Ca(OH)_{2}(aq) | 10
H_{2}O(l) | 7
CH_{3}COOH(aq) | 5
HNO_{3}(aq) | 1
(a) [1] Define the term base.
(b) [1] State what is meant by the term alkali.
(c) [2] Thymolphthalein is an indicator.

State the colour of thymolphthalein in:
NaOH(aq)
CH_{3}COOH(aq).
(d)(i) [2] Use the information in Table 1 to identify the substance with the highest concentration of H^{+}(aq) ions.

Explain your answer.

substance
explanation
(d)(ii) [1] Name an indicator which can be used to identify the substance with the highest concentration of H^{+}(aq) ions.
(e) [3] Complete the equation to show the dissociation of ethanoic acid, CH_{3}COOH, in aqueous solution.

CH_{3}COOH(aq)
(f) [1] Write the ionic equation which represents a neutralisation reaction between any acid and any alkali.
(g) [5] Dilute nitric acid, HNO_{3}(aq), reacts with aqueous calcium hydroxide, Ca(OH)_{2}(aq), as shown.

2HNO_{3}(aq) + Ca(OH)_{2}(aq) → Ca(NO_{3})_{2}(aq) + 2H_{2}O(l)

29.0 cm^{3} of 0.0220 mol/dm^{3} Ca(OH)_{2}(aq) reacts with 30.0 cm^{3} of HNO_{3}(aq).

Calculate the concentration of HNO_{3}(aq) in g/dm^{3}.

Use the following steps.
- Calculate the number of moles of Ca(OH)_{2}(aq) used. ........ mol
- Determine the number of moles of HNO_{3}(aq) which react with the Ca(OH)_{2}(aq). ........ mol
- Calculate the concentration of HNO_{3}(aq) in mol/dm^{3}. ........ mol/dm^{3}
- Calculate the concentration of HNO_{3}(aq) in g/dm^{3}. ........ g/dm^{3}
-- mark scheme --
(a) [1] proton acceptor
(b) [1] a soluble base
(c) [2] M1 NaOH(aq): blue | M2 CH_{3}COOH(aq): colourless
(d)(i) [2] M1 HNO_{3} / HNO_{3}(aq) | M2 lowest pH
(d)(ii) [1] universal indicator
(e) [3] M1 H^{+} | M2 CH_{3}COO^{-} | M3 reversible arrow (⇌); full equation: CH_{3}COOH(aq) ⇌ CH_{3}COO^{-}(aq) + H^{+}(aq)
(f) [1] H^{+} + OH^{-} → H_{2}O (accept state symbols)
(g) [5] M1 (0.0220 × 29.0/1000 =) 0.000638 / 6.38 × 10^-4 (mol) | M2 (M1 × 2 =) 0.001276 / 1.28 × 10^-3 (mol) (ecf from M1) | M3 (M2 × 1000/30.0 =) 0.0425 (mol/dm^3) (0.042533 unrounded; ecf from M2) | M4 Mr of HNO3 = 63 (g/mol) (1 + 14 + 3 × 16) | M5 (M3 × M4 =) 2.68 (g/dm^3) (0.042533 × 63 = 2.6796 unrounded; 0.0425 × 63 = 2.6775 also rounds to 2.68; accept 2.7; ecf from M3)
```
changed: pH of CH_{3}COOH(aq): 4 -> 5; volume of Ca(OH)_{2}(aq): 20.0 cm^{3} -> 29.0 cm^{3}; concentration of Ca(OH)_{2}(aq): 0.0150 -> 0.0220 mol/dm^{3}; volume of HNO_{3}(aq): 25.0 cm^{3} -> 30.0 cm^{3}; answers recalculated: 6.38 × 10^{-4} mol, 1.28 × 10^{-3} mol, 0.0425 mol/dm^{3}, 2.68 g/dm^{3}
notes: check: The pH of CH3COOH is changed from 4 to 5. This does not affect any answer. The numbers in (g) are less tidy, but the steps are the same.; check: the mark scheme was corrected after review (M5: 0.0425 × 63 = 2.6775 (using 0.04253 gives 2.68), so 2.68 is right, but the stated '2.6796' is wrong. It should be...)
**Variant 2: OK** (solver: agree, blind score 16/16)
**Rewritten**
```
This question is about acids, bases and alkalis.

Table 1 shows the pH values of some substances.
substance | pH
NaOH(aq) | 14
Ca(OH)_{2}(aq) | 10
H_{2}O(l) | 7
CH_{3}COOH(aq) | 3
HNO_{3}(aq) | 1
(a) [1] Define the term base.
(b) [1] State what is meant by the term alkali.
(c) [2] Thymolphthalein is an indicator.

State the colour of thymolphthalein in:
NaOH(aq)
CH_{3}COOH(aq).
(d)(i) [2] Use the information in Table 1 to identify the substance with the highest concentration of H^{+}(aq) ions.

Explain your answer.

substance
explanation
(d)(ii) [1] Name an indicator which can be used to identify the substance with the highest concentration of H^{+}(aq) ions.
(e) [3] Complete the equation to show the dissociation of ethanoic acid, CH_{3}COOH, in aqueous solution.

CH_{3}COOH(aq)
(f) [1] Write the ionic equation which represents a neutralisation reaction between any acid and any alkali.
(g) [5] Dilute nitric acid, HNO_{3}(aq), reacts with aqueous calcium hydroxide, Ca(OH)_{2}(aq), as shown.

2HNO_{3}(aq) + Ca(OH)_{2}(aq) → Ca(NO_{3})_{2}(aq) + 2H_{2}O(l)

12.0 cm^{3} of 0.00600 mol/dm^{3} Ca(OH)_{2}(aq) reacts with 32.0 cm^{3} of HNO_{3}(aq).

Calculate the concentration of HNO_{3}(aq) in g/dm^{3}.

Use the following steps.
- Calculate the number of moles of Ca(OH)_{2}(aq) used. ........ mol
- Determine the number of moles of HNO_{3}(aq) which react with the Ca(OH)_{2}(aq). ........ mol
- Calculate the concentration of HNO_{3}(aq) in mol/dm^{3}. ........ mol/dm^{3}
- Calculate the concentration of HNO_{3}(aq) in g/dm^{3}. ........ g/dm^{3}
-- mark scheme --
(a) [1] proton acceptor
(b) [1] a soluble base
(c) [2] M1 NaOH(aq): blue | M2 CH_{3}COOH(aq): colourless
(d)(i) [2] M1 HNO_{3} / HNO_{3}(aq) | M2 lowest pH
(d)(ii) [1] universal indicator
(e) [3] M1 H^{+} | M2 CH_{3}COO^{-} | M3 reversible arrow (⇌); full equation: CH_{3}COOH(aq) ⇌ CH_{3}COO^{-}(aq) + H^{+}(aq)
(f) [1] H^{+} + OH^{-} → H_{2}O (accept state symbols)
(g) [5] M1 (0.00600 × 12.0/1000 =) 0.000072 / 7.20 × 10^{-5} (mol) | M2 (M1 × 2 =) 0.000144 / 1.44 × 10^{-4} (mol) | M3 (M2 × 1000/32.0 =) 0.00450 (mol/dm^{3}) | M4 M_{r} of HNO_{3} = 63 (g/mol) | M5 (M3 × M4 =) 0.284 (g/dm^{3}) (0.2835; accept 0.283; ecf from M3)
```
changed: pH of CH_{3}COOH(aq): 4 -> 3; volume of Ca(OH)_{2}(aq): 20.0 cm^{3} -> 12.0 cm^{3}; concentration of Ca(OH)_{2}(aq): 0.0150 -> 0.00600 mol/dm^{3}; volume of HNO_{3}(aq): 25.0 cm^{3} -> 32.0 cm^{3}; answers recalculated: 7.20 × 10^{-5} mol, 1.44 × 10^{-4} mol, 0.00450 mol/dm^{3}, 0.284 g/dm^{3}
notes: check: The pH of CH3COOH is changed from 4 to 3. This does not affect any answer. The numbers in (g) are smaller, with the same steps.

### numbers p4-348 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
Name the process used to:
(a) [1] produce ammonia from nitrogen
(b) [1] produce lead from molten lead(II) bromide
(c) [1] separate an insoluble solid from a mixture of an insoluble solid and a solution
(d) [1] produce ethanol from ethene
(e) [1] identify the components of a mixture of soluble coloured substances
(f) [1] separate a mixture of several liquids with different boiling points
(g) [1] determine the volume of an acid required to neutralise a given volume of an alkali.
-- mark scheme --
(a) [1] Haber (process)
(b) [1] electrolysis
(c) [1] filtration
(d) [1] catalytic addition
(e) [1] chromatography
(f) [1] fractional distillation
(g) [1] titration
```
Not applicable: the original has no numbers to change

### numbers p4-383 (applicable: True, control right: True, 8 calls, $0.482)
**Original**
```
Hydrogen is the first element of the Periodic Table.
(a) [0] Hydrogen is used in fuel cells to produce electricity in vehicles.
(a)(i) [1] Name the substance which combines with hydrogen in a fuel cell.
(a)(ii) [2] Give one advantage and one disadvantage of using fuel cells instead of gasoline in vehicle engines.
(b) [0] Hydrogen gas can be made from petroleum by a two-step procedure.
step 1 Petroleum is separated into different components.
step 2 Large molecules obtained in step 1 are converted into smaller molecules including hydrogen gas.
(b)(i) [1] Name the process used in step 1.
(b)(ii) [1] Name the process used in step 2.
(c) [4] Organic compounds contain hydrogen atoms.

Calculate the number of hydrogen atoms in 44.0 g of the ester methyl propanoate, CH3CH2COOCH3.

One mole of CH3CH2COOCH3 contains 6.02 × 10^23 molecules.

Give your answer in standard form.
(d) [4] For each of the homologous series shown, name a member that contains six hydrogen atoms.
alkanes
alkenes
alcohols
carboxylic acids
(e) [0] Unsaturated alkenes are converted into saturated alkanes by reaction with hydrogen gas.
(e)(i) [1] State why alkenes and alkanes are hydrocarbons.
(e)(ii) [1] State why alkenes are unsaturated.
(e)(iii) [1] Name the catalyst needed to convert alkenes into alkanes.
(e)(iv) [1] Explain why the conversion of alkenes into alkanes is an addition reaction.
-- mark scheme --
(a)(i) [1] oxygen
(a)(ii) [2] advantage: any one of: water is the only product; no carbon dioxide produced; more efficient | disadvantage: any one of: hydrogen needs to be stored at high pressure; hydrogen hard to store; heavy tanks needed to store hydrogen; fewer (hydrogen) filling stations; less efficient
(b)(i) [1] fractional distillation
(b)(ii) [1] cracking
(c) [4] M1 Mr of CH3CH2COOCH3 = 88 | M2 mol of CH3CH2COOCH3 = 44 / 88 = 0.5 | M3 mol of H = 0.5 × 8 = 4.0 | M4 no of H atoms = 4.0 × 6.02 × 10^23 = 2.408 × 10^24
(d) [4] M1 ethane | M2 propene | M3 ethanol | M4 propanoic acid
(e)(i) [1] contain carbon and hydrogen atoms only
(e)(ii) [1] they have a carbon-carbon double bond
(e)(iii) [1] nickel
(e)(iv) [1] only one product is formed
```
**Variant 1: OK** (solver: agree, blind score 17/17)
**Rewritten**
```
Hydrogen is the first element of the Periodic Table.
(a) [0] Hydrogen is used in fuel cells to produce electricity in vehicles.
(a)(i) [1] Name the substance which combines with hydrogen in a fuel cell.
(a)(ii) [2] Give one advantage and one disadvantage of using fuel cells instead of gasoline in vehicle engines.
(b) [0] Hydrogen gas can be made from petroleum by a two-step procedure.
step 1 Petroleum is separated into different components.
step 2 Large molecules obtained in step 1 are converted into smaller molecules including hydrogen gas.
(b)(i) [1] Name the process used in step 1.
(b)(ii) [1] Name the process used in step 2.
(c) [4] Organic compounds contain hydrogen atoms.

Calculate the number of hydrogen atoms in 35.2 g of the ester methyl propanoate, CH_{3}CH_{2}COOCH_{3}.

One mole of CH_{3}CH_{2}COOCH_{3} contains 6.02 × 10^{23} molecules.

Give your answer in standard form.
(d) [4] For each of the homologous series shown, name a member that contains six hydrogen atoms.
alkanes
alkenes
alcohols
carboxylic acids
(e) [0] Unsaturated alkenes are converted into saturated alkanes by reaction with hydrogen gas.
(e)(i) [1] State why alkenes and alkanes are hydrocarbons.
(e)(ii) [1] State why alkenes are unsaturated.
(e)(iii) [1] Name the catalyst needed to convert alkenes into alkanes.
(e)(iv) [1] Explain why the conversion of alkenes into alkanes is an addition reaction.
-- mark scheme --
(a) [0] 
(a)(i) [1] oxygen
(a)(ii) [2] advantage: any one of: water is the only product; no carbon dioxide produced; more efficient | disadvantage: any one of: hydrogen needs to be stored at high pressure; hydrogen hard to store; heavy tanks needed to store hydrogen; fewer (hydrogen) filling stations; less efficient
(b) [0] 
(b)(i) [1] fractional distillation
(b)(ii) [1] cracking
(c) [4] M1 Mr of CH3CH2COOCH3 (C4H8O2) = 88 | M2 moles of CH3CH2COOCH3 = 35.2 / 88 = 0.40 (mol) | M3 number of molecules = 0.40 × 6.02 × 10^23 = 2.408 × 10^23 and each molecule contains 8 H atoms (3 + 2 + 3), so moles of H = 0.40 × 8 = 3.2 (accept either route) | M4 number of H atoms = 1.9264 × 10^24 (accept 1.93 × 10^24, accept 1.9 × 10^24; must be in standard form; ecf from the correct use of 8 H atoms)
(d) [4] M1 ethane | M2 propene | M3 ethanol | M4 propanoic acid
(e) [0] 
(e)(i) [1] contain carbon and hydrogen atoms only
(e)(ii) [1] they have a carbon-carbon double bond
(e)(iii) [1] nickel
(e)(iv) [1] only one product is formed
```
changed: mass of methyl propanoate 44.0 g -> 35.2 g (0.40 mol); moles of H 4.0 -> 3.2; number of H atoms 2.408 × 10^{24} -> 1.9264 × 10^{24}
notes: check: the mark scheme was corrected after review (M3/M4: 0.40 × 8 = 3.2 is correct, but the M3 formula/count is wrong: methyl propanoate CH3CH2COOCH3 contains 8 H atoms...)
**Variant 2: OK** (solver: agree, blind score 17/17)
**Rewritten**
```
Hydrogen is the first element of the Periodic Table.
(a) [0] Hydrogen is used in fuel cells to produce electricity in vehicles.
(a)(i) [1] Name the substance which combines with hydrogen in a fuel cell.
(a)(ii) [2] Give one advantage and one disadvantage of using fuel cells instead of gasoline in vehicle engines.
(b) [0] Hydrogen gas can be made from petroleum by a two-step procedure.
step 1 Petroleum is separated into different components.
step 2 Large molecules obtained in step 1 are converted into smaller molecules including hydrogen gas.
(b)(i) [1] Name the process used in step 1.
(b)(ii) [1] Name the process used in step 2.
(c) [4] Organic compounds contain hydrogen atoms.

Calculate the number of hydrogen atoms in 66.0 g of the ester methyl propanoate, CH_{3}CH_{2}COOCH_{3}.

One mole of CH_{3}CH_{2}COOCH_{3} contains 6.02 × 10^{23} molecules.

Give your answer in standard form.
(d) [4] For each of the homologous series shown, name a member that contains six hydrogen atoms.
alkanes
alkenes
alcohols
carboxylic acids
(e) [0] Unsaturated alkenes are converted into saturated alkanes by reaction with hydrogen gas.
(e)(i) [1] State why alkenes and alkanes are hydrocarbons.
(e)(ii) [1] State why alkenes are unsaturated.
(e)(iii) [1] Name the catalyst needed to convert alkenes into alkanes.
(e)(iv) [1] Explain why the conversion of alkenes into alkanes is an addition reaction.
-- mark scheme --
(a) [0] 
(a)(i) [1] oxygen
(a)(ii) [2] advantage: any one of: water is the only product; no carbon dioxide produced; more efficient | disadvantage: any one of: hydrogen needs to be stored at high pressure; hydrogen hard to store; heavy tanks needed to store hydrogen; fewer (hydrogen) filling stations; less efficient
(b) [0] 
(b)(i) [1] fractional distillation
(b)(ii) [1] cracking
(c) [4] M1 Mr of CH_{3}CH_{2}COOCH_{3} = 88 | M2 mol of CH_{3}CH_{2}COOCH_{3} = 66.0 / 88 = 0.75 | M3 mol of H = 0.75 × 8 = 6.0 | M4 no. of H atoms = 6.0 × 6.02 × 10^{23} = 3.612 × 10^{24} (accept 3.61 × 10^{24})
(d) [4] M1 ethane | M2 propene | M3 ethanol | M4 propanoic acid
(e) [0] 
(e)(i) [1] contain carbon and hydrogen atoms only
(e)(ii) [1] they have a carbon-carbon double bond
(e)(iii) [1] nickel
(e)(iv) [1] only one product is formed
```
changed: mass of methyl propanoate 44.0 g -> 66.0 g (0.75 mol); moles of H 4.0 -> 6.0; number of H atoms 2.408 × 10^{24} -> 3.612 × 10^{24}

### numbers p4-403 (applicable: True, control right: False, 14 calls, $0.374)
**Original**
```
(a) [0] A list of common air and water pollutants is shown.

methane
nitrates
oxides of nitrogen
particulates
plastics
sewage

Answer the following questions using only these pollutants.
Each pollutant may be used once, more than once or not at all.

State which pollutant:
(a)(i) [1] contains harmful microbes that can cause disease
(a)(ii) [1] can be produced by the incomplete combustion of carbon-containing fuels
(a)(iii) [1] is a gas formed from the decomposition of vegetation.
(b) [1] A 250 cm3 sample of polluted water contains 3.5 mg of particulates.

Calculate the mass of particulates present in 100 cm3 of this polluted water.

mass of particulates = ............ mg
(c) [1] Sulfur dioxide in the atmosphere causes acid rain.

State one method of reducing the emissions of sulfur dioxide to the atmosphere.
(d) [2] Sulfur dioxide is a simple molecular compound.

State two physical properties of simple molecular compounds.
1
2
-- mark scheme --
(a)(i) [1] sewage
(a)(ii) [1] particulates
(a)(iii) [1] methane
(b) [1] 1.4 (mg)
(c) [1] low sulfur fuels / flue gas desulfurisation
(d) [2] low melting point / low boiling point (1) | poor electrical conductivity / poor thermal conductivity (1)
```
**Variant 1: OK** (solver: uncertain, blind score 0/7)
**Rewritten**
```
(a) [0] A list of common air and water pollutants is shown.

methane
nitrates
oxides of nitrogen
particulates
plastics
sewage

Answer the following questions using only these pollutants.
Each pollutant may be used once, more than once or not at all.

State which pollutant:
(a)(i) [1] contains harmful microbes that can cause disease [1]
(a)(ii) [1] can be produced by the incomplete combustion of carbon-containing fuels [1]
(a)(iii) [1] is a gas formed from the decomposition of vegetation. [1]
(b) [1] A 121 cm^{3} sample of polluted water contains 3.0 mg of particulates.

Calculate the mass of particulates present in 70 cm^{3} of this polluted water.
(c) [1] Sulfur dioxide in the atmosphere causes acid rain.

State one method of reducing the emissions of sulfur dioxide to the atmosphere.
(d) [2] Sulfur dioxide is a simple molecular compound.

State two physical properties of simple molecular compounds.
-- mark scheme --
(a) [0] 
(a)(i) [1] sewage
(a)(ii) [1] particulates
(a)(iii) [1] methane
(b) [1] 1.7 (mg) (3.0 × 70 / 121 = 1.7355 ) ; accept 1.74 or 1.736 ; ignore trailing digits beyond 1.7355
(c) [1] low sulfur fuels / flue gas desulfurisation
(d) [2] low melting point / low boiling point (1) | poor electrical conductivity / poor thermal conductivity (1)
```
changed: sample volume 250 cm^{3} -> 121 cm^{3}; mass of particulates 3.5 mg -> 3.0 mg; volume asked 100 cm^{3} -> 70 cm^{3}; answer to (b) 1.4 mg -> 1.7 mg
notes: check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: Part (b) now uses less convenient numbers (121 cm3, 3.0 mg, 70 cm3), so the answer is a non-terminating decimal needing rounding, unlike the original's exact 1.4 mg. Slightly more demanding...; check: the mark scheme was corrected after review (Part (b): 3.0 × 70 / 121 = 1.7355... mg, so 1.735 is wrongly truncated; it should be 1.74 (1.7355 rounds to 1.74). The...); check: the mark scheme was corrected after review (The stated value 1.7355 is correct (3.0 × 70 / 121 = 1.7355), so the arithmetic itself is fine. The answer '1.7 (mg)'...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (3.0 × 70 / 121 = 210/121 = 1.7355 mg is correct, and 1.7, 1.74 and 1.736 are all valid roundings, so the reviewer found only wording they...)
**Variant 2: OK** (solver: uncertain, blind score 0/7)
**Rewritten**
```
(a) [0] A list of common air and water pollutants is shown.

methane
nitrates
oxides of nitrogen
particulates
plastics
sewage

Answer the following questions using only these pollutants.
Each pollutant may be used once, more than once or not at all.

State which pollutant:
(a)(i) [1] contains harmful microbes that can cause disease [1]
(a)(ii) [1] can be produced by the incomplete combustion of carbon-containing fuels [1]
(a)(iii) [1] is a gas formed from the decomposition of vegetation. [1]
(b) [1] A 330 cm^{3} sample of polluted water contains 1.7 mg of particulates.

Calculate the mass of particulates present in 155 cm^{3} of this polluted water.
(c) [1] Sulfur dioxide in the atmosphere causes acid rain.

State one method of reducing the emissions of sulfur dioxide to the atmosphere.
(d) [2] Sulfur dioxide is a simple molecular compound.

State two physical properties of simple molecular compounds.
-- mark scheme --
(a) [0] 
(a)(i) [1] sewage
(a)(ii) [1] particulates
(a)(iii) [1] methane
(b) [1] 0.80 (mg) (unrounded value 0.7985; accept 0.8 or 0.799)
(c) [1] low sulfur fuels / flue gas desulfurisation
(d) [2] low melting point / low boiling point (1) | poor electrical conductivity / poor thermal conductivity (1)
```
changed: sample volume 250 cm^{3} -> 330 cm^{3}; mass of particulates 3.5 mg -> 1.7 mg; volume asked 100 cm^{3} -> 155 cm^{3}; answer to (b) 1.4 mg -> 0.80 mg
notes: check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: Part (b) uses less convenient numbers (330 cm3, 1.7 mg, 155 cm3), giving a non-terminating decimal needing rounding; also the volume is scaled down, as in the original.; check: the mark scheme was corrected after review (Part (b): 1.7 × 155 / 330 = 0.7985 mg, so 0.798 should be 0.799 (0.7985 rounds to 0.80). Quoted 0.798 is a truncation...); check: the mark scheme was corrected after review (1.7 × 155 / 330 = 0.7985, and the scheme's calculated value 0.7985 is correct. The headline answer of 0.80 mg is a...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer's own check agrees with the scheme: 1.7 × 155 / 330 = 263.5 / 330 = 0.7985 mg, so 0.80 mg (accepting 0.8 or 0.799) is correct...)

### numbers p4-434 (applicable: True, control right: False, 6 calls, $0.277)
**Original**
```
This question is about the Periodic Table.
bond | bond energy in kJ/mol
I–I | 150
Br–Br | 193
I–Br | 175
(a) [1] State the name given to Group VII elements.
(b) [1] State which Group VII element is most reactive.
(c) [2] Give the physical state and colour of iodine at room temperature and pressure.
state
colour
(d) [0] When bromine is added to aqueous potassium iodide a displacement reaction occurs.
The equation for the reaction is shown.
Br2 + 2KI → 2KBr + I2
(d)(i) [2] Write an ionic equation for the reaction.
(d)(ii) [3] Iodine and bromine react at high temperatures to form iodine monobromide, IBr.
The equation is shown.
I2(g) + Br2(g) → 2IBr(g)
The structures of the molecules involved in the reaction are I–I, Br–Br and I–Br.
Calculate the enthalpy change, ΔH, for the reaction using the bond energies in Table 6.1.
Use the following steps.
Calculate the total amount of energy required to break the bonds in 1 mol of I2(g) and 1 mol of Br2(g).
kJ
Calculate the total amount of energy released when the bonds in 2 mol of IBr(g) are formed.
kJ
Calculate the enthalpy change, ΔH, for the reaction.
Your answer should include a sign.
kJ/mol
(e) [0] Sodium is in Group I of the Periodic Table.
When sodium is added to water a chemical reaction occurs.
(e)(i) [2] Give two observations when sodium is added to water.
1
2
(e)(ii) [1] Thymolphthalein is added to the solution when the reaction has finished.
State the final colour of the thymolphthalein in the solution.
-- mark scheme --
(a) [1] halogen(s)
(b) [1] fluorine / F2
(c) [2] M1 solid | M2 grey-black
(d)(i) [2] Br2 + 2I- → 2Br- + I2 | M1 I- as a reactant and Br- as a product | M2 equation fully correct
(d)(ii) [3] M1 343 | M2 350 | M3 –7
(e)(i) [2] any two from:- solid dissolves / solid disappears; bubbling / effervescence / fizzing; melts / forms a ball; floats; moves
(e)(ii) [1] blue
```
**Variant 1: OK** (solver: uncertain, blind score 12/12)
**Rewritten**
```
This question is about the Periodic Table.
bond | bond energy in kJ/mol
I–I | 177
Br–Br | 298
I–Br | 213
(a) [1] State the name given to Group VII elements.
(b) [1] State which Group VII element is most reactive.
(c) [2] Give the physical state and colour of iodine at room temperature and pressure.
state
colour
(d) [0] When bromine is added to aqueous potassium iodide a displacement reaction occurs.
The equation for the reaction is shown.
Br_{2} + 2KI → 2KBr + I_{2}
(d)(i) [2] Write an ionic equation for the reaction.
(d)(ii) [3] Iodine and bromine react at high temperatures to form iodine monobromide, IBr.
The equation is shown.
I_{2}(g) + Br_{2}(g) → 2IBr(g)
The structures of the molecules involved in the reaction are I–I, Br–Br and I–Br.
Calculate the enthalpy change, ΔH, for the reaction using the bond energies in Table 1.
Use the following steps.
Calculate the total amount of energy required to break the bonds in 1 mol of I_{2}(g) and 1 mol of Br_{2}(g).
..... kJ
Calculate the total amount of energy released when the bonds in 2 mol of IBr(g) are formed.
..... kJ
Calculate the enthalpy change, ΔH, for the reaction.
Your answer should include a sign.
(e) [0] Sodium is in Group I of the Periodic Table.
When sodium is added to water a chemical reaction occurs.
(e)(i) [2] Give two observations when sodium is added to water.
1
2
(e)(ii) [1] Thymolphthalein is added to the solution when the reaction has finished.
State the final colour of the thymolphthalein in the solution.
-- mark scheme --
(a) [1] halogen(s)
(b) [1] fluorine / F_{2}
(c) [2] M1 solid | M2 grey-black (accept black / dark grey)
(d) [0] 
(d)(i) [2] M1 I^{-} as a reactant and Br^{-} as a product | M2 equation fully correct: Br_{2} + 2I^{-} → 2Br^{-} + I_{2}
(d)(ii) [3] M1 475 (177 + 298) | M2 426 (2 × 213) | M3 +49 (475 – 426; sign required; ecf from M1 and M2)
(e) [0] 
(e)(i) [2] any two from: solid dissolves / solid disappears; bubbling / effervescence / fizzing; melts / forms a ball; floats; moves | second different observation from the same list
(e)(ii) [1] blue
```
changed: I–I bond energy 150 -> 177 kJ/mol; Br–Br bond energy 193 -> 298 kJ/mol; I–Br bond energy 175 -> 213 kJ/mol; bonds broken total 343 -> 475 kJ; bonds formed total 350 -> 426 kJ; ΔH -7 -> +49 kJ/mol; Table reference corrected to Table 1
notes: check: The bond energies change the sign of ΔH: the original gives an exothermic answer (-7) and this variant gives an endothermic one (+49). The skills and steps are the same. The values are also not...
**Variant 2: OK** (solver: uncertain, blind score 12/12)
**Rewritten**
```
This question is about the Periodic Table.
bond | bond energy in kJ/mol
I–I | 123
Br–Br | 305
I–Br | 208
(a) [1] State the name given to Group VII elements.
(b) [1] State which Group VII element is most reactive.
(c) [2] Give the physical state and colour of iodine at room temperature and pressure.
state
colour
(d) [0] When bromine is added to aqueous potassium iodide a displacement reaction occurs.
The equation for the reaction is shown.
Br_{2} + 2KI → 2KBr + I_{2}
(d)(i) [2] Write an ionic equation for the reaction.
(d)(ii) [3] Iodine and bromine react at high temperatures to form iodine monobromide, IBr.
The equation is shown.
I_{2}(g) + Br_{2}(g) → 2IBr(g)
The structures of the molecules involved in the reaction are I–I, Br–Br and I–Br.
Calculate the enthalpy change, ΔH, for the reaction using the bond energies in Table 1.
Use the following steps.
Calculate the total amount of energy required to break the bonds in 1 mol of I_{2}(g) and 1 mol of Br_{2}(g).
..... kJ
Calculate the total amount of energy released when the bonds in 2 mol of IBr(g) are formed.
..... kJ
Calculate the enthalpy change, ΔH, for the reaction.
Your answer should include a sign.
(e) [0] Sodium is in Group I of the Periodic Table.
When sodium is added to water a chemical reaction occurs.
(e)(i) [2] Give two observations when sodium is added to water.
1
2
(e)(ii) [1] Thymolphthalein is added to the solution when the reaction has finished.
State the final colour of the thymolphthalein in the solution.
-- mark scheme --
(a) [1] halogen(s)
(b) [1] fluorine / F_{2}
(c) [2] M1 solid | M2 grey-black (accept black / dark grey)
(d) [0] 
(d)(i) [2] M1 I^{-} as a reactant and Br^{-} as a product | M2 equation fully correct: Br_{2} + 2I^{-} → 2Br^{-} + I_{2}
(d)(ii) [3] M1 428 (123 + 305) | M2 416 (2 × 208) | M3 +12 (428 – 416; sign required; ecf from M1 and M2)
(e) [0] 
(e)(i) [2] any two from: solid dissolves / solid disappears; bubbling / effervescence / fizzing; melts / forms a ball; floats; moves | second different observation from the same list
(e)(ii) [1] blue
```
changed: I–I bond energy 150 -> 123 kJ/mol; Br–Br bond energy 193 -> 305 kJ/mol; I–Br bond energy 175 -> 208 kJ/mol; bonds broken total 343 -> 428 kJ; bonds formed total 350 -> 416 kJ; ΔH -7 -> +12 kJ/mol; Table reference corrected to Table 1
notes: check: The bond energies change the sign of ΔH: the original gives an exothermic answer (-7) and this variant gives an endothermic one (+12). The skills and steps are the same. The values are also not...

### numbers p4-445 (applicable: True, control right: True, 6 calls, $0.443)
**Original**
```
Ethanoic acid is manufactured in the reaction between methanol and carbon monoxide.

An equilibrium mixture is produced.

CH3OH(g) + CO(g) ⇌ CH3COOH(g)
 | effect on the equilibrium concentration of CH3COOH(g) | effect on the rate of the forward reaction
catalyst is added |  | increases
pressure is increased |  | 
(a) [2] State two characteristics of an equilibrium.
1
2
(b) [0] Both a high yield of ethanoic acid and a high rate of reaction are needed.

The reaction is carried out at 300 °C.

The forward reaction is exothermic.
(b)(i) [2] State the disadvantage of using a temperature:
below 300 °C
above 300 °C.
(b)(ii) [3] Complete Table 5.1 using only the words increases, decreases or no change.
(b)(iii) [2] Suggest which element from the list is a suitable catalyst for the reaction.

Give a reason for your answer.

aluminium   carbon   cobalt   magnesium   sodium

catalyst
reason
(c) [0] Ethanoic acid is a member of the carboxylic acid homologous series.
(c)(i) [1] Name the carboxylic acid that contains only one carbon atom.
(c)(ii) [1] State the molecular formula of a carboxylic acid that contains four carbon atoms.
(d) [0] Carboxylic acids react with alcohols to form esters.
(d)(i) [2] Draw the displayed formula of the ester which contains two carbon atoms.
(d)(ii) [2] Propyl butanoate is an ester.

Name the carboxylic acid and alcohol that react to produce propyl butanoate.

carboxylic acid
alcohol
(e) [3] An organic compound has the following composition by mass:

C, 58.82%; H, 9.80%; O, 31.38%.

Calculate the empirical formula of the compound.

empirical formula =
-- mark scheme --
(a) [2] M1 the rate of forward reaction is equal to the rate of the reverse reaction | M2 concentrations of reactants and products are no longer changing
(b)(i) [2] M1 rate decreases | M2 yield of ethanoic acid decreases
(b)(ii) [3] M1 no change (catalyst, equilibrium concentration) | M2 increases (pressure, equilibrium concentration) | M3 increases (pressure, rate)
(b)(iii) [2] M1 cobalt | M2 (it is a) transition element
(c)(i) [1] methanoic acid
(c)(ii) [1] C4H8O2
(d)(i) [2] M1 displayed formula of any ester linkage | M2 displayed formula of methyl methanoate
(d)(ii) [2] M1 butanoic acid | M2 propan-1-ol
(e) [3] M1 C 58.82 / 12, H 9.80 / 1, O 31.38 / 16 OR 4.90:9.80:1.96 | M2 C 4.90 / 1.96, H 9.80 / 1.96, O 1.96 / 1.96 OR 2.5:5:1 | M3 C5H10O2
```
**Variant 1: OK** (solver: concern, blind score 17/18)
**Rewritten**
```
Ethanoic acid is manufactured in the reaction between methanol and carbon monoxide.

An equilibrium mixture is produced.

CH_{3}OH(g) + CO(g) ⇌ CH_{3}COOH(g)
 | effect on the equilibrium concentration of CH_{3}COOH(g) | effect on the rate of the forward reaction
catalyst is added |  | increases
pressure is increased |  | 
(a) [2] State two characteristics of an equilibrium.
(b) [0] Both a high yield of ethanoic acid and a high rate of reaction are needed.

The reaction is carried out at 450 °C.

The forward reaction is exothermic.
(b)(i) [2] State the disadvantage of using a temperature:
below 450 °C
above 450 °C.
(b)(ii) [3] Complete Table 1 using only the words increases, decreases or no change.
(b)(iii) [2] Suggest which element from the list is a suitable catalyst for the reaction.

Give a reason for your answer.

aluminium   carbon   cobalt   magnesium   sodium
(c) [0] Ethanoic acid is a member of the carboxylic acid homologous series.
(c)(i) [1] Name the carboxylic acid that contains only one carbon atom.
(c)(ii) [1] State the molecular formula of a carboxylic acid that contains four carbon atoms.
(d) [0] Carboxylic acids react with alcohols to form esters.
(d)(i) [2] Draw the displayed formula of the ester which contains two carbon atoms.
(d)(ii) [2] Propyl butanoate is an ester.

Name the carboxylic acid and alcohol that react to produce propyl butanoate.

carboxylic acid
alcohol
(e) [3] An organic compound has the following composition by mass:

C, 73.68%; H, 12.28%; O, 14.04%.

Calculate the empirical formula of the compound.
-- mark scheme --
(a) [2] M1 the rate of the forward reaction is equal to the rate of the reverse reaction | M2 the concentrations of reactants and products are no longer changing / are constant
(b) [0] 
(b)(i) [2] M1 below 450 °C: rate decreases / reaction is too slow | M2 above 450 °C: yield of ethanoic acid decreases
(b)(ii) [3] M1 no change (catalyst added, equilibrium concentration) | M2 increases (pressure increased, equilibrium concentration) | M3 increases (pressure increased, rate of forward reaction)
(b)(iii) [2] M1 cobalt | M2 (it is a) transition element
(c) [0] 
(c)(i) [1] methanoic acid
(c)(ii) [1] C_{4}H_{8}O_{2}
(d) [0] 
(d)(i) [2] M1 displayed formula of any ester linkage | M2 displayed formula of methyl methanoate
(d)(ii) [2] M1 butanoic acid | M2 propan-1-ol
(e) [3] M1 C 73.68 / 12, H 12.28 / 1, O 14.04 / 16 OR 6.14 : 12.28 : 0.8775 | M2 C 6.14 / 0.8775, H 12.28 / 0.8775, O 0.8775 / 0.8775 OR 7 : 14 : 1 | M3 C_{7}H_{14}O
```
changed: reaction temperature 300 °C -> 450 °C (text of (b) and (b)(i)); carbon 58.82% -> 73.68%; hydrogen 9.80% -> 12.28% (needed so percentages total 100%); oxygen 31.38% -> 14.04%; empirical formula C_{5}H_{10}O_{2} -> C_{7}H_{14}O
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: the solver raised a concern: The question mentions a list of elements and a table, but the table's column for pressure rate is blank as expected to be completed in (b)(ii). Also, 'high yield' at 450 °C for an exothermic reaction...; check: Temperature changed to 450 °C (still a plausible exothermic-trade-off context); (e) now gives a 7:14:1 ratio needing no multiplication, slightly simpler than the original 2.5:5:1 which needs doubling.
**Variant 2: OK** (solver: concern, blind score 17/18)
**Rewritten**
```
Ethanoic acid is manufactured in the reaction between methanol and carbon monoxide.

An equilibrium mixture is produced.

CH_{3}OH(g) + CO(g) ⇌ CH_{3}COOH(g)
 | effect on the equilibrium concentration of CH_{3}COOH(g) | effect on the rate of the forward reaction
catalyst is added |  | increases
pressure is increased |  | 
(a) [2] State two characteristics of an equilibrium.
(b) [0] Both a high yield of ethanoic acid and a high rate of reaction are needed.

The reaction is carried out at 200 °C.

The forward reaction is exothermic.
(b)(i) [2] State the disadvantage of using a temperature:
below 200 °C
above 200 °C.
(b)(ii) [3] Complete Table 1 using only the words increases, decreases or no change.
(b)(iii) [2] Suggest which element from the list is a suitable catalyst for the reaction.

Give a reason for your answer.

aluminium   carbon   cobalt   magnesium   sodium
(c) [0] Ethanoic acid is a member of the carboxylic acid homologous series.
(c)(i) [1] Name the carboxylic acid that contains only one carbon atom.
(c)(ii) [1] State the molecular formula of a carboxylic acid that contains four carbon atoms.
(d) [0] Carboxylic acids react with alcohols to form esters.
(d)(i) [2] Draw the displayed formula of the ester which contains two carbon atoms.
(d)(ii) [2] Propyl butanoate is an ester.

Name the carboxylic acid and alcohol that react to produce propyl butanoate.

carboxylic acid
alcohol
(e) [3] An organic compound has the following composition by mass:

C, 48.65%; H, 8.11%; O, 43.24%.

Calculate the empirical formula of the compound.
-- mark scheme --
(a) [2] M1 the rate of the forward reaction is equal to the rate of the reverse reaction | M2 the concentrations of reactants and products are no longer changing / are constant
(b) [0] 
(b)(i) [2] M1 below 200 °C: rate decreases / reaction is too slow | M2 above 200 °C: yield of ethanoic acid decreases
(b)(ii) [3] M1 no change (catalyst added, equilibrium concentration) | M2 increases (pressure increased, equilibrium concentration) | M3 increases (pressure increased, rate of forward reaction)
(b)(iii) [2] M1 cobalt | M2 (it is a) transition element
(c) [0] 
(c)(i) [1] methanoic acid
(c)(ii) [1] C_{4}H_{8}O_{2}
(d) [0] 
(d)(i) [2] M1 displayed formula of any ester linkage | M2 displayed formula of methyl methanoate
(d)(ii) [2] M1 butanoic acid | M2 propan-1-ol
(e) [3] M1 C 48.65 / 12, H 8.11 / 1, O 43.24 / 16 OR 4.054 : 8.11 : 2.703 | M2 C 4.054 / 2.703, H 8.11 / 2.703, O 2.703 / 2.703 OR 1.5 : 3 : 1 (then multiply by 2 to give 3 : 6 : 2) | M3 C_{3}H_{6}O_{2}
```
changed: reaction temperature 300 °C -> 200 °C (text of (b) and (b)(i)); carbon 58.82% -> 48.65%; hydrogen 9.80% -> 8.11% (needed so percentages total 100%); oxygen 31.38% -> 43.24%; empirical formula C_{5}H_{10}O_{2} -> C_{3}H_{6}O_{2}
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: the solver raised a concern: In (d)(i), 'the ester which contains two carbon atoms' is ambiguous (two carbons in total, giving methyl methanoate, versus in the acid part). Also the table header has a minor inconsistency in the...; check: Temperature changed to 200 °C. Part (e) still requires multiplying a 1.5:3:1 ratio by 2, matching the original's non-integer step.

### numbers p4-465 (applicable: True, control right: True, 10 calls, $0.453)
**Original**
```
name of ion | formula of ion | mass of ion in 600 cm3 of contaminated water / mg
calcium | Ca2+ | 7.3
hydrogencarbonate | HCO3- | 11.2
iodide | I- | 25.0
magnesium | Mg2+ | 6.2
nitrate | NO3- | 0.3
 | PO4^3- | 0.1
potassium | K+ | 0.1
sodium | Na+ | 2.7
sulfate | SO4^2- | 9.0
(a) [0] Table 3.1 shows the masses of ions, in mg, present in a 600 cm3 sample of contaminated water. Answer these questions using the information from Table 3.1.
(a)(i) [1] Name the positive ion that has the highest concentration.
(a)(ii) [1] State the name of the PO4^3- ion.
(a)(iii) [2] Describe a test to identify the presence of nitrate ions, NO3-, in a sample of water. test ... test result ...
(a)(iv) [1] Calculate the mass of sodium ions, Na+, in 200 cm3 of the contaminated water. mass = ... mg
(a)(v) [1] A higher concentration of nitrate ions in river water can cause deoxygenation. State a source of a higher concentration of nitrate ions in river water.
(b) [1] A sample of water is taken from a river. The sample contains some insoluble substances. State one method of removing the insoluble substances from the water.
(c)(i) [1] The water contains harmful microbes. Suggest a source of the microbes in the water.
(c)(ii) [1] State how the water is treated so that the microbes do not cause harm to people.
(d) [1] Before the treatment in (c)(ii), the water has a bad taste and odour. State the name of a substance that is added to remove the bad taste and odour from the water.
-- mark scheme --
(a)(i) [1] calcium
(a)(ii) [1] phosphate
(a)(iii) [2] NaOH ((aq)) AND aluminium (1) | ammonia produced (1)
(a)(iv) [1] 0.9 (mg)
(a)(v) [1] fertilisers
(b) [1] sedimentation / filtration
(c)(i) [1] sewage
(c)(ii) [1] chlorination
(d) [1] carbon / graphite
```
**Variant 1: OK** (solver: concern, blind score 10/10)
**Rewritten**
```
Table 1 shows the masses of ions, in mg, present in a 801 cm^{3} sample of contaminated water.
name of ion | formula of ion | mass of ion in 801 cm^{3} of contaminated water / mg
calcium | Ca^{2+} | 4.6
hydrogencarbonate | HCO_{3}^{-} | 8.3
iodide | I^{-} | 29.0
magnesium | Mg^{2+} | 7.6
nitrate | NO_{3}^{-} | 0.4
 | PO_{4}^{3-} | 0.2
potassium | K^{+} | 0.5
sodium | Na^{+} | 4.1
sulfate | SO_{4}^{2-} | 9.0
(a) [0] Table 1 shows the masses of ions, in mg, present in a 801 cm^{3} sample of contaminated water. Answer these questions using the information from Table 1.
(a)(i) [1] Name the positive ion that has the highest concentration.
(a)(ii) [1] State the name of the PO_{4}^{3-} ion.
(a)(iii) [2] Describe a test to identify the presence of nitrate ions, NO_{3}^{-}, in a sample of water.
test
test result
(a)(iv) [1] Calculate the mass of sodium ions, Na^{+}, in 81 cm^{3} of the contaminated water.
(a)(v) [1] A higher concentration of nitrate ions in river water can cause deoxygenation. State a source of a higher concentration of nitrate ions in river water.
(b) [1] A sample of water is taken from a river. The sample contains some insoluble substances. State one method of removing the insoluble substances from the water.
(c)(i) [1] The water contains harmful microbes. Suggest a source of the microbes in the water.
(c)(ii) [1] State how the water is treated so that the microbes do not cause harm to people.
(d) [1] Before the treatment in (c)(ii), the water has a bad taste and odour. State the name of a substance that is added to remove the bad taste and odour from the water.
-- mark scheme --
(a) [0] 
(a)(i) [1] magnesium
(a)(ii) [1] phosphate
(a)(iii) [2] test: add aqueous sodium hydroxide AND aluminium (foil/powder) and warm (accept Devarda's alloy in place of aluminium) | test result: ammonia gas produced, which turns damp red litmus paper blue (ignore a description of smell only)
(a)(iv) [1] 0.41 (mg) (4.1 × 81/801 = 0.4146 mg; accept 0.4146, 0.415 or 0.4)
(a)(v) [1] fertilisers
(b) [1] sedimentation / filtration
(c)(i) [1] sewage
(c)(ii) [1] chlorination
(d) [1] carbon / graphite
```
changed: sample volume 600 cm^{3} -> 801 cm^{3}; calcium 7.3 -> 4.6 mg; hydrogencarbonate 11.2 -> 8.3 mg; iodide 25.0 -> 29.0 mg; magnesium 6.2 -> 7.6 mg; nitrate 0.3 -> 0.4 mg; phosphate 0.1 -> 0.2 mg; potassium 0.1 -> 0.5 mg; sodium 2.7 -> 4.1 mg; volume in (a)(iv) 200 -> 81 cm^{3}; highest positive ion now magnesium; (a)(iv) answer 0.9 -> 0.41 mg
notes: check: the solver raised a concern: The volume in (a)(iv) is 81 cm3 whereas the sample is 801 cm3, so the volumes are likely a typo of 80.1 cm3 or similar, and the sample volume is unusual; also (a)(i) asks for concentration but only...; check: judged harder than the original (The volume ratio 81/801 is not a simple fraction, unlike the original's 200/600 = 1/3, so the calculation is harder and a calculator is...); check: the mark scheme was corrected after review ((a)(iv) 4.1 × 81/801 = 0.4146 mg, so 0.41 is correct and the 'accept 0.4' is fine; however (a)(i) 'magnesium' is wrong...); check: the mark scheme was corrected after review ((a)(iv) 4.1 × 81/801 = 0.4146 mg, so 0.41 is correct and 'accept 0.4' is fine. However, (a)(iii) says 'accept Devarda's...)
**Variant 2: OK** (solver: agree, blind score 10/10)
**Rewritten**
```
Table 1 shows the masses of ions, in mg, present in a 431 cm^{3} sample of contaminated water.
name of ion | formula of ion | mass of ion in 431 cm^{3} of contaminated water / mg
calcium | Ca^{2+} | 11.3
hydrogencarbonate | HCO_{3}^{-} | 16.5
iodide | I^{-} | 10.0
magnesium | Mg^{2+} | 9.4
nitrate | NO_{3}^{-} | 0.2
 | PO_{4}^{3-} | 0.2
potassium | K^{+} | 0.5
sodium | Na^{+} | 2.3
sulfate | SO_{4}^{2-} | 9.0
(a) [0] Table 1 shows the masses of ions, in mg, present in a 431 cm^{3} sample of contaminated water. Answer these questions using the information from Table 1.
(a)(i) [1] Name the positive ion that has the highest concentration.
(a)(ii) [1] State the name of the PO_{4}^{3-} ion.
(a)(iii) [2] Describe a test to identify the presence of nitrate ions, NO_{3}^{-}, in a sample of water.
test
test result
(a)(iv) [1] Calculate the mass of sodium ions, Na^{+}, in 112 cm^{3} of the contaminated water.
(a)(v) [1] A higher concentration of nitrate ions in river water can cause deoxygenation. State a source of a higher concentration of nitrate ions in river water.
(b) [1] A sample of water is taken from a river. The sample contains some insoluble substances. State one method of removing the insoluble substances from the water.
(c)(i) [1] The water contains harmful microbes. Suggest a source of the microbes in the water.
(c)(ii) [1] State how the water is treated so that the microbes do not cause harm to people.
(d) [1] Before the treatment in (c)(ii), the water has a bad taste and odour. State the name of a substance that is added to remove the bad taste and odour from the water.
-- mark scheme --
(a) [0] 
(a)(i) [1] calcium
(a)(ii) [1] phosphate
(a)(iii) [2] NaOH (aq) AND aluminium (foil/powder) (1) | ammonia produced (1)
(a)(iv) [1] 0.60 (mg) (accept 0.6)
(a)(v) [1] fertilisers
(b) [1] sedimentation / filtration
(c)(i) [1] sewage
(c)(ii) [1] chlorination
(d) [1] carbon / graphite
```
changed: sample volume 600 cm^{3} -> 431 cm^{3}; calcium 7.3 -> 11.3 mg; hydrogencarbonate 11.2 -> 16.5 mg; iodide 25.0 -> 10.0 mg; magnesium 6.2 -> 9.4 mg; nitrate 0.3 -> 0.2 mg; phosphate 0.1 -> 0.2 mg; potassium 0.1 -> 0.5 mg; sodium 2.7 -> 2.3 mg; volume in (a)(iv) 200 -> 112 cm^{3}; (a)(iv) answer 0.9 -> 0.60 mg
notes: check: judged harder than the original (The volume ratio 112/431 is not a simple fraction, unlike the original's 200/600 = 1/3, so the calculation is harder and a calculator is...)

### numbers p4-478 (applicable: True, control right: True, 6 calls, $0.366)
**Original**
```
A student prepares a sample of the insoluble salt barium sulfate, BaSO4.
The student adds aqueous sodium sulfate, Na2SO4(aq), to aqueous barium chloride, BaCl2(aq).

The student carries out the following steps.

step 1 Dissolve 0.100 moles of solid BaCl2 in 100 cm3 of distilled water in a beaker to form BaCl2(aq).
step 2 Add an aqueous solution which contains 0.100 moles of Na2SO4(aq) to the beaker containing the BaCl2(aq) from step 1.
step 3 Stir the mixture and then filter it.
step 4 Dry the solid left in the filter paper.
(a) [2] Complete the symbol equation for the reaction. Include state symbols.

BaCl2(aq) + Na2SO4(aq) → BaSO4(......) + ........................(......)
(b) [2] Calculate the mass of solid BaCl2 dissolved in step 1.

mass = .............................. g
(c) [1] The concentration of Na2SO4(aq) in step 2 is 1.25 mol/dm3.

Calculate the volume, in cm3, of 1.25 mol/dm3 Na2SO4(aq) added in step 2 which contains 0.100 moles of Na2SO4.

volume = .............................. cm3
(d) [1] State the colour of the solid formed in step 2.
(e) [1] The mixture is filtered in step 3.

State the general term given to a solid left in the filter paper after filtration.
(f) [2] The actual mass of dry BaSO4 collected in step 4 is greater than the expected mass. This is because the student should do an additional step between step 3 and step 4.

Suggest what the student should do in this additional step, and explain why the actual mass collected is greater than the expected mass.
(g) [1] State the name of this method of salt preparation.
(h) [3] State the name of a different:
- barium salt that can be used in place of BaCl2
- sulfate salt that can be used in place of Na2SO4
- barium salt that can be made by this method.
-- mark scheme --
(a) [2] → BaSO4(s) + 2NaCl(aq) | M1 2NaCl (only) | M2 (s) and (aq)
(b) [2] M1 Mr BaCl2 = 208 | M2 208 × 0.1 = 20.8
(c) [1] 0.100 ÷ 1.25 (× 1000) = 80 (cm3)
(d) [1] white
(e) [1] residue
(f) [2] M1 rinsing the residue (with water) | M2 (mass was greater) because (dry) residue contains solid sodium chloride / NaCl adds to the mass (of residue)
(g) [1] precipitation
(h) [3] M1 named soluble barium salt other than barium chloride e.g. (barium) nitrate | M2 named soluble sulfate salt other than sodium sulphate e.g. potassium (sulfate) / ammonium (sulfate) | M3 named insoluble barium salt other than barium sulfate e.g. (barium) carbonate
```
**Variant 1: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
A student prepares a sample of the insoluble salt barium sulfate, BaSO_{4}.
The student adds aqueous sodium sulfate, Na_{2}SO_{4}(aq), to aqueous barium chloride, BaCl_{2}(aq).

The student carries out the following steps.

step 1 Dissolve 0.200 moles of solid BaCl_{2} in 142 cm^{3} of distilled water in a beaker to form BaCl_{2}(aq).
step 2 Add an aqueous solution which contains 0.200 moles of Na_{2}SO_{4}(aq) to the beaker containing the BaCl_{2}(aq) from step 1.
step 3 Stir the mixture and then filter it.
step 4 Dry the solid left in the filter paper.
(a) [2] Complete the symbol equation for the reaction. Include state symbols.

BaCl_{2}(aq) + Na_{2}SO_{4}(aq) → BaSO_{4}(......) + ........................(......)
(b) [2] Calculate the mass of solid BaCl_{2} dissolved in step 1.
(c) [1] The concentration of Na_{2}SO_{4}(aq) in step 2 is 1.83 mol/dm^{3}.

Calculate the volume, in cm^{3}, of 1.83 mol/dm^{3} Na_{2}SO_{4}(aq) added in step 2 which contains 0.200 moles of Na_{2}SO_{4}.
(d) [1] State the colour of the solid formed in step 2.
(e) [1] The mixture is filtered in step 3.

State the general term given to a solid left in the filter paper after filtration.
(f) [2] The actual mass of dry BaSO_{4} collected in step 4 is greater than the expected mass. This is because the student should do an additional step between step 3 and step 4.

Suggest what the student should do in this additional step, and explain why the actual mass collected is greater than the expected mass.
(g) [1] State the name of this method of salt preparation.
(h) [3] State the name of a different:
- barium salt that can be used in place of BaCl_{2}
- sulfate salt that can be used in place of Na_{2}SO_{4}
- barium salt that can be made by this method.
-- mark scheme --
(a) [2] M1 2NaCl (only) | M2 (s) and (aq) (for BaSO_{4} and NaCl respectively)
(b) [2] M1 M_{r} BaCl_{2} = 208 | M2 208 × 0.2 = 41.6 (g) (ecf from M1)
(c) [1] 0.200 ÷ 1.83 (× 1000) = 109 (cm^{3}) (accept 109.3)
(d) [1] white
(e) [1] residue
(f) [2] M1 rinsing the residue (with water) | M2 (mass was greater) because (dry) residue contains solid sodium chloride / NaCl adds to the mass (of residue)
(g) [1] precipitation
(h) [3] M1 named soluble barium salt other than barium chloride e.g. (barium) nitrate | M2 named soluble sulfate salt other than sodium sulfate e.g. potassium (sulfate) / ammonium (sulfate) | M3 named insoluble barium salt other than barium sulfate e.g. (barium) carbonate
```
changed: moles of BaCl_{2} 0.100 -> 0.200; moles of Na_{2}SO_{4} 0.100 -> 0.200; volume of water 100 cm^{3} -> 142 cm^{3}; concentration of Na_{2}SO_{4} 1.25 -> 1.83 mol/dm^{3}; answers: mass 20.8 g -> 41.6 g; volume 80 cm^{3} -> 109 cm^{3}; step numbers and formulae unchanged because they are not measured inputs
**Variant 2: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
A student prepares a sample of the insoluble salt barium sulfate, BaSO_{4}.
The student adds aqueous sodium sulfate, Na_{2}SO_{4}(aq), to aqueous barium chloride, BaCl_{2}(aq).

The student carries out the following steps.

step 1 Dissolve 0.120 moles of solid BaCl_{2} in 78 cm^{3} of distilled water in a beaker to form BaCl_{2}(aq).
step 2 Add an aqueous solution which contains 0.120 moles of Na_{2}SO_{4}(aq) to the beaker containing the BaCl_{2}(aq) from step 1.
step 3 Stir the mixture and then filter it.
step 4 Dry the solid left in the filter paper.
(a) [2] Complete the symbol equation for the reaction. Include state symbols.

BaCl_{2}(aq) + Na_{2}SO_{4}(aq) → BaSO_{4}(......) + ........................(......)
(b) [2] Calculate the mass of solid BaCl_{2} dissolved in step 1.
(c) [1] The concentration of Na_{2}SO_{4}(aq) in step 2 is 1.97 mol/dm^{3}.

Calculate the volume, in cm^{3}, of 1.97 mol/dm^{3} Na_{2}SO_{4}(aq) added in step 2 which contains 0.120 moles of Na_{2}SO_{4}.
(d) [1] State the colour of the solid formed in step 2.
(e) [1] The mixture is filtered in step 3.

State the general term given to a solid left in the filter paper after filtration.
(f) [2] The actual mass of dry BaSO_{4} collected in step 4 is greater than the expected mass. This is because the student should do an additional step between step 3 and step 4.

Suggest what the student should do in this additional step, and explain why the actual mass collected is greater than the expected mass.
(g) [1] State the name of this method of salt preparation.
(h) [3] State the name of a different:
- barium salt that can be used in place of BaCl_{2}
- sulfate salt that can be used in place of Na_{2}SO_{4}
- barium salt that can be made by this method.
-- mark scheme --
(a) [2] M1 2NaCl (only) | M2 (s) and (aq) (for BaSO_{4} and NaCl respectively)
(b) [2] M1 M_{r} BaCl_{2} = 208 | M2 208 × 0.120 = 25.0 (g) (24.96 accepted) (ecf from M1)
(c) [1] 0.120 ÷ 1.97 (× 1000) = 60.9 (cm^{3}) (accept 61)
(d) [1] white
(e) [1] residue
(f) [2] M1 rinsing the residue (with water) | M2 (mass was greater) because (dry) residue contains solid sodium chloride / NaCl adds to the mass (of residue)
(g) [1] precipitation
(h) [3] M1 named soluble barium salt other than barium chloride e.g. (barium) nitrate | M2 named soluble sulfate salt other than sodium sulfate e.g. potassium (sulfate) / ammonium (sulfate) | M3 named insoluble barium salt other than barium sulfate e.g. (barium) carbonate
```
changed: moles of BaCl_{2} 0.100 -> 0.120 (0.2 would not dissolve in 78 cm^{3} water); moles of Na_{2}SO_{4} 0.100 -> 0.120; volume of water 100 cm^{3} -> 78 cm^{3}; concentration of Na_{2}SO_{4} 1.25 -> 1.97 mol/dm^{3}; answers: mass 20.8 g -> 25.0 g; volume 80 cm^{3} -> 60.9 cm^{3}; step numbers and formulae unchanged because they are not measured inputs
notes: check: The 25.0 g answer in (b) is rounded from 24.96 g, and the scheme accepts both. Ignore this if you want only one answer.
