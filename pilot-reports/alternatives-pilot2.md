# Make alternatives, phase 2 pilot (24 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.31** (75,318 tokens in, 27,258 out, 49 calls) in 3.6 minutes.

## numbers

- Questions tried: 12; the AI judged 10 applicable (not applicable: {'Options are statements combining a number with a qualitative trend, not single p': 1, 'Options are word statements combining size description and distance, not single ': 1}).
- Variants written (excluding spares): 40; passed every check: **30**; solver agreed: 30; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 10 of 10.
- Cost: US$0.234 (about US$0.019 per question).
- Reasons variants failed:
  - 5 x some listed quantities did not change by at least 8%
  - 4 x the correct answer is (almost) the same number as the original's
  - 3 x the expression gives 6.947 for the original values, but the original answer is 69000
  - 1 x the expression gives 4.421 for the new values, but the correct option shows 44000
  - 1 x the expression gives 9.263 for the new values, but the correct option shows 93000
  - 1 x the expression gives 3.684 for the new values, but the correct option shows 37000

## context

- Questions tried: 12; the AI judged 6 applicable (not applicable: {'The question tests knowledge of which specific named instrument suits a measurem': 1, "The question is specifically about the Sun's energy source; changing the context": 1, 'The question tests a specific fact about demagnetising a bar magnet (heating it)': 1, 'The question tests a specific named experiment (alpha-particle scattering by thi': 1, 'The question tests the definition of nuclear fission in a power station; changin': 1, 'Question tests specific facts about alpha and beta particles; changing context w': 1}).
- Variants written (excluding spares): 21; passed every check: **18**; solver agreed: 18; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 6 of 6.
- Cost: US$0.079 (about US$0.007 per question).
- Reasons variants failed:
  - 3 x solver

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

### numbers q174 (applicable: True, control right: True, $0.041)
**Original**
```
The mass of an empty flask is 34 g.

The volume of liquid added to the flask is 20 cm^{3}.

The total mass of the flask and the liquid is 50 g.

What is the density of the liquid?
A  0.80 g/cm^{3}
B  1.25 g/cm^{3}
C  2.50 g/cm^{3}
D  4.20 g/cm^{3}
answer A
```
**Variant 1: FAILED: some listed quantities did not change by at least 8%** (solver: n/a)
```
The mass of an empty flask is 30 g.

The volume of liquid added to the flask is 25 cm^{3}.

The total mass of the flask and the liquid is 48 g.

What is the density of the liquid?
A  0.72 g/cm^{3}
B  1.39 g/cm^{3}
C  1.92 g/cm^{3}
D  3.12 g/cm^{3}
answer A
expression: (t-e)/V   e: 34 -> 30 g, V: 20 -> 25 cm^{3}, t: 50 -> 48 g
```
**Variant 2: FAILED: some listed quantities did not change by at least 8%** (solver: n/a)
```
The mass of an empty flask is 36 g.

The volume of liquid added to the flask is 30 cm^{3}.

The total mass of the flask and the liquid is 57 g.

What is the density of the liquid?
A  0.70 g/cm^{3}
B  1.43 g/cm^{3}
C  1.90 g/cm^{3}
D  3.10 g/cm^{3}
answer A
expression: (t-e)/V   e: 34 -> 36 g, V: 20 -> 30 cm^{3}, t: 50 -> 57 g
```
**Variant 3: OK** (solver: agree)
```
The mass of an empty flask is 46 g.

The volume of liquid added to the flask is 32 cm^{3}.

The total mass of the flask and the liquid is 70 g.

What is the density of the liquid?
A  0.75 g/cm^{3}
B  1.33 g/cm^{3}
C  2.19 g/cm^{3}
D  3.63 g/cm^{3}
answer A
expression: (t-e)/V   e: 34 -> 46 g, V: 20 -> 32 cm^{3}, t: 50 -> 70 g
```
**Variant 4: OK** (solver: agree)
```
The mass of an empty flask is 42 g.

The volume of liquid added to the flask is 25 cm^{3}.

The total mass of the flask and the liquid is 72 g.

What is the density of the liquid?
A  1.20 g/cm^{3}
B  0.83 g/cm^{3}
C  2.88 g/cm^{3}
D  4.56 g/cm^{3}
answer A
expression: (mt-mf)/V   mf: 34 -> 42 g, V: 20 -> 25 cm^{3}, mt: 50 -> 72 g
```
**Variant 5: OK** (solver: agree)
```
The mass of an empty flask is 28 g.

The volume of liquid added to the flask is 40 cm^{3}.

The total mass of the flask and the liquid is 64 g.

What is the density of the liquid?
A  0.90 g/cm^{3}
B  1.11 g/cm^{3}
C  1.60 g/cm^{3}
D  2.30 g/cm^{3}
answer A
expression: (mt-mf)/V   mf: 34 -> 28 g, V: 20 -> 40 cm^{3}, mt: 50 -> 64 g
```
**Variant 6: FAILED: not needed (enough variants already)** (solver: agree)
```
The mass of an empty flask is 55 g.

The volume of liquid added to the flask is 15 cm^{3}.

The total mass of the flask and the liquid is 79 g.

What is the density of the liquid?
A  1.60 g/cm^{3}
B  0.63 g/cm^{3}
C  5.27 g/cm^{3}
D  8.93 g/cm^{3}
answer A
expression: (mt-mf)/V   mf: 34 -> 55 g, V: 20 -> 15 cm^{3}, mt: 50 -> 79 g
```

### numbers q341 (applicable: True, control right: True, $0.009)
**Original**
```
An object of mass 4.0 kg is moving with a velocity of 3.0 m/s in a straight line.

What is the momentum of the object?
A  0.75 kg m/s
B  1.3 kg m/s
C  12 kg m/s
D  24 kg m/s
answer C
```
**Variant 1: OK** (solver: agree)
```
An object of mass 5.0 kg is moving with a velocity of 2.0 m/s in a straight line.

What is the momentum of the object?
A  0.40 kg m/s
B  2.5 kg m/s
C  10 kg m/s
D  20 kg m/s
answer C
expression: m*v   m: 4 -> 5 kg, v: 3 -> 2 m/s
```
**Variant 2: OK** (solver: agree)
```
An object of mass 6.0 kg is moving with a velocity of 5.0 m/s in a straight line.

What is the momentum of the object?
A  0.83 kg m/s
B  1.2 kg m/s
C  30 kg m/s
D  150 kg m/s
answer C
expression: m*v   m: 4 -> 6 kg, v: 3 -> 5 m/s
```
**Variant 3: OK** (solver: agree)
```
An object of mass 2.5 kg is moving with a velocity of 8.0 m/s in a straight line.

What is the momentum of the object?
A  0.31 kg m/s
B  3.2 kg m/s
C  20 kg m/s
D  160 kg m/s
answer C
expression: m*v   m: 4 -> 2.5 kg, v: 3 -> 8 m/s
```

### numbers q454 (applicable: True, control right: True, $0.023)
**Original**
```
An aircraft with a mass of 300 000 kg is flying at an altitude of 2000 m with a speed of 100 m/s.

What is the kinetic energy of the aircraft?
A  1.5 × 10^{4} kJ
B  1.5 × 10^{6} kJ
C  3.0 × 10^{6} kJ
D  6.0 × 10^{6} kJ
answer B
```
**Variant 1: OK** (solver: agree)
```
An aircraft with a mass of 200 000 kg is flying at an altitude of 2500 m with a speed of 60 m/s.

What is the kinetic energy of the aircraft?
A  6.0 × 10^{3} kJ
B  3.6 × 10^{5} kJ
C  7.2 × 10^{5} kJ
D  5.0 × 10^{6} kJ
answer B
expression: 0.5*m*v**2/1000   m: 300000 -> 200000 kg, v: 100 -> 60 m/s, h: 2000 -> 2500 m
notes: m = 200000 does not appear in the new question text
```
**Variant 2: OK** (solver: agree)
```
An aircraft with a mass of 400 000 kg is flying at an altitude of 2500 m with a speed of 50 m/s.

What is the kinetic energy of the aircraft?
A  1.0 × 10^{4} kJ
B  5.0 × 10^{5} kJ
C  1.0 × 10^{6} kJ
D  1.0 × 10^{7} kJ
answer B
expression: 0.5*m*v**2/1000   m: 300000 -> 400000 kg, v: 100 -> 50 m/s, h: 2000 -> 2500 m
notes: m = 400000 does not appear in the new question text
```
**Variant 3: OK** (solver: agree)
```
An aircraft with a mass of 250 000 kg is flying at an altitude of 4000 m with a speed of 80 m/s.

What is the kinetic energy of the aircraft?
A  1.0 × 10^{4} kJ
B  8.0 × 10^{5} kJ
C  1.6 × 10^{6} kJ
D  1.0 × 10^{7} kJ
answer B
expression: 0.5*m*v**2/1000   m: 300000 -> 250000 kg, v: 100 -> 80 m/s, h: 2000 -> 4000 m
notes: m = 250000 does not appear in the new question text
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
The pressure due to the liquid on an object immersed in that liquid is 9000 Pa.

The density of the liquid is 1000 kg/m^{3}.

What is the depth of the object below the surface of the liquid?
A  0.9 cm
B  1.1 cm
C  90 cm
D  110 cm
answer C
expression: p/(rho*10)*100   p: 4500 -> 9000 Pa, rho: 900 -> 1000 kg/m^{3}
```

### numbers q680 (applicable: True, control right: True, $0.011)
**Original**
```
The temperature of the water at the bottom of a waterfall is greater than the temperature of the water at the top.

The gravitational potential energy of the water at the top is transferred to thermal energy at the bottom.

The specific heat capacity of water is 4200 J/(kg °C).

What is the temperature difference for a waterfall of height 21 m?
A  0.005 °C
B  0.05 °C
C  20 °C
D  200 °C
answer B
```
**Variant 1: OK** (solver: agree)
```
The temperature of the water at the bottom of a waterfall is greater than the temperature of the water at the top.

The gravitational potential energy of the water at the top is transferred to thermal energy at the bottom.

The specific heat capacity of water is 4200 J/(kg °C).

What is the temperature difference for a waterfall of height 42 m?
A  0.01 °C
B  0.1 °C
C  10 °C
D  100 °C
answer B
expression: 10*h/4200   h: 21 -> 42 m
```
**Variant 2: OK** (solver: agree)
```
The temperature of the water at the bottom of a waterfall is greater than the temperature of the water at the top.

The gravitational potential energy of the water at the top is transferred to thermal energy at the bottom.

The specific heat capacity of water is 4200 J/(kg °C).

What is the temperature difference for a waterfall of height 84 m?
A  0.02 °C
B  0.2 °C
C  80 °C
D  800 °C
answer B
expression: 10*h/4200   h: 21 -> 84 m
```
**Variant 3: OK** (solver: agree)
```
The temperature of the water at the bottom of a waterfall is greater than the temperature of the water at the top.

The gravitational potential energy of the water at the top is transferred to thermal energy at the bottom.

The specific heat capacity of water is 4200 J/(kg °C).

What is the temperature difference for a waterfall of height 126 m?
A  0.03 °C
B  0.3 °C
C  120 °C
D  1200 °C
answer B
expression: 10*h/4200   h: 21 -> 126 m
```

### numbers q848 (applicable: False, control right: None, $0.001)
**Original**
```
An object is placed 30 cm in front of a plane mirror.

Which statement describes the image of the object?
A  The image is the same size and 30 cm from the object.
B  The image is the same size and 60 cm from the object.
C  The image is smaller and 30 cm from the object.
D  The image is smaller and 60 cm from the object.
answer B
```
Not applicable: Options are word statements combining size description and distance, not single plain numbers.

### numbers q950 (applicable: True, control right: True, $0.049)
**Original**
```
The wavelength of blue light changes from 4.7 × 10^{-7} m to 3.5 × 10^{-7} m as it passes from air to water.

What is the speed of this light in water?
A  7.4 × 10^{7} m/s
B  1.3 × 10^{8} m/s
C  2.2 × 10^{8} m/s
D  3.0 × 10^{8} m/s
answer C
```
**Variant 1: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The wavelength of blue light changes from 6.1 × 10^{-7} m to 4.6 × 10^{-7} m as it passes from air to water.

What is the speed of this light in water?
A  7.5 × 10^{7} m/s
B  1.3 × 10^{8} m/s
C  2.3 × 10^{8} m/s
D  3.0 × 10^{8} m/s
answer C
expression: 3e8*lw/la   la: 4.7e-07 -> 6.1e-07 m, lw: 3.5e-07 -> 4.6e-07 m
```
**Variant 2: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The wavelength of blue light changes from 5.8 × 10^{-7} m to 4.1 × 10^{-7} m as it passes from air to water.

What is the speed of this light in water?
A  7.1 × 10^{7} m/s
B  1.4 × 10^{8} m/s
C  2.1 × 10^{8} m/s
D  3.0 × 10^{8} m/s
answer C
expression: 3e8*lw/la   la: 4.7e-07 -> 5.8e-07 m, lw: 3.5e-07 -> 4.1e-07 m
```
**Variant 3: OK** (solver: agree)
```
The wavelength of blue light changes from 6.6 × 10^{-7} m to 4.4 × 10^{-7} m as it passes from air to water.

What is the speed of this light in water?
A  6.7 × 10^{7} m/s
B  1.5 × 10^{8} m/s
C  2.0 × 10^{8} m/s
D  3.0 × 10^{8} m/s
answer C
expression: 3e8*lw/la   la: 4.7e-07 -> 6.6e-07 m, lw: 3.5e-07 -> 4.4e-07 m
```
**Variant 4: FAILED: some listed quantities did not change by at least 8%** (solver: n/a)
```
The wavelength of blue light changes from 6.0 × 10^{-7} m to 3.6 × 10^{-7} m as it passes from air to water.

What is the speed of this light in water?
A  6.0 × 10^{7} m/s
B  1.7 × 10^{8} m/s
C  1.8 × 10^{8} m/s
D  3.0 × 10^{8} m/s
answer C
expression: 3.0*lw/la*10**8   la: 4.7 -> 6 10^{-7} m, lw: 3.5 -> 3.6 10^{-7} m
notes: la = 6 does not appear in the new question text; lw = 3.6 does not appear in the new question text
```
**Variant 5: OK** (solver: agree)
```
The wavelength of blue light changes from 6.0 × 10^{-7} m to 5.4 × 10^{-7} m as it passes from air to water.

What is the speed of this light in water?
A  9.0 × 10^{7} m/s
B  1.1 × 10^{8} m/s
C  2.7 × 10^{8} m/s
D  3.0 × 10^{8} m/s
answer C
expression: 3.0*lw/la*10**8   la: 4.7 -> 6 10^{-7} m, lw: 3.5 -> 5.4 10^{-7} m
notes: la = 6 does not appear in the new question text; lw = 5.4 does not appear in the new question text
```
**Variant 6: OK** (solver: agree)
```
The wavelength of blue light changes from 6.0 × 10^{-7} m to 3.9 × 10^{-7} m as it passes from air to water.

What is the speed of this light in water?
A  6.5 × 10^{7} m/s
B  1.5 × 10^{8} m/s
C  1.95 × 10^{8} m/s
D  3.0 × 10^{8} m/s
answer C
expression: 3.0*lw/la*10**8   la: 4.7 -> 6 10^{-7} m, lw: 3.5 -> 3.9 10^{-7} m
notes: la = 6 does not appear in the new question text; lw = 3.9 does not appear in the new question text
```

### numbers q1571 (applicable: True, control right: True, $0.007)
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
The nuclide notation for an isotope of copper is ^{63}_{29}Cu.

How many nucleons are in a nucleus of this isotope?
A  29
B  34
C  63
D  92
answer C
expression: A   A: 109 -> 63 , Z: 47 -> 29 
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
The nuclide notation for an isotope of lead is ^{207}_{82}Pb.

How many nucleons are in a nucleus of this isotope?
A  82
B  125
C  207
D  289
answer C
expression: A   A: 109 -> 207 , Z: 47 -> 82 
```

### numbers q1801 (applicable: True, control right: True, $0.013)
**Original**
```
The notation represents the nucleus of a gold atom.

^{197}_{79}Au

The relative charge on a proton is +1.

What is the relative charge on the gold nucleus?
A  +79
B  +118
C  +197
D  +276
answer A
```
**Variant 1: OK** (solver: agree)
```
The notation represents the nucleus of a silver atom.

^{107}_{47}Ag

The relative charge on a proton is +1.

What is the relative charge on the silver nucleus?
A  +47
B  +60
C  +107
D  +154
answer A
expression: Z   Z: 79 -> 47 , A: 197 -> 107 
```
**Variant 2: OK** (solver: agree)
```
The notation represents the nucleus of a copper atom.

^{63}_{29}Cu

The relative charge on a proton is +1.

What is the relative charge on the copper nucleus?
A  +29
B  +34
C  +63
D  +92
answer A
expression: Z   Z: 79 -> 29 , A: 197 -> 63 
```
**Variant 3: FAILED: some listed quantities did not change by at least 8%; the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The notation represents the nucleus of a lead atom.

^{208}_{82}Pb

The relative charge on a proton is +1.

What is the relative charge on the lead nucleus?
A  +82
B  +126
C  +208
D  +290
answer A
expression: Z   Z: 79 -> 82 , A: 197 -> 208 
```
**Variant 4: OK** (solver: agree)
```
The notation represents the nucleus of a silver atom.

^{108}_{47}Ag

The relative charge on a proton is +1.

What is the relative charge on the silver nucleus?
A  +47
B  +61
C  +108
D  +155
answer A
expression: Z   Z: 79 -> 47 , A: 197 -> 108 
```
**Variant 5: FAILED: some listed quantities did not change by at least 8%; the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The notation represents the nucleus of a lead atom.

^{207}_{82}Pb

The relative charge on a proton is +1.

What is the relative charge on the lead nucleus?
A  +82
B  +125
C  +207
D  +289
answer A
expression: Z   Z: 79 -> 82 , A: 197 -> 207 
```

### numbers q1886 (applicable: True, control right: True, $0.026)
**Original**
```
The average distance from the Earth to the Sun is 1.5 × 10^{11} m.

What is the orbital speed of the Earth?
A  4.0 × 10^{5} km/day
B  1.3 × 10^{6} km/day
C  2.6 × 10^{6} km/day
D  1.9 × 10^{14} km/day
answer C
```
**Variant 1: OK** (solver: agree)
```
The average distance from a planet to the Sun is 2.3 × 10^{11} m. The planet takes 687 days to orbit the Sun once.

What is the orbital speed of the planet?
A  3.3 × 10^{5} km/day
B  1.1 × 10^{6} km/day
C  2.1 × 10^{6} km/day
D  1.6 × 10^{14} km/day
answer C
expression: 2*pi*r/1000/T   r: 1.5e+11 -> 2.3e+11 m, T: 365 -> 687 days
```
**Variant 2: OK** (solver: agree)
```
The average distance from a planet to the Sun is 1.1 × 10^{11} m. The planet takes 225 days to orbit the Sun once.

What is the orbital speed of the planet?
A  4.9 × 10^{5} km/day
B  1.5 × 10^{6} km/day
C  3.1 × 10^{6} km/day
D  2.3 × 10^{14} km/day
answer C
expression: 2*pi*r/1000/T   r: 1.5e+11 -> 1.1e+11 m, T: 365 -> 225 days
```
**Variant 3: OK** (solver: agree)
```
The average distance from a planet to the Sun is 5.8 × 10^{10} m. The planet takes 88 days to orbit the Sun once.

What is the orbital speed of the planet?
A  6.6 × 10^{5} km/day
B  2.1 × 10^{6} km/day
C  4.1 × 10^{6} km/day
D  3.1 × 10^{14} km/day
answer C
expression: 2*pi*r/1000/T   r: 1.5e+11 -> 5.8e+10 m, T: 365 -> 88 days
```

### numbers q2127 (applicable: True, control right: True, $0.038)
**Original**
```
The galaxy Draco II is a distance of 6.6 × 10^{20} m from Earth.

What is this distance in light-years?
A  1.4 × 10^{4} light-years
B  6.9 × 10^{4} light-years
C  1.4 × 10^{6} light-years
D  6.9 × 10^{6} light-years
answer B
```
**Variant 1: FAILED: the expression gives 6.947 for the original values, but the original answer is 69000; the expression gives 4.421 for the new values, but the correct option shows 44000** (solver: n/a)
```
The galaxy Draco II is a distance of 4.2 × 10^{20} m from Earth.

What is this distance in light-years?
A  2.3 × 10^{4} light-years
B  4.4 × 10^{4} light-years
C  2.3 × 10^{6} light-years
D  4.4 × 10^{6} light-years
answer B
expression: d/0.95   d: 6.6 -> 4.2 10^{20} m
notes: d = 4.2 does not appear in the new question text
```
**Variant 2: FAILED: the expression gives 6.947 for the original values, but the original answer is 69000; the expression gives 9.263 for the new values, but the correct option shows 93000** (solver: n/a)
```
The galaxy Draco II is a distance of 8.8 × 10^{20} m from Earth.

What is this distance in light-years?
A  1.1 × 10^{4} light-years
B  9.3 × 10^{4} light-years
C  1.1 × 10^{6} light-years
D  9.3 × 10^{6} light-years
answer B
expression: d/0.95   d: 6.6 -> 8.8 10^{20} m
notes: d = 8.8 does not appear in the new question text
```
**Variant 3: FAILED: the expression gives 6.947 for the original values, but the original answer is 69000; the expression gives 3.684 for the new values, but the correct option shows 37000** (solver: n/a)
```
The galaxy Draco II is a distance of 3.5 × 10^{20} m from Earth.

What is this distance in light-years?
A  2.7 × 10^{4} light-years
B  3.7 × 10^{4} light-years
C  2.7 × 10^{6} light-years
D  3.7 × 10^{6} light-years
answer B
expression: d/0.95   d: 6.6 -> 3.5 10^{20} m
notes: d = 3.5 does not appear in the new question text
```
**Variant 4: OK** (solver: agree)
```
The galaxy Draco II is a distance of 4.5 × 10^{20} m from Earth.

What is this distance in light-years?
A  2.1 × 10^{4} light-years
B  4.7 × 10^{4} light-years
C  2.1 × 10^{6} light-years
D  4.7 × 10^{6} light-years
answer B
expression: d/9.5e15   d: 6.6e+20 -> 4.5e+20 m
```
**Variant 5: OK** (solver: agree)
```
The galaxy Draco II is a distance of 8.4 × 10^{20} m from Earth.

What is this distance in light-years?
A  1.1 × 10^{4} light-years
B  8.8 × 10^{4} light-years
C  1.1 × 10^{6} light-years
D  8.8 × 10^{6} light-years
answer B
expression: d/9.5e15   d: 6.6e+20 -> 8.4e+20 m
```
**Variant 6: OK** (solver: agree)
```
The galaxy Draco II is a distance of 3.8 × 10^{20} m from Earth.

What is this distance in light-years?
A  2.5 × 10^{4} light-years
B  4.0 × 10^{4} light-years
C  2.5 × 10^{6} light-years
D  4.0 × 10^{6} light-years
answer B
expression: d/9.5e15   d: 6.6e+20 -> 3.8e+20 m
```
**Variant 7: FAILED: not needed (enough variants already)** (solver: agree)
```
The galaxy Draco II is a distance of 5.7 × 10^{20} m from Earth.

What is this distance in light-years?
A  1.7 × 10^{4} light-years
B  6.0 × 10^{4} light-years
C  1.7 × 10^{6} light-years
D  6.0 × 10^{6} light-years
answer B
expression: d/9.5e15   d: 6.6e+20 -> 5.7e+20 m
```

### context q52 (applicable: True, control right: True, $0.013)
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
**Variant 1: OK** (solver: agree, Boat crossing water with a side current)
```
A boat is travelling at 60 m/s in a northerly direction across still water when a river current from the east begins to push it sideways. The speed of the current is 13 m/s.

What is the magnitude of the boat's velocity when the current is acting?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```
**Variant 2: OK** (solver: agree, Model rocket hit by sideways gust)
```
A model rocket is flying upwards at 60 m/s when a horizontal gust of wind from one side starts to blow. The gust gives the rocket a sideways speed of 13 m/s.

What is the magnitude of the rocket's velocity when the gust is acting?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```
**Variant 3: OK** (solver: agree, Cyclist carried sideways by a moving walkway)
```
A cyclist is riding at 60 m/s in a straight line due north on a long flat track. A moving walkway at right angles to the track, travelling east to west, carries the cyclist sideways at 13 m/s as well. Treat the speeds as constant.

What is the magnitude of the cyclist's resultant velocity?
A  47 m/s
B  59 m/s
C  61 m/s
D  73 m/s
answer C
```

### context q9 (applicable: False, control right: None, $0.001)
**Original**
```
Which measuring instrument is used to measure the diameter of a thin metal wire?
A  30 cm rule
B  measuring tape
C  metre rule
D  micrometre screw gauge
answer D
```
Not applicable: The question tests knowledge of which specific named instrument suits a measurement; changing the context would change what is being tested.

### context q168 (applicable: True, control right: True, $0.018)
**Original**
```
Which two quantities must be known to determine the density of a material?
A  mass and area
B  mass and volume
C  weight and area
D  weight and volume
answer B
```
**Variant 1: FAILED: solver: Option D is arguably also valid because weight/g gives mass, but B is the intended answer.** (solver: problem, Jeweller testing a metal ring)
```
A jeweller wants to find out whether a small metal ring is made of pure gold. Which two quantities must the jeweller know to determine the density of the metal?
A  mass and surface area
B  mass and volume
C  weight and surface area
D  weight and volume
answer B
```
**Variant 2: FAILED: solver: Option D could also work if g is known, but B is the intended answer.** (solver: problem, Builder comparing stones for a wall)
```
A builder is comparing different types of stone for a garden wall. Which two quantities must be known to determine the density of a piece of stone?
A  mass and area of one face
B  mass and volume
C  weight and area of one face
D  weight and volume
answer B
```
**Variant 3: FAILED: solver: Option D could also work if g is known, but B is the intended answer.** (solver: problem, Student identifying an unknown liquid)
```
A student in a science club is given an unknown liquid in a beaker and asked to identify it by its density. Which two quantities must the student know about the liquid to determine its density?
A  mass and area of the liquid surface
B  mass and volume
C  weight and area of the liquid surface
D  weight and volume
answer B
```
**Variant 4: OK** (solver: agree, River pebble density)
```
A student wants to find the density of a smooth pebble collected from a river. Which two quantities must the student measure directly to calculate its density?
A  mass and surface area
B  mass and volume
C  weight and surface area
D  weight and volume
answer B
```
**Variant 5: OK** (solver: agree, Jeweller testing a gold bar)
```
A jeweller wants to find the density of a small gold bar. Which two quantities must be known to calculate the density of the gold?
A  mass and area of the largest face
B  mass and volume
C  weight and area of the largest face
D  weight and volume
answer B
```
**Variant 6: OK** (solver: agree, Kitchen cooking oil)
```
A cook wants to work out the density of cooking oil in a bottle. Which two quantities must be known to calculate the density of the oil?
A  mass and area of the surface
B  mass and volume
C  weight and area of the surface
D  weight and volume
answer B
```
**Variant 7: FAILED: not needed (enough variants already)** (solver: agree, Builder comparing wood blocks)
```
A builder is comparing different types of wood for a shelf. Which two quantities must be known to calculate the density of a block of wood?
A  mass and area of one side
B  mass and volume
C  weight and area of one side
D  weight and volume
answer B
```

### context q465 (applicable: False, control right: None, $0.001)
**Original**
```
What is the main process by which energy is produced in the Sun?
A  combustion
B  nuclear fission
C  nuclear fusion
D  radioactive decay
answer C
```
Not applicable: The question is specifically about the Sun's energy source; changing the context would change the physics being tested.

### context q674 (applicable: True, control right: True, $0.013)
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
**Variant 1: OK** (solver: agree, Metal block heated in a workshop)
```
A metal block in a school workshop has a mass of 800 g and a specific heat capacity of 250 J/(kg °C). A heater supplies it with 5300 J of energy, and the block absorbs all of it.

What is the increase in temperature of the block?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```
**Variant 2: OK** (solver: agree, Empty pot heated on a stove)
```
A solid metal cooking pot of mass 800 g has a specific heat capacity of 250 J/(kg °C). It is placed on a hot stove and takes in 5300 J of thermal energy.

By how much does the temperature of the pot rise?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```
**Variant 3: OK** (solver: agree, Metal statue warmed by sunlight)
```
A decorative metal statue has a mass of 800 g and a specific heat capacity of 250 J/(kg °C). Sunlight shining on it delivers 5300 J of energy, all of which is absorbed by the statue.

What is the temperature rise of the statue?
A  0.027 °C
B  17 °C
C  27 °C
D  17 000 °C
answer C
```

### context q858 (applicable: True, control right: True, $0.014)
**Original**
```
What causes the change in direction when light travels from air into glass?
A  The amplitude of the light changes.
B  The colour of the light changes.
C  The frequency of the light changes.
D  The speed of the light changes.
answer D
```
**Variant 1: OK** (solver: agree, Torch beam entering swimming pool water)
```
A torch beam shines from the air into the water of a swimming pool, and the beam changes direction at the surface. What causes this change in direction?
A  The amplitude of the light changes.
B  The colour of the light changes.
C  The frequency of the light changes.
D  The speed of the light changes.
answer D
```
**Variant 2: OK** (solver: agree, Laser pen entering clear plastic block)
```
A student shines a laser pen from the air into a clear plastic block. The beam bends as it enters the block. What is the cause of the beam changing direction?
A  The amplitude of the laser light changes.
B  The colour of the laser light changes.
C  The frequency of the laser light changes.
D  The speed of the laser light changes.
answer D
```
**Variant 3: OK** (solver: agree, Sunlight entering a diamond ring)
```
Sunlight passes from the air into a diamond in a ring and changes direction at the surface of the diamond. Which change in the light causes this change in direction?
A  The amplitude of the sunlight changes.
B  The colour of the sunlight changes.
C  The frequency of the sunlight changes.
D  The speed of the sunlight changes.
answer D
```

### context q1050 (applicable: False, control right: None, $0.001)
**Original**
```
Which method is used to demagnetise a bar magnet?
A  lower it into water
B  heat it with a Bunsen burner
C  place it in a metal box
D  suspend it in a sling
answer B
```
Not applicable: The question tests a specific fact about demagnetising a bar magnet (heating it); changing the object would change the physics being tested.

### context q1312 (applicable: True, control right: True, $0.007)
**Original**
```
Where must a fuse be connected in a mains electric circuit?
A  the earth wire only
B  the live wire only
C  the neutral wire only
D  the live wire and the earth wire
answer B
```
**Variant 1: OK** (solver: agree, Hair dryer mains plug)
```
A fuse is to be fitted inside a plug for a hair dryer. Which wire in the mains cable should the fuse be connected to?
A  the earth wire only
B  the live wire only
C  the neutral wire only
D  the live wire and the earth wire
answer B
```
**Variant 2: OK** (solver: agree, Electrician wiring a kitchen oven)
```
An electrician installs a new electric oven in a kitchen. To protect the oven from too much current, where must the fuse be placed in the mains wiring?
A  in the earth wire only
B  in the live wire only
C  in the neutral wire only
D  in both the live wire and the earth wire
answer B
```
**Variant 3: OK** (solver: agree, Workshop electric drill wiring)
```
A school workshop has a mains-powered electric drill with a fuse built into its cable. Which part of the mains supply wiring to the drill must contain the fuse so that the drill is disconnected from the high voltage when the fuse blows?
A  the earth wire only
B  the live wire only
C  the neutral wire only
D  the live wire and the earth wire
answer B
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
Not applicable: The question tests a specific named experiment (alpha-particle scattering by thin metal foil); changing the context would change the physics being tested.

### context q1726 (applicable: False, control right: None, $0.001)
**Original**
```
Which statement describes how nuclear energy is released by fission in a nuclear power station?
A  Atoms join together to make molecules.
B  Heavy nuclei split into lighter nuclei.
C  Light nuclei join together to form heavier nuclei.
D  Molecules break down into atoms.
answer B
```
Not applicable: The question tests the definition of nuclear fission in a power station; changing the context would alter or remove the physics being tested.

### context q1907 (applicable: True, control right: True, $0.008)
**Original**
```
The frequency of a wave is doubled. The speed of the wave does not change.

What happens to the wavelength of the wave?
A  It becomes four times as large.
B  It does not change.
C  It doubles.
D  It halves.
answer D
```
**Variant 1: OK** (solver: agree, Waves on a long rope)
```
A student shakes one end of a long rope more quickly so that the frequency of the waves on the rope is doubled. The speed of the waves along the rope does not change.

What happens to the wavelength of the waves on the rope?
A  It becomes four times as large.
B  It does not change.
C  It doubles.
D  It halves.
answer D
```
**Variant 2: OK** (solver: agree, Sound from a loudspeaker in a room)
```
A loudspeaker produces a sound note. The frequency of the note is then doubled. The speed of sound in the air in the room does not change.

What happens to the wavelength of the sound waves?
A  It becomes four times as large.
B  It does not change.
C  It doubles.
D  It halves.
answer D
```
**Variant 3: OK** (solver: agree, Ripples made by a paddle in a pool)
```
A paddle moves up and down in a swimming pool, making ripples on the surface. The paddle is moved so that the frequency of the ripples is doubled. The speed of the ripples across the water stays the same.

What happens to the distance between neighbouring crests of the ripples?
A  It becomes four times as large.
B  It does not change.
C  It doubles.
D  It halves.
answer D
```

### context q2082 (applicable: False, control right: None, $0.001)
**Original**
```
Three statements about alpha (α) particles and beta (β) particles are listed.

1 The magnitude of the charge on an α-particle is twice the charge on a β-particle.
2 The mass of an α-particle is large compared with the mass of a β-particle.
3 The kinetic energy of an α-particle is small compared to the kinetic energy of a β-particle.

Which statements help to explain the different ionising effects of α-particles and β-particles?
A  1, 2 and 3
B  1 and 2 only
C  1 and 3 only
D  2 and 3 only
answer B
```
Not applicable: Question tests specific facts about alpha and beta particles; changing context would alter the physics being tested.
