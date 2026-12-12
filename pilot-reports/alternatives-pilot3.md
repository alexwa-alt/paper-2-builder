# Make alternatives, phase 2 pilot (30 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.33** (92,503 tokens in, 28,553 out, 57 calls) in 3.7 minutes.

## numbers

- Questions tried: 15; the AI judged 14 applicable (not applicable: {'Options are statements combining a number with a qualitative trend, not plain si': 1}).
- Variants written (excluding spares): 47; passed every check: **42**; solver agreed: 42; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 14 of 14.
- Cost: US$0.252 (about US$0.017 per question).
- Reasons variants failed:
  - 4 x the correct answer is (almost) the same number as the original's
  - 3 x no quantity changed by at least 10%
  - 1 x duplicate of another variant

## context

- Questions tried: 15; the AI judged 6 applicable (not applicable: {'The question tests a definition (weight as gravitational force on mass); a diffe': 1, 'The question tests the specific mechanism of electron conduction in metals; chan': 1, 'The question tests specific facts about named EM waves (visible light, X-rays, m': 1, 'The question tests knowledge of the split-ring commutator in a d.c. motor itself': 1, 'The question tests recall of a specific named experiment (alpha scattering by th': 1, "The question tests specific knowledge about the Sun's radiation; changing the so": 1, 'The question tests a single fact (thermal radiation is infrared); any new contex': 1, 'The question tests specific knowledge of nuclear fusion in stable stars; changin': 1, 'The question tests a specific nuclear process (beta decay); any different contex': 1}).
- Variants written (excluding spares): 19; passed every check: **18**; solver agreed: 18; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 6 of 6.
- Cost: US$0.083 (about US$0.006 per question).
- Reasons variants failed:
  - 1 x solver: Thickness of strips not stated, but assuming it is the same, A is still the only correct option.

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
Not applicable: Options are statements combining a number with a qualitative trend, not plain single numbers.

### numbers q154 (applicable: True, control right: True, $0.010)
**Original**
```
The gravitational field strength on the Moon is 1.6 N/kg.

An astronaut has a mass of 75 kg.

What is the weight of the astronaut on the Moon?
A  47 N
B  75 N
C  120 N
D  750 N
answer C
```
**Variant 1: OK** (solver: agree)
```
The gravitational field strength on the Moon is 1.6 N/kg.

An astronaut has a mass of 85 kg.

What is the weight of the astronaut on the Moon?
A  53 N
B  85 N
C  136 N
D  850 N
answer C
expression: 1.6*m   m: 75 -> 85 kg
```
**Variant 2: OK** (solver: agree)
```
The gravitational field strength on the Moon is 1.6 N/kg.

An astronaut has a mass of 90 kg.

What is the weight of the astronaut on the Moon?
A  56 N
B  90 N
C  144 N
D  900 N
answer C
expression: 1.6*m   m: 75 -> 90 kg
```
**Variant 3: OK** (solver: agree)
```
The gravitational field strength on the Moon is 1.6 N/kg.

An astronaut has a mass of 60 kg.

What is the weight of the astronaut on the Moon?
A  38 N
B  60 N
C  96 N
D  600 N
answer C
expression: 1.6*m   m: 75 -> 60 kg
```

### numbers q317 (applicable: True, control right: True, $0.017)
**Original**
```
An object has a mass of 60 kg.

It decelerates from 50 m/s to 20 m/s when a resultant force of 300 N acts on it.

For how long does the force act?
A  0.071 s
B  0.17 s
C  6.0 s
D  14 s
answer C
```
**Variant 1: OK** (solver: agree)
```
An object has a mass of 80 kg.

It decelerates from 40 m/s to 10 m/s when a resultant force of 200 N acts on it.

For how long does the force act?
A  0.050 s
B  0.083 s
C  12 s
D  20 s
answer C
expression: m*(u-v)/F   m: 60 -> 80 kg, u: 50 -> 40 m/s, v: 20 -> 10 m/s, F: 300 -> 200 N
```
**Variant 2: OK** (solver: agree)
```
An object has a mass of 40 kg.

It decelerates from 30 m/s to 12 m/s when a resultant force of 150 N acts on it.

For how long does the force act?
A  0.089 s
B  0.21 s
C  4.8 s
D  11.2 s
answer C
expression: m*(u-v)/F   m: 60 -> 40 kg, u: 50 -> 30 m/s, v: 20 -> 12 m/s, F: 300 -> 150 N
```
**Variant 3: OK** (solver: agree)
```
An object has a mass of 90 kg.

It decelerates from 60 m/s to 25 m/s when a resultant force of 450 N acts on it.

For how long does the force act?
A  0.059 s
B  0.14 s
C  7.0 s
D  17 s
answer C
expression: m*(u-v)/F   m: 60 -> 90 kg, u: 50 -> 60 m/s, v: 20 -> 25 m/s, F: 300 -> 450 N
```

### numbers q410 (applicable: True, control right: True, $0.014)
**Original**
```
An electric motor provides 900 J of useful output energy. The efficiency of the motor is 60%.

How much electrical energy is supplied to the motor?
A  15 J
B  540 J
C  1500 J
D  5400 J
answer C
```
**Variant 1: OK** (solver: agree)
```
An electric motor provides 720 J of useful output energy. The efficiency of the motor is 40%.

How much electrical energy is supplied to the motor?
A  18 J
B  288 J
C  1800 J
D  2880 J
answer C
expression: E/(eff/100)   E: 900 -> 720 J, eff: 60 -> 40 %
```
**Variant 2: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
An electric motor provides 1200 J of useful output energy. The efficiency of the motor is 80%.

How much electrical energy is supplied to the motor?
A  15 J
B  960 J
C  1500 J
D  9600 J
answer C
expression: E/(eff/100)   E: 900 -> 1200 J, eff: 60 -> 80 %
```
**Variant 3: OK** (solver: agree)
```
An electric motor provides 450 J of useful output energy. The efficiency of the motor is 75%.

How much electrical energy is supplied to the motor?
A  6 J
B  338 J
C  600 J
D  3375 J
answer C
expression: E/(eff/100)   E: 900 -> 450 J, eff: 60 -> 75 %
```
**Variant 4: OK** (solver: agree)
```
An electric motor provides 1200 J of useful output energy. The efficiency of the motor is 40%.

How much electrical energy is supplied to the motor?
A  30 J
B  480 J
C  3000 J
D  48000 J
answer C
expression: E/(eff/100)   E: 900 -> 1200 J, eff: 60 -> 40 %
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
An electric motor provides 720 J of useful output energy. The efficiency of the motor is 80%.

How much electrical energy is supplied to the motor?
A  9 J
B  576 J
C  900 J
D  57600 J
answer C
expression: E/(eff/100)   E: 900 -> 720 J, eff: 60 -> 80 %
```

### numbers q458 (applicable: True, control right: True, $0.018)
**Original**
```
An object, initially at rest, is dropped from a height of 12.0 m. The change in gravitational potential energy when it falls to the ground is 565 J.

The frictional forces are negligible.

What is its speed when it hits the ground?
A  4.71 m/s
B  15.5 m/s
C  47.1 m/s
D  240 m/s
answer B
```
**Variant 1: OK** (solver: agree)
```
An object, initially at rest, is dropped from a height of 20.0 m. The change in gravitational potential energy when it falls to the ground is 840 J.

The frictional forces are negligible.

What is its speed when it hits the ground?
A  4.20 m/s
B  20.0 m/s
C  42.0 m/s
D  400 m/s
answer B
expression: sqrt(2*10*h)   h: 12 -> 20 m, E: 565 -> 840 J
```
**Variant 2: OK** (solver: agree)
```
An object, initially at rest, is dropped from a height of 8.00 m. The change in gravitational potential energy when it falls to the ground is 360 J.

The frictional forces are negligible.

What is its speed when it hits the ground?
A  4.50 m/s
B  12.6 m/s
C  45.0 m/s
D  160 m/s
answer B
expression: sqrt(2*10*h)   h: 12 -> 8 m, E: 565 -> 360 J
```
**Variant 3: OK** (solver: agree)
```
An object, initially at rest, is dropped from a height of 18.0 m. The change in gravitational potential energy when it falls to the ground is 450 J.

The frictional forces are negligible.

What is its speed when it hits the ground?
A  2.50 m/s
B  19.0 m/s
C  25.0 m/s
D  360 m/s
answer B
expression: sqrt(2*10*h)   h: 12 -> 18 m, E: 565 -> 450 J
```

### numbers q510 (applicable: True, control right: True, $0.010)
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
**Variant 1: OK** (solver: agree)
```
The pressure due to the liquid on an object immersed in that liquid is 6000 Pa.

The density of the liquid is 800 kg/m^{3}.

What is the depth of the object below the surface of the liquid?
A  0.75 cm
B  1.3 cm
C  75 cm
D  130 cm
answer C
expression: p/(rho*10)*100   p: 4500 -> 6000 Pa, rho: 900 -> 800 kg/m^{3}
```
**Variant 2: OK** (solver: agree)
```
The pressure due to the liquid on an object immersed in that liquid is 3600 Pa.

The density of the liquid is 1200 kg/m^{3}.

What is the depth of the object below the surface of the liquid?
A  0.30 cm
B  3.3 cm
C  30 cm
D  330 cm
answer C
expression: p/(rho*10)*100   p: 4500 -> 3600 Pa, rho: 900 -> 1200 kg/m^{3}
```
**Variant 3: OK** (solver: agree)
```
The pressure due to the liquid on an object immersed in that liquid is 7200 Pa.

The density of the liquid is 1000 kg/m^{3}.

What is the depth of the object below the surface of the liquid?
A  0.72 cm
B  1.4 cm
C  72 cm
D  140 cm
answer C
expression: p/(rho*10)*100   p: 4500 -> 7200 Pa, rho: 900 -> 1000 kg/m^{3}
```

### numbers q654 (applicable: True, control right: True, $0.048)
**Original**
```
100 g of water at 25 °C is poured into an insulated cup. 50 g of ice at 0 °C is added to the water. The water is stirred until the temperature of the water has fallen to 0 °C.

18 g of ice remains unmelted.

The specific heat capacity of water is 4.2 J/g °C.

Which value does this experiment give for the specific latent heat of fusion of ice?
A  210 J/g
B  330 J/g
C  580 J/g
D  770 J/g
answer B
```
**Variant 1: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
120 g of water at 20 °C is poured into an insulated cup. 40 g of ice at 0 °C is added to the water. The water is stirred until the temperature of the water has fallen to 0 °C.

10 g of ice remains unmelted.

The specific heat capacity of water is 4.2 J/g °C.

Which value does this experiment give for the specific latent heat of fusion of ice?
A  250 J/g
B  340 J/g
C  1000 J/g
D  1300 J/g
answer B
expression: mw*4.2*T/(mi-mr)   mw: 100 -> 120 g, T: 25 -> 20 °C, mi: 50 -> 40 g, mr: 18 -> 10 g
```
**Variant 2: OK** (solver: agree)
```
200 g of water at 15 °C is poured into an insulated cup. 80 g of ice at 0 °C is added to the water. The water is stirred until the temperature of the water has fallen to 0 °C.

30 g of ice remains unmelted.

The specific heat capacity of water is 4.2 J/g °C.

Which value does this experiment give for the specific latent heat of fusion of ice?
A  160 J/g
B  250 J/g
C  420 J/g
D  560 J/g
answer B
expression: mw*4.2*T/(mi-mr)   mw: 100 -> 200 g, T: 25 -> 15 °C, mi: 50 -> 80 g, mr: 18 -> 30 g
```
**Variant 3: OK** (solver: agree)
```
80 g of water at 40 °C is poured into an insulated cup. 60 g of ice at 0 °C is added to the water. The water is stirred until the temperature of the water has fallen to 0 °C.

12 g of ice remains unmelted.

The specific heat capacity of water is 4.2 J/g °C.

Which value does this experiment give for the specific latent heat of fusion of ice?
A  220 J/g
B  280 J/g
C  360 J/g
D  1100 J/g
answer B
expression: mw*4.2*T/(mi-mr)   mw: 100 -> 80 g, T: 25 -> 40 °C, mi: 50 -> 60 g, mr: 18 -> 12 g
notes: the wording changed a lot, not just the numbers
```
**Variant 4: OK** (solver: agree)
```
120 g of water at 20 °C is poured into an insulated cup. 60 g of ice at 0 °C is added to the water. The water is stirred until the temperature of the water has fallen to 0 °C.

24 g of ice remains unmelted.

The specific heat capacity of water is 4.2 J/g °C.

Which value does this experiment give for the specific latent heat of fusion of ice?
A  170 J/g
B  280 J/g
C  420 J/g
D  450 J/g
answer B
expression: mw*4.2*T/(mi-mr)   mw: 100 -> 120 g, T: 25 -> 20 °C, mi: 50 -> 60 g, mr: 18 -> 24 g
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
200 g of water at 40 °C is poured into an insulated cup. 100 g of ice at 0 °C is added to the water. The water is stirred until the temperature of the water has fallen to 0 °C.

30 g of ice remains unmelted.

The specific heat capacity of water is 4.2 J/g °C.

Which value does this experiment give for the specific latent heat of fusion of ice?
A  340 J/g
B  480 J/g
C  820 J/g
D  1100 J/g
answer B
expression: mw*4.2*T/(mi-mr)   mw: 100 -> 200 g, T: 25 -> 40 °C, mi: 50 -> 100 g, mr: 18 -> 30 g
```

### numbers q794 (applicable: True, control right: True, $0.024)
**Original**
```
An earthquake-monitoring station records the arrival of 16 complete waves of an earthquake wave in 20 s.

The speed of the earthquake wave is 6.0 km/s.

What is the wavelength of the earthquake wave?
A  1.3 × 10^{-4} m
B  2.1 × 10^{-4} m
C  4.8 × 10^{3} m
D  7.5 × 10^{3} m
answer D
```
**Variant 1: OK** (solver: agree)
```
An earthquake-monitoring station records the arrival of 9 complete waves of an earthquake wave in 25 s.

The speed of the earthquake wave is 3.6 km/s.

What is the wavelength of the earthquake wave?
A  1.0 × 10^{-4} m
B  7.7 × 10^{-4} m
C  1.3 × 10^{3} m
D  1.0 × 10^{4} m
answer D
expression: v*1000/(n/t)   n: 16 -> 9 , t: 20 -> 25 s, v: 6 -> 3.6 km/s
```
**Variant 2: OK** (solver: agree)
```
An earthquake-monitoring station records the arrival of 21 complete waves of an earthquake wave in 30 s.

The speed of the earthquake wave is 4.2 km/s.

What is the wavelength of the earthquake wave?
A  1.7 × 10^{-4} m
B  3.4 × 10^{-4} m
C  2.9 × 10^{3} m
D  6.0 × 10^{3} m
answer D
expression: v*1000/(n/t)   n: 16 -> 21 , t: 20 -> 30 s, v: 6 -> 4.2 km/s
```
**Variant 3: OK** (solver: agree)
```
An earthquake-monitoring station records the arrival of 10 complete waves of an earthquake wave in 40 s.

The speed of the earthquake wave is 8.0 km/s.

What is the wavelength of the earthquake wave?
A  3.1 × 10^{-5} m
B  5.0 × 10^{-4} m
C  2.0 × 10^{3} m
D  3.2 × 10^{4} m
answer D
expression: v*1000/(n/t)   n: 16 -> 10 , t: 20 -> 40 s, v: 6 -> 8 km/s
notes: check: A wave speed of 8.0 km/s is at the high end for earthquake waves, but plausible.
```

### numbers q859 (applicable: True, control right: True, $0.007)
**Original**
```
Light from a torch is incident on a plane mirror. The angle of incidence is 38°.

What is the angle of reflection?
A  38°
B  52°
C  76°
D  142°
answer A
```
**Variant 1: OK** (solver: agree)
```
Light from a torch is incident on a plane mirror. The angle of incidence is 26°.

What is the angle of reflection?
A  26°
B  64°
C  52°
D  154°
answer A
expression: i   i: 38 -> 26 °
```
**Variant 2: OK** (solver: agree)
```
Light from a torch is incident on a plane mirror. The angle of incidence is 44°.

What is the angle of reflection?
A  44°
B  46°
C  88°
D  136°
answer A
expression: i   i: 38 -> 44 °
```
**Variant 3: OK** (solver: agree)
```
Light from a torch is incident on a plane mirror. The angle of incidence is 31°.

What is the angle of reflection?
A  31°
B  59°
C  62°
D  149°
answer A
expression: i   i: 38 -> 31 °
```

### numbers q1397 (applicable: True, control right: True, $0.008)
**Original**
```
An a.c. generator contains a coil that rotates at a rate of 4500 revolutions per minute.

What is the frequency of the alternating current?
A  1.25 Hz
B  75 Hz
C  150 Hz
D  4500 Hz
answer B
```
**Variant 1: OK** (solver: agree)
```
An a.c. generator contains a coil that rotates at a rate of 3600 revolutions per minute.

What is the frequency of the alternating current?
A  1.67 Hz
B  60 Hz
C  120 Hz
D  3600 Hz
answer B
expression: n/60   n: 4500 -> 3600 revolutions per minute
```
**Variant 2: OK** (solver: agree)
```
An a.c. generator contains a coil that rotates at a rate of 6000 revolutions per minute.

What is the frequency of the alternating current?
A  1.67 Hz
B  100 Hz
C  200 Hz
D  6000 Hz
answer B
expression: n/60   n: 4500 -> 6000 revolutions per minute
```
**Variant 3: OK** (solver: agree)
```
An a.c. generator contains a coil that rotates at a rate of 1800 revolutions per minute.

What is the frequency of the alternating current?
A  3.33 Hz
B  30 Hz
C  60 Hz
D  1800 Hz
answer B
expression: n/60   n: 4500 -> 1800 revolutions per minute
```

### numbers q1571 (applicable: True, control right: True, $0.008)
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
**Variant 2: OK** (solver: agree)
```
The nuclide notation for an isotope of iron is ^{56}_{26}Fe.

How many nucleons are in a nucleus of this isotope?
A  26
B  30
C  56
D  82
answer C
expression: A   A: 109 -> 56 , Z: 47 -> 26 
```
**Variant 3: OK** (solver: agree)
```
The nuclide notation for an isotope of lead is ^{208}_{82}Pb.

How many nucleons are in a nucleus of this isotope?
A  82
B  126
C  208
D  290
answer C
expression: A   A: 109 -> 208 , Z: 47 -> 82 
```

### numbers q1763 (applicable: True, control right: True, $0.031)
**Original**
```
The radioactive isotope radon, ^{222}_{86}Rn, is an alpha (α) emitter.

During this radioactive decay, an isotope of polonium, Po, is produced.

How many neutrons does a nucleus of this isotope of polonium contain?
A  130
B  132
C  134
D  136
answer C
```
**Variant 1: FAILED: no quantity changed by at least 10%; the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The radioactive isotope radium, ^{226}_{88}Ra, is an alpha (α) emitter.

During this radioactive decay, an isotope of radon, Rn, is produced.

How many neutrons does a nucleus of this isotope of radon contain?
A  134
B  136
C  138
D  140
answer C
expression: (A-4)-(Z-2)   A: 222 -> 226 , Z: 86 -> 88 
```
**Variant 2: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The radioactive isotope uranium, ^{238}_{92}U, is an alpha (α) emitter.

During this radioactive decay, an isotope of thorium, Th, is produced.

How many neutrons does a nucleus of this isotope of thorium contain?
A  140
B  142
C  144
D  146
answer C
expression: (A-4)-(Z-2)   A: 222 -> 238 , Z: 86 -> 92 
```
**Variant 3: FAILED: no quantity changed by at least 10%; the correct answer is (almost) the same number as the original's; duplicate of another variant** (solver: n/a)
```
The radioactive isotope thorium, ^{230}_{90}Th, is an alpha (α) emitter.

During this radioactive decay, an isotope of radium, Ra, is produced.

How many neutrons does a nucleus of this isotope of radium contain?
A  134
B  136
C  138
D  140
answer C
expression: (A-4)-(Z-2)   A: 222 -> 230 , Z: 86 -> 90 
```
**Variant 4: OK** (solver: agree)
```
The radioactive isotope samarium, ^{147}_{62}Sm, is an alpha (α) emitter.

During this radioactive decay, an isotope of neodymium, Nd, is produced.

How many neutrons does a nucleus of this isotope of neodymium contain?
A  79
B  81
C  83
D  85
answer C
expression: A-Z-2   A: 222 -> 147 , Z: 86 -> 62 
```
**Variant 5: OK** (solver: agree)
```
The radioactive isotope hafnium, ^{174}_{72}Hf, is an alpha (α) emitter.

During this radioactive decay, an isotope of ytterbium, Yb, is produced.

How many neutrons does a nucleus of this isotope of ytterbium contain?
A  96
B  98
C  100
D  102
answer C
expression: A-Z-2   A: 222 -> 174 , Z: 86 -> 72 
```
**Variant 6: OK** (solver: agree)
```
The radioactive isotope platinum, ^{190}_{78}Pt, is an alpha (α) emitter.

During this radioactive decay, an isotope of osmium, Os, is produced.

How many neutrons does a nucleus of this isotope of osmium contain?
A  106
B  108
C  110
D  112
answer C
expression: A-Z-2   A: 222 -> 190 , Z: 86 -> 78 
```
**Variant 7: FAILED: not needed (enough variants already)** (solver: agree)
```
The radioactive isotope tellurium, ^{108}_{52}Te, is an alpha (α) emitter.

During this radioactive decay, an isotope of tin, Sn, is produced.

How many neutrons does a nucleus of this isotope of tin contain?
A  50
B  52
C  54
D  56
answer C
expression: A-Z-2   A: 222 -> 108 , Z: 86 -> 52 
```

### numbers q1846 (applicable: True, control right: True, $0.020)
**Original**
```
The Earth orbits the Sun once in approximately 365 days.

The average radius of the orbit is 1.5 × 10^{11} m.

What is the average orbital speed of the Earth?
A  3.0 × 10^{4} m/s
B  1.1 × 10^{8} m/s
C  2.6 × 10^{9} m/s
D  1.3 × 10^{15} m/s
answer A
```
**Variant 1: OK** (solver: agree)
```
Mars orbits the Sun once in approximately 687 days.

The average radius of the orbit is 2.3 × 10^{11} m.

What is the average orbital speed of Mars?
A  2.4 × 10^{4} m/s
B  8.8 × 10^{7} m/s
C  2.1 × 10^{9} m/s
D  3.8 × 10^{15} m/s
answer A
expression: 2*pi*r/(T*24*3600)   T: 365 -> 687 days, r: 1.5e+11 -> 2.3e+11 m
```
**Variant 2: OK** (solver: agree)
```
Venus orbits the Sun once in approximately 225 days.

The average radius of the orbit is 1.1 × 10^{11} m.

What is the average orbital speed of Venus?
A  3.6 × 10^{4} m/s
B  1.3 × 10^{8} m/s
C  3.1 × 10^{9} m/s
D  5.9 × 10^{14} m/s
answer A
expression: 2*pi*r/(T*24*3600)   T: 365 -> 225 days, r: 1.5e+11 -> 1.1e+11 m
```
**Variant 3: OK** (solver: agree)
```
Mercury orbits the Sun once in approximately 88 days.

The average radius of the orbit is 5.8 × 10^{10} m.

What is the average orbital speed of Mercury?
A  4.8 × 10^{4} m/s
B  1.7 × 10^{8} m/s
C  4.1 × 10^{9} m/s
D  1.2 × 10^{14} m/s
answer A
expression: 2*pi*r/(T*24*3600)   T: 365 -> 88 days, r: 1.5e+11 -> 5.8e+10 m
```

### numbers q1962 (applicable: True, control right: True, $0.008)
**Original**
```
An atom of boron contains 5 protons and 5 electrons. The nucleon number of the atom is 11.

How many neutrons are there in the atom?
A  5
B  6
C  11
D  16
answer B
```
**Variant 1: OK** (solver: agree)
```
An atom of nitrogen contains 7 protons and 7 electrons. The nucleon number of the atom is 15.

How many neutrons are there in the atom?
A  7
B  8
C  15
D  22
answer B
expression: A-p   p: 5 -> 7 , A: 11 -> 15 
```
**Variant 2: OK** (solver: agree)
```
An atom of sodium contains 11 protons and 11 electrons. The nucleon number of the atom is 23.

How many neutrons are there in the atom?
A  11
B  12
C  23
D  34
answer B
expression: A-p   p: 5 -> 11 , A: 11 -> 23 
```
**Variant 3: OK** (solver: agree)
```
An atom of phosphorus contains 15 protons and 15 electrons. The nucleon number of the atom is 31.

How many neutrons are there in the atom?
A  15
B  16
C  31
D  46
answer B
expression: A-p   p: 5 -> 15 , A: 11 -> 31 
```

### numbers q2129 (applicable: True, control right: True, $0.022)
**Original**
```
When a pendulum passes a marker, a timer displays 1 minute 30 seconds.

The pendulum passes the marker 12 more times from the same direction.

On the final pass, the timer displays a time of 2 minutes 18 seconds.

What is the time period of oscillation of the pendulum?
A  4.0 s
B  4.4 s
C  7.5 s
D  12 s
answer A
```
**Variant 1: OK** (solver: agree)
```
When a pendulum passes a marker, a timer displays 1 minute 10 seconds.

The pendulum passes the marker 9 more times from the same direction.

On the final pass, the timer displays a time of 1 minute 55 seconds.

What is the time period of oscillation of the pendulum?
A  5.0 s
B  5.6 s
C  7.8 s
D  13 s
answer A
expression: (t2-t1)/n   t1: 90 -> 70 s, t2: 138 -> 115 s, n: 12 -> 9 
notes: t1 = 70 does not appear in the new question text; t2 = 115 does not appear in the new question text
```
**Variant 2: OK** (solver: agree)
```
When a pendulum passes a marker, a timer displays 2 minutes 5 seconds.

The pendulum passes the marker 15 more times from the same direction.

On the final pass, the timer displays a time of 2 minutes 50 seconds.

What is the time period of oscillation of the pendulum?
A  3.0 s
B  3.2 s
C  8.3 s
D  11 s
answer A
expression: (t2-t1)/n   t1: 90 -> 125 s, t2: 138 -> 170 s, n: 12 -> 15 
notes: t1 = 125 does not appear in the new question text; t2 = 170 does not appear in the new question text; the wording changed a lot, not just the numbers
```
**Variant 3: OK** (solver: agree)
```
When a pendulum passes a marker, a timer displays 2 minutes 40 seconds.

The pendulum passes the marker 8 more times from the same direction.

On the final pass, the timer displays a time of 3 minutes 28 seconds.

What is the time period of oscillation of the pendulum?
A  6.0 s
B  6.9 s
C  20 s
D  26 s
answer A
expression: (t2-t1)/n   t1: 90 -> 160 s, t2: 138 -> 208 s, n: 12 -> 8 
notes: t1 = 160 does not appear in the new question text; t2 = 208 does not appear in the new question text; the wording changed a lot, not just the numbers
```

### context q52 (applicable: True, control right: True, $0.014)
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
**Variant 1: OK** (solver: agree, Fast boat crossing a river with a current)
```
A boat crosses a river at 60 m/s relative to the water, pointing directly north. The river current flows from the east at 13 m/s. The boat's heading is not changed.

What is the magnitude of the boat's velocity relative to the ground?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
notes: check: A boat at 60 m/s (216 km/h) and a 13 m/s river current are unrealistic.
```
**Variant 2: OK** (solver: agree, Rocket sled pushed by side wind on a test track)
```
A rocket sled on a flat test track moves at 60 m/s due north. A steady side wind from the east, with a speed of 13 m/s, then pushes the sled sideways so that it also moves east-to-west at 13 m/s relative to the ground. Its northward speed stays at 60 m/s.

What is the magnitude of the sled's velocity after the side wind starts?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```
**Variant 3: OK** (solver: agree, Balloon in a jet stream hit by a side wind)
```
A hot air balloon is drifting north at 60 m/s relative to the ground in a strong jet stream. A new wind from the east then blows at 13 m/s and adds a sideways velocity to the balloon. The northward velocity does not change.

What is the magnitude of the balloon's velocity once the new wind is acting?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
notes: check: A balloon drifting at 60 m/s (216 km/h) is unrealistically fast, even in a jet stream.
```

### context q1948 (applicable: True, control right: True, $0.009)
**Original**
```
The speed of light in a material is 50% of the speed of light in air.

What is the refractive index of the material?
A  0.5
B  2.0
C  6.0 × 10^{8}
D  1.5 × 10^{8}
answer B
```
**Variant 1: OK** (solver: agree, Clear plastic block in a lab)
```
A beam of light travels through a block of clear plastic. The speed of light in the plastic is 50% of its speed in air.

What is the refractive index of the plastic?
A  0.5
B  2.0
C  6.0 x 10^{8}
D  1.5 x 10^{8}
answer B
notes: check: Plastic with n = 2.0 is higher than typical plastics (about 1.5).
```
**Variant 2: OK** (solver: agree, Light in an unusual liquid)
```
A diver shines a torch into a swimming pool. In a certain liquid used in an experiment, the speed of light is 50% of its speed in air.

What is the refractive index of this liquid?
A  0.5
B  2.0
C  6.0 x 10^{8}
D  1.5 x 10^{8}
answer B
notes: check: A liquid with n = 2.0 is unusually high; water is about 1.33.
```
**Variant 3: OK** (solver: agree, Testing new glass for optical fibres)
```
An optical fibre maker tests a new type of glass. Light passes through the glass at a speed that is 50% of the speed of light in air.

What is the refractive index of the glass?
A  0.5
B  2.0
C  6.0 x 10^{8}
D  1.5 x 10^{8}
answer B
notes: check: Glass with n = 2.0 is higher than typical glass (about 1.5), though dense flint glass gets near.
```

### context q130 (applicable: False, control right: None, $0.001)
**Original**
```
Which property of a body results from the effect of a gravitational field on its mass?
A  the ability of the body to resist a change in motion
B  the density of the body
C  the volume of the body
D  the weight of the body
answer D
```
Not applicable: The question tests a definition (weight as gravitational force on mass); a different context would not change anything meaningful, and it names no object to vary.

### context q329 (applicable: True, control right: True, $0.009)
**Original**
```
What is the relationship between the impulse acting on an object and the change in momentum of the object?
A  impulse = change in momentum
B  impulse = change in momentum × time
C  impulse = change in momentum / time
D  impulse = change in momentum / mass
answer A
```
**Variant 1: OK** (solver: agree, Football kicked by a player)
```
A football player kicks a ball that is at rest, and the ball flies off. What is the relationship between the impulse the foot gives to the ball and the change in momentum of the ball?
A  impulse = change in momentum
B  impulse = change in momentum × time
C  impulse = change in momentum / time
D  impulse = change in momentum / mass
answer A
```
**Variant 2: OK** (solver: agree, Tennis racket striking a ball)
```
A tennis racket hits an incoming tennis ball and sends it back. What is the relationship between the impulse that the racket applies to the ball and the change in momentum of the ball?
A  impulse = change in momentum
B  impulse = change in momentum × time
C  impulse = change in momentum / time
D  impulse = change in momentum / mass
answer A
```
**Variant 3: OK** (solver: agree, Stopping a rolling shopping trolley)
```
A runaway shopping trolley rolling along a car park is stopped by a person who grabs it. What is the relationship between the impulse acting on the trolley and the change in momentum of the trolley?
A  impulse = change in momentum
B  impulse = change in momentum × time
C  impulse = change in momentum / time
D  impulse = change in momentum / mass
answer A
```

### context q543 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement describes thermal conduction in a metal by electrons?
A  Atoms and electrons move freely throughout the metal.
B  Atoms and electrons vibrate about their fixed positions only.
C  Electrons move freely throughout the metal.
D  Electrons remain attached to atoms.
answer C
```
Not applicable: The question tests the specific mechanism of electron conduction in metals; changing the context would not alter the physics but there is no meaningful alternative setting.

### context q674 (applicable: True, control right: True, $0.009)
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
**Variant 1: OK** (solver: agree, Metal spoon in hot soup)
```
A metal spoon of mass 800 g has a specific heat capacity of 250 J/(kg °C). It is placed in a bowl of hot soup and absorbs 5300 J of energy. What is the increase in temperature of the spoon?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
notes: check: A metal spoon of 800 g with c = 250 J/(kg °C) is unrealistic; spoons are far lighter.
```
**Variant 2: OK** (solver: agree, Block in electric storage heater)
```
A block of material used in a night storage heater has a mass of 800 g and a specific heat capacity of 250 J/(kg °C). The block takes in 5300 J of energy from an electric heating element. What is the rise in temperature of the block?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
notes: check: Storage heater blocks have a much larger mass than 800 g and a higher specific heat capacity.
```
**Variant 3: OK** (solver: agree, Metal tray in sunshine)
```
A metal tray of mass 800 g and specific heat capacity 250 J/(kg °C) is left in bright sunshine. It absorbs 5300 J of energy from the Sun. By how much does the temperature of the tray increase?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```

### context q762 (applicable: True, control right: True, $0.010)
**Original**
```
Why is the heating coil of a domestic immersion heater placed at the bottom of the tank?
A  Cold water is less dense than hot water and therefore sinks.
B  Cold water is more dense than hot water and therefore rises.
C  Hot water is less dense than cold water and therefore rises.
D  Hot water is more dense than cold water and therefore sinks.
answer C
```
**Variant 1: OK** (solver: agree, Electric kettle heating element)
```
Why is the heating element of an electric kettle fitted at the bottom of the kettle?
A  Cold water is less dense than hot water and therefore sinks.
B  Cold water is more dense than hot water and therefore rises.
C  Hot water is less dense than cold water and therefore rises.
D  Hot water is more dense than cold water and therefore sinks.
answer C
```
**Variant 2: OK** (solver: agree, Oil bath heater in laboratory)
```
A school laboratory uses a large metal tank of oil to warm samples. Why is the electric heater fixed near the bottom of the tank?
A  Cold oil is less dense than hot oil and therefore sinks.
B  Cold oil is more dense than hot oil and therefore rises.
C  Hot oil is less dense than cold oil and therefore rises.
D  Hot oil is more dense than cold oil and therefore sinks.
answer C
```
**Variant 3: OK** (solver: agree, Aquarium heater for fish tank)
```
A fish keeper fits a small heater into a tank of water so that the whole tank becomes warm. Why is the heater best placed near the bottom of the tank?
A  Cold water is less dense than warm water and therefore sinks.
B  Cold water is more dense than warm water and therefore rises.
C  Warm water is less dense than cold water and therefore rises.
D  Warm water is more dense than cold water and therefore sinks.
answer C
```

### context q963 (applicable: False, control right: None, $0.001)
**Original**
```
Visible light, X-rays and microwaves are all components of the electromagnetic spectrum.

Which statement about the waves is correct?
A  In a vacuum, microwaves travel faster than visible light and have a shorter wavelength.
B  In a vacuum, microwaves travel at the same speed as visible light and have a shorter wavelength.
C  In a vacuum, X-rays travel faster than visible light and have a shorter wavelength.
D  In a vacuum, X-rays travel at the same speed as visible light and have a shorter wavelength.
answer D
```
Not applicable: The question tests specific facts about named EM waves (visible light, X-rays, microwaves); changing context would change the physics being tested.

### context q1135 (applicable: True, control right: True, $0.023)
**Original**
```
Four wires are made of the same metal.

Which wire has the greatest resistance?
A  a 100 cm long wire with a diameter of 3.0 mm
B  a 100 cm long wire with a diameter of 6.0 mm
C  a 10 cm long wire with a diameter of 3.0 mm
D  a 10 cm long wire with a diameter of 6.0 mm
answer A
```
**Variant 1: FAILED: solver: Thickness of strips not stated, but assuming it is the same, A is still the only correct option.** (solver: problem, Toaster heating elements)
```
Four heating elements for a toaster are made from the same alloy.

Which heating element has the greatest resistance?
A  a 100 cm long strip with a width of 3.0 mm
B  a 100 cm long strip with a width of 6.0 mm
C  a 10 cm long strip with a width of 3.0 mm
D  a 10 cm long strip with a width of 6.0 mm
answer A
```
**Variant 2: OK** (solver: agree, Copper extension lead cables)
```
An electrician has four cables for an extension lead. All the cables are made of copper and each has a circular cross-section.

Which cable has the greatest resistance?
A  a cable 100 cm long with a diameter of 3.0 mm
B  a cable 100 cm long with a diameter of 6.0 mm
C  a cable 10 cm long with a diameter of 3.0 mm
D  a cable 10 cm long with a diameter of 6.0 mm
answer A
notes: check: A 10 cm or 100 cm cable is very short for an extension lead.
```
**Variant 3: OK** (solver: agree, Graphite rods in a school experiment)
```
A student tests four rods of the same graphite material, each with a circular cross-section, in a pencil-lead experiment.

Which rod has the greatest resistance?
A  a rod 100 cm long with a diameter of 3.0 mm
B  a rod 100 cm long with a diameter of 6.0 mm
C  a rod 10 cm long with a diameter of 3.0 mm
D  a rod 10 cm long with a diameter of 6.0 mm
answer A
notes: check: A 100 cm, 6 mm graphite rod is unrealistic for pencil lead.
```
**Variant 4: OK** (solver: agree, Copper cables for a garden light)
```
Four cylindrical copper cables are used to connect a garden light to a power supply. All four are at the same temperature.

Which cable has the greatest resistance?
A  a 100 cm long cable with a diameter of 3.0 mm
B  a 100 cm long cable with a diameter of 6.0 mm
C  a 10 cm long cable with a diameter of 3.0 mm
D  a 10 cm long cable with a diameter of 6.0 mm
answer A
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree, Iron rods in a heater test)
```
A student cuts four round rods from the same piece of iron to use in an electrical heater test. The rods are kept at the same temperature.

Which rod has the greatest electrical resistance between its two ends?
A  a rod of length 100 cm and diameter 3.0 mm
B  a rod of length 100 cm and diameter 6.0 mm
C  a rod of length 10 cm and diameter 3.0 mm
D  a rod of length 10 cm and diameter 6.0 mm
answer A
```

### context q1358 (applicable: False, control right: None, $0.001)
**Original**
```
What is the function of the split-ring commutator in an electric motor with a single rotating coil?
A  to enable the motor to function with an a.c. source
B  to reverse the current in the coil once every revolution
C  to reverse the current in the coil whenever its plane becomes perpendicular to the magnetic field
D  to reverse the current in the coil whenever its plane is parallel with the magnetic field
answer C
```
Not applicable: The question tests knowledge of the split-ring commutator in a d.c. motor itself; a different context would change the physics being tested.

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
Not applicable: The question tests recall of a specific named experiment (alpha scattering by thin foil); changing the context would change the physics being tested.

### context q1688 (applicable: False, control right: None, $0.001)
**Original**
```
The Sun transfers energy to the Earth through electromagnetic radiation.

What are two of the parts of the electromagnetic spectrum to which most of the energy belongs?
A  gamma rays and X-rays
B  infrared radiation and visible light
C  microwaves and visible light
D  radio waves and microwaves
answer B
```
Not applicable: The question tests specific knowledge about the Sun's radiation; changing the source would change the physics and the correct answer.

### context q1831 (applicable: False, control right: None, $0.001)
**Original**
```
Thermal radiation is part of the electromagnetic spectrum.

What is the name of this region of the spectrum?
A  gamma rays
B  infrared
C  ultraviolet
D  visible light
answer B
```
Not applicable: The question tests a single fact (thermal radiation is infrared); any new context would not change it, so only the wording could vary.

### context q2007 (applicable: False, control right: None, $0.001)
**Original**
```
Stars are powered by nuclear reactions that release energy.

Which statement describes the nuclear reaction in stable stars?
A  Nuclear fission converts helium into hydrogen.
B  Nuclear fission converts hydrogen into helium.
C  Nuclear fusion converts helium into hydrogen.
D  Nuclear fusion converts hydrogen into helium.
answer D
```
Not applicable: The question tests specific knowledge of nuclear fusion in stable stars; changing the context would remove the physics being tested.

### context q2125 (applicable: False, control right: None, $0.001)
**Original**
```
Which change takes place in the nucleus when it decays by beta (β) emission?
A  neutron + electron → proton
B  neutron → proton + electron
C  proton + electron → neutron
D  proton → neutron + electron
answer B
```
Not applicable: The question tests a specific nuclear process (beta decay); any different context would change the physics being tested.
