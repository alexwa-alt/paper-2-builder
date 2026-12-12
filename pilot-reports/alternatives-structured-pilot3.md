# Structured questions: rewriting pilot (physics-p4, 20 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.00** (260,946 tokens in, 78,494 out, 110 calls) in 9.1 minutes.

## numbers

- Tried 10; the AI judged 9 applicable (not applicable: {'The question is qualitative recall (describing a timing method and matching instruments to': 1}).
- Variants written: 22; passed every check: **18**; blind solver agreed: 17; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 9 of 9.
- Cost US$0.517 for 50 calls (about US$0.052 per question).
- Why variants failed:
  - 2 x the parts must be exactly (a), (b), (b)(i), (b)(ii) in that order, not (a), (b)(i), (b)(ii)
  - 2 x the parts must be exactly (a), (a)(i), (a)(ii), (b), (c) in that order, not (a)(i), (a)(ii), (b), (c)

## context

- Tried 5; the AI judged 2 applicable (not applicable: {'The question tests recall of specific energy resources that use water, so the setting is t': 1, 'The question tests recall of total internal reflection and the named device (optical fibre': 1, 'The question tests specific named cosmology facts (the Milky Way, the Big Bang theory, the': 1}).
- Variants written: 7; passed every check: **4**; blind solver agreed: 2; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 2 of 2.
- Cost US$0.202 for 20 calls (about US$0.040 per question).
- Why variants failed:
  - 2 x the parts must be exactly (a), (b), (b)(i), (b)(ii) in that order, not (a), (b)(i), (b)(ii)
  - 1 x the wording is too close to the original: change the setting more

## both

- Tried 5; the AI judged 4 applicable (not applicable: {'Part (a) tests recall that seismic P-waves are longitudinal and S-waves are transverse, so': 1}).
- Variants written: 13; passed every check: **6**; blind solver agreed: 6; uncertain (it lost marks on the original): 0; questions where it did: 1.
- Questions with at least one good variant: 3 of 4.
- Cost US$0.284 for 25 calls (about US$0.057 per question).
- Why variants failed:
  - 3 x the blind solver lost marks on calculation part (c)
  - 2 x part (b) has no text
  - 2 x the wording is too close to the original: change the setting more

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
Not applicable: The question is qualitative recall (describing a timing method and matching instruments to quantities) with no numerical inputs that can be changed by 10% or recalculated.

### numbers p4-87 (applicable: True, control right: True, 5 calls, $0.039)
**Original**
```
(a) [2] State the principle of conservation of energy.
(b) [0] A wind turbine has a maximum output power of 1.8 MW. The turbine operates at maximum power for 4.0 h.
(b)(i) [1] Define the unit kWh.
(b)(ii) [2] Calculate the energy produced by the wind turbine operating at maximum power for 4.0 h. Give your answer in kWh.
(c) [2] Radiation from the Sun is the main source of energy for most of our energy resources.

State two energy resources that are not due to radiation from the Sun.
-- mark scheme --
(a) [2] energy cannot be created or destroyed | energy can be transferred / transformed (between energy stores)
(b)(i) [1] energy transferred in one hour at a rate of transfer of 1 kW
(b)(ii) [2] 7200 (kWh) | (Δ)E = Pt OR (ΔE) = Pt OR 1800 × 4.0 OR 1.8 × 4.0 OR 7.2 × 10^n
(c) [2] any two from: geothermal; nuclear; tidal
```
**Variant 1: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
(a) [2] State the principle of conservation of energy.
(b) [0] A wind turbine has a maximum output power of 2.4 MW. The turbine operates at maximum power for 5.0 h.
(b)(i) [1] Define the unit kWh.
(b)(ii) [2] Calculate the energy produced by the wind turbine operating at maximum power for 5.0 h. Give your answer in kWh.
(c) [2] Radiation from the Sun is the main source of energy for most of our energy resources.

State two energy resources that are not due to radiation from the Sun.
-- mark scheme --
(a) [2] energy cannot be created or destroyed | energy can be transferred / transformed (between energy stores), total energy stays the same
(b) [0] 
(b)(i) [1] energy transferred in one hour at a rate of transfer of 1 kW
(b)(ii) [2] C1: E = Pt OR 2400 × 5.0 OR 2.4 × 5.0 OR 1.2 × 10^n | A1: 12000 (kWh)
(c) [2] any two from: geothermal; nuclear; tidal | B1 for each of the two correct resources (second mark for a different second resource)
```
changed: power 1.8 MW -> 2.4 MW; time 4.0 h -> 5.0 h; answer 7200 kWh -> 12000 kWh
notes: check: examiner said: Sheet 1 (c): the student gave three resources (nuclear, geothermal, tidal), but the question asks for two. All three are correct, so full ma; check: Check the mark scheme: 2.4 MW × 5.0 h = 12 000 kWh is correct, but the alternative '1.2 × 10^n' should read '1.2 × 10^n' for 12 000 (fine) —
![alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-1-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-1-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-1-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
(a) [2] State the principle of conservation of energy.
(b) [0] A wind turbine has a maximum output power of 1.5 MW. The turbine operates at maximum power for 3.0 h.
(b)(i) [1] Define the unit kWh.
(b)(ii) [2] Calculate the energy produced by the wind turbine operating at maximum power for 3.0 h. Give your answer in kWh.
(c) [2] Radiation from the Sun is the main source of energy for most of our energy resources.

State two energy resources that are not due to radiation from the Sun.
-- mark scheme --
(a) [2] energy cannot be created or destroyed | energy can be transferred / transformed (between energy stores), total energy stays the same
(b) [0] 
(b)(i) [1] energy transferred in one hour at a rate of transfer of 1 kW
(b)(ii) [2] C1: E = Pt OR 1500 × 3.0 OR 1.5 × 3.0 OR 4.5 × 10^n | A1: 4500 (kWh)
(c) [2] any two from: geothermal; nuclear; tidal | B1 for each of the two correct resources (second mark for a different second resource)
```
changed: power 1.8 MW -> 1.5 MW; time 4.0 h -> 3.0 h; answer 7200 kWh -> 4500 kWh
notes: check: examiner said: Sheet 1 (c): the student gave three resources (nuclear, geothermal, tidal), but the question asks for two. All three are correct, so full ma; check: 1.5 MW × 3.0 h = 4500 kWh is correct and the steps match the original. The mark scheme has a stray '(b) [0]' line that can be ignored.
![alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-2-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-2-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-2-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-87-numbers-2-ms1.png)

### numbers p4-155 (applicable: True, control right: True, 5 calls, $0.052)
**Original**
```
(a) [3] The temperature of a fixed mass of gas at constant volume is decreased.

State and explain, in terms of particles, how the pressure of the gas changes.
(b)(i) [1] State the value of absolute zero in °C.
(b)(ii) [2] Explain what is meant by the term absolute zero. Refer to particles in your answer.
(c) [3] Cylinder 1 contains 350 cm3 of gas at a pressure of 9.0 × 10^4 Pa. The gas is transferred to cylinder 2 and the pressure increases to 1.6 × 10^5 Pa. The temperature remains constant.

Calculate the volume of cylinder 2.
-- mark scheme --
(a) [3] pressure decreases AND particles have smaller velocity / momentum / smaller EK / kinetic energy (when temperature is lower) | lower rate / frequency of collision of particles | particles collide with smaller force OR smaller impulse change
(b)(i) [1] –273 (°C)
(b)(ii) [2] (temperature at which) particles have least EK / kinetic energy | lowest possible temperature
(c) [3] 200 cm3 (A3) | pV = constant OR 9.0 × 10^4 × 350 = 1.6 × 10^5 × V2 (C1) | V2 = [9.0 × 10^4 × 350] / 1.6 × 10^5 OR V2 = 2.0 × 10^N OR 1.97 × 10^N (C1)
```
**Variant 1: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
(a) [3] The temperature of a fixed mass of gas at constant volume is decreased.

State and explain, in terms of particles, how the pressure of the gas changes.
(b)(i) [1] State the value of absolute zero in °C.
(b)(ii) [2] Explain what is meant by the term absolute zero. Refer to particles in your answer.
(c) [3] Cylinder 1 contains 480 cm^{3} of gas at a pressure of 1.2 × 10^{5} Pa. The gas is transferred to cylinder 2 and the pressure increases to 2.4 × 10^{5} Pa. The temperature remains constant.

Calculate the volume of cylinder 2.
-- mark scheme --
(a) [3] B1: pressure decreases | B1: particles have smaller average speed / velocity / momentum / smaller kinetic energy (when temperature is lower) | B1: lower rate / frequency of collisions of particles with the walls OR particles collide with the walls with smaller force / smaller impulse change
(b)(i) [1] B1: -273 (°C)
(b)(ii) [2] B1: lowest possible temperature | B1: (temperature at which) particles have least / lowest possible kinetic energy
(c) [3] C1: pV = constant OR p_{1}V_{1} = p_{2}V_{2} OR 1.2 × 10^{5} × 480 = 2.4 × 10^{5} × V_{2} | C1: V_{2} = (1.2 × 10^{5} × 480) / (2.4 × 10^{5}) | A1: 240 (cm^{3})
```
changed: volume of gas in cylinder 1: 350 cm^{3} -> 480 cm^{3}; initial pressure: 9.0 × 10^{4} Pa -> 1.2 × 10^{5} Pa; final pressure: 1.6 × 10^{5} Pa -> 2.4 × 10^{5} Pa; answer to (c): about 200 cm^{3} -> 240 cm^{3}
notes: check: examiner said: Sheet 1 (c): the mark scheme's answer of 200 cm3 is only approximate; 9.0e4 x 350 / 1.6e5 = 196.9 cm3, so the scheme is loosely worded, but ; check: judged easier than the original (Parts (a) and (b) are unchanged. In (c) the numbers are simpler: 1.2×10^5 × 480 / 2.4×10^5 gives exa)
![alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-1-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-1-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-1-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
(a) [3] The temperature of a fixed mass of gas at constant volume is decreased.

State and explain, in terms of particles, how the pressure of the gas changes.
(b)(i) [1] State the value of absolute zero in °C.
(b)(ii) [2] Explain what is meant by the term absolute zero. Refer to particles in your answer.
(c) [3] Cylinder 1 contains 280 cm^{3} of gas at a pressure of 7.5 × 10^{4} Pa. The gas is transferred to cylinder 2 and the pressure increases to 2.1 × 10^{5} Pa. The temperature remains constant.

Calculate the volume of cylinder 2.
-- mark scheme --
(a) [3] B1: pressure decreases | B1: particles have smaller average speed / velocity / momentum / smaller kinetic energy (when temperature is lower) | B1: lower rate / frequency of collisions of particles with the walls OR particles collide with the walls with smaller force / smaller impulse change
(b)(i) [1] B1: -273 (°C)
(b)(ii) [2] B1: lowest possible temperature | B1: (temperature at which) particles have least / lowest possible kinetic energy
(c) [3] C1: pV = constant OR p_{1}V_{1} = p_{2}V_{2} OR 7.5 × 10^{4} × 280 = 2.1 × 10^{5} × V_{2} | C1: V_{2} = (7.5 × 10^{4} × 280) / (2.1 × 10^{5}) | A1: 100 (cm^{3})
```
changed: volume of gas in cylinder 1: 350 cm^{3} -> 280 cm^{3}; initial pressure: 9.0 × 10^{4} Pa -> 7.5 × 10^{4} Pa; final pressure: 1.6 × 10^{5} Pa -> 2.1 × 10^{5} Pa; answer to (c): about 200 cm^{3} -> 100 cm^{3}
notes: check: examiner said: Sheet 1 (c): the mark scheme's answer of 200 cm3 is only approximate; 9.0e4 x 350 / 1.6e5 = 196.9 cm3, so the scheme is loosely worded, but 
![alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-2-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-2-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-2-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-155-numbers-2-ms1.png)

### numbers p4-205 (applicable: True, control right: True, 7 calls, $0.104)
**Original**
```
(a) [2] Define the specific latent heat of fusion of a substance.
(b) [0] Small pieces of ice at 0 °C are added to 0.35 kg of water. The initial temperature of the water is 24.5 °C. The temperature of the water decreases to 0 °C. The water loses 35 000 J of thermal energy as it cools. All of the ice added to the water melts.

The specific latent heat of fusion of ice is 3.3 × 10^5 J/kg.

Calculate:
(b)(i) [2] the specific heat capacity of water
(b)(ii) [3] the mass of ice added to the water.
-- mark scheme --
(a) [2] M1: (thermal) energy to change state o.w.t.t.e. | A1: to melt (solid) per kg / unit mass NOT per °C
(b)(i) [2] C1: E = mc(Δ)T in any form OR (c =) E / m(Δ)T OR (c =) 35 000 / (0.35 × 24.5) | A1: (c =) 4 100 J / (kg °C)
(b)(ii) [3] B1: use of 35 000 | C1: E = ml in any form OR (m =) E / l OR 35000 / 3.3 × 10^5 | A1: (m =) 0.11 kg
```
**Variant 1: FAILED: the parts must be exactly (a), (b), (b)(i), (b)(ii) in that order, not (a), (b)(i), (b)(ii)** (solver: n/a)
**Rewritten**
```
Small pieces of ice at 0 °C are added to 0.45 kg of water. The initial temperature of the water is 22.0 °C. The temperature of the water decreases to 0 °C. The water loses 41 000 J of thermal energy as it cools. All of the ice added to the water melts.

The specific latent heat of fusion of ice is 2.9 × 10^{5} J/kg.
(a) [2] Define the specific latent heat of fusion of a substance.
(b)(i) [2] Calculate the specific heat capacity of water.
(b)(ii) [3] Calculate the mass of ice added to the water.
-- mark scheme --
(a) [2] M1: (thermal) energy to change state o.w.t.t.e. | A1: to melt (solid) per kg / unit mass NOT per °C
(b)(i) [2] C1: E = mc(Δ)T in any form OR (c =) E / m(Δ)T OR (c =) 41 000 / (0.45 × 22.0) | A1: (c =) 4 100 J / (kg °C)
(b)(ii) [3] B1: use of 41 000 | C1: E = ml in any form OR (m =) E / l OR 41 000 / 2.9 × 10^{5} | A1: (m =) 0.14 kg
```
changed: mass of water 0.35 kg -> 0.45 kg; initial temperature 24.5 °C -> 22.0 °C; energy lost 35 000 J -> 41 000 J; specific latent heat of fusion 3.3 × 10^5 -> 2.9 × 10^5 J/kg; answers now c = 4 100 J/(kg °C), m = 0.14 kg
**Variant 2: FAILED: the parts must be exactly (a), (b), (b)(i), (b)(ii) in that order, not (a), (b)(i), (b)(ii)** (solver: n/a)
**Rewritten**
```
Small pieces of ice at 0 °C are added to 0.32 kg of water. The initial temperature of the water is 34.0 °C. The temperature of the water decreases to 0 °C. The water loses 46 000 J of thermal energy as it cools. All of the ice added to the water melts.

The specific latent heat of fusion of ice is 3.7 × 10^{5} J/kg.
(a) [2] Define the specific latent heat of fusion of a substance.
(b)(i) [2] Calculate the specific heat capacity of water.
(b)(ii) [3] Calculate the mass of ice added to the water.
-- mark scheme --
(a) [2] M1: (thermal) energy to change state o.w.t.t.e. | A1: to melt (solid) per kg / unit mass NOT per °C
(b)(i) [2] C1: E = mc(Δ)T in any form OR (c =) E / m(Δ)T OR (c =) 46 000 / (0.32 × 34.0) | A1: (c =) 4 200 J / (kg °C)
(b)(ii) [3] B1: use of 46 000 | C1: E = ml in any form OR (m =) E / l OR 46 000 / 3.7 × 10^{5} | A1: (m =) 0.12 kg
```
changed: mass of water 0.35 kg -> 0.32 kg (about 9% would be too small, see note: other inputs changed by more than 10%); initial temperature 24.5 °C -> 34.0 °C; energy lost 35 000 J -> 46 000 J; specific latent heat of fusion 3.3 × 10^5 -> 3.7 × 10^5 J/kg; answers now c = 4 200 J/(kg °C), m = 0.12 kg
**Variant 3: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
(a) [2] Define the specific latent heat of fusion of a substance.
(b) [0] Small pieces of ice at 0 °C are added to 0.45 kg of water. The initial temperature of the water is 20.5 °C. The temperature of the water decreases to 0 °C. The water loses 39 000 J of thermal energy as it cools. All of the ice added to the water melts.

The specific latent heat of fusion of ice is 2.9 × 10^{5} J/kg.

Calculate:
(b)(i) [2] the specific heat capacity of water
(b)(ii) [3] the mass of ice added to the water.
-- mark scheme --
(a) [2] M1: (thermal) energy to change state o.w.t.t.e. | A1: to melt (solid) per kg / unit mass NOT per °C
(b) [0] 
(b)(i) [2] C1: E = mc(Δ)T in any form OR (c =) E / m(Δ)T OR (c =) 39 000 / (0.45 × 20.5) | A1: (c =) 4 200 J / (kg °C)
(b)(ii) [3] B1: use of 39 000 | C1: E = ml in any form OR (m =) E / l OR 39 000 / 2.9 × 10^{5} | A1: (m =) 0.13 kg
```
changed: mass of water 0.35 kg -> 0.45 kg; initial temperature 24.5 °C -> 20.5 °C; thermal energy lost 35 000 J -> 39 000 J; specific latent heat of fusion 3.3 × 10^5 -> 2.9 × 10^5 J/kg; answers: c 4 200 J/(kg °C), ice mass 0.13 kg
notes: check: examiner said: Sheets 2-4 mark schemes include a '(b) [0]' header line, which is only a structural heading and does not affect marking. Sheet 1: the scheme; check: Checked: 39000/(0.45×20.5)=4228 ≈ 4200; 39000/2.9e5=0.134 ≈ 0.13. Fine; the c value is slightly off 4200 only by rounding.
![alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-3-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-3-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-3-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-3-ms1.png)
**Variant 4: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
(a) [2] Define the specific latent heat of fusion of a substance.
(b) [0] Small pieces of ice at 0 °C are added to 0.24 kg of water. The initial temperature of the water is 29.5 °C. The temperature of the water decreases to 0 °C. The water loses 30 000 J of thermal energy as it cools. All of the ice added to the water melts.

The specific latent heat of fusion of ice is 3.8 × 10^{5} J/kg.

Calculate:
(b)(i) [2] the specific heat capacity of water
(b)(ii) [3] the mass of ice added to the water.
-- mark scheme --
(a) [2] M1: (thermal) energy to change state o.w.t.t.e. | A1: to melt (solid) per kg / unit mass NOT per °C
(b) [0] 
(b)(i) [2] C1: E = mc(Δ)T in any form OR (c =) E / m(Δ)T OR (c =) 30 000 / (0.24 × 29.5) | A1: (c =) 4 200 J / (kg °C)
(b)(ii) [3] B1: use of 30 000 | C1: E = ml in any form OR (m =) E / l OR 30 000 / 3.8 × 10^{5} | A1: (m =) 0.079 kg
```
changed: mass of water 0.35 kg -> 0.24 kg; initial temperature 24.5 °C -> 29.5 °C; thermal energy lost 35 000 J -> 30 000 J; specific latent heat of fusion 3.3 × 10^5 -> 3.8 × 10^5 J/kg; answers: c 4 200 J/(kg °C), ice mass 0.079 kg
notes: check: examiner said: Sheets 2-4 mark schemes include a '(b) [0]' header line, which is only a structural heading and does not affect marking. Sheet 1: the scheme; check: Checked: 30000/(0.24×29.5)=4237 ≈ 4200; 30000/3.8e5=0.0789 ≈ 0.079. Fine.
![alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-4-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-4-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-4-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-205-numbers-4-ms1.png)
**Variant 5: FAILED: not needed (enough variants already)** (solver: concern, blind score 7/7)
**Rewritten**
```
(a) [2] Define the specific latent heat of fusion of a substance.
(b) [0] Small pieces of ice at 0 °C are added to 0.60 kg of water. The initial temperature of the water is 16.5 °C. The temperature of the water decreases to 0 °C. The water loses 42 000 J of thermal energy as it cools. All of the ice added to the water melts.

The specific latent heat of fusion of ice is 2.8 × 10^{5} J/kg.

Calculate:
(b)(i) [2] the specific heat capacity of water
(b)(ii) [3] the mass of ice added to the water.
-- mark scheme --
(a) [2] M1: (thermal) energy to change state o.w.t.t.e. | A1: to melt (solid) per kg / unit mass NOT per °C
(b) [0] 
(b)(i) [2] C1: E = mc(Δ)T in any form OR (c =) E / m(Δ)T OR (c =) 42 000 / (0.60 × 16.5) | A1: (c =) 4 200 J / (kg °C)
(b)(ii) [3] B1: use of 42 000 | C1: E = ml in any form OR (m =) E / l OR 42 000 / 2.8 × 10^{5} | A1: (m =) 0.15 kg
```
changed: mass of water 0.35 kg -> 0.60 kg; initial temperature 24.5 °C -> 16.5 °C; thermal energy lost 35 000 J -> 42 000 J; specific latent heat of fusion 3.3 × 10^5 -> 2.8 × 10^5 J/kg; answers: c 4 200 J/(kg °C), ice mass 0.15 kg
notes: check: the solver raised a concern: The value of 2.8 × 10^5 J/kg for the latent heat of fusion of ice is somewhat lower than the usual 3.3 × 10^5 J/kg, but it is given in the question and is accep; check: Checked: 42000/(0.60×16.5)=4242 ≈ 4200; 42000/2.8e5=0.15. Fine.

### numbers p4-258 (applicable: True, control right: True, 5 calls, $0.025)
**Original**
```
Two types of seismic waves are P-waves and S-waves.
(a) [2] State the types of wave that P-waves and S-waves can be modelled as.
(b) [3] The velocity of a P-wave in the Earth's solid crust is 7.2 km/s and its frequency is 4.5 Hz.

Calculate the wavelength of this P-wave.
-- mark scheme --
(a) [2] P-waves: longitudinal (B1) | S-waves: transverse (B1)
(b) [3] 1600 m OR 1.6 km (A3) | v = fλ OR (λ =) v/f (C1) | (λ =) [7.2 × 1000] / 4.5 OR (λ =) 1.6 × 10^N OR (λ =) 7.2 / 4.5 (C1)
```
**Variant 1: OK** (solver: agree, blind score 5/5)
**Rewritten**
```
Two types of seismic waves are P-waves and S-waves.
(a) [2] State the types of wave that P-waves and S-waves can be modelled as.
(b) [3] The velocity of a P-wave in the Earth's solid crust is 6.4 km/s and its frequency is 5.0 Hz.

Calculate the wavelength of this P-wave.
-- mark scheme --
(a) [2] P-waves: longitudinal (B1) | S-waves: transverse (B1)
(b) [3] v = fλ OR (λ =) v/f (C1) | (λ =) [6.4 × 1000] / 5.0 OR (λ =) 6.4 / 5.0 OR (λ =) 1.28 × 10^N (C1) | 1280 m OR 1.28 km (A1) (accept 1300 m or 1.3 km)
```
changed: P-wave velocity 7.2 km/s -> 6.4 km/s; frequency 4.5 Hz -> 5.0 Hz; answer 1600 m -> 1280 m
notes: check: examiner said: Sheet 1 (b): the mark scheme is internally inconsistent. It lists the answer as A3 (3 marks) but then lists two C1 method marks, so the tota; check: The numbers 6.4 km/s and 5.0 Hz give 1.28 km, which is a 3 s.f. answer that is not a round value. The mark scheme accepts 1300 m, so the ext
![alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-1-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-1-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-1-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 5/5)
**Rewritten**
```
Two types of seismic waves are P-waves and S-waves.
(a) [2] State the types of wave that P-waves and S-waves can be modelled as.
(b) [3] The velocity of a P-wave in the Earth's solid crust is 8.4 km/s and its frequency is 3.0 Hz.

Calculate the wavelength of this P-wave.
-- mark scheme --
(a) [2] P-waves: longitudinal (B1) | S-waves: transverse (B1)
(b) [3] v = fλ OR (λ =) v/f (C1) | (λ =) [8.4 × 1000] / 3.0 OR (λ =) 8.4 / 3.0 OR (λ =) 2.8 × 10^N (C1) | 2800 m OR 2.8 km (A1)
```
changed: P-wave velocity 7.2 km/s -> 8.4 km/s; frequency 4.5 Hz -> 3.0 Hz; answer 1600 m -> 2800 m
notes: check: examiner said: Sheet 1 (b): the mark scheme is internally inconsistent. It lists the answer as A3 (3 marks) but then lists two C1 method marks, so the tota
![alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-2-q1.png](alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-2-q1.png)
![alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-2-ms1.png](alternatives-structured-pilot3-images/physics-p4-p4-258-numbers-2-ms1.png)

### numbers p4-357 (applicable: True, control right: True, 5 calls, $0.035)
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
**Variant 1: OK** (solver: agree, blind score 6/6)
**Rewritten**
```
A vibrating source on a submarine produces a sound wave that travels through the sea. The wave produced is a longitudinal wave.
(a) [3] Explain what is meant by the term longitudinal wave.
(b) [0] The frequency of the sound wave is 500 Hz.
(b)(i) [1] The speed of sound in air is 330 m / s. State a typical value for the speed of sound in a liquid.
(b)(ii) [2] Using your value from (b)(i), calculate the wavelength of the sound wave in the sea.
-- mark scheme --
(a) [3] B1: Particles / molecules / water / medium vibrate | B1: Vibration is in the direction of travel of the wave | B1: Has compressions and rarefactions
(b) [0] 
(b)(i) [1] B1: Value in range from 900 m / s to 2000 m / s
(b)(ii) [2] C1: v = fλ in any form OR (λ =) v / f OR answer to (b)(i) / 500 | A1: correct evaluation with unit (m); e.g. 1500 / 500 = 3.0 m for a value of 1500 m / s
```
changed: frequency 800 Hz -> 500 Hz; ship -> submarine, ocean -> sea (wording only); example answer for (b)(ii) uses 1500 m/s giving 3.0 m
notes: check: examiner said: Sheet 1's (b)(ii) scheme does not state the unit as a separate mark point beyond 'with unit (m)'; the student's 1.875 m answer is accepted. 
**Variant 2: OK** (solver: agree, blind score 6/6)
**Rewritten**
```
A vibrating source on a research boat produces a sound wave that travels through a lake. The wave produced is a longitudinal wave.
(a) [3] Explain what is meant by the term longitudinal wave.
(b) [0] The frequency of the sound wave is 1200 Hz.
(b)(i) [1] The speed of sound in air is 330 m / s. State a typical value for the speed of sound in a liquid.
(b)(ii) [2] Using your value from (b)(i), calculate the wavelength of the sound wave in the lake.
-- mark scheme --
(a) [3] B1: Particles / molecules / water / medium vibrate | B1: Vibration is in the direction of travel of the wave | B1: Has compressions and rarefactions
(b) [0] 
(b)(i) [1] B1: Value in range from 900 m / s to 2000 m / s
(b)(ii) [2] C1: v = fλ in any form OR (λ =) v / f OR answer to (b)(i) / 1200 | A1: correct evaluation with unit (m); e.g. 1440 / 1200 = 1.2 m for a value of 1440 m / s
```
changed: frequency 800 Hz -> 1200 Hz; ship -> research boat, ocean -> lake (wording only); example answer for (b)(ii) uses 1440 m/s giving 1.2 m
notes: check: examiner said: Sheet 1's (b)(ii) scheme does not state the unit as a separate mark point beyond 'with unit (m)'; the student's 1.875 m answer is accepted. ; check: Lake water is fresh rather than ocean water, but the speed range of 900 to 2000 m/s still applies, so this makes no difference. Frequency 12

### numbers p4-446 (applicable: True, control right: True, 5 calls, $0.028)
**Original**
```
The voltage across the primary coil of a 100% efficient transformer is 220 V and the voltage across the secondary coil is 12 V.
(a) [3] The current in the secondary coil is 2.5 A.

Calculate the current in the primary coil.
(b) [2] Calculate the ratio of the number of turns on the primary coil to the number of turns on the secondary coil of the transformer.
-- mark scheme --
(a) [3] (Ip =) 0.14 A | Vp Ip = Vs Is OR (Ip =) Vs Is / Vp OR (Ip =) 12 × 2.5 / 220 | (Ip =) 12 × 2.5 / 220
(b) [2] (turns ratio =) 18 (: 1) | Np / Ns = Vp / Vs OR (Np / Ns =) Vp / Vs OR (turns ratio =) 220 / 12
```
**Variant 1: OK** (solver: agree, blind score 5/5)
**Rewritten**
```
The voltage across the primary coil of a 100% efficient transformer is 240 V and the voltage across the secondary coil is 8.0 V.
(a) [3] The current in the secondary coil is 3.0 A.

Calculate the current in the primary coil.
(b) [2] Calculate the ratio of the number of turns on the primary coil to the number of turns on the secondary coil of the transformer.
-- mark scheme --
(a) [3] C1: V_{p} I_{p} = V_{s} I_{s} (for a 100% efficient transformer) | C1: I_{p} = V_{s} I_{s} / V_{p} OR 8.0 × 3.0 / 240 | A1: I_{p} = 0.10 A
(b) [2] C1: N_{p} / N_{s} = V_{p} / V_{s} OR 240 / 8.0 | A1: 30 (: 1)
```
changed: primary voltage 220 V -> 240 V; secondary voltage 12 V -> 8.0 V; secondary current 2.5 A -> 3.0 A; answers: I_p 0.14 A -> 0.10 A; turns ratio 18 -> 30
notes: check: examiner said: Sheet 1's mark scheme is badly formatted and unclear: it does not show which marks are method and which are accuracy. It also repeats the sa
**Variant 2: OK** (solver: agree, blind score 5/5)
**Rewritten**
```
The voltage across the primary coil of a 100% efficient transformer is 230 V and the voltage across the secondary coil is 15 V.
(a) [3] The current in the secondary coil is 4.6 A.

Calculate the current in the primary coil.
(b) [2] Calculate the ratio of the number of turns on the primary coil to the number of turns on the secondary coil of the transformer.
-- mark scheme --
(a) [3] C1: V_{p} I_{p} = V_{s} I_{s} (for a 100% efficient transformer) | C1: I_{p} = V_{s} I_{s} / V_{p} OR 15 × 4.6 / 230 | A1: I_{p} = 0.30 A
(b) [2] C1: N_{p} / N_{s} = V_{p} / V_{s} OR 230 / 15 | A1: 15.3 (: 1) OR 15 (: 1) OR 46 : 3
```
changed: primary voltage 220 V -> 230 V; secondary voltage 12 V -> 15 V; secondary current 2.5 A -> 4.6 A; answers: I_p 0.14 A -> 0.30 A; turns ratio 18 -> 15.3
notes: check: examiner said: Sheet 1's mark scheme is badly formatted and unclear: it does not show which marks are method and which are accuracy. It also repeats the sa; check: Part (b) gives a non-integer ratio (230/15 = 46/3 ≈ 15.3), so students must round or give a fraction, which is slightly less clean than the 

### numbers p4-521 (applicable: True, control right: True, 7 calls, $0.099)
**Original**
```
(a) [0] A detector of radioactivity is placed in a laboratory where there are no radioactive samples. A student notices that the detector shows a count rate that varies between 20 counts/min and 24 counts/min.
(a)(i) [1] Suggest a source of these readings.
(a)(ii) [1] Explain why these readings are not constant.
(b) [3] A nucleus of uranium (U) contains 92 protons and 146 neutrons. It decays by emitting an α-particle to become a nucleus of thorium (Th).

Complete the nuclide equation for this radioactive decay.

.....U → .....Th + .....α (each symbol has blanks for the proton number and nucleon number)
(c) [2] An isotope of radon has a half-life of 3.8 days. It decays by emitting α-radiation.

Calculate the time taken for 16 mg of this isotope to decay to 2 mg of this isotope.

time = ............ days
-- mark scheme --
(a)(i) [1] background radiation OR any reasonable specific source of background radiation e.g. cosmic rays, the sun, space, building materials, earth, rocks, radon gas, student etc.
(a)(ii) [1] (radioactive decay is a) random (process)
(b) [3] U: proton no 92 and nucleon number 238 | Th: proton number 90 and nucleon number 234 | α: proton number 2 and nucleon number 4
(c) [2] three half lives or evidence of multiplying half-life by 3 | 11
```
**Variant 1: FAILED: the parts must be exactly (a), (a)(i), (a)(ii), (b), (c) in that order, not (a)(i), (a)(ii), (b), (c)** (solver: n/a)
**Rewritten**
```
(a)(i) [1] A detector of radioactivity is placed in a laboratory where there are no radioactive samples. A student notices that the detector shows a count rate that varies between 30 counts/min and 36 counts/min. Suggest a source of these readings.
(a)(ii) [1] Explain why these readings are not constant.
(b) [3] A nucleus of plutonium (Pu) contains 94 protons and 146 neutrons. It decays by emitting an α-particle to become a nucleus of uranium (U). Complete the nuclide equation for this radioactive decay: .....Pu → .....U + .....α (write the proton number and nucleon number for each symbol).
(c) [2] An isotope of radon has a half-life of 5.0 days. It decays by emitting α-radiation. Calculate the time taken for 24 mg of this isotope to decay to 3 mg of this isotope.
-- mark scheme --
(a)(i) [1] background radiation OR any reasonable specific source of background radiation e.g. cosmic rays, the sun, space, building materials, earth, rocks, radon gas etc.
(a)(ii) [1] (radioactive decay is a) random (process)
(b) [3] Pu: proton number 94 and nucleon number 240 | U: proton number 92 and nucleon number 236 | α: proton number 2 and nucleon number 4
(c) [2] three half-lives (24 to 12 to 6 to 3) or evidence of multiplying half-life by 3 | 15 (days)
```
changed: background count rate 20-24 -> 30-36 counts/min; nuclide U-238 (92 protons, 146 neutrons) -> Pu-240 (94 protons, 146 neutrons) decaying to U-236; half-life 3.8 days -> 5.0 days; mass 16 mg to 2 mg -> 24 mg to 3 mg (answer 11.4 -> 15 days)
**Variant 2: FAILED: the parts must be exactly (a), (a)(i), (a)(ii), (b), (c) in that order, not (a)(i), (a)(ii), (b), (c)** (solver: n/a)
**Rewritten**
```
(a)(i) [1] A detector of radioactivity is placed in a laboratory where there are no radioactive samples. A student notices that the detector shows a count rate that varies between 14 counts/min and 19 counts/min. Suggest a source of these readings.
(a)(ii) [1] Explain why these readings are not constant.
(b) [3] A nucleus of thorium (Th) contains 90 protons and 142 neutrons. It decays by emitting an α-particle to become a nucleus of radium (Ra). Complete the nuclide equation for this radioactive decay: .....Th → .....Ra + .....α (write the proton number and nucleon number for each symbol).
(c) [2] An isotope of radon has a half-life of 2.5 days. It decays by emitting α-radiation. Calculate the time taken for 20 mg of this isotope to decay to 5 mg of this isotope.
-- mark scheme --
(a)(i) [1] background radiation OR any reasonable specific source of background radiation e.g. cosmic rays, the sun, space, building materials, earth, rocks, radon gas etc.
(a)(ii) [1] (radioactive decay is a) random (process)
(b) [3] Th: proton number 90 and nucleon number 232 | Ra: proton number 88 and nucleon number 228 | α: proton number 2 and nucleon number 4
(c) [2] two half-lives (20 to 10 to 5) or evidence of multiplying half-life by 2 | 5.0 (days)
```
changed: background count rate 20-24 -> 14-19 counts/min; nuclide U-238 (92 protons, 146 neutrons) -> Th-232 (90 protons, 142 neutrons) decaying to Ra-228; half-life 3.8 days -> 2.5 days; mass 16 mg to 2 mg -> 20 mg to 5 mg (answer 11.4 -> 5.0 days)
**Variant 3: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
(a) [0] A detector of radioactivity is placed in a laboratory where there are no radioactive samples. A student notices that the detector shows a count rate that varies between 28 counts/min and 33 counts/min.
(a)(i) [1] Suggest a source of these readings.
(a)(ii) [1] Explain why these readings are not constant.
(b) [3] A nucleus of plutonium (Pu) contains 94 protons and 145 neutrons. It decays by emitting an α-particle to become a nucleus of uranium (U).

Complete the nuclide equation for this radioactive decay.

.....Pu → .....U + .....α

(Write the proton number and the nucleon number for each symbol.)
(c) [2] An isotope of radon has a half-life of 4.2 days. It decays by emitting α-radiation.

Calculate the time taken for 40 mg of this isotope to decay to 5 mg of this isotope.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 background radiation OR any reasonable specific source of background radiation e.g. cosmic rays, the sun, space, building materials, earth, rocks, radon gas, student etc.
(a)(ii) [1] B1 (radioactive decay is a) random (process)
(b) [3] B1 Pu: proton number 94 and nucleon number 239 | B1 U: proton number 92 and nucleon number 235 | B1 α: proton number 2 and nucleon number 4
(c) [2] C1 three half-lives OR evidence of multiplying half-life by 3 | A1 12.6 (days) (accept 13)
```
changed: count rate range 20-24 -> 28-33 counts/min; parent nucleus uranium (92 p, 146 n) -> plutonium (94 p, 145 n); daughter thorium -> uranium (nucleon number 235); half-life 3.8 days -> 4.2 days; initial mass 16 mg -> 40 mg; final mass 2 mg -> 5 mg; answer 11.4 days -> 12.6 days
notes: check: examiner said: Sheet 1 (c): the mark scheme's '11' is not exactly 3 × 3.8 = 11.4 days, but the student's 11.4 (≈11) is accepted. Sheets 2-4 are consistent.; check: Checked: Pu 94+145=239, decays to U-235 with 92 protons; 40→5 mg is 3 half-lives, 3×4.2=12.6 days. The mark scheme has a stray '(a) [0]' lin
**Variant 4: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
(a) [0] A detector of radioactivity is placed in a laboratory where there are no radioactive samples. A student notices that the detector shows a count rate that varies between 14 counts/min and 18 counts/min.
(a)(i) [1] Suggest a source of these readings.
(a)(ii) [1] Explain why these readings are not constant.
(b) [3] A nucleus of radium (Ra) contains 88 protons and 138 neutrons. It decays by emitting an α-particle to become a nucleus of radon (Rn).

Complete the nuclide equation for this radioactive decay.

.....Ra → .....Rn + .....α

(Write the proton number and the nucleon number for each symbol.)
(c) [2] An isotope of polonium has a half-life of 3.3 days. It decays by emitting α-radiation.

Calculate the time taken for 24 mg of this isotope to decay to 3 mg of this isotope.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 background radiation OR any reasonable specific source of background radiation e.g. cosmic rays, the sun, space, building materials, earth, rocks, radon gas, student etc.
(a)(ii) [1] B1 (radioactive decay is a) random (process)
(b) [3] B1 Ra: proton number 88 and nucleon number 226 | B1 Rn: proton number 86 and nucleon number 222 | B1 α: proton number 2 and nucleon number 4
(c) [2] C1 three half-lives OR evidence of multiplying half-life by 3 | A1 9.9 (days) (accept 10)
```
changed: count rate range 20-24 -> 14-18 counts/min; parent nucleus uranium (92 p, 146 n) -> radium (88 p, 138 n); daughter thorium -> radon (nucleon number 222); half-life 3.8 days -> 3.3 days; isotope in (c) radon -> polonium; initial mass 16 mg -> 24 mg; final mass 2 mg -> 3 mg; answer 11.4 days -> 9.9 days
notes: check: examiner said: Sheet 1 (c): the mark scheme's '11' is not exactly 3 × 3.8 = 11.4 days, but the student's 11.4 (≈11) is accepted. Sheets 2-4 are consistent.; check: Checked: Ra 88+138=226, decays to Rn-222 with 86 protons; 24→3 mg is 3 half-lives, 3×3.3=9.9 days. The isotope changes to polonium in (c), w
**Variant 5: FAILED: not needed (enough variants already)** (solver: concern, blind score 7/7)
**Rewritten**
```
(a) [0] A detector of radioactivity is placed in a laboratory where there are no radioactive samples. A student notices that the detector shows a count rate that varies between 35 counts/min and 41 counts/min.
(a)(i) [1] Suggest a source of these readings.
(a)(ii) [1] Explain why these readings are not constant.
(b) [3] A nucleus of thorium (Th) contains 90 protons and 142 neutrons. It decays by emitting an α-particle to become a nucleus of radium (Ra).

Complete the nuclide equation for this radioactive decay.

.....Th → .....Ra + .....α

(Write the proton number and the nucleon number for each symbol.)
(c) [2] An isotope of radon has a half-life of 5.5 days. It decays by emitting α-radiation.

Calculate the time taken for 48 mg of this isotope to decay to 6 mg of this isotope.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 background radiation OR any reasonable specific source of background radiation e.g. cosmic rays, the sun, space, building materials, earth, rocks, radon gas, student etc.
(a)(ii) [1] B1 (radioactive decay is a) random (process)
(b) [3] B1 Th: proton number 90 and nucleon number 232 | B1 Ra: proton number 88 and nucleon number 228 | B1 α: proton number 2 and nucleon number 4
(c) [2] C1 three half-lives OR evidence of multiplying half-life by 3 | A1 16.5 (days) (accept 17)
```
changed: count rate range 20-24 -> 35-41 counts/min; parent nucleus uranium (92 p, 146 n) -> thorium (90 p, 142 n); daughter thorium -> radium (nucleon number 228); half-life 3.8 days -> 5.5 days; initial mass 16 mg -> 48 mg; final mass 2 mg -> 6 mg; answer 11.4 days -> 16.5 days
notes: check: the solver raised a concern: The question says the thorium nucleus decays to radium, and the data are consistent (Th-232 → Ra-228 is a real decay), so there is no problem, although the ques; check: Checked: Th 90+142=232, decays to Ra-228 with 88 protons; 48→6 mg is 3 half-lives, 3×5.5=16.5 days. The mark scheme has a stray '(a) [0]' li

### numbers p4-558 (applicable: True, control right: True, 5 calls, $0.068)
**Original**
```
(a)(i) [1] State the name of one planet that has an orbit further away from the Sun than Venus.
(a)(ii) [1] State the name of one planet that has an orbit closer to the Sun than Venus.
(b) [3] Venus has an average radius of orbit of 1.1 × 10^11 m and an orbital period of 220 Earth days. Calculate the average orbital speed of Venus. Give your answer in m/s.
(c) [1] State the relationship between the orbital speeds of the planets and their distances from the Sun.
(d) [3] Comets are balls of ice and dust. Some comets orbit the Sun.

State how the speed of a comet changes as it orbits the Sun.
Explain your answer using ideas about the conservation of energy.

You may include a labelled diagram in your answer.
-- mark scheme --
(a)(i) [1] Earth / Mars / Jupiter / Saturn / Uranus / Neptune
(a)(ii) [1] Mercury
(b) [3] 3.6 × 10^4 (m/s) (A3) | (T =) 220 × 24 × 60 × 60 OR (T =) 1.9 × 10^7 (s) (C1) | (v =) 2πr/T OR (v =) 2π × 1.1 × 10^11 / (220 × 24 × 60 × 60) (C1)
(c) [1] The further away from the Sun the slower the orbital speed / ORA
(d) [3] 1 any one from: comet has an elliptical orbit; speed of comet is faster when it closer to the Sun; speed of comet is slower when it is further away from the Sun (B1) | 2 any one from: (conservation of energy requires that) transfers between kinetic and gravitational stores (as comet changes speed); total energy remains constant; energy cannot be created or destroyed (B1) | 3 as radius of orbit decreases, gravitational energy decreases and kinetic energy increases ORA (B1)
```
**Variant 1: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
(a)(i) [1] State the name of one planet that has an orbit further away from the Sun than Earth.
(a)(ii) [1] State the name of one planet that has an orbit closer to the Sun than Earth.
(b) [3] Earth has an average radius of orbit of 1.5 × 10^{11} m and an orbital period of 365 days. Calculate the average orbital speed of Earth. Give your answer in m/s.
(c) [1] State the relationship between the orbital speeds of the planets and their distances from the Sun.
(d) [3] Comets are balls of ice and dust. Some comets orbit the Sun.

State how the speed of a comet changes as it orbits the Sun.
Explain your answer using ideas about the conservation of energy.

You may include a labelled diagram in your answer.
-- mark scheme --
(a)(i) [1] Mars / Jupiter / Saturn / Uranus / Neptune (B1)
(a)(ii) [1] Mercury / Venus (B1)
(b) [3] (T =) 365 × 24 × 60 × 60 OR (T =) 3.2 × 10^{7} (s) (C1) | (v =) 2πr/T OR (v =) 2π × 1.5 × 10^{11} / (365 × 24 × 60 × 60) (C1) | 3.0 × 10^{4} (m/s) (A1) (accept 2.99 × 10^{4})
(c) [1] The further away from the Sun the slower the orbital speed / ORA (B1)
(d) [3] 1 any one from: comet has an elliptical orbit; speed of comet is faster when it is closer to the Sun; speed of comet is slower when it is further away from the Sun (B1) | 2 any one from: (conservation of energy requires that) transfers between kinetic and gravitational stores (as comet changes speed); total energy remains constant; energy cannot be created or destroyed (B1) | 3 as radius of orbit decreases, gravitational energy decreases and kinetic energy increases ORA (B1)
```
changed: planet Venus -> Earth; radius of orbit 1.1 × 10^{11} m -> 1.5 × 10^{11} m; orbital period 220 days -> 365 days; answer to (b) 3.6 × 10^{4} m/s -> 3.0 × 10^{4} m/s; (a)(i) and (a)(ii) answers adjusted for Earth
notes: check: examiner said: Sheet 1 (b): mark scheme is oddly written, with 3.6 × 10^4 given as A3 and the method marks listed as C1, so it cannot be applied literally ; check: Part (a)(ii) now has two acceptable answers (Mercury or Venus) instead of one, which is marginally more lenient. Check of (b): 2π×1.5×10^11/
**Variant 2: OK** (solver: concern, blind score 9/9)
**Rewritten**
```
(a)(i) [1] State the name of one planet that has an orbit further away from the Sun than Mars.
(a)(ii) [1] State the name of one planet that has an orbit closer to the Sun than Mars.
(b) [3] Mars has an average radius of orbit of 2.3 × 10^{11} m and an orbital period of 690 Earth days. Calculate the average orbital speed of Mars. Give your answer in m/s.
(c) [1] State the relationship between the orbital speeds of the planets and their distances from the Sun.
(d) [3] Comets are balls of ice and dust. Some comets orbit the Sun.

State how the speed of a comet changes as it orbits the Sun.
Explain your answer using ideas about the conservation of energy.

You may include a labelled diagram in your answer.
-- mark scheme --
(a)(i) [1] Jupiter / Saturn / Uranus / Neptune (B1)
(a)(ii) [1] Mercury / Venus / Earth (B1)
(b) [3] (T =) 690 × 24 × 60 × 60 OR (T =) 6.0 × 10^{7} (s) (C1) | (v =) 2πr/T OR (v =) 2π × 2.3 × 10^{11} / (690 × 24 × 60 × 60) (C1) | 2.4 × 10^{4} (m/s) (A1)
(c) [1] The further away from the Sun the slower the orbital speed / ORA (B1)
(d) [3] 1 any one from: comet has an elliptical orbit; speed of comet is faster when it is closer to the Sun; speed of comet is slower when it is further away from the Sun (B1) | 2 any one from: (conservation of energy requires that) transfers between kinetic and gravitational stores (as comet changes speed); total energy remains constant; energy cannot be created or destroyed (B1) | 3 as radius of orbit decreases, gravitational energy decreases and kinetic energy increases ORA (B1)
```
changed: planet Venus -> Mars; radius of orbit 1.1 × 10^{11} m -> 2.3 × 10^{11} m; orbital period 220 days -> 690 days; answer to (b) 3.6 × 10^{4} m/s -> 2.4 × 10^{4} m/s; (a)(i) and (a)(ii) answers adjusted for Mars
notes: check: the solver raised a concern: In part (b), an orbital radius of 2.3 × 10^11 m is consistent with Mars (about 2.28 × 10^11 m), so there is no real problem; the question is fine, though part (; check: Part (a)(ii) accepts three planets rather than one, which is slightly more lenient. Check of (b): 2π×2.3×10^11/(690×86400) = 2.42×10^4 m/s, 

### numbers p4-609 (applicable: True, control right: True, 5 calls, $0.057)
**Original**
```
A train travels with a constant velocity of 56 m/s on a horizontal track. The mass of the train is 440 000 kg.
(a) [1] State the difference between the velocity of the train and its speed.
(b) [2] Calculate the kinetic energy stored in the moving train.
(c)(i) [2] The train has a uniform deceleration of 1.2 m/s^2.

Calculate the constant braking force which brings the train to rest.
(c)(ii) [3] Calculate the distance travelled by the train as it comes to rest.
-- mark scheme --
(a) [1] the velocity is the speed in a particular direction OR velocity has a direction OR velocity is 56 m/s in a certain direction velocity is a vector OR speed is a scalar
(b) [3] 6.9 x 10^8 J OR 690 000 000 J OR 690 MJ (A2) | (KE =) 1/2 mv^2 OR 0.5 x 440 000 x (56)^2 (C1)
(c)(i) [3] 5.3 x 10^5 N OR 530 000 N (A2) | (F =) ma OR 440 000 x 1.2 (C1)
(c)(ii) [3] 1300 m OR 1.3 km (A3) | (d =) W/F OR (delta)t = delta v / a OR 56 / 1.2 OR (delta) t = change of momentum / force (C1) | (distance =) 6.9 x 10^8 / 530 000 OR (distance =) average velocity x time taken OR 1.3 x 10^N (C1)
```
**Variant 1: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
A train travels with a constant velocity of 48 m/s on a horizontal track. The mass of the train is 360 000 kg.
(a) [1] State the difference between the velocity of the train and its speed.
(b) [2] Calculate the kinetic energy stored in the moving train.
(c)(i) [2] The train has a uniform deceleration of 0.80 m/s^{2}.

Calculate the constant braking force which brings the train to rest.
(c)(ii) [3] Calculate the distance travelled by the train as it comes to rest.
-- mark scheme --
(a) [1] B1: velocity is the speed in a particular direction OR velocity has a direction OR velocity is 48 m/s in a certain direction OR velocity is a vector and speed is a scalar
(b) [2] C1: (KE =) 1/2 mv^2 OR 0.5 x 360 000 x (48)^2 | A1: 4.1 x 10^8 J OR 410 000 000 J OR 410 MJ (accept 4.15 x 10^8 J)
(c)(i) [2] C1: (F =) ma OR 360 000 x 0.80 | A1: 2.9 x 10^5 N OR 290 000 N (accept 2.88 x 10^5 N)
(c)(ii) [3] C1: (d =) W/F OR time t = change in v / a OR 48 / 0.80 (= 60 s) | C1: (distance =) 4.1 x 10^8 / 2.9 x 10^5 OR (distance =) average velocity x time taken OR 24 x 60 | A1: 1400 m OR 1.4 km (1440 m accepted)
```
changed: velocity 56 m/s -> 48 m/s; mass 440 000 kg -> 360 000 kg; deceleration 1.2 m/s^2 -> 0.80 m/s^2
notes: check: examiner said: Sheet 1: the mark scheme totals do not match the question. (b) is marked [3] but the question says [2], and (c)(i) is marked [3] but the que
**Variant 2: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
A train travels with a constant velocity of 64 m/s on a horizontal track. The mass of the train is 520 000 kg.
(a) [1] State the difference between the velocity of the train and its speed.
(b) [2] Calculate the kinetic energy stored in the moving train.
(c)(i) [2] The train has a uniform deceleration of 1.4 m/s^{2}.

Calculate the constant braking force which brings the train to rest.
(c)(ii) [3] Calculate the distance travelled by the train as it comes to rest.
-- mark scheme --
(a) [1] B1: velocity is the speed in a particular direction OR velocity has a direction OR velocity is 64 m/s in a certain direction OR velocity is a vector and speed is a scalar
(b) [2] C1: (KE =) 1/2 mv^2 OR 0.5 x 520 000 x (64)^2 | A1: 1.1 x 10^9 J OR 1 100 000 000 J OR 1100 MJ (accept 1.06 x 10^9 J)
(c)(i) [2] C1: (F =) ma OR 520 000 x 1.4 | A1: 7.3 x 10^5 N OR 730 000 N (accept 7.28 x 10^5 N)
(c)(ii) [3] C1: (d =) W/F OR time t = change in v / a OR 64 / 1.4 (= 46 s) | C1: (distance =) 1.1 x 10^9 / 7.3 x 10^5 OR (distance =) average velocity x time taken OR 32 x 46 | A1: 1500 m OR 1.5 km (1463 m accepted)
```
changed: velocity 56 m/s -> 64 m/s; mass 440 000 kg -> 520 000 kg; deceleration 1.2 m/s^2 -> 1.4 m/s^2
notes: check: examiner said: Sheet 1: the mark scheme totals do not match the question. (b) is marked [3] but the question says [2], and (c)(i) is marked [3] but the que

### context p4-91 (applicable: False, control right: None, 2 calls, $0.035)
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
Not applicable: The question tests recall of specific energy resources that use water, so the setting is the point and changing it would change the science being tested.
**Variant 1: FAILED: part (a) is worth 3 marks but has 6 mark points: give one mark point per mark; part (c) is worth 2 marks but has 4 mark points: give one mark point per mark** (solver: n/a, Remote island community choosing a power station)
**Rewritten**
```
A remote island community is planning a new power station. It wants to use the sea and the water supplies on the island to generate electrical power.
(a) [3] Describe one method by which the island community could generate electrical power using energy stored in water.
(b) [2] For the method you chose in (a), state one advantage and one disadvantage of generating electricity this way.
(c) [2] State two methods of generating electrical power for which the main source of energy is not the Sun.
-- mark scheme --
(a) [3] Any three from: | description of how the (energy from) water is released, e.g. water falls from a high reservoir OR waves / tides move OR water heated to steam | mention of transfers between energy stores, e.g. gravitational potential (energy) to kinetic (energy) to electrical (energy) | (moving) water turns a turbine | turbine turns / drives a generator | name of a method that matches the description, e.g. hydroelectric / wave / tidal
(b) [2] B1 a correct advantage of generating electricity from energy stored in water, e.g. renewable / no fuel needed / no greenhouse gases produced / no pollution from burning fuel | B1 a correct disadvantage of generating electricity from energy stored in water, e.g. expensive to build / damages habitats / depends on the weather or rainfall / needs a suitable site
(c) [2] Any two from: | geothermal (energy / power) | tidal (energy / power) | nuclear (energy / power)
```
changed: Setting: general statement about water changed to a remote island community planning a power station; Part (a) and (b) wording changed to refer to the island community; Marks and mark scheme science unchanged
**Variant 2: FAILED: part (a) is worth 3 marks but has 6 mark points: give one mark point per mark; part (c) is worth 2 marks but has 4 mark points: give one mark point per mark** (solver: n/a, Mountain village in a river valley choosing a water-based power supply)
**Rewritten**
```
A mountain village in a river valley needs its own electricity supply. Engineers are comparing ways of generating electrical power that use water.
(a) [3] Describe one way in which the village could use energy stored in water to generate electrical power.
(b) [2] For the method you described in (a), give one advantage and one disadvantage of using it to supply the village.
(c) [2] State two methods of generating electrical power for which the main source of energy is not the Sun.
-- mark scheme --
(a) [3] Any three from: | description of how the (energy from) water is released, e.g. water stored behind a dam flows downhill OR tides / waves move | mention of transfers between energy stores, e.g. gravitational potential (energy) to kinetic (energy) to electrical (energy) | (moving) water turns a turbine | turbine turns / drives a generator | name of a method that matches the description, e.g. hydroelectric / tidal / wave
(b) [2] B1 a correct advantage of generating electricity from energy stored in water, e.g. renewable / no fuel costs / no greenhouse gases produced / can respond quickly to demand | B1 a correct disadvantage of generating electricity from energy stored in water, e.g. high building cost / floods land and damages habitats / output depends on water supply / needs a suitable site
(c) [2] Any two from: | geothermal (energy / power) | tidal (energy / power) | nuclear (energy / power)
```
changed: Setting: general statement about water changed to a mountain village needing electricity; Part (a) and (b) wording changed to refer to the village; Marks and mark scheme science unchanged

### context p4-295 (applicable: False, control right: None, 1 calls, $0.002)
**Original**
```
(a)(i) [1] Describe what is observed during total internal reflection.
(a)(ii) [2] State two conditions required for light to be totally internally reflected.
(b) [3] Describe and explain the action of optical fibres in communication technology. You may draw a diagram in your answer.
-- mark scheme --
(a)(i) [1] wave / light / energy / ray is completely / entirely reflected (at the boundary between two mediums) or no refraction or no wave / light / energy / ray passes into second medium / across boundary or only reflection occurs
(a)(ii) [2] light (must pass) from medium where it travels slower or to medium where it is faster or from medium with larger refractive index or to medium with smaller refractive index | angle of incidence (must be) greater than the critical angle / sin-1(1 ÷ n)
(b) [3] light / infrared travels in fibre | total internal reflection at inner surface or within (graded-index) fibre | light carries information / signal / data / message or signal / light encoded
```
Not applicable: The question tests recall of total internal reflection and the named device (optical fibres in communication), so the setting is the point of the question and cannot be substantially changed without b

### context p4-555 (applicable: False, control right: None, 1 calls, $0.002)
**Original**
```
(a) [1] Name the galaxy that contains the Sun.
(b) [1] Light observed from distant galaxies is redshifted.

State the theory of the Universe that this observation supports.
(c) [0] Cosmic microwave background radiation (CMBR) is observed at all points in space.
(c)(i) [1] State when this radiation was produced.
(c)(ii) [2] Explain why this radiation is now in the microwave region of the electromagnetic spectrum.
-- mark scheme --
(a) [1] Milky Way
(b) [1] Big Bang (Theory)
(c)(i) [1] shortly after the Universe was formed
(c)(ii) [2] Universe has expanded | (radiation) has been redshifted (to the microwave region of the electromagnetic spectrum)
```
Not applicable: The question tests specific named cosmology facts (the Milky Way, the Big Bang theory, the origin of the CMBR), so the setting is the point of the question and cannot be changed without breaking the s

### context p4-128 (applicable: True, control right: True, 9 calls, $0.079)
**Original**
```
A footballer kicks a ball vertically upwards. Initially, the ball is stationary.
(a) [0] His boot is in contact with the ball for 0.050 s. The average resultant force on the ball during this time is 180 N. The ball leaves his foot at 20 m/s.

Calculate
(a)(i) [2] the impulse of the force acting on the ball,
(a)(ii) [2] the mass of the ball,
(a)(iii) [3] the height to which the ball rises. Ignore air resistance.
(b) [1] While the boot is in contact with the ball, the ball is no longer spherical.

State the word used to describe the energy stored in the ball.
-- mark scheme --
(a)(i) [2] C1: Ft OR 180 × 0.050 | A1: 9.0 Ns OR 9.0 kg m/s
(a)(ii) [2] C1: Ft = m(v – u) OR Ft = mv – mu OR Ft = mv OR (m =) Ft/v OR 9.0/20 | A1: 0.45 kg
(a)(iii) [3] C1: mgh = ½ mv^2 OR (h =) v^2/2g | C1: (h =) 20^2/(2 × 10) | A1: 20 m | OR | (C1): t = v/g = 2 | (C1): h = average speed × time | (A1): 20 m
(b) [1] B1: Elastic (energy) OR strain (energy)
```
**Variant 1: FAILED: the wording is too close to the original: change the setting more** (solver: n/a, Volleyball serve)
**Rewritten**
```
A volleyball player serves a ball by hitting it vertically upwards. Initially, the ball is stationary.
(a) [0] Her hand is in contact with the ball for 0.050 s. The average resultant force on the ball during this time is 180 N. The ball leaves her hand at 20 m/s.

Calculate
(a)(i) [2] the impulse of the force acting on the ball,
(a)(ii) [2] the mass of the ball,
(a)(iii) [3] the height to which the ball rises. Ignore air resistance. The gravitational field strength is 10 N/kg.
(b) [1] While the hand is in contact with the ball, the ball is squashed and is no longer spherical.

State the word used to describe the energy stored in the ball.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: Ft OR 180 × 0.050 | A1: 9.0 Ns OR 9.0 kg m/s
(a)(ii) [2] C1: Ft = m(v – u) OR Ft = mv – mu OR Ft = mv OR (m =) Ft/v OR 9.0/20 | A1: 0.45 kg
(a)(iii) [3] C1: mgh = ½ mv^2 OR (h =) v^2/2g | C1: (h =) 20^2/(2 × 10) | A1: 20 m OR alternative: (C1) t = v/g = 2 s, (C1) h = average speed × time, (A1) 20 m
(b) [1] B1: Elastic (energy) OR strain (energy)
```
changed: footballer kicking a ball -> volleyball player serving; boot -> hand; numerical values unchanged; added g = 10 N/kg to (a)(iii)
**Variant 2: OK** (solver: concern, blind score 8/8, Tennis racket hitting a ball)
**Rewritten**
```
A tennis coach hits a ball vertically upwards with a racket during a practice drill. Initially, the ball is stationary.
(a) [0] The strings of the racket are in contact with the ball for 0.050 s. The average resultant force on the ball during this time is 180 N. The ball leaves the racket at 20 m/s.

Calculate
(a)(i) [2] the impulse of the force acting on the ball,
(a)(ii) [2] the mass of the ball,
(a)(iii) [3] the maximum height above the racket to which the ball rises. Ignore air resistance. The gravitational field strength is 10 N/kg.
(b) [1] While the strings are in contact with the ball, the ball is squashed and is no longer spherical.

State the word used to describe the energy stored in the ball.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: Ft OR 180 × 0.050 | A1: 9.0 Ns OR 9.0 kg m/s
(a)(ii) [2] C1: Ft = m(v – u) OR Ft = mv – mu OR Ft = mv OR (m =) Ft/v OR 9.0/20 | A1: 0.45 kg
(a)(iii) [3] C1: mgh = ½ mv^2 OR (h =) v^2/2g | C1: (h =) 20^2/(2 × 10) | A1: 20 m OR alternative: (C1) t = v/g = 2 s, (C1) h = average speed × time, (A1) 20 m
(b) [1] B1: Elastic (energy) OR strain (energy)
```
changed: footballer kicking a ball -> tennis coach using a racket; boot -> racket strings; numerical values unchanged; added g = 10 N/kg to (a)(iii)
notes: check: the solver raised a concern: The mass of 0.45 kg is unrealistic for a tennis ball (real mass is about 0.057 kg), and the resultant force of 180 N is unusually large for 0.050 s contact. The; check: Numbers, command words and steps are unchanged. The variant adds g = 10 N/kg, which the original left implicit, so it is slightly more expli
**Variant 3: OK** (solver: concern, blind score 8/8, Volleyball launching machine)
**Rewritten**
```
A volleyball machine in a sports hall launches a ball vertically upwards. Initially, the ball is stationary.
(a) [0] A plunger is in contact with the ball for 0.050 s. The average resultant force on the ball during this time is 180 N. The ball leaves the plunger at 20 m/s.

Calculate
(a)(i) [2] the impulse of the force acting on the ball.
(a)(ii) [2] the mass of the ball.
(a)(iii) [3] the height to which the ball rises above the plunger. Ignore air resistance. The gravitational field strength is 10 N/kg.
(b) [1] While the plunger is in contact with the ball, the ball is squashed and is no longer spherical.

State the word used to describe the energy stored in the ball.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: Ft OR 180 × 0.050 | A1: 9.0 N s OR 9.0 kg m/s
(a)(ii) [2] C1: Ft = m(v – u) OR Ft = mv – mu OR Ft = mv OR (m =) Ft/v OR 9.0/20 | A1: 0.45 kg
(a)(iii) [3] C1: mgh = ½ mv^{2} OR (h =) v^{2}/2g | C1: (h =) 20^{2}/(2 × 10) | A1: 20 m OR alternative: (C1) t = v/g = 2 s, (C1) h = average speed × time, (A1) 20 m
(b) [1] B1: Elastic (energy) OR strain (energy)
```
changed: footballer kicking ball -> volleyball machine plunger; boot -> plunger; numerical values unchanged; gravitational field strength 10 N/kg stated
notes: check: the solver raised a concern: The ball mass of 0.45 kg is realistic for a volleyball (about 0.27 kg), but the data are self-consistent and the question is answerable. However, the resultant ; check: Only the context changes (volleyball machine). Numbers, command words and mark scheme are unchanged. g = 10 N/kg is now given, which the ori
**Variant 4: FAILED: not needed (enough variants already)** (solver: concern, blind score 8/8, Tennis ball spring launcher)
**Rewritten**
```
A tennis coach uses a spring-driven launcher to fire a ball straight up into the air. Initially, the ball is at rest in the launcher.
(a) [0] The launcher arm pushes on the ball for 0.050 s. The average resultant force on the ball during this time is 180 N. The ball leaves the arm at 20 m/s.

Calculate
(a)(i) [2] the impulse of the force acting on the ball.
(a)(ii) [2] the mass of the ball.
(a)(iii) [3] the maximum height reached by the ball after leaving the arm. Ignore air resistance. The gravitational field strength is 10 N/kg.
(b) [1] While the arm pushes on it, the ball is deformed and is no longer spherical.

State the word used to describe the energy stored in the ball.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: Ft OR 180 × 0.050 | A1: 9.0 N s OR 9.0 kg m/s
(a)(ii) [2] C1: Ft = m(v – u) OR Ft = mv – mu OR Ft = mv OR (m =) Ft/v OR 9.0/20 | A1: 0.45 kg
(a)(iii) [3] C1: mgh = ½ mv^{2} OR (h =) v^{2}/2g | C1: (h =) 20^{2}/(2 × 10) | A1: 20 m OR alternative: (C1) t = v/g = 2 s, (C1) h = average speed × time, (A1) 20 m
(b) [1] B1: Elastic (energy) OR strain (energy)
```
changed: footballer -> tennis coach with launcher; boot -> launcher arm; numerical values unchanged; gravitational field strength 10 N/kg stated
notes: check: the solver raised a concern: A 0.45 kg ball is unrealistic for a tennis ball (about 0.057 kg), but the data are otherwise consistent.; check: Only the context changes (tennis launcher). Numbers, command words and mark scheme are unchanged. g = 10 N/kg is now given, which the origin

### context p4-445 (applicable: True, control right: True, 7 calls, $0.084)
**Original**
```
The electricity supplied to a town is transmitted using a high-voltage cable. A transformer in the town has a soft-iron core.
(a) [4] Explain the principle of operation of a simple iron-cored transformer.
(b) [0] The transformer steps the supply voltage down from 220 000 V to 33 000 V.
(b)(i) [2] There are 450 turns on the secondary coil.

Calculate the number of turns on the primary coil.
(b)(ii) [3] The electrical power transferred to the transformer by the high-voltage cable is 77 MW.

Calculate the current in the primary coil.
-- mark scheme --
(a) [4] any four from: | alternating current in (primary coil) | (current in primary generates) changing magnetic field | iron core concentrates (magnetic) field OR iron core transfers (magnetic) field (to secondary coil) | secondary coil is in alternating / changing (magnetic) field OR secondary coil cuts (magnetic) field | e.m.f. induced (in secondary coil)
(b)(i) [2] (number of turns =) 3000 (A2) | Np / Ns = Vp / Vs OR (Np =) Ns Vp / Vs OR (Np =) 450 × 220 000 / 33 000 (C1)
(b)(ii) [3] (current =) 350 A (A3) | P = IV OR (I =) P / V OR (I =) 7.7 × 10^7 / 220 000 (C1) | (I =) 3.5 × 10^N (C1)
```
**Variant 1: FAILED: the parts must be exactly (a), (b), (b)(i), (b)(ii) in that order, not (a), (b)(i), (b)(ii)** (solver: n/a, Offshore wind farm cable and coastal substation supplying a harbour)
**Rewritten**
```
Electricity generated by an offshore wind farm is sent to the coast along a high-voltage cable. At a substation on the coast, a transformer with a soft-iron core reduces the voltage before the electricity is passed to a harbour.
(a) [4] Describe and explain how a simple iron-cored transformer works.
(b)(i) [2] The substation transformer steps the voltage down from 220 000 V to 33 000 V. There are 450 turns on the secondary coil.

Calculate the number of turns on the primary coil.
(b)(ii) [3] The electrical power delivered to the transformer by the high-voltage cable is 77 MW.

Calculate the current in the primary coil.
-- mark scheme --
(a) [4] B1: alternating current in the primary coil | B1: (the current) produces a changing magnetic field | B1: the iron core concentrates the magnetic field OR the iron core carries the magnetic field to the secondary coil | B1: the secondary coil is in a changing magnetic field (so cuts field lines), so an e.m.f. is induced in the secondary coil. Any four of the available points; accept alternative wording of the same ideas
(b)(i) [2] C1: Np / Ns = Vp / Vs OR Np = Ns Vp / Vs OR Np = 450 × 220 000 / 33 000 | A1: 3000
(b)(ii) [3] C1: P = IV OR I = P / V | C1: I = 7.7 × 10^{7} / 220 000 | A1: 350 (A)
```
changed: setting: town supply -> offshore wind farm cable to coastal substation and harbour; wording of all parts rewritten; numbers unchanged (220 000 V, 33 000 V, 450 turns, 77 MW; answers 3000 turns, 350 A)
**Variant 2: FAILED: the parts must be exactly (a), (b), (b)(i), (b)(ii) in that order, not (a), (b)(i), (b)(ii)** (solver: n/a, Railway trackside substation fed from the grid)
**Rewritten**
```
A railway company takes electricity from the national grid through a high-voltage overhead cable. At a trackside substation, a transformer with a soft-iron core lowers the voltage for the trains' power lines.
(a) [4] Explain how a simple transformer with an iron core is able to change the voltage of an electricity supply.
(b)(i) [2] The trackside transformer steps the voltage down from 132 000 V to 11 000 V. There are 600 turns on the secondary coil.

Calculate the number of turns on the primary coil.
(b)(ii) [3] The electrical power delivered to the transformer by the overhead cable is 44 MW.

Calculate the current in the primary coil.
-- mark scheme --
(a) [4] B1: alternating current in the primary coil | B1: (the current) produces a changing magnetic field | B1: the iron core concentrates the magnetic field OR the iron core links the field to the secondary coil | B1: the secondary coil is in a changing magnetic field (cuts field lines) so an e.m.f. is induced in the secondary coil. Any four of the available points; accept alternative wording of the same ideas
(b)(i) [2] C1: Np / Ns = Vp / Vs OR Np = Ns Vp / Vs OR Np = 600 × 132 000 / 11 000 | A1: 7200
(b)(ii) [3] C1: P = IV OR I = P / V | C1: I = 4.4 × 10^{7} / 132 000 | A1: 333 (A) (accept 333.3)
```
changed: setting: town supply -> railway electrification substation; primary voltage 220 000 V -> 132 000 V; secondary voltage 33 000 V -> 11 000 V; secondary turns 450 -> 600; answer 3000 -> 7200 turns; power 77 MW -> 44 MW; answer 350 A -> 333 A; wording of all parts rewritten
**Variant 3: OK** (solver: agree, blind score 9/9, factory supplied from a national grid line)
**Rewritten**
```
Electricity is supplied to a large factory from a national grid line. A transformer at the factory has a laminated soft-iron core.
(a) [4] Explain the principle of operation of a simple iron-cored transformer.
(b) [0] The transformer at the factory steps the supply voltage down from 220 000 V to 33 000 V.
(b)(i) [2] There are 450 turns on the secondary coil. Calculate the number of turns on the primary coil.
(b)(ii) [3] The electrical power transferred to the transformer by the grid line is 77 MW. Calculate the current in the primary coil.
-- mark scheme --
(a) [4] alternating current in the primary coil | the current in the primary coil produces a changing magnetic field | iron core concentrates the magnetic field OR iron core transfers the magnetic field to the secondary coil | secondary coil is in a changing magnetic field OR secondary coil cuts the magnetic field, so an e.m.f. is induced in the secondary coil
(b) [0] 
(b)(i) [2] Np / Ns = Vp / Vs OR Np = Ns Vp / Vs OR Np = 450 × 220 000 / 33 000 (C1) | 3000 (A1)
(b)(ii) [3] P = IV OR I = P / V OR I = 7.7 × 10^{7} / 220 000 (C1) | I = 3.5 × 10^{N} (C1) | 350 A (A1)
```
changed: town -> factory; high-voltage cable -> grid line; soft-iron core -> laminated soft-iron core; numbers unchanged
notes: check: examiner said: Sheet 1 (b)(i) and (b)(ii) schemes list marks as A2 and A3 plus C1 points, so they appear to be mis-labelled in total. Sheets 2-4 (b) scheme; check: The context now says 'laminated' soft-iron core, which adds a detail students do not need. The mark scheme gives the (b)(i) answer mark as A
**Variant 4: OK** (solver: agree, blind score 9/9, rail depot supplied by overhead lines)
**Rewritten**
```
A railway company uses overhead power lines to supply a rail depot. A transformer at the depot has a soft-iron core.
(a) [4] Describe and explain how a simple iron-cored transformer works.
(b) [0] The transformer at the depot steps the line voltage down from 220 000 V to 33 000 V.
(b)(i) [2] The secondary coil has 450 turns. Calculate the number of turns on the primary coil.
(b)(ii) [3] The power delivered to the transformer by the overhead line is 77 MW. Calculate the current in the primary coil.
-- mark scheme --
(a) [4] alternating current in the primary coil | the primary current produces a changing magnetic field | iron core concentrates the magnetic field OR iron core carries the magnetic field to the secondary coil | secondary coil is in a changing magnetic field OR secondary coil cuts the magnetic field, so an e.m.f. is induced in the secondary coil
(b) [0] 
(b)(i) [2] Np / Ns = Vp / Vs OR Np = Ns Vp / Vs OR Np = 450 × 220 000 / 33 000 (C1) | 3000 (A1)
(b)(ii) [3] P = IV OR I = P / V OR I = 7.7 × 10^{7} / 220 000 (C1) | I = 3.5 × 10^{N} (C1) | 350 A (A1)
```
changed: town cable -> rail depot overhead lines; numbers unchanged
notes: check: examiner said: Sheet 1 (b)(i) and (b)(ii) schemes list marks as A2 and A3 plus C1 points, so they appear to be mis-labelled in total. Sheets 2-4 (b) scheme; check: skills or steps differ from the original (The command word in (a) changes from 'Explain' to 'Describe and explain', which asks for slightly mo)
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree, blind score 9/9, wind farm cable supplying a port)
**Rewritten**
```
Electricity from a wind farm is sent to a port by an underground high-voltage cable. A transformer at the port has a soft-iron core.
(a) [4] Explain how a simple iron-cored transformer operates.
(b) [0] The transformer at the port steps the voltage down from 220 000 V to 33 000 V.
(b)(i) [2] There are 450 turns on the secondary coil. Calculate the number of turns on the primary coil.
(b)(ii) [3] The wind farm sends 77 MW of electrical power to the transformer through the cable. Calculate the current in the primary coil.
-- mark scheme --
(a) [4] alternating current in the primary coil | the primary current produces a changing magnetic field | iron core concentrates the magnetic field OR iron core transfers the magnetic field to the secondary coil | secondary coil is in a changing magnetic field OR secondary coil cuts the magnetic field, so an e.m.f. is induced in the secondary coil
(b) [0] 
(b)(i) [2] Np / Ns = Vp / Vs OR Np = Ns Vp / Vs OR Np = 450 × 220 000 / 33 000 (C1) | 3000 (A1)
(b)(ii) [3] P = IV OR I = P / V OR I = 7.7 × 10^{7} / 220 000 (C1) | I = 3.5 × 10^{N} (C1) | 350 A (A1)
```
changed: town -> port supplied from a wind farm; numbers unchanged
notes: check: examiner said: Sheet 1 (b)(i) and (b)(ii) schemes list marks as A2 and A3 plus C1 points, so they appear to be mis-labelled in total. Sheets 2-4 (b) scheme

### both p4-3 (applicable: True, control right: True, 7 calls, $0.094)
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
**Variant 1: FAILED: part (b) has no text** (solver: n/a, Mine shaft cargo lift)
**Rewritten**
```
A loaded cargo lift in a mine shaft has a total mass of 3 600 kg. The lift accelerates upwards at 0.80 m/s^{2}. Take the gravitational field strength g as 10 N/kg.
(a) [1] Define acceleration.
(b) [0] 
(b)(i) [2] Calculate the time taken for the lift to increase its speed from 2.0 m/s to 6.0 m/s.
(b)(ii) [2] Calculate the resultant force required to produce an acceleration of 0.80 m/s^{2} for this lift.
(b)(iii) [1] The lift is raised by a cable pulled by an electric motor.

Explain why the force on the lift due to the cable is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] (Δt =) Δv / a OR 4.0 / 0.80 (C1) | 5.0 s (A1)
(b)(ii) [2] F = ma OR 3 600 × 0.80 (C1) | 2 880 N (A1) accept 2 900 N
(b)(iii) [1] (the cable force must also) support the weight of the lift OR overcome the weight / gravity (acting downwards) OR overcome friction with the guide rails
```
changed: train -> mine shaft cargo lift; mass 520 000 kg -> 3 600 kg; acceleration 1.1 m/s^{2} -> 0.80 m/s^{2}; speeds 15 m/s to 28 m/s -> 2.0 m/s to 6.0 m/s; (b)(iii) reason changed to weight of lift (accept friction) for the new setting; answers: 12 s -> 5.0 s; 570 000 N -> 2 880 N
**Variant 2: FAILED: part (b) has no text** (solver: n/a, Rocket sled on a test track)
**Rewritten**
```
A rocket sled on a test track has a total mass of 1 800 kg. The sled accelerates along a straight horizontal track at 2.5 m/s^{2}.
(a) [1] Define acceleration.
(b) [0] 
(b)(i) [2] Calculate the time taken for the sled to increase its speed from 20 m/s to 45 m/s.
(b)(ii) [2] Calculate the resultant force required to produce an acceleration of 2.5 m/s^{2} for this sled.
(b)(iii) [1] The sled is driven by a rocket engine.

Explain why the thrust from the engine is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] (Δt =) Δv / a OR 25 / 2.5 (C1) | 10 s (A1)
(b)(ii) [2] F = ma OR 1 800 × 2.5 (C1) | 4 500 N (A1)
(b)(iii) [1] (additional force is needed to overcome) friction (with the track) OR air resistance OR drag
```
changed: train -> rocket sled; motors -> rocket engine; mass 520 000 kg -> 1 800 kg; acceleration 1.1 m/s^{2} -> 2.5 m/s^{2}; speeds 15 m/s to 28 m/s -> 20 m/s to 45 m/s; answers: 12 s -> 10 s; 570 000 N -> 4 500 N
**Variant 3: OK** (solver: agree, blind score 6/6, Electric ferry)
**Rewritten**
```
(a) [1] State what is meant by acceleration.
(b) [0] An electric ferry has a total mass of 380 000 kg. The ferry accelerates in a straight line at 0.80 m/s^{2}.
(b)(i) [2] Calculate the time taken for the ferry to increase its speed from 2.5 m/s to 6.5 m/s.
(b)(ii) [2] Calculate the resultant force required to produce an acceleration of 0.80 m/s^{2} for this ferry.
(b)(iii) [1] The ferry is driven through the water by electric motors. Explain why the force produced by the motors is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] B1: change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] C1: (Δt =) Δv / a OR 4.0 / 0.80 | A1: 5.0 s
(b)(ii) [2] C1: F = ma OR 380 000 × 0.80 | A1: 304 000 N (accept 3.0 × 10^{5} N)
(b)(iii) [1] B1: (additional force is needed to overcome) water resistance OR drag OR friction OR air resistance
```
changed: mass 520 000 kg -> 380 000 kg; acceleration 1.1 m/s^2 -> 0.80 m/s^2; initial speed 15 m/s -> 2.5 m/s; final speed 28 m/s -> 6.5 m/s; answers now 5.0 s and 304 000 N; setting train -> ferry
notes: check: examiner said: Sheet 1 mark scheme is wrong: 13/1.1 = 11.8 s (about 12 s, accepted) and 520 000 x 1.1 = 572 000 N, not 570 000 N; the answer 572 000 N is c; check: Part (a) uses 'State what is meant by' instead of 'Define', which is equivalent. In (b)(ii) the mark scheme gives 304 000 N, which is correc
**Variant 4: OK** (solver: agree, blind score 6/6, Electric bus on a road)
**Rewritten**
```
(a) [1] Write down the definition of acceleration.
(b) [0] An electric bus has a total mass of 18 000 kg when carrying passengers. The bus accelerates along a straight, level road at 1.5 m/s^{2}.
(b)(i) [2] Calculate the time taken for the bus to increase its speed from 6.0 m/s to 15 m/s.
(b)(ii) [2] Calculate the resultant force needed to give the bus an acceleration of 1.5 m/s^{2}.
(b)(iii) [1] The bus is driven by an electric motor. Explain why the force provided by the motor is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] B1: change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] C1: (Δt =) Δv / a OR 9.0 / 1.5 | A1: 6.0 s
(b)(ii) [2] C1: F = ma OR 18 000 × 1.5 | A1: 27 000 N
(b)(iii) [1] B1: (additional force is needed to overcome) friction OR air resistance OR drag
```
changed: mass 520 000 kg -> 18 000 kg; acceleration 1.1 m/s^2 -> 1.5 m/s^2; initial speed 15 m/s -> 6.0 m/s; final speed 28 m/s -> 15 m/s; answers now 6.0 s and 27 000 N; setting train -> bus
notes: check: examiner said: Sheet 1 mark scheme is wrong: 13/1.1 = 11.8 s (about 12 s, accepted) and 520 000 x 1.1 = 572 000 N, not 570 000 N; the answer 572 000 N is c
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree, blind score 6/6, Mining locomotive in a tunnel)
**Rewritten**
```
(a) [1] Give the meaning of the term acceleration.
(b) [0] A loaded mining locomotive has a total mass of 80 000 kg. It accelerates along a straight tunnel track at 0.60 m/s^{2}.
(b)(i) [2] Calculate the time taken for the locomotive to increase its speed from 2.0 m/s to 5.0 m/s.
(b)(ii) [2] Calculate the resultant force required to produce an acceleration of 0.60 m/s^{2} for this locomotive.
(b)(iii) [1] The locomotive is powered by electric motors. Explain why the force produced by the motors is greater than the value calculated in (b)(ii).
-- mark scheme --
(a) [1] B1: change in velocity per unit time OR rate of change of velocity OR (a =) Δv / Δt
(b) [0] 
(b)(i) [2] C1: (Δt =) Δv / a OR 3.0 / 0.60 | A1: 5.0 s
(b)(ii) [2] C1: F = ma OR 80 000 × 0.60 | A1: 48 000 N
(b)(iii) [1] B1: (additional force is needed to overcome) friction OR air resistance OR drag
```
changed: mass 520 000 kg -> 80 000 kg; acceleration 1.1 m/s^2 -> 0.60 m/s^2; initial speed 15 m/s -> 2.0 m/s; final speed 28 m/s -> 5.0 m/s; answers now 5.0 s and 48 000 N; setting train -> mining locomotive
notes: check: examiner said: Sheet 1 mark scheme is wrong: 13/1.1 = 11.8 s (about 12 s, accepted) and 520 000 x 1.1 = 572 000 N, not 570 000 N; the answer 572 000 N is c

### both p4-145 (applicable: True, control right: True, 5 calls, $0.058)
**Original**
```
A rectangular container has a base of dimensions 0.12 m × 0.16 m. The container is filled with a liquid. The mass of the liquid in the container is 4.8 kg.
(a) [0] Calculate
(a)(i) [1] the weight of liquid in the container,
(a)(ii) [2] the pressure due to the liquid on the base of the container.
(b) [1] Explain why the total pressure on the base of the container is greater than the value calculated in (a)(ii).
(c) [2] The depth of liquid in the container is 0.32 m.

Calculate the density of the liquid.
-- mark scheme --
(a)(i) [1] W = (4.8 × 10 =) 48 N
(a)(ii) [2] (P =) F ÷ A OR 48 ÷ (0.12 × 0.16) | 2500 Pa
(b) [1] Atmospheric pressure (in addition to liquid pressure)
(c) [2] P = hdg or in words OR (d =) P ÷ hg OR 2500 ÷ (0.32 × 10) | 780 kg / m^3 | OR d = M ÷ V = 4.8 ÷ (0.12 × 0.16 × 0.32) (1) | 780 kg / m^3 (1)
```
**Variant 1: OK** (solver: agree, blind score 6/6, Cooking oil in a rectangular metal tank)
**Rewritten**
```
A rectangular metal tank has a base of dimensions 0.15 m × 0.20 m. The tank is filled with cooking oil. The mass of the oil in the tank is 6.0 kg.
(a) [0] Calculate
(a)(i) [1] the weight of oil in the tank,
(a)(ii) [2] the pressure due to the oil on the base of the tank.
(b) [1] Explain why the total pressure on the base of the tank is greater than the value calculated in (a)(ii).
(c) [2] The depth of oil in the tank is 0.25 m.

Calculate the density of the oil.
-- mark scheme --
(a) [0] 
(a)(i) [1] W = (6.0 × 10 =) 60 N
(a)(ii) [2] (P =) F ÷ A OR 60 ÷ (0.15 × 0.20) | 2000 Pa
(b) [1] Atmospheric pressure acts on the surface of the oil (in addition to the pressure due to the oil)
(c) [2] P = hdg or in words OR (d =) P ÷ hg OR 2000 ÷ (0.25 × 10) OR d = M ÷ V = 6.0 ÷ (0.15 × 0.20 × 0.25) | 800 kg / m^{3}
```
changed: base 0.12 m × 0.16 m -> 0.15 m × 0.20 m; mass 4.8 kg -> 6.0 kg; depth 0.32 m -> 0.25 m; liquid and container: unspecified liquid in container -> cooking oil in metal tank; answers recalculated: 60 N, 2000 Pa, 800 kg / m^{3}
notes: check: examiner said: Sheet 1: the mark scheme's (c) answer of 780 kg/m^3 is a rounding of 2500/3.2 = 781.25. Sheets 2 and 3: the mark schemes' (c) lines do not s; check: Calculations check out: 60 N, 2000 Pa, 800 kg/m^3. Oil density of 800 kg/m^3 is realistic. The mark scheme has a stray empty '(a) [0]' line,
**Variant 2: OK** (solver: agree, blind score 6/6, Sugar syrup in a plastic tray in a food factory)
**Rewritten**
```
A food factory stores sugar syrup in a rectangular plastic tray. The base of the tray has dimensions 0.25 m × 0.10 m. The tray is filled with the syrup. The mass of the syrup in the tray is 5.5 kg.
(a) [0] Calculate
(a)(i) [1] the weight of syrup in the tray,
(a)(ii) [2] the pressure due to the syrup on the base of the tray.
(b) [1] Explain why the total pressure on the base of the tray is greater than the value calculated in (a)(ii).
(c) [2] The depth of syrup in the tray is 0.20 m.

Calculate the density of the syrup.
-- mark scheme --
(a) [0] 
(a)(i) [1] W = (5.5 × 10 =) 55 N
(a)(ii) [2] (P =) F ÷ A OR 55 ÷ (0.25 × 0.10) | 2200 Pa
(b) [1] Atmospheric pressure acts on the surface of the syrup (in addition to the pressure due to the syrup)
(c) [2] P = hdg or in words OR (d =) P ÷ hg OR 2200 ÷ (0.20 × 10) OR d = M ÷ V = 5.5 ÷ (0.25 × 0.10 × 0.20) | 1100 kg / m^{3}
```
changed: base 0.12 m × 0.16 m -> 0.25 m × 0.10 m; mass 4.8 kg -> 5.5 kg; depth 0.32 m -> 0.20 m; liquid and container: unspecified liquid in container -> sugar syrup in plastic tray; answers recalculated: 55 N, 2200 Pa, 1100 kg / m^{3}
notes: check: examiner said: Sheet 1: the mark scheme's (c) answer of 780 kg/m^3 is a rounding of 2500/3.2 = 781.25. Sheets 2 and 3: the mark schemes' (c) lines do not s; check: Calculations check out: 55 N, 2200 Pa, 1100 kg/m^3. The mark scheme has a stray empty '(a) [0]' line, which is harmless. Syrup density of 11

### both p4-258 (applicable: False, control right: None, 1 calls, $0.003)
**Original**
```
Two types of seismic waves are P-waves and S-waves.
(a) [2] State the types of wave that P-waves and S-waves can be modelled as.
(b) [3] The velocity of a P-wave in the Earth's solid crust is 7.2 km/s and its frequency is 4.5 Hz.

Calculate the wavelength of this P-wave.
-- mark scheme --
(a) [2] P-waves: longitudinal (B1) | S-waves: transverse (B1)
(b) [3] 1600 m OR 1.6 km (A3) | v = fλ OR (λ =) v/f (C1) | (λ =) [7.2 × 1000] / 4.5 OR (λ =) 1.6 × 10^N OR (λ =) 7.2 / 4.5 (C1)
```
Not applicable: Part (a) tests recall that seismic P-waves are longitudinal and S-waves are transverse, so the seismic setting is the point of the question and cannot be changed without losing that content.

### both p4-449 (applicable: True, control right: False, 7 calls, $0.071)
**Original**
```
A radio is connected to the mains supply using a step-down transformer.
(a) [3] Draw a labelled diagram of the structure of a basic step-down transformer.
(b) [3] Explain the operation of a basic transformer.
(c) [2] The voltage of the mains supply is 230 V. The output voltage of the transformer is 6.0 V.

Calculate the value of the turns ratio (Ns/Np). Give your answer to two significant figures.
-- mark scheme --
(a) [3] Labelled diagram showing | labelled Iron (core) | two coils, labelled primary and secondary, (around core and connected to separate circuits) | Fewer turns on labelled secondary coil
(b) [3] (Primary voltage causes) an alternating current in primary coil | produces a changing magnetic field | (changing) field induces pd / e.m.f. (in secondary coil)
(c) [2] 0.026 | (Ns / Np =) Vs / Vp in any form (C1)
```
**Variant 1: FAILED: the wording is too close to the original: change the setting more** (solver: n/a, Torch battery charger)
**Rewritten**
```
A battery charger for a handheld torch is connected to the mains supply using a step-down transformer.
(a) [3] Draw a labelled diagram of the structure of a basic step-down transformer.
(b) [3] Describe and explain how a basic transformer works.
(c) [2] The voltage of the mains supply is 240 V. The output voltage of the transformer is 9.0 V. Calculate the value of the turns ratio (Ns/Np). Give your answer to two significant figures.
-- mark scheme --
(a) [3] Labelled diagram showing / labelled iron (core) | Two coils, labelled primary and secondary, (around core and connected to separate circuits) | Fewer turns on labelled secondary coil
(b) [3] (Primary voltage causes) an alternating current in primary coil | Produces a changing magnetic field (in the core) | (Changing) field induces pd / e.m.f. (in secondary coil)
(c) [2] (Ns / Np =) Vs / Vp in any form (C1) | 0.038 (A1) (accept 0.0375)
```
changed: Radio -> torch battery charger; mains 230 V -> 240 V; output 6.0 V -> 9.0 V; answer 0.026 -> 0.038
**Variant 2: FAILED: the wording is too close to the original: change the setting more** (solver: n/a, Laptop power adapter)
**Rewritten**
```
A laptop is powered from the mains supply through a step-down transformer in its power adapter.
(a) [3] Draw a labelled diagram showing the structure of a basic step-down transformer.
(b) [3] Explain how a basic transformer operates.
(c) [2] The voltage of the mains supply is 220 V. The output voltage of the adapter is 19 V. Calculate the value of the turns ratio (Ns/Np). Give your answer to two significant figures.
-- mark scheme --
(a) [3] Labelled diagram showing / labelled iron (core) | Two coils, labelled primary and secondary, (around core and connected to separate circuits) | Fewer turns on labelled secondary coil
(b) [3] (Primary voltage causes) an alternating current in primary coil | Produces a changing magnetic field (in the core) | (Changing) field induces pd / e.m.f. (in secondary coil)
(c) [2] (Ns / Np =) Vs / Vp in any form (C1) | 0.086 (A1) (accept 0.0864)
```
changed: Radio -> laptop adapter; mains 230 V -> 220 V; output 6.0 V -> 19 V; answer 0.026 -> 0.086
**Variant 3: FAILED: the blind solver lost marks on calculation part (c)** (solver: disagree, blind score 0/8, Doorbell powered from 120 V mains)
**Rewritten**
```
A doorbell in a house in a country with a 120 V mains supply is powered through a step-down transformer. The transformer is plugged into the mains and supplies the bell circuit.
(a) [3] Sketch a labelled diagram to show the structure of a simple step-down transformer.
(b) [3] Describe how a simple transformer works.
(c) [2] The mains voltage is 120 V. The output voltage of the transformer is 9.0 V.

Calculate the turns ratio Ns/Np. Give your answer to two significant figures.
-- mark scheme --
(a) [3] B1: Iron (core) shown and labelled | B1: Two coils labelled primary and secondary, around the core (and connected to separate circuits) | B1: Fewer turns drawn on the secondary coil than on the primary coil
(b) [3] B1: (Primary voltage causes) an alternating current in the primary coil | B1: This produces a changing magnetic field (in the core) | B1: The changing field induces an e.m.f. / pd in the secondary coil
(c) [2] C1: Ns/Np = Vs/Vp in any form (or 9.0/120) | A1: 0.075
```
changed: mains voltage 230 V -> 120 V; output voltage 6.0 V -> 9.0 V; answer 0.026 -> 0.075; radio -> doorbell
**Variant 4: FAILED: the blind solver lost marks on calculation part (c)** (solver: disagree, blind score 0/8, Workshop bench lamp on a 400 V supply)
**Rewritten**
```
A workshop has a 400 V three-phase style supply. A step-down transformer is used to run a small lamp over a workbench from this supply.
(a) [3] Draw a labelled diagram showing how a basic step-down transformer is built.
(b) [3] Explain how a basic transformer works.
(c) [2] The supply voltage is 400 V. The output voltage of the transformer is 12 V.

Calculate the turns ratio Ns/Np. Give your answer to two significant figures.
-- mark scheme --
(a) [3] B1: Iron (core) shown and labelled | B1: Two coils labelled primary and secondary, around the core (and connected to separate circuits) | B1: Secondary coil labelled and drawn with fewer turns than the primary coil
(b) [3] B1: (Input voltage causes) an alternating current in the primary coil | B1: which produces a changing magnetic field (in the core) | B1: The changing field induces a pd / e.m.f. in the secondary coil
(c) [2] C1: Ns/Np = Vs/Vp in any form (or 12/400) | A1: 0.030
```
changed: supply voltage 230 V -> 400 V; output voltage 6.0 V -> 12 V; answer 0.026 -> 0.030; radio -> workshop bench lamp
notes: check: the solver raised a concern: The '400 V three-phase style supply' is vague: a transformer in this context is a single-phase device, so it is assumed that 400 V is the single-phase a.c. inpu
**Variant 5: FAILED: the blind solver lost marks on calculation part (c)** (solver: disagree, blind score 0/8, Electric toothbrush charging base on 110 V mains)
**Rewritten**
```
A cordless electric toothbrush is recharged from a 110 V mains socket. Inside its charging base is a step-down transformer.
(a) [3] Draw and label a diagram of the main parts of a basic step-down transformer.
(b) [3] Explain how a basic transformer operates.
(c) [2] The mains voltage is 110 V. The output voltage of the transformer in the charging base is 4.5 V.

Calculate the turns ratio Ns/Np. Give your answer to two significant figures.
-- mark scheme --
(a) [3] B1: Iron (core) shown and labelled | B1: Two coils labelled primary and secondary, around the core (and connected to separate circuits) | B1: Fewer turns shown on the secondary coil than on the primary coil
(b) [3] B1: (Mains voltage causes) an alternating current in the primary coil | B1: which produces a changing magnetic field | B1: The changing field induces an e.m.f. / pd in the secondary coil
(c) [2] C1: Ns/Np = Vs/Vp in any form (or 4.5/110) | A1: 0.041
```
changed: mains voltage 230 V -> 110 V; output voltage 6.0 V -> 4.5 V; answer 0.026 -> 0.041; radio -> electric toothbrush charger

### both p4-561 (applicable: True, control right: True, 5 calls, $0.058)
**Original**
```
(a) [3] The time taken for Mars to orbit the Sun is 690 Earth days. The average orbital radius of Mars is 2.28 × 10^8 km. An Earth day is 24 h.

Calculate the average orbital speed of Mars in km/s.
(b) [1] State the shape of the orbits of the planets.
(c) [0] Light from a distant galaxy is redshifted.
(c)(i) [2] Explain what is meant by redshift.
(c)(ii) [1] State the quantity that the redshift of a galaxy is used to calculate.
-- mark scheme --
(a) [3] 24 km/s (A3) | v = 2πr / T OR (v =) 2πr / T OR (2π × 2.28 × 10^8) / (690 × 24 × 60 × 60) (C1) | (2π × 2.28 × 10^8) / (690 × 24 × 60 × 60) OR (T =) 690 × 24 × 60 × 60 OR (T=) 59 616 000 (s) (C1)
(b) [1] elliptical / ellipse
(c) [0] 
(c)(i) [2] wavelength (of light from distant galaxies) increases | occurs when galaxies are moving away (from Earth)
(c)(ii) [1] speed / velocity (that galaxy is moving away from Earth)
```
**Variant 1: OK** (solver: agree, blind score 7/7, A moon orbiting Jupiter and a distant galaxy cluster)
**Rewritten**
```
Ganymede is a moon of the planet Jupiter. The time taken for Ganymede to orbit Jupiter is 7.2 Earth days. The average orbital radius of Ganymede is 1.07 × 10^{6} km. An Earth day is 24 h.
(a) [3] Calculate the average orbital speed of Ganymede in km/s.
(b) [1] State the shape of the orbits of the moons around Jupiter.
(c) [0] Light from a distant cluster of galaxies is redshifted.
(c)(i) [2] Explain what is meant by redshift.
(c)(ii) [1] State the quantity that the redshift of a cluster of galaxies is used to calculate.
-- mark scheme --
(a) [3] A1: 11 km/s (10.8 km/s accept) | C1: v = 2πr / T OR (2π × 1.07 × 10^{6}) / (7.2 × 24 × 60 × 60) | C1: T = 7.2 × 24 × 60 × 60 OR T = 622 080 (s)
(b) [1] B1: elliptical / ellipse (accept almost circular)
(c) [0] 
(c)(i) [2] B1: wavelength (of light from the cluster) increases / is longer than expected | B1: (occurs when) the cluster / galaxies are moving away (from Earth)
(c)(ii) [1] B1: speed / velocity (that the cluster is moving away from Earth)
```
changed: Orbiting body: Mars around the Sun -> Ganymede around Jupiter; period 690 days -> 7.2 days; orbital radius 2.28 × 10^8 km -> 1.07 × 10^6 km; answer 24 km/s -> 11 km/s; part (b): planets -> moons; part (c): distant galaxy -> distant cluster of galaxies
notes: check: examiner said: Sheet 1 (a): the mark scheme's answer of 24 km/s is wrong. 2π×2.28×10^8 / 5.96×10^7 s = 24.0 km/s is correct, so no error there. Sheet 1 (c)
**Variant 2: OK** (solver: agree, blind score 7/7, An exoplanet orbiting a distant star)
**Rewritten**
```
A planet called Kepler-X orbits a distant star. Astronomers measure the time taken for the planet to orbit the star as 320 Earth days. The average orbital radius of the planet is 1.35 × 10^{8} km. An Earth day is 24 h.
(a) [3] Calculate the average orbital speed of the planet in km/s.
(b) [1] State the shape of the orbits of planets around a star.
(c) [0] Light from a faraway galaxy is observed to be redshifted.
(c)(i) [2] Explain what is meant by redshift.
(c)(ii) [1] State the quantity that the redshift of a galaxy is used to calculate.
-- mark scheme --
(a) [3] A1: 31 km/s (30.7 km/s accept) | C1: v = 2πr / T OR (2π × 1.35 × 10^{8}) / (320 × 24 × 60 × 60) | C1: T = 320 × 24 × 60 × 60 OR T = 27 648 000 (s)
(b) [1] B1: elliptical / ellipse (accept almost circular)
(c) [0] 
(c)(i) [2] B1: wavelength (of light from the galaxy) increases / is longer than expected | B1: (occurs when) the galaxy is moving away (from Earth)
(c)(ii) [1] B1: speed / velocity (that the galaxy is moving away from Earth)
```
changed: Orbiting body: Mars around the Sun -> exoplanet Kepler-X around a distant star; period 690 days -> 320 days; orbital radius 2.28 × 10^8 km -> 1.35 × 10^8 km; answer 24 km/s -> 31 km/s; part (b): planets of the Sun -> planets around a star; part (c): reworded to a faraway galaxy
notes: check: examiner said: Sheet 1 (a): the mark scheme's answer of 24 km/s is wrong. 2π×2.28×10^8 / 5.96×10^7 s = 24.0 km/s is correct, so no error there. Sheet 1 (c)
