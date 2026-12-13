# Make alternatives, phase 2 pilot (chemistry-p2, 42 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.56** (177,279 tokens in, 48,631 out, 86 calls) in 6.5 minutes.

## numbers

- Questions tried: 42; the AI judged 26 applicable (not applicable: {'Qualitative apparatus-choice question; options are apparatus descriptions, not s': 1, 'Neutron count depends on isotope symbol; numbers are nuclide data, not measured ': 1, 'Only data-book relative atomic masses are used; no measured input values exist t': 1, 'Qualitative counting question from the formula; no measured input values that ca': 1, 'The only numbers are relative atomic masses (data-book constants); there is no m': 1, 'The only numbers are the formula mass and standard atomic masses; changing the f': 1, 'Question has no measured input values to change; the only number is in the molec': 1, 'Options are apparatus descriptions, not plain numeric values; qualitative questi': 1, 'Only data-book relative atomic masses are used; there are no measured input valu': 1, 'Not a calculation; it asks which temperature lies between melting and boiling po': 1, 'Qualitative question about counting structural isomers; no measured input values': 1, 'Only numbers are the given formula mass and 100 g; answer depends on data-book a': 1, 'The only numbers are data-book-style bond energy and a 1.0 mol amount tied to fo': 1, 'No measured input values to change; only data-book relative atomic masses are us': 1, 'Qualitative question about homologous series; no measured input values to change': 1}).
- Variants written (excluding spares): 59; passed every check: **51**; solver agreed: 50; solver-uncertain (it got the original wrong): 1; questions where the solver got the original wrong: 1.
- Questions with at least one good variant: 26 of 26.
- Cost: US$0.560 (about US$0.013 per question).
- Reasons variants failed:
  - 2 x solver: Options A-D are listed twice in the question text, though this does not change the answer.
  - 2 x solver: Conditions not stated; assumes room temperature and pressure (24 dm³/mol).
  - 2 x duplicate of another variant
  - 2 x no quantity changed by at least 10%

## Every question

### numbers q209 (applicable: True, control right: True, $0.035)
**Original**
```
2.56 g of a metal oxide, MO_{2}, is reduced to 1.92 g of the metal, M.

What is the relative atomic mass of M?
A  48
B  96
C  128
D  192
answer B
```
**Variant 1: OK** (solver: agree)
```
3.60 g of a metal oxide, MO_{2}, is reduced to 2.80 g of the metal, M.

What is the relative atomic mass of M?
A  56
B  112
C  144
D  224
answer B
expression: mm/((mo-mm)/32)   mo: 2.56 -> 3.6 g, mm: 1.92 -> 2.8 g
```
**Variant 2: OK** (solver: agree)
```
1.38 g of a metal oxide, MO_{2}, is reduced to 0.90 g of the metal, M.

What is the relative atomic mass of M?
A  30
B  60
C  92
D  120
answer B
expression: mm/((mo-mm)/32)   mo: 2.56 -> 1.38 g, mm: 1.92 -> 0.9 g
notes: check: corrected after the checks found: the expression gives 60 for the new values, but the correct option shows 120
```

### numbers q249 (applicable: True, control right: True, $0.052)
**Original**
```
Chlorine gas will react with iron metal.

Exactly 21.3 g of chlorine reacts with 11.2 g of iron.

How many iron atoms react with 30 molecules of chlorine?
A  10
B  15
C  20
D  30
answer C
```
**Variant 1: FAILED: solver: Options A-D are listed twice in the question text, though this does not change the answer.** (solver: problem)
```
Chlorine gas will react with iron metal.

Exactly 42.6 g of chlorine reacts with 22.4 g of iron.

How many iron atoms react with 36 molecules of chlorine?
A  12
B  18
C  24
D  36
A  12
B  18
C  24
D  36
answer C
expression: n_Cl*(m_Fe/56)/(m_Cl/71)   m_Cl: 21.3 -> 42.6 g, m_Fe: 11.2 -> 22.4 g, n_Cl: 30 -> 36 
notes: check: corrected after the checks found: the old value 30 of n_Cl is still in the stem
```
**Variant 2: FAILED: solver: Options A-D are listed twice in the question text, though this does not change the answer.** (solver: problem)
```
Chlorine gas will react with iron metal.

Exactly 42.6 g of chlorine reacts with 22.4 g of iron.

How many iron atoms react with 12 molecules of chlorine?
A  4
B  6
C  8
D  12
A  4
B  6
C  8
D  12
answer C
expression: n_Cl*(m_Fe/56)/(m_Cl/71)   m_Cl: 21.3 -> 42.6 g, m_Fe: 11.2 -> 22.4 g, n_Cl: 30 -> 12 
notes: check: corrected after the checks found: the old value 30 of n_Cl is still in the stem
```
**Variant 3: OK** (solver: agree)
```
Chlorine gas will react with iron metal.

Exactly 42.6 g of chlorine reacts with 22.4 g of iron.

How many iron atoms react with 60 molecules of chlorine?
A  20
B  30
C  40
D  60
answer C
expression: N*(mFe/56)/(mCl/71)   mCl: 21.3 -> 42.6 g, mFe: 11.2 -> 22.4 g, N: 30 -> 60 molecules
```
**Variant 4: OK** (solver: agree)
```
Chlorine gas will react with iron metal.

Exactly 10.65 g of chlorine reacts with 5.6 g of iron.

How many iron atoms react with 90 molecules of chlorine?
A  30
B  45
C  60
D  90
answer C
expression: N*(mFe/56)/(mCl/71)   mCl: 21.3 -> 10.65 g, mFe: 11.2 -> 5.6 g, N: 30 -> 90 molecules
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
Chlorine gas will react with iron metal.

Exactly 31.95 g of chlorine reacts with 16.8 g of iron.

How many iron atoms react with 120 molecules of chlorine?
A  40
B  60
C  80
D  120
answer C
expression: N*(mFe/56)/(mCl/71)   mCl: 21.3 -> 31.95 g, mFe: 11.2 -> 16.8 g, N: 30 -> 120 molecules
```

### numbers q317 (applicable: True, control right: False, $0.016)
**Original**
```
How much hydrogen is needed to react completely with 0.02 moles of butene to make butane?
A  0.24 dm^{3}
B  0.48 dm^{3}
C  0.96 dm^{3}
D  1.20 dm^{3}
answer B
```
**Variant 1: FAILED: solver: Conditions not stated; assumes room temperature and pressure (24 dm³/mol).** (solver: problem)
```
How much hydrogen is needed to react completely with 0.05 moles of butene to make butane?
A  0.60 dm^{3}
B  1.20 dm^{3}
C  2.40 dm^{3}
D  3.00 dm^{3}
answer B
expression: n*24   n: 0.02 -> 0.05 moles
```
**Variant 2: FAILED: solver: Conditions not stated; assumes room temperature and pressure (24 dm³/mol).** (solver: problem)
```
How much hydrogen is needed to react completely with 0.04 moles of butene to make butane?
A  0.48 dm^{3}
B  0.96 dm^{3}
C  1.92 dm^{3}
D  2.40 dm^{3}
answer B
expression: n*24   n: 0.02 -> 0.04 moles
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
How much hydrogen, measured at room temperature and pressure, is needed to react completely with 0.05 moles of butene to make butane?
A  0.60 dm^{3}
B  1.20 dm^{3}
C  2.40 dm^{3}
D  3.00 dm^{3}
answer B
expression: n*24   n: 0.02 -> 0.05 moles
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
How much hydrogen, measured at room temperature and pressure, is needed to react completely with 0.04 moles of butene to make butane?
A  0.48 dm^{3}
B  0.96 dm^{3}
C  1.92 dm^{3}
D  2.40 dm^{3}
answer B
expression: n*24   n: 0.02 -> 0.04 moles
```
**Variant 5: OK** (solver: uncertain)
```
How much hydrogen, measured at room temperature and pressure, is needed to react completely with 0.075 moles of butene to make butane?
A  0.90 dm^{3}
B  1.80 dm^{3}
C  3.60 dm^{3}
D  4.50 dm^{3}
answer B
expression: n*24   n: 0.02 -> 0.075 moles
```

### numbers q446 (applicable: True, control right: True, $0.008)
**Original**
```
The equation for the reaction of iron(III) oxide with carbon monoxide is shown.

Fe_{2}O_{3}(s) + 3CO(g) → 2Fe(s) + 3CO_{2}(g)

What is the maximum mass of iron that can be made from 480 g of iron(III) oxide?
A  56 g
B  112 g
C  168 g
D  336 g
answer D
```
**Variant 1: OK** (solver: agree)
```
The equation for the reaction of iron(III) oxide with carbon monoxide is shown.

Fe_{2}O_{3}(s) + 3CO(g) → 2Fe(s) + 3CO_{2}(g)

What is the maximum mass of iron that can be made from 640 g of iron(III) oxide?
A  112 g
B  224 g
C  336 g
D  448 g
answer D
expression: m/160*2*56   m: 480 -> 640 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction of iron(III) oxide with carbon monoxide is shown.

Fe_{2}O_{3}(s) + 3CO(g) → 2Fe(s) + 3CO_{2}(g)

What is the maximum mass of iron that can be made from 800 g of iron(III) oxide?
A  140 g
B  280 g
C  350 g
D  560 g
answer D
expression: m/160*2*56   m: 480 -> 800 g
```

### numbers q489 (applicable: True, control right: True, $0.017)
**Original**
```
The equation for the reaction of sodium with water is shown.

2Na + 2H_{2}O → 2NaOH + H_{2}

What is the volume of hydrogen gas, measured at r.t.p., produced when 18.4 g of sodium reacts with excess water?
A  9.6 dm^{3}
B  15.0 dm^{3}
C  19.2 dm^{3}
D  30.0 dm^{3}
answer A
```
**Variant 1: OK** (solver: agree)
```
The equation for the reaction of sodium with water is shown.

2Na + 2H_{2}O → 2NaOH + H_{2}

What is the volume of hydrogen gas, measured at r.t.p., produced when 13.8 g of sodium reacts with excess water?
A  7.2 dm^{3}
B  14.4 dm^{3}
C  20.0 dm^{3}
D  40.0 dm^{3}
answer A
expression: 0.5*m/23*24   m: 18.4 -> 13.8 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction of sodium with water is shown.

2Na + 2H_{2}O → 2NaOH + H_{2}

What is the volume of hydrogen gas, measured at r.t.p., produced when 11.5 g of sodium reacts with excess water?
A  6.0 dm^{3}
B  12.0 dm^{3}
C  24.0 dm^{3}
D  48.0 dm^{3}
answer A
expression: 0.5*m/23*24   m: 18.4 -> 11.5 g
```

### numbers q533 (applicable: True, control right: True, $0.014)
**Original**
```
What is the concentration of the solution when 31.8 g of sodium carbonate, Na_{2}CO_{3}, is dissolved in water to make a solution of 250 cm^{3}?
A  0.075 mol/dm^{3}
B  0.30 mol/dm^{3}
C  1.2 mol/dm^{3}
D  1.5 mol/dm^{3}
answer C
```
**Variant 1: OK** (solver: agree)
```
What is the concentration of the solution when 21.2 g of sodium carbonate, Na_{2}CO_{3}, is dissolved in water to make a solution of 500 cm^{3}?
A  0.10 mol/dm^{3}
B  0.20 mol/dm^{3}
C  0.40 mol/dm^{3}
D  0.60 mol/dm^{3}
answer C
expression: m/106/(V/1000)   m: 31.8 -> 21.2 g, V: 250 -> 500 cm^{3}
```
**Variant 2: OK** (solver: agree)
```
What is the concentration of the solution when 53.0 g of sodium carbonate, Na_{2}CO_{3}, is dissolved in water to make a solution of 200 cm^{3}?
A  0.10 mol/dm^{3}
B  0.50 mol/dm^{3}
C  2.5 mol/dm^{3}
D  3.0 mol/dm^{3}
answer C
expression: m/106/(V/1000)   m: 31.8 -> 53 g, V: 250 -> 200 cm^{3}
```

### numbers q564 (applicable: False, control right: None, $0.001)
**Original**
```
Which piece of apparatus is used to measure exactly 5.00 cm^{3} of a liquid?
A  5 cm^{3} beaker
B  10 cm^{3} measuring cylinder
C  25 cm^{3} pipette
D  50 cm^{3} burette
answer D
```
Not applicable: Qualitative apparatus-choice question; options are apparatus descriptions, not single numeric answers from a calculation.

### numbers q769 (applicable: True, control right: True, $0.011)
**Original**
```
The equation for the reaction between aqueous lead(II) nitrate and aqueous sodium chloride is shown.

Pb(NO_{3})_{2}(aq) + 2NaCl(aq) → PbCl_{2}(s) + 2NaNO_{3}(aq)

If 100 cm^{3} of aqueous lead(II) nitrate of concentration 0.1 mol/dm^{3} is reacted with an excess of aqueous sodium chloride, which mass of lead(II) chloride is obtained?
A  1.16 g
B  2.42 g
C  2.78 g
D  3.31 g
answer C
```
**Variant 1: OK** (solver: agree)
```
The equation for the reaction between aqueous lead(II) nitrate and aqueous sodium chloride is shown.

Pb(NO_{3})_{2}(aq) + 2NaCl(aq) → PbCl_{2}(s) + 2NaNO_{3}(aq)

If 150 cm^{3} of aqueous lead(II) nitrate of concentration 0.2 mol/dm^{3} is reacted with an excess of aqueous sodium chloride, which mass of lead(II) chloride is obtained?
A  4.17 g
B  6.95 g
C  8.34 g
D  12.4 g
answer C
expression: V/1000*c*278   V: 100 -> 150 cm^{3}, c: 0.1 -> 0.2 mol/dm^{3}
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction between aqueous lead(II) nitrate and aqueous sodium chloride is shown.

Pb(NO_{3})_{2}(aq) + 2NaCl(aq) → PbCl_{2}(s) + 2NaNO_{3}(aq)

If 50 cm^{3} of aqueous lead(II) nitrate of concentration 0.3 mol/dm^{3} is reacted with an excess of aqueous sodium chloride, which mass of lead(II) chloride is obtained?
A  2.09 g
B  3.42 g
C  4.17 g
D  5.56 g
answer C
expression: V/1000*c*278   V: 100 -> 50 cm^{3}, c: 0.1 -> 0.3 mol/dm^{3}
```

### numbers q924 (applicable: False, control right: None, $0.001)
**Original**
```
How many neutrons are present in one atom of ^{35}_{17}Cl?
A  17
B  18
C  35
D  52
answer B
```
Not applicable: Neutron count depends on isotope symbol; numbers are nuclide data, not measured inputs to change, so no valid variants.

### numbers q929 (applicable: False, control right: None, $0.001)
**Original**
```
What is the relative formula mass of ammonium sulfate, (NH_{4})_{2}SO_{4}?
A  63
B  114
C  118
D  132
answer D
```
Not applicable: Only data-book relative atomic masses are used; no measured input values exist to change.

### numbers q957 (applicable: False, control right: None, $0.001)
**Original**
```
What is the total number of shared electrons in ethane, C_{2}H_{6}?
A  6
B  7
C  12
D  14
answer D
```
Not applicable: Qualitative counting question from the formula; no measured input values that can be changed.

### numbers q1089 (applicable: True, control right: True, $0.009)
**Original**
```
The equation for the reaction between hydrogen sulfide, H_{2}S, and oxygen is shown.

2H_{2}S + 3O_{2} → 2SO_{2} + 2H_{2}O

Which mass of oxygen is required to react with 5.1 g of hydrogen sulfide?
A  2.4 g
B  4.8 g
C  7.2 g
D  14.4 g
answer C
```
**Variant 1: OK** (solver: agree)
```
The equation for the reaction between hydrogen sulfide, H_{2}S, and oxygen is shown.

2H_{2}S + 3O_{2} → 2SO_{2} + 2H_{2}O

Which mass of oxygen is required to react with 6.8 g of hydrogen sulfide?
A  3.2 g
B  6.4 g
C  9.6 g
D  19.2 g
answer C
expression: m/34*1.5*32   m: 5.1 -> 6.8 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction between hydrogen sulfide, H_{2}S, and oxygen is shown.

2H_{2}S + 3O_{2} → 2SO_{2} + 2H_{2}O

Which mass of oxygen is required to react with 3.4 g of hydrogen sulfide?
A  1.6 g
B  3.2 g
C  4.8 g
D  9.6 g
answer C
expression: m/34*1.5*32   m: 5.1 -> 3.4 g
```

### numbers q1208 (applicable: False, control right: None, $0.001)
**Original**
```
What is the relative formula mass of ammonium nitrate, NH_{4}NO_{3}?
A  80
B  108
C  122
D  150
answer A
```
Not applicable: The only numbers are relative atomic masses (data-book constants); there is no measured input to change.

### numbers q1328 (applicable: True, control right: True, $0.013)
**Original**
```
Heating iron sulfide, FeS_{2}, in air produces sulfur dioxide.

4FeS_{2} + 11O_{2} → 2Fe_{2}O_{3} + 8SO_{2}

What is the maximum mass of sulfur dioxide produced from 120 kg of iron sulfide?
A  64 kg
B  128 kg
C  240 kg
D  512 kg
answer B
```
**Variant 1: OK** (solver: agree)
```
Heating iron sulfide, FeS_{2}, in air produces sulfur dioxide.

4FeS_{2} + 11O_{2} → 2Fe_{2}O_{3} + 8SO_{2}

What is the maximum mass of sulfur dioxide produced from 180 kg of iron sulfide?
A  96 kg
B  192 kg
C  360 kg
D  768 kg
answer B
expression: m/120*2*64   m: 120 -> 180 kg
```
**Variant 2: OK** (solver: agree)
```
Heating iron sulfide, FeS_{2}, in air produces sulfur dioxide.

4FeS_{2} + 11O_{2} → 2Fe_{2}O_{3} + 8SO_{2}

What is the maximum mass of sulfur dioxide produced from 150 kg of iron sulfide?
A  80 kg
B  160 kg
C  300 kg
D  640 kg
answer B
expression: m/120*2*64   m: 120 -> 150 kg
```

### numbers q1448 (applicable: True, control right: True, $0.006)
**Original**
```
The equation for the combustion of methane is shown.

CH_{4} + 2O_{2} → CO_{2} + 2H_{2}O

Which mass of methane produces 36 g of water?
A  16 g
B  18 g
C  32 g
D  64 g
answer A
```
**Variant 1: OK** (solver: agree)
```
The equation for the combustion of methane is shown.

CH_{4} + 2O_{2} → CO_{2} + 2H_{2}O

Which mass of methane produces 54 g of water?
A  24 g
B  27 g
C  48 g
D  96 g
answer A
expression: m/36*16   m: 36 -> 54 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the combustion of methane is shown.

CH_{4} + 2O_{2} → CO_{2} + 2H_{2}O

Which mass of methane produces 90 g of water?
A  40 g
B  45 g
C  80 g
D  160 g
answer A
expression: m/36*16   m: 36 -> 90 g
```

### numbers q1475 (applicable: True, control right: True, $0.006)
**Original**
```
What is the approximate volume of nitrogen in 200 cm^{3} of air?
A  20 cm^{3}
B  40 cm^{3}
C  80 cm^{3}
D  160 cm^{3}
answer D
```
**Variant 1: OK** (solver: agree)
```
What is the approximate volume of nitrogen in 300 cm^{3} of air?
A  30 cm^{3}
B  60 cm^{3}
C  120 cm^{3}
D  240 cm^{3}
answer D
expression: 0.8*V   V: 200 -> 300 cm^{3}
```
**Variant 2: OK** (solver: agree)
```
What is the approximate volume of nitrogen in 500 cm^{3} of air?
A  50 cm^{3}
B  100 cm^{3}
C  200 cm^{3}
D  400 cm^{3}
answer D
expression: 0.8*V   V: 200 -> 500 cm^{3}
```

### numbers q1489 (applicable: False, control right: None, $0.001)
**Original**
```
The formula of a compound containing element X is Na_{2}X_{2}O_{3}.

The relative formula mass of the compound is 158.

What is the relative atomic mass of X?
A  32
B  59.5
C  64
D  119
answer A
```
Not applicable: The only numbers are the formula mass and standard atomic masses; changing the formula mass would give an unrealistic element, and the options are tied to data-book values.

### numbers q1634 (applicable: False, control right: None, $0.001)
**Original**
```
What is the total number of covalent bonds in a molecule of butane, C_{4}H_{10}?
A  3
B  10
C  13
D  14
answer C
```
Not applicable: Question has no measured input values to change; the only number is in the molecular formula, so no numeric variants are possible.

### numbers q1650 (applicable: True, control right: True, $0.027)
**Original**
```
1.0 mol of silver nitrate, AgNO_{3}, contains 1.2 × 10^{24} ions.

How many ions are there in 0.25 mol of iron(III) oxide, Fe_{2}O_{3}?
A  1.5 × 10^{23}
B  3.0 × 10^{23}
C  7.5 × 10^{23}
D  3.0 × 10^{24}
answer C
```
**Variant 1: OK** (solver: agree)
```
2.0 mol of silver nitrate, AgNO_{3}, contains 2.4 × 10^{24} ions.

How many ions are there in 0.40 mol of iron(III) oxide, Fe_{2}O_{3}?
A  2.4 × 10^{23}
B  4.8 × 10^{23}
C  1.2 × 10^{24}
D  2.4 × 10^{24}
answer C
expression: n*5*N/(2*m1)   m1: 1 -> 2 mol, N: 1.2e+24 -> 2.4e+24 ions, n: 0.25 -> 0.4 mol
```
**Variant 2: OK** (solver: agree)
```
3.0 mol of silver nitrate, AgNO_{3}, contains 3.6 × 10^{24} ions.

How many ions are there in 0.60 mol of iron(III) oxide, Fe_{2}O_{3}?
A  3.6 × 10^{23}
B  7.2 × 10^{23}
C  1.8 × 10^{24}
D  3.6 × 10^{24}
answer C
expression: n*5*N/(2*m1)   m1: 1 -> 3 mol, N: 1.2e+24 -> 3.6e+24 ions, n: 0.25 -> 0.6 mol
```

### numbers q1769 (applicable: True, control right: True, $0.008)
**Original**
```
The equation for the reaction between magnesium and dilute hydrochloric acid is shown.

Mg + 2HCl → MgCl_{2} + H_{2}

Which mass of magnesium chloride is formed when 48.0 g of magnesium completely reacts with excess dilute hydrochloric acid?
A  23.8 g
B  47.5 g
C  95.0 g
D  190 g
answer D
```
**Variant 1: OK** (solver: agree)
```
The equation for the reaction between magnesium and dilute hydrochloric acid is shown.

Mg + 2HCl → MgCl_{2} + H_{2}

Which mass of magnesium chloride is formed when 36.0 g of magnesium completely reacts with excess dilute hydrochloric acid?
A  17.8 g
B  35.6 g
C  71.3 g
D  142.5 g
answer D
expression: m/24*95   m: 48 -> 36 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction between magnesium and dilute hydrochloric acid is shown.

Mg + 2HCl → MgCl_{2} + H_{2}

Which mass of magnesium chloride is formed when 60.0 g of magnesium completely reacts with excess dilute hydrochloric acid?
A  29.7 g
B  59.4 g
C  118.8 g
D  237.5 g
answer D
expression: m/24*95   m: 48 -> 60 g
```

### numbers q1839 (applicable: False, control right: None, $0.001)
**Original**
```
Which piece of apparatus is used to measure exactly 21.4 cm^{3} of water?
A  a 25 cm^{3} beaker
B  a 25 cm^{3} pipette
C  a 50 cm^{3} burette
D  a 50 cm^{3} measuring cylinder
answer C
```
Not applicable: Options are apparatus descriptions, not plain numeric values; qualitative question.

### numbers q1890 (applicable: True, control right: True, $0.023)
**Original**
```
When heated, copper(II) oxide, CuO, reacts with ammonia, NH_{3}.

3CuO + 2NH_{3} → 3Cu + N_{2} + 3H_{2}O

8.5 g of ammonia reacts with an excess of copper(II) oxide to produce 26.4 g of copper.

What is the percentage yield of copper in this reaction?
A  27.5%
B  32.2%
C  55.0%
D  82.5%
answer C
```
**Variant 1: OK** (solver: agree)
```
When heated, copper(II) oxide, CuO, reacts with ammonia, NH_{3}.

3CuO + 2NH_{3} → 3Cu + N_{2} + 3H_{2}O

6.8 g of ammonia reacts with an excess of copper(II) oxide to produce 19.2 g of copper.

What is the percentage yield of copper in this reaction?
A  25.0%
B  26.5%
C  50.0%
D  75.0%
answer C
expression: 100*mCu/(1.5*mNH3/17*64)   mNH3: 8.5 -> 6.8 g, mCu: 26.4 -> 19.2 g
```
**Variant 2: OK** (solver: agree)
```
When heated, copper(II) oxide, CuO, reacts with ammonia, NH_{3}.

3CuO + 2NH_{3} → 3Cu + N_{2} + 3H_{2}O

10.2 g of ammonia reacts with an excess of copper(II) oxide to produce 34.56 g of copper.

What is the percentage yield of copper in this reaction?
A  30.0%
B  37.7%
C  60.0%
D  90.0%
answer C
expression: 100*mCu/(1.5*mNH3/17*64)   mNH3: 8.5 -> 10.2 g, mCu: 26.4 -> 34.56 g
```

### numbers q1895 (applicable: True, control right: True, $0.037)
**Original**
```
The reaction between hydrogen and oxygen releases 486 kJ/mol of energy.

2H_{2}(g) + O_{2}(g) → 2H_{2}O(g)

The bond energy of H–H is 436 kJ/mol and that of H–O is 464 kJ/mol.

What is the bond energy of O=O?
A  430 kJ/mol
B  458 kJ/mol
C  498 kJ/mol
D  984 kJ/mol
answer C
```
**Variant 1: OK** (solver: agree)
```
The reaction between hydrogen and oxygen releases 540 kJ/mol of energy.

2H_{2}(g) + O_{2}(g) → 2H_{2}O(g)

The bond energy of H–H is 436 kJ/mol and that of H–O is 464 kJ/mol.

What is the bond energy of O=O?
A  420 kJ/mol
B  432 kJ/mol
C  444 kJ/mol
D  984 kJ/mol
answer C
expression: 4*464-2*436-E   E: 486 -> 540 kJ/mol
```
**Variant 2: OK** (solver: agree)
```
The reaction between hydrogen and oxygen releases 540 kJ/mol of energy.

2H_{2}(g) + O_{2}(g) → 2H_{2}O(g)

The bond energy of H–H is 480 kJ/mol and that of H–O is 520 kJ/mol.

What is the bond energy of O=O?
A  520 kJ/mol
B  560 kJ/mol
C  580 kJ/mol
D  1120 kJ/mol
answer C
expression: 4*HO-2*HH-E   E: 486 -> 540 kJ/mol, HH: 436 -> 480 kJ/mol, HO: 464 -> 520 kJ/mol
notes: check: corrected after the checks found: no quantity changed by at least 10%; check: H–H bond energy of 480 kJ/mol is too high; real value is 436.
```

### numbers q1967 (applicable: True, control right: True, $0.018)
**Original**
```
The equation for the reaction of iron(III) oxide with carbon monoxide is shown.

Fe_{2}O_{3} + 3CO → 2Fe + 3CO_{2}

What is the percentage yield of iron when 16.8 g of carbon monoxide reacts completely with iron(III) oxide to form 8.96 g of iron?
A  26.7%
B  40.0%
C  53.3%
D  80.0%
answer B
```
**Variant 1: OK** (solver: agree)
```
The equation for the reaction of iron(III) oxide with carbon monoxide is shown.

Fe_{2}O_{3} + 3CO → 2Fe + 3CO_{2}

What is the percentage yield of iron when 8.4 g of carbon monoxide reacts completely with iron(III) oxide to form 3.36 g of iron?
A  20.0%
B  30.0%
C  40.0%
D  60.0%
answer B
expression: m_Fe/(m_CO/28*2/3*56)*100   m_CO: 16.8 -> 8.4 g, m_Fe: 8.96 -> 3.36 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction of iron(III) oxide with carbon monoxide is shown.

Fe_{2}O_{3} + 3CO → 2Fe + 3CO_{2}

What is the percentage yield of iron when 33.6 g of carbon monoxide reacts completely with iron(III) oxide to form 15.68 g of iron?
A  23.3%
B  35.0%
C  46.7%
D  70.0%
answer B
expression: m_Fe/(m_CO/28*2/3*56)*100   m_CO: 16.8 -> 33.6 g, m_Fe: 8.96 -> 15.68 g
```

### numbers q1968 (applicable: True, control right: True, $0.054)
**Original**
```
What is the volume of 14.5 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  96.0 cm^{3}
B  6.0 cm^{3}
C  96.0 dm^{3}
D  6.0 dm^{3}
answer D
```
**Variant 1: OK** (solver: agree)
```
What is the volume of 34.8 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  40.0 cm^{3}
B  0.60 dm^{3}
C  1.45 dm^{3}
D  14.4 dm^{3}
answer D
expression: m/58*24   m: 14.5 -> 34.8 g
notes: check: corrected after the checks found: two options show the same number
```
**Variant 2: OK** (solver: agree)
```
What is the volume of 8.7 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  160 cm^{3}
B  3600 dm^{3}
C  0.16 dm^{3}
D  3.6 dm^{3}
answer D
expression: m/58*24   m: 14.5 -> 8.7 g
notes: check: corrected after the checks found: two options show the same number
```

### numbers q2003 (applicable: True, control right: True, $0.006)
**Original**
```
One atom of an element contains 12 electrons, 12 protons and 13 neutrons.

How many nucleons does this atom contain?
A  12
B  13
C  24
D  25
answer D
```
**Variant 1: OK** (solver: agree)
```
One atom of an element contains 17 electrons, 17 protons and 18 neutrons.

How many nucleons does this atom contain?
A  17
B  18
C  34
D  35
answer D
expression: p+n   e: 12 -> 17 , p: 12 -> 17 , n: 13 -> 18 
```
**Variant 2: OK** (solver: agree)
```
One atom of an element contains 20 electrons, 20 protons and 22 neutrons.

How many nucleons does this atom contain?
A  20
B  22
C  40
D  42
answer D
expression: p+n   e: 12 -> 20 , p: 12 -> 20 , n: 13 -> 22 
```

### numbers q2008 (applicable: False, control right: None, $0.001)
**Original**
```
What is the relative molecular mass, M_{r}, of sulfuric acid, H_{2}SO_{4}?
A  81
B  82
C  97
D  98
answer D
```
Not applicable: Only data-book relative atomic masses are used; there are no measured input values to change.

### numbers q2009 (applicable: True, control right: True, $0.007)
**Original**
```
The equation for the production of ammonia, NH_{3}, is shown.

N_{2}(g) + 3H_{2}(g) → 2NH_{3}(g)

Which mass of nitrogen is required to make 51 tonnes of ammonia?
A  21 tonnes
B  25.5 tonnes
C  42 tonnes
D  84 tonnes
answer C
```
**Variant 1: OK** (solver: agree)
```
The equation for the production of ammonia, NH_{3}, is shown.

N_{2}(g) + 3H_{2}(g) → 2NH_{3}(g)

Which mass of nitrogen is required to make 68 tonnes of ammonia?
A  28 tonnes
B  34 tonnes
C  56 tonnes
D  112 tonnes
answer C
expression: m/34*28/2*2   m: 51 -> 68 tonnes
```
**Variant 2: OK** (solver: agree)
```
The equation for the production of ammonia, NH_{3}, is shown.

N_{2}(g) + 3H_{2}(g) → 2NH_{3}(g)

Which mass of nitrogen is required to make 85 tonnes of ammonia?
A  35 tonnes
B  42.5 tonnes
C  70 tonnes
D  140 tonnes
answer C
expression: m/34*28   m: 51 -> 85 tonnes
```

### numbers q2088 (applicable: True, control right: True, $0.007)
**Original**
```
Magnesium burns in oxygen to form magnesium oxide.

The equation for the reaction is shown.

2Mg + O_{2} → 2MgO

Which mass of magnesium oxide is formed when 48 g of magnesium is burned?
A  20 g
B  40 g
C  80 g
D  160 g
answer C
```
**Variant 1: OK** (solver: agree)
```
Magnesium burns in oxygen to form magnesium oxide.

The equation for the reaction is shown.

2Mg + O_{2} → 2MgO

Which mass of magnesium oxide is formed when 36 g of magnesium is burned?
A  30 g
B  45 g
C  60 g
D  120 g
answer C
expression: m/24*40   m: 48 -> 36 g
```
**Variant 2: OK** (solver: agree)
```
Magnesium burns in oxygen to form magnesium oxide.

The equation for the reaction is shown.

2Mg + O_{2} → 2MgO

Which mass of magnesium oxide is formed when 72 g of magnesium is burned?
A  30 g
B  60 g
C  120 g
D  240 g
answer C
expression: m/24*40   m: 48 -> 72 g
```

### numbers q2130 (applicable: True, control right: True, $0.029)
**Original**
```
Calcium carbonate is heated. Calcium oxide and carbon dioxide gas are formed.

The equation for the reaction is shown.

CaCO_{3} → CaO + CO_{2}

225 kg of calcium carbonate is heated until there is no further change in mass.

The yield of calcium oxide is 85 kg.

What is the percentage yield?
A  37.8%
B  47.2%
C  67.5%
D  85.0%
answer C
```
**Variant 1: OK** (solver: agree)
```
Calcium carbonate is heated. Calcium oxide and carbon dioxide gas are formed.

The equation for the reaction is shown.

CaCO_{3} → CaO + CO_{2}

200 kg of calcium carbonate is heated until there is no further change in mass.

The yield of calcium oxide is 60 kg.

What is the percentage yield?
A  30.0%
B  37.5%
C  53.6%
D  60.0%
answer C
expression: y/(m*56/100)*100   m: 225 -> 200 kg, y: 85 -> 60 kg
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
Calcium carbonate is heated. Calcium oxide and carbon dioxide gas are formed.

The equation for the reaction is shown.

CaCO_{3} → CaO + CO_{2}

180 kg of calcium carbonate is heated until there is no further change in mass.

The yield of calcium oxide is 60 kg.

What is the percentage yield?
A  33.3%
B  41.7%
C  59.5%
D  60.0%
answer C
expression: y/(m*56/100)*100   m: 225 -> 180 kg, y: 85 -> 60 kg
```

### numbers q2161 (applicable: False, control right: None, $0.001)
**Original**
```
Oxygen melts at -219 °C and boils at -183 °C.

At which temperature is oxygen a liquid?
A  -225 °C
B  -189 °C
C  -175 °C
D  25 °C
answer B
```
Not applicable: Not a calculation; it asks which temperature lies between melting and boiling points, with no arithmetic to produce the answer.

### numbers q2251 (applicable: True, control right: True, $0.008)
**Original**
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

In an experiment, 6.0 g of magnesium is reacted with excess oxygen.

Which mass of magnesium oxide, MgO, is produced?
A  10 g
B  20 g
C  40 g
D  80 g
answer A
```
**Variant 1: OK** (solver: agree)
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

In an experiment, 9.0 g of magnesium is reacted with excess oxygen.

Which mass of magnesium oxide, MgO, is produced?
A  15 g
B  30 g
C  60 g
D  120 g
answer A
expression: m/24*40   m: 6 -> 9 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

In an experiment, 4.8 g of magnesium is reacted with excess oxygen.

Which mass of magnesium oxide, MgO, is produced?
A  8.0 g
B  16 g
C  32 g
D  64 g
answer A
expression: m/24*40   m: 6 -> 4.8 g
```

### numbers q2316 (applicable: False, control right: None, $0.001)
**Original**
```
The structural formula of methyl propane is CH_{3}CH(CH_{3})CH_{3}.

The equation represents the reaction of methyl propane with chlorine.

C_{4}H_{10} + Cl_{2} → C_{4}H_{9}Cl + HCl

How many structural isomers with the molecular formula C_{4}H_{9}Cl can be formed from this reaction?
A  1
B  2
C  3
D  4
answer B
```
Not applicable: Qualitative question about counting structural isomers; no measured input values to change.

### numbers q2371 (applicable: None, control right: None, $0.044)
**Original**
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

Which mass of oxygen reacts exactly with 6 g of magnesium?
A  2 g
B  4 g
C  8 g
D  16 g
answer B
```

### numbers q2409 (applicable: False, control right: None, $0.001)
**Original**
```
The relative formula mass, M_{r}, of calcium carbonate, CaCO_{3}, is 100.

What is the mass of carbon present in 100 g of calcium carbonate?
A  12 g
B  36 g
C  40 g
D  60 g
answer A
```
Not applicable: Only numbers are the given formula mass and 100 g; answer depends on data-book atomic masses, and it is essentially a constant-based question with no real measured input to vary.

### numbers q2444 (applicable: True, control right: True, $0.039)
**Original**
```
The only naturally occurring isotopes in a sample of europium are ^{151}Eu and ^{153}Eu. This sample of europium has a relative atomic mass, A_{r}, of 152.

What is the percentage of ^{151}Eu present in this sample to three significant figures?
A  0.987%
B  50.0%
C  76.0%
D  98.7%
answer B
```
**Variant 1: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The only naturally occurring isotopes in a sample of europium are ^{151}Eu and ^{153}Eu. This sample of europium has a relative atomic mass, A_{r}, of 152.4.

What is the percentage of ^{151}Eu present in this sample to three significant figures?
A  0.987%
B  30.0%
C  76.0%
D  98.7%
answer B
expression: (153-Ar)/(153-151)*100   Ar: 152 -> 152.4 
```
**Variant 2: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The only naturally occurring isotopes in a sample of europium are ^{151}Eu and ^{153}Eu. This sample of europium has a relative atomic mass, A_{r}, of 152.2.

What is the percentage of ^{151}Eu present in this sample to three significant figures?
A  0.987%
B  40.0%
C  76.0%
D  98.7%
answer B
expression: (153-Ar)/(153-151)*100   Ar: 152 -> 152.2 
```
**Variant 3: OK** (solver: agree)
```
The only naturally occurring isotopes in a sample of chlorine are ^{35}Cl and ^{37}Cl. This sample of chlorine has a relative atomic mass, A_{r}, of 35.5.

What is the percentage of ^{35}Cl present in this sample to three significant figures?
A  25.0%
B  75.0%
C  96.0%
D  98.6%
answer B
expression: (m2-Ar)/(m2-m1)*100   m1: 151 -> 35 , m2: 153 -> 37 , Ar: 152 -> 35.5 
notes: m1 = 35 does not appear in the new question text; m2 = 37 does not appear in the new question text; the wording changed a lot, not just the numbers
```
**Variant 4: OK** (solver: agree)
```
The only naturally occurring isotopes in a sample of boron are ^{10}B and ^{11}B. This sample of boron has a relative atomic mass, A_{r}, of 10.8.

What is the percentage of ^{10}B present in this sample to three significant figures?
A  9.09%
B  20.0%
C  80.0%
D  98.2%
answer B
expression: (m2-Ar)/(m2-m1)*100   m1: 151 -> 10 , m2: 153 -> 11 , Ar: 152 -> 10.8 
notes: m1 = 10 does not appear in the new question text; m2 = 11 does not appear in the new question text; the wording changed a lot, not just the numbers
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
The only naturally occurring isotopes in a sample of gallium are ^{69}Ga and ^{71}Ga. This sample of gallium has a relative atomic mass, A_{r}, of 69.8.

What is the percentage of ^{69}Ga present in this sample to three significant figures?
A  40.0%
B  60.0%
C  98.3%
D  98.9%
answer B
expression: (m2-Ar)/(m2-m1)*100   m1: 151 -> 69 , m2: 153 -> 71 , Ar: 152 -> 69.8 
notes: m1 = 69 does not appear in the new question text; m2 = 71 does not appear in the new question text; the wording changed a lot, not just the numbers
```

### numbers q2489 (applicable: True, control right: True, $0.014)
**Original**
```
The concentration of a solution of aqueous sodium hydroxide is 0.50 mol/dm^{3}.

Which mass of sodium hydroxide is used to make 500 cm^{3} of this solution?
A  10 g
B  20 g
C  40 g
D  160 g
answer A
```
**Variant 1: OK** (solver: agree)
```
The concentration of a solution of aqueous sodium hydroxide is 0.20 mol/dm^{3}.

Which mass of sodium hydroxide is used to make 250 cm^{3} of this solution?
A  2.0 g
B  4.0 g
C  8.0 g
D  32 g
answer A
expression: c*V/1000*40   c: 0.5 -> 0.2 mol/dm^{3}, V: 500 -> 250 cm^{3}
```
**Variant 2: OK** (solver: agree)
```
The concentration of a solution of aqueous sodium hydroxide is 0.60 mol/dm^{3}.

Which mass of sodium hydroxide is used to make 250 cm^{3} of this solution?
A  6.0 g
B  12 g
C  24 g
D  96 g
answer A
expression: c*V/1000*40   c: 0.5 -> 0.6 mol/dm^{3}, V: 500 -> 250 cm^{3}
```

### numbers q2494 (applicable: False, control right: None, $0.001)
**Original**
```
The average bond energy for the C–H bond is 413 kJ/mol.

What is the enthalpy change when 1.0 mol of methane molecules is formed from carbon and hydrogen atoms?
A  -1652 kJ
B  -413 kJ
C  +413 kJ
D  +1652 kJ
answer A
```
Not applicable: The only numbers are data-book-style bond energy and a 1.0 mol amount tied to four C-H bonds; no real measured input to vary sensibly.

### numbers q2529 (applicable: True, control right: True, $0.030)
**Original**
```
Aqueous barium hydroxide, Ba(OH)_{2}, reacts with dilute nitric acid, HNO_{3}. The products are aqueous barium nitrate, Ba(NO_{3})_{2}, and water.

In a titration, 15.2 cm^{3} of 0.75 mol/dm^{3} aqueous barium hydroxide is required to neutralise 20.0 cm^{3} of dilute nitric acid.

What is the concentration of the nitric acid?
A  0.29 mol/dm^{3}
B  0.57 mol/dm^{3}
C  1.14 mol/dm^{3}
D  2.03 mol/dm^{3}
answer C
```
**Variant 1: OK** (solver: agree)
```
Aqueous barium hydroxide, Ba(OH)_{2}, reacts with dilute nitric acid, HNO_{3}. The products are aqueous barium nitrate, Ba(NO_{3})_{2}, and water.

In a titration, 18.5 cm^{3} of 0.60 mol/dm^{3} aqueous barium hydroxide is required to neutralise 25.0 cm^{3} of dilute nitric acid.

What is the concentration of the nitric acid?
A  0.222 mol/dm^{3}
B  0.444 mol/dm^{3}
C  0.888 mol/dm^{3}
D  1.62 mol/dm^{3}
answer C
expression: 2*Vb*cb/Va   Vb: 15.2 -> 18.5 cm^{3}, cb: 0.75 -> 0.6 mol/dm^{3}, Va: 20 -> 25 cm^{3}
notes: check: corrected after the checks found: the expression gives 0.888 for the new values, but the correct option shows 0.444
```
**Variant 2: OK** (solver: agree)
```
Aqueous barium hydroxide, Ba(OH)_{2}, reacts with dilute nitric acid, HNO_{3}. The products are aqueous barium nitrate, Ba(NO_{3})_{2}, and water.

In a titration, 12.4 cm^{3} of 0.90 mol/dm^{3} aqueous barium hydroxide is required to neutralise 30.0 cm^{3} of dilute nitric acid.

What is the concentration of the nitric acid?
A  0.186 mol/dm^{3}
B  0.372 mol/dm^{3}
C  0.744 mol/dm^{3}
D  4.35 mol/dm^{3}
answer C
expression: 2*Vb*cb/Va   Vb: 15.2 -> 12.4 cm^{3}, cb: 0.75 -> 0.9 mol/dm^{3}, Va: 20 -> 30 cm^{3}
```

### numbers q2569 (applicable: True, control right: True, $0.007)
**Original**
```
The equation for the combustion of magnesium is shown.

2Mg + O_{2} → 2MgO

Which mass of magnesium oxide will be formed from the complete reaction of 9.6 g of magnesium?
A  8.0 g
B  16.0 g
C  24.0 g
D  40.0 g
answer B
```
**Variant 1: OK** (solver: agree)
```
The equation for the combustion of magnesium is shown.

2Mg + O_{2} → 2MgO

Which mass of magnesium oxide will be formed from the complete reaction of 7.2 g of magnesium?
A  6.0 g
B  12.0 g
C  18.0 g
D  30.0 g
answer B
expression: m/24*40   m: 9.6 -> 7.2 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the combustion of magnesium is shown.

2Mg + O_{2} → 2MgO

Which mass of magnesium oxide will be formed from the complete reaction of 14.4 g of magnesium?
A  12.0 g
B  24.0 g
C  36.0 g
D  60.0 g
answer B
expression: m/24*40   m: 9.6 -> 14.4 g
```

### numbers q2611 (applicable: False, control right: None, $0.001)
**Original**
```
What is the relative formula mass of calcium sulfate, CaSO_{4}?
A  88
B  92
C  136
D  232
answer C
```
Not applicable: No measured input values to change; only data-book relative atomic masses are used.

### numbers q2670 (applicable: False, control right: None, $0.001)
**Original**
```
The molecular formulae of four compounds are shown.

C_{2}H_{2}   C_{3}H_{8}   C_{4}H_{8}   C_{5}H_{10}

How many of these compounds are in the alkane homologous series?
A  1
B  2
C  3
D  4
answer A
```
Not applicable: Qualitative question about homologous series; no measured input values to change, options are counts not calculated results.
