# Make alternatives, phase 2 pilot (chemistry-p2, 45 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.30** (127,109 tokens in, 24,978 out, 69 calls) in 3.7 minutes.

## numbers

- Questions tried: 30; the AI judged 16 applicable (not applicable: {'Counting bonding electrons in a molecule is not a calculation with changeable me': 1, 'Answer is a ratio-derived count, but changing masses would require changing the ': 1, 'No measured or given input quantities in the stem to change; it only asks for a ': 1, 'Qualitative question about choosing apparatus; options are words, not plain numb': 1, 'Qualitative question about acid-base species; options are counts, not a calculat': 1, 'Neutron count depends on nuclide identity (formulas/isotopes), not measured quan': 1, 'Not a calculation from given numeric inputs; it asks about bonding in a fixed mo': 1, 'Only a fixed formula mass is asked; there are no changeable input values, so num': 1, 'No measured or given numeric inputs to change; relative formula mass is fixed by': 1, 'Options are apparatus descriptions in words, not plain numeric values; question ': 1, 'Question has no measured input values to change; Mr of a fixed substance is a co': 1, 'Not a calculation; the question asks which temperature falls in a range, so opti': 1, 'Conceptual question about oxidation number; no numeric inputs to change, options': 1, 'Qualitative classification question about homologous series; no numeric inputs t': 1}).
- Variants written (excluding spares): 44; passed every check: **29**; solver agreed: 29; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 15 of 16.
- Cost: US$0.275 (about US$0.009 per question).
- Reasons variants failed:
  - 6 x no quantity changed by at least 10%
  - 5 x two options show the same number
  - 4 x duplicate of another variant
  - 1 x the expression gives 12 for the new values, but the correct option shows 18
  - 1 x solver: The question stem is missing 'What is the relative atomic mass of X?'; it is inferred from the options
  - 1 x the expression gives 48 for the new values, but the correct option shows 40

## context

- Questions tried: 15; the AI judged 0 applicable (not applicable: {'The question tests calculating the formula mass of one specific named compound; ': 1, 'Tests recall of ionic bonding between Group I and VII; changing the context or e': 1, 'Tests recall of specific named test results for sodium hydroxide; changing the e': 1, 'Tests recall of a named process (fermentation, ethanol, yeast) and separation te': 1, 'Tests recall of galvanising with zinc as a specific named process; changing the ': 1, 'Tests recall of homologous series chemistry using named alcohols; changing the c': 1, 'Tests recall of specific facts about named alkali metals; changing the context w': 1, 'Tests recall of the named salt preparation method (excess insoluble solid, filtr': 1, 'Tests recall of the definition and properties of alloys, so changing the context': 1, 'Tests recall of a definition; changing the context would not change anything mea': 1, 'Tests recall of the definition of a homologous series; changing the context woul': 1, 'Tests recall of bonding in two named molecules, nitrogen and ethene; changing th': 1, 'Tests recall of facts about alloys (brass composition, carbon in steel); changin': 1, 'Tests recall of Period 3 trends in the Periodic Table; changing the context woul': 1, 'Tests recall of properties of the named element neon; changing the element would': 1}).
- Variants written (excluding spares): 0; passed every check: **0**; solver agreed: 0; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 0 of 0.
- Cost: US$0.024 (about US$0.002 per question).
- Reasons variants failed:

## Every question

### numbers q47 (applicable: False, control right: None, $0.006)
**Original**
```
How many electrons are used to form covalent bonds in a molecule of methanol, CH_{3}OH?
A  5
B  6
C  8
D  10
answer D
```
Not applicable: Counting bonding electrons in a molecule is not a calculation with changeable measured inputs; no numerical values can be varied.

### numbers q171 (applicable: True, control right: True, $0.009)
**Original**
```
The equation for the decomposition of calcium carbonate is shown.

CaCO_{3} → CaO + CO_{2}

What mass of calcium oxide is produced when 10 g of calcium carbonate is heated?
A  4.4 g
B  5.0 g
C  5.6 g
D  10.0 g
answer C
```
**Variant 1: OK** (solver: agree)
```
The equation for the decomposition of calcium carbonate is shown.

CaCO_{3} → CaO + CO_{2}

What mass of calcium oxide is produced when 25 g of calcium carbonate is heated?
A  11.0 g
B  12.5 g
C  14.0 g
D  25.0 g
answer C
expression: m/100*56   m: 10 -> 25 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the decomposition of calcium carbonate is shown.

CaCO_{3} → CaO + CO_{2}

What mass of calcium oxide is produced when 40 g of calcium carbonate is heated?
A  17.6 g
B  20.0 g
C  22.4 g
D  40.0 g
answer C
expression: m/100*56   m: 10 -> 40 g
```

### numbers q249 (applicable: False, control right: None, $0.001)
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
Not applicable: Answer is a ratio-derived count, but changing masses would require changing the reaction stoichiometry/formula; options are not fixed by numeric inputs sensibly.

### numbers q329 (applicable: False, control right: None, $0.001)
**Original**
```
The formula of sodium chlorate(V) is NaC/O_{3}.

What is the relative formula mass of sodium chlorate(V), NaC/O_{3}?
A  52.0
B  74.5
C  106.5
D  223.5
answer C
```
Not applicable: No measured or given input quantities in the stem to change; it only asks for a fixed formula mass from a formula.

### numbers q489 (applicable: True, control right: True, $0.016)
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
expression: m/23/2*24   m: 18.4 -> 13.8 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction of sodium with water is shown.

2Na + 2H_{2}O → 2NaOH + H_{2}

What is the volume of hydrogen gas, measured at r.t.p., produced when 4.6 g of sodium reacts with excess water?
A  2.4 dm^{3}
B  4.8 dm^{3}
C  60.0 dm^{3}
D  120.0 dm^{3}
answer A
expression: m/23/2*24   m: 18.4 -> 4.6 g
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
Not applicable: Qualitative question about choosing apparatus; options are words, not plain numbers, and no calculation is involved.

### numbers q630 (applicable: False, control right: None, $0.001)
**Original**
```
How many species are acting as bases in this reversible reaction?

HNO_{3} + H_{2}O ⇌ H_{3}O^{+} + NO_{3}^{-}
A  3
B  2
C  1
D  0
answer B
```
Not applicable: Qualitative question about acid-base species; options are counts, not a calculation with changeable input values.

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
Not applicable: Neutron count depends on nuclide identity (formulas/isotopes), not measured quantities; changing numbers would change the substance, which is disallowed.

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
Not applicable: Not a calculation from given numeric inputs; it asks about bonding in a fixed molecule, so no input values can be changed.

### numbers q1089 (applicable: True, control right: True, $0.020)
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

Which mass of oxygen is required to react with 10.2 g of hydrogen sulfide?
A  4.8 g
B  9.6 g
C  14.4 g
D  28.8 g
answer C
expression: m/34*1.5*32   m: 5.1 -> 10.2 g
```
**Variant 2: FAILED: the expression gives 12 for the new values, but the correct option shows 18** (solver: n/a)
```
The equation for the reaction between hydrogen sulfide, H_{2}S, and oxygen is shown.

2H_{2}S + 3O_{2} → 2SO_{2} + 2H_{2}O

Which mass of oxygen is required to react with 8.5 g of hydrogen sulfide?
A  6.0 g
B  12.0 g
C  18.0 g
D  36.0 g
answer C
expression: m/34*1.5*32   m: 5.1 -> 8.5 g
```
**Variant 3: OK** (solver: agree)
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
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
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

### numbers q1248 (applicable: False, control right: None, $0.001)
**Original**
```
What is the relative formula mass of Mg(OH)_{2}?
A  21
B  30
C  42
D  58
answer D
```
Not applicable: Only a fixed formula mass is asked; there are no changeable input values, so number variants would alter the substance.

### numbers q1328 (applicable: True, control right: True, $0.012)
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
expression: 2*m*64/120   m: 120 -> 180 kg
```
**Variant 2: OK** (solver: agree)
```
Heating iron sulfide, FeS_{2}, in air produces sulfur dioxide.

4FeS_{2} + 11O_{2} → 2Fe_{2}O_{3} + 8SO_{2}

What is the maximum mass of sulfur dioxide produced from 300 kg of iron sulfide?
A  160 kg
B  320 kg
C  600 kg
D  1280 kg
answer B
expression: 2*m*64/120   m: 120 -> 300 kg
```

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

Which mass of methane produces 72 g of water?
A  32 g
B  36 g
C  64 g
D  128 g
answer A
expression: m/18/2*16   m: 36 -> 72 g
```

### numbers q1489 (applicable: True, control right: True, $0.012)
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
**Variant 1: OK** (solver: agree)
```
The formula of a compound containing element X is Na_{2}X_{2}O_{3}.

The relative formula mass of the compound is 190.

What is the relative atomic mass of X?
A  48
B  95
C  96
D  143
answer A
expression: (M-2*23-3*16)/2   M: 158 -> 190 
```
**Variant 2: FAILED: solver: The question stem is missing 'What is the relative atomic mass of X?'; it is inferred from the options.** (solver: problem)
```
The formula of a compound containing element X is Na_{2}X_{2}O_{3}.

The relative formula mass of the compound is 222.
A  64
B  79.5
C  128
D  175
answer A
expression: (M-2*23-3*16)/2   M: 158 -> 222 
```
**Variant 3: FAILED: the expression gives 48 for the new values, but the correct option shows 40; duplicate of another variant** (solver: n/a)
```
The formula of a compound containing element X is Na_{2}X_{2}O_{3}.

The relative formula mass of the compound is 190.

What is the relative atomic mass of X?
A  40
B  71
C  80
D  142
answer A
expression: (M-2*23-3*16)/2   M: 158 -> 190 
```
**Variant 4: OK** (solver: agree)
```
The formula of a compound containing element X is Na_{2}X_{2}O_{3}.

The relative formula mass of the compound is 222.

What is the relative atomic mass of X?
A  64
B  80
C  128
D  176
answer A
expression: (M-2*23-3*16)/2   M: 158 -> 222 
```

### numbers q1529 (applicable: False, control right: None, $0.001)
**Original**
```
Calcium nitrate has the formula Ca(NO_{3})_{2}.

What is the relative formula mass, M_{r}, of calcium nitrate?
A  102
B  150
C  164
D  204
answer C
```
Not applicable: No measured or given numeric inputs to change; relative formula mass is fixed by constants, so variants would change the substance.

### numbers q1650 (applicable: True, control right: True, $0.018)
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
1.0 mol of silver nitrate, AgNO_{3}, contains 1.6 × 10^{24} ions.

How many ions are there in 0.40 mol of iron(III) oxide, Fe_{2}O_{3}?
A  3.2 × 10^{23}
B  6.4 × 10^{23}
C  1.6 × 10^{24}
D  4.0 × 10^{24}
answer C
expression: n*5*N/2   N: 1.2e+24 -> 1.6e+24 , n: 0.25 -> 0.4 mol
notes: check: 1.6×10^24 ions per mol AgNO3 implies Avogadro constant 8×10^23, not 6×10^23
```
**Variant 2: OK** (solver: agree)
```
1.0 mol of silver nitrate, AgNO_{3}, contains 1.8 × 10^{24} ions.

How many ions are there in 0.20 mol of iron(III) oxide, Fe_{2}O_{3}?
A  1.8 × 10^{23}
B  3.6 × 10^{23}
C  9.0 × 10^{23}
D  4.5 × 10^{24}
answer C
expression: n*5*N/2   N: 1.2e+24 -> 1.8e+24 , n: 0.25 -> 0.2 mol
notes: check: 1.8×10^24 ions per mol AgNO3 implies Avogadro constant 9×10^23, not 6×10^23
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
Not applicable: Options are apparatus descriptions in words, not plain numeric values; question is qualitative.

### numbers q1890 (applicable: True, control right: True, $0.017)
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
B  23.4%
C  50.0%
D  75.0%
answer C
expression: m_Cu/(m_N/17*1.5*64)*100   m_N: 8.5 -> 6.8 g, m_Cu: 26.4 -> 19.2 g
```
**Variant 2: OK** (solver: agree)
```
When heated, copper(II) oxide, CuO, reacts with ammonia, NH_{3}.

3CuO + 2NH_{3} → 3Cu + N_{2} + 3H_{2}O

10.2 g of ammonia reacts with an excess of copper(II) oxide to produce 43.2 g of copper.

What is the percentage yield of copper in this reaction?
A  37.5%
B  52.7%
C  75.0%
D  112.5%
answer C
expression: m_Cu/(m_N/17*1.5*64)*100   m_N: 8.5 -> 10.2 g, m_Cu: 26.4 -> 43.2 g
```

### numbers q1895 (applicable: True, control right: True, $0.043)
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

The bond energy of H–H is 390 kJ/mol and that of H–O is 520 kJ/mol.

What is the bond energy of O=O?
A  280 kJ/mol
B  650 kJ/mol
C  760 kJ/mol
D  1300 kJ/mol
answer C
expression: 4*HO-2*HH-E   E: 486 -> 540 kJ/mol, HH: 436 -> 390 kJ/mol, HO: 464 -> 520 kJ/mol
notes: check: O-H of 520 and O=O of 760 are somewhat high but plausible; 540 kJ released is for the equation as written.
```
**Variant 2: OK** (solver: agree)
```
The reaction between hydrogen and oxygen releases 430 kJ/mol of energy.

2H_{2}(g) + O_{2}(g) → 2H_{2}O(g)

The bond energy of H–H is 490 kJ/mol and that of H–O is 530 kJ/mol.

What is the bond energy of O=O?
A  350 kJ/mol
B  570 kJ/mol
C  710 kJ/mol
D  1140 kJ/mol
answer C
expression: 4*HO-2*HH-E   E: 486 -> 430 kJ/mol, HH: 436 -> 490 kJ/mol, HO: 464 -> 530 kJ/mol
notes: check: H-H bond energy of 490 kJ/mol is higher than the real value (436).
```

### numbers q1968 (applicable: True, control right: None, $0.018)
**Original**
```
What is the volume of 14.5 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  96.0 cm^{3}
B  6.0 cm^{3}
C  96.0 dm^{3}
D  6.0 dm^{3}
answer D
```
**Variant 1: FAILED: two options show the same number** (solver: n/a)
```
What is the volume of 29.0 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  48.0 cm^{3}
B  12.0 cm^{3}
C  48.0 dm^{3}
D  12.0 dm^{3}
answer D
expression: m/58*24   m: 14.5 -> 29 g
```
**Variant 2: FAILED: two options show the same number** (solver: n/a)
```
What is the volume of 43.5 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  32.0 cm^{3}
B  18.0 cm^{3}
C  32.0 dm^{3}
D  18.0 dm^{3}
answer D
expression: m/58*24   m: 14.5 -> 43.5 g
```
**Variant 3: FAILED: two options show the same number; duplicate of another variant** (solver: n/a)
```
What is the volume of 29.0 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  48.0 cm^{3}
B  12.0 cm^{3}
C  48.0 dm^{3}
D  12.0 dm^{3}
answer D
expression: m/58*24   m: 14.5 -> 29 g
```
**Variant 4: FAILED: two options show the same number** (solver: n/a)
```
What is the volume of 7.25 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  192 cm^{3}
B  3.0 cm^{3}
C  192 dm^{3}
D  3.0 dm^{3}
answer D
expression: m/58*24   m: 14.5 -> 7.25 g
```
**Variant 5: FAILED: two options show the same number** (solver: n/a)
```
What is the volume of 21.75 g of gaseous butane, C_{4}H_{10}, at room temperature and pressure?
A  64.0 cm^{3}
B  9.0 cm^{3}
C  64.0 dm^{3}
D  9.0 dm^{3}
answer D
expression: m/58*24   m: 14.5 -> 21.75 g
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
Not applicable: Question has no measured input values to change; Mr of a fixed substance is a constant, not a variable calculation.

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

Which mass of magnesium oxide is formed when 72 g of magnesium is burned?
A  30 g
B  60 g
C  120 g
D  240 g
answer C
expression: m/24*40   m: 48 -> 72 g
```
**Variant 2: OK** (solver: agree)
```
Magnesium burns in oxygen to form magnesium oxide.

The equation for the reaction is shown.

2Mg + O_{2} → 2MgO

Which mass of magnesium oxide is formed when 12 g of magnesium is burned?
A  5 g
B  10 g
C  20 g
D  40 g
answer C
expression: m/24*40   m: 48 -> 12 g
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
Not applicable: Not a calculation; the question asks which temperature falls in a range, so options are not computed from the stem.

### numbers q2292 (applicable: True, control right: True, $0.008)
**Original**
```
The value of the Avogadro constant is 6.02 × 10^{23}.

What is the total number of atoms in 2.00 mol of ammonia gas?
A  1.20 × 10^{24}
B  2.41 × 10^{24}
C  4.82 × 10^{24}
D  2.89 × 10^{25}
answer C
```
**Variant 1: OK** (solver: agree)
```
The value of the Avogadro constant is 6.02 × 10^{23}.

What is the total number of atoms in 3.00 mol of ammonia gas?
A  1.81 × 10^{24}
B  3.61 × 10^{24}
C  7.22 × 10^{24}
D  4.34 × 10^{25}
answer C
expression: 4*n*6.02e23   n: 2 -> 3 mol
```
**Variant 2: OK** (solver: agree)
```
The value of the Avogadro constant is 6.02 × 10^{23}.

What is the total number of atoms in 0.500 mol of ammonia gas?
A  3.01 × 10^{23}
B  6.02 × 10^{23}
C  1.20 × 10^{24}
D  7.22 × 10^{24}
answer C
expression: 4*n*6.02e23   n: 2 -> 0.5 mol
```

### numbers q2371 (applicable: True, control right: True, $0.007)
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
**Variant 1: OK** (solver: agree)
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

Which mass of oxygen reacts exactly with 12 g of magnesium?
A  4 g
B  8 g
C  16 g
D  32 g
answer B
expression: m/24*0.5*32   m: 6 -> 12 g
```
**Variant 2: OK** (solver: agree)
```
The equation for the reaction of magnesium with oxygen is shown.

2Mg + O_{2} → 2MgO

Which mass of oxygen reacts exactly with 9 g of magnesium?
A  3 g
B  6 g
C  12 g
D  24 g
answer B
expression: m/24*0.5*32   m: 6 -> 9 g
```

### numbers q2444 (applicable: True, control right: True, $0.035)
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
A  3.00%
B  30.0%
C  70.0%
D  76.2%
answer B
expression: 100*(153-Ar)/2   Ar: 152 -> 152.4 
```
**Variant 2: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The only naturally occurring isotopes in a sample of europium are ^{151}Eu and ^{153}Eu. This sample of europium has a relative atomic mass, A_{r}, of 152.7.

What is the percentage of ^{151}Eu present in this sample to three significant figures?
A  1.50%
B  15.0%
C  76.4%
D  85.0%
answer B
expression: 100*(153-Ar)/2   Ar: 152 -> 152.7 
```
**Variant 3: OK** (solver: agree)
```
The only naturally occurring isotopes in a sample of copper are ^{63}Cu and ^{65}Cu. This sample of copper has a relative atomic mass, A_{r}, of 63.5.

What is the percentage of ^{63}Cu present in this sample to three significant figures?
A  25.0%
B  75.0%
C  97.7%
D  99.2%
answer B
expression: 100*(b-r)/(b-a)   a: 151 -> 63 , b: 153 -> 65 , r: 152 -> 63.5 
notes: a = 63 does not appear in the new question text; b = 65 does not appear in the new question text
```
**Variant 4: OK** (solver: agree)
```
The only naturally occurring isotopes in a sample of bromine are ^{79}Br and ^{81}Br. This sample of bromine has a relative atomic mass, A_{r}, of 79.8.

What is the percentage of ^{79}Br present in this sample to three significant figures?
A  40.0%
B  60.0%
C  98.5%
D  99.9%
answer B
expression: 100*(b-r)/(b-a)   a: 151 -> 79 , b: 153 -> 81 , r: 152 -> 79.8 
notes: a = 79 does not appear in the new question text; b = 81 does not appear in the new question text; the wording changed a lot, not just the numbers
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
The only naturally occurring isotopes in a sample of boron are ^{10}B and ^{11}B. This sample of boron has a relative atomic mass, A_{r}, of 10.8.

What is the percentage of ^{10}B present in this sample to three significant figures?
A  8.00%
B  20.0%
C  80.0%
D  98.2%
answer B
expression: 100*(b-r)/(b-a)   a: 151 -> 10 , b: 153 -> 11 , r: 152 -> 10.8 
notes: a = 10 does not appear in the new question text; b = 11 does not appear in the new question text; the wording changed a lot, not just the numbers
```

### numbers q2494 (applicable: True, control right: True, $0.013)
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
**Variant 1: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The average bond energy for the C–H bond is 435 kJ/mol.

What is the enthalpy change when 1.0 mol of methane molecules is formed from carbon and hydrogen atoms?
A  -1740 kJ
B  -435 kJ
C  +435 kJ
D  +1740 kJ
answer A
expression: -4*E   E: 413 -> 435 kJ/mol
```
**Variant 2: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The average bond energy for the C–H bond is 391 kJ/mol.

What is the enthalpy change when 1.0 mol of methane molecules is formed from carbon and hydrogen atoms?
A  -1564 kJ
B  -391 kJ
C  +391 kJ
D  +1564 kJ
answer A
expression: -4*E   E: 413 -> 391 kJ/mol
```
**Variant 3: FAILED: no quantity changed by at least 10%; duplicate of another variant** (solver: n/a)
```
The average bond energy for the C–H bond is 435 kJ/mol.

What is the enthalpy change when 1.0 mol of methane molecules is formed from carbon and hydrogen atoms?
A  -1740 kJ
B  -435 kJ
C  +435 kJ
D  +1740 kJ
answer A
expression: -4*E   E: 413 -> 435 kJ/mol
```
**Variant 4: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The average bond energy for the C–H bond is 380 kJ/mol.

What is the enthalpy change when 1.0 mol of methane molecules is formed from carbon and hydrogen atoms?
A  -1520 kJ
B  -380 kJ
C  +380 kJ
D  +1520 kJ
answer A
expression: -4*E   E: 413 -> 380 kJ/mol
```
**Variant 5: OK** (solver: agree)
```
The average bond energy for the C–H bond is 460 kJ/mol.

What is the enthalpy change when 1.0 mol of methane molecules is formed from carbon and hydrogen atoms?
A  -1840 kJ
B  -460 kJ
C  +460 kJ
D  +1840 kJ
answer A
expression: -4*E   E: 413 -> 460 kJ/mol
notes: check: 460 kJ/mol is higher than the real C–H value of about 413 kJ/mol
```

### numbers q2569 (applicable: True, control right: True, $0.013)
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

Which mass of magnesium oxide will be formed from the complete reaction of 12.0 g of magnesium?
A  10.0 g
B  20.0 g
C  30.0 g
D  50.0 g
answer B
expression: m/24*40   m: 9.6 -> 12 g
```

### numbers q2618 (applicable: False, control right: None, $0.001)
**Original**
```
What is the oxidation number of iron in iron(III) oxide, Fe_{2}O_{3}?
A  +2
B  +3
C  -2
D  -3
answer B
```
Not applicable: Conceptual question about oxidation number; no numeric inputs to change, options are fixed charges not calculated values.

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
Not applicable: Qualitative classification question about homologous series; no numeric inputs to vary and answer is not a calculation.

### context q89 (applicable: False, control right: True, $0.009)
**Original**
```
What is the relative formula mass of magnesium nitrate, Mg(NO_{3})_{2}?
A  74
B  86
C  134
D  148
answer D
```
Not applicable: The question tests calculating the formula mass of one specific named compound; changing the compound would change the calculation and the answer.
**Variant 1: OK** (solver: agree, Fertiliser preparation in an agriculture lab)
```
A technician preparing a fertiliser solution needs the relative formula mass of calcium nitrate, Ca(NO_{3})_{2}. (A_{r} values: Ca = 40, N = 14, O = 16.) What is it?
A  102
B  118
C  132
D  164
answer D
```
**Variant 2: FAILED: two options are identical** (solver: n/a, Firework colour chemistry class)
```
A pyrotechnics student studies strontium nitrate, Sr(NO_{3})_{2}, which gives red colour in fireworks. (A_{r} values: Sr = 88, N = 14, O = 16.) What is the relative formula mass of strontium nitrate?
A  150
B  164
C  212
D  212
answer D
```

### context q127 (applicable: False, control right: None, $0.001)
**Original**
```
Chemical compounds formed from a Group I element and a Group VII element contain ionic bonds.

How are the ionic bonds formed?
A  Electrons are transferred from Group VII atoms to Group I atoms.
B  Electrons are shared between Group I atoms and Group VII atoms.
C  Electrons are lost by Group I atoms and Group VII atoms.
D  Electrons are transferred from Group I atoms to Group VII atoms.
answer D
```
Not applicable: Tests recall of ionic bonding between Group I and VII; changing the context or example would change what is tested.

### context q340 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement about aqueous sodium hydroxide is correct?
A  When it is added to a solution containing sulfate ions, a white precipitate is formed.
B  When it is added to a solution of copper(II) ions, a blue precipitate is formed which dissolves in excess to give deep blue solution.
C  When it is added to a solution of iron(II) ions, a green precipitate is formed which does not dissolve in excess.
D  When it is added to ammonium chloride, a gas is produced which turns blue litmus red.
answer C
```
Not applicable: Tests recall of specific named test results for sodium hydroxide; changing the example would change what is tested.

### context q565 (applicable: False, control right: None, $0.001)
**Original**
```
Fermentation of sugar produces a mixture of ethanol solution and solid yeast.

How is the solid yeast removed from the mixture?
A  crystallisation
B  distillation
C  filtration
D  fractional distillation
answer C
```
Not applicable: Tests recall of a named process (fermentation, ethanol, yeast) and separation technique; changing the example would change what is tested.

### context q784 (applicable: False, control right: None, $0.001)
**Original**
```
Mild steel is galvanised to prevent corrosion of the iron.

Which statements about galvanising are correct?

1 Galvanising prevents corrosion because the zinc forms an alloy.
2 If the coating is damaged, water and oxygen do not corrode the iron.
3 Zinc is a sacrificial metal and corrodes in preference to iron.
A  1 and 2
B  1 and 3
C  2 only
D  2 and 3
answer D
```
Not applicable: Tests recall of galvanising with zinc as a specific named process; changing the context would change what is tested.

### context q1036 (applicable: False, control right: None, $0.001)
**Original**
```
Which formula is the same in methanol, ethanol and propanol?
A  empirical formula
B  general formula
C  molecular formula
D  structural formula
answer B
```
Not applicable: Tests recall of homologous series chemistry using named alcohols; changing the compounds would change what is tested.

### context q1259 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement about alkali metals is correct?
A  Lithium is more dense than sodium.
B  Sodium is more reactive than potassium.
C  Sodium has a higher melting point than potassium.
D  They are in Group II of the Periodic Table.
answer C
```
Not applicable: Tests recall of specific facts about named alkali metals; changing the context would change what is tested.

### context q1458 (applicable: False, control right: None, $0.001)
**Original**
```
Copper(II) sulfate is formed by reacting excess solid copper(II) carbonate with dilute sulfuric acid.

Which processes are part of the preparation of solid copper(II) sulfate?

1 crystallisation
2 distillation
3 filtration
4 titration
A  1 and 3
B  1 and 4
C  2 and 3
D  2 and 4
answer A
```
Not applicable: Tests recall of the named salt preparation method (excess insoluble solid, filtration, crystallisation); changing the example changes what is tested.

### context q1667 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement about alloys is correct?
A  Alloys are pure metal elements.
B  At least two or more metals react together to make alloys.
C  Alloys can be harder and stronger than a pure metal.
D  Steel is not an alloy because it can contain the non-metal carbon.
answer C
```
Not applicable: Tests recall of the definition and properties of alloys, so changing the context would change what is tested.

### context q1812 (applicable: False, control right: None, $0.001)
**Original**
```
What is the definition of relative molecular mass, M_{r}?
A  It is the average mass of the isotopes in a compound.
B  It is the sum of the atomic numbers in a compound.
C  It is the sum of the relative atomic masses in a compound.
D  It is the total number of atoms in a compound.
answer C
```
Not applicable: Tests recall of a definition; changing the context would not change anything meaningful and the definition is the point.

### context q1955 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement about a homologous series is correct?
A  All members have the same general formula.
B  All members have the same molecular formula.
C  All members have similar physical properties.
D  Members show a trend in their chemical properties.
answer A
```
Not applicable: Tests recall of the definition of a homologous series; changing the context would change what is tested.

### context q2125 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement about nitrogen molecules and ethene molecules is correct?
A  A nitrogen molecule has 2 more shared electrons than an ethene molecule.
B  An ethene molecule has 3 more shared electrons than a nitrogen molecule.
C  A nitrogen molecule has 4 more shared electrons than an ethene molecule.
D  An ethene molecule has 6 more shared electrons than a nitrogen molecule.
answer D
```
Not applicable: Tests recall of bonding in two named molecules, nitrogen and ethene; changing the molecules would change what is tested.

### context q2308 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement about alloys is correct?
A  Alloys are harder than pure metals because they contain strong intermolecular forces.
B  Brass is an alloy containing mainly copper and tin.
C  The different-sized atoms in an alloy mean that the layers cannot easily slide over each other.
D  There are no alloys containing carbon because carbon is a non-metal.
answer C
```
Not applicable: Tests recall of facts about alloys (brass composition, carbon in steel); changing context would change what is tested.

### context q2461 (applicable: False, control right: None, $0.001)
**Original**
```
The properties of the elements change from left to right across the Periodic Table.

Which statement describes how the properties change across Period 3?
A  Elements change from gases to solids.
B  Elements change from non-conductors to electrical conductors.
C  Elements change from metal to non-metal.
D  Elements have a decreasing number of electron shells.
answer C
```
Not applicable: Tests recall of Period 3 trends in the Periodic Table; changing the context would change what is tested.

### context q2626 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement about the element neon, Ne, is correct?
A  It is in Group VII of the Periodic Table.
B  It reacts rapidly with oxygen.
C  It exists as diatomic molecules.
D  Its atoms have a full outer shell of electrons.
answer D
```
Not applicable: Tests recall of properties of the named element neon; changing the element would change what is tested.
