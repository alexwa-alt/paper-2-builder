# Make alternatives, phase 2 pilot (chemistry-p2, 33 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.34** (111,223 tokens in, 28,634 out, 58 calls) in 3.9 minutes.

## numbers

- Questions tried: 30; the AI judged 21 applicable (not applicable: {'Neutron count depends on isotope notation numbers (data-book style values), not ': 1, 'Only numbers are data-book relative atomic masses; no measured input values to c': 1, 'The only numbers are relative atomic masses (data-book constants); there is no m': 1, 'Only input is the formula mass; other values are data-book relative atomic masse': 1, 'Only numbers are data-book relative atomic masses and formula digits; no measure': 1, 'Not a calculation; it asks which temperature lies between melting and boiling po': 1, 'Asks for a count of structural isomers; it is qualitative with no measured input': 1, 'The only numbers are a data-book bond energy and a molar amount; the bond energy': 1, 'No measured input values to change; only data-book relative atomic masses are us': 1}).
- Variants written (excluding spares): 45; passed every check: **42**; solver agreed: 40; solver-uncertain (it got the original wrong): 2; questions where the solver got the original wrong: 1.
- Questions with at least one good variant: 21 of 21.
- Cost: US$0.334 (about US$0.011 per question).
- Reasons variants failed:
  - 1 x solver: No option is correct: 36 Cl2 molecules react with 48 Fe atoms. The nearest option is C (24), but it is
  - 1 x solver: No option is correct: 24 Cl2 molecules react with 32 Fe atoms. The nearest option, C (16), is wrong.
  - 1 x duplicate of another variant

## context

- Questions tried: 3; the AI judged 0 applicable (not applicable: {'Question depends on specific substances chlorine and iron; changing them would c': 1, 'Tests recall of bonding in specific named molecules; changing the molecules woul': 1, 'Tests recall of properties of a named substance, ethanoic acid; changing the sub': 1}).
- Variants written (excluding spares): 0; passed every check: **0**; solver agreed: 0; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 0 of 0.
- Cost: US$0.006 (about US$0.002 per question).
- Reasons variants failed:

## Every question

### numbers q209 (applicable: True, control right: True, $0.022)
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
4.32 g of a metal oxide, MO_{2}, is reduced to 3.36 g of the metal, M.

What is the relative atomic mass of M?
A  56
B  112
C  144
D  224
answer B
expression: mM/((mox-mM)/32)   mox: 2.56 -> 4.32 g, mM: 1.92 -> 3.36 g
```
**Variant 2: OK** (solver: agree)
```
2.16 g of a metal oxide, MO_{2}, is reduced to 1.20 g of the metal, M.

What is the relative atomic mass of M?
A  20
B  40
C  72
D  80
answer B
expression: mM/((mox-mM)/32)   mox: 2.56 -> 2.16 g, mM: 1.92 -> 1.2 g
```

### numbers q249 (applicable: True, control right: True, $0.058)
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
**Variant 1: FAILED: solver: No option is correct: 36 Cl2 molecules react with 48 Fe atoms. The nearest option is C (24), but it is wrong.** (solver: problem)
```
Chlorine gas will react with iron metal.

Exactly 42.6 g of chlorine reacts with 22.4 g of iron.

How many iron atoms react with 36 molecules of chlorine?
A  12
B  18
C  24
D  36
answer C
expression: n*(mFe/56)/(mCl/71)   mCl: 21.3 -> 42.6 g, mFe: 11.2 -> 22.4 g, n: 30 -> 36 molecules
notes: check: corrected after the checks found: the old value 30 of n is still in the stem
```
**Variant 2: FAILED: solver: No option is correct: 24 Cl2 molecules react with 32 Fe atoms. The nearest option, C (16), is wrong.** (solver: problem)
```
Chlorine gas will react with iron metal.

Exactly 42.6 g of chlorine reacts with 22.4 g of iron.

How many iron atoms react with 24 molecules of chlorine?
A  8
B  12
C  16
D  24
answer C
expression: n*(mFe/56)/(mCl/71)   mCl: 21.3 -> 42.6 g, mFe: 11.2 -> 22.4 g, n: 30 -> 24 molecules
notes: check: corrected after the checks found: the expression gives 30.24 for the new values, but the correct option shows 45; the old value 30 of n is still in the stem
```
**Variant 3: OK** (solver: agree)
```
Chlorine gas will react with iron metal.

Exactly 42.6 g of chlorine reacts with 22.4 g of iron.

How many iron atoms react with 45 molecules of chlorine?
A  15
B  25
C  30
D  45
answer C
expression: N*(m_fe/56)/(m_cl/71)   m_cl: 21.3 -> 42.6 g, m_fe: 11.2 -> 22.4 g, N: 30 -> 45 molecules
```
**Variant 4: OK** (solver: agree)
```
Chlorine gas will react with iron metal.

Exactly 10.65 g of chlorine reacts with 5.6 g of iron.

How many iron atoms react with 60 molecules of chlorine?
A  20
B  30
C  40
D  60
answer C
expression: N*(m_fe/56)/(m_cl/71)   m_cl: 21.3 -> 10.65 g, m_fe: 11.2 -> 5.6 g, N: 30 -> 60 molecules
```
**Variant 5: FAILED: duplicate of another variant** (solver: n/a)
```
Chlorine gas will react with iron metal.

Exactly 63.9 g of chlorine reacts with 33.6 g of iron.

How many iron atoms react with 24 molecules of chlorine?
A  8
B  12
C  16
D  24
answer C
expression: N*(m_fe/56)/(m_cl/71)   m_cl: 21.3 -> 63.9 g, m_fe: 11.2 -> 33.6 g, N: 30 -> 24 molecules
```

### numbers q317 (applicable: True, control right: True, $0.006)
**Original**
```
How much hydrogen is needed to react completely with 0.02 moles of butene to make butane?
A  0.24 dm^{3}
B  0.48 dm^{3}
C  0.96 dm^{3}
D  1.20 dm^{3}
answer B
```
**Variant 1: OK** (solver: agree)
```
How much hydrogen is needed to react completely with 0.05 moles of butene to make butane?
A  0.60 dm^{3}
B  1.20 dm^{3}
C  2.40 dm^{3}
D  3.00 dm^{3}
answer B
expression: n*24   n: 0.02 -> 0.05 moles
```
**Variant 2: OK** (solver: agree)
```
How much hydrogen is needed to react completely with 0.035 moles of butene to make butane?
A  0.42 dm^{3}
B  0.84 dm^{3}
C  1.68 dm^{3}
D  2.10 dm^{3}
answer B
expression: n*24   n: 0.02 -> 0.035 moles
```

### numbers q489 (applicable: True, control right: True, $0.013)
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
B  20.0 dm^{3}
C  14.4 dm^{3}
D  40.0 dm^{3}
answer A
expression: m/23/2*24   m: 18.4 -> 13.8 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction of sodium with water is shown.

2Na + 2H_{2}O → 2NaOH + H_{2}

What is the volume of hydrogen gas, measured at r.t.p., produced when 34.5 g of sodium reacts with excess water?
A  18.0 dm^{3}
B  8.0 dm^{3}
C  36.0 dm^{3}
D  16.0 dm^{3}
answer A
expression: m/23/2*24   m: 18.4 -> 34.5 g
```

### numbers q533 (applicable: True, control right: True, $0.016)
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
What is the concentration of the solution when 53.0 g of sodium carbonate, Na_{2}CO_{3}, is dissolved in water to make a solution of 500 cm^{3}?
A  0.25 mol/dm^{3}
B  0.50 mol/dm^{3}
C  1.0 mol/dm^{3}
D  1.5 mol/dm^{3}
answer C
expression: m/106/(V/1000)   m: 31.8 -> 53 g, V: 250 -> 500 cm^{3}
```
**Variant 2: OK** (solver: agree)
```
What is the concentration of the solution when 21.2 g of sodium carbonate, Na_{2}CO_{3}, is dissolved in water to make a solution of 400 cm^{3}?
A  0.08 mol/dm^{3}
B  0.20 mol/dm^{3}
C  0.50 mol/dm^{3}
D  0.70 mol/dm^{3}
answer C
expression: m/106/(V/1000)   m: 31.8 -> 21.2 g, V: 250 -> 400 cm^{3}
```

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
B  3.31 g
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
Not applicable: Neutron count depends on isotope notation numbers (data-book style values), not measured inputs; no changeable measured quantities.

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
Not applicable: Only numbers are data-book relative atomic masses; no measured input values to change.

### numbers q1089 (applicable: True, control right: True, $0.008)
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

Which mass of oxygen is required to react with 8.5 g of hydrogen sulfide?
A  4.0 g
B  8.0 g
C  12.0 g
D  24.0 g
answer C
expression: m/34*1.5*32   m: 5.1 -> 8.5 g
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

### numbers q1448 (applicable: True, control right: True, $0.007)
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
expression: m/18/2*16   m: 36 -> 54 g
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
expression: m/18/2*16   m: 36 -> 90 g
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
What is the approximate volume of nitrogen in 350 cm^{3} of air?
A  35 cm^{3}
B  70 cm^{3}
C  140 cm^{3}
D  280 cm^{3}
answer D
expression: 0.8*V   V: 200 -> 350 cm^{3}
```
**Variant 2: OK** (solver: agree)
```
What is the approximate volume of nitrogen in 450 cm^{3} of air?
A  45 cm^{3}
B  90 cm^{3}
C  180 cm^{3}
D  360 cm^{3}
answer D
expression: 0.8*V   V: 200 -> 450 cm^{3}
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
Not applicable: Only input is the formula mass; other values are data-book relative atomic masses, and changing the formula mass would alter the science/compound.

### numbers q1650 (applicable: True, control right: True, $0.026)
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
expression: n2*5*N1/n1/2   n1: 1 -> 2 mol, N1: 1.2e+24 -> 2.4e+24 ions, n2: 0.25 -> 0.4 mol
```
**Variant 2: OK** (solver: agree)
```
1.5 mol of silver nitrate, AgNO_{3}, contains 1.8 × 10^{24} ions.

How many ions are there in 0.60 mol of iron(III) oxide, Fe_{2}O_{3}?
A  3.6 × 10^{23}
B  7.2 × 10^{23}
C  1.8 × 10^{24}
D  3.6 × 10^{24}
answer C
expression: n2*5*N1/n1/2   n1: 1 -> 1.5 mol, N1: 1.2e+24 -> 1.8e+24 ions, n2: 0.25 -> 0.6 mol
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
D  143 g
answer D
expression: m/24*95   m: 48 -> 36 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction between magnesium and dilute hydrochloric acid is shown.

Mg + 2HCl → MgCl_{2} + H_{2}

Which mass of magnesium chloride is formed when 72.0 g of magnesium completely reacts with excess dilute hydrochloric acid?
A  35.6 g
B  71.3 g
C  143 g
D  285 g
answer D
expression: m/24*95   m: 48 -> 72 g
```

### numbers q1890 (applicable: True, control right: True, $0.021)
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
B  29.3%
C  50.0%
D  75.0%
answer C
expression: mcu/(m/17*1.5*64)*100   m: 8.5 -> 6.8 g, mcu: 26.4 -> 19.2 g
```
**Variant 2: OK** (solver: agree)
```
When heated, copper(II) oxide, CuO, reacts with ammonia, NH_{3}.

3CuO + 2NH_{3} → 3Cu + N_{2} + 3H_{2}O

5.1 g of ammonia reacts with an excess of copper(II) oxide to produce 18.0 g of copper.

What is the percentage yield of copper in this reaction?
A  31.3%
B  36.6%
C  62.5%
D  93.8%
answer C
expression: mcu/(m/17*1.5*64)*100   m: 8.5 -> 5.1 g, mcu: 26.4 -> 18 g
```

### numbers q1895 (applicable: True, control right: True, $0.022)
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
The reaction between hydrogen and oxygen releases 420 kJ/mol of energy.

2H_{2}(g) + O_{2}(g) → 2H_{2}O(g)

The bond energy of H–H is 480 kJ/mol and that of H–O is 520 kJ/mol.

What is the bond energy of O=O?
A  640 kJ/mol
B  670 kJ/mol
C  700 kJ/mol
D  1120 kJ/mol
answer C
expression: 4*HO-2*HH-E   E: 486 -> 420 kJ/mol, HH: 436 -> 480 kJ/mol, HO: 464 -> 520 kJ/mol
notes: check: H-H 480 and H-O 520 are higher than real values (436, 464).
```
**Variant 2: OK** (solver: agree)
```
The reaction between hydrogen and oxygen releases 540 kJ/mol of energy.

2H_{2}(g) + O_{2}(g) → 2H_{2}O(g)

The bond energy of H–H is 390 kJ/mol and that of H–O is 515 kJ/mol.

What is the bond energy of O=O?
A  700 kJ/mol
B  720 kJ/mol
C  740 kJ/mol
D  1280 kJ/mol
answer C
expression: 4*HO-2*HH-E   E: 486 -> 540 kJ/mol, HH: 436 -> 390 kJ/mol, HO: 464 -> 515 kJ/mol
notes: check: H-H 390 and H-O 515 differ from real values (436, 464).
```

### numbers q1967 (applicable: True, control right: True, $0.020)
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

What is the percentage yield of iron when 25.2 g of carbon monoxide reacts completely with iron(III) oxide to form 12.6 g of iron?
A  25.0%
B  37.5%
C  50.0%
D  75.0%
answer B
expression: 100*m_Fe/(m_CO/28*2/3*56)   m_CO: 16.8 -> 25.2 g, m_Fe: 8.96 -> 12.6 g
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
expression: 100*m_Fe/(m_CO/28*2/3*56)   m_CO: 16.8 -> 33.6 g, m_Fe: 8.96 -> 15.68 g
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
One atom of an element contains 19 electrons, 19 protons and 20 neutrons.

How many nucleons does this atom contain?
A  19
B  20
C  38
D  39
answer D
expression: p+n   e: 12 -> 19 , p: 12 -> 19 , n: 13 -> 20 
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
Not applicable: Only numbers are data-book relative atomic masses and formula digits; no measured input values to change.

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

### numbers q2130 (applicable: True, control right: True, $0.017)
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

160 kg of calcium carbonate is heated until there is no further change in mass.

The yield of calcium oxide is 70 kg.

What is the percentage yield?
A  43.8%
B  54.7%
C  78.1%
D  70.0%
answer C
expression: y/(m*56/100)*100   m: 225 -> 160 kg, y: 85 -> 70 kg
```
**Variant 2: OK** (solver: agree)
```
Calcium carbonate is heated. Calcium oxide and carbon dioxide gas are formed.

The equation for the reaction is shown.

CaCO_{3} → CaO + CO_{2}

140 kg of calcium carbonate is heated until there is no further change in mass.

The yield of calcium oxide is 60 kg.

What is the percentage yield?
A  42.9%
B  53.6%
C  76.5%
D  60.0%
answer C
expression: y/(m*56/100)*100   m: 225 -> 140 kg, y: 85 -> 60 kg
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
Not applicable: Not a calculation; it asks which temperature lies between melting and boiling points, with no arithmetic expression giving the answer.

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
Not applicable: Asks for a count of structural isomers; it is qualitative with no measured input values to change.

### numbers q2371 (applicable: True, control right: False, $0.007)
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
**Variant 1: OK** (solver: uncertain)
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

Which mass of oxygen reacts exactly with 9 g of magnesium?
A  3 g
B  6 g
C  12 g
D  18 g
answer B
expression: m/24*0.5*32   m: 6 -> 9 g
```
**Variant 2: OK** (solver: uncertain)
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

Which mass of oxygen reacts exactly with 15 g of magnesium?
A  5 g
B  10 g
C  20 g
D  30 g
answer B
expression: m/24*0.5*32   m: 6 -> 15 g
```

### numbers q2444 (applicable: True, control right: True, $0.022)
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
**Variant 1: OK** (solver: agree)
```
The only naturally occurring isotopes in a sample of gallium are ^{69}Ga and ^{71}Ga. This sample of gallium has a relative atomic mass, A_{r}, of 70.6.

What is the percentage of ^{69}Ga present in this sample to three significant figures?
A  0.972%
B  20.0%
C  35.3%
D  97.2%
answer B
expression: (b-Ar)/(b-a)*100   a: 151 -> 69 , b: 153 -> 71 , Ar: 152 -> 70.6 
notes: a = 69 does not appear in the new question text; b = 71 does not appear in the new question text; the wording changed a lot, not just the numbers
```
**Variant 2: OK** (solver: agree)
```
The only naturally occurring isotopes in a sample of bromine are ^{79}Br and ^{81}Br. This sample of bromine has a relative atomic mass, A_{r}, of 80.8.

What is the percentage of ^{79}Br present in this sample to three significant figures?
A  0.975%
B  10.0%
C  40.4%
D  97.5%
answer B
expression: (b-Ar)/(b-a)*100   a: 151 -> 79 , b: 153 -> 81 , Ar: 152 -> 80.8 
notes: a = 79 does not appear in the new question text; b = 81 does not appear in the new question text; the wording changed a lot, not just the numbers; check: Real bromine is about 50:50 Br-79 and Br-81, with Ar 79.9, not 80.8.
```

### numbers q2489 (applicable: True, control right: True, $0.015)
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
The concentration of a solution of aqueous sodium hydroxide is 0.25 mol/dm^{3}.

Which mass of sodium hydroxide is used to make 200 cm^{3} of this solution?
A  2.0 g
B  10 g
C  40 g
D  800 g
answer A
expression: c*V/1000*40   c: 0.5 -> 0.25 mol/dm^{3}, V: 500 -> 200 cm^{3}
```
**Variant 2: OK** (solver: agree)
```
The concentration of a solution of aqueous sodium hydroxide is 0.40 mol/dm^{3}.

Which mass of sodium hydroxide is used to make 250 cm^{3} of this solution?
A  4.0 g
B  16 g
C  40 g
D  400 g
answer A
expression: c*V/1000*40   c: 0.5 -> 0.4 mol/dm^{3}, V: 500 -> 250 cm^{3}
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
Not applicable: The only numbers are a data-book bond energy and a molar amount; the bond energy is a constant, so no input can be changed.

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

Which mass of magnesium oxide will be formed from the complete reaction of 14.4 g of magnesium?
A  12.0 g
B  24.0 g
C  36.0 g
D  60.0 g
answer B
expression: m/24*40   m: 9.6 -> 14.4 g
```
**Variant 2: OK** (solver: agree)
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

### context q249 (applicable: False, control right: None, $0.005)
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
Not applicable: Question depends on specific substances chlorine and iron; changing them would change the mass data and reaction stoichiometry being tested.

### context q1046 (applicable: False, control right: None, $0.001)
**Original**
```
Which molecule contains only three shared pairs of electrons?
A  CH_{3}OH
B  Cl_{2}
C  H_{2}O
D  N_{2}
answer D
```
Not applicable: Tests recall of bonding in specific named molecules; changing the molecules would change what is tested.

### context q1956 (applicable: False, control right: None, $0.001)
**Original**
```
Which statements about aqueous ethanoic acid are correct?

1 It contains the functional group –COOH.
2 It reacts with carbonates to produce hydrogen.
3 It turns universal indicator paper blue.
4 It has a pH lower than pH 7.
A  1 and 2
B  1 and 3
C  1 and 4
D  2 and 4
answer C
```
Not applicable: Tests recall of properties of a named substance, ethanoic acid; changing the substance would change what is tested.
