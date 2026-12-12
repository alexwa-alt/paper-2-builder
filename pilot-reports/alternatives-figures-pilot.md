# Structured questions: rewriting pilot (physics-p4, 14 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.47** (268,845 tokens in, 120,169 out, 94 calls) in 12.8 minutes.

## numbers

- Tried 10; the AI judged 8 applicable (not applicable: {'The question relies on one graph showing two different lines (a straight resistor line and': 1, 'Part (a) is a drawing of the magnetic field on a solenoid diagram, which cannot be drawn f': 1}).
- Variants written: 37; passed every check: **4**; blind solver agreed: 7; uncertain (it lost marks on the original): 5; questions where it did: 2.
- Questions with at least one good variant: 3 of 8.
- Cost US$1.138 for 72 calls (about US$0.114 per question).
- Why variants failed:
  - 5 x Fig. 1 is a graph: give at least 4 points
  - 5 x the text contains '...': write everything out in full
  - 5 x the points of Fig. 1 are not on a straight line, but the line is 'straight'
  - 3 x part (b) asks for a plot: give it a figure of kind 'grid' and its number
  - 3 x Fig. 1: unknown circuit component 'light-dependent resistor X' (use: resistor, variable resistor, rheostat, thermistor, 
  - 2 x part (c): the working 'sqrt(7.5^2 + 4.0^2) = 8.5 m/s; angle = arctan(4.0/7.5) = 28° south of west (bearing 242°)' is not
  - 2 x part (c): the working 'sqrt(8.0^2 + 3.0^2) = sqrt(73) = 8.5 m/s; angle below west = arctan(3.0/8.0) = 20.6 degrees (bear
  - 2 x most of the original's numbers are still there (1.1, 1.2, 10, 20, 100): change the inputs
  - 2 x Fig. 1: the voltmeter is across 'R_out', which is not a labelled component in the circuit
  - 2 x the text refers to Fig. 8, which is not given
  - 2 x part (b)(ii): the working 'P = IV = 0.58 × 6.0 = 3.48 W' is not a plain arithmetic expression
  - 1 x part (b)(ii): the working '80 × (40 + 16) ÷ 2' is not a plain arithmetic expression

## context

- Tried 4; the AI judged 4 applicable (not applicable: none).
- Variants written: 13; passed every check: **6**; blind solver agreed: 3; uncertain (it lost marks on the original): 2; questions where it did: 1.
- Questions with at least one good variant: 3 of 4.
- Cost US$0.331 for 22 calls (about US$0.083 per question).
- Why variants failed:
  - 2 x Fig. 1: a circuit needs at least one component besides the supply
  - 1 x part (b): the working '13/(1.6*10^(-19))' is not a plain arithmetic expression
  - 1 x part (b): the working '6.5/(1.6*10^(-19))' is not a plain arithmetic expression
  - 1 x part (b): the working '13/1.6*10^19' is not a plain arithmetic expression
  - 1 x Fig. 1: unknown circuit component 'pump' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, vo
  - 1 x part (b): the working '8.0/1.6*10^19' is not a plain arithmetic expression
  - 1 x Fig. 1: unknown circuit component 'fan' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, vol
  - 1 x part (b): the working '12/1.6*10^19' is not a plain arithmetic expression
  - 1 x Fig. 1: unknown circuit component 'wire P' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, 
  - 1 x Fig. 1: unknown circuit component 'heating element 120 ohm' (use: resistor, variable resistor, rheostat, thermistor, ldr
  - 1 x Fig. 1: the voltmeter is across 'heating element 120 ohm', which is not a labelled component in the circuit
  - 1 x Fig. 1: unknown circuit component 'strip P' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter,

## Every question

### numbers p4-2 (applicable: True, control right: True, 9 calls, $0.147)
**Original**
```
[figure] Axes for a distance-time graph: vertical axis with arrowhead labelled 'distance', horizontal axis with arrowhead labelled 'time', meeting at the bottom-left ori
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1.1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 6.5 m/s relative to the water. The water is moving due south at 3.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale ...
size of resultant velocity = ...
direction of resultant ...
-- mark scheme --
(a)(i) [1] (a scalar) does not have direction
(a)(ii) [1] energy and temperature
(b) [1] straight line and non-zero gradient
(c) [4] scale >= 1 cm: 1 m/s | two arrows/lines and correct resultant OR rectangle and correct diagonal (towards bottom left) | 7.2 to 7.6 m/s | 26.0° <= angle below E-W <= 30.5° OR 239.5° <= bearing <= 244°
```
**Variant 1: FAILED: part (c): the working 'sqrt(7.5^2 + 4.0^2) = 8.5 m/s; angle = arctan(4.0/7.5) = 28° south of west (bearing 242°)' is not a plain arithmetic expression; part (c): the working 'sqrt(7.5^2 + 4.0^2) = 8.5 m/s; angle = arctan(4.0/7.5) = 28° south of west (bearing 242°)' is not a plain arithmetic expression** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 7.5 m/s relative to the water. The water is moving due south at 4.0 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...............................................
size of resultant velocity = ...............................................
direction of resultant = ...............................................
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction OR (a vector) has direction and magnitude
(a)(ii) [1] B1: energy and temperature underlined (both required, no others)
(b) [1] B1: straight line with a non-zero (positive) gradient
(c) [4] B1: scale stated and suitable, e.g. 1 cm : 1 m/s (7.5 cm and 4.0 cm), or a larger scale; accept any scale that gives a diagram of at least about half the page | B1: two perpendicular lines drawn, 7.5 units west and 4.0 units south to the stated scale, with the correct resultant drawn (or rectangle and diagonal), pointing towards the bottom left (south-west) | B1: size of resultant = 8.3 to 8.7 m/s (calculated value 8.5 m/s); ecf from the scale used; ignore unit slip only if the number is correct | B1: direction 26.5° to 29.5° south of west (calculated 28°), i.e. below the westward line; OR bearing 240.5° to 243.5° (calculated 242°)
```
changed: boat speed 6.5 m/s -> 7.5 m/s; water speed 3.5 m/s -> 4.0 m/s; resultant now 8.5 m/s at 28° south of west (bearing 242°)
notes: check: the solver raised a concern: The question mentions a graph grid (Fig. 1) and a scale diagram, but no figure is provided and the graph axes are not described; the answers are given from the text alone.; check: skills or steps differ from the original (Fig. 1 is now a blank graph grid rather than bare axes, so the student no longer draws the axes' labels. Part (c) tasks and steps are...); check: the mark scheme was corrected after review (Part (c): resultant = sqrt(7.5^2+4.0^2) = sqrt(72.25) = 8.5 m/s, so the size is correct. Angle = arctan(4.0/7.5) =...)
**Variant 2: FAILED: part (c): the working 'sqrt(8.0^2 + 3.0^2) = sqrt(73) = 8.5 m/s; angle below west = arctan(3.0/8.0) = 20.6 degrees (bearing 270 - 20.6 = 249.4 degrees)' is not a plain arithmetic expression; part (c): the working 'sqrt(8.0^2 + 3.0^2) = sqrt(73) = 8.5 m/s; angle below west = arctan(3.0/8.0) = 20.6 degrees (bearing 270 - 20.6 = 249.4 degrees)' is not a plain arithmetic expression** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 8.0 m/s relative to the water. The water is moving due south at 3.0 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...............................................
size of resultant velocity = ...............................................
direction of resultant = ...............................................
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction OR (a vector) has direction and magnitude
(a)(ii) [1] B1: energy and temperature underlined (both required, no others)
(b) [1] B1: straight line with a non-zero (positive) gradient
(c) [4] B1: scale stated and suitable, e.g. 1 cm : 1 m/s (8.0 cm and 3.0 cm), or a larger scale such as 2 cm : 1 m/s. Ignore a scale that makes the diagram too small to measure accurately. | B1: 8.0 (m/s) vector drawn due west and 3.0 (m/s) vector drawn due south, at 90 degrees to each other, joined correctly head-to-tail (or as a rectangle) with the resultant drawn as the third side or diagonal. The lengths must match the scale stated. | B1: size of resultant = 8.3 to 8.8 m/s (calculated value 8.5 m/s). Accept a value that fits the student's own scale and measured length. Unit m/s required. | B1: direction = 19 to 22 degrees south of west (below the westward line), calculated 20.6 degrees, OR bearing 248 to 251 degrees (calculated 249.4 degrees). The direction must be clearly stated relative to west or south.
```
changed: boat speed 6.5 m/s -> 8.0 m/s; water speed 3.5 m/s -> 3.0 m/s; resultant now 8.5 m/s at 20.6° south of west (bearing 249.4°)
notes: check: skills or steps differ from the original (Fig. 1 is now a blank graph grid rather than bare axes. Part (c) uses 8.0 and 3.0 m/s, which gives a different but similar resultant.); check: the mark scheme was corrected after review (Part (c): resultant = sqrt(64+9) = sqrt(73) = 8.54 m/s, so 8.5 m/s is correct. Angle below west = arctan(3/8) = 20.56°...)
**Variant 3: FAILED: part (b) asks for a plot: give it a figure of kind 'grid' and its number; Fig. 1 is a graph: give at least 4 points; the text contains '...': write everything out in full** (solver: n/a)
**Rewritten**
```
[figure] graph, x: time (0 to 10), y: distance (0 to 10), crosses at , line: none
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 8.0 m/s relative to the water. The water is moving due south at 4.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...
size of resultant velocity = ...
direction of resultant = ...
-- mark scheme --
(a)(i) [1] B1 (a scalar) does not have direction
(a)(ii) [1] B1 energy and temperature (both needed)
(b) [1] B1 straight line and non-zero gradient
(c) [4] B1 scale of 1 cm : 1 m/s or larger (e.g. 1 cm : 0.5 m/s) | B1 two perpendicular arrows/lines of 8.0 and 4.5 (scaled) and correct resultant OR rectangle and correct diagonal (towards bottom left, i.e. south-west) | B1 size of resultant 8.9 to 9.4 m/s (calculated value 9.18 m/s) | B1 28.0° <= angle below the east-west line (south of west) <= 31.0° (calculated 29.4°) OR 239° <= bearing <= 242° (calculated 240.6°)
```
changed: westward velocity 6.5 m/s -> 8.0 m/s; southward water velocity 3.5 m/s -> 4.5 m/s; resultant 7.38 m/s -> 9.18 m/s; angle 28.3° -> 29.4° south of west
**Variant 4: FAILED: part (b) asks for a plot: give it a figure of kind 'grid' and its number; Fig. 1 is a graph: give at least 4 points; the text contains '...': write everything out in full** (solver: n/a)
**Rewritten**
```
[figure] graph, x: time (0 to 10), y: distance (0 to 10), crosses at , line: none
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 5.0 m/s relative to the water. The water is moving due south at 3.0 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...
size of resultant velocity = ...
direction of resultant = ...
-- mark scheme --
(a)(i) [1] B1 (a scalar) does not have direction
(a)(ii) [1] B1 energy and temperature (both needed)
(b) [1] B1 straight line and non-zero gradient
(c) [4] B1 scale of 1 cm : 1 m/s or larger (e.g. 2 cm : 1 m/s) | B1 two perpendicular arrows/lines of 5.0 and 3.0 (scaled) and correct resultant OR rectangle and correct diagonal (towards bottom left, i.e. south-west) | B1 size of resultant 5.6 to 6.0 m/s (calculated value 5.83 m/s) | B1 29.5° <= angle below the east-west line (south of west) <= 32.5° (calculated 31.0°) OR 237.5° <= bearing <= 240.5° (calculated 239.0°)
```
changed: westward velocity 6.5 m/s -> 5.0 m/s; southward water velocity 3.5 m/s -> 3.0 m/s; resultant 7.38 m/s -> 5.83 m/s; angle 28.3° -> 31.0° south of west
**Variant 5: FAILED: part (b) asks for a plot: give it a figure of kind 'grid' and its number; Fig. 1 is a graph: give at least 4 points; the text contains '...': write everything out in full** (solver: n/a)
**Rewritten**
```
[figure] graph, x: time (0 to 10), y: distance (0 to 10), crosses at , line: none
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 9.0 m/s relative to the water. The water is moving due south at 6.0 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...
size of resultant velocity = ...
direction of resultant = ...
-- mark scheme --
(a)(i) [1] B1 (a scalar) does not have direction
(a)(ii) [1] B1 energy and temperature (both needed)
(b) [1] B1 straight line and non-zero gradient
(c) [4] B1 scale of 1 cm : 1 m/s or larger (e.g. 1 cm : 0.5 m/s) | B1 two perpendicular arrows/lines of 9.0 and 6.0 (scaled) and correct resultant OR rectangle and correct diagonal (towards bottom left, i.e. south-west) | B1 size of resultant 10.5 to 11.1 m/s (calculated value 10.8 m/s) | B1 32.0° <= angle below the east-west line (south of west) <= 35.5° (calculated 33.7°) OR 234.5° <= bearing <= 238° (calculated 236.3°)
```
changed: westward velocity 6.5 m/s -> 9.0 m/s; southward water velocity 3.5 m/s -> 6.0 m/s; resultant 7.38 m/s -> 10.8 m/s; angle 28.3° -> 33.7° south of west

### numbers p4-17 (applicable: True, control right: True, 12 calls, $0.182)
**Original**
```
[figure] Blank grid for a distance-time graph. Vertical axis: distance / m, labelled 0, 20, 40, 60, 80. Horizontal axis: time / s, labelled 0, 2, 4, 6, 8, 10. No line dr
[figure] Blank grid for a speed-time graph. Vertical axis: speed / (m/s), labelled 0, 10, 20, 30, 40, 50. Horizontal axis: time / s, labelled 0, 20, 40, 60, 80, 100. No 
(a) [0] Fig. 1.1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1.1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 5.0 m/s. Start your graph at distance = 0 m. 2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 9.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 1.2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 50 m/s and decelerates uniformly at 0.35 m/s^2 for 100 s. On Fig. 1.2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a)(i) [2] 1 straight line from (0,0) to (10,50) | 2 gradient/slope
(a)(ii) [2] a = Δv ÷ Δt in any form OR (a=) Δv ÷ Δt OR (a =) (9–5) ÷ 10 OR 4 ÷ 10 | (a =) 0.40 m/s^2
(b)(i) [2] straight line down from any point on y-axis to any speed at 100 s | from (0,50) to (100,15)
(b)(ii) [3] uses area under graph OR av speed × time OR s=ut + ½ at^2 OR v^2=u^2 + 2as | 100 × (50 + 15) ÷ 2 OR 100 × 15 + ½ (100 × 35) OR 5000 – ½ × 0.35 × 100^2 | 3300 m
```
**Variant 1: FAILED: most of the original's numbers are still there (1.1, 1.2, 10, 20, 100): change the inputs** (solver: n/a)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1.1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1.1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 6.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 11 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 1.2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 40 m/s and decelerates uniformly at 0.30 m/s^{2} for 100 s. On Fig. 1.2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] 1 straight line from (0,0) to (10,60) | 2 gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (11 – 6) ÷ 10 OR 5 ÷ 10 | A1: (a =) 0.50 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from the y-axis (any point) to any lower speed at 100 s | B1: line from (0,40) to (100,10)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (40 + 10) ÷ 2 OR 100 × 10 + ½ (100 × 30) OR 4000 – ½ × 0.30 × 100^{2} | A1: 2500 m
```
changed: constant speed 5.0 m/s -> 6.0 m/s (line to (10,60)); speed at 20 s 9.0 m/s -> 11 m/s (a = 0.50 m/s^2); initial speed 50 m/s -> 40 m/s; deceleration 0.35 m/s^2 -> 0.30 m/s^2 (final speed 10 m/s); distance 3300 m -> 2500 m
**Variant 2: FAILED: most of the original's numbers are still there (1.1, 1.2, 10, 20, 100): change the inputs** (solver: n/a)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1.1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1.1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 4.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 7.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 1.2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 30 m/s and decelerates uniformly at 0.18 m/s^{2} for 100 s. On Fig. 1.2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] 1 straight line from (0,0) to (10,40) | 2 gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (7 – 4) ÷ 10 OR 3 ÷ 10 | A1: (a =) 0.30 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from the y-axis (any point) to any lower speed at 100 s | B1: line from (0,30) to (100,12)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (30 + 12) ÷ 2 OR 100 × 12 + ½ (100 × 18) OR 3000 – ½ × 0.18 × 100^{2} | A1: 2100 m
```
changed: constant speed 5.0 m/s -> 4.0 m/s (line to (10,40)); speed at 20 s 9.0 m/s -> 7.0 m/s (a = 0.30 m/s^2); initial speed 50 m/s -> 30 m/s; deceleration 0.35 m/s^2 -> 0.18 m/s^2 (final speed 12 m/s); distance 3300 m -> 2100 m
**Variant 3: FAILED: part (b)(ii): the working '80 × (40 + 16) ÷ 2' is not a plain arithmetic expression** (solver: agree, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1.1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1.1, draw between time = 0 and time = 8 s, the graph for an object moving with a constant speed of 6.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 8 s and time = 16 s the object accelerates. The speed at time = 16 s is 10.0 m/s. Calculate the average acceleration between time = 8 s and time = 16 s.
(b) [0] Fig. 1.2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 40 m/s and decelerates uniformly at 0.30 m/s^{2} for 80 s. On Fig. 1.2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 80 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1: straight line from (0,0) to (8,48 m) (ends at 48 m at 8 s) ecf not needed; line must be straight and pass through origin | B1: gradient / slope (of the distance-time graph); ignore 'steepness' alone
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (10.0 – 6.0) ÷ 8 OR 4.0 ÷ 8 | A1: 0.50 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from any point on the y-axis to any lower speed at 80 s | B1: line from (0,40) to (80,16)
(b)(ii) [3] C1: uses area under the graph OR average speed × time OR s = ut + ½at^2 OR v^2 = u^2 + 2as (final speed 40 – 0.30 × 80 = 16 m/s) | C1: 80 × (40 + 16) ÷ 2 OR 80 × 16 + ½ × 80 × 24 OR 40 × 80 – ½ × 0.30 × 80^2 (= 3200 – 960) | A1: 2240 m (accept 2.24 × 10^3 m)
```
changed: constant speed 5.0 m/s -> 6.0 m/s; first interval 0-10 s -> 0-8 s; acceleration interval 10-20 s -> 8-16 s; final speed 9.0 m/s -> 10.0 m/s; initial speed 50 m/s -> 40 m/s; deceleration 0.35 -> 0.30 m/s^{2}; time 100 s -> 80 s; axes rescaled; answers: 0.50 m/s^{2}, 2240 m
notes: check: the mark scheme was corrected after review ((a)(i): the line ends at (8,48) but the speed 6.0 m/s gives 6.0 × 8 = 48, which is correct. (b)(ii): 80 × 56 ÷ 2 = 2240...)
**Variant 4: FAILED: the mark scheme is still wrong after one repair: (a)(ii): the scheme uses (8.0 – 4.0) ÷ 8, but the speed at 12 s is 4.0 m/s so this is right: 4/8 = 0.50 OK. (b)(i): final speed 60 - 0.40×120 = 12 m/s OK....** (solver: concern, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1.1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1.1, draw between time = 0 and time = 12 s, the graph for an object moving with a constant speed of 4.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 12 s and time = 20 s the object accelerates. The speed at time = 20 s is 8.0 m/s. Calculate the average acceleration between time = 12 s and time = 20 s.
(b) [0] Fig. 1.2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 60 m/s and decelerates uniformly at 0.40 m/s^{2} for 120 s. On Fig. 1.2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 120 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1: straight line from (0,0) to (12,48) | B1: gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (8.0 – 4.0) ÷ 8 OR 4.0 ÷ 8 | A1: 0.50 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from any point on the y-axis to any lower speed at 120 s | B1: line from (0,60) to (120,12)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 120 × (60 + 12) ÷ 2 OR 120 × 12 + ½ (120 × 48) OR 7200 – ½ × 0.40 × 120^{2} | A1: 4320 m
```
changed: constant speed 5.0 m/s -> 4.0 m/s; first interval 0-10 s -> 0-12 s; acceleration interval 10-20 s -> 12-20 s; final speed 9.0 m/s -> 8.0 m/s; initial speed 50 m/s -> 60 m/s; deceleration 0.35 -> 0.40 m/s^{2}; time 100 s -> 120 s; axes rescaled; answers: 0.50 m/s^{2}, 4320 m
notes: check: the solver raised a concern: The graph grids in Fig. 1.1 and 1.2 are not visible (the axes' scales are not given), so the graphs can only be described rather than drawn.; check: Part (a)(ii) uses a 8 s interval (12 s to 20 s) and the graph for (b)(i) has a 120 s axis which may exceed the original grid, so the teacher should check the grid scales.; check: the mark scheme was corrected after review ((a)(ii): the scheme gives (8.0 – 4.0) ÷ 8 = 0.50 m/s^2, which is correct arithmetic. The scheme is correct for the...)
**Variant 5: FAILED: the mark scheme is still wrong after one repair: (b)(i): 45 - 0.25×140 = 45 - 35 = 10 OK. (b)(ii): 140×55/2 = 3850 OK; 140×10 + ½×140×35 = 1400+2450 = 3850 OK; 6300 - ½×0.25×19600 = 6300-2450 = 3850 OK....** (solver: agree, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1.1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1.1, draw between time = 0 and time = 6 s, the graph for an object moving with a constant speed of 7.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 6 s and time = 14 s the object accelerates. The speed at time = 14 s is 13.0 m/s. Calculate the average acceleration between time = 6 s and time = 14 s.
(b) [0] Fig. 1.2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 45 m/s and decelerates uniformly at 0.25 m/s^{2} for 140 s. On Fig. 1.2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 140 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1: straight line from (0,0) to (6,42) | B1: gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (13.0 – 7.0) ÷ 8 OR 6.0 ÷ 8 | A1: 0.75 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from any point on the y-axis to any lower speed at 140 s | B1: line from (0,45) to (140,10)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 140 × (45 + 10) ÷ 2 OR 140 × 10 + ½ (140 × 35) OR 6300 – ½ × 0.25 × 140^{2} | A1: 3850 m
```
changed: constant speed 5.0 m/s -> 7.0 m/s; first interval 0-10 s -> 0-6 s; acceleration interval 10-20 s -> 6-14 s; final speed 9.0 m/s -> 13.0 m/s; initial speed 50 m/s -> 45 m/s; deceleration 0.35 -> 0.25 m/s^{2}; time 100 s -> 140 s; axes rescaled; answers: 0.75 m/s^{2}, 3850 m
notes: check: Axis scales (time to 140 s, speed up to 45 m/s) differ from the original grid, so check the grids provided.; check: the mark scheme was corrected after review ((b)(ii): 45 – 0.25 × 140 = 10, so the final speed is 10 m/s, which is correct. Area = 140 × 55 ÷ 2 = 3850 m, correct....)

### numbers p4-46 (applicable: True, control right: True, 7 calls, $0.134)
**Original**
```
A ship sails in a straight line between two ports.
Fig. 1.1 shows the speed–time graph of the ship for the first 100 minutes of its journey between the two ports.
[figure] Speed–time graph. y-axis: speed / m/s, from 0 to 20 with labels at 0, 5, 10, 15, 20. x-axis: time / min, from 0 to 100 with labels at 0, 20, 40, 60, 80, 100. Th
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 42 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0087 m/s^2. The total mass of the ship and its passengers is 2.3 × 10^7 kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] 0.0069 m/s^2 (A2) | (acceleration =) gradient of graph or Δv/Δt in any form OR (15 – 7.5)/((60 – 42)60) (C1)
(b) [3] 48 000 m or 48 km (A3) | area under graph (C1) | 1/2(18×7.5×60) + (7.5×18×60) + (15×40×60) (C1)
(c)(i) [2] (force =) 2.0 × 10^5 N (A2) | (F =) ma OR 2.3 × 10^7 × 0.0087 in any form (C1)
(c)(ii) [1] there is a backward / drag force OR water resistance (B1)
```
**Variant 1: FAILED: the blind solver lost marks on calculation part (a)** (solver: disagree, blind score 7/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1.1 shows the speed–time graph of the ship for the first 100 minutes of its journey between the two ports.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 15), crosses at (0, 0); (20, 1); (36, 4); (40, 6); (50, 12); (60, 12); (80, 12); (100, 12), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 36 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0064 m/s^{2}. The total mass of the ship and its passengers is 1.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] (acceleration =) gradient of graph or change in speed / change in time in any form OR (12 – 4)/((50 – 36) × 60) (C1) | 0.0095 m/s^{2} (A1)
(b) [3] area under graph (C1) | 1/2(14 × 4 × 60) + (4 × 14 × 60) + (12 × 50 × 60) in any form (C1) | 43 000 m or 43 km (accept 42 700 m) (A1)
(c) [0] 
(c)(i) [2] (F =) ma OR 1.8 × 10^{7} × 0.0064 in any form (C1) | (force =) 1.2 × 10^{5} N (accept 115 200 N) (A1)
(c)(ii) [1] there is a backward / drag force OR water resistance (B1)
```
changed: speed plateau 15 m/s -> 12 m/s, reached at 50 min instead of 60 min; start time for (a) and (b) 42 min -> 36 min, speed there 7.5 m/s -> 4 m/s; graph points re-drawn accordingly; acceleration in (c) 0.0087 -> 0.0064 m/s^2; mass 2.3 × 10^7 -> 1.8 × 10^7 kg
**Variant 2: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1.1 shows the speed–time graph of the ship for the first 100 minutes of its journey between the two ports.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (20, 2); (40, 5); (54, 10); (70, 18); (80, 18); (100, 18), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 54 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0052 m/s^{2}. The total mass of the ship and its passengers is 2.9 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] (acceleration =) gradient of graph or change in speed / change in time in any form OR (18 – 10)/((70 – 54) × 60) (C1) | 0.0083 m/s^{2} (A1)
(b) [3] area under graph (C1) | 1/2(16 × 8 × 60) + (10 × 16 × 60) + (18 × 30 × 60) in any form (C1) | 46 000 m or 46 km (accept 45 800 m) (A1)
(c) [0] 
(c)(i) [2] (F =) ma OR 2.9 × 10^{7} × 0.0052 in any form (C1) | (force =) 1.5 × 10^{5} N (accept 150 800 N) (A1)
(c)(ii) [1] there is a backward / drag force OR water resistance (B1)
```
changed: speed plateau 15 m/s -> 18 m/s, reached at 70 min instead of 60 min; start time for (a) and (b) 42 min -> 54 min, speed there 7.5 m/s -> 10 m/s; graph points re-drawn accordingly; acceleration in (c) 0.0087 -> 0.0052 m/s^2; mass 2.3 × 10^7 -> 2.9 × 10^7 kg
notes: check: judged easier than the original (In (b) the start time of 54 min is a plotted point (10 m/s), so students do not have to read a speed off the curve as they do at 42 min in...)
![alternatives-figures-pilot-images/physics-p4-p4-46-numbers-2-q1.png](alternatives-figures-pilot-images/physics-p4-p4-46-numbers-2-q1.png)
![alternatives-figures-pilot-images/physics-p4-p4-46-numbers-2-q2.png](alternatives-figures-pilot-images/physics-p4-p4-46-numbers-2-q2.png)
![alternatives-figures-pilot-images/physics-p4-p4-46-numbers-2-ms1.png](alternatives-figures-pilot-images/physics-p4-p4-46-numbers-2-ms1.png)
**Variant 3: FAILED: the points of Fig. 1 are not on a straight line, but the line is 'straight'** (solver: n/a)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1.1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. The graph is made of straight lines joining the plotted points. The ship's speed is 8 m/s at 40 minutes and 18 m/s at 60 minutes, and the graph is a straight line between these two times.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (20, 2); (40, 8); (60, 18); (100, 18), line: straight
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 44 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.012 m/s^{2}. The total mass of the ship and its passengers is 1.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph OR change in speed / change in time, in any form, OR (18 - 8)/((60 - 40) × 60), with the steepest part (40 min to 60 min) used | A1: 0.0083 m/s^{2} (accept 8.3 × 10^{-3}; 0.00833)
(b) [3] C1: distance = area under graph (between 44 min and 100 min) | C1: 1/2 × (10 + 18) × 16 × 60 + 18 × 40 × 60 (speed at 44 min = 10 m/s; times converted to seconds) | A1: 56 600 m or 57 km (56 640 m; accept 56.6 km)
(c) [0] 
(c)(i) [2] C1: F = ma OR 1.8 × 10^{7} × 0.012 in any form | A1: 2.2 × 10^{5} N (accept 2.16 × 10^{5} N, 216 000 N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship) OR friction
```
changed: speed at 20 min 1 m/s -> 2 m/s; speed at 40 min 7 m/s -> 8 m/s; top speed 15 m/s -> 18 m/s; graph drawn as straight lines joining points, with the 40 min to 60 min section stated to be straight so the maximum acceleration can be calculated unambiguously; start time in (b) 42 min -> 44 min; acceleration in (c) 0.0087 -> 0.012 m/s^{2}; mass 2.3 × 10^{7} -> 1.8 × 10^{7} kg
**Variant 4: FAILED: the points of Fig. 1 are not on a straight line, but the line is 'straight'** (solver: n/a)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1.1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. The graph is made of straight lines joining the plotted points. The ship's speed is 3 m/s at 40 minutes and 12 m/s at 60 minutes, and the graph is a straight line between these two times.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 15), crosses at (0, 0); (20, 0.5); (40, 3); (60, 12); (100, 12), line: straight
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 44 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0065 m/s^{2}. The total mass of the ship and its passengers is 2.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph OR change in speed / change in time, in any form, OR (12 - 3)/((60 - 40) × 60), with the steepest part (40 min to 60 min) used | A1: 0.0075 m/s^{2} (accept 7.5 × 10^{-3})
(b) [3] C1: distance = area under graph (between 44 min and 100 min) | C1: 1/2 × (4.8 + 12) × 16 × 60 + 12 × 40 × 60 (speed at 44 min = 4.8 m/s; times converted to seconds) | A1: 36 900 m or 37 km (36 864 m; accept 36.9 km)
(c) [0] 
(c)(i) [2] C1: F = ma OR 2.8 × 10^{7} × 0.0065 in any form | A1: 1.8 × 10^{5} N (accept 1.82 × 10^{5} N, 182 000 N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship) OR friction
```
changed: speed at 20 min 1 m/s -> 0.5 m/s; speed at 40 min 7 m/s -> 3 m/s; top speed 15 m/s -> 12 m/s; graph drawn as straight lines joining points, with the 40 min to 60 min section stated to be straight so the maximum acceleration can be calculated unambiguously; start time in (b) 42 min -> 44 min; acceleration in (c) 0.0087 -> 0.0065 m/s^{2}; mass 2.3 × 10^{7} -> 2.8 × 10^{7} kg

### numbers p4-92 (applicable: True, control right: False, 16 calls, $0.240)
**Original**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 3.2 s, the speed of the car is 13.0 m/s.
[figure] Blank graph grid for plotting speed against time. y-axis: speed m/s, labelled 0 to 14.0 in steps of 2.0. x-axis: t/s, labelled 0 to 16.0 in steps of 2.0. Fine g
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 13.0 m/s from t = 3.2 s to t = 12.0 s.
(b)(i) [2] Plot the speed–time graph for the car from t = 0 to t = 12.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 3.2 s.
(c) [4] The car decelerates from 13.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1350 kg. The car travels 13 m in 2.0 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 1.1 × 10^5 J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 13.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] 4.1 m/s^2 (A2) | (a =) (Δ)v/(Δ)t OR 13(.0)/3.2 (C1)
(a)(ii) [1] (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b)(i) [2] straight line joining (0,0) and (3.2,13.0) | horizontal line from 3.2 s to 12.0 s
(b)(ii) [2] 21 m (A2) | area under speed-time graph (between 0 s and 3.2 s) OR average velocity × time (C1)
(c) [4] (W =) F × d | F = ma OR F(Δ)t = mΔv | F = (1350 × 13) ÷ 2 OR 8775 (N) OR (F =) 1350 × 6.5 | W = 8775 × 13.0 (= 1.1 × 10^5 J) OR 114 075 (J)
(d) [2] any sensible suggestion that increases the stopping distance | explanation (to match suggestion)
```
**Variant 1: FAILED: the mark scheme is still wrong after one repair: (a)(i) 15.0/2.5 = 6.0 m/s^2 is correct. (b)(ii) 0.5 × 15.0 × 2.5 = 18.75 m, so 19 m is correct. (c) F = 1500 × 15/2.4 = 9375 N is correct, and 9375 × 18 = 168...** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 2.5 s, the speed of the car is 15.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 15.0 m/s from t = 2.5 s to t = 10.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 10.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 2.5 s.
(c) [4] The car decelerates from 15.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1500 kg. The car travels 18 m in 2.4 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 1.7 × 10^{5} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 15.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] (a =) (Δ)v/(Δ)t OR 15(.0)/2.5 (C1) | 6.0 m/s^{2} (A1)
(a)(ii) [1] (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] straight line joining (0,0) and (2.5,15.0) (B1) | horizontal line from 2.5 s to 10.0 s at 15.0 m/s (B1)
(b)(ii) [2] area under speed-time graph (between 0 s and 2.5 s) OR average speed × time OR 0.5 × 15.0 × 2.5 (C1) | 19 m (18.75 m) (A1)
(c) [4] (W =) F × d (B1) | F = ma OR F(Δ)t = mΔv (C1) | F = (1500 × 15.0) ÷ 2.4 OR 9375 (N) OR (F =) 1500 × 6.25 (A1) | W = 9375 × 18 = 168 750 (J) (≈ 1.7 × 10^{5} J) (A1)
(d) [2] any sensible suggestion that increases the stopping distance (e.g. wet / icy road, worn tyres or brakes) | explanation to match suggestion (e.g. less friction so smaller deceleration / braking force)
```
changed: speed 13.0 m/s -> 15.0 m/s; time to reach speed 3.2 s -> 2.5 s; end of constant-speed section 12.0 s -> 10.0 s; mass 1350 kg -> 1500 kg; deceleration distance 13 m -> 18 m; deceleration time 2.0 s -> 2.4 s; graph axes ranges adjusted (x to 12 s, y to 16 m/s); target work 1.1 × 10^{5} J -> 1.7 × 10^{5} J
notes: check: the mark scheme was corrected after review ((c): 1500 × 15.0 ÷ 2.4 = 9375 N is correct, and 9375 × 18 = 168 750 J ≈ 1.7 × 10^5 J, so the arithmetic checks....)
**Variant 2: FAILED: the mark scheme is still wrong after one repair: (a)(i) 11.0/5.0 = 2.2 m/s^2 is correct. (b)(ii) 0.5 × 11.0 × 5.0 = 27.5 m, so 28 m is correct. (c) F = 1100 × 11/4.0 = 3025 N and 1100 × 2.75 = 3025 are...** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 5.0 s, the speed of the car is 11.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 11.0 m/s from t = 5.0 s to t = 14.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 14.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 5.0 s.
(c) [4] The car decelerates from 11.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1100 kg. The car travels 22 m in 4.0 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 6.7 × 10^{4} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 11.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] (a =) (Δ)v/(Δ)t OR 11(.0)/5.0 (C1) | 2.2 m/s^{2} (A1)
(a)(ii) [1] (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] straight line joining (0,0) and (5.0,11.0) (B1) | horizontal line from 5.0 s to 14.0 s at 11.0 m/s (B1)
(b)(ii) [2] area under speed-time graph (between 0 s and 5.0 s) OR average speed × time OR 0.5 × 11.0 × 5.0 (C1) | 28 m (27.5 m) (A1)
(c) [4] (W =) F × d (B1) | F = ma OR F(Δ)t = mΔv (C1) | F = (1100 × 11.0) ÷ 4.0 OR 3025 (N) OR (F =) 1100 × 2.75 (A1) | W = 3025 × 22 = 66 550 (J) (≈ 6.7 × 10^{4} J) (A1)
(d) [2] Any sensible suggestion that reduces the deceleration, e.g. wet / icy / oily road, worn tyres, worn brakes (ignore 'driver tired' or longer reaction time, as the question is about the deceleration phase) | Matching explanation, e.g. less friction between tyres and road, so a smaller braking force, so a smaller deceleration, so it takes longer / a greater distance to stop from 11.0 m/s
```
changed: speed 13.0 m/s -> 11.0 m/s; time to reach speed 3.2 s -> 5.0 s; end of constant-speed section 12.0 s -> 14.0 s; mass 1350 kg -> 1100 kg; deceleration distance 13 m -> 22 m; deceleration time 2.0 s -> 4.0 s; graph axes ranges adjusted (x to 16 s, y to 12 m/s); target work 1.1 × 10^{5} J -> 6.7 × 10^{4} J
notes: check: Part (c) data are consistent: 11 m/s decelerating over 4.0 s covers 22 m (average speed 5.5 m/s).; check: the mark scheme was corrected after review ((c): F = 1100 × 11.0 ÷ 4.0 = 3025 N is correct, and 3025 × 22 = 66 550 J ≈ 6.7 × 10^4 J (6.655 × 10^4 rounds to 6.7 ×...)
**Variant 3: FAILED: the text contains '...': write everything out in full** (solver: n/a)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 3.6 s, the speed of the car is 16.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 16.0 m/s from t = 3.6 s to t = 14.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 14.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 3.6 s.
(c) [4] The car decelerates from 16.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1150 kg. The car travels 20 m in 2.5 s as it decelerates. Show that the work done by the car as it decelerates is approximately 1.5 × 10^{5} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 16.0 m/s to 0 m/s. The deceleration is constant. Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 16(.0)/3.6 | A1: 4.4 m/s^{2} (4.44...)
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0,0) and (3.6,16.0) | B1: horizontal line from 3.6 s to 14.0 s at 16.0 m/s
(b)(ii) [2] C1: area under speed–time graph (between 0 s and 3.6 s) OR average speed × time OR 0.5 × 16.0 × 3.6 | A1: 29 m (28.8 m)
(c) [4] C1: (W =) F × d / F = ma OR F(Δ)t = mΔv | C1: F = (1150 × 16.0) ÷ 2.5 OR (F =) 1150 × 6.4 | A1: 7360 (N) | A1: W = 7360 × 20 = 147 200 (J) (= 1.5 × 10^{5} J)
(d) [2] B1: any sensible suggestion that increases the stopping distance (e.g. wet / icy road OR worn tyres OR worn brakes) | B1: explanation to match the suggestion (e.g. less friction between tyres and road so deceleration is smaller)
```
changed: speed 13.0 m/s -> 16.0 m/s; time to reach speed 3.2 s -> 3.6 s; end of constant speed 12.0 s -> 14.0 s; mass 1350 kg -> 1150 kg; deceleration distance 13 m -> 20 m; deceleration time 2.0 s -> 2.5 s; grid y-axis to 18
**Variant 4: FAILED: the text contains '...': write everything out in full** (solver: n/a)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 2.8 s, the speed of the car is 11.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 11.0 m/s from t = 2.8 s to t = 10.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 10.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 2.8 s.
(c) [4] The car decelerates from 11.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1600 kg. The car travels 16.5 m in 3.0 s as it decelerates. Show that the work done by the car as it decelerates is approximately 9.7 × 10^{4} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 11.0 m/s to 0 m/s. The deceleration is constant. Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 11(.0)/2.8 | A1: 3.9 m/s^{2} (3.93...)
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0,0) and (2.8,11.0) | B1: horizontal line from 2.8 s to 10.0 s at 11.0 m/s
(b)(ii) [2] C1: area under speed–time graph (between 0 s and 2.8 s) OR average speed × time OR 0.5 × 11.0 × 2.8 | A1: 15 m (15.4 m)
(c) [4] C1: (W =) F × d / F = ma OR F(Δ)t = mΔv | C1: F = (1600 × 11.0) ÷ 3.0 OR (F =) 1600 × 3.67 | A1: 5870 (N) (5866.7 N) | A1: W = 5866.7 × 16.5 = 96 800 (J) (= 9.7 × 10^{4} J)
(d) [2] B1: any sensible suggestion that increases the stopping distance (e.g. wet / icy road OR worn tyres OR worn brakes) | B1: explanation to match the suggestion (e.g. less friction between tyres and road so deceleration is smaller)
```
changed: speed 13.0 m/s -> 11.0 m/s; time to reach speed 3.2 s -> 2.8 s; end of constant speed 12.0 s -> 10.0 s; mass 1350 kg -> 1600 kg; deceleration distance 13 m -> 16.5 m; deceleration time 2.0 s -> 3.0 s; grid axes to 14 s and 12 m/s
**Variant 5: FAILED: the mark scheme is still wrong after one repair: (a)(i): 9.0/2.5 = 3.6 m/s^2 is correct. (b)(ii): 0.5 × 9.0 × 2.5 = 11.25 m, which rounds to 11 m, correct. (c) is inconsistent with its own question: the data...** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 2.5 s, the speed of the car is 9.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 9.0 m/s from t = 2.5 s to t = 9.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 9.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 2.5 s.
(c) [4] The car decelerates from 9.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1800 kg. The car travels 18 m in 4.0 s as it decelerates. Show that the work done by the car as it decelerates is approximately 7.3 × 10^{4} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 9.0 m/s to 0 m/s. The deceleration is constant. Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 9(.0)/2.5 | A1: 3.6 m/s^{2}
(a)(ii) [1] B1: rate of change of velocity OR change in velocity per unit time (accept change in speed per unit time; ignore 'speeding up' alone)
(b) [0] 
(b)(i) [2] B1: straight line from (0, 0) to (2.5, 9.0), ruled and passing through the origin (accept within half a small square) | B1: horizontal line from (2.5, 9.0) to (9.0, 9.0), joined to the first line (ecf for a correct plot of the student's own first line)
(b)(ii) [2] C1: area under speed–time graph (between 0 s and 2.5 s) OR average speed × time OR 0.5 × 9.0 × 2.5 | A1: 11 m (11.25 m)
(c) [4] C1: (W =) F × d / F = ma OR F(Δ)t = mΔv | C1: F = (1800 × 9.0) ÷ 4.0 OR (F =) 1800 × 2.25 | A1: 4050 (N) | A1: W = 4050 × 18 = 72 900 (J) (= 7.3 × 10^{4} J)
(d) [2] B1: any sensible suggestion that increases the stopping distance (e.g. wet / icy road OR worn tyres OR worn brakes) | B1: explanation to match the suggestion (e.g. less friction between tyres and road so deceleration is smaller)
```
changed: speed 13.0 m/s -> 9.0 m/s; time to reach speed 3.2 s -> 2.5 s; end of constant speed 12.0 s -> 9.0 s; mass 1350 kg -> 1800 kg; deceleration distance 13 m -> 18 m; deceleration time 2.0 s -> 4.0 s; grid axes to 10 s and 10 m/s
notes: check: the mark scheme was corrected after review ((d) is fine. (c) is fine: F = 1800 × 9.0 / 4.0 = 4050 N; W = 4050 × 18 = 72 900 J ≈ 7.3 × 10^4 J. However, the question...)

### numbers p4-390 (applicable: True, control right: False, 8 calls, $0.105)
**Original**
```
[figure] Circuit diagram. A 6.0 V cell/battery is in the bottom wire. The left end of the battery connects up to a left-hand node. From that node a wire rises to an open
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 7.1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the value of R is 3.0 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 1.7 mA.

Calculate the charge that flows through the circuit in 300 s.
-- mark scheme --
(a) [1] Symbol of a resistor with an arrow/sliding contact pointing at the top of the resistor body, a wire leading to the arrow, and wires at both ends of the resistor (B1)
(b)(i) [2] 1.5 V (A2) | V_out / V_R = R_out / R OR V_R = 3 V_out (C1)
(b)(ii) [2] 0.51 C (A2) | I = Q / t OR (Q =) It OR 1.7 × 10^-3 × 300 (C1)
```
**Variant 1: FAILED: Fig. 1: the voltmeter is across 'R_out', which is not a labelled component in the circuit** (solver: n/a)
**Rewritten**
```
[figure] circuit: supply battery, in series resistor R_out 2.0 kΩ, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit. The cell has a voltage of 9.0 V. The fixed resistor R_out has a resistance of 2.0 kΩ and is in series with a variable resistor R. V_out is the potential difference across R_out.
(b)(i) [2] Calculate the value of V_out when the value of R is 4.0 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 2.4 mA. Calculate the charge that flows through the circuit in 250 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow/sliding contact pointing at the top of the resistor body, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R = R_out / R OR V_R = 2 V_out OR V_out = 9.0 × 2.0 / 6.0 | A1: 3.0 V
(b)(ii) [2] C1: I = Q / t OR (Q =) It OR 2.4 × 10^{-3} × 250 | A1: 0.60 C
```
changed: cell voltage 6.0 V -> 9.0 V; R_out 1.0 kΩ -> 2.0 kΩ; R 3.0 kΩ -> 4.0 kΩ; current 1.7 mA -> 2.4 mA; time 300 s -> 250 s; answers: V_out 3.0 V, charge 0.60 C
**Variant 2: FAILED: Fig. 1: the voltmeter is across 'R_out', which is not a labelled component in the circuit** (solver: n/a)
**Rewritten**
```
[figure] circuit: supply battery, in series resistor R_out 1.5 kΩ, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit. The cell has a voltage of 4.5 V. The fixed resistor R_out has a resistance of 1.5 kΩ and is in series with a variable resistor R. V_out is the potential difference across R_out.
(b)(i) [2] Calculate the value of V_out when the value of R is 6.0 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 2.1 mA. Calculate the charge that flows through the circuit in 400 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow/sliding contact pointing at the top of the resistor body, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R = R_out / R OR V_R = 4 V_out OR V_out = 4.5 × 1.5 / 7.5 | A1: 0.90 V
(b)(ii) [2] C1: I = Q / t OR (Q =) It OR 2.1 × 10^{-3} × 400 | A1: 0.84 C
```
changed: cell voltage 6.0 V -> 4.5 V; R_out 1.0 kΩ -> 1.5 kΩ; R 3.0 kΩ -> 6.0 kΩ; current 1.7 mA -> 2.1 mA; time 300 s -> 400 s; answers: V_out 0.90 V, charge 0.84 C
**Variant 3: OK** (solver: uncertain, blind score 5/5)
**Rewritten**
```
Fig. 1 shows a circuit containing a 9.0 V battery, a fixed resistor R1 of resistance 2.0 kΩ and a variable resistor R. The output potential difference V_out is measured across R1 by the voltmeter.
[figure] circuit: supply battery, in series resistor R1, variable resistor R, voltmeter across R1
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the resistance of R is 4.0 kΩ.
(b)(ii) [2] The resistance of R is adjusted until the current in the circuit is 2.4 mA. Calculate the charge that flows through the circuit in 250 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow/sliding contact pointing at the resistor body, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R1 = R1 / R_total OR V_out = 9.0 × 2.0 / 6.0 OR V_R1 = (1/3) × 9.0 | A1: 3.0 V
(b)(ii) [2] C1: Q = I t OR 2.4 × 10^-3 × 250 | A1: 0.60 C
```
changed: battery 6.0 V -> 9.0 V; R_out 1.0 kΩ -> 2.0 kΩ (labelled R1 so the voltmeter can be drawn across it); R 3.0 kΩ -> 4.0 kΩ; current 1.7 mA -> 2.4 mA; time 300 s -> 250 s
notes: check: The original has V_out taken between the two open terminals, across R_out with R in series. The variants describe a voltmeter across R1, which is equivalent.
![alternatives-figures-pilot-images/physics-p4-p4-390-numbers-3-q1.png](alternatives-figures-pilot-images/physics-p4-p4-390-numbers-3-q1.png)
![alternatives-figures-pilot-images/physics-p4-p4-390-numbers-3-ms1.png](alternatives-figures-pilot-images/physics-p4-p4-390-numbers-3-ms1.png)
**Variant 4: OK** (solver: uncertain, blind score 5/5)
**Rewritten**
```
Fig. 1 shows a circuit containing a 12 V battery, a fixed resistor R1 of resistance 1.5 kΩ and a variable resistor R. The output potential difference V_out is measured across R1 by the voltmeter.
[figure] circuit: supply battery, in series resistor R1, variable resistor R, voltmeter across R1
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the resistance of R is 3.5 kΩ.
(b)(ii) [2] The resistance of R is adjusted until the current in the circuit is 2.2 mA. Calculate the charge that flows through the circuit in 200 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow/sliding contact pointing at the resistor body, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R1 = R1 / R_total OR V_out = 12 × 1.5 / 5.0 | A1: 3.6 V
(b)(ii) [2] C1: Q = I t OR 2.2 × 10^-3 × 200 | A1: 0.44 C
```
changed: battery 6.0 V -> 12 V; R_out 1.0 kΩ -> 1.5 kΩ (labelled R1 so the voltmeter can be drawn across it); R 3.0 kΩ -> 3.5 kΩ; current 1.7 mA -> 2.2 mA; time 300 s -> 200 s
notes: check: The original has V_out taken between the two open terminals, across R_out with R in series. The variants describe a voltmeter across R1, which is equivalent.
![alternatives-figures-pilot-images/physics-p4-p4-390-numbers-4-q1.png](alternatives-figures-pilot-images/physics-p4-p4-390-numbers-4-q1.png)
![alternatives-figures-pilot-images/physics-p4-p4-390-numbers-4-ms1.png](alternatives-figures-pilot-images/physics-p4-p4-390-numbers-4-ms1.png)
**Variant 5: FAILED: not needed (enough variants already)** (solver: uncertain, blind score 5/5)
**Rewritten**
```
Fig. 1 shows a circuit containing a 4.5 V battery, a fixed resistor R1 of resistance 0.80 kΩ and a variable resistor R. The output potential difference V_out is measured across R1 by the voltmeter.
[figure] circuit: supply battery, in series resistor R1, variable resistor R, voltmeter across R1
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the resistance of R is 1.2 kΩ.
(b)(ii) [2] The resistance of R is adjusted until the current in the circuit is 1.3 mA. Calculate the charge that flows through the circuit in 400 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow/sliding contact pointing at the resistor body, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R1 = R1 / R_total OR V_out = 4.5 × 0.80 / 2.0 | A1: 1.8 V
(b)(ii) [2] C1: Q = I t OR 1.3 × 10^-3 × 400 | A1: 0.52 C
```
changed: battery 6.0 V -> 4.5 V; R_out 1.0 kΩ -> 0.80 kΩ (labelled R1 so the voltmeter can be drawn across it); R 3.0 kΩ -> 1.2 kΩ; current 1.7 mA -> 1.3 mA; time 300 s -> 400 s
notes: check: The original has V_out taken between the two open terminals, across R_out with R in series. The variants describe a voltmeter across R1, which is equivalent.

### numbers p4-404 (applicable: True, control right: None, 2 calls, $0.080)
**Original**
```
[figure] Circuit diagram: a battery on the left side and, in series on the right side, component X (a resistor symbol with two arrows pointing at it, shown as light fall
(a) [0] Fig. 8.1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 8.1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 12 V.
Component Y has a resistance of 400 Ω.
In a brightly lit room, the resistance of component X is 350 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii)1 [2] 0.016 A | (I =) V/R in any form or 12/400 or 12/350 or 12/750 OR (R_total = R1 + R2 =) 750 (Ω)
(a)(iii)2 [1] 6.4 V
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
**Variant 1: FAILED: the text refers to Fig. 8, which is not given** (solver: n/a)
**Rewritten**
```
[figure] circuit: supply battery, in series LDR X, resistor Y
(a) [0] Fig. 8.1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 8.1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 9.0 V.
Component Y has a resistance of 500 Ω.
In a brightly lit room, the resistance of component X is 400 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter (circle with V) connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 9.0/500 or 9.0/400 or 9.0/900 OR (R_total = R1 + R2 =) 900 (Ω) | A1: 0.010 A
(a)(iii)2 [1] 5.0 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 9.0 V; resistance of Y 400 ohm -> 500 ohm; resistance of X (bright) 350 ohm -> 400 ohm; current 0.016 A -> 0.010 A; p.d. across Y 6.4 V -> 5.0 V
**Variant 2: FAILED: the text refers to Fig. 8, which is not given** (solver: n/a)
**Rewritten**
```
[figure] circuit: supply battery, in series LDR X, resistor Y
(a) [0] Fig. 8.1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 8.1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 6.0 V.
Component Y has a resistance of 240 Ω.
In a brightly lit room, the resistance of component X is 160 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter (circle with V) connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 6.0/240 or 6.0/160 or 6.0/400 OR (R_total = R1 + R2 =) 400 (Ω) | A1: 0.015 A
(a)(iii)2 [1] 3.6 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 6.0 V; resistance of Y 400 ohm -> 240 ohm; resistance of X (bright) 350 ohm -> 160 ohm; current 0.016 A -> 0.015 A; p.d. across Y 6.4 V -> 3.6 V
**Variant 3: FAILED: Fig. 1: unknown circuit component 'light-dependent resistor X' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell)** (solver: n/a)
**Rewritten**
```
[figure] circuit: supply battery, in series light-dependent resistor X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter. On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 9.0 V. Component Y has a resistance of 600 Ω. In a brightly lit room, the resistance of component X is 300 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large. State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 9.0/600 or 9.0/300 or 9.0/900 OR (R_total = R1 + R2 =) 900 (Ω) | A1: 0.010 A
(a)(iii)2 [1] 6.0 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic night light
```
changed: e.m.f. 12 V -> 9.0 V; resistance of Y 400 Ω -> 600 Ω; resistance of X in bright light 350 Ω -> 300 Ω; answers now 0.010 A and 6.0 V
**Variant 4: FAILED: Fig. 1: unknown circuit component 'light-dependent resistor X' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell)** (solver: n/a)
**Rewritten**
```
[figure] circuit: supply battery, in series light-dependent resistor X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter. On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 6.0 V. Component Y has a resistance of 200 Ω. In a brightly lit room, the resistance of component X is 100 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large. State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 6.0/200 or 6.0/100 or 6.0/300 OR (R_total = R1 + R2 =) 300 (Ω) | A1: 0.020 A
(a)(iii)2 [1] 4.0 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic night light
```
changed: e.m.f. 12 V -> 6.0 V; resistance of Y 400 Ω -> 200 Ω; resistance of X in bright light 350 Ω -> 100 Ω; answers now 0.020 A and 4.0 V
**Variant 5: FAILED: Fig. 1: unknown circuit component 'light-dependent resistor X' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell)** (solver: n/a)
**Rewritten**
```
[figure] circuit: supply battery, in series light-dependent resistor X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter. On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 3.0 V. Component Y has a resistance of 120 Ω. In a brightly lit room, the resistance of component X is 80 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large. State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 3.0/120 or 3.0/80 or 3.0/200 OR (R_total = R1 + R2 =) 200 (Ω) | A1: 0.015 A
(a)(iii)2 [1] 1.8 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic night light
```
changed: e.m.f. 12 V -> 3.0 V; resistance of Y 400 Ω -> 120 Ω; resistance of X in bright light 350 Ω -> 80 Ω; answers now 0.015 A and 1.8 V

### numbers p4-417 (applicable: False, control right: None, 1 calls, $0.005)
**Original**
```
Fig. 9.1 shows current-potential difference (p.d.) graphs for a resistor and for a thermistor.
component | resistance increases | resistance is constant | resistance decreases
resistor |  |  | 
thermistor |  |  | 
[figure] Graph of current/A (vertical axis, 0 to 6.0, labelled at 0, 2.0, 4.0, 6.0) against p.d./V (horizontal axis, 0 to 8.0, labelled at 0, 2.0, 4.0, 6.0, 8.0). The li
(a) [2] Calculate the resistance of the thermistor when the p.d. across it is 7.0 V.
(b) [2] In Table 9.1, tick the boxes that indicate the effect on the resistances of the resistor and of the thermistor when the p.d. across them is increased from 0 to 7.0 V.
(c) [0] The thermistor and the resistor are connected in parallel to a 7.0 V supply.

Calculate:
(c)(i) [2] the current from the supply
(c)(ii) [2] the energy transferred from the supply in 5.0 minutes.
-- mark scheme --
(a) [2] C1: I = V/R in any form OR (R=) V/I OR 7.0 / 4.6 | A1: 1.5 Ω
(b) [2] B1: Resistor: resistance is constant | B1: Thermistor: resistance decreases
(c)(i) [2] C1: 4.6 + 4.6 | A1: 9.2 A | OR C1: Combined resistance = (1.52^2 / (1.52 + 1.52) = ) 0.76 Ω | A1: (I = ) 7.0 / 0.76 = 9.2 A
(c)(ii) [2] C1: (E =) IVt OR in words OR 9.2 × 7 × 5 × 60 | A1: 19000 J
```
Not applicable: The question relies on one graph showing two different lines (a straight resistor line and a thermistor curve) that cross at a point, and the available graph figure can only draw a single plotted seri

### numbers p4-428 (applicable: True, control right: True, 14 calls, $0.174)
**Original**
```
Fig. 9.1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] Graph of current/A (y-axis, 0 to 0.80, labelled at 0, 0.20, 0.40, 0.60, 0.80) against p.d./V (x-axis, 0 to 9, labelled at 0, 2.0, 4.0, 6.0, 8.0). The line start
[figure] Circuit diagram: a power supply (shown with a gap/switch at the top) connected to five filament lamps in parallel, each lamp in its own branch between the left 
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 8.0 V.

Calculate, for normal brightness,
(b)(i) [3] the resistance of the lamp,
(b)(ii) [2] the power of the lamp.
(c) [0] Five of these lamps, operating at normal brightness, are connected in parallel to a power supply.

Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a)(i) [1] Resistance constant
(a)(ii) [1] Resistance increases
(b)(i) [3] I = V/R in any form OR (R=) V/I | 8.0/0.72 | 11 Ω
(b)(ii) [2] (P =) IV OR 0.72 × 8.0 | 5.8 W | OR I^2R OR 0.72^2 × candidate's (b)(i) OR V^2/R OR 8^2 / candidate's (b)(i) | 5.7 W or 5.8 W (dependent on exact data used)
(c)(i) [1] 8.0 V
(c)(ii) [1] (5 × 0.72 =) 3.6 A
```
**Variant 1: OK** (solver: agree, blind score 8/9)
**Rewritten**
```
Fig. 1.1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (1, 0.2); (2, 0.32); (4, 0.44); (5, 0.48); (6, 0.5); (8, 0.56); (9, 0.58), line: curv
[figure] circuit: supply dc, in series switch, parallel branches [['lamp'], ['lamp'], ['lamp'], ['lamp']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 6.0 V.

Calculate, for normal brightness,
(b)(i) [3] the resistance of the lamp,
(b)(ii) [2] the power of the lamp.
(c) [0] Four of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 1.2.

Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: Resistance constant
(a)(ii) [1] B1: Resistance increases
(b) [0] 
(b)(i) [3] C1: Reads current 0.50 A at 6.0 V from the graph | C1: R = V/I in any form OR 6.0/0.50 | A1: 12 Ω
(b)(ii) [2] C1: P = IV OR 0.50 × 6.0 OR I^{2}R OR V^{2}/R (ecf from (b)(i)) | A1: 3.0 W
(c) [0] 
(c)(i) [1] B1: 6.0 V
(c)(ii) [1] B1: (4 × 0.50 =) 2.0 A
```
changed: normal p.d. 8.0 V -> 6.0 V; current at normal brightness 0.72 A -> 0.50 A; all graph points lowered (e.g. 0.40 A at 2.0 V -> 0.32 A; 0.25 A at 1.0 V -> 0.20 A); number of lamps 5 -> 4; answers: R 11 Ω -> 12 Ω, P 5.8 W -> 3.0 W, e.m.f. 8.0 V -> 6.0 V, current 3.6 A -> 2.0 A
notes: check: Graph data differ, so the line is not 'almost straight up' to 1 V in the same way, but the constant-then-increasing resistance still holds. The text also refers to Fig. 1.2 while the circuit is...
![alternatives-figures-pilot-images/physics-p4-p4-428-numbers-1-q1.png](alternatives-figures-pilot-images/physics-p4-p4-428-numbers-1-q1.png)
![alternatives-figures-pilot-images/physics-p4-p4-428-numbers-1-q2.png](alternatives-figures-pilot-images/physics-p4-p4-428-numbers-1-q2.png)
![alternatives-figures-pilot-images/physics-p4-p4-428-numbers-1-ms1.png](alternatives-figures-pilot-images/physics-p4-p4-428-numbers-1-ms1.png)
**Variant 2: FAILED: Fig. 2: keep the circuit small: at most 5 series components, 4 branches of up to 3 components** (solver: n/a)
**Rewritten**
```
Fig. 1.1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (1, 0.18); (2, 0.28); (3, 0.34); (4, 0.37); (5, 0.4); (6, 0.43); (8, 0.47), line: cur
[figure] circuit: supply dc, in series switch, parallel branches [['lamp'], ['lamp'], ['lamp'], ['lamp'], ['lamp'], ['lamp']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 5.0 V.

Calculate, for normal brightness,
(b)(i) [3] the resistance of the lamp,
(b)(ii) [2] the power of the lamp.
(c) [0] Six of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 1.2.

Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: Resistance constant
(a)(ii) [1] B1: Resistance increases
(b) [0] 
(b)(i) [3] C1: Reads current 0.40 A at 5.0 V from the graph | C1: R = V/I in any form OR 5.0/0.40 | A1: 12.5 Ω (accept 13 Ω)
(b)(ii) [2] C1: P = IV OR 0.40 × 5.0 OR I^{2}R OR V^{2}/R (ecf from (b)(i)) | A1: 2.0 W
(c) [0] 
(c)(i) [1] B1: 5.0 V
(c)(ii) [1] B1: (6 × 0.40 =) 2.4 A
```
changed: normal p.d. 8.0 V -> 5.0 V; current at normal brightness 0.72 A -> 0.40 A; all graph points changed (e.g. 0.54 A at 4.0 V -> 0.37 A; 0.25 A at 1.0 V -> 0.18 A); number of lamps 5 -> 6; answers: R 11 Ω -> 12.5 Ω, P 5.8 W -> 2.0 W, e.m.f. 8.0 V -> 5.0 V, current 3.6 A -> 2.4 A
**Variant 3: FAILED: the mark scheme is still wrong after one repair: (b)(ii) The accepted alternative '3.7 W if using 6.7 Ω' is wrong: 5.0²/6.7 = 3.73 W, which rounds to 3.7 W, so it is valid, but 0.75² × 6.7 = 3.77 W gives 3.8...** (solver: agree, blind score 9/9)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp. Fig. 2 shows a circuit with several of these lamps connected in parallel to a power supply.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 1), crosses at (0, 0); (0.5, 0.15); (1, 0.3); (2, 0.46); (3, 0.58); (4, 0.67); (5, 0.75); (6, 0.81); (8, 0.9);
[figure] circuit: supply dc, in series switch, parallel branches [['lamp'], ['lamp'], ['lamp'], ['lamp']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 5.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Four of these lamps, operating at normal brightness, are connected in parallel to a power supply as shown in Fig. 2.
(c)(i) [1] Determine the electromotive force (e.m.f.) of the power supply.
(c)(ii) [1] Determine the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 Reads current 0.75 A at 5.0 V from the graph | C1 R = V/I in any form, or 5.0/0.75 | A1 6.7 Ω (6.67)
(b)(ii) [2] C1 P = IV OR 0.75 × 5.0 OR I^{2}R OR V^{2}/R (ecf from (b)(i)) | A1 3.75 W or 3.8 W (accept 3.7 W if using 6.7 Ω)
(c) [0] 
(c)(i) [1] B1 5.0 V
(c)(ii) [1] B1 (4 × 0.75 =) 3.0 A
```
changed: graph points raised: e.g. current at 1.0 V 0.25 A -> 0.30 A, at 5.0 V 0.60 A -> 0.75 A; normal p.d. 8.0 V -> 5.0 V (current 0.72 A -> 0.75 A); number of lamps 5 -> 4; answers recalculated: R 6.7 ohm, P 3.75 W, e.m.f. 5.0 V, I 3.0 A
notes: check: In the graph the curve already bends noticeably between 0 and 1 V (0.15 A at 0.5 V, 0.3 A at 1 V), so the 'constant resistance' answer for (a)(i) is fine, but the data point at 5.0 V (0.75 A) is read...; check: the mark scheme was corrected after review ((b)(ii): 0.75 × 5.0 = 3.75 W, and 3.8 W is a fair rounding. With 6.7 Ω, 0.75² × 6.7 = 3.77 W and 25/6.7 = 3.73 W, so...)
**Variant 4: FAILED: part (b)(ii): the working 'P = IV = 0.58 × 6.0 = 3.48 W' is not a plain arithmetic expression; part (b)(ii): the working 'P = IV = 0.58 × 6.0 = 3.48 W' is not a plain arithmetic expression** (solver: agree, blind score 9/9)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp. Fig. 2 shows a circuit with several of these lamps connected in parallel to a power supply.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.12); (1, 0.24); (2, 0.36); (3, 0.44); (4, 0.5); (6, 0.58); (7, 0.62); (8, 0.6
[figure] circuit: supply dc, in series switch, parallel branches [['lamp'], ['lamp'], ['lamp']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 6.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Three of these lamps, operating at normal brightness, are connected in parallel to a power supply as shown in Fig. 2.
(c)(i) [1] Determine the electromotive force (e.m.f.) of the power supply.
(c)(ii) [1] Determine the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 Reads current 0.58 A at 6.0 V from the graph | C1 R = V/I in any form, or 6.0/0.58 | A1 10 Ω (10.3)
(b)(ii) [2] C1 P = IV OR 0.58 × 6.0 OR I^{2}R OR V^{2}/R (ecf from (b)(i)) | A1 3.5 W (3.48) (accept 3.6 W if using V^{2}/R with 10 Ω; accept 3.4 W if using I^{2}R with 10 Ω; ecf from (b)(i))
(c) [0] 
(c)(i) [1] B1 6.0 V
(c)(ii) [1] B1 (3 × 0.58 =) 1.7 A (1.74)
```
changed: graph points lowered: e.g. current at 1.0 V 0.25 A -> 0.24 A, at 8.0 V 0.72 A -> 0.65 A; normal p.d. 8.0 V -> 6.0 V (current 0.58 A); number of lamps 5 -> 3; answers recalculated: R 10 ohm, P 3.5 W, e.m.f. 6.0 V, I 1.7 A
notes: check: The graph has no plotted point at 5 V, but the 6.0 V point is given, so the reading is straightforward. The graph in (a)(i) is not obviously linear between 0 and 1 V, but the gradient is constant...; check: the mark scheme was corrected after review ((b)(i): 6.0/0.58 = 10.34 Ω, so 10 Ω is fine. (b)(ii): 0.58 × 6.0 = 3.48 W, so 3.5 W is correct. Using 10 Ω gives 0.58²...)

### numbers p4-456 (applicable: False, control right: None, 1 calls, $0.005)
**Original**
```
[figure] Circuit diagram of a battery connected to a solenoid. The battery is on the left, labelled 'battery'. A wire runs from the top of the battery across the top to 
(a) [3] Fig. 11.1 shows a solenoid connected to a battery. On Fig. 11.1, draw the pattern of the magnetic field inside and around the solenoid. Indicate the direction of the magnetic field with an arrow.
(b) [2] Electrical power is transmitted at a voltage of 400 kV. A transformer reduces the voltage to 33 kV for use by heavy industry in large factories. The number of turns on the primary coil of the transformer is 11 000. Calculate the number of turns on the secondary coil of the transformer.
-- mark scheme --
(a) [3] B1: at least one line on the left and one line on the right, outside coil AND curved back over the top and under the base of the coil, towards the central core of the coil | B1: at least two (straight vertical) lines inside coil | B1: direction of arrow correct on at least one line and none wrong | Diagram: closed loops on the left and right outside the coil, with straight vertical lines inside the coil. The arrow inside points down and the arrows outside point up.
(b) [2] A2: 910 | C1: NP / NS = VP / VS OR (NS =) (VS / VP) x NP OR (NS =) 11000 x 33 000 / 400 000 OR (NS =) 11000 x 33 / 400
```
Not applicable: Part (a) is a drawing of the magnetic field on a solenoid diagram, which cannot be drawn from the available figure kinds and has no numbers to change, so only part (b) could be varied.

### numbers p4-598 (applicable: True, control right: None, 2 calls, $0.067)
**Original**
```
A car travels at a speed of 20 m/s. The driver applies the brakes when he sees a red traffic light.
Fig. 1.1 shows the speed–time graph for the car.
[figure] Speed-time graph. y-axis: speed / m/s, scale 0 to 25 with labels at 0, 5, 10, 15, 20, 25. x-axis: time / s, scale 0 to 5 with labels at 0, 1, 2, 3, 4, 5. Grid b
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 4.0 s.
(c) [3] Calculate the deceleration of the car between time = 0.5 s and time = 4.0 s.
-- mark scheme --
(a) [1] 11.5 m / s
(b) [3] 45 m | (distance =) area under graph OR 1/2 bh (+ bh) | {0.5 × 20} + 1/2 {20 × 3.5} OR {10 + 35} OR [{0.5 + 4} ÷ 2] × 20
(c) [3] 5.7 m / s^2 | (deceleration =) (Δ)v ÷ Δt OR deceleration = gradient | (0 –) 20 ÷ {4(.0) - 0.5} OR 20 ÷ 3.5
```
**Variant 1: FAILED: Fig. 1 is a graph: give at least 4 points** (solver: n/a)
**Rewritten**
```
A car travels at a speed of 15 m/s. The driver applies the brakes when he sees a red traffic light.
Fig. 1.1 shows the speed–time graph for the car.
[figure] graph, x: time / s (0 to 5), y: speed / m/s (0 to 20), crosses at (0, 15); (1, 15); (4.5, 0), line: straight
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 4.5 s.
(c) [3] Calculate the deceleration of the car between time = 1.0 s and time = 4.5 s.
-- mark scheme --
(a) [1] B1: 10.7 m/s (accept 10.5 to 11.0)
(b) [3] C1: distance = area under graph | C1: 15 × 1.0 + 1/2 × 15 × 3.5 OR 15 + 26.25 OR [(1.0 + 4.5) ÷ 2] × 15 | A1: 41 m (accept 41.25 m)
(c) [3] C1: deceleration = gradient OR (Δ)v ÷ Δt | C1: (0 – ) 15 ÷ (4.5 – 1.0) OR 15 ÷ 3.5 | A1: 4.3 m/s^{2}
```
changed: initial speed 20 m/s -> 15 m/s; braking starts 0.5 s -> 1.0 s; car stops 4.0 s -> 4.5 s; graph axes: speed to 20 m/s; answers: (a) 11.5 -> 10.7 m/s, (b) 45 -> 41 m, (c) 5.7 -> 4.3 m/s^{2}
**Variant 2: FAILED: Fig. 1 is a graph: give at least 4 points** (solver: n/a)
**Rewritten**
```
A car travels at a speed of 25 m/s. The driver applies the brakes when he sees a red traffic light.
Fig. 1.1 shows the speed–time graph for the car.
[figure] graph, x: time / s (0 to 4), y: speed / m/s (0 to 30), crosses at (0, 25); (0.4, 25); (3.6, 0), line: straight
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 3.6 s.
(c) [3] Calculate the deceleration of the car between time = 0.4 s and time = 3.6 s.
-- mark scheme --
(a) [1] B1: 12.5 m/s (accept 12 to 13)
(b) [3] C1: distance = area under graph | C1: 25 × 0.4 + 1/2 × 25 × 3.2 OR 10 + 40 OR [(0.4 + 3.6) ÷ 2] × 25 | A1: 50 m
(c) [3] C1: deceleration = gradient OR (Δ)v ÷ Δt | C1: (0 – ) 25 ÷ (3.6 – 0.4) OR 25 ÷ 3.2 | A1: 7.8 m/s^{2}
```
changed: initial speed 20 m/s -> 25 m/s; braking starts 0.5 s -> 0.4 s; car stops 4.0 s -> 3.6 s; graph axes: speed to 30 m/s, time to 4 s; answers: (a) 11.5 -> 12.5 m/s, (b) 45 -> 50 m, (c) 5.7 -> 7.8 m/s^{2}
**Variant 3: FAILED: the points of Fig. 1 are not on a straight line, but the line is 'straight'** (solver: n/a)
**Rewritten**
```
A car travels at a speed of 16 m/s. The driver applies the brakes when he sees a red traffic light. Fig. 1.1 shows the speed–time graph for the car.
[figure] graph, x: time / s (0 to 6), y: speed / m/s (0 to 20), crosses at (0, 16); (1, 16); (2, 12); (3, 8); (4, 4); (5, 0), line: straight
(a) [1] Determine the speed of the car at time = 3.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 5.0 s.
(c) [3] Calculate the deceleration of the car between time = 1.0 s and time = 5.0 s.
-- mark scheme --
(a) [1] 8.0 m/s (accept 8)
(b) [3] C1: distance = area under graph | C1: 16 × 1.0 + 1/2 × 16 × 4.0 OR 16 + 32 OR [(1.0 + 5.0) ÷ 2] × 16 | A1: 48 m
(c) [3] C1: deceleration = (Δ)v ÷ Δt OR gradient | C1: 16 ÷ (5.0 − 1.0) OR 16 ÷ 4.0 | A1: 4.0 m/s^{2}
```
changed: initial speed 20 m/s -> 16 m/s; braking starts 0.5 s -> 1.0 s; car stops 4.0 s -> 5.0 s; (a) time 2.0 s -> 3.0 s; graph axes and points redrawn
**Variant 4: FAILED: the points of Fig. 1 are not on a straight line, but the line is 'straight'** (solver: n/a)
**Rewritten**
```
A car travels at a speed of 24 m/s. The driver applies the brakes when he sees a red traffic light. Fig. 1.1 shows the speed–time graph for the car.
[figure] graph, x: time / s (0 to 5), y: speed / m/s (0 to 25), crosses at (0, 24); (0.6, 24); (1.8, 16); (3, 8); (4.2, 0), line: straight
(a) [1] Determine the speed of the car at time = 1.8 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 4.2 s.
(c) [3] Calculate the deceleration of the car between time = 0.6 s and time = 4.2 s.
-- mark scheme --
(a) [1] 16 m/s (accept 15.5 to 16.5)
(b) [3] C1: distance = area under graph | C1: 24 × 0.6 + 1/2 × 24 × 3.6 OR 14.4 + 43.2 OR [(0.6 + 4.2) ÷ 2] × 24 | A1: 57.6 m (accept 58 m)
(c) [3] C1: deceleration = (Δ)v ÷ Δt OR gradient | C1: 24 ÷ (4.2 − 0.6) OR 24 ÷ 3.6 | A1: 6.7 m/s^{2} (6.67)
```
changed: initial speed 20 m/s -> 24 m/s; braking starts 0.5 s -> 0.6 s; car stops 4.0 s -> 4.2 s; (a) time 2.0 s -> 1.8 s; graph axes and points redrawn
**Variant 5: FAILED: the points of Fig. 1 are not on a straight line, but the line is 'straight'** (solver: n/a)
**Rewritten**
```
A car travels at a speed of 12 m/s. The driver applies the brakes when he sees a red traffic light. Fig. 1.1 shows the speed–time graph for the car.
[figure] graph, x: time / s (0 to 4), y: speed / m/s (0 to 15), crosses at (0, 12); (0.4, 12); (1.2, 9); (2, 6); (2.8, 3); (3.6, 0), line: straight
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 3.6 s.
(c) [3] Calculate the deceleration of the car between time = 0.4 s and time = 3.6 s.
-- mark scheme --
(a) [1] 6.0 m/s (accept 6)
(b) [3] C1: distance = area under graph | C1: 12 × 0.4 + 1/2 × 12 × 3.2 OR 4.8 + 19.2 OR [(0.4 + 3.6) ÷ 2] × 12 | A1: 24 m
(c) [3] C1: deceleration = (Δ)v ÷ Δt OR gradient | C1: 12 ÷ (3.6 − 0.4) OR 12 ÷ 3.2 | A1: 3.75 m/s^{2} (accept 3.8)
```
changed: initial speed 20 m/s -> 12 m/s; braking starts 0.5 s -> 0.4 s; car stops 4.0 s -> 3.6 s; graph axes and points redrawn

### context p4-11 (applicable: True, control right: True, 6 calls, $0.089)
**Original**
```
[figure] Four separate graphs. Graph A: speed (y-axis) against time (x-axis); a straight line starting at a high speed on the speed axis at time 0 and sloping down to ze
(a) [1] Define acceleration.
(b) [0] Fig. 1.1 shows two speed–time graphs, A and B, and two distance–time graphs, C and D.
(b)(i) [2] Describe the motion shown by: graph A
(b)(ii) [2] graph B
(b)(iii) [1] graph C
(b)(iv) [1] graph D.
-- mark scheme --
(a) [1] rate of change of velocity OR change in speed per unit time / s
(b)(i) [2] deceleration | constant deceleration
(b)(ii) [2] acceleration | increasing acceleration
(b)(iii) [1] decreasing speed / velocity OR deceleration
(b)(iv) [1] constant speed
```
**Variant 1: OK** (solver: agree, blind score 7/7, cyclist on a straight path)
**Rewritten**
```
A cyclist rides along a straight path. Four graphs, Fig. 1 to Fig. 4, show how the speed or the distance travelled changes with time during four different stages of the ride.
[figure] graph, x: time / s (0 to 6), y: speed / m/s (0 to 12), crosses at (0, 12); (2, 8); (4, 4); (6, 0), line: straight
[figure] graph, x: time / s (0 to 6), y: speed / m/s (0 to 16), crosses at (0, 0); (1, 0.4); (2, 1.6); (3, 3.6); (4, 6.4); (5, 10); (6, 14.4), line: curve
[figure] graph, x: time / s (0 to 5), y: distance / m (0 to 50), crosses at (0, 0); (1, 13); (2, 24); (3, 33); (4, 40); (5, 45), line: curve
[figure] graph, x: time / s (0 to 6), y: distance / m (0 to 20), crosses at (0, 0); (2, 6); (4, 12); (6, 18), line: straight
(a) [1] State what is meant by acceleration.
(b) [0] Fig. 1 and Fig. 2 are speed–time graphs, graph A and graph B. Fig. 3 and Fig. 4 are distance–time graphs, graph C and graph D. Each graph shows one stage of the cyclist's ride.
(b)(i) [2] Describe the motion of the cyclist shown by graph A (Fig. 1).
(b)(ii) [2] Describe the motion of the cyclist shown by graph B (Fig. 2).
(b)(iii) [1] Describe the motion of the cyclist shown by graph C (Fig. 3).
(b)(iv) [1] Describe the motion of the cyclist shown by graph D (Fig. 4).
-- mark scheme --
(a) [1] B1 rate of change of velocity OR change in speed per unit time / s
(b) [0] 
(b)(i) [2] B1 speed decreases / decelerates / slows down | B1 at a constant rate / constant deceleration / uniform deceleration
(b)(ii) [2] B1 speed increases / accelerates | B1 at an increasing rate / increasing acceleration
(b)(iii) [1] B1 decreasing speed / velocity OR deceleration
(b)(iv) [1] B1 constant speed
```
changed: setting: generic motion graphs -> stages of a cyclist's ride; graph values and axis scales chosen for the new graphs; part texts reworded to refer to the cyclist and Fig. 1 to Fig. 4
notes: check: skills or steps differ from the original (Part (a) command word changed from 'Define' to 'State what is meant by', which is a minor wording change. The question also now sets the...)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q1.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q1.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q2.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q2.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q3.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q3.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q4.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-1-q4.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-1-ms1.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 7/7, toy boat on a pond)
**Rewritten**
```
A remote-controlled toy boat moves in a straight line across a pond. Four graphs, Fig. 1 to Fig. 4, show how the speed or the distance travelled by the boat changes with time on four separate runs.
[figure] graph, x: time / s (0 to 8), y: speed / m/s (0 to 4), crosses at (0, 4); (2, 3); (4, 2); (6, 1); (8, 0), line: straight
[figure] graph, x: time / s (0 to 8), y: speed / m/s (0 to 4), crosses at (0, 0); (1, 0.0625); (2, 0.25); (3, 0.5625); (4, 1); (5, 1.5625); (6, 2.25); (7, 3.0625); (8, 4
[figure] graph, x: time / s (0 to 8), y: distance / m (0 to 16), crosses at (0, 0); (1, 4); (2, 7); (3, 9.5); (4, 11.5); (5, 13); (6, 14); (7, 14.5); (8, 14.75), line: c
[figure] graph, x: time / s (0 to 8), y: distance / m (0 to 16), crosses at (0, 0); (2, 4); (4, 8); (6, 12); (8, 16), line: straight
(a) [1] Define acceleration.
(b) [0] Fig. 1 and Fig. 2 are speed–time graphs, graph A and graph B. Fig. 3 and Fig. 4 are distance–time graphs, graph C and graph D. Each graph is for a different run of the toy boat.
(b)(i) [2] Describe the motion of the boat shown by graph A (Fig. 1).
(b)(ii) [2] Describe the motion of the boat shown by graph B (Fig. 2).
(b)(iii) [1] Describe the motion of the boat shown by graph C (Fig. 3).
(b)(iv) [1] Describe the motion of the boat shown by graph D (Fig. 4).
-- mark scheme --
(a) [1] B1 rate of change of velocity OR change in speed per unit time / s
(b) [0] 
(b)(i) [2] B1 speed decreases / decelerates / slows down | B1 at a constant rate / constant deceleration / uniform deceleration
(b)(ii) [2] B1 speed increases / accelerates | B1 at an increasing rate / increasing acceleration
(b)(iii) [1] B1 decreasing speed / velocity OR deceleration
(b)(iv) [1] B1 constant speed
```
changed: setting: generic motion graphs -> runs of a remote-controlled toy boat; graph values and axis scales chosen for the new graphs; part texts reworded to refer to the boat and Fig. 1 to Fig. 4
notes: check: Same skills and command words, with a toy-boat context and plotted data. Graph B is a parabola (v = t²/16), so the gradient increases steadily, which fits 'increasing acceleration'. Graph C flattens...
![alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q1.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q1.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q2.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q2.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q3.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q3.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q4.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-2-q4.png)
![alternatives-figures-pilot-images/physics-p4-p4-11-context-2-ms1.png](alternatives-figures-pilot-images/physics-p4-p4-11-context-2-ms1.png)

### context p4-12 (applicable: True, control right: False, 6 calls, $0.064)
**Original**
```
[figure] Distance-time graph for a cyclist. x-axis: time / s from 0 to 40, labelled every 5 s. y-axis: distance / m from 0 to 350, labelled every 50 m. The curve starts 
(a) [1] Define acceleration.
(b) [0] Fig. 1.1 shows the distance-time graph for the journey of a cyclist.
(b)(i) [3] Describe the motion of the cyclist in the time between:
1. time = 0 and time = 15 s
2. time = 15 s and time = 30 s
3. time = 30 s and time = 40 s.
(b)(ii) [0] Calculate, for the 40 s journey:
(b)(ii)1 [2] the average speed
(b)(ii)2 [2] the maximum speed.
-- mark scheme --
(a) [1] Rate of change of speed OR change of speed / time OR Δv / t OR (v – u) / t
(b)(i) [3] 1 Acceleration OR increasing speed OR going faster | 2 Constant speed OR steady speed | 3 Deceleration OR decreasing speed OR slowing down
(b)(ii)1 [2] Total distance / total time OR 300 / 40 (C1) | 7.5 m/s (A1)
(b)(ii)2 [2] Change of distance / change of time OR (250 – 70) / (30 – 15) OR 180 / 15 (C1) | 12 m/s (A1)
```
**Variant 1: OK** (solver: uncertain, blind score 7/8, Tram on a straight track)
**Rewritten**
```
Fig. 1 shows the distance-time graph for a tram travelling along a straight track between two stops.
[figure] graph, x: time / s (0 to 40), y: distance / m (0 to 350), crosses at (0, 0); (5, 8); (10, 30); (15, 70); (20, 130); (25, 190); (30, 250); (35, 288); (40, 300), 
(a) [1] State what is meant by acceleration.
(b) [0] Fig. 1 shows the distance-time graph for the journey of the tram.
(b)(i) [3] Describe the motion of the tram in the time between:
1. time = 0 and time = 15 s
2. time = 15 s and time = 30 s
3. time = 30 s and time = 40 s.
(b)(ii) [0] Calculate, for the 40 s journey:
(b)(ii)1 [2] the average speed of the tram
(b)(ii)2 [2] the maximum speed of the tram.
-- mark scheme --
(a) [1] B1: rate of change of speed OR change of speed / time OR Δv / t OR (v – u) / t
(b) [0] 
(b)(i) [3] B1: 1 acceleration OR increasing speed OR going faster | B1: 2 constant speed OR steady speed | B1: 3 deceleration OR decreasing speed OR slowing down
(b)(ii) [0] 
(b)(ii)1 [2] C1: total distance / total time OR 300 / 40 | A1: 7.5 m/s
(b)(ii)2 [2] C1: change of distance / change of time OR (250 – 70) / (30 – 15) OR 180 / 15 | A1: 12 m/s
```
changed: cyclist -> tram; wording of all parts reworded; numerical values unchanged
notes: check: skills or steps differ from the original (Command word in (a) changed from 'Define' to 'State what is meant by', which is a minor wording change but the same recall demand.)
**Variant 2: OK** (solver: uncertain, blind score 7/8, Speedboat on a calm lake)
**Rewritten**
```
Fig. 1 shows the distance-time graph for a speedboat moving in a straight line across a calm lake, measured from the start line.
[figure] graph, x: time / s (0 to 40), y: distance / m (0 to 350), crosses at (0, 0); (5, 8); (10, 30); (15, 70); (20, 130); (25, 190); (30, 250); (35, 288); (40, 300), 
(a) [1] Define acceleration.
(b) [0] Fig. 1 shows the distance-time graph for the speedboat on its run across the lake.
(b)(i) [3] Describe the motion of the speedboat in the time between:
1. time = 0 and time = 15 s
2. time = 15 s and time = 30 s
3. time = 30 s and time = 40 s.
(b)(ii) [0] Calculate, for the whole 40 s run:
(b)(ii)1 [2] the average speed of the speedboat
(b)(ii)2 [2] the maximum speed of the speedboat.
-- mark scheme --
(a) [1] B1: rate of change of speed OR change of speed / time OR Δv / t OR (v – u) / t
(b) [0] 
(b)(i) [3] B1: 1 acceleration OR increasing speed OR going faster | B1: 2 constant speed OR steady speed | B1: 3 deceleration OR decreasing speed OR slowing down
(b)(ii) [0] 
(b)(ii)1 [2] C1: total distance / total time OR 300 / 40 | A1: 7.5 m/s
(b)(ii)2 [2] C1: change of distance / change of time OR (250 – 70) / (30 – 15) OR 180 / 15 | A1: 12 m/s
```
changed: cyclist -> speedboat; wording of all parts reworded; numerical values unchanged

### context p4-373 (applicable: True, control right: None, 2 calls, $0.057)
**Original**
```
[figure] Circuit diagram: a rectangular loop containing a battery of two cells (shown with a dashed line between the cell symbols) at the top, a motor labelled M at the 
(a) [2] Fig. 9.1 shows a circuit.

On Fig. 9.1, draw two clearly labelled arrows to show the direction of the electron flow and the direction of the conventional current in the circuit.
(b) [3] The current in the motor is 13A. The charge on an electron is 1.6 × 10^-19 C.

Calculate the number of electrons that pass through the motor every second.
-- mark scheme --
(a) [2] anti-clockwise arrow labelled (conventional) current somewhere in circuit | electron (flow) arrow opposite to (conventional) current
(b) [3] Q = It in any form or (Q =) It OR 13 × 1 | (Q = It =) 13 × 1 (= 13 C) | (n = 13 / 1.6 × 10^-19 =) 8.1 × 10^19
```
**Variant 1: FAILED: part (b): the working '13/(1.6*10^(-19))' is not a plain arithmetic expression** (solver: n/a, battery with electric heater)
**Rewritten**
```
Fig. 1 shows a circuit in which a battery is connected in series with an electric heater and an ammeter.
[figure] circuit: supply battery, in series heater, ammeter
(a) [2] On Fig. 1, draw two clearly labelled arrows to show the direction of the electron flow and the direction of the conventional current in the circuit.
(b) [3] The current in the heater is 13 A. The charge on one electron is 1.6 × 10^{-19} C. Calculate the number of electrons that pass through the heater every second.
-- mark scheme --
(a) [2] B1: arrow labelled (conventional) current drawn on the wire, pointing away from the positive terminal of the battery (the longer line of the cell symbol) round the circuit | B1: arrow labelled electron (flow) drawn in the opposite direction to the conventional current arrow
(b) [3] C1: Q = It in any form, or Q = 13 × 1 | C1: Q = 13 C | A1: number of electrons = 13 / 1.6 × 10^{-19} = 8.1 × 10^{19}
```
changed: motor replaced by an electric heater; wording of the question and the mark scheme changed; figure number changed from 9.1 to 1; numbers unchanged (13 A, 1.6 × 10^{-19} C)
**Variant 2: FAILED: part (b): the working '6.5/(1.6*10^(-19))' is not a plain arithmetic expression** (solver: n/a, battery with a lamp)
**Rewritten**
```
A torch-style lamp is connected to a battery. An ammeter is connected in series to measure the current, as shown in Fig. 1.
[figure] circuit: supply battery, in series lamp, ammeter
(a) [2] On Fig. 1, draw and label an arrow showing the direction of the electron flow and another arrow showing the direction of the conventional current.
(b) [3] The current in the lamp is 6.5 A. The charge on one electron is 1.6 × 10^{-19} C. Calculate the number of electrons that pass through the lamp in a time of 1.0 s.
-- mark scheme --
(a) [2] B1: arrow labelled (conventional) current drawn on the circuit, pointing away from the positive terminal of the battery (the longer line of the cell symbol) round the circuit | B1: arrow labelled electron (flow) drawn in the opposite direction to the conventional current arrow
(b) [3] C1: Q = It in any form, or Q = 6.5 × 1.0 | C1: Q = 6.5 C | A1: number of electrons = 6.5 / 1.6 × 10^{-19} = 4.1 × 10^{19} (accept 4.06 × 10^{19})
```
changed: motor replaced by a lamp; current 13 A -> 6.5 A; answer recalculated to 4.1 × 10^{19}; wording changed and figure number changed from 9.1 to 1
**Variant 3: FAILED: part (b): the working '13/1.6*10^19' is not a plain arithmetic expression** (solver: n/a, electric heater circuit)
**Rewritten**
```
Fig. 1 shows a circuit used to run an electric heater. A battery of two cells, a heater and an ammeter are connected in series.
[figure] circuit: supply battery, in series heater, ammeter
(a) [2] On Fig. 1, draw two clearly labelled arrows to show the direction of the flow of electrons and the direction of the conventional current in the circuit.
(b) [3] The current in the heater is 13 A. The charge on an electron is 1.6 × 10^{-19} C. Calculate the number of electrons that pass through the heater every second.
-- mark scheme --
(a) [2] B1: arrow labelled (conventional) current drawn on the circuit pointing away from the positive terminal of the battery, round the circuit towards the negative terminal | B1: arrow labelled electron (flow) drawn on the circuit in the opposite direction to the conventional current arrow
(b) [3] C1: Q = It in any form, or (Q =) It | C1: (Q = 13 × 1 =) 13 C | A1: (n = 13 / 1.6 × 10^{-19} =) 8.1 × 10^{19} (accept 8.125 × 10^{19})
```
changed: motor -> heater; setting changed to a heater; current 13 A and electron charge unchanged
**Variant 4: FAILED: Fig. 1: unknown circuit component 'pump' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell); part (b): the working '8.0/1.6*10^19' is not a plain arithmetic expression** (solver: n/a, aquarium water pump circuit)
**Rewritten**
```
Fig. 1 shows a circuit used to power a small water pump in a fish tank. A battery of two cells, the pump and an ammeter are connected in series.
[figure] circuit: supply battery, in series pump, ammeter
(a) [2] On Fig. 1, draw two clearly labelled arrows to show the direction of the flow of electrons and the direction of the conventional current in the circuit.
(b) [3] The current in the pump is 8.0 A. The charge on an electron is 1.6 × 10^{-19} C. Calculate the number of electrons that pass through the pump every second.
-- mark scheme --
(a) [2] B1: arrow labelled (conventional) current drawn on the circuit pointing away from the positive terminal of the battery, round the circuit towards the negative terminal | B1: arrow labelled electron (flow) drawn on the circuit in the opposite direction to the conventional current arrow
(b) [3] C1: Q = It in any form, or (Q =) It | C1: (Q = 8.0 × 1 =) 8.0 C | A1: (n = 8.0 / 1.6 × 10^{-19} =) 5.0 × 10^{19}
```
changed: motor -> water pump; current 13 A -> 8.0 A; answer 8.1 × 10^{19} -> 5.0 × 10^{19}
**Variant 5: FAILED: Fig. 1: unknown circuit component 'fan' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell); part (b): the working '12/1.6*10^19' is not a plain arithmetic expression** (solver: n/a, workshop cooling fan circuit)
**Rewritten**
```
Fig. 1 shows a circuit used to run a cooling fan in a computer workshop. A battery of two cells, the fan and an ammeter are connected in series.
[figure] circuit: supply battery, in series fan, ammeter
(a) [2] On Fig. 1, draw two clearly labelled arrows to show the direction of the flow of electrons and the direction of the conventional current in the circuit.
(b) [3] The current in the fan is 12 A. The charge on an electron is 1.6 × 10^{-19} C. Calculate the number of electrons that pass through the fan every second.
-- mark scheme --
(a) [2] B1: arrow labelled (conventional) current drawn on the circuit pointing away from the positive terminal of the battery, round the circuit towards the negative terminal | B1: arrow labelled electron (flow) drawn on the circuit in the opposite direction to the conventional current arrow
(b) [3] C1: Q = It in any form, or (Q =) It | C1: (Q = 12 × 1 =) 12 C | A1: (n = 12 / 1.6 × 10^{-19} =) 7.5 × 10^{19}
```
changed: motor -> cooling fan; current 13 A -> 12 A; answer 8.1 × 10^{19} -> 7.5 × 10^{19}

### context p4-427 (applicable: True, control right: True, 8 calls, $0.120)
**Original**
```
A 9.0 V battery is connected to a 120 Ω resistor in series with wire P.
Fig. 8.1 shows a voltmeter connected across the 120 Ω resistor.
[figure] Circuit diagram: a 9.0 V battery at the top, in series with wire P (drawn as a wavy line) and a 120 Ω resistor on the right-hand side. A voltmeter (V) is connec
(a) [2] State the energy changes that are taking place in the circuit.
(b) [0] The reading on the voltmeter is 2.4 V.
Calculate:
(b)(i) [2] the current in the 120 Ω resistor
(b)(ii) [1] the potential difference (p.d.) across wire P
(b)(iii) [1] the resistance of wire P.
(c) [4] Wire P has a diameter d and a length l. A second piece of wire Q is made of the same material as P.
The diameter of wire Q is 0.50 × d and its length is 5.0 × l.

Calculate the resistance of wire Q.
-- mark scheme --
(a) [2] C1: from chemical (energy) to thermal / heat (energy) | A1: from chemical (energy) to thermal / heat (energy) and as a result of electrical working
(b)(i) [2] C1: (I =) V/R or 2.4/120 | A1: 0.020 A
(b)(ii) [1] B1: 6.6 V
(b)(iii) [1] B1: 330 Ω
(c) [4] C1: multiplication by 5.0 or R ∝ l | C1: multiplication by 2.0/4.0 or division by 0.50/0.25 or R ∝ 1/A or R ∝ 1/r^2 | C1: multiplication by 4.0 or division by 0.25 or 20 × 330 | A1: 6600 Ω
```
**Variant 1: FAILED: Fig. 1: unknown circuit component 'wire P' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell); Fig. 1: unknown circuit component 'heating element 120 ohm' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell); Fig. 1: a circuit needs at least one component besides the supply; Fig. 1: the voltmeter is across 'heating element 120 ohm', which is not a labelled component in the circuit** (solver: n/a, Model greenhouse heating element with connecting lead)
**Rewritten**
```
A 9.0 V battery is used to power a small heating element of resistance 120 Ω in a model greenhouse. The element is connected to the battery through a long connecting lead, wire P. Fig. 1 shows a voltmeter connected across the 120 Ω heating element.
[figure] circuit: supply battery, in series wire P, heating element 120 ohm, voltmeter across heating element 120 ohm
(a) [2] State the energy changes that are taking place in the circuit.
(b) [0] The reading on the voltmeter is 2.4 V.
Calculate:
(b)(i) [2] the current in the 120 Ω heating element
(b)(ii) [1] the potential difference (p.d.) across wire P
(b)(iii) [1] the resistance of wire P.
(c) [4] Wire P has a diameter d and a length l. A second lead, wire Q, is made of the same material as P.
The diameter of wire Q is 0.50 × d and its length is 5.0 × l.
Calculate the resistance of wire Q.
-- mark scheme --
(a) [2] B1: chemical (energy) to electrical (energy) (in the battery / by the battery) | B1: electrical (energy) to thermal / heat (energy) (in the element and wire)
(b) [0] 
(b)(i) [2] C1: (I =) V/R or 2.4/120 | A1: 0.020 A
(b)(ii) [1] B1: 6.6 V
(b)(iii) [1] B1: 330 Ω (ecf from (b)(i) and (b)(ii))
(c) [4] C1: multiplication by 5.0 or R ∝ l | C1: multiplication by 2.0 / 4.0 or division by 0.50 / 0.25 or R ∝ 1/A or R ∝ 1/d^{2} | C1: multiplication by 4.0 or division by 0.25 or 20 × 330 | A1: 6600 Ω
```
changed: 120 Ω resistor -> 120 Ω heating element in a model greenhouse; wire P described as a long connecting lead; wire Q described as a second lead; numerical values unchanged
**Variant 2: FAILED: Fig. 1: unknown circuit component 'strip P' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell); Fig. 1: unknown circuit component 'sensor coil 120 ohm' (use: resistor, variable resistor, rheostat, thermistor, ldr, lamp, ammeter, voltmeter, switch, diode, led, fuse, motor, heater, cell); Fig. 1: a circuit needs at least one component besides the supply; Fig. 1: the voltmeter is across 'sensor coil 120 ohm', which is not a labelled component in the circuit** (solver: n/a, School test rig with sensor coil and metal strip)
**Rewritten**
```
A 9.0 V battery in a school test rig is connected to a 120 Ω sensor coil in series with a metal strip P. Fig. 1 shows a voltmeter connected across the 120 Ω sensor coil.
[figure] circuit: supply battery, in series strip P, sensor coil 120 ohm, voltmeter across sensor coil 120 ohm
(a) [2] State the energy changes that are taking place in the test rig.
(b) [0] The reading on the voltmeter is 2.4 V.
Calculate:
(b)(i) [2] the current in the 120 Ω sensor coil
(b)(ii) [1] the potential difference (p.d.) across strip P
(b)(iii) [1] the resistance of strip P.
(c) [4] Strip P has a diameter d and a length l. A second strip, Q, is made of the same material as P.
The diameter of strip Q is 0.50 × d and its length is 5.0 × l.
Calculate the resistance of strip Q.
-- mark scheme --
(a) [2] B1: chemical (energy) to electrical (energy) (in the battery / by the battery) | B1: electrical (energy) to thermal / heat (energy) (in the coil and strip)
(b) [0] 
(b)(i) [2] C1: (I =) V/R or 2.4/120 | A1: 0.020 A
(b)(ii) [1] B1: 6.6 V
(b)(iii) [1] B1: 330 Ω (ecf from (b)(i) and (b)(ii))
(c) [4] C1: multiplication by 5.0 or R ∝ l | C1: multiplication by 2.0 / 4.0 or division by 0.50 / 0.25 or R ∝ 1/A or R ∝ 1/d^{2} | C1: multiplication by 4.0 or division by 0.25 or 20 × 330 | A1: 6600 Ω
```
changed: 120 Ω resistor -> 120 Ω sensor coil in a test rig; wire P -> metal strip P; wire Q -> strip Q; numerical values unchanged
**Variant 3: OK** (solver: concern, blind score 10/10, nichrome wires in a student's battery circuit)
**Rewritten**
```
A student sets up a 9.0 V battery in series with a 120 Ω resistor R and a long nichrome wire X. Fig. 1 shows a voltmeter connected across the 120 Ω resistor.
[figure] circuit: supply battery, in series resistor X, resistor R, voltmeter across R
(a) [2] Describe the energy changes that take place in this circuit.
(b) [0] The reading on the voltmeter is 2.4 V. Calculate:
(b)(i) [2] the current in the 120 Ω resistor
(b)(ii) [1] the potential difference (p.d.) across wire X
(b)(iii) [1] the resistance of wire X.
(c) [4] Wire X has a diameter d and a length l. A second wire Y is made of the same nichrome. The diameter of wire Y is 0.50 × d and its length is 5.0 × l.

Calculate the resistance of wire Y.
-- mark scheme --
(a) [2] C1: from chemical (energy) to thermal / heat (energy) | A1: from chemical (energy) to thermal / heat (energy) and as a result of electrical working
(b) [0] 
(b)(i) [2] C1: (I =) V/R or 2.4/120 | A1: 0.020 A
(b)(ii) [1] B1: 6.6 V
(b)(iii) [1] B1: 330 Ω
(c) [4] C1: multiplication by 5.0 or R ∝ l | C1: multiplication by 2.0/4.0 or division by 0.50/0.25 or R ∝ 1/A or R ∝ 1/d^{2} | C1: multiplication by 4.0 or division by 0.25 or 20 × 330 | A1: 6600 Ω
```
changed: wire P renamed wire X, second wire Q renamed wire Y, material stated as nichrome; part (a) reworded; context reworded; resistor labelled R; numbers unchanged
notes: check: the solver raised a concern: The circuit diagram is described as showing X and R in series, but the question says 'long nichrome wire X' with no stated resistance; this is fine. No real problem, though Fig. 1 is only described...; check: skills or steps differ from the original (Part (a) command word changed from 'State' to 'Describe', which could invite a longer answer than the 2-mark recall requires.)
**Variant 4: OK** (solver: agree, blind score 10/10, testing a copper alloy cable in a workshop)
**Rewritten**
```
A battery of p.d. 9.0 V is used to test a long copper alloy cable S in a workshop. The cable is connected in series with a 120 Ω resistor R. Fig. 1 shows a voltmeter connected across the 120 Ω resistor.
[figure] circuit: supply battery, in series resistor S, resistor R, voltmeter across R
(a) [2] State the energy changes that happen while the battery drives a current through the circuit.
(b) [0] The reading on the voltmeter is 2.4 V. Calculate:
(b)(i) [2] the current in the 120 Ω resistor
(b)(ii) [1] the potential difference (p.d.) across cable S
(b)(iii) [1] the resistance of cable S.
(c) [4] Cable S has a diameter d and a length l. A second cable T is made of the same copper alloy. The diameter of cable T is 0.50 × d and its length is 5.0 × l.

Calculate the resistance of cable T.
-- mark scheme --
(a) [2] C1: from chemical (energy) to thermal / heat (energy) | A1: from chemical (energy) to thermal / heat (energy) and as a result of electrical working
(b) [0] 
(b)(i) [2] C1: (I =) V/R or 2.4/120 | A1: 0.020 A
(b)(ii) [1] B1: 6.6 V
(b)(iii) [1] B1: 330 Ω
(c) [4] C1: multiplication by 5.0 or R ∝ l | C1: multiplication by 2.0/4.0 or division by 0.50/0.25 or R ∝ 1/A or R ∝ 1/d^{2} | C1: multiplication by 4.0 or division by 0.25 or 20 × 330 | A1: 6600 Ω
```
changed: wire P replaced by cable S, wire Q by cable T, copper alloy specified; setting changed to workshop test; parts (a), (b)(ii), (b)(iii) and (c) reworded; numbers unchanged
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree, blind score 10/10, model railway test track with a metal strip)
**Rewritten**
```
A model railway enthusiast powers a test track from a 9.0 V battery. The battery is connected to a 120 Ω resistor R in series with a thin metal strip M that carries the current. Fig. 1 shows a voltmeter connected across the 120 Ω resistor.
[figure] circuit: supply battery, in series resistor M, resistor R, voltmeter across R
(a) [2] Name the energy changes taking place in the circuit.
(b) [0] The reading on the voltmeter is 2.4 V. Calculate:
(b)(i) [2] the current in the 120 Ω resistor
(b)(ii) [1] the potential difference (p.d.) across strip M
(b)(iii) [1] the resistance of strip M.
(c) [4] Strip M has a circular cross-section of diameter d and a length l. A second strip N is made of the same metal. The diameter of strip N is 0.50 × d and its length is 5.0 × l.

Calculate the resistance of strip N.
-- mark scheme --
(a) [2] C1: from chemical (energy) to thermal / heat (energy) | A1: from chemical (energy) to thermal / heat (energy) and as a result of electrical working
(b) [0] 
(b)(i) [2] C1: (I =) V/R or 2.4/120 | A1: 0.020 A
(b)(ii) [1] B1: 6.6 V
(b)(iii) [1] B1: 330 Ω
(c) [4] C1: multiplication by 5.0 or R ∝ l | C1: multiplication by 2.0/4.0 or division by 0.50/0.25 or R ∝ 1/A or R ∝ 1/d^{2} | C1: multiplication by 4.0 or division by 0.25 or 20 × 330 | A1: 6600 Ω
```
changed: wire P replaced by metal strip M, wire Q by strip N; setting changed to model railway; parts (a), (b)(ii), (b)(iii) and (c) reworded; circular cross-section stated; numbers unchanged
notes: check: Command word in (a) changed from 'State' to 'Name', which is essentially equivalent. The mention of a 'strip' with circular cross-section is slightly odd but makes the diameter scaling consistent.
