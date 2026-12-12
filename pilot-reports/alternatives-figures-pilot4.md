# Structured questions: rewriting pilot (physics-p4, 13 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.27** (270,543 tokens in, 98,188 out, 99 calls) in 11.1 minutes.

## numbers

- Tried 10; the AI judged 8 applicable (not applicable: {'The question depends on one graph showing two different lines (a straight resistor line an': 1, 'Part (a) needs the student to draw field lines on a printed solenoid diagram, and the avai': 1}).
- Variants written: 23; passed every check: **15**; blind solver agreed: 5; uncertain (it lost marks on the original): 8; questions where it did: 4.
- Questions with at least one good variant: 8 of 8.
- Cost US$0.865 for 68 calls (about US$0.086 per question).
- Why variants failed:
  - 2 x the text contains '...': write everything out in full
  - 2 x the blind solver lost marks on calculation part (c)
  - 1 x the blind solver lost marks on calculation part (a)
  - 1 x part (b)(ii): the working 'P = IV = 0.70 × 10.0 = 7.0 W' is not a plain arithmetic expression
  - 1 x Fig. 2: keep the circuit small: at most 5 series components, 4 branches of up to 3 components
  - 1 x most of the original's numbers are still there (8): change the inputs

## context

- Tried 3; the AI judged 3 applicable (not applicable: none).
- Variants written: 9; passed every check: **5**; blind solver agreed: 6; uncertain (it lost marks on the original): 2; questions where it did: 1.
- Questions with at least one good variant: 3 of 3.
- Cost US$0.408 for 31 calls (about US$0.136 per question).
- Why variants failed:
  - 1 x the mark scheme is still wrong after one repair: The (a)(ii) accepted range '5400 N to 6600 N for a in the range 35 to 4
  - 1 x part (a)(ii): the working 'F - mg = ma so F = m(a + g) = 45 × (35 + 10) = 2025 N' is not a plain arithmetic expression
  - 1 x the mark scheme is still wrong after one repair: (a)(ii) The accepted range 5400 N to 6600 N is not consistent with the 
  - 1 x the mark scheme is still wrong after one repair: (a)(ii) The answer 45 × (35+10) = 2025 N is correct, but the ecf range 

## Every question

### numbers p4-2 (applicable: True, control right: True, 10 calls, $0.141)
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
**Variant 1: FAILED: the text contains '...': write everything out in full** (solver: n/a)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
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
(a)(i) [1] B1: (a scalar) does not have direction
(a)(ii) [1] B1: energy and temperature (both required)
(b) [1] B1: straight line with non-zero gradient
(c) [4] B1: scale of 1 cm : 1 m/s or larger stated and used | B1: two arrows/lines (8.0 and 4.5 at right angles) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1: resultant 9.0 to 9.4 m/s (calculated value 9.2 m/s) | B1: angle below the east-west line (towards south of west) 28.0° to 31.0° (calculated 29.4°) OR bearing 239° to 242°
```
changed: boat speed 6.5 m/s -> 8.0 m/s; water speed 3.5 m/s -> 4.5 m/s; resultant 7.4 m/s -> 9.2 m/s; angle 28.3° -> 29.4° below west (bearing about 241°)
**Variant 2: FAILED: the text contains '...': write everything out in full** (solver: n/a)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 5.0 m/s relative to the water. The water is moving due south at 2.4 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...
size of resultant velocity = ...
direction of resultant = ...
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction
(a)(ii) [1] B1: energy and temperature (both required)
(b) [1] B1: straight line with non-zero gradient
(c) [4] B1: scale of 1 cm : 1 m/s or larger stated and used | B1: two arrows/lines (5.0 and 2.4 at right angles) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1: resultant 5.3 to 5.8 m/s (calculated value 5.5 m/s) | B1: angle below the east-west line (towards south of west) 24.0° to 27.0° (calculated 25.6°) OR bearing 243° to 246°
```
changed: boat speed 6.5 m/s -> 5.0 m/s; water speed 3.5 m/s -> 2.4 m/s; resultant 7.4 m/s -> 5.5 m/s; angle 28.3° -> 25.6° below west (bearing about 244°)
**Variant 3: FAILED: the blind solver lost marks on calculation part (c)** (solver: disagree, blind score 6/7)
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

scale
size of resultant velocity
direction of resultant
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction
(a)(ii) [1] B1: energy and temperature (both required)
(b) [1] B1: straight line and non-zero gradient
(c) [4] B1: scale of at least 1 cm : 1 m/s stated and used | B1: two arrows/lines (7.5 and 4.0 at right angles) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1: size of resultant 8.3 to 8.7 m/s (correct value 8.5 m/s) | B1: direction 26.5° to 29.5° south of west (below the east-west line) OR bearing 240.5° to 243.5°
```
changed: boat speed 6.5 m/s -> 7.5 m/s; water speed 3.5 m/s -> 4.0 m/s; resultant 7.4 m/s -> 8.5 m/s; angle 28° -> 28.1° south of west (bearing 241.9°)
notes: check: the solver raised a concern: Fig. 1 is only described as a blank grid, so axes and scale are not visible; the answer for (b) assumes distance on the y-axis and time on the x-axis.
**Variant 4: FAILED: the blind solver lost marks on calculation part (c)** (solver: disagree, blind score 6/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 5.5 m/s relative to the water. The water is moving due south at 2.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale
size of resultant velocity
direction of resultant
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction
(a)(ii) [1] B1: energy and temperature (both required)
(b) [1] B1: straight line and non-zero gradient
(c) [4] B1: scale of at least 1 cm : 1 m/s stated and used | B1: two arrows/lines (5.5 and 2.5 at right angles) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1: size of resultant 5.8 to 6.2 m/s (correct value 6.0 m/s) | B1: direction 23° to 26° south of west (below the east-west line) OR bearing 244° to 247°
```
changed: boat speed 6.5 m/s -> 5.5 m/s; water speed 3.5 m/s -> 2.5 m/s; resultant 7.4 m/s -> 6.0 m/s; angle 28° -> 24.4° south of west (bearing 245.6°)
**Variant 5: OK** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 8.0 m/s relative to the water. The water is moving due south at 5.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale
size of resultant velocity
direction of resultant
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction
(a)(ii) [1] B1: energy and temperature (both required)
(b) [1] B1: straight line and non-zero gradient
(c) [4] B1: scale of at least 1 cm : 1 m/s stated and used | B1: two arrows/lines (8.0 and 5.5 at right angles) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1: size of resultant 9.5 to 9.9 m/s (correct value 9.7 m/s) | B1: direction 33° to 36° south of west (below the east-west line) OR bearing 234° to 237°
```
changed: boat speed 6.5 m/s -> 8.0 m/s; water speed 3.5 m/s -> 5.5 m/s; resultant 7.4 m/s -> 9.7 m/s; angle 28° -> 34.5° south of west (bearing 235.5°)
notes: check: the solver raised a concern: Fig. 1 is a blank grid with no axes labelled or scales given, but this does not prevent a sketch being made; otherwise no problem.; check: Only the numbers in (c) change; the figure description says a blank grid rather than axes, a trivial difference.; check: the mark scheme was corrected after review (Direction range is wrong: the angle south of west is arctan(5.5/8.0) = 34.5° from the west line, so 33° to 36° is fine...)
![alternatives-figures-pilot4-images/physics-p4-p4-2-numbers-5-q1.png](alternatives-figures-pilot4-images/physics-p4-p4-2-numbers-5-q1.png)
![alternatives-figures-pilot4-images/physics-p4-p4-2-numbers-5-q2.png](alternatives-figures-pilot4-images/physics-p4-p4-2-numbers-5-q2.png)
![alternatives-figures-pilot4-images/physics-p4-p4-2-numbers-5-ms1.png](alternatives-figures-pilot4-images/physics-p4-p4-2-numbers-5-ms1.png)

### numbers p4-17 (applicable: True, control right: False, 8 calls, $0.088)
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
**Variant 1: OK** (solver: uncertain, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 6.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 11.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 40 m/s and decelerates uniformly at 0.30 m/s^{2} for 100 s. On Fig. 2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1: straight line from (0,0) to (10,60) | B1: gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (11.0 – 6.0) ÷ 10 OR 5.0 ÷ 10 | A1: (a =) 0.50 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping downwards starting at 40 m/s on the speed axis at time = 0 | B1: line ends at 10 m/s at time = 100 s, i.e. from (0,40) to (100,10)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (40 + 10) ÷ 2 OR 100 × 10 + ½ (100 × 30) OR 4000 – ½ × 0.30 × 100^{2} | A1: 2500 m
```
changed: constant speed 5.0 m/s -> 6.0 m/s (line now ends at 60 m); speed at 20 s 9.0 m/s -> 11.0 m/s (so a = 0.50 m/s^2); initial speed 50 m/s -> 40 m/s; deceleration 0.35 m/s^2 -> 0.30 m/s^2 (final speed 10 m/s); distance 3300 m -> 2500 m
notes: check: judged harder than the original (Constant speed of 6.0 m/s for 10 s gives a distance of 60 m, which is on the 0-80 m axis. However, the (a)(ii) speed of 11.0 m/s is the...)
![alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-1-q1.png](alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-1-q1.png)
![alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-1-q2.png](alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-1-q2.png)
![alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-1-ms1.png](alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 9/9)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
[figure] blank graph grid for the student to plot on
(a) [0] Fig. 1 shows the axes of a distance-time graph for an object moving in a straight line.
(a)(i) [2] 1. On Fig. 1, draw between time = 0 and time = 10 s, the graph for an object moving with a constant speed of 7.0 m/s. Start your graph at distance = 0 m.
2. State the property of the graph that represents speed.
(a)(ii) [2] Between time = 10 s and time = 20 s the object accelerates. The speed at time = 20 s is 10.0 m/s. Calculate the average acceleration between time = 10 s and time = 20 s.
(b) [0] Fig. 2 shows the axes of a speed-time graph for a different object.
(b)(i) [2] The object has an initial speed of 42 m/s and decelerates uniformly at 0.25 m/s^{2} for 100 s. On Fig. 2, draw the graph to represent the motion of the object.
(b)(ii) [3] Calculate the distance travelled by the object from time = 0 to time = 100 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] B1: straight line from (0,0) to (10,70) | B1: gradient / slope
(a)(ii) [2] C1: a = Δv ÷ Δt in any form OR (a =) (10.0 – 7.0) ÷ 10 OR 3.0 ÷ 10 | A1: (a =) 0.30 m/s^{2}
(b) [0] 
(b)(i) [2] B1: straight line sloping downwards starting at 42 m/s on the speed axis at time = 0 | B1: line ends at 17 m/s at time = 100 s, i.e. from (0,42) to (100,17)
(b)(ii) [3] C1: uses area under graph OR average speed × time OR s = ut + ½at^{2} OR v^{2} = u^{2} + 2as | C1: 100 × (42 + 17) ÷ 2 OR 100 × 17 + ½ (100 × 25) OR 4200 – ½ × 0.25 × 100^{2} | A1: 2950 m
```
changed: constant speed 5.0 m/s -> 7.0 m/s (line now ends at 70 m); speed at 20 s 9.0 m/s -> 10.0 m/s, with the speed at 10 s now 7.0 m/s (so a = 0.30 m/s^2); initial speed 50 m/s -> 42 m/s; deceleration 0.35 m/s^2 -> 0.25 m/s^2 (final speed 17 m/s); distance 3300 m -> 2950 m
notes: check: The (a)(i) line reaches 70 m, which is within the 80 m axis. The (b) initial speed of 42 m/s is awkward to read from the 10 m/s axis divisions, which makes plotting slightly harder.; check: the mark scheme was corrected after review ((b)(ii) The final speed is 42 - 0.25×100 = 17 m/s, which is correct. The average is (42+17)/2 = 29.5, and 100 × 29.5 =...)
![alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-2-q1.png](alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-2-q1.png)
![alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-2-q2.png](alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-2-q2.png)
![alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-2-ms1.png](alternatives-figures-pilot4-images/physics-p4-p4-17-numbers-2-ms1.png)

### numbers p4-46 (applicable: True, control right: False, 12 calls, $0.171)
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
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (20, 1); (40, 6); (50, 10.5); (60, 16); (80, 16); (100, 16), line: curve
(a) [2] Use Fig. 1 to calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 40 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0064 m/s^{2}. The total mass of the ship and its passengers is 1.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph OR change in speed / change in time, in any form, OR (16 - 6)/((60 - 40) × 60) | A1: 0.0083 m/s^{2} (accept 0.0075 to 0.0095 for a gradient taken from the steepest part of the curve)
(b) [3] C1: distance = area under graph | C1: 1/2 × (6 + 16) × (20 × 60) + (16 × 40 × 60) in any form | A1: 51 600 m or 52 km (accept 51 000 to 52 500 m)
(c) [0] 
(c)(i) [2] C1: F = ma OR 1.8 × 10^{7} × 0.0064 in any form | A1: 1.2 × 10^{5} N (115 200 N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship)
```
changed: speed reached 15 m/s -> 16 m/s; speed at 40 min 7 m/s -> 6 m/s; start time of (b) 42 min -> 40 min; time to reach constant speed kept at 60 min; curve points changed; acceleration in (c) 0.0087 -> 0.0064 m/s^2; mass 2.3e7 -> 1.8e7 kg
**Variant 2: OK** (solver: uncertain, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 20), crosses at (0, 0); (20, 1); (40, 5); (55, 11); (70, 18); (85, 18); (100, 18), line: curve
(a) [2] Use Fig. 1 to calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 55 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0052 m/s^{2}. The total mass of the ship and its passengers is 3.1 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph OR change in speed / change in time, in any form, OR (18 - 11)/((70 - 55) × 60) | A1: 0.0078 m/s^{2} (accept 0.0070 to 0.0085 for a gradient taken from the steepest part of the curve)
(b) [3] C1: distance = area under graph | C1: 1/2 × (11 + 18) × (15 × 60) + (18 × 30 × 60) in any form | A1: 45 450 m or 45 km (accept 44 500 to 46 000 m)
(c) [0] 
(c)(i) [2] C1: F = ma OR 3.1 × 10^{7} × 0.0052 in any form | A1: 1.6 × 10^{5} N (161 200 N)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship)
```
changed: constant speed 15 m/s -> 18 m/s, reached at 70 min instead of 60 min; curve points changed (5 m/s at 40 min, 11 m/s at 55 min); start time of (b) 42 min -> 55 min; acceleration in (c) 0.0087 -> 0.0052 m/s^2; mass 2.3e7 -> 3.1e7 kg
notes: check: skills or steps differ from the original (Part (b) starts at 55 min, a plotted point, so no reading from the curve is needed. The original starts at 42 min, which is not a plotted...)
![alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-2-q1.png](alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-2-q1.png)
![alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-2-q2.png](alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-2-q2.png)
![alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-2-ms1.png](alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-2-ms1.png)
**Variant 3: OK** (solver: uncertain, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. Between time = 48 min and time = 66 min the graph is a straight line, from 6.0 m/s to 14 m/s. After 66 min the speed stays constant at 14 m/s.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 16), crosses at (0, 0); (16, 0.5); (32, 2.5); (48, 6); (66, 14); (100, 14), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 48 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0072 m/s^{2}. The total mass of the ship and its passengers is 1.8 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph OR change in speed / time in any form, OR (14 - 6.0)/((66 - 48) x 60) (steepest part of graph) | A1: 0.0074 m/s^{2} (accept 0.00741)
(b) [3] C1: distance = area under graph | C1: 1/2(6.0 + 14) x 18 x 60 + (14 x 34 x 60), or 10 800 + 28 560 in any form | A1: 39 000 m or 39 km (accept 39 400 m)
(c) [0] 
(c)(i) [2] C1: F = ma OR 1.8 × 10^{7} × 0.0072 in any form | A1: 1.3 × 10^{5} N (accept 1.30 × 10^{5}, 129 600)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship)
```
changed: steepest section: 7.5 m/s at 42 min -> 6.0 m/s at 48 min; 15 m/s at 60 min -> 14 m/s at 66 min; final constant speed 15 m/s -> 14 m/s; start time in (b) 42 min -> 48 min; acceleration in (c) 0.0087 -> 0.0072 m/s^2; mass 2.3e7 -> 1.8e7 kg; graph curve points re-derived
notes: check: skills or steps differ from the original (Variant states the straight-line section (6.0 to 14 m/s) in the text, so the student no longer has to read values from the graph. The...)
![alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-3-q1.png](alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-3-q1.png)
![alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-3-q2.png](alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-3-q2.png)
![alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-3-ms1.png](alternatives-figures-pilot4-images/physics-p4-p4-46-numbers-3-ms1.png)
**Variant 4: FAILED: not needed (enough variants already)** (solver: uncertain, blind score 8/8)
**Rewritten**
```
A ship sails in a straight line between two ports. Fig. 1 shows the speed-time graph of the ship for the first 100 minutes of its journey between the two ports. Between time = 36 min and time = 54 min the graph is a straight line, from 5.0 m/s to 12 m/s. After 54 min the speed stays constant at 12 m/s.
[figure] graph, x: time / min (0 to 100), y: speed / m/s (0 to 15), crosses at (0, 0); (12, 0.4); (24, 2); (36, 5); (54, 12); (100, 12), line: curve
(a) [2] Calculate the maximum acceleration during the first 100 minutes of the ship's journey.
(b) [3] Calculate the total distance travelled by the ship between time = 36 min and time = 100 min.
(c) [0] At a time not shown on the graph, the acceleration of the ship is 0.0064 m/s^{2}. The total mass of the ship and its passengers is 2.9 × 10^{7} kg.
(c)(i) [2] Calculate the resultant force on the ship.
(c)(ii) [1] Explain why the force on the ship due to the ship's engine is greater than the value you calculated in (c)(i).
-- mark scheme --
(a) [2] C1: acceleration = gradient of graph OR change in speed / time in any form, OR (12 - 5.0)/((54 - 36) x 60) (steepest part of graph) | A1: 0.0065 m/s^{2} (accept 0.00648)
(b) [3] C1: distance = area under graph | C1: 1/2(5.0 + 12) x 18 x 60 + (12 x 46 x 60), or 9180 + 33 120 in any form | A1: 42 000 m or 42 km (accept 42 300 m)
(c) [0] 
(c)(i) [2] C1: F = ma OR 2.9 × 10^{7} × 0.0064 in any form | A1: 1.9 × 10^{5} N (accept 1.86 × 10^{5}, 185 600)
(c)(ii) [1] B1: there is a backward / drag force OR water resistance (acting on the ship)
```
changed: steepest section: 7.5 m/s at 42 min -> 5.0 m/s at 36 min; 15 m/s at 60 min -> 12 m/s at 54 min; final constant speed 15 m/s -> 12 m/s; start time in (b) 42 min -> 36 min; acceleration in (c) 0.0087 -> 0.0064 m/s^2; mass 2.3e7 -> 2.9e7 kg; graph curve points re-derived
notes: check: skills or steps differ from the original (Variant gives the straight-line values in the text, so the graph-reading step is removed. Otherwise the skills and steps match the original.)

### numbers p4-92 (applicable: True, control right: False, 6 calls, $0.094)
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
**Variant 1: OK** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 3.0 s, the speed of the car is 15.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 15.0 m/s from t = 3.0 s to t = 11.0 s.
(b)(i) [2] On Fig. 1, plot the speed-time graph for the car from t = 0 to t = 11.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 3.0 s.
(c) [4] The car decelerates from 15.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1250 kg. The car travels 18 m in 2.4 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 1.4 × 10^{5} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 15.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 15(.0)/3.0 | A1: 5.0 m/s^{2}
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0, 0) and (3.0, 15.0) | B1: horizontal line from 3.0 s to 11.0 s at 15.0 m/s
(b)(ii) [2] C1: area under speed-time graph (between 0 s and 3.0 s) OR average speed × time OR 0.5 × 15.0 × 3.0 | A1: 22.5 m (accept 23 m)
(c) [4] C1: (W =) F × d | C1: F = ma OR FΔt = mΔv | A1: F = (1250 × 15) ÷ 2.4 OR 1250 × 6.25 OR 7812.5 (N) | A1: W = 7812.5 × 18 = 140 625 J (= 1.4 × 10^{5} J)
(d) [2] B1: any sensible suggestion that increases the stopping distance (e.g. wet / icy road, worn tyres or brakes) | B1: explanation to match the suggestion (e.g. less friction so the deceleration / braking force is smaller)
```
changed: final time of the uniform acceleration 3.2 s -> 3.0 s; speed reached 13.0 m/s -> 15.0 m/s; constant-speed period ends 12.0 s -> 11.0 s; mass 1350 kg -> 1250 kg; deceleration speed 13.0 m/s -> 15.0 m/s; deceleration distance 13 m -> 18 m; deceleration time 2.0 s -> 2.4 s; work shown 1.1 × 10^5 J -> 1.4 × 10^5 J; grid axes now 0 to 16 for both
![alternatives-figures-pilot4-images/physics-p4-p4-92-numbers-1-q1.png](alternatives-figures-pilot4-images/physics-p4-p4-92-numbers-1-q1.png)
![alternatives-figures-pilot4-images/physics-p4-p4-92-numbers-1-q2.png](alternatives-figures-pilot4-images/physics-p4-p4-92-numbers-1-q2.png)
![alternatives-figures-pilot4-images/physics-p4-p4-92-numbers-1-ms1.png](alternatives-figures-pilot4-images/physics-p4-p4-92-numbers-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 13/13)
**Rewritten**
```
A car accelerates uniformly in a straight line from rest at time t = 0. At t = 2.8 s, the speed of the car is 11.0 m/s.
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the acceleration of the car.
(a)(ii) [1] Explain in words what is meant by the term acceleration.
(b) [0] The car travels at 11.0 m/s from t = 2.8 s to t = 10.0 s.
(b)(i) [2] On Fig. 1, plot the speed-time graph for the car from t = 0 to t = 10.0 s.
(b)(ii) [2] Determine the distance travelled by the car between t = 0 and t = 2.8 s.
(c) [4] The car decelerates from 11.0 m/s to 0 m/s at a constant deceleration. The mass of the car is 1500 kg. The car travels 11 m in 2.0 s as it decelerates.

Show that the work done by the car as it decelerates is approximately 9.1 × 10^{4} J.
(d) [2] On another day, the car in (c) travels a longer distance while it decelerates from 11.0 m/s to 0 m/s. The deceleration is constant.

Suggest and explain what causes the stopping distance to increase.
-- mark scheme --
(a)(i) [2] C1: (a =) (Δ)v/(Δ)t OR 11(.0)/2.8 | A1: 3.9 m/s^{2}
(a)(ii) [1] B1: (acceleration is) change / increase in velocity per unit time OR rate of change of velocity
(b) [0] 
(b)(i) [2] B1: straight line joining (0, 0) and (2.8, 11.0) | B1: horizontal line from 2.8 s to 10.0 s at 11.0 m/s
(b)(ii) [2] C1: area under speed-time graph (between 0 s and 2.8 s) OR average speed × time OR 0.5 × 11.0 × 2.8 | A1: 15.4 m (accept 15 m)
(c) [4] C1: (W =) F × d | C1: F = ma OR FΔt = mΔv | A1: F = (1500 × 11) ÷ 2.0 OR 1500 × 5.5 OR 8250 (N) | A1: W = 8250 × 11 = 90 750 J (= 9.1 × 10^{4} J)
(d) [2] B1: any sensible suggestion that increases the stopping distance (e.g. wet / icy road, worn tyres or brakes) | B1: explanation to match the suggestion (e.g. less friction so the deceleration / braking force is smaller)
```
changed: final time of the uniform acceleration 3.2 s -> 2.8 s; speed reached 13.0 m/s -> 11.0 m/s; constant-speed period ends 12.0 s -> 10.0 s; mass 1350 kg -> 1500 kg; deceleration speed 13.0 m/s -> 11.0 m/s; deceleration distance 13 m -> 11 m; work shown 1.1 × 10^5 J -> 9.1 × 10^4 J; grid axes now 0 to 12 for both

### numbers p4-390 (applicable: True, control right: False, 6 calls, $0.058)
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
A potential divider circuit is built using a 9.0 V cell, a fixed resistor R_{out} of resistance 2.0 kΩ and a variable resistor R.
[figure] circuit: supply cell, in series resistor R_out, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit. The output voltage V_{out} is measured across the resistor R_{out}.
(b)(i) [2] Calculate the value of V_{out} when the value of R is 4.0 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 2.4 mA. Calculate the charge that flows through the circuit in 200 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow / sliding contact pointing at the body of the resistor, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_{out} / V_{R} = R_{out} / R OR V_{out} = 9.0 × 2.0 / (2.0 + 4.0) OR V_{R} = 2 V_{out} | A1: 3.0 V
(b)(ii) [2] C1: I = Q / t OR (Q =) It OR 2.4 × 10^{-3} × 200 | A1: 0.48 C
```
changed: cell 6.0 V -> 9.0 V; R_out 1.0 kΩ -> 2.0 kΩ; R in (b)(i) 3.0 kΩ -> 4.0 kΩ; current 1.7 mA -> 2.4 mA; time 300 s -> 200 s; answers: V_out 1.5 V -> 3.0 V; charge 0.51 C -> 0.48 C
**Variant 2: OK** (solver: uncertain, blind score 5/5)
**Rewritten**
```
A potential divider circuit is built using a 4.5 V cell, a fixed resistor R_{out} of resistance 1.5 kΩ and a variable resistor R.
[figure] circuit: supply cell, in series resistor R_out, variable resistor R, voltmeter across R_out
(a) [1] Draw the circuit symbol for a potential divider.
(b) [0] Fig. 1 shows a circuit. The output voltage V_{out} is measured across the resistor R_{out}.
(b)(i) [2] Calculate the value of V_{out} when the value of R is 6.0 kΩ.
(b)(ii) [2] The value of R is adjusted until the current in the circuit is 1.2 mA. Calculate the charge that flows through the circuit in 500 s.
-- mark scheme --
(a) [1] B1: symbol of a resistor with an arrow / sliding contact pointing at the body of the resistor, a wire leading to the arrow, and wires at both ends of the resistor
(b) [0] 
(b)(i) [2] C1: V_{out} / V_{R} = R_{out} / R OR V_{out} = 4.5 × 1.5 / (1.5 + 6.0) OR V_{R} = 4 V_{out} | A1: 0.90 V
(b)(ii) [2] C1: I = Q / t OR (Q =) It OR 1.2 × 10^{-3} × 500 | A1: 0.60 C
```
changed: cell 6.0 V -> 4.5 V; R_out 1.0 kΩ -> 1.5 kΩ; R in (b)(i) 3.0 kΩ -> 6.0 kΩ; current 1.7 mA -> 1.2 mA; time 300 s -> 500 s; answers: V_out 1.5 V -> 0.90 V; charge 0.51 C -> 0.60 C

### numbers p4-404 (applicable: True, control right: True, 6 calls, $0.064)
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
**Variant 1: OK** (solver: agree, blind score 7/7)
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
(a)(iii)1 [2] C1: (I =) V/R in any form or 9.0/600 or 9.0/300 or 9.0/900 OR (R_total = R1 + R2 =) 900 (Ω) | A1: 0.010 A
(a)(iii)2 [1] 6.0 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 9.0 V; resistance of Y 400 Ω -> 600 Ω; resistance of X in bright light 350 Ω -> 300 Ω; current 0.016 A -> 0.010 A; p.d. across Y 6.4 V -> 6.0 V
notes: check: Numbers are clean (0.010 A, 6.0 V); the structure and steps match the original. Variant 1 does not show component X in a figure label as in the original, but this is only a description difference.
**Variant 2: OK** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 15 V.
Component Y has a resistance of 300 Ω.
In a brightly lit room, the resistance of component X is 200 Ω.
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
(a)(iii)1 [2] C1: (I =) V/R in any form or 15/300 or 15/200 or 15/500 OR (R_total = R1 + R2 =) 500 (Ω) | A1: 0.030 A
(a)(iii)2 [1] 9.0 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 15 V; resistance of Y 400 Ω -> 300 Ω; resistance of X in bright light 350 Ω -> 200 Ω; current 0.016 A -> 0.030 A; p.d. across Y 6.4 V -> 9.0 V
notes: check: the solver raised a concern: Fig. 1 is not shown, so the voltmeter connections in (a)(ii) are described rather than drawn.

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
Not applicable: The question depends on one graph showing two different lines (a straight resistor line and a curved thermistor line) crossing at a point, and the available graph figure can only draw a single set of 

### numbers p4-428 (applicable: True, control right: True, 12 calls, $0.179)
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
**Variant 1: FAILED: part (b)(ii): the working 'P = IV = 0.70 × 10.0 = 7.0 W' is not a plain arithmetic expression** (solver: agree, blind score 9/9)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp. Fig. 2 shows four of these lamps connected in parallel to a power supply.
[figure] graph, x: p.d. / V (0 to 12), y: current / A (0 to 1), crosses at (0, 0); (0.5, 0.1); (1, 0.2); (2, 0.32); (4, 0.46); (6, 0.56); (8, 0.64); (10, 0.7); (12, 0.75
[figure] circuit: supply dc, in series switch, parallel branches [['lamp'], ['lamp'], ['lamp'], ['lamp']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 10 V.
(b) [0] At normal brightness, the p.d. across the lamp is 10.0 V.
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
(b)(i) [3] C1 reads current 0.70 A at 10.0 V from the graph | C1 R = V/I in any form, with substitution 10.0/0.70 | A1 14 Ω (14.3 Ω accept)
(b)(ii) [2] C1 P = IV OR 0.70 × 10.0 OR I^2R OR V^2/R (ecf from (b)(i)) | A1 7.0 W (accept 7 W; with rounded R = 14 Ω accept 7.1 W only if V^2/R used (100/14 = 7.14 W), accept 6.9 W only if I^2R used (0.49 × 14 = 6.86 W); 7.0 W from 0.70 × 10.0 is preferred)
(c) [0] 
(c)(i) [1] B1 10.0 V
(c)(ii) [1] A1 (4 × 0.70 =) 2.8 A
```
changed: normal p.d. 8.0 V -> 10.0 V; current at normal brightness 0.72 A -> 0.70 A (graph redrawn, x axis to 12 V, y axis to 1.0 A); graph points changed throughout; number of lamps 5 -> 4; p.d. range in (a)(ii) 1.0-8.0 V -> 1.0-10 V; answers: R 11 Ω -> 14 Ω, P 5.8 W -> 7.0 W, e.m.f. 8.0 V -> 10.0 V, current 3.6 A -> 2.8 A
notes: check: the mark scheme was corrected after review ((b)(ii) accepted alternative '7.1 W if using candidate's rounded resistance' is wrong: with R = 14 Ω, V²/R = 100/14 =...)
**Variant 2: FAILED: Fig. 2: keep the circuit small: at most 5 series components, 4 branches of up to 3 components** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp. Fig. 2 shows six of these lamps connected in parallel to a power supply.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.14); (1, 0.28); (2, 0.38); (3, 0.45); (4, 0.5); (6, 0.58); (8, 0.64); (9, 0.6
[figure] circuit: supply dc, in series switch, parallel branches [['lamp'], ['lamp'], ['lamp'], ['lamp'], ['lamp'], ['lamp']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 6.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Six of these lamps, operating at normal brightness, are connected in parallel to a power supply as shown in Fig. 2.
(c)(i) [1] Determine the electromotive force (e.m.f.) of the power supply.
(c)(ii) [1] Determine the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 reads current 0.58 A at 6.0 V from the graph | C1 R = V/I in any form, with substitution 6.0/0.58 | A1 10 Ω (10.3 Ω accept)
(b)(ii) [2] C1 P = IV OR 0.58 × 6.0 OR I^2R OR V^2/R (ecf from (b)(i)) | A1 3.5 W (3.48 W accept)
(c) [0] 
(c)(i) [1] B1 6.0 V
(c)(ii) [1] A1 (6 × 0.58 =) 3.5 A (3.48 A accept)
```
changed: normal p.d. 8.0 V -> 6.0 V; current at normal brightness 0.72 A -> 0.58 A; graph points changed throughout (axes to 9 V and 0.8 A); number of lamps 5 -> 6; answers: R 11 Ω -> 10 Ω, P 5.8 W -> 3.5 W, e.m.f. 8.0 V -> 6.0 V, current 3.6 A -> 3.5 A
**Variant 3: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 1), crosses at (0, 0); (0.5, 0.15); (1, 0.3); (2, 0.44); (3, 0.54); (4, 0.62); (5, 0.69); (6, 0.75); (7, 0.8);
[figure] circuit: supply dc, in series switch, parallel branches [['lamp L1'], ['lamp L2'], ['lamp L3']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 7.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 6.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Three of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2.
(c)(i) [1] Determine the electromotive force (e.m.f.) of the power supply.
(c)(ii) [1] Determine the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 reads current 0.75 A from the graph at 6.0 V | C1 R = V/I in any form OR 6.0/0.75 | A1 8.0 Ω
(b)(ii) [2] C1 P = IV OR 0.75 × 6.0 OR I^{2}R OR V^{2}/R with candidate's (b)(i) (ecf) | A1 4.5 W (4.5 W or 4.6 W depending on rounding of R)
(c) [0] 
(c)(i) [1] B1 6.0 V
(c)(ii) [1] A1 (3 × 0.75 =) 2.25 A (accept 2.3 A)
```
changed: normal p.d. 8.0 V -> 6.0 V; current at normal brightness 0.72 A -> 0.75 A; graph points all changed, linear section to 1.0 V now reaches 0.30 A; range of (a)(ii) now 1.0 V to 7.0 V; number of lamps 5 -> 3 (to keep the circuit small); answers: R 8.0 ohm, P 4.5 W, e.m.f. 6.0 V, current 2.25 A
notes: check: Graph's initial segment is less steep than the original (0.30 A at 1.0 V) and the p.d. rises 0 to 1.0 V is consistent with constant resistance only roughly (0.15/0.5 = 0.3/1); fine. Three lamps...
**Variant 4: FAILED: most of the original's numbers are still there (8): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 9), y: current / A (0 to 0.8), crosses at (0, 0); (0.5, 0.1); (1, 0.2); (2, 0.31); (3, 0.39); (4, 0.45); (5, 0.5); (6, 0.54); (7, 0.58)
[figure] circuit: supply dc, in series switch, parallel branches [['lamp L1'], ['lamp L2'], ['lamp L3'], ['lamp L4']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 8.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 5.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Four of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2.
(c)(i) [1] Determine the electromotive force (e.m.f.) of the power supply.
(c)(ii) [1] Determine the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 reads current 0.50 A from the graph at 5.0 V | C1 R = V/I in any form OR 5.0/0.50 | A1 10 Ω
(b)(ii) [2] C1 P = IV OR 0.50 × 5.0 OR I^{2}R OR V^{2}/R with candidate's (b)(i) (ecf) | A1 2.5 W
(c) [0] 
(c)(i) [1] B1 5.0 V
(c)(ii) [1] A1 (4 × 0.50 =) 2.0 A
```
changed: normal p.d. 8.0 V -> 5.0 V; current at normal brightness 0.72 A -> 0.50 A; graph points all changed, linear section to 1.0 V now reaches 0.20 A; graph y axis maximum 0.80 A kept; number of lamps 5 -> 4 (to keep the circuit small); answers: R 10 ohm, P 2.5 W, e.m.f. 5.0 V, current 2.0 A
**Variant 5: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
Fig. 1 shows a graph of current against potential difference (p.d.) for a filament lamp.
[figure] graph, x: p.d. / V (0 to 10), y: current / A (0 to 1.2), crosses at (0, 0); (0.5, 0.2); (1, 0.4); (2, 0.58); (3, 0.7); (4, 0.8); (5, 0.88); (6, 0.94); (8, 1.04)
[figure] circuit: supply dc, in series switch, parallel branches [['lamp L1'], ['lamp L2']]
(a) [0] State what happens to the resistance of the filament of the lamp as the p.d. changes
(a)(i) [1] from 0 V to 1.0 V,
(a)(ii) [1] from 1.0 V to 9.0 V.
(b) [0] At normal brightness, the p.d. across the lamp is 4.0 V.
(b)(i) [3] Calculate, for normal brightness, the resistance of the lamp.
(b)(ii) [2] Calculate, for normal brightness, the power of the lamp.
(c) [0] Two of these lamps, operating at normal brightness, are connected in parallel to a power supply, as shown in Fig. 2.
(c)(i) [1] Determine the electromotive force (e.m.f.) of the power supply.
(c)(ii) [1] Determine the current from the power supply.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 Resistance constant
(a)(ii) [1] B1 Resistance increases
(b) [0] 
(b)(i) [3] C1 reads current 0.80 A from the graph at 4.0 V | C1 R = V/I in any form OR 4.0/0.80 | A1 5.0 Ω
(b)(ii) [2] C1 P = IV OR 0.80 × 4.0 OR I^{2}R OR V^{2}/R with candidate's (b)(i) (ecf) | A1 3.2 W
(c) [0] 
(c)(i) [1] B1 4.0 V
(c)(ii) [1] A1 (2 × 0.80 =) 1.6 A
```
changed: normal p.d. 8.0 V -> 4.0 V; current at normal brightness 0.72 A -> 0.80 A; graph points all changed, linear section to 1.0 V now reaches 0.40 A, axes extended to 10 V and 1.2 A; range of (a)(ii) now 1.0 V to 9.0 V; number of lamps 5 -> 2 (to keep the circuit small); answers: R 5.0 ohm, P 3.2 W, e.m.f. 4.0 V, current 1.6 A
notes: check: Two lamps instead of five; the 4.0 V reading is 0.80 A, so the numbers are clean and the question is a little easier arithmetically.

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
Not applicable: Part (a) needs the student to draw field lines on a printed solenoid diagram, and the available figure kinds cannot draw a solenoid (a circuit would only show it as a resistor), so a faithful rewrite 

### numbers p4-598 (applicable: True, control right: True, 6 calls, $0.060)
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
A car travels at a speed of 16 m/s. The driver applies the brakes when he sees a red traffic light. Fig. 1 shows the speed-time graph for the car. The car travels at constant speed until the brakes are applied, and then slows down at a constant rate until it stops.
[figure] graph, x: time / s (0 to 6), y: speed / m/s (0 to 20), crosses at (0, 16); (1, 16); (2, 12); (3, 8); (4, 4); (5, 0), line: none
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 5.0 s.
(c) [3] Calculate the deceleration of the car between time = 1.0 s and time = 5.0 s.
-- mark scheme --
(a) [1] B1: 12 m/s
(b) [3] C1: distance = area under graph OR 1/2 bh (+ bh) | C1: 16 × 1.0 + 1/2 × 16 × 4.0 OR 16 + 32 OR [(1.0 + 5.0) ÷ 2] × 16 | A1: 48 m
(c) [3] C1: deceleration = (Δ)v ÷ Δt OR deceleration = gradient | C1: (0 –) 16 ÷ (5.0 – 1.0) OR 16 ÷ 4.0 | A1: 4.0 m/s^{2}
```
changed: initial speed 20 m/s -> 16 m/s; braking starts at 0.5 s -> 1.0 s; car stops at 4.0 s -> 5.0 s; time in (a) unchanged at 2.0 s; end time in (b) 4.0 s -> 5.0 s; start of deceleration in (c) 0.5 s -> 1.0 s; answers now 12 m/s, 48 m, 4.0 m/s^2
**Variant 2: OK** (solver: concern, blind score 7/7)
**Rewritten**
```
A car travels at a speed of 24 m/s. The driver applies the brakes when he sees a red traffic light. Fig. 1 shows the speed-time graph for the car. The car travels at constant speed until the brakes are applied, and then slows down at a constant rate until it stops.
[figure] graph, x: time / s (0 to 5), y: speed / m/s (0 to 25), crosses at (0, 24); (0.8, 24); (1.8, 16); (2, 14.4); (2.8, 8); (3.8, 0), line: none
(a) [1] Determine the speed of the car at time = 2.0 s.
(b) [3] Calculate the distance travelled by the car between time = 0 and time = 3.8 s.
(c) [3] Calculate the deceleration of the car between time = 0.8 s and time = 3.8 s.
-- mark scheme --
(a) [1] B1: 14.4 m/s (accept 14 to 14.8 m/s)
(b) [3] C1: distance = area under graph OR 1/2 bh (+ bh) | C1: 24 × 0.8 + 1/2 × 24 × 3.0 OR 19.2 + 36 OR [(0.8 + 3.8) ÷ 2] × 24 | A1: 55.2 m (accept 55 m)
(c) [3] C1: deceleration = (Δ)v ÷ Δt OR deceleration = gradient | C1: (0 –) 24 ÷ (3.8 – 0.8) OR 24 ÷ 3.0 | A1: 8.0 m/s^{2}
```
changed: initial speed 20 m/s -> 24 m/s; braking starts at 0.5 s -> 0.8 s; car stops at 4.0 s -> 3.8 s; time in (a) unchanged at 2.0 s; end time in (b) 4.0 s -> 3.8 s; start of deceleration in (c) 0.5 s -> 0.8 s, end 4.0 s -> 3.8 s; answers now 14.4 m/s, 55.2 m, 8.0 m/s^2
notes: check: the solver raised a concern: The plotted points are not consistent with a constant deceleration: from 0.8 s to 1.8 s the speed falls by 8 m/s (8 m/s²), and from 1.8 s to 3.8 s it falls by 16 m/s (8 m/s²), so they are consistent...; check: Numbers are less tidy (decimals such as 0.8 s and 3.0 s, answer 55.2 m), and the graph points do not match the line given in the data (2.0 s, 14.4 m/s is not on a straight line from (1.8, 16) to...

### context p4-11 (applicable: True, control right: True, 6 calls, $0.092)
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
**Variant 1: OK** (solver: concern, blind score 7/7, Cyclists on a cycle track with a sensor)
**Rewritten**
```
A sensor on a cycle track records the motion of four different cyclists, A, B, C and D. The results are shown as graphs in Fig. 1, Fig. 2, Fig. 3 and Fig. 4.
[figure] graph, x: time / s (0 to 10), y: speed / m/s (0 to 12), crosses at (0, 10); (2, 8); (4, 6); (6, 4); (8, 2); (10, 0), line: straight
[figure] graph, x: time / s (0 to 10), y: speed / m/s (0 to 12), crosses at (0, 0); (2, 0.4); (4, 1.6); (6, 3.6); (8, 6.4); (10, 10), line: curve
[figure] graph, x: time / s (0 to 10), y: distance / m (0 to 70), crosses at (0, 0); (2, 21.6); (4, 38.4); (6, 50.4); (8, 57.6); (10, 60), line: curve
[figure] graph, x: time / s (0 to 10), y: distance / m (0 to 60), crosses at (0, 0); (2, 10); (4, 20); (6, 30); (8, 40); (10, 50), line: straight
(a) [1] State what is meant by acceleration.
(b) [0] Fig. 1 and Fig. 2 are speed–time graphs for cyclists A and B. Fig. 3 and Fig. 4 are distance–time graphs for cyclists C and D.
(b)(i) [2] Describe the motion of cyclist A, shown in Fig. 1.
(b)(ii) [2] Describe the motion of cyclist B, shown in Fig. 2.
(b)(iii) [1] Describe the motion of cyclist C, shown in Fig. 3.
(b)(iv) [1] Describe the motion of cyclist D, shown in Fig. 4.
-- mark scheme --
(a) [1] B1 rate of change of velocity OR change in speed per unit time / change in speed divided by time taken
(b) [0] 
(b)(i) [2] B1 speed decreases / slowing down / deceleration | B1 at a constant rate / uniform deceleration (reaches zero speed)
(b)(ii) [2] B1 speed increases / acceleration (starting from rest) | B1 at an increasing rate / increasing acceleration
(b)(iii) [1] B1 decreasing speed / velocity OR deceleration OR slowing down
(b)(iv) [1] B1 constant speed / constant velocity
```
changed: setting: four graphs of unspecified objects -> four cyclists on a cycle track; wording of all parts rewritten; graph values changed to new realistic speeds and distances
notes: check: the solver raised a concern: In (b)(i) the speed falls by 2 m/s every 2 s, i.e. deceleration is 1 m/s², so my wording '2 m/s every second' is wrong; otherwise the question is fine.; check: Variant 1 gives plotted data and a context, and 'State what is meant by' replaces 'Define'. The skills and the number of marks are the same.
**Variant 2: OK** (solver: agree, blind score 7/7, Trains on a straight track with a station monitoring system)
**Rewritten**
```
A station monitoring system records the movement of four different trains, A, B, C and D, as they travel along a straight track. The results are shown as graphs in Fig. 1, Fig. 2, Fig. 3 and Fig. 4.
[figure] graph, x: time / s (0 to 10), y: speed / m/s (0 to 24), crosses at (0, 20); (2, 16); (4, 12); (6, 8); (8, 4); (10, 0), line: straight
[figure] graph, x: time / s (0 to 10), y: speed / m/s (0 to 24), crosses at (0, 0); (2, 0.8); (4, 3.2); (6, 7.2); (8, 12.8); (10, 20), line: curve
[figure] graph, x: time / s (0 to 10), y: distance / m (0 to 48), crosses at (0, 0); (2, 14.4); (4, 25.6); (6, 33.6); (8, 38.4); (10, 40), line: curve
[figure] graph, x: time / s (0 to 10), y: distance / m (0 to 36), crosses at (0, 0); (2, 6); (4, 12); (6, 18); (8, 24); (10, 30), line: straight
(a) [1] Define acceleration.
(b) [0] Fig. 1 and Fig. 2 are speed–time graphs for trains A and B. Fig. 3 and Fig. 4 are distance–time graphs for trains C and D.
(b)(i) [2] Describe the motion of train A, shown in Fig. 1.
(b)(ii) [2] Describe the motion of train B, shown in Fig. 2.
(b)(iii) [1] Describe the motion of train C, shown in Fig. 3.
(b)(iv) [1] Describe the motion of train D, shown in Fig. 4.
-- mark scheme --
(a) [1] B1 rate of change of velocity OR change in speed per unit time / change in speed divided by time taken
(b) [0] 
(b)(i) [2] B1 speed decreases / slowing down / deceleration | B1 at a constant rate / uniform deceleration (comes to rest)
(b)(ii) [2] B1 speed increases / acceleration (starting from rest) | B1 at an increasing rate / increasing acceleration
(b)(iii) [1] B1 decreasing speed / velocity OR deceleration OR slowing down
(b)(iv) [1] B1 constant speed / constant velocity
```
changed: setting: four graphs of unspecified objects -> four trains on a straight track; wording of all parts rewritten; graph values changed to new realistic speeds and distances
notes: check: Variant 2 adds a train context and plotted data. 'Define acceleration' is kept. The skills and the number of marks are the same.

### context p4-42 (applicable: True, control right: True, 19 calls, $0.247)
**Original**
```
A skydiver of mass 76 kg is falling vertically in still air. At time t = 0, the skydiver opens his parachute.

Fig. 1.1 is the speed–time graph for the skydiver from t = 0.
[figure] Speed–time graph. Vertical axis: speed in m/s, labelled 0, 20, 40, 60. Horizontal axis: t/s, labelled 0 to 6. The curve starts at about 60 m/s at t = 0 and fall
(a) [0] Using Fig. 1.1, determine:
(a)(i) [2] the deceleration of the skydiver immediately after the parachute opens
(a)(ii) [3] the force due to air resistance acting on the skydiver immediately after the parachute opens.
(b) [3] Explain, in terms of the forces acting on the skydiver, his motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the skydiver to zero.
-- mark scheme --
(a)(i) [2] any value from 35 to 43 m/s^2 (A2) | (a =) (v – u) / t in any form or gradient (of line) or (58 – 50) / 0.20 or equivalent values from the graph (C1)
(a)(ii) [3] 3800 N (A3) | (F =) ma in any form or Δp / Δt in any form or 76 × candidate's 1(a)(i) or 760 seen (C1) | 76 × candidate's 1(a)(i) evaluated or 76 × (candidate's 1(a)(i) + 10) or 76 × (candidate's 1(a)(i)) + 760 (C1)
(b) [3] (deceleration because) upward force greater than weight or upward resultant force (B1) | air resistance decreases (with decreasing speed / with time) or deceleration decreases or resultant (upward) force decreases (B1) | (until / finally) weight equals air resistance or forces balance or at terminal / constant velocity / speed (B1)
(c) [2] at zero speed there is no air resistance (B1) | weight / downwards force is (still) acting or there is (now) a resultant force (downwards at zero speed) (B1) | OR forces balance at a speed greater than zero (B1) | speed cannot decrease / no deceleration once forces balance (B1)
```
**Variant 1: FAILED: the mark scheme is still wrong after one repair: The (a)(ii) accepted range '5400 N to 6600 N for a in the range 35 to 45 m/s^2' is wrong. 120 × (35 + 10) = 5400 N and 120 × (45 + 10) = 6600 N, so the...** (solver: agree, blind score 10/10, Parachute supply crate dropped from an aircraft)
**Rewritten**
```
A supply crate of mass 120 kg is dropped from an aircraft and falls vertically in still air. At time t = 0, its parachute opens. Fig. 1 is the speed-time graph for the crate from t = 0.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 60), crosses at (0, 50); (0.2, 42); (0.5, 34); (1, 24); (2, 13); (3, 9); (4, 8); (5, 8); (6, 8), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the crate immediately after the parachute opens.
(a)(ii) [3] the force due to air resistance acting on the crate immediately after the parachute opens. The gravitational field strength is 10 N/kg.
(b) [3] Explain, in terms of the forces acting on the crate, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the crate to zero.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (a =) (v - u) / t in any form or gradient of the line or (50 - 42) / 0.2 or equivalent values from the graph | A1: any value from 35 to 45 m/s^{2} (40 m/s^{2})
(a)(ii) [3] C1: resultant force = ma in any form, or 120 × candidate's (a)(i) (= 4800 N for a = 40 m/s^2) | C1: weight = 120 × 10 = 1200 N seen, and added to the resultant force (F = ma + mg, or F - mg = ma) | A1: 6000 N (ecf from (a)(i): 120 × (a + 10); 5400 N to 6600 N accepted for a in the range 35 to 45 m/s^2)
(b) [3] B1: (deceleration because) upward force (air resistance) is greater than weight or there is an upward resultant force | B1: air resistance decreases as speed decreases or deceleration decreases or resultant upward force decreases with time | B1: (finally) weight equals air resistance or forces balance or terminal / constant speed reached
(c) [2] B1: at zero speed there is no air resistance | B1: weight / downward force is still acting so there is a resultant downward force (so crate would speed up again) OR forces balance at a speed greater than zero so no further deceleration
```
changed: skydiver of mass 76 kg -> supply crate of mass 120 kg; initial speed 60 m/s -> 50 m/s, final speed 8 m/s unchanged; graph redrawn with new points; deceleration 40 m/s^{2}; air resistance 3800 N -> 6000 N; g = 10 N/kg stated explicitly
notes: check: Variant states g = 10 N/kg explicitly, which the original leaves implicit (the original scheme uses 760 N weight). Otherwise equivalent.; check: the mark scheme was corrected after review ((a)(ii) The accepted range 5400 N to 6600 N is wrong. For a in 35 to 45 m/s^2 the answer is 120 × (a + 10) = 5400 to...)
**Variant 2: FAILED: part (a)(ii): the working 'F - mg = ma so F = m(a + g) = 45 × (35 + 10) = 2025 N' is not a plain arithmetic expression** (solver: agree, blind score 10/10, Weather instrument package falling from a balloon on a parachute)
**Rewritten**
```
A weather instrument package of mass 45 kg is released from a high-altitude balloon and falls vertically in still air. At time t = 0, its parachute opens. Fig. 1 is the speed-time graph for the package from t = 0.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 50), crosses at (0, 40); (0.2, 33); (0.5, 26); (1, 18); (2, 10); (3, 6); (4, 5); (5, 5); (6, 5), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the package immediately after the parachute opens.
(a)(ii) [3] the force due to air resistance acting on the package immediately after the parachute opens. The gravitational field strength is 10 N/kg.
(b) [3] Explain, in terms of the forces acting on the package, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the package to zero.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (a =) (v - u) / t in any form or gradient of the line or (40 - 33) / 0.2 or equivalent values from the graph | A1: any value from 30 to 40 m/s^{2} (35 m/s^{2})
(a)(ii) [3] C1: (resultant force =) ma in any form or 45 × candidate's (a)(i) or weight = 45 × 10 = 450 N seen | C1: 45 × candidate's (a)(i) evaluated (1575 N for a = 35) and added to weight, or 45 × (candidate's (a)(i) + 10) | A1: 2025 N (about 2000 N) (ecf from (a)(i); 1800 N to 2250 N accepted for a in the range 30 to 40 m/s^{2}, i.e. 45 × (30 + 10) = 1800 N to 45 × (40 + 10) = 2250 N)
(b) [3] B1: (deceleration because) upward force (air resistance) is greater than weight or there is an upward resultant force | B1: air resistance decreases as speed decreases or deceleration decreases or resultant upward force decreases with time | B1: (finally) weight equals air resistance or forces balance or terminal / constant speed reached
(c) [2] B1: at zero speed there is no air resistance | B1: weight / downward force is still acting so there is a resultant downward force (so package would speed up again) OR forces balance at a speed greater than zero so no further deceleration
```
changed: skydiver of mass 76 kg -> instrument package of mass 45 kg; initial speed 60 m/s -> 40 m/s, final speed 8 m/s -> 5 m/s; graph redrawn with new points; deceleration 35 m/s^{2}; air resistance 3800 N -> about 2000 N (2025 N); g = 10 N/kg stated explicitly
notes: check: Variant states g = 10 N/kg explicitly, which the original leaves implicit. Otherwise equivalent.; check: the mark scheme was corrected after review ((a)(ii) The answer '2000 N (2025 N)' is wrong: 45 × (35 + 10) = 2025 N, so the main answer should be 2025 N (about 2000...)
**Variant 3: FAILED: the mark scheme is still wrong after one repair: (a)(ii) The accepted range 5400 N to 6600 N is not consistent with the (a)(i) range of 35-45 m/s^2: 120 × (35+10) = 5400 and 120 × (45+10) = 6600, so the range...** (solver: agree, blind score 10/10, Parachuted supply crate dropped from an aircraft)
**Rewritten**
```
A crate of supplies of mass 120 kg falls vertically from an aircraft in still air. At time t = 0, its parachute opens. Fig. 1 is the speed-time graph for the crate from t = 0. Take the acceleration of free fall g as 10 m/s^{2}.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 60), crosses at (0, 60); (0.2, 52); (0.5, 42); (1, 28); (2, 13); (3, 9); (4, 8); (5, 8); (6, 8), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the crate immediately after the parachute opens
(a)(ii) [3] the force due to air resistance acting on the crate immediately after the parachute opens.
(b) [3] Explain, in terms of the forces acting on the crate, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the crate to zero.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: a = (v - u) / t in any form, or the gradient of the line at t = 0, or (60 - 52) / 0.2 or equivalent values from the graph | A1: 40 m/s^{2}; accept any value from 35 to 45 m/s^{2}
(a)(ii) [3] C1: F = ma in any form, or 120 x candidate's (a)(i), or 1200 N seen as the weight | C1: 120 x (candidate's (a)(i) + 10) or 120 x candidate's (a)(i) + 1200 | A1: 6000 N; accept 5400 N to 6600 N if consistent with the candidate's (a)(i) value (ecf)
(b) [3] B1: (deceleration because) upward force (air resistance) is greater than the weight, or there is an upward resultant force | B1: air resistance decreases as the speed decreases, or deceleration decreases, or resultant upward force decreases | B1: (finally) weight equals air resistance, or forces balance, so the crate falls at constant / terminal speed
(c) [2] B1: at zero speed there is no air resistance | B1: weight / downward force is still acting, so there would be a resultant downward force (so the crate would speed up again); OR the forces balance at a speed greater than zero so there is no further deceleration
```
changed: skydiver of mass 76 kg -> supply crate of mass 120 kg; skydiver -> crate; aircraft drop setting; graph values rewritten: start speed 60 m/s, initial deceleration 40 m/s^{2}; force answer 3800 N -> 6000 N; g stated as 10 m/s^{2}
notes: check: The original has no g stated in the question text; the variant adds g = 10 m/s^2, which makes the weight step explicit but does not change the skills.; check: the mark scheme was corrected after review (Answer range in (a)(ii): '5400 N to 6600 N' does not match the (a)(i) range of 35–45 m/s^2, which gives 120 x 45 + 1200...)
**Variant 4: FAILED: the mark scheme is still wrong after one repair: (a)(ii) The answer 45 × (35+10) = 2025 N is correct, but the ecf range 1890 N to 2160 N is wrong for the (a)(i) range 32-38 m/s^2: 45 × (32+10) = 1890 and 45 ×...** (solver: agree, blind score 10/10, Research probe released from a high-altitude balloon)
**Rewritten**
```
A research probe of mass 45 kg is released from a high-altitude balloon and falls vertically in still air. At time t = 0, its parachute opens. Fig. 1 is the speed-time graph for the probe from t = 0. Take the acceleration of free fall g as 10 m/s^{2}.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 50), crosses at (0, 50); (0.2, 43); (0.5, 35); (1, 24); (2, 13); (3, 9); (4, 7); (5, 6); (6, 6), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the probe immediately after the parachute opens
(a)(ii) [3] the force due to air resistance acting on the probe immediately after the parachute opens.
(b) [3] Explain, in terms of the forces acting on the probe, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the probe to zero.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: a = (v - u) / t in any form, or the gradient of the line at t = 0, or (50 - 43) / 0.2 or equivalent values from the graph | A1: 35 m/s^{2}; accept any value from 32 to 38 m/s^{2}
(a)(ii) [3] C1: F = ma in any form, or 45 x candidate's (a)(i), or 450 N seen as the weight | C1: 45 x (candidate's (a)(i) + 10) or 45 x candidate's (a)(i) + 450 | A1: 2025 N (accept 2000 N); accept 1890 N to 2160 N if consistent with the candidate's (a)(i) value (ecf)
(b) [3] B1: (deceleration because) upward force (air resistance) is greater than the weight, or there is an upward resultant force | B1: air resistance decreases as the speed decreases, or deceleration decreases, or resultant upward force decreases | B1: (finally) weight equals air resistance, or forces balance, so the probe falls at constant / terminal speed
(c) [2] B1: at zero speed there is no air resistance | B1: weight / downward force is still acting, so there would be a resultant downward force (so the probe would speed up again); OR the forces balance at a speed greater than zero so there is no further deceleration
```
changed: skydiver of mass 76 kg -> research probe of mass 45 kg; skydiver -> probe; balloon release setting; graph values rewritten: start speed 50 m/s, initial deceleration 35 m/s^{2}; force answer 3800 N -> 2025 N; g stated as 10 m/s^{2}
notes: check: Fig. 1 data: (50-43)/0.2 = 35 m/s^2, consistent. g = 10 is added.; check: the mark scheme was corrected after review ((a)(ii) final answer: 45 x (35 + 10) = 2025 N is correct, but the ecf range '1890 N to 2160 N' is wrong for the stated...)
**Variant 5: OK** (solver: agree, blind score 10/10, Equipment container dropped by parachute from a helicopter)
**Rewritten**
```
A equipment container of mass 200 kg is dropped from a helicopter and falls vertically in still air. At time t = 0, its parachute opens. Fig. 1 is the speed-time graph for the container from t = 0. Take the acceleration of free fall g as 10 m/s^{2}.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 80), crosses at (0, 80); (0.25, 70); (0.5, 62); (1, 44); (2, 24); (3, 15); (4, 12); (5, 12); (6, 12), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the container immediately after the parachute opens
(a)(ii) [3] the force due to air resistance acting on the container immediately after the parachute opens.
(b) [3] Explain, in terms of the forces acting on the container, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the container to zero.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: a = (v - u) / t in any form, or the gradient of the line at t = 0, or (80 - 70) / 0.25 or equivalent values from the graph | A1: 40 m/s^{2}; accept any value from 36 to 44 m/s^{2}
(a)(ii) [3] C1: F = ma in any form, or 200 x candidate's (a)(i), or 2000 N seen as the weight | C1: 200 x (candidate's (a)(i) + 10) or 200 x candidate's (a)(i) + 2000 | A1: 10000 N; accept 9200 N to 10800 N if consistent with the candidate's (a)(i) value (ecf)
(b) [3] B1: (deceleration because) upward force (air resistance) is greater than the weight, or there is an upward resultant force | B1: air resistance decreases as the speed decreases, or deceleration decreases, or resultant upward force decreases | B1: (finally) weight equals air resistance, or forces balance, so the container falls at constant / terminal speed
(c) [2] B1: at zero speed there is no air resistance | B1: weight / downward force is still acting, so there would be a resultant downward force (so the container would speed up again); OR the forces balance at a speed greater than zero so there is no further deceleration
```
changed: skydiver of mass 76 kg -> equipment container of mass 200 kg; skydiver -> container; helicopter drop setting; graph values rewritten: start speed 80 m/s, initial deceleration 40 m/s^{2}; force answer 3800 N -> 10000 N; g stated as 10 m/s^{2}
notes: check: Numbers are larger (80 m/s start, 200 kg), but the steps are identical.

### context p4-415 (applicable: True, control right: False, 6 calls, $0.069)
**Original**
```
[figure] Circuit diagram: a rectangular loop with a gap in the top wire, shown by two open terminals (open circles) at the power supply position. On the bottom wire, a l
(a) [4] A light-emitting diode (LED) is a diode that emits light when there is a current in it. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] The p.d. across the LED when lit is 3.1 V and the current in the LED is 0.030 A.

Calculate the value of the resistance of the LED when lit.
(c) [0] Fig. 8.1 shows a power supply of e.m.f. 10.5 V connected in series with a lamp and a heater. The p.d. across the lamp is 2.1 V and the current in the lamp is 1.5 A.

Calculate:
(c)(i) [2] the resistance of the heater
(c)(ii) [2] the power of the heater.
-- mark scheme --
(a) [4] two circuit symbols correct | three circuit symbols correct | symbol for cell, battery or power supply AND two other circuit symbols in series | LED correct way round
(b) [2] R = V / I in any form OR (R =) V / I | (R = 3.1 / 0.030 =) 100 Ω
(c)(i) [2] uses 10.5 = 2.1 + V across heater | (R = 8.4 / 1.5 =) 5.6 Ω
(c)(ii) [2] P = VI in any form OR (P =) VI | (P = 8.4 × 1.5 =) 12.6 W
```
**Variant 1: OK** (solver: uncertain, blind score 10/10, Model railway signal LED and station heater)
**Rewritten**
```
A student is building the electrical controls for a model railway layout.
[figure] circuit: supply battery, in series lamp L, resistor H
(a) [4] A light-emitting diode (LED) is a diode that emits light when there is a current in it. The student uses an LED as a signal light. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] The p.d. across the LED when lit is 2.8 V and the current in the LED is 0.020 A. Calculate the resistance of the LED when lit.
(c) [0] Fig. 1 shows a power supply of e.m.f. 12.0 V connected in series with a lamp L and a heating element H for the station building. The heating element is drawn as a resistor. The p.d. across the lamp is 3.0 V and the current in the lamp is 2.0 A. Calculate:
(c)(i) [2] the resistance of the heating element
(c)(ii) [2] the power of the heating element.
-- mark scheme --
(a) [4] B1: two circuit symbols correct | B1: three circuit symbols correct (LED, battery/cell, fixed resistor) | B1: symbol for cell, battery or power supply AND the two other symbols in series in one complete loop | B1: LED connected the correct way round (arrow of the LED symbol pointing from the positive terminal of the battery towards the negative terminal)
(b) [2] C1: R = V / I in any form OR (R =) V / I | A1: (R = 2.8 / 0.020 =) 140 Ω
(c) [0] 
(c)(i) [2] C1: uses 12.0 = 3.0 + V across heating element (V = 9.0 V) and the same current 2.0 A | A1: (R = 9.0 / 2.0 =) 4.5 Ω
(c)(ii) [2] C1: P = VI in any form OR (P =) VI | A1: (P = 9.0 × 2.0 =) 18 W (ecf from (c)(i) for the p.d.)
```
changed: LED p.d. 3.1 V -> 2.8 V; LED current 0.030 A -> 0.020 A; LED resistance 100 Ω -> 140 Ω; supply e.m.f. 10.5 V -> 12.0 V; lamp p.d. 2.1 V -> 3.0 V; lamp current 1.5 A -> 2.0 A; heater resistance 5.6 Ω -> 4.5 Ω; heater power 12.6 W -> 18 W; setting changed to a model railway
notes: check: Fig. 1 is described as a battery, lamp L and resistor H, so it differs slightly from the original's labelled gap-with-terminals diagram. The heater is now drawn as a resistor, which is fine.
**Variant 2: OK** (solver: uncertain, blind score 10/10, Greenhouse indicator LED and seedling heater)
**Rewritten**
```
A technician is setting up the electrical equipment for a small greenhouse.
[figure] circuit: supply battery, in series lamp L, resistor H
(a) [4] A light-emitting diode (LED) is a diode that emits light when there is a current in it. The technician uses an LED as a power-on indicator. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] The p.d. across the LED when lit is 3.3 V and the current in the LED is 0.025 A. Calculate the resistance of the LED when lit.
(c) [0] Fig. 1 shows a power supply of e.m.f. 9.0 V connected in series with a lamp L and a heating element H used to warm seedlings. The heating element is drawn as a resistor. The p.d. across the lamp is 1.8 V and the current in the lamp is 1.2 A. Calculate:
(c)(i) [2] the resistance of the heating element
(c)(ii) [2] the power of the heating element.
-- mark scheme --
(a) [4] B1: two circuit symbols correct | B1: three circuit symbols correct (LED, battery/cell, fixed resistor) | B1: symbol for cell, battery or power supply AND the two other symbols in series in one complete loop | B1: LED connected the correct way round (arrow of the LED symbol pointing from the positive terminal of the battery towards the negative terminal)
(b) [2] C1: R = V / I in any form OR (R =) V / I | A1: (R = 3.3 / 0.025 =) 132 Ω
(c) [0] 
(c)(i) [2] C1: uses 9.0 = 1.8 + V across heating element (V = 7.2 V) and the same current 1.2 A | A1: (R = 7.2 / 1.2 =) 6.0 Ω
(c)(ii) [2] C1: P = VI in any form OR (P =) VI | A1: (P = 7.2 × 1.2 =) 8.64 W (accept 8.6 W) (ecf from (c)(i) for the p.d.)
```
changed: LED p.d. 3.1 V -> 3.3 V; LED current 0.030 A -> 0.025 A; LED resistance 100 Ω -> 132 Ω; supply e.m.f. 10.5 V -> 9.0 V; lamp p.d. 2.1 V -> 1.8 V; lamp current 1.5 A -> 1.2 A; heater resistance 5.6 Ω -> 6.0 Ω; heater power 12.6 W -> 8.64 W; setting changed to a greenhouse
notes: check: Fig. 1 is described as a battery, lamp L and resistor H, which differs slightly from the original diagram. The numbers (e.g. 3.3/0.025, 7.2 × 1.2) are slightly less round but the difficulty is the...
