# Structured questions: rewriting pilot (physics-p4, 11 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.75** (167,292 tokens in, 58,504 out, 69 calls) in 6.6 minutes.

## numbers

- Tried 6; the AI judged 5 applicable (not applicable: {'The question contains no numerical values or data that can be changed (the period of about': 1}).
- Variants written: 17; passed every check: **6**; blind solver agreed: 5; uncertain (it lost marks on the original): 1; questions where it did: 0.
- Questions with at least one good variant: 3 of 5.
- Cost US$0.339 for 25 calls (about US$0.057 per question).
- Why variants failed:
  - 5 x every calculated answer is the same as the original's: the values did not change
  - 3 x label parts (a), (b), (b)(i) ...; '(b)(iii)(1)' is not a part label
  - 3 x the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii), (b)(iii)1, (b)(iii)2 in that order, not (a), (b), (b)(i),
  - 2 x label parts (a), (b), (b)(i) ...; '(b)(iii)1' is not a part label
  - 2 x most of the original's numbers are still there (-230, 0, 88, 142): change the inputs
  - 1 x solver: The speed of sound in air is given as 320 m/s, but it is normally about 330-340 m/s; this value is slightly low 

## context

- Tried 3; the AI judged 2 applicable (not applicable: {'The question is a recall item about energy resources, and its setting (generating electric': 1}).
- Variants written: 9; passed every check: **1**; blind solver agreed: 0; uncertain (it lost marks on the original): 1; questions where it did: 2.
- Questions with at least one good variant: 1 of 2.
- Cost US$0.229 for 21 calls (about US$0.076 per question).
- Why variants failed:
  - 1 x solver: The question contains a stray mark allocation '[0]' after the isotope information, which is unusual but does not
  - 1 x solver: The question is fine, though part (b) is labelled [0] marks and the "two sheets of thin card" is a little unusua
  - 1 x solver: The marks for part (b) are given as [0] although it has sub-parts with marks, and the paper stage mentions two s
  - 1 x solver: The ethanol is stated to be at its boiling point (78 °C) but is poured into a beaker and cools; this is fine. Ho
  - 1 x the wording is too close to the original: change the setting more
  - 1 x solver: Inconsistent: the water starts at its boiling point (100 °C) yet the final temperature is 94 °C, which is fine, 
  - 1 x solver: The acetone is said to start at its boiling point of 56 °C, and the final temperature is 50 °C; it is assumed th
  - 1 x solver: The question says the methanol starts at its boiling point (65 °C), yet it is also said to evaporate and cool sl

## both

- Tried 2; the AI judged 2 applicable (not applicable: none).
- Variants written: 5; passed every check: **4**; blind solver agreed: 2; uncertain (it lost marks on the original): 2; questions where it did: 1.
- Questions with at least one good variant: 2 of 2.
- Cost US$0.179 for 15 calls (about US$0.089 per question).
- Why variants failed:
  - 1 x solver: The question is inconsistent in (b): a firework display on a star-like flare in space is unrealistic, and firewo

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
Not applicable: The question contains no numerical values or data that can be changed (the period of about one second is only descriptive, and the rest is recall of methods and instruments), so a different-numbers re

### numbers p4-125 (applicable: True, control right: None, 2 calls, $0.062)
**Original**
```
(a) [1] The velocity of an object of mass m increases from u to v. State, in terms of m, u and v, the change of momentum of the object.
(b) [0] In a game of tennis, a player hits a stationary ball with his racquet.
(b)(i) [2] The racquet is in contact with the ball for 6.0 ms. The average force on the ball during this time is 400 N. Calculate the impulse on the tennis ball.
(b)(ii) [2] The mass of the ball is 0.056 kg. Calculate the speed with which the ball leaves the racquet.
(b)(iii) [0] State the energy transfer that takes place:
(b)(iii)1 [1] 1. as the ball changes shape during the contact between the racquet and the ball
(b)(iii)2 [1] 2. as the ball leaves the racquet.
-- mark scheme --
(a) [1] mv – mu or mu – mv in any form
(b)(i) [2] (impulse =) Ft in any form | (impulse =) 2.4 N s
(b)(ii) [2] Ft = mv – mu in any form OR (v – u =) Ft / m | 43 m / s
(b)(iii)1 [1] kinetic energy (of racquet) to elastic / strain energy (in ball or strings)
(b)(iii)2 [1] elastic / strain energy (in ball or strings) to kinetic energy (of ball)
```
**Variant 1: FAILED: label parts (a), (b), (b)(i) ...; '(b)(iii)1' is not a part label** (solver: n/a)
**Rewritten**
```
(a) [1] The velocity of an object of mass m increases from u to v. State, in terms of m, u and v, the change of momentum of the object.
(b) [0] In a game of tennis, a player hits a stationary ball with his racquet.
(b)(i) [2] The racquet is in contact with the ball for 8.0 ms. The average force on the ball during this time is 350 N. Calculate the impulse on the tennis ball.
(b)(ii) [2] The mass of the ball is 0.058 kg. Calculate the speed with which the ball leaves the racquet.
(b)(iii) [0] State the energy transfer that takes place:
(b)(iii)1 [1] 1. as the ball changes shape during the contact between the racquet and the ball
(b)(iii)2 [1] 2. as the ball leaves the racquet.
-- mark scheme --
(a) [1] mv – mu or mu – mv in any form
(b) [0] 
(b)(i) [2] C1: (impulse =) Ft in any form | A1: (impulse =) 2.8 N s
(b)(ii) [2] C1: Ft = mv – mu in any form OR (v – u =) Ft / m | A1: 48 m / s (48.3) (ecf from (b)(i))
(b)(iii) [0] 
(b)(iii)1 [1] kinetic energy (of racquet) to elastic / strain energy (in ball or strings)
(b)(iii)2 [1] elastic / strain energy (in ball or strings) to kinetic energy (of ball)
```
changed: contact time 6.0 ms -> 8.0 ms; force 400 N -> 350 N; mass 0.056 kg -> 0.058 kg; impulse 2.4 N s -> 2.8 N s; speed 43 m/s -> 48 m/s
**Variant 2: FAILED: label parts (a), (b), (b)(i) ...; '(b)(iii)1' is not a part label** (solver: n/a)
**Rewritten**
```
(a) [1] The velocity of an object of mass m increases from u to v. State, in terms of m, u and v, the change of momentum of the object.
(b) [0] In a game of tennis, a player hits a stationary ball with his racquet.
(b)(i) [2] The racquet is in contact with the ball for 5.0 ms. The average force on the ball during this time is 500 N. Calculate the impulse on the tennis ball.
(b)(ii) [2] The mass of the ball is 0.050 kg. Calculate the speed with which the ball leaves the racquet.
(b)(iii) [0] State the energy transfer that takes place:
(b)(iii)1 [1] 1. as the ball changes shape during the contact between the racquet and the ball
(b)(iii)2 [1] 2. as the ball leaves the racquet.
-- mark scheme --
(a) [1] mv – mu or mu – mv in any form
(b) [0] 
(b)(i) [2] C1: (impulse =) Ft in any form | A1: (impulse =) 2.5 N s
(b)(ii) [2] C1: Ft = mv – mu in any form OR (v – u =) Ft / m | A1: 50 m / s (ecf from (b)(i))
(b)(iii) [0] 
(b)(iii)1 [1] kinetic energy (of racquet) to elastic / strain energy (in ball or strings)
(b)(iii)2 [1] elastic / strain energy (in ball or strings) to kinetic energy (of ball)
```
changed: contact time 6.0 ms -> 5.0 ms; force 400 N -> 500 N; mass 0.056 kg -> 0.050 kg; impulse 2.4 N s -> 2.5 N s; speed 43 m/s -> 50 m/s
**Variant 3: FAILED: label parts (a), (b), (b)(i) ...; '(b)(iii)(1)' is not a part label; the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii), (b)(iii)1, (b)(iii)2 in that order, not (a), (b), (b)(i), (b)(ii), (b)(iii), (b)(iii)(1), (b)(iii)(2)** (solver: n/a)
**Rewritten**
```
(a) [1] The velocity of an object of mass m increases from u to v. State, in terms of m, u and v, the change of momentum of the object.
(b) [0] In a game of tennis, a player hits a stationary ball with his racquet.
(b)(i) [2] The racquet is in contact with the ball for 8.0 ms. The average force on the ball during this time is 350 N. Calculate the impulse on the tennis ball.
(b)(ii) [2] The mass of the ball is 0.050 kg. Calculate the speed with which the ball leaves the racquet.
(b)(iii) [0] State the energy transfer that takes place:
(b)(iii)(1) [1] 1. as the ball changes shape during the contact between the racquet and the ball
(b)(iii)(2) [1] 2. as the ball leaves the racquet.
-- mark scheme --
(a) [1] mv – mu or mu – mv in any form
(b) [0] 
(b)(i) [2] C1: (impulse =) Ft in any form | A1: (impulse =) 2.8 N s
(b)(ii) [2] C1: Ft = mv – mu in any form OR (v – u =) Ft / m | A1: 56 m / s (ecf from (b)(i))
(b)(iii) [0] 
(b)(iii)(1) [1] B1: kinetic energy (of racquet) to elastic / strain energy (in ball or strings)
(b)(iii)(2) [1] B1: elastic / strain energy (in ball or strings) to kinetic energy (of ball)
```
changed: contact time 6.0 ms -> 8.0 ms; force 400 N -> 350 N; mass 0.056 kg -> 0.050 kg; impulse 2.4 N s -> 2.8 N s; speed 43 m/s -> 56 m/s
**Variant 4: FAILED: label parts (a), (b), (b)(i) ...; '(b)(iii)(1)' is not a part label; the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii), (b)(iii)1, (b)(iii)2 in that order, not (a), (b), (b)(i), (b)(ii), (b)(iii), (b)(iii)(1), (b)(iii)(2)** (solver: n/a)
**Rewritten**
```
(a) [1] The velocity of an object of mass m increases from u to v. State, in terms of m, u and v, the change of momentum of the object.
(b) [0] In a game of tennis, a player hits a stationary ball with his racquet.
(b)(i) [2] The racquet is in contact with the ball for 5.0 ms. The average force on the ball during this time is 520 N. Calculate the impulse on the tennis ball.
(b)(ii) [2] The mass of the ball is 0.065 kg. Calculate the speed with which the ball leaves the racquet.
(b)(iii) [0] State the energy transfer that takes place:
(b)(iii)(1) [1] 1. as the ball changes shape during the contact between the racquet and the ball
(b)(iii)(2) [1] 2. as the ball leaves the racquet.
-- mark scheme --
(a) [1] mv – mu or mu – mv in any form
(b) [0] 
(b)(i) [2] C1: (impulse =) Ft in any form | A1: (impulse =) 2.6 N s
(b)(ii) [2] C1: Ft = mv – mu in any form OR (v – u =) Ft / m | A1: 40 m / s (ecf from (b)(i))
(b)(iii) [0] 
(b)(iii)(1) [1] B1: kinetic energy (of racquet) to elastic / strain energy (in ball or strings)
(b)(iii)(2) [1] B1: elastic / strain energy (in ball or strings) to kinetic energy (of ball)
```
changed: contact time 6.0 ms -> 5.0 ms; force 400 N -> 520 N; mass 0.056 kg -> 0.065 kg; impulse 2.4 N s -> 2.6 N s; speed 43 m/s -> 40 m/s
**Variant 5: FAILED: label parts (a), (b), (b)(i) ...; '(b)(iii)(1)' is not a part label; the parts must be exactly (a), (b), (b)(i), (b)(ii), (b)(iii), (b)(iii)1, (b)(iii)2 in that order, not (a), (b), (b)(i), (b)(ii), (b)(iii), (b)(iii)(1), (b)(iii)(2)** (solver: n/a)
**Rewritten**
```
(a) [1] The velocity of an object of mass m increases from u to v. State, in terms of m, u and v, the change of momentum of the object.
(b) [0] In a game of tennis, a player hits a stationary ball with his racquet.
(b)(i) [2] The racquet is in contact with the ball for 7.0 ms. The average force on the ball during this time is 300 N. Calculate the impulse on the tennis ball.
(b)(ii) [2] The mass of the ball is 0.070 kg. Calculate the speed with which the ball leaves the racquet.
(b)(iii) [0] State the energy transfer that takes place:
(b)(iii)(1) [1] 1. as the ball changes shape during the contact between the racquet and the ball
(b)(iii)(2) [1] 2. as the ball leaves the racquet.
-- mark scheme --
(a) [1] mv – mu or mu – mv in any form
(b) [0] 
(b)(i) [2] C1: (impulse =) Ft in any form | A1: (impulse =) 2.1 N s
(b)(ii) [2] C1: Ft = mv – mu in any form OR (v – u =) Ft / m | A1: 30 m / s (ecf from (b)(i))
(b)(iii) [0] 
(b)(iii)(1) [1] B1: kinetic energy (of racquet) to elastic / strain energy (in ball or strings)
(b)(iii)(2) [1] B1: elastic / strain energy (in ball or strings) to kinetic energy (of ball)
```
changed: contact time 6.0 ms -> 7.0 ms; force 400 N -> 300 N; mass 0.056 kg -> 0.070 kg; impulse 2.4 N s -> 2.1 N s; speed 43 m/s -> 30 m/s

### numbers p4-210 (applicable: True, control right: True, 5 calls, $0.056)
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
**Variant 1: OK** (solver: agree, blind score 8/9)
**Rewritten**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 0.80 g/cm^{3}. The volume of liquid in the test-tube is 60 cm^{3}.

The liquid reaches its boiling point. It now absorbs 24 000 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] B1: molecules in a liquid are closer together (than in a gas) | B1: molecules in a liquid move only small distances between collisions / do not move freely / slide past each other | B1: molecules in a gas are far apart and move freely / randomly (accept: in clusters for liquid)
(b) [2] B1: molecules move faster / gain (kinetic) energy | B1: molecules move apart (on average) / liquid expands
(c)(i) [1] B1: molecules overcome the forces between them / gain potential energy as the liquid boils
(c)(ii) [3] C1: m = ρV (in any form) or 0.80 × 60 or 48 (g) | C1: l_{v} = Q ÷ m (in any form) or 24 000 / 48 | A1: 500 J / g or 5.0 × 10^{5} J / kg
```
changed: density 0.86 -> 0.80 g/cm^3; volume 50 -> 60 cm^3; energy 18 000 -> 24 000 J; answer 420 J/g -> 500 J/g
![alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-1-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-1-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-1-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 8/9)
**Rewritten**
```
A large test-tube contains a liquid at room temperature. An electric heater is immersed in the liquid and is switched on. Thermal energy is supplied to the liquid by the heater. The temperature of the liquid increases until it reaches its boiling point. The liquid then starts to change into gas.
(a) [3] Describe, in terms of molecules and their motion, how a liquid differs from a gas.
(b) [2] Describe what happens to molecules of the liquid as its temperature begins to increase.
(c)(i) [1] Explain, in terms of molecules, why a supply of thermal energy is needed to change the liquid into a gas.
(c)(ii) [3] The density of the liquid in the test-tube is 0.92 g/cm^{3}. The volume of liquid in the test-tube is 40 cm^{3}.

The liquid reaches its boiling point. It now absorbs 14 720 J of thermal energy and all of the liquid changes into a gas.

Calculate the specific latent heat of vaporisation of this liquid.
-- mark scheme --
(a) [3] B1: molecules in a liquid are close(r) together (than in a gas) | B1: molecules in a liquid move only small distances between collisions / do not move freely / slide past each other | B1: molecules in a gas are far apart and move freely / randomly (accept: in clusters for liquid)
(b) [2] B1: molecules move faster / gain (kinetic) energy | B1: molecules move apart (on average) / liquid expands
(c)(i) [1] B1: molecules overcome the forces between them / gain potential energy as the liquid boils
(c)(ii) [3] C1: m = ρV (in any form) or 0.92 × 40 or 36.8 (g) | C1: l_{v} = Q ÷ m (in any form) or 14 720 / 36.8 | A1: 400 J / g or 4.0 × 10^{5} J / kg
```
changed: density 0.86 -> 0.92 g/cm^3; volume 50 -> 40 cm^3; energy 18 000 -> 14 720 J; answer 420 J/g -> 400 J/g
notes: check: Parts (a) to (c)(i) are unchanged. In (c)(ii), 0.92 × 40 = 36.8 g and 14 720 / 36.8 = 400 J/g, so the answer is exact. The mass is a decimal
![alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-2-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-2-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-2-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-210-numbers-2-ms1.png)

### numbers p4-357 (applicable: True, control right: True, 10 calls, $0.068)
**Original**
```
A vibrating source on a ship produces a sound wave that travels through the ocean. The wave produced is a longitudinal wave.
(a) [3] Explain what is meant by the term longitudinal wave.
(b) [0] The frequency of the sound wave is 800 Hz.
(b)(i) [1] The speed of sound in air is 330 m / s.

State a typical value for the speed of sound in a liquid.
(b)(ii) [2] Using your value from (b)(i), calculate the wavelength of the sound wave in the ocean.
-- mark scheme --
(a) [3] Particles / molecules / water / medium vibrate | Vibration is in the direction travel of the wave | Has compressions and rarefactions
(b)(i) [1] Value in range from 900 m / s to 2000 m / s
(b)(ii) [2] v = fλ in any form OR (λ =) v / f OR answer to (b)(i) / 800 | correct evaluation with unit (m)
```
**Variant 1: OK** (solver: uncertain, blind score 6/6)
**Rewritten**
```
A vibrating source on a research vessel produces a sound wave that travels through the sea. The wave produced is a longitudinal wave.
(a) [3] Explain what is meant by the term longitudinal wave.
(b) [0] The frequency of the sound wave is 600 Hz.
(b)(i) [1] The speed of sound in air is 340 m / s.

State a typical value for the speed of sound in a liquid.
(b)(ii) [2] Using your value from (b)(i), calculate the wavelength of the sound wave in the sea.
-- mark scheme --
(a) [3] Particles / molecules / water / medium vibrate | Vibration is in the direction of travel of the wave (parallel to the direction of energy transfer) | Has compressions and rarefactions
(b) [0] 
(b)(i) [1] B1 Value in range from 900 m / s to 2000 m / s
(b)(ii) [2] C1 v = fλ in any form OR (λ =) v / f | A1 answer to (b)(i) / 600, correct evaluation with unit (m); e.g. 1500 / 600 = 2.5 m (ecf from (b)(i))
```
changed: frequency 800 Hz -> 600 Hz; speed of sound in air 330 m / s -> 340 m / s; ship -> research vessel, ocean -> sea (wording only)
![alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-1-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-1-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-1-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-1-ms1.png)
**Variant 2: FAILED: solver: The speed of sound in air is given as 320 m/s, but it is normally about 330-340 m/s; this value is slightly low but does not affect the answer. Also, part (b) i** (solver: problem, blind score 6/6)
**Rewritten**
```
A vibrating source on a fishing boat produces a sound wave that travels through the water of a lake. The wave produced is a longitudinal wave.
(a) [3] Explain what is meant by the term longitudinal wave.
(b) [0] The frequency of the sound wave is 1200 Hz.
(b)(i) [1] The speed of sound in air is 320 m / s.

State a typical value for the speed of sound in a liquid.
(b)(ii) [2] Using your value from (b)(i), calculate the wavelength of the sound wave in the water.
-- mark scheme --
(a) [3] Particles / molecules / water / medium vibrate | Vibration is in the direction of travel of the wave (parallel to the direction of energy transfer) | Has compressions and rarefactions
(b) [0] 
(b)(i) [1] B1 Value in range from 900 m / s to 2000 m / s
(b)(ii) [2] C1 v = fλ in any form OR (λ =) v / f | A1 answer to (b)(i) / 1200, correct evaluation with unit (m); e.g. 1440 / 1200 = 1.2 m (ecf from (b)(i))
```
changed: frequency 800 Hz -> 1200 Hz; speed of sound in air 330 m / s -> 320 m / s; ship -> fishing boat, ocean -> lake (wording only)
**Variant 3: OK** (solver: agree, blind score 6/6)
**Rewritten**
```
A vibrating source on a research boat produces a sound wave that travels through the sea. The wave produced is a longitudinal wave.
(a) [3] Explain what is meant by the term longitudinal wave.
(b) [0] The frequency of the sound wave is 500 Hz.
(b)(i) [1] The speed of sound in air is 340 m/s.

State a typical value for the speed of sound in a liquid.
(b)(ii) [2] Using your value from (b)(i), calculate the wavelength of the sound wave in the sea.
-- mark scheme --
(a) [3] Particles / molecules / water / medium vibrate | Vibration is in the same direction as / parallel to the direction of travel of the wave | Has compressions and rarefactions
(b) [0] 
(b)(i) [1] B1: value in range from 900 m/s to 2000 m/s
(b)(ii) [2] C1: v = fλ in any form OR λ = v / f OR answer to (b)(i) / 500 | A1: correct evaluation with unit (m), e.g. 1500 / 500 = 3.0 m (ecf from (b)(i))
```
changed: frequency 800 Hz -> 500 Hz; speed of sound in air 330 m/s -> 340 m/s; ship -> research boat, ocean -> sea (wording only)
![alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-3-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-3-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-3-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-357-numbers-3-ms1.png)
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree, blind score 6/6)
**Rewritten**
```
A vibrating source on a fishing vessel produces a sound wave that travels through the water. The wave produced is a longitudinal wave.
(a) [3] Explain what is meant by the term longitudinal wave.
(b) [0] The frequency of the sound wave is 1200 Hz.
(b)(i) [1] The speed of sound in air is 330 m/s.

State a typical value for the speed of sound in a liquid.
(b)(ii) [2] Using your value from (b)(i), calculate the wavelength of the sound wave in the water.
-- mark scheme --
(a) [3] Particles / molecules / water / medium vibrate | Vibration is in the same direction as / parallel to the direction of travel of the wave | Has compressions and rarefactions
(b) [0] 
(b)(i) [1] B1: value in range from 900 m/s to 2000 m/s
(b)(ii) [2] C1: v = fλ in any form OR λ = v / f OR answer to (b)(i) / 1200 | A1: correct evaluation with unit (m), e.g. 1500 / 1200 = 1.25 m (ecf from (b)(i))
```
changed: frequency 800 Hz -> 1200 Hz; ship -> fishing vessel, ocean -> water (wording only)
notes: check: Frequency of 1200 Hz is slightly harder to divide by than 800 Hz, and gives a non-terminating or awkward decimal for some values in range (e

### numbers p4-515 (applicable: True, control right: None, 2 calls, $0.071)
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
**Variant 1: FAILED: most of the original's numbers are still there (-230, 0, 88, 142): change the inputs; every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of radium-230 consists of 88 protons and 142 neutrons. Radium-230 is radioactive and decays by β (beta)-emission to an isotope of actinium. The symbol for radium is Ra and the symbol for actinium is Ac.

Write down the nuclide equation for this decay.
(c) [2] The half-life of radium-230 is 62 min. A sample contains 7.2 × 10^{-12} g of radium-230.

Calculate the mass of radium in the sample after 248 min.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 proton number = 2 | B1 nucleon number = 4
(a)(ii) [1] B1 3.2 × 10^{-19} (C)
(b) [3] B1 nucleon numbers 230 on the left AND 230 on the right | B1 Ra with proton number 88 on the left AND Ac with proton number 89 on the right | B1 β-particle written as 0/-1 β (full equation: 230/88 Ra → 230/89 Ac + 0/-1 β); any two of these points give 2 marks, all three give 3 marks
(c) [2] C1 4 half-lives OR 7.2 × 10^{-12} / 16 OR 7.2 × 10^{-12} / 2^{4} | A1 4.5 × 10^{-13} (g)
```
changed: half-life 93 min -> 62 min; initial mass 9.6 × 10^{-12} g -> 7.2 × 10^{-12} g; time 279 min -> 248 min (4 half-lives); answer to (c): 1.2 × 10^{-12} g -> 4.5 × 10^{-13} g
**Variant 2: FAILED: most of the original's numbers are still there (-230, 0, 88, 142): change the inputs; every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of radium-230 consists of 88 protons and 142 neutrons. Radium-230 is radioactive and decays by β (beta)-emission to an isotope of actinium. The symbol for radium is Ra and the symbol for actinium is Ac.

Write down the nuclide equation for this decay.
(c) [2] The half-life of radium-230 is 54 min. A sample contains 6.4 × 10^{-12} g of radium-230.

Calculate the mass of radium in the sample after 270 min.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 proton number = 2 | B1 nucleon number = 4
(a)(ii) [1] B1 3.2 × 10^{-19} (C)
(b) [3] B1 nucleon numbers 230 on the left AND 230 on the right | B1 Ra with proton number 88 on the left AND Ac with proton number 89 on the right | B1 β-particle written as 0/-1 β (full equation: 230/88 Ra → 230/89 Ac + 0/-1 β); any two of these points give 2 marks, all three give 3 marks
(c) [2] C1 5 half-lives OR 6.4 × 10^{-12} / 32 OR 6.4 × 10^{-12} / 2^{5} | A1 2.0 × 10^{-13} (g)
```
changed: half-life 93 min -> 54 min; initial mass 9.6 × 10^{-12} g -> 6.4 × 10^{-12} g; time 279 min -> 270 min (5 half-lives); answer to (c): 1.2 × 10^{-12} g -> 2.0 × 10^{-13} g
**Variant 3: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of bismuth-210 consists of 83 protons and 127 neutrons. Bismuth-210 is radioactive and decays by β (beta)-emission to an isotope of polonium. The symbol for bismuth is Bi and the symbol for polonium is Po.

Write down the nuclide equation for this decay.
(c) [2] The half-life of bismuth-210 is 5.0 days. A sample contains 7.6 × 10^{-12} g of bismuth-210.

Calculate the mass of bismuth in the sample after 10 days.
-- mark scheme --
(a) [0] 
(a)(i) [2] (proton number) 2 | (nucleon number) 4
(a)(ii) [1] 3.2 × 10^{-19} (C)
(b) [3] 210/83 Bi → 210/84 Po + 0/-1 β (A3) OR any two from the next points for 2 marks: | nucleon numbers 210 on left AND 210 on right / Bi and proton number 83 on left AND Po and proton number 84 on right | 0/-1 β (accept e for β)
(c) [2] 2 half-lives OR 7.6 × 10^{-12} / 4 OR 7.6 × 10^{-12} / 2^{2} | (mass =) 1.9 × 10^{-12} g
```
changed: nuclide radium-230 (88 p, 142 n) -> bismuth-210 (83 p, 127 n), daughter actinium -> polonium; half-life 93 min -> 5.0 days; initial mass 9.6 × 10^-12 g -> 7.6 × 10^-12 g; time 279 min -> 10 days (2 half-lives)
**Variant 4: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of lead-210 consists of 82 protons and 128 neutrons. Lead-210 is radioactive and decays by β (beta)-emission to an isotope of bismuth. The symbol for lead is Pb and the symbol for bismuth is Bi.

Write down the nuclide equation for this decay.
(c) [2] The half-life of lead-210 is 22 years. A sample contains 7.2 × 10^{-12} g of lead-210.

Calculate the mass of lead in the sample after 88 years.
-- mark scheme --
(a) [0] 
(a)(i) [2] (proton number) 2 | (nucleon number) 4
(a)(ii) [1] 3.2 × 10^{-19} (C)
(b) [3] 210/82 Pb → 210/83 Bi + 0/-1 β (A3) OR any two from the next points for 2 marks: | nucleon numbers 210 on left AND 210 on right / Pb and proton number 82 on left AND Bi and proton number 83 on right | 0/-1 β (accept e for β)
(c) [2] 4 half-lives OR 7.2 × 10^{-12} / 16 OR 7.2 × 10^{-12} / 2^{4} | (mass =) 4.5 × 10^{-13} g
```
changed: nuclide radium-230 (88 p, 142 n) -> lead-210 (82 p, 128 n), daughter actinium -> bismuth; half-life 93 min -> 22 years; initial mass 9.6 × 10^-12 g -> 7.2 × 10^-12 g; time 279 min -> 88 years (4 half-lives)
**Variant 5: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
(a) [0] The magnitude of the charge on a β (beta)-particle is 1.6 × 10^{-19} C.
(a)(i) [2] State the proton number and nucleon number of an α (alpha)-particle.
(a)(ii) [1] Determine the magnitude of the charge of an α (alpha)-particle.
(b) [3] A nucleus of thorium-234 consists of 90 protons and 144 neutrons. Thorium-234 is radioactive and decays by β (beta)-emission to an isotope of protactinium. The symbol for thorium is Th and the symbol for protactinium is Pa.

Write down the nuclide equation for this decay.
(c) [2] The half-life of thorium-234 is 24 days. A sample contains 8.0 × 10^{-12} g of thorium-234.

Calculate the mass of thorium in the sample after 120 days.
-- mark scheme --
(a) [0] 
(a)(i) [2] (proton number) 2 | (nucleon number) 4
(a)(ii) [1] 3.2 × 10^{-19} (C)
(b) [3] 234/90 Th → 234/91 Pa + 0/-1 β (A3) OR any two from the next points for 2 marks: | nucleon numbers 234 on left AND 234 on right / Th and proton number 90 on left AND Pa and proton number 91 on right | 0/-1 β (accept e for β)
(c) [2] 5 half-lives OR 8.0 × 10^{-12} / 32 OR 8.0 × 10^{-12} / 2^{5} | (mass =) 2.5 × 10^{-13} g
```
changed: nuclide radium-230 (88 p, 142 n) -> thorium-234 (90 p, 144 n), daughter actinium -> protactinium; half-life 93 min -> 24 days; initial mass 9.6 × 10^-12 g -> 8.0 × 10^-12 g; time 279 min -> 120 days (5 half-lives)

### numbers p4-564 (applicable: True, control right: True, 5 calls, $0.069)
**Original**
```
The Milky Way is one of many billions of galaxies. Each galaxy contains many billions of stable stars.
(a) [3] Stable stars transfer energy into space by emitting electromagnetic radiation from their surfaces.

Describe what happens in the core of a stable star to release energy that is eventually transferred into space.
(b) [0] On the Earth, light from a distant galaxy is observed and analysed by astronomers. This information is used to determine the speed at which the galaxy is moving away from the Earth.
(b)(i) [2] Describe how the observed light is different from when it was emitted.
(b)(ii) [1] State the quantity that astronomers use to determine the speed at which the galaxy is moving away.
(c) [0] The Hubble constant H0 is equal to 2.2 × 10^-18 per second.
(c)(i) [2] Calculate the distance from the Earth of a galaxy that is moving away at a speed of 1.3 × 10^7 m/s.
(c)(ii) [2] Calculate an estimate for the age of the Universe. Give your answer in years.
-- mark scheme --
(a) [3] hydrogen nuclei fuse to become helium nuclei | nuclear reactions OR (nuclear) fusion | hydrogen fuses into helium
(b)(i) [2] (observed) wavelength is longer / wavelength is shifted towards the red end of the spectrum | (light from galaxy) redshifted / shifted towards red (end of spectrum)
(b)(ii) [1] change in wavelength (or starlight due to redshift)
(c)(i) [2] 5.9 × 10^24 m | H0 = v/d OR (d =) v / H0 OR 1.3 × 10^7 / 2.2 × 10^-18 OR 5.9 × 10^N (m)
(c)(ii) [2] 1.4 × 10^10 (years) | (age =) 1 / H0 or 1 / 2.2 × 10^-18 or 4.5 × 10^17
```
**Variant 1: OK** (solver: agree, blind score 10/10)
**Rewritten**
```
The Milky Way is one of many billions of galaxies. Each galaxy contains many billions of stable stars.
(a) [3] Stable stars transfer energy into space by emitting electromagnetic radiation from their surfaces.

Describe what happens in the core of a stable star to release energy that is eventually transferred into space.
(b) [0] On the Earth, light from a distant galaxy is observed and analysed by astronomers. This information is used to determine the speed at which the galaxy is moving away from the Earth.
(b)(i) [2] Describe how the observed light is different from when it was emitted.
(b)(ii) [1] State the quantity that astronomers use to determine the speed at which the galaxy is moving away.
(c) [0] The Hubble constant H_{0} is equal to 2.5 × 10^{-18} per second.
(c)(i) [2] Calculate the distance from the Earth of a galaxy that is moving away at a speed of 1.5 × 10^{7} m/s.
(c)(ii) [2] Calculate an estimate for the age of the Universe. Give your answer in years.
-- mark scheme --
(a) [3] hydrogen nuclei (are involved) | nuclear fusion / nuclei fuse / join together | to form helium nuclei (and release energy)
(b) [0] 
(b)(i) [2] (observed) wavelength is longer / wavelengths increased | light is redshifted / shifted towards the red end of the spectrum
(b)(ii) [1] change in wavelength (or in frequency) of the light due to redshift
(c) [0] 
(c)(i) [2] C1: H_{0} = v / d OR d = v / H_{0} OR 1.5 × 10^{7} / 2.5 × 10^{-18} | A1: 6.0 × 10^{24} (m)
(c)(ii) [2] C1: age = 1 / H_{0} OR 1 / 2.5 × 10^{-18} OR 4.0 × 10^{17} (s) | A1: 1.3 × 10^{10} (years)
```
changed: H_{0} 2.2 × 10^{-18} per s -> 2.5 × 10^{-18} per s; speed of galaxy 1.3 × 10^{7} m/s -> 1.5 × 10^{7} m/s; answers recalculated: d = 6.0 × 10^{24} m; age = 4.0 × 10^{17} s = 1.3 × 10^{10} years
notes: check: examiner said: Sheet 1 (a) is worth 3 marks but its mark scheme lists only one or two alternative points (hydrogen fuses into helium), so it cannot be spli
![alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-1-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-1-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-1-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 10/10)
**Rewritten**
```
The Milky Way is one of many billions of galaxies. Each galaxy contains many billions of stable stars.
(a) [3] Stable stars transfer energy into space by emitting electromagnetic radiation from their surfaces.

Describe what happens in the core of a stable star to release energy that is eventually transferred into space.
(b) [0] On the Earth, light from a distant galaxy is observed and analysed by astronomers. This information is used to determine the speed at which the galaxy is moving away from the Earth.
(b)(i) [2] Describe how the observed light is different from when it was emitted.
(b)(ii) [1] State the quantity that astronomers use to determine the speed at which the galaxy is moving away.
(c) [0] The Hubble constant H_{0} is equal to 1.9 × 10^{-18} per second.
(c)(i) [2] Calculate the distance from the Earth of a galaxy that is moving away at a speed of 9.5 × 10^{6} m/s.
(c)(ii) [2] Calculate an estimate for the age of the Universe. Give your answer in years.
-- mark scheme --
(a) [3] hydrogen nuclei (are involved) | nuclear fusion / nuclei fuse / join together | to form helium nuclei (and release energy)
(b) [0] 
(b)(i) [2] (observed) wavelength is longer / wavelengths increased | light is redshifted / shifted towards the red end of the spectrum
(b)(ii) [1] change in wavelength (or in frequency) of the light due to redshift
(c) [0] 
(c)(i) [2] C1: H_{0} = v / d OR d = v / H_{0} OR 9.5 × 10^{6} / 1.9 × 10^{-18} | A1: 5.0 × 10^{24} (m)
(c)(ii) [2] C1: age = 1 / H_{0} OR 1 / 1.9 × 10^{-18} OR 5.3 × 10^{17} (s) | A1: 1.7 × 10^{10} (years)
```
changed: H_{0} 2.2 × 10^{-18} per s -> 1.9 × 10^{-18} per s; speed of galaxy 1.3 × 10^{7} m/s -> 9.5 × 10^{6} m/s; answers recalculated: d = 5.0 × 10^{24} m; age = 5.3 × 10^{17} s = 1.7 × 10^{10} years
notes: check: examiner said: Sheet 1 (a) is worth 3 marks but its mark scheme lists only one or two alternative points (hydrogen fuses into helium), so it cannot be spli
![alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-2-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-2-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-2-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-564-numbers-2-ms1.png)

### context p4-91 (applicable: False, control right: None, 1 calls, $0.015)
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
Not applicable: The question is a recall item about energy resources, and its setting (generating electricity from energy stored in water) is the thing being tested, so changing the setting would change the science a

### context p4-526 (applicable: True, control right: False, 10 calls, $0.089)
**Original**
```
A radiation detector is placed on the bench in a laboratory. It detects a background count rate of 40 counts/minute.
(a) [2] State what is meant by background radiation. Suggest one source for it.
(b) [0] A sample containing atoms of the radioactive isotope polonium-208 is removed from a lead container and brought close to the detector. The average count rate increases to 890 counts/minute.

When two sheets of paper are inserted between the sample and the detector, the average count rate returns to 40 counts/minute.

Polonium-208 is represented by the symbol 208/84 Po. It decays to an isotope of lead (Pb).
(b)(i) [2] Deduce the type of radiation emitted by polonium-208. Explain your answer.
(b)(ii) [3] Write down the nuclide equation for the decay of polonium-208.
-- mark scheme --
(a) [2] radiation that is always present or due to environment or in everyday life | soil / rocks / earth / cosmic rays / space / Sun / weapons testing / radon / nuclear waste
(b)(i) [2] alpha-emission (only) | alpha-particles do not penetrate (two sheets of) paper or β-particles and γ-rays pass through (two sheets of) paper
(b)(ii) [3] 208/84 Po → 4/2 α / 4/2 He (B1) | 204 Pb... or 82 Pb (C1) | 204/82 Pb (A1)
```
**Variant 1: OK** (solver: uncertain, blind score 7/7, School science room, radium-224 sample)
**Rewritten**
```
A radiation detector is placed on a bench in a school science room. With no source nearby, it detects a background count rate of 40 counts/minute.
(a) [2] State what is meant by background radiation. Suggest one source for it.
(b) [0] A technician takes a sealed sample of the radioactive isotope radium-224 from its storage box and holds it close to the detector. The average count rate increases to 760 counts/minute.

When two sheets of notebook paper are placed between the sample and the detector, the average count rate falls back to 40 counts/minute.

Radium-224 is represented by the symbol 224/88 Ra. It decays to an isotope of radon (Rn).
(b)(i) [2] Deduce the type of radiation emitted by radium-224. Explain your answer.
(b)(ii) [3] Write down the nuclide equation for the decay of radium-224.
-- mark scheme --
(a) [2] B1: radiation that is always present / in the environment / in everyday life | B1: one source from: soil / rocks / earth / cosmic rays / space / Sun / weapons testing / radon / nuclear waste / accept food or buildings
(b) [0] 
(b)(i) [2] B1: alpha-emission (only) | B1: alpha-particles do not penetrate (two sheets of) paper OR beta-particles and gamma-rays pass through (two sheets of) paper
(b)(ii) [3] B1: 224/88 Ra → 4/2 α / 4/2 He as one product | C1: radon with proton number 86 (Rn-220 / 86 Rn) | A1: 224/88 Ra → 220/86 Rn + 4/2 He (nucleon number 220, proton number 86)
```
changed: polonium-208 -> radium-224 (88 protons, 224 nucleons); daughter lead -> radon-220 (86 protons); source count rate 890 -> 760 counts/minute; laboratory -> school science room; lead container -> storage box; paper -> notebook paper
notes: check: Parts (a), (b)(i) and (b)(ii) keep the same command words and mark allocations. Radium-224 does decay by alpha emission to radon-220 (Z=86),
![alternatives-structured-pilot2-images/physics-p4-p4-526-context-1-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-526-context-1-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-526-context-1-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-526-context-1-ms1.png)
**Variant 2: FAILED: solver: The question contains a stray mark allocation '[0]' after the isotope information, which is unusual but does not affect the answers; also the sample is said to ** (solver: problem, blind score 7/7, University teaching lab, americium-241 sample)
**Rewritten**
```
A Geiger counter is placed on a table in a university teaching lab. With no source nearby, it records a background count rate of 40 counts/minute.
(a) [2] State what is meant by background radiation. Suggest one source for it.
(b) [0] A student takes a sealed sample of the radioactive isotope americium-241 from a shielded cabinet and holds it close to the counter. The average count rate rises to 1250 counts/minute.

When two sheets of printer paper are placed between the sample and the counter, the average count rate drops to 40 counts/minute.

Americium-241 is represented by the symbol 241/95 Am. It decays to an isotope of neptunium (Np).
(b)(i) [2] Deduce the type of radiation emitted by americium-241. Explain your answer.
(b)(ii) [3] Write down the nuclide equation for the decay of americium-241.
-- mark scheme --
(a) [2] B1: radiation that is always present / in the environment / in everyday life | B1: one source from: soil / rocks / earth / cosmic rays / space / Sun / weapons testing / radon / nuclear waste
(b) [0] 
(b)(i) [2] B1: alpha-emission (only) | B1: alpha-particles do not penetrate (two sheets of) paper OR beta-particles and gamma-rays pass through (two sheets of) paper
(b)(ii) [3] B1: 241/95 Am → 4/2 α / 4/2 He as one product | C1: neptunium with proton number 93 (Np-237 / 93 Np) | A1: 241/95 Am → 237/93 Np + 4/2 He (nucleon number 237, proton number 93)
```
changed: polonium-208 -> americium-241 (95 protons, 241 nucleons); daughter lead -> neptunium-237 (93 protons); source count rate 890 -> 1250 counts/minute; laboratory bench -> teaching lab table; detector -> Geiger counter; lead container -> shielded cabinet; paper -> printer paper
**Variant 3: FAILED: solver: The question is fine, though part (b) is labelled [0] marks and the "two sheets of thin card" is a little unusual; it does not stop the question being answered.** (solver: problem, blind score 7/7, School science room with a Geiger-Müller counter and radium-224 dish)
**Rewritten**
```
A Geiger-Müller counter is set up on a table in a school science room. With no source nearby, it records a background count rate of 40 counts/minute.
(a) [2] State what is meant by background radiation. Suggest one source of it.
(b) [0] A sealed dish containing atoms of the radioactive isotope radium-224 is taken from a storage box and held close to the counter. The average count rate rises to 1250 counts/minute. When two sheets of thin card are placed between the dish and the counter, the average count rate falls back to 40 counts/minute. Radium-224 is represented by the symbol 224/88 Ra. It decays to an isotope of radon (Rn).
(b)(i) [2] Deduce the type of radiation emitted by radium-224. Explain your answer.
(b)(ii) [3] Write down the nuclide equation for the decay of radium-224.
-- mark scheme --
(a) [2] B1: radiation that is always present / radiation from the environment / in everyday life | B1: any one source: soil / rocks / the ground / cosmic rays / space / the Sun / radon gas / nuclear weapons testing / nuclear waste / food (accept buildings / medical sources)
(b) [0] 
(b)(i) [2] B1: alpha-emission (only) | B1: alpha-particles do not penetrate (two sheets of) card OR beta-particles and gamma-rays would pass through (two sheets of) card
(b)(ii) [3] B1: 224/88 Ra → 4/2 α (or 4/2 He) as a product | C1: radon with nucleon number 220 or proton number 86 | A1: 224/88 Ra → 220/86 Rn + 4/2 α (or 4/2 He)
```
changed: bench radiation detector -> Geiger-Müller counter on a table; polonium-208 -> radium-224 (Ra, Z = 88); daughter lead-204 -> radon-220 (Rn, Z = 86); count rate with source 890 -> 1250 counts/minute; paper -> thin card; lead container -> storage box
**Variant 4: FAILED: solver: The marks for part (b) are given as [0] although it has sub-parts with marks, and the paper stage mentions two sheets whereas one sheet is enough to show alpha;** (solver: problem, blind score 7/7, Physics classroom with ratemeter and thorium-228 sample)
**Rewritten**
```
A student is investigating radioactivity in a physics classroom. A ratemeter connected to a detector tube shows a background count rate of 40 counts/minute when no source is present.
(a) [2] State what is meant by background radiation. Suggest one source of it.
(b) [0] A teacher takes a small sample of the radioactive isotope thorium-228 from a shielded storage case and holds it near the detector tube. The average count rate increases to 760 counts/minute. When a single sheet of writing paper and a second sheet of paper are placed between the sample and the tube, the average count rate returns to 40 counts/minute. Thorium-228 is represented by the symbol 228/90 Th. It decays to an isotope of radium (Ra).
(b)(i) [2] Deduce the type of radiation emitted by thorium-228. Explain your answer.
(b)(ii) [3] Write down the nuclide equation for the decay of thorium-228.
-- mark scheme --
(a) [2] B1: radiation that is always present / radiation from the surroundings / in everyday life | B1: any one source: rocks / soil / the ground / cosmic rays / space / the Sun / radon gas / nuclear weapons testing / nuclear waste (accept food / building materials)
(b) [0] 
(b)(i) [2] B1: alpha-emission (only) | B1: alpha-particles are stopped by (two sheets of) paper OR beta-particles and gamma-rays would pass through (two sheets of) paper
(b)(ii) [3] B1: 228/90 Th → 4/2 α (or 4/2 He) as a product | C1: radium with nucleon number 224 or proton number 88 | A1: 228/90 Th → 224/88 Ra + 4/2 α (or 4/2 He)
```
changed: laboratory bench detector -> ratemeter with detector tube in classroom; polonium-208 -> thorium-228 (Th, Z = 90); daughter lead-204 -> radium-224 (Ra, Z = 88); count rate with source 890 -> 760 counts/minute; lead container -> shielded storage case; two sheets of paper kept, described as writing paper

### context p4-206 (applicable: True, control right: False, 10 calls, $0.125)
**Original**
```
Water has a specific heat capacity of 4200 J/(kg °C) and a boiling point of 100 °C.
(a) [1] State what is meant by boiling point.
(b) [0] A mass of 0.30 kg of water at its boiling point is poured into a copper container which is initially at 11 °C. After a few seconds, the temperature of the container and the water are both 95 °C.
(b)(i) [2] Calculate the energy transferred from the water.
(b)(ii) [2] Calculate the thermal capacity of the copper container.
(b)(iii) [3] Water from the container evaporates and the temperature of the remaining water decreases slowly.

Explain, in terms of molecules, why evaporation causes the temperature of the remaining water to decrease.
-- mark scheme --
(a) [1] temperature at which liquid turns into gas
(b)(i) [2] (E =) mcΔT OR 0.30 × 4200 × (100 – 95) | 6300 J
(b)(ii) [2] (C =) E/ΔT OR 6300 / 84 | 75 J/°C
(b)(iii) [3] molecules do work against attractive force as they evaporate | more energetic molecules more likely to escape | average energy of remaining molecules decreases
```
**Variant 1: FAILED: solver: The ethanol is stated to be at its boiling point (78 °C) but is poured into a beaker and cools; this is fine. However, the question is otherwise consistent, wit** (solver: problem, blind score 8/8, ethanol poured into a steel beaker)
**Rewritten**
```
Ethanol has a specific heat capacity of 2400 J/(kg °C) and a boiling point of 78 °C.
(a) [1] State what is meant by boiling point.
(b) [0] A mass of 0.25 kg of ethanol at its boiling point is poured into a steel beaker which is initially at 15 °C. After a few seconds, the temperature of the beaker and the ethanol are both 74 °C.
(b)(i) [2] Calculate the energy transferred from the ethanol.
(b)(ii) [2] Calculate the thermal capacity of the steel beaker.
(b)(iii) [3] Ethanol from the beaker evaporates and the temperature of the remaining ethanol decreases slowly.

Explain, in terms of molecules, why evaporation causes the temperature of the remaining ethanol to decrease.
-- mark scheme --
(a) [1] B1 temperature at which a liquid turns into a gas (throughout the liquid)
(b) [0] 
(b)(i) [2] C1 (E =) mcΔT OR 0.25 × 2400 × (78 – 74) | A1 2400 J
(b)(ii) [2] C1 (C =) E/ΔT OR 2400 / (74 – 15) OR 2400 / 59 (ecf from (b)(i)) | A1 41 J/°C (40.7 J/°C)
(b)(iii) [3] B1 the more energetic molecules are more likely to escape from the surface | B1 molecules do work against the attractive forces of the other molecules as they leave | B1 the average kinetic energy of the remaining molecules decreases, so the temperature decreases
```
changed: liquid water -> ethanol; specific heat capacity 4200 -> 2400 J/(kg °C); boiling point 100 °C -> 78 °C; mass 0.30 kg -> 0.25 kg; copper container -> steel beaker; initial container temperature 11 °C -> 15 °C; final temperature 95 °C -> 74 °C; answers: energy 6300 J -> 2400 J; thermal capacity 75 -> 40.7 J/°C
**Variant 2: FAILED: the wording is too close to the original: change the setting more** (solver: n/a, hot water poured into an iron frying pan in a kitchen)
**Rewritten**
```
Water has a specific heat capacity of 4200 J/(kg °C) and a boiling point of 100 °C.
(a) [1] State what is meant by boiling point.
(b) [0] In a kitchen, 0.45 kg of water at its boiling point is poured into an iron frying pan which is initially at 18 °C. After a few seconds, the temperature of the pan and the water are both 92 °C.
(b)(i) [2] Calculate the energy transferred from the water.
(b)(ii) [2] Calculate the thermal capacity of the iron frying pan.
(b)(iii) [3] Water in the pan evaporates and the temperature of the remaining water decreases slowly.

Explain, in terms of molecules, why evaporation causes the temperature of the remaining water to decrease.
-- mark scheme --
(a) [1] B1 temperature at which a liquid turns into a gas (throughout the liquid)
(b) [0] 
(b)(i) [2] C1 (E =) mcΔT OR 0.45 × 4200 × (100 – 92) | A1 15 120 J (15 000 J)
(b)(ii) [2] C1 (C =) E/ΔT OR 15120 / (92 – 18) OR 15120 / 74 (ecf from (b)(i)) | A1 204 J/°C (200 J/°C)
(b)(iii) [3] B1 the more energetic molecules are more likely to escape from the surface | B1 molecules do work against the attractive forces of the other molecules as they leave | B1 the average kinetic energy of the remaining molecules decreases, so the temperature decreases
```
changed: copper container -> iron frying pan; mass 0.30 kg -> 0.45 kg; initial pan temperature 11 °C -> 18 °C; final temperature 95 °C -> 92 °C; answers: energy 6300 J -> 15120 J; thermal capacity 75 -> 204 J/°C
**Variant 3: FAILED: solver: Inconsistent: the water starts at its boiling point (100 °C) yet the final temperature is 94 °C, which is fine, but the question says water is at boiling point ** (solver: problem, blind score 8/8, Hiker with a steel camping flask)
**Rewritten**
```
Water has a specific heat capacity of 4200 J/(kg °C) and a boiling point of 100 °C. A hiker is preparing a hot drink at a mountain camp.
(a) [1] State what is meant by boiling point.
(b) [0] The hiker pours 0.25 kg of water at its boiling point into a steel camping flask which is initially at 8 °C. After a few seconds, the temperature of the flask and the water are both 94 °C.
(b)(i) [2] Calculate the energy transferred from the water.
(b)(ii) [2] Calculate the thermal capacity of the steel flask.
(b)(iii) [3] Some of the water in the flask evaporates and the temperature of the remaining water slowly decreases.

Explain, in terms of molecules, why evaporation causes the temperature of the remaining water to decrease.
-- mark scheme --
(a) [1] B1 temperature at which a liquid turns into a gas (throughout the liquid)
(b) [0] 
(b)(i) [2] C1 (E =) mcΔT OR 0.25 × 4200 × (100 – 94) | A1 6300 J
(b)(ii) [2] C1 (C =) E/ΔT OR 6300 / (94 – 8) OR 6300 / 86 | A1 73 J/°C (73.3)
(b)(iii) [3] B1 the more energetic molecules are more likely to escape from the surface | B1 molecules do work against the attractive forces between molecules as they leave | B1 so the average (kinetic) energy of the remaining molecules decreases
```
changed: setting: hot drink at a mountain camp with steel flask instead of copper container; mass 0.30 kg -> 0.25 kg; initial container temperature 11 °C -> 8 °C; final temperature 95 °C -> 94 °C; answers recalculated: 6300 J, 73 J/°C
**Variant 4: FAILED: solver: The acetone is said to start at its boiling point of 56 °C, and the final temperature is 50 °C; it is assumed that no energy is lost to the surroundings and tha** (solver: problem, blind score 7/8, Laboratory acetone in an aluminium dish)
**Rewritten**
```
Acetone is a solvent used in a chemistry laboratory. It has a specific heat capacity of 2200 J/(kg °C) and a boiling point of 56 °C.
(a) [1] State what is meant by boiling point.
(b) [0] A technician pours 0.40 kg of acetone at its boiling point into an aluminium dish which is initially at 11 °C. After a few seconds, the temperature of the dish and the acetone are both 50 °C.
(b)(i) [2] Calculate the energy transferred from the acetone.
(b)(ii) [2] Calculate the thermal capacity of the aluminium dish.
(b)(iii) [3] Some of the acetone in the dish evaporates and the temperature of the remaining acetone slowly decreases.

Explain, in terms of molecules, why evaporation causes the temperature of the remaining acetone to decrease.
-- mark scheme --
(a) [1] B1 temperature at which a liquid turns into a gas (throughout the liquid)
(b) [0] 
(b)(i) [2] C1 (E =) mcΔT OR 0.40 × 2200 × (56 – 50) | A1 5280 J
(b)(ii) [2] C1 (C =) E/ΔT OR 5280 / (50 – 11) OR 5280 / 39 | A1 135 J/°C (135.4)
(b)(iii) [3] B1 the more energetic molecules are more likely to escape from the surface | B1 molecules do work against the attractive forces between molecules as they leave | B1 so the average (kinetic) energy of the remaining molecules decreases
```
changed: substance: water -> acetone; specific heat capacity 4200 -> 2200 J/(kg °C); boiling point 100 °C -> 56 °C; mass 0.30 kg -> 0.40 kg; container: copper -> aluminium; final temperature 95 °C -> 50 °C; answers recalculated: 5280 J, 135 J/°C
**Variant 5: FAILED: solver: The question says the methanol starts at its boiling point (65 °C), yet it is also said to evaporate and cool slowly, and the energy transfer in (b)(ii) assumes** (solver: problem, blind score 7/8, Methanol in a brass canister in a workshop)
**Rewritten**
```
Methanol is used as a fuel additive in a motor racing workshop. It has a specific heat capacity of 2500 J/(kg °C) and a boiling point of 65 °C.
(a) [1] State what is meant by boiling point.
(b) [0] A mechanic pours 0.25 kg of methanol at its boiling point into a brass test canister which is initially at 12 °C. After a few seconds, the temperature of the canister and the methanol are both 60 °C.
(b)(i) [2] Calculate the energy transferred from the methanol.
(b)(ii) [2] Calculate the thermal capacity of the brass canister.
(b)(iii) [3] Some of the methanol in the canister evaporates and the temperature of the remaining methanol slowly decreases.

Explain, in terms of molecules, why evaporation causes the temperature of the remaining methanol to decrease.
-- mark scheme --
(a) [1] B1 temperature at which a liquid turns into a gas (throughout the liquid)
(b) [0] 
(b)(i) [2] C1 (E =) mcΔT OR 0.25 × 2500 × (65 – 60) | A1 3125 J
(b)(ii) [2] C1 (C =) E/ΔT OR 3125 / (60 – 12) OR 3125 / 48 | A1 65 J/°C (65.1)
(b)(iii) [3] B1 the more energetic molecules are more likely to escape from the surface | B1 molecules do work against the attractive forces between molecules as they leave | B1 so the average (kinetic) energy of the remaining molecules decreases
```
changed: substance: water -> methanol; specific heat capacity 4200 -> 2500 J/(kg °C); boiling point 100 °C -> 65 °C; mass 0.30 kg -> 0.25 kg; container: copper -> brass; initial container temperature 11 °C -> 12 °C; final temperature 95 °C -> 60 °C; answers recalculated: 3125 J, 65 J/°C

### both p4-3 (applicable: True, control right: False, 5 calls, $0.063)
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
**Variant 1: OK** (solver: uncertain, blind score 6/6, Cargo aircraft taking off with jet engines)
**Rewritten**
```
(a) [1] Define acceleration.
(b) [0] A cargo aircraft has a total mass of 240 000 kg. During take-off along a runway the aircraft accelerates at 2.4 m/s^{2}.
(b)(i) [2] Calculate the time taken for the aircraft to increase its speed from 18 m/s to 55 m/s.
(b)(ii) [2] Calculate the force required to produce an acceleration of 2.4 m/s^{2} for this aircraft.
(b)(iii) [1] The aircraft is driven by jet engines.

Explain why the force on the aircraft due to the engines is greater than the value calculated in (ii).
-- mark scheme --
(a) [1] B1: change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] C1: (Δt =) Δv / a OR 37 / 2.4 | A1: 15 s (15.4 s)
(b)(ii) [2] C1: F = ma OR (F =) 240 000 × 2.4 | A1: 580 000 N (576 000 N)
(b)(iii) [1] B1: (additional force is needed to overcome) friction OR air resistance OR drag
```
changed: train -> cargo aircraft; electric motors -> jet engines; mass 520 000 kg -> 240 000 kg; acceleration 1.1 m/s^2 -> 2.4 m/s^2; speeds 15 m/s to 28 m/s -> 18 m/s to 55 m/s; time 12 s -> 15 s; force 570 000 N -> 580 000 N
notes: check: Every part keeps the same command word and number of steps. Check the mark scheme answers: 37/2.4 = 15.4 s and 240 000 × 2.4 = 576 000 N, so
![alternatives-structured-pilot2-images/physics-p4-p4-3-both-1-q1.png](alternatives-structured-pilot2-images/physics-p4-p4-3-both-1-q1.png)
![alternatives-structured-pilot2-images/physics-p4-p4-3-both-1-ms1.png](alternatives-structured-pilot2-images/physics-p4-p4-3-both-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 6/6, Electric passenger ferry leaving a harbour)
**Rewritten**
```
(a) [1] State what is meant by acceleration.
(b) [0] An electric passenger ferry has a total mass of 360 000 kg. When leaving a harbour the ferry accelerates at 0.75 m/s^{2}.
(b)(i) [2] Calculate the time taken for the ferry to increase its speed from 2.5 m/s to 9.4 m/s.
(b)(ii) [2] Calculate the force required to produce an acceleration of 0.75 m/s^{2} for this ferry.
(b)(iii) [1] The ferry is driven by electric motors turning propellers.

Explain why the force on the ferry due to the propellers is greater than the value calculated in (ii).
-- mark scheme --
(a) [1] B1: change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] C1: (Δt =) Δv / a OR 6.9 / 0.75 | A1: 9.2 s
(b)(ii) [2] C1: F = ma OR (F =) 360 000 × 0.75 | A1: 270 000 N
(b)(iii) [1] B1: (additional force is needed to overcome) water resistance OR drag OR friction OR air resistance
```
changed: train -> electric ferry; mass 520 000 kg -> 360 000 kg; acceleration 1.1 m/s^2 -> 0.75 m/s^2; speeds 15 m/s to 28 m/s -> 2.5 m/s to 9.4 m/s; time 12 s -> 9.2 s; force 570 000 N -> 270 000 N; (iii) friction/air resistance wording -> water resistance, propellers
notes: check: skills or steps differ from the original (Part (a) changes the command word from 'Define' to 'State what is meant by', which is a minor change)

### both p4-366 (applicable: True, control right: True, 10 calls, $0.116)
**Original**
```
(a) [2] Sound waves have compressions and rarefactions.

Explain what is meant by compression and rarefaction.

compression
rarefaction
(b) [1] We can see light from the Sun but we cannot hear any sound from it.

State the reason for this.
(c) [2] During a thunderstorm, an observer sees the lightning almost immediately but hears the sound of the thunder several seconds later. The thunder and lightning are produced at the same time.

The sound of the thunder is heard 9.0 s after the lightning is seen. The speed of sound in air is 340 m / s.

Calculate the distance from the thunderstorm to the observer.
(d) [3] In a lightning strike, there is a current of 3.0 × 10^4 A for 48 ms.

Calculate the charge that flows.
-- mark scheme --
(a) [2] (region where) particles are close(r) together (than normal) OR (region where) there is a great(er) pressure (than normal) | (region where) particles are further / far apart (than normal) OR (region where) there is a low(er) pressure (than normal)
(b) [1] light does not need a medium to travel through OR sound needs a medium to travel through (and there is no medium between Sun and Earth)
(c) [2] 3100 m OR 3.1 km | v = s / t OR (s =) vt OR 340 × 9
(d) [3] 1400 C | I = Q / t OR (Q =) I t OR 3.0 × 10^4 × 48 × 10^-3 | (t =) 48 × 10^-3 OR (t =) 4.8 × 10^-2 OR (t =) 0.048 SEEN
```
**Variant 1: FAILED: solver: The question is inconsistent in (b): a firework display on a star-like flare in space is unrealistic, and fireworks are not seen from a distant star; also, (d) ** (solver: problem, blind score 8/8, Farm field and metal rod; astronomer watching a flare in space)
**Rewritten**
```
(a) [2] A sound wave travelling through a metal rod consists of compressions and rarefactions.

Explain what is meant by compression and rarefaction.

compression

rarefaction
(b) [1] A astronomer sees a firework display on a distant star-like flare in space through a telescope, but cannot hear any sound from it.

State the reason for this.
(c) [2] A farmer in a field sees a flash of lightning almost immediately but hears the thunder several seconds later. The flash and the thunder are produced at the same time.

The thunder is heard 6.5 s after the flash is seen. The speed of sound in air is 340 m / s.

Calculate the distance from the lightning to the farmer.
(d) [3] In a lightning strike on a tall mast, there is a current of 2.4 × 10^{4} A for 65 ms.

Calculate the charge that flows.
-- mark scheme --
(a) [2] compression: (region where) particles are close(r) together (than normal) OR (region where) there is a great(er) pressure (than normal) | rarefaction: (region where) particles are further / far apart (than normal) OR (region where) there is a low(er) pressure (than normal)
(b) [1] sound needs a medium to travel through (and there is no medium / there is a vacuum in space) OR light does not need a medium to travel through
(c) [2] C1: v = s / t OR (s =) vt OR 340 × 6.5 | A1: 2200 m OR 2.2 km (2210 m accept)
(d) [3] C1: I = Q / t OR (Q =) I t | C1: (t =) 65 × 10^-3 OR 6.5 × 10^-2 OR 0.065 SEEN | A1: 1600 C (1560 C accept)
```
changed: time delay 9.0 s -> 6.5 s; distance answer 3100 m -> 2210 m; current 3.0 × 10^4 A -> 2.4 × 10^4 A; time 48 ms -> 65 ms; charge 1400 C -> 1560 C; setting: sound in a metal rod, farmer in a field, mast struck, flare in space
**Variant 2: OK** (solver: agree, blind score 8/8, Loudspeaker, astronauts on the Moon, sailor at sea, ship's mast)
**Rewritten**
```
(a) [2] A sound wave travelling through the air from a loudspeaker consists of compressions and rarefactions.

Explain what is meant by compression and rarefaction.

compression

rarefaction
(b) [1] Astronauts on the Moon can see the Earth, but they cannot hear any sound from it.

State the reason for this.
(c) [2] A sailor on a ship sees a flash of lightning over the sea almost immediately but hears the thunder several seconds later. The flash and the thunder are produced at the same time.

The thunder is heard 12 s after the flash is seen. The speed of sound in air is 340 m / s.

Calculate the distance from the lightning to the ship.
(d) [3] In a lightning strike on a ship's mast, there is a current of 2.0 × 10^{4} A for 36 ms.

Calculate the charge that flows.
-- mark scheme --
(a) [2] compression: (region where) particles are close(r) together (than normal) OR (region where) there is a great(er) pressure (than normal) | rarefaction: (region where) particles are further / far apart (than normal) OR (region where) there is a low(er) pressure (than normal)
(b) [1] sound needs a medium to travel through (and there is no medium / there is a vacuum between Earth and Moon) OR light does not need a medium to travel through
(c) [2] C1: v = s / t OR (s =) vt OR 340 × 12 | A1: 4100 m OR 4.1 km (4080 m accept)
(d) [3] C1: I = Q / t OR (Q =) I t | C1: (t =) 36 × 10^-3 OR 3.6 × 10^-2 OR 0.036 SEEN | A1: 720 C
```
changed: time delay 9.0 s -> 12 s; distance answer 3100 m -> 4080 m; current 3.0 × 10^4 A -> 2.0 × 10^4 A; time 48 ms -> 36 ms; charge 1400 C -> 720 C; setting: loudspeaker, astronauts, ship at sea
notes: check: examiner said: Sheet 2 (b) contradicts its own question context: a star-like flare in space seen through a telescope is odd but the scheme still applies. S; check: Every part keeps the original's skills, command words and number of steps. The context is changed (Moon/Earth, ship), and the numbers are 12
**Variant 3: OK** (solver: agree, blind score 8/8, Fireworks display and a generator discharge test)
**Rewritten**
```
A fireworks display is watched from a field some distance away. An electrical test is also carried out on a nearby generator.
(a) [2] Sound waves travelling through air contain compressions and rarefactions.

Explain what is meant by a compression and by a rarefaction.
(b) [1] We can see light from distant stars but we cannot hear any sound from them.

State the reason for this.
(c) [2] At the display, an observer sees the flash of a firework rocket exploding almost immediately but hears the bang several seconds later. The flash and the bang are produced at the same time.

The bang is heard 6.5 s after the flash is seen. The speed of sound in air is 340 m / s.

Calculate the distance from the exploding rocket to the observer.
(d) [3] During a high-voltage test on the generator, an electrical discharge gives a current of 5.0 × 10^{3} A for 24 ms.

Calculate the charge that flows.
-- mark scheme --
(a) [2] compression: (region where) particles are close(r) together (than normal) OR (region of) high(er) pressure | rarefaction: (region where) particles are further / far apart (than normal) OR (region of) low(er) pressure
(b) [1] light does not need a medium to travel through OR sound needs a medium to travel through (and there is no medium / there is a vacuum between the stars and Earth)
(c) [2] C1: v = s / t OR s = vt OR 340 × 6.5 | A1: 2200 m OR 2.2 km (accept 2210 m)
(d) [3] C1: I = Q / t OR Q = I t | C1: t = 24 × 10^{-3} OR 2.4 × 10^{-2} OR 0.024 SEEN (conversion of ms to s) | A1: 120 C
```
changed: setting: thunderstorm and lightning -> firework display and electrical discharge test; (b): Sun -> distant stars; time delay 9.0 s -> 6.5 s; distance answer 3100 m -> 2200 m; current 3.0 × 10^4 A -> 5.0 × 10^3 A; time 48 ms -> 24 ms; charge 1400 C -> 120 C; speed of sound 340 m/s kept as a physical constant
notes: check: examiner said: Sheet 2(d): the mark scheme answer of 120 C is correct (5.0e3 x 0.024 = 120), so no error there. Sheet 3(d): the scheme's 650 C is a rounded
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree, blind score 8/8, Quarry blasting and a steel works arc furnace)
**Rewritten**
```
Blasting takes place in a quarry. Workers in a village see each blast and later hear it. In a nearby steel works an electric arc furnace is switched on.
(a) [2] A sound wave passing through air is a series of compressions and rarefactions.

State what each of these two terms describes.
(b) [1] An astronomer on Earth sees a star explode through a telescope but hears no sound from the explosion.

State the reason for this.
(c) [2] A worker in the village sees the flash of a blast almost immediately but hears the bang much later. The flash and the bang are produced at the same time.

The bang is heard 12 s after the flash is seen. The speed of sound in air is 340 m / s.

Calculate the distance from the quarry blast to the worker.
(d) [3] In the arc furnace, there is a current of 1.8 × 10^{4} A for 36 ms.

Calculate the charge that flows.
-- mark scheme --
(a) [2] compression: (region where) particles are close(r) together (than normal) OR (region of) greater pressure | rarefaction: (region where) particles are further / far apart (than normal) OR (region of) lower pressure
(b) [1] light does not need a medium to travel through OR sound needs a medium to travel through (and there is no medium / there is a vacuum between the star and Earth)
(c) [2] C1: v = s / t OR s = vt OR 340 × 12 | A1: 4100 m OR 4.1 km (accept 4080 m)
(d) [3] C1: I = Q / t OR Q = I t | C1: t = 36 × 10^{-3} OR 3.6 × 10^{-2} OR 0.036 SEEN (conversion of ms to s) | A1: 650 C (accept 648 C)
```
changed: setting: thunderstorm and lightning -> quarry blast and arc furnace; (b): Sun -> exploding star seen through a telescope; time delay 9.0 s -> 12 s; distance answer 3100 m -> 4100 m; current 3.0 × 10^4 A -> 1.8 × 10^4 A; time 48 ms -> 36 ms; charge 1400 C -> 650 C; speed of sound 340 m/s kept as a physical constant
notes: check: examiner said: Sheet 2(d): the mark scheme answer of 120 C is correct (5.0e3 x 0.024 = 120), so no error there. Sheet 3(d): the scheme's 650 C is a rounded; check: skills or steps differ from the original (Part (a) changes the command word from 'Explain what is meant by' to 'State what each of these two t)
