# Structured questions: rewriting pilot (physics-p4, 6 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.24** (44,402 tokens in, 19,736 out, 9 calls) in 2.0 minutes.

## numbers

- Tried 3; the AI judged 2 applicable (not applicable: {'The question has no numerical values or data that can be changed (only a pendulum period o': 1}).
- Variants written: 10; passed every check: **0**; blind solver agreed: 0; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 0 of 2.
- Cost US$0.158 for 5 calls (about US$0.053 per question).
- Why variants failed:
  - 5 x use only simple powers and subscripts (digits, + and - and a few letters) inside ^{ } and _{ }
  - 3 x the parts must be exactly (a), (a)(i), (a)(ii), (b), (c) in that order, not (a)(i), (a)(ii), (b), (c)
  - 2 x part (a) must be worth at least 1 mark
  - 2 x part (b) is worth 3 marks but has 4 mark points: give one mark point per mark

## context

- Tried 2; the AI judged 0 applicable (not applicable: {'This is a recall question about named energy resources (hydroelectric, tidal and wave sche': 1, 'The question tests recall of nuclear fission and a nuclear power station (a named process ': 1}).
- Variants written: 0; passed every check: **0**; blind solver agreed: 0; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 0 of 0.
- Cost US$0.017 for 2 calls (about US$0.009 per question).
- Why variants failed:

## both

- Tried 1; the AI judged 1 applicable (not applicable: none).
- Variants written: 5; passed every check: **0**; blind solver agreed: 0; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 0 of 1.
- Cost US$0.068 for 2 calls (about US$0.068 per question).
- Why variants failed:
  - 3 x the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii) in that order, not (a), (b)(i), (b)(ii), (b)(iii)
  - 2 x part (b) must be worth at least 1 mark
  - 1 x part (b)(ii): the working gives 1.2e+05, which no mark point contains: check the science and the arithmetic, then fix th

## Every question

### numbers p4-1 (applicable: False, control right: None, 1 calls, $0.013)
**Original**
```
quantity | device
volume of water in a glass | 
width of a small swimming pool | 
thickness of a piece of aluminium foil | 
(a) [3] A pendulum swings with a time period of approximately one second.

Describe how to use a stop-watch to determine the time period of the pendulum.
(b) [3] Complete Table 2.1 by writing in each space of the right-hand column which one of the following devices is used to measure the quantity in the left-hand column.

digital balance, measuring cylinder, metre rule, micrometer screw gauge, stop-watch, thermocouple
-- mark scheme --
(a) [3] (use stop-watch to) time oscillations | (use of fiduciary) aid to determine a complete cycle | (use of) multiple oscillations AND division (to determine period)
(b) [3] volume of water in a glass: measuring cylinder | width of a small swimming pool: metre rule | thickness of a piece of aluminium foil: micrometer screw gauge | 1 mark for each correct response
```
Not applicable: The question has no numerical values or data that can be changed (only a pendulum period of 'about one second' and a recall table of devices), so a numbers-only rewrite is not possible without changin

### numbers p4-210 (applicable: True, control right: None, 2 calls, $0.070)
**Original**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 0.86 g/cm3. The volume of liquid in the test-tube is 50 cm3.

The liquid reaches its boiling point. It now absorbs 18 000 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] molecules close(r) | molecules move only small distances (between collisions) or do not move freely | molecules move in clusters or slide past each other
(b) [2] molecules (in liquid) move faster or gain energy | molecules move apart (on average)
(c)(i) [1] molecules overcome forces / gain potential energy as the liquid boils
(c)(ii) [3] (m =) pV (in any form) or 0.86 × 50 or 43 (g) | (l_v =) Q ÷ m (in any form) or 18 000 / 43 or 18 000 / (0.86 × 50) | 420 J / g or 4.2 × 10^5 J / kg
```
**Variant 1: FAILED: use only simple powers and subscripts (digits, + and - and a few letters) inside ^{ } and _{ }** (solver: n/a)
**Rewritten**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 0.72 g/cm^{3}. The volume of liquid in the test-tube is 65 cm^{3}.

The liquid reaches its boiling point. It now absorbs 21 000 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] B1: molecules in a liquid are close(r) together (than in a gas) | B1: molecules in a liquid move only small distances (between collisions) / do not move freely / slide past each other | B1: molecules in a gas are far apart and move freely / randomly (accept: move in clusters for liquid)
(b) [2] B1: molecules (in the liquid) move faster / gain (kinetic) energy | B1: molecules move apart (on average)
(c)(i) [1] B1: molecules overcome the forces between them / gain potential energy as the liquid boils
(c)(ii) [3] C1: (m =) density × volume (in any form) or 0.72 × 65 or 46.8 (g) | C1: (l_{v} =) Q ÷ m (in any form) or 21 000 / 46.8 or 21 000 / (0.72 × 65) | A1: 450 J/g (448.7 J/g) or 4.5 × 10^{5} J/kg (accept 449 J/g)
```
changed: density 0.86 g/cm^3 -> 0.72 g/cm^3; volume 50 cm^3 -> 65 cm^3; thermal energy 18 000 J -> 21 000 J; answer 420 J/g -> 450 J/g
**Variant 2: FAILED: use only simple powers and subscripts (digits, + and - and a few letters) inside ^{ } and _{ }** (solver: n/a)
**Rewritten**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 0.95 g/cm^{3}. The volume of liquid in the test-tube is 40 cm^{3}.

The liquid reaches its boiling point. It now absorbs 15 000 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] B1: molecules in a liquid are close(r) together (than in a gas) | B1: molecules in a liquid move only small distances (between collisions) / do not move freely / slide past each other | B1: molecules in a gas are far apart and move freely / randomly (accept: move in clusters for liquid)
(b) [2] B1: molecules (in the liquid) move faster / gain (kinetic) energy | B1: molecules move apart (on average)
(c)(i) [1] B1: molecules overcome the forces between them / gain potential energy as the liquid boils
(c)(ii) [3] C1: (m =) density × volume (in any form) or 0.95 × 40 or 38 (g) | C1: (l_{v} =) Q ÷ m (in any form) or 15 000 / 38 or 15 000 / (0.95 × 40) | A1: 390 J/g (394.7 J/g) or 3.9 × 10^{5} J/kg (accept 395 J/g)
```
changed: density 0.86 g/cm^3 -> 0.95 g/cm^3; volume 50 cm^3 -> 40 cm^3; thermal energy 18 000 J -> 15 000 J; answer 420 J/g -> 390 J/g
**Variant 3: FAILED: use only simple powers and subscripts (digits, + and - and a few letters) inside ^{ } and _{ }** (solver: n/a)
**Rewritten**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 0.75 g/cm^{3}. The volume of liquid in the test-tube is 40 cm^{3}.

The liquid reaches its boiling point. It now absorbs 12 000 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] B1 molecules in a liquid are close(r) together (than in a gas) | B1 molecules in a liquid move only small distances between collisions / do not move freely / slide past each other | B1 molecules in a gas are far apart and move freely / randomly at high speed
(b) [2] B1 molecules (in liquid) move faster / gain (kinetic) energy | B1 molecules move apart (on average)
(c)(i) [1] B1 molecules overcome the forces between them / gain potential energy as the liquid boils
(c)(ii) [3] C1 m = density × V (in any form) or 0.75 × 40 or 30 (g) or 0.030 (kg) | C1 l_{v} = Q ÷ m (in any form) or 12 000 / 30 or 12 000 / (0.75 × 40) | A1 400 J/g or 4.0 × 10^{5} J/kg (accept 400 000 J/kg)
```
changed: density 0.86 g/cm^{3} -> 0.75 g/cm^{3}; volume 50 cm^{3} -> 40 cm^{3}; thermal energy 18 000 J -> 12 000 J
**Variant 4: FAILED: use only simple powers and subscripts (digits, + and - and a few letters) inside ^{ } and _{ }** (solver: n/a)
**Rewritten**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 0.65 g/cm^{3}. The volume of liquid in the test-tube is 60 cm^{3}.

The liquid reaches its boiling point. It now absorbs 23 000 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] B1 molecules in a liquid are close(r) together (than in a gas) | B1 molecules in a liquid move only small distances between collisions / do not move freely / slide past each other | B1 molecules in a gas are far apart and move freely / randomly at high speed
(b) [2] B1 molecules (in liquid) move faster / gain (kinetic) energy | B1 molecules move apart (on average)
(c)(i) [1] B1 molecules overcome the forces between them / gain potential energy as the liquid boils
(c)(ii) [3] C1 m = density × V (in any form) or 0.65 × 60 or 39 (g) or 0.039 (kg) | C1 l_{v} = Q ÷ m (in any form) or 23 000 / 39 or 23 000 / (0.65 × 60) | A1 590 J/g or 5.9 × 10^{5} J/kg (accept 589.7 J/g or 5.9 × 10^{5} to 2 s.f. or more)
```
changed: density 0.86 g/cm^{3} -> 0.65 g/cm^{3}; volume 50 cm^{3} -> 60 cm^{3}; thermal energy 18 000 J -> 23 000 J
**Variant 5: FAILED: use only simple powers and subscripts (digits, + and - and a few letters) inside ^{ } and _{ }** (solver: n/a)
**Rewritten**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 1.1 g/cm^{3}. The volume of liquid in the test-tube is 35 cm^{3}.

The liquid reaches its boiling point. It now absorbs 27 000 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] B1 molecules in a liquid are close(r) together (than in a gas) | B1 molecules in a liquid move only small distances between collisions / do not move freely / slide past each other | B1 molecules in a gas are far apart and move freely / randomly at high speed
(b) [2] B1 molecules (in liquid) move faster / gain (kinetic) energy | B1 molecules move apart (on average)
(c)(i) [1] B1 molecules overcome the forces between them / gain potential energy as the liquid boils
(c)(ii) [3] C1 m = density × V (in any form) or 1.1 × 35 or 38.5 (g) or 0.0385 (kg) | C1 l_{v} = Q ÷ m (in any form) or 27 000 / 38.5 or 27 000 / (1.1 × 35) | A1 700 J/g or 7.0 × 10^{5} J/kg (accept 701 J/g or 7.01 × 10^{5} J/kg)
```
changed: density 0.86 g/cm^{3} -> 1.1 g/cm^{3}; volume 50 cm^{3} -> 35 cm^{3}; thermal energy 18 000 J -> 27 000 J

### numbers p4-515 (applicable: True, control right: None, 2 calls, $0.075)
**Original**
```
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^-19 C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of radium-230 consists of 88 protons and 142 neutrons. Radium-230 is radioactive and decays by β (beta)-emission to an isotope of actinium. The symbol for radium is Ra and the symbol for actinium is Ac.

Write down the nuclide equation for this decay.
(c) [2] The half-life of radium-230 is 93 min. A sample contains 9.6 × 10^-12 g of radium-230.

Calculate the mass of radium in the sample after 279 min.
-- mark scheme --
(a)(i) [2] (proton number) 2 | (nucleon number) 4
(a)(ii) [1] 3.2 × 10^-19 (C)
(b) [3] 230/88 Ra → 230/89 Ac + 0/-1 β (A3) | any two from: nucleon numbers 230 on left AND 230 on right | Ra and proton number 88 on left AND Ac and proton number 89 on right | 0/-1 β
(c) [2] (mass =) 1.2 × 10^-12 g | 3 half-lives OR 9.6 × 10^-12 / 8 OR 9.6 × 10^-12 / 2^3
```
**Variant 1: FAILED: part (a) must be worth at least 1 mark; part (b) is worth 3 marks but has 4 mark points: give one mark point per mark** (solver: n/a)
**Rewritten**
```
The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of thorium-234 consists of 90 protons and 144 neutrons. Thorium-234 is radioactive and decays by β (beta)-emission to an isotope of protactinium. The symbol for thorium is Th and the symbol for protactinium is Pa.

Write down the nuclide equation for this decay.
(c) [2] The half-life of thorium-234 is 24 days. A sample contains 7.2 × 10^{-12} g of thorium-234.

Calculate the mass of thorium in the sample after 72 days.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 (proton number) 2 | B1 (nucleon number) 4
(a)(ii) [1] B1 3.2 × 10^{-19} (C)
(b) [3] 234/90 Th → 234/91 Pa + 0/-1 β (A3) OR any two from the following for 2 marks, all three for 3 marks: | B1 nucleon numbers 234 on left AND 234 on right | B1 Th and proton number 90 on left AND Pa and proton number 91 on right | B1 0/-1 β (for the beta-particle)
(c) [2] C1 3 half-lives OR 7.2 × 10^{-12} / 8 OR 7.2 × 10^{-12} / 2^{3} | A1 (mass =) 9.0 × 10^{-13} g
```
changed: nuclide radium-230 → thorium-234 (90 protons, 144 neutrons, decays to protactinium Pa, proton number 91); half-life 93 min → 24 days; initial mass 9.6 × 10^-12 g → 7.2 × 10^-12 g; time 279 min → 72 days (still 3 half-lives); final answer 1.2 × 10^-12 g → 9.0 × 10^-13 g
**Variant 2: FAILED: part (a) must be worth at least 1 mark; part (b) is worth 3 marks but has 4 mark points: give one mark point per mark** (solver: n/a)
**Rewritten**
```
The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of lead-210 consists of 82 protons and 128 neutrons. Lead-210 is radioactive and decays by β (beta)-emission to an isotope of bismuth. The symbol for lead is Pb and the symbol for bismuth is Bi.

Write down the nuclide equation for this decay.
(c) [2] The half-life of lead-210 is 22 years. A sample contains 8.0 × 10^{-12} g of lead-210.

Calculate the mass of lead in the sample after 88 years.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 (proton number) 2 | B1 (nucleon number) 4
(a)(ii) [1] B1 3.2 × 10^{-19} (C)
(b) [3] 210/82 Pb → 210/83 Bi + 0/-1 β (A3) OR any two from the following for 2 marks, all three for 3 marks: | B1 nucleon numbers 210 on left AND 210 on right | B1 Pb and proton number 82 on left AND Bi and proton number 83 on right | B1 0/-1 β (for the beta-particle)
(c) [2] C1 4 half-lives OR 8.0 × 10^{-12} / 16 OR 8.0 × 10^{-12} / 2^{4} | A1 (mass =) 5.0 × 10^{-13} g
```
changed: nuclide radium-230 → lead-210 (82 protons, 128 neutrons, decays to bismuth Bi, proton number 83); half-life 93 min → 22 years; initial mass 9.6 × 10^-12 g → 8.0 × 10^-12 g; time 279 min → 88 years (4 half-lives instead of 3); final answer 1.2 × 10^-12 g → 5.0 × 10^-13 g
**Variant 3: FAILED: the parts must be exactly (a), (a)(i), (a)(ii), (b), (c) in that order, not (a)(i), (a)(ii), (b), (c)** (solver: n/a)
**Rewritten**
```
The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of thorium-234 consists of 90 protons and 144 neutrons. Thorium-234 is radioactive and decays by β (beta)-emission to an isotope of protactinium. The symbol for thorium is Th and the symbol for protactinium is Pa.

Write down the nuclide equation for this decay.
(c) [2] The half-life of thorium-234 is 24 days. A sample contains 7.2 × 10^{-12} g of thorium-234.

Calculate the mass of thorium in the sample after 72 days.
-- mark scheme --
(a)(i) [2] B1 proton number = 2 | B1 nucleon number = 4
(a)(ii) [1] A1 3.2 × 10^{-19} (C)
(b) [3] B1 nucleon number 234 on left AND 234 on right | B1 Th and proton number 90 on left AND Pa and proton number 91 on right | B1 0/-1 β (as the emitted particle). Full equation: 234/90 Th → 234/91 Pa + 0/-1 β
(c) [2] C1 3 half-lives OR 7.2 × 10^{-12} / 8 OR 7.2 × 10^{-12} / 2^3 | A1 (mass =) 9.0 × 10^{-13} g
```
changed: nuclide radium-230 (88 p, 142 n) -> thorium-234 (90 p, 144 n), daughter actinium -> protactinium; half-life 93 min -> 24 days; initial mass 9.6 × 10^-12 g -> 7.2 × 10^-12 g; time 279 min -> 72 days (still 3 half-lives); answer 1.2 × 10^-12 g -> 9.0 × 10^-13 g
**Variant 4: FAILED: the parts must be exactly (a), (a)(i), (a)(ii), (b), (c) in that order, not (a)(i), (a)(ii), (b), (c)** (solver: n/a)
**Rewritten**
```
The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of lead-210 consists of 82 protons and 128 neutrons. Lead-210 is radioactive and decays by β (beta)-emission to an isotope of bismuth. The symbol for lead is Pb and the symbol for bismuth is Bi.

Write down the nuclide equation for this decay.
(c) [2] The half-life of lead-210 is 22 years. A sample contains 4.8 × 10^{-12} g of lead-210.

Calculate the mass of lead in the sample after 66 years.
-- mark scheme --
(a)(i) [2] B1 proton number = 2 | B1 nucleon number = 4
(a)(ii) [1] A1 3.2 × 10^{-19} (C)
(b) [3] B1 nucleon number 210 on left AND 210 on right | B1 Pb and proton number 82 on left AND Bi and proton number 83 on right | B1 0/-1 β (as the emitted particle). Full equation: 210/82 Pb → 210/83 Bi + 0/-1 β
(c) [2] C1 3 half-lives OR 4.8 × 10^{-12} / 8 OR 4.8 × 10^{-12} / 2^3 | A1 (mass =) 6.0 × 10^{-13} g
```
changed: nuclide radium-230 -> lead-210 (82 p, 128 n), daughter actinium -> bismuth; half-life 93 min -> 22 years; initial mass 9.6 × 10^-12 g -> 4.8 × 10^-12 g; time 279 min -> 66 years (still 3 half-lives); answer 1.2 × 10^-12 g -> 6.0 × 10^-13 g
**Variant 5: FAILED: the parts must be exactly (a), (a)(i), (a)(ii), (b), (c) in that order, not (a)(i), (a)(ii), (b), (c)** (solver: n/a)
**Rewritten**
```
The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of caesium-137 consists of 55 protons and 82 neutrons. Caesium-137 is radioactive and decays by β (beta)-emission to an isotope of barium. The symbol for caesium is Cs and the symbol for barium is Ba.

Write down the nuclide equation for this decay.
(c) [2] The half-life of caesium-137 is 30 years. A sample contains 1.2 × 10^{-11} g of caesium-137.

Calculate the mass of caesium in the sample after 90 years.
-- mark scheme --
(a)(i) [2] B1 proton number = 2 | B1 nucleon number = 4
(a)(ii) [1] A1 3.2 × 10^{-19} (C)
(b) [3] B1 nucleon number 137 on left AND 137 on right | B1 Cs and proton number 55 on left AND Ba and proton number 56 on right | B1 0/-1 β (as the emitted particle). Full equation: 137/55 Cs → 137/56 Ba + 0/-1 β
(c) [2] C1 3 half-lives OR 1.2 × 10^{-11} / 8 OR 1.2 × 10^{-11} / 2^3 | A1 (mass =) 1.5 × 10^{-12} g
```
changed: nuclide radium-230 -> caesium-137 (55 p, 82 n), daughter actinium -> barium; half-life 93 min -> 30 years; initial mass 9.6 × 10^-12 g -> 1.2 × 10^-11 g; time 279 min -> 90 years (still 3 half-lives); answer 1.2 × 10^-12 g -> 1.5 × 10^-12 g

### context p4-91 (applicable: False, control right: None, 1 calls, $0.014)
**Original**
```
Many methods of generating electrical power involve the use of water.
(a) [3] Describe one method of generating electrical power from energy stored in water.
(b) [2] For the method you chose in (a), state one advantage and one disadvantage of generating electricity this way.
(c) [2] State two methods of generating electrical power for which the main source of energy is not the Sun.
-- mark scheme --
(a) [3] Any three from: | description of how the (energy from) water is released | mention of transfers between energy stores | (moving) water turns turbine | turbine turns / drives generator | name of method to match description
(b) [2] advantage of generating electricity from energy stored in water | disadvantage of generating electricity from energy stored in water
(c) [2] any two from: | geothermal (energy / power) | tidal (energy / power) | nuclear (energy / power)
```
Not applicable: This is a recall question about named energy resources (hydroelectric, tidal and wave schemes), so the setting is the content being tested and changing it would change the science and the mark scheme.

### context p4-659 (applicable: False, control right: None, 1 calls, $0.003)
**Original**
```
(a) [0] Nuclear fission is the process used to transfer energy in a nuclear reactor in a power station.
(a)(i) [3] Describe the process which occurs when heavy nuclei undergo fission in a power station.
(a)(ii) [2] Complete the sentences to describe how energy is used to generate electricity in a nuclear power station.

Thermal energy is used to heat ........................................ to produce

........................................ at high pressure. This drives a ........................................

connected to a generator.
(a)(iii) [2] State one advantage and one disadvantage of the use of nuclear energy to generate electricity compared with the use of light from the Sun (solar cells).

advantage

disadvantage
(b) [1] Radiation from the Sun is not the source of energy for nuclear energy.

State one other energy resource which does not have the Sun as its main source of energy.
-- mark scheme --
(a)(i) [3] neutron bombards / is absorbed by a (heavy) nucleus | (heavy) nucleus splits (into smaller daughter nuclei) owtte | large amounts of energy (and radioactive products) are released owtte (CON energy is created)
(a)(ii) [2] water; steam (TV water vapour for steam) | turbine
(a)(iii) [2] advantage - any one from: is available 24 hours per day; is not dependent on the Sun shining (A more reliable; A higher energy yield; A not affected by the weather; TV greater efficiency) | disadvantage - any one from: danger if any leak of radiation; produces hazardous / dangerous waste; difficulty of storage of used radioactive material; nuclear waste must be stored for a long time; not renewable (I releases dangerous radiation; TV produces radioactive waste; A expensive to build / decommission nuclear power plant; TV cost unqualified; I severe consequences if accident or meltdown occurs)
(b) [1] tidal OR geothermal (CON tidal waves)
```
Not applicable: The question tests recall of nuclear fission and a nuclear power station (a named process and device), so the setting is the point and cannot be changed without breaking the science and marks.

### both p4-3 (applicable: True, control right: None, 2 calls, $0.068)
**Original**
```
(a) [1] Define acceleration.
(b) [0] A train has a total mass of 520 000 kg. The train accelerates at 1.1 m/s^2.
(b)(i) [2] Calculate the time taken for the train to increase its speed from 15 m/s to 28 m/s.
(b)(ii) [2] Calculate the force required to produce an acceleration of 1.1 m/s^2 for this train.
(b)(iii) [1] The train uses electric motors.

Explain why the force on the train due to the motors is greater than the value calculated in (ii).
-- mark scheme --
(a) [1] change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b)(i) [2] 12 s | (Δt =) Δv / a OR 13 / 1.1
(b)(ii) [2] 570 000 N | F = ma OR (F =) ma OR (F =) 520 000 × 1.1
(b)(iii) [1] (additional force is needed to overcome) friction OR air resistance OR drag
```
**Variant 1: FAILED: part (b) must be worth at least 1 mark** (solver: n/a, Cargo ship leaving a harbour)
**Rewritten**
```
A cargo ship pulls away from a harbour. The ship has a total mass of 380 000 kg and its engines accelerate it at 0.80 m/s^{2}.
(a) [1] Define acceleration.
(b) [0] A cargo ship has a total mass of 380 000 kg. The ship accelerates at 0.80 m/s^{2}.
(b)(i) [2] Calculate the time taken for the ship to increase its speed from 3.0 m/s to 11 m/s.
(b)(ii) [2] Calculate the resultant force required to produce an acceleration of 0.80 m/s^{2} for this ship.
(b)(iii) [1] The ship is driven by diesel engines turning propellers.

Explain why the forwards force on the ship due to the propellers is greater than the value calculated in (ii).
-- mark scheme --
(a) [1] B1: change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] C1: (t =) Δv / a OR 8.0 / 0.80 | A1: 10 s
(b)(ii) [2] C1: F = ma OR 380 000 × 0.80 | A1: 304 000 N (accept 3.0 × 10^{5} N or 3.04 × 10^{5} N)
(b)(iii) [1] B1: (additional force is needed to overcome) water resistance OR drag OR friction OR air resistance
```
changed: mass 520 000 kg -> 380 000 kg; acceleration 1.1 m/s^2 -> 0.80 m/s^2; initial speed 15 m/s -> 3.0 m/s; final speed 28 m/s -> 11 m/s; train with electric motors -> ship with diesel engines and propellers; time answer 12 s -> 10 s; force answer 570 000 N -> 304 000 N
**Variant 2: FAILED: part (b) must be worth at least 1 mark** (solver: n/a, Gravel lorry on a road)
**Rewritten**
```
A lorry carrying a load of gravel is travelling along a straight road. The lorry has a total mass of 24 000 kg and its engine accelerates it at 1.6 m/s^{2}.
(a) [1] State what is meant by acceleration.
(b) [0] A lorry has a total mass of 24 000 kg. The lorry accelerates at 1.6 m/s^{2}.
(b)(i) [2] Calculate the time taken for the lorry to increase its speed from 8.0 m/s to 20 m/s.
(b)(ii) [2] Calculate the resultant force required to produce an acceleration of 1.6 m/s^{2} for this lorry.
(b)(iii) [1] The lorry is driven by a diesel engine through its wheels.

Explain why the forwards force on the lorry from the engine is greater than the value calculated in (ii).
-- mark scheme --
(a) [1] B1: change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] C1: (t =) Δv / a OR 12 / 1.6 | A1: 7.5 s
(b)(ii) [2] C1: F = ma OR 24 000 × 1.6 | A1: 38 400 N (accept 38 000 N or 3.8 × 10^{4} N)
(b)(iii) [1] B1: (additional force is needed to overcome) friction OR air resistance OR drag
```
changed: mass 520 000 kg -> 24 000 kg; acceleration 1.1 m/s^2 -> 1.6 m/s^2; initial speed 15 m/s -> 8.0 m/s; final speed 28 m/s -> 20 m/s; train with electric motors -> lorry with diesel engine; time answer 12 s -> 7.5 s; force answer 570 000 N -> 38 400 N
**Variant 3: FAILED: the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii) in that order, not (a), (b)(i), (b)(ii), (b)(iii)** (solver: n/a, Electric ferry leaving a harbour)
**Rewritten**
```
An electric ferry has a total mass of 84 000 kg. The ferry accelerates at 0.80 m/s^{2} while leaving a harbour.
(a) [1] State what is meant by acceleration.
(b)(i) [2] The ferry accelerates at 0.80 m/s^{2}. Calculate the time taken for the speed of the ferry to increase from 3.0 m/s to 7.0 m/s.
(b)(ii) [2] Calculate the resultant force needed to produce an acceleration of 0.80 m/s^{2} for this ferry.
(b)(iii) [1] The ferry is driven by electric motors that turn propellers.

Explain why the force produced by the propellers is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] B1 change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b)(i) [2] C1 (t =) Δv / a OR 4.0 / 0.80 | A1 5.0 s
(b)(ii) [2] C1 F = ma OR (F =) 84 000 × 0.80 | A1 67 200 N (accept 67 000 N)
(b)(iii) [1] B1 (additional force is needed to overcome) water resistance OR drag OR friction (with the water) OR air resistance
```
changed: mass 520 000 kg -> 84 000 kg; acceleration 1.1 m/s^2 -> 0.80 m/s^2; initial speed 15 m/s -> 3.0 m/s; final speed 28 m/s -> 7.0 m/s; vehicle: train -> ferry; answers recalculated (5.0 s, 67 200 N); (b) stem placed in the context so that every numbered part carries marks
**Variant 4: FAILED: the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii) in that order, not (a), (b)(i), (b)(ii), (b)(iii)** (solver: n/a, Electric bus on a level road)
**Rewritten**
```
An electric bus has a total mass of 18 000 kg, including passengers. The bus accelerates at 1.5 m/s^{2} along a straight, level road.
(a) [1] Define the term acceleration.
(b)(i) [2] The bus accelerates at 1.5 m/s^{2}. Calculate the time taken for the speed of the bus to increase from 4.0 m/s to 13 m/s.
(b)(ii) [2] Calculate the resultant force needed to give the bus an acceleration of 1.5 m/s^{2}.
(b)(iii) [1] The bus is driven by an electric motor.

Explain why the driving force from the motor is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] B1 change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b)(i) [2] C1 (t =) Δv / a OR 9.0 / 1.5 | A1 6.0 s
(b)(ii) [2] C1 F = ma OR (F =) 18 000 × 1.5 | A1 27 000 N
(b)(iii) [1] B1 (additional force is needed to overcome) friction OR air resistance OR drag OR rolling resistance
```
changed: mass 520 000 kg -> 18 000 kg; acceleration 1.1 m/s^2 -> 1.5 m/s^2; initial speed 15 m/s -> 4.0 m/s; final speed 28 m/s -> 13 m/s; vehicle: train -> bus; answers recalculated (6.0 s, 27 000 N); (b) stem placed in the context so that every numbered part carries marks
**Variant 5: FAILED: part (b)(ii): the working gives 1.2e+05, which no mark point contains: check the science and the arithmetic, then fix the mark points or the working; the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii) in that order, not (a), (b)(i), (b)(ii), (b)(iii)** (solver: n/a, Electric mine locomotive pulling wagons)
**Rewritten**
```
An electric locomotive in an underground mine pulls wagons so that the total mass moved is 240 000 kg. The locomotive accelerates at 0.50 m/s^{2} along a straight, level tunnel.
(a) [1] Write down the definition of acceleration.
(b)(i) [2] The locomotive and wagons accelerate at 0.50 m/s^{2}. Calculate the time taken for their speed to increase from 2.0 m/s to 5.5 m/s.
(b)(ii) [2] Calculate the resultant force required to produce an acceleration of 0.50 m/s^{2} for the locomotive and wagons.
(b)(iii) [1] The locomotive is pulled forward by electric motors.

Explain why the force on the locomotive from the motors is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] B1 change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b)(i) [2] C1 (t =) Δv / a OR 3.5 / 0.50 | A1 7.0 s
(b)(ii) [2] C1 F = ma OR (F =) 240 000 × 0.50 | A1 120 000 N
(b)(iii) [1] B1 (additional force is needed to overcome) friction OR rolling resistance OR air resistance OR drag
```
changed: mass 520 000 kg -> 240 000 kg; acceleration 1.1 m/s^2 -> 0.50 m/s^2; initial speed 15 m/s -> 2.0 m/s; final speed 28 m/s -> 5.5 m/s; vehicle: train -> mine locomotive with wagons; answers recalculated (7.0 s, 120 000 N); (b) stem placed in the context so that every numbered part carries marks
