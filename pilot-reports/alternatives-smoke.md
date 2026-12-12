# Make alternatives, phase 2 pilot (6 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.04** (17,248 tokens in, 2,512 out, 11 calls) in 0.4 minutes.

## numbers

- Questions tried: 3; the AI judged 1 applicable (not applicable: {'Options are statements combining a number with a qualitative trend, not single p': 1, 'Requires g (10 N/kg), a physical constant not given in the stem.': 1}).
- Variants written (excluding spares): 4; passed every check: **1**; solver agreed: 1; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 1 of 1.
- Cost: US$0.018 (about US$0.006 per question).
- Reasons variants failed:
  - 2 x some listed quantities did not change by at least 8%
  - 2 x duplicate of another variant

## context

- Questions tried: 3; the AI judged 2 applicable (not applicable: {'The question tests recall of the specific alpha-particle scattering experiment; ': 1}).
- Variants written (excluding spares): 8; passed every check: **1**; solver agreed: 1; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 1 of 2.
- Cost: US$0.021 (about US$0.007 per question).
- Reasons variants failed:
  - 6 x duplicate of another variant
  - 1 x the stem is too similar to the original (85%)

## Every question

### numbers q45 (applicable: False, control right: None, $0.006)
**Original**
```
The drag force on a car increases with speed. At 20 m/s, the total drag force is 400 N. The mass of the car is 1200 kg and the driving force is constant at 700 N.

Which statement about the acceleration of the car at 20 m/s is correct?
A  The acceleration is 0.25 m/s^{2} but will decrease as time passes.
B  The acceleration is 0.25 m/s^{2} but will increase as time passes.
C  The acceleration is 0.58 m/s^{2} but will decrease as time passes.
D  The acceleration is 0.58 m/s^{2} but will increase as time passes.
answer A
```
Not applicable: Options are statements combining a number with a qualitative trend, not single plain numbers.

### numbers q510 (applicable: False, control right: None, $0.003)
**Original**
```
The pressure due to the liquid on an object immersed in that liquid is 4500 Pa.

The density of the liquid is 900 kg/m^{3}.

What is the depth of the object below the surface of the liquid?
A  0.5 cm
B  2.0 cm
C  50 cm
D  200 cm
answer C
```
Not applicable: Requires g (10 N/kg), a physical constant not given in the stem.

### numbers q1571 (applicable: True, control right: True, $0.010)
**Original**
```
The nuclide notation for an isotope of silver is ^{109}_{47}Ag.

How many nucleons are in a nucleus of this isotope?
A  47
B  62
C  109
D  156
answer C
```
**Variant 1: OK** (solver: agree)
```
The nuclide notation for an isotope of copper is ^{65}_{29}Cu.

How many nucleons are in a nucleus of this isotope?
A  29
B  36
C  65
D  94
answer C
expression: A   A: 109 -> 65 , Z: 47 -> 29 
```
**Variant 2: FAILED: some listed quantities did not change by at least 8%** (solver: n/a)
```
The nuclide notation for an isotope of tin is ^{120}_{50}Sn.

How many nucleons are in a nucleus of this isotope?
A  50
B  70
C  120
D  170
answer C
expression: A   A: 109 -> 120 , Z: 47 -> 50 
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
The nuclide notation for an isotope of copper is ^{65}_{29}Cu.

How many nucleons are in a nucleus of this isotope?
A  29
B  36
C  65
D  94
answer C
expression: A   A: 109 -> 65 , Z: 47 -> 29 
```
**Variant 4: FAILED: some listed quantities did not change by at least 8%; duplicate of another variant** (solver: n/a)
```
The nuclide notation for an isotope of tin is ^{120}_{50}Sn.

How many nucleons are in a nucleus of this isotope?
A  50
B  70
C  120
D  170
answer C
expression: A   A: 109 -> 120 , Z: 47 -> 50 
```

### context q52 (applicable: True, control right: True, $0.011)
**Original**
```
An aircraft is moving at 60 m/s in a northerly direction when a cross-wind from the east starts to blow. The speed of the wind is 13 m/s.

What is the magnitude of the aircraft's velocity when the wind is blowing?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```
**Variant 1: OK** (solver: agree, Boat crossing a lake with a current)
```
A boat is crossing a lake at 60 m/s relative to the water in a northerly direction when a current flowing from the east starts to act on it. The speed of the current is 13 m/s. The boat's speed relative to the water and its heading do not change.

What is the magnitude of the boat's velocity relative to the ground when the current is acting?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a, Sled on a desert with a side-wind)
```
A rocket sled is moving at 60 m/s in a northerly direction along a flat salt desert when a steady side-wind from the east starts to push it sideways at 13 m/s. Assume the sled's own speed northwards stays at 60 m/s.

What is the magnitude of the sled's velocity when the side-wind is pushing it?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a, Boat with river current)
```
A boat is crossing a river, heading directly north relative to the water at 60 m/s...
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```

### context q674 (applicable: True, control right: None, $0.009)
**Original**
```
An object of mass 800 g and specific heat capacity 250 J/(kg °C) is heated. It absorbs 5300 J of energy.

What is the increase in temperature of the object?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```
**Variant 1: FAILED: the stem is too similar to the original (85%)** (solver: n/a, Metal pan heated on a hob)
```
A metal cooking pan of mass 800 g and specific heat capacity 250 J/(kg °C) is placed on a hob. It absorbs 5300 J of energy.

What is the increase in temperature of the pan?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a, Metal block warmed by sunlight)
```
A block of metal of mass 800 g and specific heat capacity 250 J/(kg °C) is left in strong sunlight on a workshop bench. It absorbs 5300 J of energy from the Sun.

What is the increase in temperature of the block?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a, Metal pot heated on a stove)
```
A metal cooking pot of mass 800 g has a specific heat capacity of 250 J/(kg °C). It sits on a stove and takes in 5300 J of thermal energy from the flame. No energy is lost to the surroundings.

By how much does the temperature of the pot rise?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a, Ornament warmed by afternoon sunshine)
```
A solid brass ornament has a mass of 800 g and a specific heat capacity of 250 J/(kg °C). Sunshine falling on it over one afternoon delivers 5300 J of energy to the ornament, and all of this energy stays in the ornament.

What is the temperature rise of the ornament?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```
**Variant 5: FAILED: duplicate of another variant** (solver: n/a, Electric heater warming a block in workshop)
```
In a workshop, an electric heater supplies 5300 J of energy to a block of material of mass 800 g. The block has a specific heat capacity of 250 J/(kg °C). Assume all of the energy goes into the block.

Calculate the change in temperature of the block.
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```

### context q1540 (applicable: False, control right: None, $0.001)
**Original**
```
Which observation provides evidence for the nuclear atom?
A  attraction of opposite charges
B  emission of γ-rays during the decay of a radioactive nuclide
C  scattering of α-particles by thin metal foils
D  scattering of γ-rays by a thin metal foil
answer C
```
Not applicable: The question tests recall of the specific alpha-particle scattering experiment; changing the context would remove or change the physics being tested.
