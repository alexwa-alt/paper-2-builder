# Structured questions: rewriting pilot (physics-p4, 11 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.51** (319,445 tokens in, 116,347 out, 124 calls) in 13.2 minutes.

## numbers

- Tried 10; the AI judged 8 applicable (not applicable: {'The question needs one graph showing two lines at once (a straight resistor line and a the': 1, 'Part (a) needs a printed solenoid-and-battery diagram for the student to draw the magnetic': 1}).
- Variants written: 33; passed every check: **14**; blind solver agreed: 13; uncertain (it lost marks on the original): 13; questions where it did: 3.
- Questions with at least one good variant: 7 of 8.
- Cost US$1.415 for 118 calls (about US$0.142 per question).
- Why variants failed:
  - 2 x part (b)(ii): the working '100 × (45 + 20) ÷ 2 = 3250' is not a plain arithmetic expression
  - 2 x part (c): the working '(1200 × 16.0 ÷ 2.5) × 20 = 7680 × 20 = 153600 J' is not a plain arithmetic expression
  - 2 x part (c): the working 'F = 1500 × 11.0 / 1.6 = 10312.5 N; W = F × d = 10312.5 × 8.8 = 90750 J' is not a plain arithmetic
  - 2 x part (b)(i): the working 'V_out = 9.0 × 2.0 / (2.0 + 4.0) = 3.0' is not a plain arithmetic expression
  - 2 x most of the original's numbers are still there (8): change the inputs
  - 1 x every calculated answer is the same as the original's: the values did not change
  - 1 x the mark scheme is still wrong after one repair: (b)(ii) The worked alternative '100 × 15 + ½ (100 × 25)' gives 1500 + 1
  - 1 x the mark scheme is still wrong after one repair: (b)(ii) The alternative '100 × 25 + ½ × 100 × 20' gives 2500 + 1000 = 3
  - 1 x the mark scheme is still wrong after one repair: (a) Slope between 40 and 60 min is (18-8)/1200 = 0.00833, so 0.0083 is 
  - 1 x the mark scheme is still wrong after one repair: (a) (13-5)/1200 = 0.00667, so 0.0067 is correct. (b) Reading at 46 min 
  - 1 x the mark scheme is still wrong after one repair: Part (b): 1/2×(6+14)×20×60 = 12 000 and 14×35×60 = 29 400, total 41 400
  - 1 x the mark scheme is still wrong after one repair: Part (a): 11/1080 = 0.01019, so 0.010 is right. Part (b): 1/2×23×1080 =

## context

- Tried 1; the AI judged 1 applicable (not applicable: none).
- Variants written: 2; passed every check: **2**; blind solver agreed: 2; uncertain (it lost marks on the original): 0; questions where it did: 0.
- Questions with at least one good variant: 1 of 1.
- Cost US$0.094 for 6 calls (about US$0.094 per question).
- Why variants failed:

## Every question

### numbers p4-2 (applicable: True, control right: True, 11 calls, $0.136)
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
**Variant 1: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A ship is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the ship.
(c) [4] The ship in (b) is moving due west at a speed of 5.5 m/s relative to the water. The water is moving due south at 4.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale .....................................................
size of resultant velocity = .....................................................
direction of resultant .....................................................
-- mark scheme --
(a)(i) [1] B1 (a scalar) does not have direction OR (a vector) has direction
(a)(ii) [1] B1 energy and temperature
(b) [1] B1 straight line and non-zero gradient
(c) [4] B1 scale of at least 1 cm : 1 m/s stated and used | B1 two arrows/lines at right angles and correct resultant OR rectangle and correct diagonal (towards bottom left, south-west) | B1 size of resultant 7.0 to 7.2 m/s (calculated value 7.1 m/s) | B1 38.5° to 40.0° below the east-west line (south of west) OR bearing 230° to 231.5°
```
changed: boat -> ship (wording only); velocity relative to water 6.5 m/s -> 5.5 m/s; water velocity 3.5 m/s -> 4.5 m/s; resultant 7.4 m/s -> 7.1 m/s; angle 25.3° below W -> 39.3° below W (bearing 230.7°)
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 7.5 m/s relative to the water. The water is moving due south at 2.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale .....................................................
size of resultant velocity = .....................................................
direction of resultant .....................................................
-- mark scheme --
(a)(i) [1] B1 (a scalar) does not have direction OR (a vector) has direction
(a)(ii) [1] B1 energy and temperature
(b) [1] B1 straight line and non-zero gradient
(c) [4] B1 scale of at least 1 cm : 1 m/s stated and used | B1 two arrows/lines at right angles and correct resultant OR rectangle and correct diagonal (towards bottom left, south-west) | B1 size of resultant 7.8 to 8.0 m/s (calculated value 7.9 m/s) | B1 17.5° to 19.5° below the east-west line (south of west) OR bearing 250.5° to 252.5°
```
changed: velocity relative to water 6.5 m/s -> 7.5 m/s; water velocity 3.5 m/s -> 2.5 m/s; resultant 7.4 m/s -> 7.9 m/s; angle 25.3° below W -> 18.4° below W (bearing 251.6°)
notes: check: Only the figure differs: a blank grid replaces the labelled distance and time axes. The student would need to label the axes themselves, so check the figure supplies them. The new velocities (7.5 m/s...
![alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-2-q1.png](alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-2-q1.png)
![alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-2-q2.png](alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-2-q2.png)
![alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-2-ms1.png](alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-2-ms1.png)
**Variant 3: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 7.5 m/s relative to the water. The water is moving due south at 4.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...............................................
size of resultant velocity = ...............................................
direction of resultant = ...............................................
-- mark scheme --
(a)(i) [1] B1 (a scalar) does not have direction
(a)(ii) [1] B1 energy and temperature (both needed)
(b) [1] B1 straight line with a non-zero (positive) gradient
(c) [4] B1 scale of at least 1 cm : 1 m/s stated and used | B1 two perpendicular arrows/lines (7.5 m/s west and 4.5 m/s south) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1 size of resultant 8.5 to 8.9 m/s (calculated value 8.7 m/s) | B1 angle 29.5 to 32.5 degrees south of west (about 31 degrees) OR bearing 237.5 to 240.5 degrees
```
changed: boat speed 6.5 m/s -> 7.5 m/s; water speed 3.5 m/s -> 4.5 m/s; resultant 7.4 m/s -> 8.7 m/s; angle about 28 degrees -> about 31 degrees south of west
notes: check: The figure is described as a blank plotting grid, not the original's labelled distance and time axes. Students would need to label the axes themselves. The scheme gives the bearing range, which the...
![alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-3-q1.png](alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-3-q1.png)
![alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-3-q2.png](alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-3-q2.png)
![alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-3-ms1.png](alternatives-figures-pilot2-images/physics-p4-p4-2-numbers-3-ms1.png)
**Variant 4: FAILED: not needed (enough variants already)** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 5.2 m/s relative to the water. The water is moving due south at 3.9 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...............................................
size of resultant velocity = ...............................................
direction of resultant = ...............................................
-- mark scheme --
(a)(i) [1] B1 (a scalar) does not have direction
(a)(ii) [1] B1 energy and temperature (both needed)
(b) [1] B1 straight line with a non-zero (positive) gradient
(c) [4] B1 scale of at least 1 cm : 1 m/s stated and used | B1 two perpendicular arrows/lines (5.2 m/s west and 3.9 m/s south) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1 size of resultant 6.3 to 6.7 m/s (calculated value 6.5 m/s) | B1 angle 35.5 to 38.5 degrees south of west (about 37 degrees) OR bearing 231.5 to 234.5 degrees
```
changed: boat speed 6.5 m/s -> 5.2 m/s; water speed 3.5 m/s -> 3.9 m/s; resultant 7.4 m/s -> 6.5 m/s; angle about 28 degrees -> about 37 degrees south of west
notes: check: the solver raised a concern: Fig. 1 (the blank graph grid) is not shown, but the graph can still be described; otherwise no issues.; check: The figure is described as a blank plotting grid, not the original's labelled distance and time axes. Students would need to label the axes themselves. The 5.2 and 3.9 m/s values give a neat 6.5 m/s...

### numbers p4-17 (applicable: True, control right: True, 20 calls, $0.226)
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
**Variant 1: FAILED: the mark scheme is still wrong after one repair: (b)(ii) The worked alternative '100 × 15 + ½ (100 × 25)' gives 1500 + 1250 = 2750, which is correct. The main method 100 × (40+15) ÷ 2 = 2750 is correct, and...** (solver: uncertain, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 6.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 11.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 40 m/s and decelerates uniformly at 0.25 m/s^{2} for 100 s. On Fig. 2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] 1 straight line from (0,0) to (10,60) | 2 gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (11.0 – 6.0) ÷ 10 OR 5.0 ÷ 10 | A1: (a =) 0.50 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping downwards (negative gradient), starting on the speed axis at 40 m/s at time = 0 | B1: line ends at (100 s, 15 m/s), i.e. final speed = 40 – 0.25 × 100 = 15 m/s (ecf only if line is straight and starts at 40 m/s)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (40 + 15) ÷ 2 OR 100 × 15 + ½ (100 × 25) OR 4000 – ½ × 0.25 × 100^{2} | A1: 2750 m
```
changed: constant speed 5.0 m/s -> 6.0 m/s; speed at 20 s 9.0 m/s -> 11.0 m/s; acceleration answer 0.40 -> 0.50 m/s^2; initial speed 50 m/s -> 40 m/s; deceleration 0.35 -> 0.25 m/s^2; final speed 15 m/s unchanged by coincidence (40-25); distance 3300 m -> 2750 m
notes: check: the mark scheme was corrected after review ((a)(ii) and (a)(i) are correct. (b)(i) final speed is 40 - 0.25×100 = 15 m/s, correct. (b)(ii) 100×(40+15)/2 = 2750 m...)
**Variant 2: FAILED: the mark scheme is still wrong after one repair: (b)(ii) The alternative '100 × 25 + ½ × 100 × 20' gives 2500 + 1000 = 3500, which is correct. The main method 100 × 70 ÷ 2 = 3500 is correct, and 4500 – ½ ×...** (solver: uncertain, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 4.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 7.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 45 m/s and decelerates uniformly at 0.20 m/s^{2} for 100 s. On Fig. 2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] 1 straight line from (0,0) to (10,40) | 2 gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (7.0 – 4.0) ÷ 10 OR 3.0 ÷ 10 | A1: (a =) 0.30 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line with negative gradient starting at (0, 45) on the speed axis (initial speed 45 m/s) | B1: line ends at (100, 25), since 45 - 0.20 × 100 = 25 m/s, and is a straight line throughout (allow ±½ small square)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^2 OR v^2 = u^2 + 2as | C1: 100 × (45 + 25) ÷ 2 OR 100 × 25 + ½ × 100 × 20 OR 4500 - ½ × 0.20 × 100^2 (ecf from the final speed in (b)(i)) | A1: 3500 m
```
changed: constant speed 5.0 m/s -> 4.0 m/s; speed at 20 s 9.0 m/s -> 7.0 m/s; acceleration answer 0.40 -> 0.30 m/s^2; initial speed 50 m/s -> 45 m/s; deceleration 0.35 -> 0.20 m/s^2; final speed 15 m/s -> 25 m/s; distance 3300 m -> 3500 m
notes: check: the mark scheme was corrected after review ((b)(i) final speed is 45 - 0.20×100 = 25 m/s, correct. (b)(ii) 100×(45+25)/2 = 3500 m, correct; 100×25 + ½×100×20 =...)
**Variant 3: OK** (solver: concern, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 6.0 m/s. Start your graph at distance = 0 m. 2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 11.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 40 m/s and decelerates uniformly at 0.30 m/s^{2} for 100 s. On Fig. 2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] 1 straight line from (0,0) to (10,60) | 2 gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (11 – 6) ÷ 10 OR 5 ÷ 10 | A1: (a =) 0.50 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from any point on the y-axis to any lower speed at 100 s | B1: line from (0,40) to (100,10)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (40 + 10) ÷ 2 OR 100 × 10 + ½ × 100 × 30 OR 4000 – ½ × 0.30 × 100^{2} | A1: 2500 m
```
changed: constant speed 5.0 m/s -> 6.0 m/s; speed at 20 s 9.0 m/s -> 11.0 m/s; initial speed 50 m/s -> 40 m/s; deceleration 0.35 m/s^2 -> 0.30 m/s^2; answers: 0.40 m/s^2 -> 0.50 m/s^2; 3300 m -> 2500 m
notes: check: the solver raised a concern: The axes scales for Fig. 1 and Fig. 2 are not shown in the text, so the graphs cannot be drawn exactly, but the values to plot are given.; check: Variant 1 uses 6.0 m/s for 10 s, so the line reaches 60 m, which fits the original grid scale (0-80 m). Initial speed of 40 m/s fits the 0-50 axis.; check: the mark scheme was corrected after review ((b)(ii): the working is wrong. 100 × (40+10) ÷ 2 = 2500 and 4000 − ½ × 0.30 × 100² = 4000 − 1500 = 2500, so those are...)
![alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-3-q1.png](alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-3-q1.png)
![alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-3-q2.png](alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-3-q2.png)
![alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-3-ms1.png](alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-3-ms1.png)
**Variant 4: FAILED: part (b)(ii): the working '100 × (45 + 20) ÷ 2 = 3250' is not a plain arithmetic expression; part (b)(ii): the working '100 × (45 + 20) ÷ 2 = 3250' is not a plain arithmetic expression** (solver: agree, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 4.0 m/s. Start your graph at distance = 0 m. 2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 7.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 45 m/s and decelerates uniformly at 0.25 m/s^{2} for 100 s. On Fig. 2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] 1 straight line from (0,0) to (10,40) | 2 gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (7 – 4) ÷ 10 OR 3 ÷ 10 | A1: (a =) 0.30 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from any point on the y-axis to any lower speed at 100 s | B1: line from (0,45) to (100,20)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (45 + 20) ÷ 2 OR 100 × 20 + ½ × 100 × 25 OR 4500 – ½ × 0.25 × 100^{2} | A1: 3250 m
```
changed: constant speed 5.0 m/s -> 4.0 m/s; speed at 20 s 9.0 m/s -> 7.0 m/s; initial speed 50 m/s -> 45 m/s; deceleration 0.35 m/s^2 -> 0.25 m/s^2; answers: 0.40 m/s^2 -> 0.30 m/s^2; 3300 m -> 3250 m
notes: check: the mark scheme was corrected after review ((b)(ii): the final speed is 45 − 0.25×100 = 20, so the end point (100,20) is right. The distance is 100 × (45+20) ÷ 2 =...)
**Variant 5: OK** (solver: concern, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 7.0 m/s. Start your graph at distance = 0 m. 2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 13.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 44 m/s and decelerates uniformly at 0.28 m/s^{2} for 100 s. On Fig. 2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] 1 straight line from (0,0) to (10,70) | 2 gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (13 – 7) ÷ 10 OR 6 ÷ 10 | A1: (a =) 0.60 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping down from any point on the y-axis to any lower speed at 100 s | B1: line from (0,44) to (100,16)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (44 + 16) ÷ 2 OR 100 × 16 + ½ × 100 × 28 OR 4400 – ½ × 0.28 × 100^{2} | A1: 3000 m
```
changed: constant speed 5.0 m/s -> 7.0 m/s; speed at 20 s 9.0 m/s -> 13.0 m/s; initial speed 50 m/s -> 44 m/s; deceleration 0.35 m/s^2 -> 0.28 m/s^2; answers: 0.40 m/s^2 -> 0.60 m/s^2; 3300 m -> 3000 m
notes: check: the solver raised a concern: The axes for Fig. 1 and Fig. 2 are not shown (scales are unknown), so the graphs are described rather than drawn; the speed at 10 s in (a)(ii) is taken as 7.0 m/s from part (a)(i).; check: Variant 3 uses 7.0 m/s for 10 s, so the line reaches 70 m, which still fits the 0-80 m axis.; check: the mark scheme was corrected after review ((b)(ii): the final speed is 44 − 28 = 16, which is correct. The distance is 100 × (44+16) ÷ 2 = 3000, which matches....)
![alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-5-q1.png](alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-5-q1.png)
![alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-5-q2.png](alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-5-q2.png)
![alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-5-ms1.png](alternatives-figures-pilot2-images/physics-p4-p4-17-numbers-5-ms1.png)

### numbers p4-46 (applicable: True, control right: True, 20 calls, $0.252)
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
**Variant 1: FAILED: the mark scheme is still wrong after one repair: (a) Slope between 40 and 60 min is (18-8)/1200 = 0.00833, so 0.0083 is correct. (b) Distance 50-60 min: 0.5*(13+18)*600 = 9300 m; 60-100 min: 18*2400 = 43200...** (solver: agree, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. Between 40 minutes and 60 minutes the graph is a straight line.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (20, 2); (40, 8); (50, 13); (60, 18); (80, 18); (100, 18), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 50 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0062 m/s^{2}. The total mass of the ship and its passengers is 1.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: (acceleration =) gradient of graph or change in speed / time taken in any form OR (18 - 8)/((60 - 40) x 60) | A1: 0.0083 m/s^{2} (accept 0.008 to 0.0085)
(b) [3] C1: area under graph (distance = average speed x time) | C1: 1/2(13 + 18) x 10 x 60 + 18 x 40 x 60 in any form (reading of 13 m/s at 50 min) | A1: 52 500 m or 52.5 km (accept 52 000 to 53 000 m)
(c) [0] 
(c)(i) [2] C1: (F =) ma OR 1.8 x 10^{7} x 0.0062 in any form | A1: 1.1 x 10^{5} N (111 600 N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship)
```
changed: maximum speed 15 m/s -> 18 m/s; speed at 40 min about 7 m/s -> 8 m/s; speed at 20 min 1 m/s -> 2 m/s; start time in (b) 42 min -> 50 min; acceleration in (c) 0.0087 m/s^2 -> 0.0062 m/s^2; mass 2.3 x 10^7 kg -> 1.8 x 10^7 kg
notes: check: The graph is changed so it is straight from 40 to 60 min and the start time is 50 min, which gives a readable point at 13 m/s. Steps and command words are unchanged.; check: the mark scheme was corrected after review ((a) Gradient (18-8)/(1200) = 0.00833, so 0.0083 is correct. (b) Trapezium 1/2(13+18)x10x60 = 9300 m, and 18x40x60 = 43...)
**Variant 2: FAILED: the mark scheme is still wrong after one repair: (a) (13-5)/1200 = 0.00667, so 0.0067 is correct. (b) Reading at 46 min is 5+0.3*8 = 7.4 m/s, correct. Distance 46-60 min: 0.5*(7.4+13)*840 = 8568 m; 60-100...** (solver: agree, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. Between 40 minutes and 60 minutes the graph is a straight line.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (20, 1); (40, 5); (50, 9); (60, 13); (80, 13); (100, 13), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 46 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0105 m/s^{2}. The total mass of the ship and its passengers is 2.7 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: (acceleration =) gradient of graph or change in speed / time taken in any form OR (13 - 5)/((60 - 40) x 60) | A1: 0.0067 m/s^{2} (accept 0.0065 to 0.007)
(b) [3] C1: area under graph (distance = average speed x time) | C1: 1/2(7.4 + 13) x 14 x 60 + 13 x 40 x 60 in any form (reading of 7.4 m/s at 46 min) | A1: 40 000 m or 40 km (39 768 m; accept 39 000 to 41 000 m)
(c) [0] 
(c)(i) [2] C1: (F =) ma OR 2.7 x 10^{7} x 0.0105 in any form | A1: 2.8 x 10^{5} N (283 500 N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship)
```
changed: maximum speed 15 m/s -> 13 m/s; speed at 40 min about 7 m/s -> 5 m/s; start time in (b) 42 min -> 46 min; acceleration in (c) 0.0087 m/s^2 -> 0.0105 m/s^2; mass 2.3 x 10^7 kg -> 2.7 x 10^7 kg
notes: check: The start time is 46 min, so the student must read the speed at 46 min from a straight section. The original had a similar non-gridline start (42 min). Steps are unchanged.; check: the mark scheme was corrected after review ((a) (13-5)/1200 = 0.00667, so 0.0067 is correct. (b) The speed at 46 min on the line from (40,5) to (50,9) is 5+0.4x6 =...)
**Variant 3: FAILED: the mark scheme is still wrong after one repair: Part (b): 1/2×(6+14)×20×60 = 12 000 and 14×35×60 = 29 400, total 41 400 m, so the working and answer are right. Part (a): 8/1200 = 0.00667, so 0.0067 is right....** (solver: agree, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. The graph is a straight line from time = 45 min to time = 65 min.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (20, 1); (45, 6); (55, 10); (65, 14); (80, 14); (100, 14), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 45 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0062 m/s^{2}. The total mass of the ship and its passengers is 1.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph or change in speed / time taken, in any form, OR (14 - 6)/((65 - 45) × 60) | A1: 0.0067 m/s^{2}
(b) [3] C1: distance = area under graph | C1: 1/2 × (6 + 14) × 20 × 60 + 14 × 35 × 60, in any form | A1: 41 400 m or 41 km (accept 41 000 m)
(c) [0] 
(c)(i) [2] C1: F = ma OR 1.8 × 10^{7} × 0.0062, in any form | A1: 1.1 × 10^{5} N (accept 1.116 × 10^{5} N)
(c)(ii) [1] B1: the engine force has to overcome a resistive force acting against the motion (drag / water resistance / friction), so resultant force = engine force - resistive force, so engine force > resultant force (ignore 'friction' alone only if no mention of opposing motion; do not accept 'weight' or 'gravity')
```
changed: straight section 42-60 min -> 45-65 min; speed at start of straight section 7.5 m/s -> 6 m/s; final speed 15 m/s -> 14 m/s; acceleration in (c) 0.0087 -> 0.0062 m/s^2; mass 2.3e7 kg -> 1.8e7 kg; graph points redrawn
notes: check: the mark scheme was corrected after review (Part (a): (14-6)/(1200) = 0.00667, so 0.0067 is correct. Part (b): 1/2×(6+14)×20×60 = 12 000 m and 14×35×60 = 29 400 m...)
**Variant 4: FAILED: the mark scheme is still wrong after one repair: Part (a): 11/1080 = 0.01019, so 0.010 is right. Part (b): 1/2×23×1080 = 12 420 and 17×46×60 = 46 920, total 59 340 m, so 59 000 m is right. Part (c)(i)...** (solver: agree, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. The graph is a straight line from time = 36 min to time = 54 min.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (18, 1); (36, 6); (45, 11.5); (54, 17); (75, 17); (100, 17), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 36 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0074 m/s^{2}. The total mass of the ship and its passengers is 2.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph OR change in speed / time taken, in any form, OR (17 - 6) / (18 × 60) | A1: 0.010 m/s^{2} (accept 0.0102 or 0.01019; 1.0 × 10^{-2} m/s^{2})
(b) [3] C1: distance = area under graph, with times converted to seconds | C1: 1/2 × (6 + 17) × (18 × 60) + 17 × (46 × 60) = 12 420 + 46 920, in any form | A1: 59 000 m or 59 km (accept 59 340 m or 59.3 km)
(c) [0] 
(c)(i) [2] C1: F = ma OR 2.8 × 10^{7} × 0.0074, in any form | A1: 2.1 × 10^{5} N (accept 2.072 × 10^{5} N or 207 200 N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance
```
changed: straight section 42-60 min -> 36-54 min; speed at start of straight section 7.5 m/s -> 6 m/s; final speed 15 m/s -> 17 m/s; acceleration in (c) 0.0087 -> 0.0074 m/s^2; mass 2.3e7 kg -> 2.8e7 kg; graph points redrawn
notes: check: the mark scheme was corrected after review (Part (a): (17-6)/(18×60) = 11/1080 = 0.01019, so 0.010 is correct. Part (b): 1/2×23×18×60 = 12 420 m and 17×46×60 = 46...)
**Variant 5: FAILED: the mark scheme is still wrong after one repair: Part (a): 9/1200 = 0.0075, which is right. Part (b): 1/2×18×1200 = 10 800 and 13.5×30×60 = 24 300, total 35 100 m, which is right. Part (c)(i): 1.7e7×0.0094 =...** (solver: concern, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. The graph is a straight line from time = 50 min to time = 70 min.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (25, 1); (50, 4.5); (60, 9); (70, 13.5); (85, 13.5); (100, 13.5), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 50 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0094 m/s^{2}. The total mass of the ship and its passengers is 1.7 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph or change in speed / time taken, in any form, OR (13.5 - 4.5)/((70 - 50) × 60) | A1: 0.0075 m/s^{2}
(b) [3] C1: distance = area under graph (speed-time graph) | C1: 1/2 × (4.5 + 13.5) × 20 × 60 (= 10 800 m) + 13.5 × 30 × 60 (= 24 300 m), in any form | A1: 35 100 m (accept 3.5 × 10^4 m or 35 km, 35.1 km)
(c) [0] 
(c)(i) [2] C1: F = ma OR 1.7 × 10^{7} × 0.0094, in any form | A1: 1.6 × 10^{5} N (accept 1.598 × 10^{5} N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance
```
changed: straight section 42-60 min -> 50-70 min; speed at start of straight section 7.5 m/s -> 4.5 m/s; final speed 15 m/s -> 13.5 m/s; acceleration in (c) 0.0087 -> 0.0094 m/s^2; mass 2.3e7 kg -> 1.7e7 kg; graph points redrawn
notes: check: the solver raised a concern: The graph data are inconsistent: the point (25, 1) and the curve shape are unclear, and at 60 min the speed 9 is not on a straight line from (50, 4.5) to (70, 13.5) unless it is the midpoint, which...; check: the mark scheme was corrected after review (Part (a): 9/1200 = 0.0075, which is correct. Part (b): 1/2×18×20×60 = 10 800 m and 13.5×30×60 = 24 300 m, so the total...)

### numbers p4-92 (applicable: True, control right: False, 17 calls, $0.261)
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
**Variant 1: FAILED: part (c): the working '(1200 × 16.0 ÷ 2.5) × 20 = 7680 × 20 = 153600 J' is not a plain arithmetic expression; part (c): the working '(1200 × 16.0 ÷ 2.5) × 20 = 7680 × 20 = 153600 J' is not a plain arithmetic expression** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 4.0 s, the speed of the car is 16.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 16.0 m/s from t = 4.0 s to t = 14.0 s.
(b)(i) [2] Plot the speed–time graph for the car from t = 0 to t = 14.0 s on Fig. 1.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 4.0 s.
(c) [4] The car decelerates from 16.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1200 kg. The car travels 20 m in 2.5 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 1.5 × 10^{5} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 16.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 16(.0)/4.0 | A1: 4.0 m/s^{2}
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0,0) and (4.0,16.0) | B1: horizontal line from 4.0 s to 14.0 s at 16.0 m/s
(b)(ii) [2] C1: area under speed-time graph (between 0 s and 4.0 s) OR average velocity × time OR 0.5 × 16.0 × 4.0 | A1: 32 m
(c) [4] C1: (W =) F × d | C1: F = ma OR F = mΔv/Δt OR a = 16.0 ÷ 2.5 = 6.4 m/s^2 | C1: F = 1200 × 6.4 OR (1200 × 16.0) ÷ 2.5 = 7680 N | A1: W = 7680 × 20 = 153600 J (= 1.5 × 10^5 J); the answer must be shown to more than 2 s.f. before rounding. Accept the alternative: W = KE lost = 0.5 × 1200 × 16.0^2 = 153600 J = 1.5 × 10^5 J for full credit
(d) [2] B1: any sensible suggestion that increases the stopping distance, e.g. driver tired / distracted OR worn tyres OR wet or icy road | B1: explanation to match the suggestion, e.g. longer reaction time so the car travels further before braking OR less friction so the braking force is smaller
```
changed: final speed 13.0 m/s -> 16.0 m/s; time to reach speed 3.2 s -> 4.0 s; end of constant-speed section 12.0 s -> 14.0 s; mass 1350 kg -> 1200 kg; braking distance 13 m -> 20 m; braking time 2.0 s -> 2.5 s; grid axes extended to 16 s and 18 m/s; answers recalculated: a = 4.0 m/s^2, distance 32 m, F = 7680 N, W = 153600 J
notes: check: the mark scheme was corrected after review (Part (c): the arithmetic is correct. F = 1200 × 16.0 ÷ 2.5 = 7680 N, and 7680 × 20 = 153 600 J ≈ 1.5 × 10^5 J. The...)
**Variant 2: FAILED: part (c): the working 'F = 1500 × 11.0 / 1.6 = 10312.5 N; W = F × d = 10312.5 × 8.8 = 90750 J' is not a plain arithmetic expression; part (c): the working 'F = 1500 × 11.0 / 1.6 = 10312.5 N; W = F × d = 10312.5 × 8.8 = 90750 J' is not a plain arithmetic expression** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 2.5 s, the speed of the car is 11.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 11.0 m/s from t = 2.5 s to t = 10.0 s.
(b)(i) [2] Plot the speed–time graph for the car from t = 0 to t = 10.0 s on Fig. 1.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 2.5 s.
(c) [4] The car decelerates from 11.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1500 kg. The car travels 8.8 m in 1.6 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 9.1 × 10^{4} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 11.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 11(.0)/2.5 | A1: 4.4 m/s^{2}
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0,0) and (2.5,11.0) | B1: horizontal line from 2.5 s to 10.0 s at 11.0 m/s
(b)(ii) [2] C1: area under speed-time graph (between 0 s and 2.5 s) OR average velocity × time OR 0.5 × 11.0 × 2.5 | A1: 14 m (13.75 m)
(c) [4] C1: (W =) F × d | C1: F = ma OR F = mΔv/Δt OR F(Δ)t = mΔv | C1: F = (1500 × 11.0) ÷ 1.6 OR 10 312.5 (N) (accept 10 313 N OR 1.03 × 10^4 N) OR (a =) 11.0 ÷ 1.6 = 6.875 m/s^2 and F = 1500 × 6.875 | A1: W = 10 312.5 × 8.8 = 90 750 J (accept 90 754 J if 10 313 N used) = 9.1 × 10^4 J (answer to at least 2 s.f. must be shown)
(d) [2] B1: any sensible suggestion that increases the stopping distance, e.g. driver tired / distracted OR worn tyres OR wet or icy road | B1: explanation to match the suggestion, e.g. longer reaction time so the car travels further before braking OR less friction so the braking force is smaller
```
changed: final speed 13.0 m/s -> 11.0 m/s; time to reach speed 3.2 s -> 2.5 s; end of constant-speed section 12.0 s -> 10.0 s; mass 1350 kg -> 1500 kg; braking distance 13 m -> 8.8 m; braking time 2.0 s -> 1.6 s; grid axes set to 12 s and 12 m/s; answers recalculated: a = 4.4 m/s^2, distance 14 m, F = 10312.5 N, W = 90750 J
notes: check: The numbers are less tidy than in the original (13.75 m, 10 313 N). Part (c) uses a non-integer deceleration and force.; check: the mark scheme was corrected after review (Part (c): F = 1500 × 11/1.6 = 10 312.5 N. Then 10 312.5 × 8.8 = 90 750 J, which is 9.1 × 10^4 J, so this is correct....)
**Variant 3: OK** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 4.0 s, the speed of the car is 16.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 16.0 m/s from t = 4.0 s to t = 14.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 14.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 4.0 s.
(c) [4] The car decelerates from 16.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1200 kg. The car travels 20 m in 2.5 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 1.5 × 10^{5} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 16.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 16(.0)/4.0 | A1: 4.0 m/s^{2}
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0, 0) and (4.0, 16.0) | B1: horizontal line from 4.0 s to 14.0 s at 16.0 m/s
(b)(ii) [2] C1: area under speed-time graph (between 0 s and 4.0 s) OR average speed × time OR 0.5 × 16.0 × 4.0 | A1: 32 m
(c) [4] B1: (W =) F × d | C1: F = ma OR F(Δ)t = mΔv | A1: F = (1200 × 16.0) ÷ 2.5 OR 7680 (N) OR (a =) 6.4 m/s^{2} | A1: W = 7680 × 20 = 153 600 (J) (= 1.5 × 10^{5} J)
(d) [2] B1: any sensible suggestion that increases the stopping distance, e.g. wet / icy road OR worn brakes OR worn tyres | B1: explanation to match suggestion, e.g. less friction between tyres and road so the braking force / deceleration is smaller
```
changed: final speed of acceleration phase 13.0 m/s -> 16.0 m/s; time of acceleration 3.2 s -> 4.0 s; end of constant-speed phase 12.0 s -> 14.0 s; mass 1350 kg -> 1200 kg; distance while decelerating 13 m -> 20 m; time while decelerating 2.0 s -> 2.5 s; graph y-axis maximum 14.0 -> 18.0; answers: a = 4.0 m/s^2, distance 32 m, W about 1.5 × 10^5 J
![alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-3-q1.png](alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-3-q1.png)
![alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-3-q2.png](alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-3-q2.png)
![alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-3-ms1.png](alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-3-ms1.png)
**Variant 4: FAILED: the mark scheme is still wrong after one repair: Part (c): 96 800 J rounds to 9.7 × 10^4 J, which is correct, and the arithmetic checks (a = 6.875, F = 11 000 N, W = 96 800 J). However, the scheme has a stray...** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 2.0 s, the speed of the car is 11.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 11.0 m/s from t = 2.0 s to t = 10.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 10.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 2.0 s.
(c) [4] The car decelerates from 11.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1600 kg. The car travels 8.8 m in 1.6 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 9.7 × 10^{4} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 11.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 11(.0)/2.0 | A1: 5.5 m/s^{2}
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0, 0) and (2.0, 11.0) | B1: horizontal line from 2.0 s to 10.0 s at 11.0 m/s
(b)(ii) [2] C1: area under speed-time graph (between 0 s and 2.0 s) OR average speed × time OR 0.5 × 11.0 × 2.0 | A1: 11 m
(c) [4] B1: (work done =) force × distance OR W = F × d | C1: F = ma OR F = m(Δv)/(Δt), with a = 11.0 / 1.6 = 6.875 m/s^2 (accept 6.9) | A1: F = 1600 × 6.875 = 11 000 N OR (1600 × 11.0) ÷ 1.6 = 11 000 N | A1: W = 11 000 × 8.8 = 96 800 J = 9.7 × 10^4 J (must show 96 800 or 9.68 × 10^4 before rounding to 2 s.f.)
(d) [2] B1: any sensible suggestion that increases the stopping distance, e.g. wet / icy road OR worn brakes OR worn tyres | B1: explanation to match suggestion, e.g. less friction between tyres and road so the braking force / deceleration is smaller
```
changed: final speed of acceleration phase 13.0 m/s -> 11.0 m/s; time of acceleration 3.2 s -> 2.0 s; end of constant-speed phase 12.0 s -> 10.0 s; mass 1350 kg -> 1600 kg; distance while decelerating 13 m -> 8.8 m; time while decelerating 2.0 s -> 1.6 s; graph axes maxima 14.0 -> 12.0 (y), 16.0 -> 12.0 (x); answers: a = 5.5 m/s^2, distance 11 m, W about 9.7 × 10^4 J
notes: check: the mark scheme was corrected after review ((c): 8.8 m in 1.6 s while slowing from 11.0 m/s to 0 is inconsistent, since the average speed would be 5.5 m/s and the...)
**Variant 5: OK** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 1.8 s, the speed of the car is 9.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 9.0 m/s from t = 1.8 s to t = 8.0 s.
(b)(i) [2] On Fig. 1, plot the speed–time graph for the car from t = 0 to t = 8.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 1.8 s.
(c) [4] The car decelerates from 9.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 950 kg. The car travels 13.5 m in 3.0 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 3.8 × 10^{4} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 9.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 9(.0)/1.8 | A1: 5.0 m/s^{2}
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0, 0) and (1.8, 9.0) | B1: horizontal line from 1.8 s to 8.0 s at 9.0 m/s
(b)(ii) [2] C1: area under speed-time graph (between 0 s and 1.8 s) OR average speed × time OR 0.5 × 9.0 × 1.8 | A1: 8.1 m
(c) [4] B1: (W =) F × d | C1: F = ma OR F(Δ)t = mΔv | A1: F = (950 × 9.0) ÷ 3.0 OR 2850 (N) OR (a =) 3.0 m/s^{2} | A1: W = 2850 × 13.5 = 38 475 (J) (= 3.8 × 10^{4} J)
(d) [2] B1: any sensible suggestion that increases the stopping distance, e.g. wet / icy road OR worn brakes OR worn tyres | B1: explanation to match suggestion, e.g. less friction between tyres and road so the braking force / deceleration is smaller
```
changed: final speed of acceleration phase 13.0 m/s -> 9.0 m/s; time of acceleration 3.2 s -> 1.8 s; end of constant-speed phase 12.0 s -> 8.0 s; mass 1350 kg -> 950 kg; distance while decelerating 13 m -> 13.5 m; time while decelerating 2.0 s -> 3.0 s; graph axes maxima 14.0 -> 10.0 (y), 16.0 -> 10.0 (x); answers: a = 5.0 m/s^2, distance 8.1 m, W about 3.8 × 10^4 J
notes: check: The deceleration data in (c) are physically inconsistent: stopping from 9.0 m/s in 3.0 s should cover 13.5 m (average 4.5 × 3.0 = 13.5), which is consistent, so no problem.
![alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-5-q1.png](alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-5-q1.png)
![alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-5-q2.png](alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-5-q2.png)
![alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-5-ms1.png](alternatives-figures-pilot2-images/physics-p4-p4-92-numbers-5-ms1.png)

### numbers p4-390 (applicable: True, control right: False, 17 calls, $0.137)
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
**Variant 1: OK** (solver: uncertain, blind score 5/5)
**Rewritten**
```
Fig. 1 shows a circuit. A 9.0 V cell is connected in series with a fixed resistor R_out of resistance 2.0 kΩ and a variable resistor R. V_out is the potential difference across R_out, measured between the two open terminals.
[figure] circuit: supply cell, in series resistor R_out, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the value of R is 4.0 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 2.4 mA.

Calculate the charge that flows through the circuit in 200 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow/sliding contact pointing at the body of the resistor, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R = R_out / R OR V_out = 9.0 × 2.0 / (2.0 + 4.0) OR V_R = 2 V_out | A1: 3.0 V
(b)(ii) [2] C1: I = Q / t OR Q = It OR 2.4 × 10^-3 × 200 | A1: 0.48 C
```
changed: cell 6.0 V -> 9.0 V; R_out 1.0 kΩ -> 2.0 kΩ; R in (b)(i) 3.0 kΩ -> 4.0 kΩ; current 1.7 mA -> 2.4 mA; time 300 s -> 200 s; answers: 1.5 V -> 3.0 V, 0.51 C -> 0.48 C
notes: check: The circuit is described differently from the original: V_out is across R_out only, in a simple series circuit with a voltmeter. The original has V_out across R_out with the same arrangement, so the...
**Variant 2: FAILED: the mark scheme is still wrong after one repair: (b)(i): 12 × 1.5/(1.5+2.5) = 12 × 0.375 = 4.5 V, which is correct. (b)(ii): 2.8×10^-3 × 150 = 0.42 C, which is correct. No arithmetic fault. The stray '(b)...** (solver: uncertain, blind score 4/5)
**Rewritten**
```
Fig. 1 shows a circuit. A 12 V cell is connected in series with a fixed resistor R_out of resistance 1.5 kΩ and a variable resistor R. V_out is the potential difference across R_out, measured between the two open terminals.
[figure] circuit: supply cell, in series resistor R_out, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the value of R is 2.5 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 2.8 mA.

Calculate the charge that flows through the circuit in 150 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow/sliding contact pointing at the body of the resistor, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R = R_out / R OR V_out = 12 × 1.5 / (1.5 + 2.5) | A1: 4.5 V
(b)(ii) [2] C1: I = Q / t OR Q = It OR 2.8 × 10^-3 × 150 | A1: 0.42 C
```
changed: cell 6.0 V -> 12 V; R_out 1.0 kΩ -> 1.5 kΩ; R in (b)(i) 3.0 kΩ -> 2.5 kΩ; current 1.7 mA -> 2.8 mA; time 300 s -> 150 s; answers: 1.5 V -> 4.5 V, 0.51 C -> 0.42 C
notes: check: the mark scheme was corrected after review ((b)(i): 12 × 1.5/(1.5+2.5) = 4.5 V, which is correct. (b)(ii): 2.8e-3 × 150 = 0.42 C, which is correct. No fault found.)
**Variant 3: FAILED: part (b)(i): the working 'V_out = 9.0 × 2.0 / (2.0 + 4.0) = 3.0' is not a plain arithmetic expression; part (b)(i): the working 'V_out = 9.0 × 2.0 / (2.0 + 4.0) = 3.0' is not a plain arithmetic expression** (solver: uncertain, blind score 5/5)
**Rewritten**
```
A potential divider circuit is set up as shown in Fig. 1. The cell has an e.m.f. of 9.0 V. The fixed resistor R_out has a resistance of 2.0 kΩ and is in series with a variable resistor R. V_out is the potential difference across R_out, measured between the two open terminals.
[figure] circuit: supply battery, in series resistor R_out, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the value of R is 4.0 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 2.4 mA. Calculate the charge that flows through the circuit in 250 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow or sliding contact pointing at the resistor body, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out / V_R = R_out / R = 2.0 / 4.0 OR V_R = 2 × V_out OR V_out = 9.0 × 2.0 / (2.0 + 4.0) OR I = 9.0 / (6.0 × 10^3) = 1.5 × 10^-3 A (accept kΩ used consistently) | A1: 3.0 V
(b)(ii) [2] C1: I = Q / t OR Q = It OR 2.4 × 10^{-3} × 250 | A1: 0.60 C
```
changed: cell e.m.f. 6.0 V -> 9.0 V; R_out 1.0 kΩ -> 2.0 kΩ; R in (b)(i) 3.0 kΩ -> 4.0 kΩ; current 1.7 mA -> 2.4 mA; time 300 s -> 250 s
notes: check: the mark scheme was corrected after review ((b)(i) The alternative 'V_R = 2 V_out' is wrong. V_R/V_out = R/R_out = 4.0/2.0 = 2, so V_R = 2 V_out is correct. The...)
**Variant 4: OK** (solver: uncertain, blind score 5/5)
**Rewritten**
```
A potential divider circuit is set up as shown in Fig. 1. The cell has an e.m.f. of 12 V. The fixed resistor R_out has a resistance of 1.5 kΩ and is in series with a variable resistor R. V_out is the potential difference across R_out, measured between the two open terminals.
[figure] circuit: supply battery, in series resistor R_out, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit.
(b)(i) [2] Calculate the value of V_out when the value of R is 2.5 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 1.2 mA. Calculate the charge that flows through the circuit in 400 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow or sliding contact pointing at the resistor body, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_out = 12 × 1.5 / (1.5 + 2.5) OR V_out / V_R = R_out / R | A1: 4.5 V
(b)(ii) [2] C1: I = Q / t OR Q = It OR 1.2 × 10^{-3} × 400 | A1: 0.48 C
```
changed: cell e.m.f. 6.0 V -> 12 V; R_out 1.0 kΩ -> 1.5 kΩ; R in (b)(i) 3.0 kΩ -> 2.5 kΩ; current 1.7 mA -> 1.2 mA; time 300 s -> 400 s
notes: check: the mark scheme was corrected after review ((b)(i) 12 × 1.5/(1.5 + 2.5) = 12 × 1.5/4.0 = 4.5 V, which is correct. (b)(ii) 1.2 × 10^-3 × 400 = 0.48 C, which is...)

### numbers p4-404 (applicable: True, control right: True, 18 calls, $0.165)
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
**Variant 1: FAILED: the mark scheme is still wrong after one repair: Variant 1 total R = 900 Ω, I = 9.0/900 = 0.010 A, p.d. across Y = 0.010 × 600 = 6.0 V. All correct.** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 9.0 V.
Component Y has a resistance of 600 Ω.
In a brightly lit room, the resistance of component X is 300 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 9.0/600 or 9.0/300 or 9.0/900 OR (R_total =) 900 (Ω) | A1: 0.010 A
(a)(iii)2 [1] 6.0 V (ecf from current)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic camera exposure
```
changed: e.m.f. 12 V -> 9.0 V; resistance of Y 400 Ω -> 600 Ω; resistance of X in bright light 350 Ω -> 300 Ω; current 0.016 A -> 0.010 A; p.d. across Y 6.4 V -> 6.0 V
notes: check: the mark scheme was corrected after review (Part (a)(iii)1: R_total = 600 + 300 = 900 Ω, I = 9.0/900 = 0.010 A, which is correct. Part (a)(iii)2: V = 0.010 × 600 =...)
**Variant 2: FAILED: the mark scheme is still wrong after one repair: Variant 2 total R = 300 Ω, I = 6.0/300 = 0.020 A, p.d. across Y = 0.020 × 200 = 4.0 V. All correct.** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 6.0 V.
Component Y has a resistance of 200 Ω.
In a brightly lit room, the resistance of component X is 100 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 6.0/200 or 6.0/100 or 6.0/300 OR (R_total =) 300 (Ω) | A1: 0.020 A
(a)(iii)2 [1] 4.0 V (ecf from current)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic camera exposure
```
changed: e.m.f. 12 V -> 6.0 V; resistance of Y 400 Ω -> 200 Ω; resistance of X in bright light 350 Ω -> 100 Ω; current 0.016 A -> 0.020 A; p.d. across Y 6.4 V -> 4.0 V
notes: check: the mark scheme was corrected after review (Part (a)(iii)1: R_total = 200 + 100 = 300 Ω, I = 6.0/300 = 0.020 A, which is correct. Part (a)(iii)2: V = 0.020 × 200 =...)
**Variant 3: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 9.0 V.
Component Y has a resistance of 500 Ω.
In a brightly lit room, the resistance of component X is 250 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (R_total =) 750 (Ω) OR (I =) V/R in any form OR 9.0/750 | A1: 0.012 A
(a)(iii)2 [1] 6.0 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic camera exposure
```
changed: e.m.f. 12 V -> 9.0 V; resistance of Y 400 Ω -> 500 Ω; resistance of X in bright light 350 Ω -> 250 Ω; current 0.016 A -> 0.012 A; p.d. across Y 6.4 V -> 6.0 V
**Variant 4: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 10 V.
Component Y has a resistance of 280 Ω.
In a brightly lit room, the resistance of component X is 220 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (R_total =) 500 (Ω) OR (I =) V/R in any form OR 10/500 | A1: 0.020 A
(a)(iii)2 [1] 5.6 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic camera exposure
```
changed: e.m.f. 12 V -> 10 V; resistance of Y 400 Ω -> 280 Ω; resistance of X in bright light 350 Ω -> 220 Ω; current 0.016 A -> 0.020 A; p.d. across Y 6.4 V -> 5.6 V
notes: check: the mark scheme was corrected after review ((a)(iii)1: total resistance 280 + 220 = 500 Ω, so I = 10/500 = 0.020 A, which is correct. (a)(iii)2: p.d. across Y =...)
**Variant 5: FAILED: not needed (enough variants already)** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 15 V.
Component Y has a resistance of 480 Ω.
In a brightly lit room, the resistance of component X is 520 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large.
State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (R_total =) 1000 (Ω) OR (I =) V/R in any form OR 15/1000 | A1: 0.015 A
(a)(iii)2 [1] 7.2 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night) / automatic camera exposure
```
changed: e.m.f. 12 V -> 15 V; resistance of Y 400 Ω -> 480 Ω; resistance of X in bright light 350 Ω -> 520 Ω; current 0.016 A -> 0.015 A; p.d. across Y 6.4 V -> 7.2 V
notes: check: the solver raised a concern: Fig. 1 is not shown, so the position for the voltmeter is assumed to be across Y; otherwise the question is consistent.

### numbers p4-417 (applicable: False, control right: None, 1 calls, $0.015)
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
Not applicable: The question needs one graph showing two lines at once (a straight resistor line and a thermistor curve that cross), but a drawable graph figure holds only one set of points with one line style.

### numbers p4-428 (applicable: True, control right: False, 7 calls, $0.164)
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
**Variant 1: FAILED: most of the original's numbers are still there (8): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp. Fig. 2 shows the circuit used later in the question.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.15); (1, 0.3); (2, 0.38); (4, 0.5); (6, 0.6); (8, 0.68); (9, 0.71), line: cur
[figure] circuit: supply battery, in series switch, parallel branches [['lamp L1'], ['lamp L2'], ['lamp L3'], ['lamp L4']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 6.0 V.

Calculate, for normal brightness,
(b)(i) [3] the resistance of the lamp,
(b)(ii) [2] the power of the lamp.
(c) [0] Four of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2.

Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 R = V/I in any form | C1 6.0 / 0.60 (current 0.60 A read from graph) | A1 10 Ω
(b)(ii) [2] C1 P = IV OR 0.60 × 6.0 OR I^2R OR V^2/R OR 0.60^2 × candidate's (b)(i) OR 6.0^2 / candidate's (b)(i) | A1 3.6 W (ecf from (b)(i))
(c) [0] 
(c)(i) [1] B1 6.0 V
(c)(ii) [1] B1 (4 × 0.60 =) 2.4 A
```
changed: normal p.d. 8.0 V -> 6.0 V; current at normal brightness 0.72 A -> 0.60 A; number of lamps 5 -> 4; graph points re-drawn: 0.15 A at 0.5 V, 0.30 A at 1.0 V, 0.38 A at 2.0 V, 0.50 A at 4.0 V, 0.60 A at 6.0 V, 0.68 A at 8.0 V, 0.71 A at 9.0 V; (a)(ii) range changed to match: resistance increases from 1.0 V to 8.0 V (unchanged); answers: R = 10 Ω, P = 3.6 W, e.m.f. 6.0 V, current 2.4 A
**Variant 2: FAILED: Fig. 2: keep the circuit small: at most 5 series components, 4 branches of up to 3 components** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp. Fig. 2 shows the circuit used later in the question.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.11); (1, 0.22); (2, 0.33); (3, 0.4); (4, 0.45); (6, 0.52); (8, 0.58); (9, 0.6
[figure] circuit: supply battery, in series switch, parallel branches [['lamp L1'], ['lamp L2'], ['lamp L3'], ['lamp L4'], ['lamp L5'], ['lamp L6']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 4.0 V.

Calculate, for normal brightness,
(b)(i) [3] the resistance of the lamp,
(b)(ii) [2] the power of the lamp.
(c) [0] Six of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2.

Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 R = V/I in any form | C1 4.0 / 0.45 (current 0.45 A read from graph) | A1 8.9 Ω (accept 9 Ω)
(b)(ii) [2] C1 P = IV OR 0.45 × 4.0 OR I^2R OR V^2/R OR 0.45^2 × candidate's (b)(i) OR 4.0^2 / candidate's (b)(i) | A1 1.8 W (ecf from (b)(i); accept 1.7 W to 1.8 W depending on rounding)
(c) [0] 
(c)(i) [1] B1 4.0 V
(c)(ii) [1] B1 (6 × 0.45 =) 2.7 A
```
changed: normal p.d. 8.0 V -> 4.0 V; current at normal brightness 0.72 A -> 0.45 A; number of lamps 5 -> 6; graph points re-drawn: 0.11 A at 0.5 V, 0.22 A at 1.0 V, 0.33 A at 2.0 V, 0.40 A at 3.0 V, 0.45 A at 4.0 V, 0.52 A at 6.0 V, 0.58 A at 8.0 V, 0.60 A at 9.0 V; answers: R = 8.9 Ω, P = 1.8 W, e.m.f. 4.0 V, current 2.7 A
**Variant 3: OK** (solver: uncertain, blind score 9/9)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.1); (1, 0.2); (2, 0.3); (4, 0.41); (6, 0.5); (8, 0.57); (9, 0.6), line: curve
[figure] circuit: supply dc, in series switch, parallel branches [['lamp L1'], ['lamp L2'], ['lamp L3']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 9.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 6.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Three of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2. Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 R = V/I in any form (or correct rearrangement) | C1 Current read from graph as 0.50 A and substituted: 6.0 / 0.50 | A1 12 Ω
(b)(ii) [2] C1 P = IV OR 0.50 × 6.0 OR I^2R OR V^2/R using candidate's (b)(i) (ecf) | A1 3.0 W
(c) [0] 
(c)(i) [1] B1 6.0 V
(c)(ii) [1] A1 (3 × 0.50 =) 1.5 A
```
changed: graph values changed (0.20 A at 1.0 V, 0.50 A at 6.0 V, 0.57 A at 8.0 V, 0.60 A at 9.0 V); normal p.d. 8.0 V -> 6.0 V; normal current 0.72 A -> 0.50 A; number of lamps 5 -> 3; resistance 11 Ω -> 12 Ω; power 5.8 W -> 3.0 W; e.m.f. 8.0 V -> 6.0 V; supply current 3.6 A -> 1.5 A; (a)(ii) range 1.0-8.0 V -> 1.0-9.0 V
notes: check: Graph data differ from the original: the line is only roughly straight up to 1 V (0.2 A at 1 V), and the curve is read at 6.0 V (0.50 A). Number of lamps is 3 and the fig. is referenced in (c)....
**Variant 4: FAILED: most of the original's numbers are still there (8): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.14); (1, 0.28); (2, 0.38); (4, 0.46); (5, 0.5); (6, 0.53); (8, 0.58), line: c
[figure] circuit: supply dc, in series switch, parallel branches [['lamp L1'], ['lamp L2'], ['lamp L3'], ['lamp L4']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 5.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Four of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2. Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 R = V/I in any form (or correct rearrangement) | C1 Current read from graph as 0.50 A and substituted: 5.0 / 0.50 | A1 10 Ω
(b)(ii) [2] C1 P = IV OR 0.50 × 5.0 OR I^2R OR V^2/R using candidate's (b)(i) (ecf) | A1 2.5 W
(c) [0] 
(c)(i) [1] B1 5.0 V
(c)(ii) [1] A1 (4 × 0.50 =) 2.0 A
```
changed: graph values changed (0.28 A at 1.0 V, 0.38 A at 2.0 V, 0.50 A at 5.0 V, 0.58 A at 8.0 V); normal p.d. 8.0 V -> 5.0 V; normal current 0.72 A -> 0.50 A; number of lamps 5 -> 4; resistance 11 Ω -> 10 Ω; power 5.8 W -> 2.5 W; e.m.f. 8.0 V -> 5.0 V; supply current 3.6 A -> 2.0 A
**Variant 5: OK** (solver: uncertain, blind score 9/9)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.16); (1, 0.32); (2, 0.43); (3, 0.5); (4, 0.55); (6, 0.6); (8, 0.66), line: cu
[figure] circuit: supply dc, in series switch, parallel branches [['lamp L1'], ['lamp L2']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 6.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 3.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Two of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2. Determine
(c)(i) [1] the electromotive force (e.m.f.) of the power supply,
(c)(ii) [1] the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 R = V/I in any form (or correct rearrangement) | C1 Current read from graph as 0.50 A and substituted: 3.0 / 0.50 | A1 6.0 Ω
(b)(ii) [2] C1 P = IV OR 0.50 × 3.0 OR I^2R OR V^2/R using candidate's (b)(i) (ecf) | A1 1.5 W
(c) [0] 
(c)(i) [1] B1 3.0 V
(c)(ii) [1] A1 (2 × 0.50 =) 1.0 A
```
changed: graph values changed (0.32 A at 1.0 V, 0.50 A at 3.0 V, 0.60 A at 6.0 V, 0.66 A at 8.0 V); normal p.d. 8.0 V -> 3.0 V; normal current 0.72 A -> 0.50 A; number of lamps 5 -> 2; resistance 11 Ω -> 6.0 Ω; power 5.8 W -> 1.5 W; e.m.f. 8.0 V -> 3.0 V; supply current 3.6 A -> 1.0 A; (a)(ii) range 1.0-8.0 V -> 1.0-6.0 V
notes: check: The graph is a curve with points (2, 0.43), (3, 0.5), so 0.50 A at 3.0 V is readable. The original used a value at the top of the range, but the skills and steps are the same. Two lamps in parallel...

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
Not applicable: Part (a) needs a printed solenoid-and-battery diagram for the student to draw the magnetic field on, and none of the available figure kinds (graph, grid, circuit, scale) can draw a solenoid.

### numbers p4-598 (applicable: True, control right: True, 6 calls, $0.053)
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
**Variant 1: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
A car travels at a speed of 24 m/s. The driver applies the brakes when he sees a red traffic light. Fig. 1 shows the speed–time graph for the car.
[figure] graph, x: time / s (0 to 6), y: speed / m/s (0 to 25), crosses at (0, 24); (0.5, 24); (1, 24); (2, 18); (3, 12); (4, 6); (5, 0), line: none
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 5.0 s.
(c) [3] Calculate the deceleration of the car between time = 1.0 s and time = 5.0 s.
-- mark scheme --
(a) [1] B1: 18 m/s (accept 17.5 to 18.5)
(b) [3] C1: distance = area under graph | C1: (24 × 1.0) + 1/2 (24 × 4.0) OR 24 + 48 OR [(1.0 + 5.0) ÷ 2] × 24 | A1: 72 m
(c) [3] C1: deceleration = (Δ)v ÷ Δt OR gradient | C1: (0 –) 24 ÷ (5.0 – 1.0) OR 24 ÷ 4.0 | A1: 6.0 m/s^{2}
```
changed: initial speed 20 m/s -> 24 m/s; braking starts 0.5 s -> 1.0 s; car stops at 4.0 s -> 5.0 s; times in parts (b) and (c) changed to match; axis x_max 5 -> 6; answers: (a) 18 m/s, (b) 72 m, (c) 6.0 m/s^2
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
A car travels at a speed of 15 m/s. The driver applies the brakes when he sees a red traffic light. Fig. 1 shows the speed–time graph for the car.
[figure] graph, x: time / s (0 to 4), y: speed / m/s (0 to 20), crosses at (0, 15); (0.5, 15); (1, 15); (1.5, 11.25); (2, 7.5); (2.5, 3.75); (3, 0), line: none
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 3.0 s.
(c) [3] Calculate the deceleration of the car between time = 1.0 s and time = 3.0 s.
-- mark scheme --
(a) [1] B1: 7.5 m/s (accept 7.0 to 8.0)
(b) [3] C1: distance = area under graph | C1: (15 × 1.0) + 1/2 (15 × 2.0) OR 15 + 15 OR [(1.0 + 3.0) ÷ 2] × 15 | A1: 30 m
(c) [3] C1: deceleration = (Δ)v ÷ Δt OR gradient | C1: (0 –) 15 ÷ (3.0 – 1.0) OR 15 ÷ 2.0 | A1: 7.5 m/s^{2}
```
changed: initial speed 20 m/s -> 15 m/s; braking starts 0.5 s -> 1.0 s; car stops at 4.0 s -> 3.0 s; times in parts (b) and (c) changed to match; axis x_max 5 -> 4, y_max 25 -> 20; answers: (a) 7.5 m/s, (b) 30 m, (c) 7.5 m/s^2

### context p4-11 (applicable: True, control right: True, 6 calls, $0.094)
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
**Variant 1: OK** (solver: agree, blind score 7/7, Cyclist on a straight road)
**Rewritten**
```
The motion of a cyclist along a straight road is shown by four graphs. Fig. 1 and Fig. 2 are speed-time graphs, called graph A and graph B. Fig. 3 and Fig. 4 are distance-time graphs, called graph C and graph D.
[figure] graph, x: t / s (0 to 10), y: v / m/s (0 to 12), crosses at (0, 12); (2, 9.6); (4, 7.2); (6, 4.8); (8, 2.4); (10, 0), line: straight
[figure] graph, x: t / s (0 to 10), y: v / m/s (0 to 12), crosses at (0, 0); (2, 0.48); (4, 1.92); (6, 4.32); (8, 7.68); (10, 12), line: curve
[figure] graph, x: t / s (0 to 10), y: s / m (0 to 100), crosses at (0, 0); (2, 26); (4, 48); (6, 66); (8, 80); (10, 90), line: curve
[figure] graph, x: t / s (0 to 10), y: s / m (0 to 70), crosses at (0, 0); (2, 12); (4, 24); (6, 36); (8, 48); (10, 60), line: straight
(a) [1] State what is meant by the acceleration of a cyclist.
(b) [0] Fig. 1 and Fig. 2 show speed-time graphs A and B for the cyclist. Fig. 3 and Fig. 4 show distance-time graphs C and D for the cyclist.
(b)(i) [2] Describe the motion of the cyclist shown by graph A (Fig. 1).
(b)(ii) [2] Describe the motion of the cyclist shown by graph B (Fig. 2).
(b)(iii) [1] Describe the motion of the cyclist shown by graph C (Fig. 3).
(b)(iv) [1] Describe the motion of the cyclist shown by graph D (Fig. 4).
-- mark scheme --
(a) [1] B1: rate of change of velocity OR change in speed per unit time / s
(b) [0] 
(b)(i) [2] B1: deceleration OR slowing down OR speed decreasing | B1: constant / uniform deceleration (speed decreases at a constant rate) down to zero
(b)(ii) [2] B1: acceleration OR speeding up OR speed increasing | B1: increasing acceleration (gradient of the graph increases)
(b)(iii) [1] B1: decreasing speed / velocity OR deceleration
(b)(iv) [1] B1: constant speed
```
changed: setting: general motion changed to a cyclist; graph A: line from 12 m/s at 0 s to 0 m/s at 10 s; graph B: curve v = 0.12t^2 up to 12 m/s; graph C: curve s = 14t - 0.5t^2 up to 90 m; graph D: line s = 6t up to 60 m; each graph is now a separate figure, Fig. 1 to Fig. 4; reworded the parts for the cyclist
notes: check: Command word in (a) changes from 'Define' to 'State what is meant by', which is equivalent. Numerical values are added to the graphs but are not needed for the answers.
**Variant 2: OK** (solver: agree, blind score 7/7, Lorry on a motorway)
**Rewritten**
```
A lorry travels along a straight motorway. Its motion is shown by four graphs. Fig. 1 and Fig. 2 are speed-time graphs, called graph A and graph B. Fig. 3 and Fig. 4 are distance-time graphs, called graph C and graph D.
[figure] graph, x: t / s (0 to 8), y: v / m/s (0 to 20), crosses at (0, 20); (2, 15); (4, 10); (6, 5); (8, 0), line: straight
[figure] graph, x: t / s (0 to 8), y: v / m/s (0 to 20), crosses at (0, 0); (2, 1); (4, 4); (6, 9); (8, 16), line: curve
[figure] graph, x: t / s (0 to 8), y: s / m (0 to 120), crosses at (0, 0); (2, 34); (4, 64); (6, 90); (8, 112), line: curve
[figure] graph, x: t / s (0 to 8), y: s / m (0 to 100), crosses at (0, 0); (2, 20); (4, 40); (6, 60); (8, 80), line: straight
(a) [1] Define the acceleration of a lorry.
(b) [0] Fig. 1 and Fig. 2 show speed-time graphs A and B for the lorry. Fig. 3 and Fig. 4 show distance-time graphs C and D for the lorry.
(b)(i) [2] Describe the motion of the lorry shown by graph A (Fig. 1).
(b)(ii) [2] Describe the motion of the lorry shown by graph B (Fig. 2).
(b)(iii) [1] Describe the motion of the lorry shown by graph C (Fig. 3).
(b)(iv) [1] Describe the motion of the lorry shown by graph D (Fig. 4).
-- mark scheme --
(a) [1] B1: rate of change of velocity OR change in speed per unit time / s
(b) [0] 
(b)(i) [2] B1: deceleration OR slowing down OR speed decreasing | B1: constant / uniform deceleration (speed decreases at a constant rate) down to zero
(b)(ii) [2] B1: acceleration OR speeding up OR speed increasing | B1: increasing acceleration (gradient of the graph increases)
(b)(iii) [1] B1: decreasing speed / velocity OR deceleration
(b)(iv) [1] B1: constant speed
```
changed: setting: general motion changed to a lorry on a motorway; graph A: line from 20 m/s at 0 s to 0 m/s at 8 s; graph B: curve v = 0.25t^2 up to 16 m/s; graph C: curve s = 18t - 0.5t^2 up to 112 m; graph D: line s = 10t up to 80 m; time axis now runs to 8 s; each graph is now a separate figure, Fig. 1 to Fig. 4; reworded the parts for the lorry
notes: check: Fig. 1 is a speed-time graph that falls to zero at 8 s, so graph A is correct. Graph B (Fig. 2) is a curve whose gradient increases. Graph C (Fig. 3) is a curve whose gradient decreases, and graph D...
