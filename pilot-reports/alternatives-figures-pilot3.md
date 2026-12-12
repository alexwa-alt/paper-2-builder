# Structured questions: rewriting pilot (physics-p4, 11 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.34** (270,648 tokens in, 107,632 out, 99 calls) in 12.0 minutes.

## numbers

- Tried 8; the AI judged 8 applicable (not applicable: none).
- Variants written: 32; passed every check: **9**; blind solver agreed: 5; uncertain (it lost marks on the original): 6; questions where it did: 4.
- Questions with at least one good variant: 5 of 8.
- Cost US$0.944 for 69 calls (about US$0.118 per question).
- Why variants failed:
  - 3 x most of the original's numbers are still there (0, 4): change the inputs
  - 3 x Fig. 1: the circuit's supply must be cell, battery, dc or ac
  - 2 x the blind solver lost marks on calculation part (c)
  - 2 x part (a) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (c) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x most of the original's numbers are still there (5, 30, 45, 55): change the inputs
  - 2 x most of the original's numbers are still there (30, 60, 120, 130): change the inputs
  - 2 x keep Table 1 to at most 8 data rows
  - 2 x most of the original's numbers are still there (-90, 20, 38, 50, 52): change the inputs
  - 1 x the mark scheme is still wrong after one repair: (c) The car stops at t = 52 s and stays stationary for 8.0 s, so the ho
  - 1 x part (a)(iii)1: the working '9.0 / (300 + 600) = 0.010' is not a plain arithmetic expression
  - 1 x the mark scheme is still wrong after one repair: Part (a): 0.4×0.6/(0.4+0.6)=0.24 Ω and 0.24+0.40=0.64 Ω are correct. Pa

## context

- Tried 3; the AI judged 3 applicable (not applicable: none).
- Variants written: 10; passed every check: **6**; blind solver agreed: 4; uncertain (it lost marks on the original): 2; questions where it did: 0.
- Questions with at least one good variant: 3 of 3.
- Cost US$0.397 for 30 calls (about US$0.132 per question).
- Why variants failed:
  - 2 x Fig. 1: the circuit's supply must be cell, battery, dc or ac
  - 1 x the mark scheme is still wrong after one repair: (a)(i): the working (60 - 52)/0.2 = 40 m/s^2 is fine and in range. (a)(
  - 1 x the mark scheme is still wrong after one repair: Gradient: (50-44)/0.2 = 30 m/s², so the (a)(i) working is fine. Accepte

## Every question

### numbers p4-2 (applicable: True, control right: True, 12 calls, $0.172)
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
**Variant 1: FAILED: the blind solver lost marks on calculation part (c)** (solver: disagree, blind score 6/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 4.8 m/s relative to the water. The water is moving due south at 4.2 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used.

scale = ...............................................
size of resultant velocity = ...............................................
direction of resultant = ...............................................
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction OR a vector has direction and a scalar does not
(a)(ii) [1] B1: energy and temperature (both required)
(b) [1] B1: straight line with non-zero (positive) gradient
(c) [4] B1: scale of at least 1 cm : 1 m/s stated and used | B1: two arrows/lines at right angles (4.8 m/s west, 4.2 m/s south) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1: resultant between 6.2 and 6.6 m/s (about 6.4 m/s) | B1: angle below the west direction between 39.5° and 43.5° (about 41°) OR bearing between 223° and 227° wait-free: 224° to 233° accepted (about 229°)
```
changed: boat speed 6.5 m/s -> 4.8 m/s; water speed 3.5 m/s -> 4.2 m/s; resultant now about 6.4 m/s, angle about 41° below west, bearing about 229°
notes: check: the solver raised a concern: The graph grid and the space for the scale diagram are not shown, so the sketch and scale drawing are described rather than drawn.
**Variant 2: FAILED: the blind solver lost marks on calculation part (c)** (solver: disagree, blind score 6/7)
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

scale = ...............................................
size of resultant velocity = ...............................................
direction of resultant = ...............................................
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction OR a vector has direction and a scalar does not
(a)(ii) [1] B1: energy and temperature (both required)
(b) [1] B1: straight line with non-zero (positive) gradient
(c) [4] B1: scale of at least 1 cm : 1 m/s stated and used | B1: two arrows/lines at right angles (7.5 m/s west, 2.5 m/s south) and correct resultant OR rectangle and correct diagonal (towards bottom left) | B1: resultant between 7.7 and 8.1 m/s (about 7.9 m/s) | B1: angle below the west direction between 17° and 20° (about 18°) OR bearing between 250° and 253° (about 252°)
```
changed: boat speed 6.5 m/s -> 7.5 m/s; water speed 3.5 m/s -> 2.5 m/s; resultant now about 7.9 m/s, angle about 18° below west, bearing about 252°
**Variant 3: OK** (solver: concern, blind score 7/7)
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

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used. Give the direction as an angle measured from west towards south.

scale = ...............................
size of resultant velocity = ...............................
direction of resultant = ...............................
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction OR a vector has direction and a scalar does not
(a)(ii) [1] B1: energy and temperature (both required, no others underlined)
(b) [1] B1: straight line with a non-zero (positive) gradient
(c) [4] B1: scale stated and at least 1 cm : 1 m/s (e.g. 1 cm : 1 m/s gives 8.0 cm and 4.5 cm) | B1: two arrows/lines at 90 degrees (8.0 and 4.5 to scale) and correct resultant drawn OR rectangle and correct diagonal (towards bottom left, i.e. south-west) | B1: resultant between 9.0 and 9.4 m/s (calculated value 9.2 m/s) | B1: angle south of west between 28.0 and 31.0 degrees (calculated 29.4 degrees) OR bearing between 239 and 242 degrees
```
changed: speed relative to water 6.5 m/s -> 8.0 m/s; water speed 3.5 m/s -> 4.5 m/s; resultant 7.4 m/s -> 9.2 m/s; angle 28 degrees -> 29.4 degrees; direction to be given as angle from west towards south (clarified)
notes: check: the solver raised a concern: Fig. 1 is described only as a blank grid, with no axes labelled or scaled, so the graph in (b) can only be sketched generally; the scale diagram in (c) cannot be drawn here, so it is described and...; check: The figure is now a blank grid instead of labelled distance and time axes, so students may need to label the axes themselves. The question also asks for the direction as an angle from west towards...
![alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-3-q1.png](alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-3-q1.png)
![alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-3-q2.png](alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-3-q2.png)
![alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-3-ms1.png](alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-3-ms1.png)
**Variant 4: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 5.0 m/s relative to the water. The water is moving due south at 4.0 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used. Give the direction as an angle measured from west towards south.

scale = ...............................
size of resultant velocity = ...............................
direction of resultant = ...............................
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction OR a vector has direction and a scalar does not
(a)(ii) [1] B1: energy and temperature (both required, no others underlined)
(b) [1] B1: straight line with a non-zero (positive) gradient
(c) [4] B1: scale stated and at least 1 cm : 1 m/s (e.g. 1 cm : 1 m/s gives 5.0 cm and 4.0 cm) | B1: two arrows/lines at 90 degrees (5.0 and 4.0 to scale) and correct resultant drawn OR rectangle and correct diagonal (towards bottom left, i.e. south-west) | B1: resultant between 6.2 and 6.6 m/s (calculated value 6.4 m/s) | B1: angle south of west between 37.5 and 40.0 degrees (calculated 38.7 degrees) OR bearing between 230 and 233 degrees
```
changed: speed relative to water 6.5 m/s -> 5.0 m/s; water speed 3.5 m/s -> 4.0 m/s; resultant 7.4 m/s -> 6.4 m/s; angle 28 degrees -> 38.7 degrees; direction to be given as angle from west towards south (clarified)
notes: check: The figure is now a blank grid instead of labelled axes. The 5.0 and 4.0 m/s values are easier to draw to scale. The question also specifies the angle from west towards south.
![alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-4-q1.png](alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-4-q1.png)
![alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-4-q2.png](alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-4-q2.png)
![alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-4-ms1.png](alternatives-figures-pilot3-images/physics-p4-p4-2-numbers-4-ms1.png)
**Variant 5: FAILED: not needed (enough variants already)** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] blank graph grid for the student to plot on
(a)(i) [1] Speed is a scalar quantity and velocity is a vector quantity.

State how a scalar quantity differs from a vector quantity.
(a)(ii) [1] Underline the two scalar quantities in the list below.

energy   force   impulse   momentum   temperature
(b) [1] A boat is moving at constant speed.

On Fig. 1, sketch a distance-time graph for the boat.
(c) [4] The boat in (b) is moving due west at a speed of 9.0 m/s relative to the water. The water is moving due south at 2.5 m/s.

In the space below, draw a scale diagram to determine the size and direction of the resultant of these two velocities. State the scale used. Give the direction as an angle measured from west towards south.

scale = ...............................
size of resultant velocity = ...............................
direction of resultant = ...............................
-- mark scheme --
(a)(i) [1] B1: (a scalar) does not have direction OR a vector has direction and a scalar does not
(a)(ii) [1] B1: energy and temperature (both required, no others underlined)
(b) [1] B1: straight line with a non-zero (positive) gradient
(c) [4] B1: scale stated and at least 1 cm : 1 m/s (e.g. 1 cm : 1 m/s gives 9.0 cm and 2.5 cm) | B1: two arrows/lines at 90 degrees (9.0 and 2.5 to scale) and correct resultant drawn OR rectangle and correct diagonal (towards bottom left, i.e. south-west) | B1: resultant between 9.1 and 9.5 m/s (calculated value 9.3 m/s) | B1: angle south of west between 14.5 and 16.5 degrees (calculated 15.5 degrees) OR bearing between 253.5 and 255.5 degrees
```
changed: speed relative to water 6.5 m/s -> 9.0 m/s; water speed 3.5 m/s -> 2.5 m/s; resultant 7.4 m/s -> 9.3 m/s; angle 28 degrees -> 15.5 degrees; direction to be given as angle from west towards south (clarified)
notes: check: the solver raised a concern: Fig. 1 is not shown (blank grid, axes not given), but the answers do not depend on its scale. The scale diagram can only be described in words.; check: The figure is now a blank grid instead of labelled axes. The 9.0 cm arrow is long for the space available. The angle is small (about 15.5°) and the accepted range is narrower (±1°) than in the...

### numbers p4-19 (applicable: True, control right: False, 8 calls, $0.146)
**Original**
```
Fig. 1.1 is the distance-time graph for a moving car.
[figure] Distance-time graph on a grid. Vertical axis: distance / m, labelled 0, 100, 200, 300, 400, 500. Horizontal axis: time t / s, labelled 0, 10, 20, 30, 40, 50, 60
(a) [1] On Fig. 1.1, mark a point P where the acceleration of the car is zero.
(b) [0] Determine:
(b)(i) [2] the speed of the car at time t = 15 s
(b)(ii) [2] the average speed of the car between time t = 30 s and time t = 45 s.
(c) [3] At time t = 45 s, the car starts to decelerate. At time t = 55 s and at a distance of 400 m from the starting point, the car stops. It then remains stationary for 5.0 s.

On Fig. 1.1, draw a possible continuation of the distance-time graph.
-- mark scheme --
(a) [1] P marked on line between t = 0 s and t = 30 s
(b)(i) [2] (v =) gradient or 150 / 30 or appropriate division using other points | 5.0 m/s
(b)(ii) [2] (v =) x / t or (300 – 150) / (45 – 30) or 150 / 15 | 10 m/s
(c) [3] gradient decreasing | smooth transition to horizontal and line not too thick | horizontal to (60 s, 400 m)
```
**Variant 1: FAILED: part (a) asks for a plot: give it a figure of kind 'grid' and its number; part (c) asks for a plot: give it a figure of kind 'grid' and its number** (solver: n/a)
**Rewritten**
```
Fig. 1 is the distance-time graph for a moving car.
[figure] graph, x: t / s (0 to 60), y: distance / m (0 to 400), crosses at (0, 0); (10, 40); (20, 80); (30, 120); (35, 153); (40, 198); (45, 255), line: curve
(a) [1] On Fig. 1, mark a point P where the acceleration of the car is zero.
(b) [0] Determine:
(b)(i) [2] the speed of the car at time t = 12 s
(b)(ii) [2] the average speed of the car between time t = 30 s and time t = 45 s.
(c) [3] At time t = 45 s, the car starts to decelerate. At time t = 55 s and at a distance of 330 m from the starting point, the car stops. It then remains stationary for 5.0 s.

On Fig. 1, draw a possible continuation of the distance-time graph.
-- mark scheme --
(a) [1] P marked on line between t = 0 s and t = 30 s
(b) [0] 
(b)(i) [2] C1: (v =) gradient or 120 / 30 or appropriate division using other points | A1: 4.0 m/s
(b)(ii) [2] C1: (v =) x / t or (255 – 120) / (45 – 30) or 135 / 15 | A1: 9.0 m/s
(c) [3] B1: gradient decreasing | B1: smooth transition to horizontal and line not too thick, reaching (55 s, 330 m) | B1: horizontal line from (55 s, 330 m) to (60 s, 330 m)
```
changed: constant speed 5.0 m/s -> 4.0 m/s (points (10,40), (20,80), (30,120)); curve points changed: (40 s, 230 m) -> (40 s, 198 m); (45 s, 300 m) -> (45 s, 255 m); time in (b)(i) 15 s -> 12 s; stopping distance 400 m -> 330 m; y axis maximum 500 m -> 400 m
**Variant 2: FAILED: part (a) asks for a plot: give it a figure of kind 'grid' and its number; part (c) asks for a plot: give it a figure of kind 'grid' and its number** (solver: n/a)
**Rewritten**
```
Fig. 1 is the distance-time graph for a moving car.
[figure] graph, x: t / s (0 to 60), y: distance / m (0 to 500), crosses at (0, 0); (10, 60); (20, 120); (30, 180); (35, 225); (40, 290); (45, 360), line: curve
(a) [1] On Fig. 1, mark a point P where the acceleration of the car is zero.
(b) [0] Determine:
(b)(i) [2] the speed of the car at time t = 25 s
(b)(ii) [2] the average speed of the car between time t = 30 s and time t = 45 s.
(c) [3] At time t = 45 s, the car starts to decelerate. At time t = 56 s and at a distance of 440 m from the starting point, the car stops. It then remains stationary for 4.0 s.

On Fig. 1, draw a possible continuation of the distance-time graph.
-- mark scheme --
(a) [1] P marked on line between t = 0 s and t = 30 s
(b) [0] 
(b)(i) [2] C1: (v =) gradient or 180 / 30 or appropriate division using other points | A1: 6.0 m/s
(b)(ii) [2] C1: (v =) x / t or (360 – 180) / (45 – 30) or 180 / 15 | A1: 12 m/s
(c) [3] B1: gradient decreasing | B1: smooth transition to horizontal and line not too thick, reaching (56 s, 440 m) | B1: horizontal line from (56 s, 440 m) to (60 s, 440 m)
```
changed: constant speed 5.0 m/s -> 6.0 m/s (points (10,60), (20,120), (30,180)); curve points changed: (40 s, 230 m) -> (40 s, 290 m); (45 s, 300 m) -> (45 s, 360 m); time in (b)(i) 15 s -> 25 s; stopping time 55 s -> 56 s and distance 400 m -> 440 m; stationary time 5.0 s -> 4.0 s
**Variant 3: FAILED: most of the original's numbers are still there (5, 30, 45, 55): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 is the distance-time graph for a moving car. Fig. 2 shows blank axes with the same scales as Fig. 1, for use in parts (a) and (c).
[figure] graph, x: time t / s (0 to 60), y: distance / m (0 to 400), crosses at (0, 0); (10, 40); (20, 80); (30, 120); (35, 150); (40, 195); (45, 255), line: curve
[figure] blank graph grid for the student to plot on
(a) [1] On Fig. 2, mark with a cross a point P, at a time where the acceleration of the car is zero. Use the graph in Fig. 1 to decide where to put P.
(b) [0] Determine:
(b)(i) [2] the speed of the car at time t = 25 s
(b)(ii) [2] the average speed of the car between time t = 30 s and time t = 45 s.
(c) [3] At time t = 45 s, the car is 255 m from the start and starts to decelerate. At time t = 55 s and at a distance of 350 m from the starting point, the car stops. It then remains stationary for 5.0 s.

On Fig. 2, draw a possible continuation of the distance-time graph, starting from the point (45 s, 255 m).
-- mark scheme --
(a) [1] B1: P marked on the straight-line section, at a time between t = 0 s and t = 30 s, on the line (0,0) to (30 s, 120 m)
(b) [0] 
(b)(i) [2] C1: gradient OR 120 / 30 OR appropriate division using other points on the straight line | A1: 4.0 m/s
(b)(ii) [2] C1: (v =) x / t OR (255 - 120) / (45 - 30) OR 135 / 15 | A1: 9.0 m/s
(c) [3] B1: gradient decreasing from (45 s, 255 m) | B1: smooth transition to horizontal AND line not too thick | B1: horizontal line from (55 s, 350 m) to (60 s, 350 m)
```
changed: gradient of straight section 5 m/s -> 4 m/s (points (10,40),(20,80),(30,120)); distance at 30 s 150 m -> 120 m; distance at 45 s 300 m -> 255 m; part (b)(i) time 15 s -> 25 s, answer 4.0 m/s; part (b)(ii) answer 10 m/s -> 9.0 m/s; stopping distance 400 m -> 350 m; y-axis maximum 500 m -> 400 m
**Variant 4: FAILED: most of the original's numbers are still there (5, 30, 45, 55): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 is the distance-time graph for a moving car. Fig. 2 shows blank axes with the same scales as Fig. 1, for use in parts (a) and (c).
[figure] graph, x: time t / s (0 to 60), y: distance / m (0 to 500), crosses at (0, 0); (10, 60); (20, 120); (30, 180); (35, 220); (40, 285); (45, 360), line: curve
[figure] blank graph grid for the student to plot on
(a) [1] On Fig. 2, mark with a cross a point P, at a time where the acceleration of the car is zero. Use the graph in Fig. 1 to decide where to put P.
(b) [0] Determine:
(b)(i) [2] the speed of the car at time t = 20 s
(b)(ii) [2] the average speed of the car between time t = 30 s and time t = 45 s.
(c) [3] At time t = 45 s, the car is 360 m from the start and starts to decelerate. At time t = 55 s and at a distance of 450 m from the starting point, the car stops. It then remains stationary for 5.0 s.

On Fig. 2, draw a possible continuation of the distance-time graph, starting from the point (45 s, 360 m).
-- mark scheme --
(a) [1] B1: P marked on the straight-line section, at a time between t = 0 s and t = 30 s, on the line (0,0) to (30 s, 180 m)
(b) [0] 
(b)(i) [2] C1: gradient OR 120 / 20 OR appropriate division using other points on the straight line | A1: 6.0 m/s
(b)(ii) [2] C1: (v =) x / t OR (360 - 180) / (45 - 30) OR 180 / 15 | A1: 12 m/s
(c) [3] B1: gradient decreasing from (45 s, 360 m) | B1: smooth transition to horizontal AND line not too thick | B1: horizontal line from (55 s, 450 m) to (60 s, 450 m)
```
changed: gradient of straight section 5 m/s -> 6 m/s (points (10,60),(20,120),(30,180)); distance at 30 s 150 m -> 180 m; distance at 45 s 300 m -> 360 m; part (b)(i) time 15 s -> 20 s, answer 6.0 m/s; part (b)(ii) answer 10 m/s -> 12 m/s; stopping distance 400 m -> 450 m
**Variant 5: FAILED: the mark scheme is still wrong after one repair: (c) The car stops at t = 52 s and stays stationary for 8.0 s, so the horizontal line should end at t = 60 s; this matches. However, the scheme's third mark...** (solver: uncertain, blind score 8/8)
**Rewritten**
```
Fig. 1 is the distance-time graph for a moving car. Fig. 2 shows blank axes with the same scales as Fig. 1, for use in parts (a) and (c).
[figure] graph, x: time t / s (0 to 60), y: distance / m (0 to 300), crosses at (0, 0); (10, 30); (20, 60); (30, 90); (35, 110); (40, 140); (45, 180), line: curve
[figure] blank graph grid for the student to plot on
(a) [1] On Fig. 2, mark with a cross a point P, at a time where the acceleration of the car is zero. Use the graph in Fig. 1 to decide where to put P.
(b) [0] Determine:
(b)(i) [2] the speed of the car at time t = 24 s
(b)(ii) [2] the average speed of the car between time t = 30 s and time t = 45 s.
(c) [3] At time t = 45 s, the car is 180 m from the start and starts to decelerate. At time t = 52 s and at a distance of 240 m from the starting point, the car stops. It then remains stationary for 8.0 s.

On Fig. 2, draw a possible continuation of the distance-time graph, starting from the point (45 s, 180 m).
-- mark scheme --
(a) [1] B1: P marked on the straight-line section, at a time between t = 0 s and t = 30 s, on the line (0,0) to (30 s, 90 m)
(b) [0] 
(b)(i) [2] C1: gradient OR 90 / 30 OR appropriate division using other points on the straight line | A1: 3.0 m/s
(b)(ii) [2] C1: (v =) x / t OR (180 - 90) / (45 - 30) OR 90 / 15 | A1: 6.0 m/s
(c) [3] B1: gradient decreasing from (45 s, 180 m) | B1: smooth transition to horizontal AND line not too thick | B1: horizontal line from (52 s, 240 m) to (60 s, 240 m)
```
changed: gradient of straight section 5 m/s -> 3 m/s (points (10,30),(20,60),(30,90)); distance at 30 s 150 m -> 90 m; distance at 45 s 300 m -> 180 m; part (b)(i) time 15 s -> 24 s, answer 3.0 m/s; part (b)(ii) answer 10 m/s -> 6.0 m/s; stopping time 55 s -> 52 s, stopping distance 400 m -> 240 m; stationary time 5.0 s -> 8.0 s; y-axis maximum 500 m -> 300 m
notes: check: Fig. 1 data points (35 s, 110 m) and (40 s, 140 m) are not on a smooth curve from (30 s, 90 m) to (45 s, 180 m) in a clearly increasing-gradient way; the gradients are 4 then 6 then 8 m/s so it is...; check: the mark scheme was corrected after review ((b)(i) The straight-line gradient is 90/30 = 3.0 m/s, which is correct for t = 24 s. (b)(ii) (180-90)/(45-30) = 6.0...)

### numbers p4-60 (applicable: True, control right: True, 10 calls, $0.138)
**Original**
```
A lorry is travelling along a straight, horizontal road.

Fig. 1.1 is the distance-time graph for the lorry.
[figure] Distance-time graph on a grid. y-axis: distance / m, labelled 0, 1000, 2000, 3000. x-axis: time t / s, labelled 0, 20, 40, 60, 80, 100, 120, 140. The line start
(a) [0] Using Fig. 1.1, determine:
(a)(i) [2] the speed of the lorry at time t = 30 s
(a)(ii) [2] the average speed of the lorry between time t = 60 s and time t = 120 s.
(b) [0] At time t = 30 s, the total resistive force acting on the lorry is 1.4 × 10^4 N.
(b)(i) [1] Using Fig. 1.1, determine the magnitude of the acceleration of the lorry at time t = 30 s.
(b)(ii) [1] Determine the forward force on the lorry due to its engine at time t = 30 s.
(c) [2] Describe the motion of the lorry between time t = 60 s and time t = 130 s.
-- mark scheme --
(a)(i) [2] C1: (v =) gradient or 1800 / 60 or 900 / 30 | A1: 30 m/s
(a)(ii) [2] C1: (v =) d / t or (average speed =) d / t OR (2700 – 1800) / (120 – 60) = 900 / 60 | A1: (v =) 15 m/s
(b)(i) [1] B1: 0 (m/s^2)
(b)(ii) [1] B1: 1.4 × 10^4 N
(c) [2] B1: speed / velocity decreases (with time) or negative acceleration or deceleration | B1: to zero (speed) / stationary
```
**Variant 1: FAILED: most of the original's numbers are still there (30, 60, 120, 130): change the inputs** (solver: n/a)
**Rewritten**
```
A lorry is travelling along a straight, horizontal road.

Fig. 1 is the distance-time graph for the lorry.
[figure] graph, x: t / s (0 to 140), y: distance / m (0 to 3000), crosses at (0, 0); (20, 600); (40, 1200); (60, 1800); (70, 2050); (80, 2250); (90, 2400); (100, 2500); 
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the speed of the lorry at time t = 30 s
(a)(ii) [2] the average speed of the lorry between time t = 60 s and time t = 120 s.
(b) [0] At time t = 30 s, the total resistive force acting on the lorry is 1.8 × 10^{4} N.
(b)(i) [1] Using Fig. 1, determine the magnitude of the acceleration of the lorry at time t = 30 s.
(b)(ii) [1] Determine the forward force on the lorry due to its engine at time t = 30 s.
(c) [2] Describe the motion of the lorry between time t = 60 s and time t = 130 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (v =) gradient or 1800 / 60 or 900 / 30 | A1: 30 m/s
(a)(ii) [2] C1: (average speed =) d / t or (2550 – 1800) / (120 – 60) = 750 / 60 | A1: 12.5 m/s
(b) [0] 
(b)(i) [1] B1: 0 (m/s^{2})
(b)(ii) [1] B1: 1.8 × 10^{4} N
(c) [2] B1: speed / velocity decreases (with time) or deceleration | B1: to zero (speed) / stationary
```
changed: graph: straight section now reaches 1800 m at 60 s (speed 30 m/s unchanged in form) with new curve levelling at 2550 m by 110 s; resistive force 1.4 × 10^4 N -> 1.8 × 10^4 N; (a)(ii) average speed 15 m/s -> 12.5 m/s; (c) time window 60-130 s kept
**Variant 2: FAILED: most of the original's numbers are still there (30, 60, 120, 130): change the inputs** (solver: n/a)
**Rewritten**
```
A lorry is travelling along a straight, horizontal road.

Fig. 1 is the distance-time graph for the lorry.
[figure] graph, x: t / s (0 to 140), y: distance / m (0 to 3000), crosses at (0, 0); (10, 200); (20, 400); (30, 600); (40, 800); (50, 1000); (60, 1200); (70, 1400); (80,
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the speed of the lorry at time t = 30 s
(a)(ii) [2] the average speed of the lorry between time t = 60 s and time t = 120 s.
(b) [0] At time t = 30 s, the total resistive force acting on the lorry is 9.0 × 10^{3} N.
(b)(i) [1] Using Fig. 1, determine the magnitude of the acceleration of the lorry at time t = 30 s.
(b)(ii) [1] Determine the forward force on the lorry due to its engine at time t = 30 s.
(c) [2] Describe the motion of the lorry between time t = 60 s and time t = 130 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (v =) gradient or 1200 / 60 or 600 / 30 | A1: 20 m/s
(a)(ii) [2] C1: (average speed =) d / t or (1640 – 1200) / (120 – 60) = 440 / 60 | A1: 7.3 m/s (accept 7.33)
(b) [0] 
(b)(i) [1] B1: 0 (m/s^{2})
(b)(ii) [1] B1: 9.0 × 10^{3} N
(c) [2] B1: speed / velocity decreases (with time) or deceleration | B1: to zero (speed) / stationary
```
changed: graph: constant speed 20 m/s up to 70 s, then slows and stops at 1640 m by 110 s; (a)(i) speed 30 m/s -> 20 m/s; (a)(ii) average speed 15 m/s -> 7.3 m/s; resistive force 1.4 × 10^4 N -> 9.0 × 10^3 N
**Variant 3: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
A lorry is travelling along a straight, horizontal road. Fig. 1 is the distance-time graph for the lorry.
[figure] graph, x: t / s (0 to 160), y: distance / m (0 to 3000), crosses at (0, 0); (20, 500); (40, 1000); (60, 1500); (80, 2000); (100, 2350); (120, 2550); (140, 2600)
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the speed of the lorry at time t = 40 s
(a)(ii) [2] the average speed of the lorry between time t = 80 s and time t = 140 s.
(b) [0] At time t = 40 s, the total resistive force acting on the lorry is 1.8 × 10^{4} N.
(b)(i) [1] Using Fig. 1, determine the magnitude of the acceleration of the lorry at time t = 40 s.
(b)(ii) [1] Determine the forward force on the lorry due to its engine at time t = 40 s.
(c) [2] Describe the motion of the lorry between time t = 80 s and time t = 150 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (v =) gradient or 2000 / 80 or 1000 / 40 | A1: 25 m/s
(a)(ii) [2] C1: (v =) d / t or (2600 – 2000) / (140 – 80) = 600 / 60 | A1: (v =) 10 m/s
(b) [0] 
(b)(i) [1] B1: 0 (m/s^{2})
(b)(ii) [1] B1: 1.8 × 10^{4} N
(c) [2] B1: speed / velocity decreases (with time) or negative acceleration or deceleration | B1: to zero (speed) / stationary
```
changed: constant speed 30 m/s -> 25 m/s; straight section ends at 80 s, 2000 m (was 60 s, 1800 m); time for (a)(i) and (b) 30 s -> 40 s; average speed interval 60-120 s -> 80-140 s, distance at end 2700 m -> 2600 m; resistive force 1.4 × 10^4 N -> 1.8 × 10^4 N; axis extended to 160 s; (c) interval 60-130 s -> 80-150 s
![alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-3-q1.png](alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-3-q1.png)
![alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-3-q2.png](alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-3-q2.png)
![alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-3-ms1.png](alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-3-ms1.png)
**Variant 4: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
A lorry is travelling along a straight, horizontal road. Fig. 1 is the distance-time graph for the lorry.
[figure] graph, x: t / s (0 to 120), y: distance / m (0 to 2000), crosses at (0, 0); (10, 200); (25, 500); (40, 800); (50, 1000); (60, 1180); (70, 1340); (80, 1470); (90
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the speed of the lorry at time t = 25 s
(a)(ii) [2] the average speed of the lorry between time t = 50 s and time t = 100 s.
(b) [0] At time t = 25 s, the total resistive force acting on the lorry is 9.0 × 10^{3} N.
(b)(i) [1] Using Fig. 1, determine the magnitude of the acceleration of the lorry at time t = 25 s.
(b)(ii) [1] Determine the forward force on the lorry due to its engine at time t = 25 s.
(c) [2] Describe the motion of the lorry between time t = 50 s and time t = 115 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (v =) gradient or 1000 / 50 or 500 / 25 | A1: 20 m/s
(a)(ii) [2] C1: (v =) d / t or (1600 – 1000) / (100 – 50) = 600 / 50 | A1: (v =) 12 m/s
(b) [0] 
(b)(i) [1] B1: 0 (m/s^{2})
(b)(ii) [1] B1: 9.0 × 10^{3} N
(c) [2] B1: speed / velocity decreases (with time) or negative acceleration or deceleration | B1: to zero (speed) / stationary
```
changed: constant speed 30 m/s -> 20 m/s; straight section ends at 50 s, 1000 m (was 60 s, 1800 m); time for (a)(i) and (b) 30 s -> 25 s; average speed interval 60-120 s -> 50-100 s, final distance 2700 m -> 1600 m; resistive force 1.4 × 10^4 N -> 9.0 × 10^3 N; axes 140 s, 3000 m -> 120 s, 2000 m; (c) interval 60-130 s -> 50-115 s
notes: check: skills or steps differ from the original (The graph at t = 25 s lies on a curve and not on a straight-line section: points (10,200), (25,500), (40,800), (50,1000) are linear, so the...)
![alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-4-q1.png](alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-4-q1.png)
![alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-4-q2.png](alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-4-q2.png)
![alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-4-ms1.png](alternatives-figures-pilot3-images/physics-p4-p4-60-numbers-4-ms1.png)
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree, blind score 8/8)
**Rewritten**
```
A lorry is travelling along a straight, horizontal road. Fig. 1 is the distance-time graph for the lorry.
[figure] graph, x: t / s (0 to 100), y: distance / m (0 to 3000), crosses at (0, 0); (10, 400); (20, 800); (30, 1200); (40, 1600); (50, 1950); (60, 2200); (70, 2350); (8
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the speed of the lorry at time t = 20 s
(a)(ii) [2] the average speed of the lorry between time t = 40 s and time t = 80 s.
(b) [0] At time t = 20 s, the total resistive force acting on the lorry is 2.5 × 10^{4} N.
(b)(i) [1] Using Fig. 1, determine the magnitude of the acceleration of the lorry at time t = 20 s.
(b)(ii) [1] Determine the forward force on the lorry due to its engine at time t = 20 s.
(c) [2] Describe the motion of the lorry between time t = 40 s and time t = 90 s.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (v =) gradient or 1600 / 40 or 800 / 20 | A1: 40 m/s
(a)(ii) [2] C1: (v =) d / t or (2400 – 1600) / (80 – 40) = 800 / 40 | A1: (v =) 20 m/s
(b) [0] 
(b)(i) [1] B1: 0 (m/s^{2})
(b)(ii) [1] B1: 2.5 × 10^{4} N
(c) [2] B1: speed / velocity decreases (with time) or negative acceleration or deceleration | B1: to zero (speed) / stationary
```
changed: constant speed 30 m/s -> 40 m/s; straight section ends at 40 s, 1600 m (was 60 s, 1800 m); time for (a)(i) and (b) 30 s -> 20 s; average speed interval 60-120 s -> 40-80 s, final distance 2700 m -> 2400 m; resistive force 1.4 × 10^4 N -> 2.5 × 10^4 N; axes 140 s -> 100 s; (c) interval 60-130 s -> 40-90 s
notes: check: the mark scheme was corrected after review ((a)(i) The worked answer is wrong in its second alternative: 800 / 20 is not on the graph, since the point at t = 20 s...)

### numbers p4-371 (applicable: True, control right: False, 6 calls, $0.094)
**Original**
```
Fig. 8.1 shows an electrical circuit.
[figure] Circuit diagram: a cell/battery on the left side connected in series with a fixed resistor (top) and component Y (a light-dependent resistor, with arrows showin
[figure] Circuit diagram: a 12 V supply drawn as an open switch/gap at the top, in series with a 4.0 ohm resistor at the bottom, joined by wires forming a rectangular lo
(a) [3] The light intensity at the circuit increases from dark to bright.

State any effect on the resistance of component Y.

State and explain any effect on the reading of the voltmeter.
(b) [0] The circuit shown in Fig. 8.2 is switched on for 2.0 min.

The current in the 4.0 ohm resistor is 3.0 A and the magnitude of the charge on an electron is 1.6 x 10^-19 C.
(b)(i) [3] Calculate the number of electrons that pass through the resistor each second.
(b)(ii) [2] Calculate the power dissipated by the resistor.
-- mark scheme --
(a) [3] (R_Y) decreases | change in V consistent with stated effect on R_Y | change in R_Y / R_total consistent with their stated effect on R_Y OR change in proportion of the total p.d. across Y (or proportion of total p.d. across fixed resistor) consistent with their stated effect on R_Y
(b)(i) [3] (n =) 1.9 x 10^19 (A3) | I = Q / t (C1) | (n =) 3(.0) / 1.6 x 10^-19 OR (n =) Q / 1.6 x 10^-19 (C1)
(b)(ii) [2] (P =) 36 W (A2) | P = IV OR (P =) IV OR 3(.0) x 12 (C1)
```
**Variant 1: OK** (solver: uncertain, blind score 8/8)
**Rewritten**
```
Fig. 1 shows an electrical circuit.
[figure] circuit: supply battery, in series resistor R, ldr Y, voltmeter across Y
[figure] circuit: supply dc, in series switch, resistor R2
(a) [3] The light intensity at the circuit in Fig. 1 increases from dark to bright.

State any effect on the resistance of component Y.

State and explain any effect on the reading of the voltmeter.
(b) [0] The circuit shown in Fig. 2 is switched on for 3.0 min. The supply is 10 V and the resistance of the resistor R2 is 2.0 ohm. The current in the resistor is 5.0 A and the magnitude of the charge on an electron is 1.6 x 10^{-19} C.
(b)(i) [3] Calculate the number of electrons that pass through the resistor each second.
(b)(ii) [2] Calculate the power dissipated by the resistor.
-- mark scheme --
(a) [3] B1: (resistance of Y) decreases | B1: (voltmeter reading) decreases, consistent with their stated effect on the resistance of Y | B1: explanation consistent with their stated effect on the resistance of Y, e.g. Y has a smaller share of the total p.d. (or the fixed resistor has a larger share) OR the total resistance decreases and the current increases
(b) [0] 
(b)(i) [3] C1: I = Q / t (so Q = 5.0 C each second) | C1: (n =) 5.0 / 1.6 x 10^{-19} OR (n =) Q / 1.6 x 10^{-19} | A1: (n =) 3.1 x 10^{19}
(b)(ii) [2] C1: P = IV OR (P =) 5.0 x 10 | A1: (P =) 50 W
```
changed: supply p.d. 12 V -> 10 V; resistance 4.0 ohm -> 2.0 ohm; current 3.0 A -> 5.0 A; time 2.0 min -> 3.0 min; answers: 1.9 x 10^{19} -> 3.1 x 10^{19}; 36 W -> 50 W
notes: check: Part (b) now says the supply is 10 V and R2 is 2.0 ohm, and these values are consistent with a 5.0 A current. The (b)(ii) calculation is unchanged in skill.
![alternatives-figures-pilot3-images/physics-p4-p4-371-numbers-1-q1.png](alternatives-figures-pilot3-images/physics-p4-p4-371-numbers-1-q1.png)
![alternatives-figures-pilot3-images/physics-p4-p4-371-numbers-1-q2.png](alternatives-figures-pilot3-images/physics-p4-p4-371-numbers-1-q2.png)
![alternatives-figures-pilot3-images/physics-p4-p4-371-numbers-1-ms1.png](alternatives-figures-pilot3-images/physics-p4-p4-371-numbers-1-ms1.png)
**Variant 2: FAILED: most of the original's numbers are still there (0, 4): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 shows an electrical circuit.
[figure] circuit: supply battery, in series resistor R, ldr Y, voltmeter across Y
[figure] circuit: supply dc, in series switch, resistor R2
(a) [3] The light intensity at the circuit in Fig. 1 increases from dark to bright.

State any effect on the resistance of component Y.

State and explain any effect on the reading of the voltmeter.
(b) [0] The circuit shown in Fig. 2 is switched on for 1.0 min. The supply is 20 V and the resistance of the resistor R2 is 5.0 ohm. The current in the resistor is 4.0 A and the magnitude of the charge on an electron is 1.6 x 10^{-19} C.
(b)(i) [3] Calculate the number of electrons that pass through the resistor each second.
(b)(ii) [2] Calculate the power dissipated by the resistor.
-- mark scheme --
(a) [3] B1: (resistance of Y) decreases | B1: (voltmeter reading) decreases, consistent with their stated effect on the resistance of Y | B1: explanation consistent with their stated effect on the resistance of Y, e.g. Y has a smaller share of the total p.d. (or the fixed resistor has a larger share) OR the total resistance decreases and the current increases
(b) [0] 
(b)(i) [3] C1: I = Q / t (so Q = 4.0 C each second) | C1: (n =) 4.0 / 1.6 x 10^{-19} OR (n =) Q / 1.6 x 10^{-19} | A1: (n =) 2.5 x 10^{19}
(b)(ii) [2] C1: P = IV OR (P =) 4.0 x 20 | A1: (P =) 80 W
```
changed: supply p.d. 12 V -> 20 V; resistance 4.0 ohm -> 5.0 ohm; current 3.0 A -> 4.0 A; time 2.0 min -> 1.0 min; answers: 1.9 x 10^{19} -> 2.5 x 10^{19}; 36 W -> 80 W
**Variant 3: FAILED: most of the original's numbers are still there (0, 4): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 shows an electrical circuit.
[figure] circuit: supply cell, in series resistor R, ldr Y, voltmeter across Y
[figure] circuit: supply dc, in series switch, resistor R
(a) [3] The light intensity at the circuit in Fig. 1 increases from dark to bright.

State any effect on the resistance of component Y.

State and explain any effect on the reading of the voltmeter.
(b) [0] The circuit shown in Fig. 2 is switched on for 3.0 min. The supply is 24 V and the resistor has resistance 6.0 ohm.

The current in the 6.0 ohm resistor is 4.0 A and the magnitude of the charge on an electron is 1.6 x 10^{-19} C.
(b)(i) [3] Calculate the number of electrons that pass through the resistor each second.
(b)(ii) [2] Calculate the power dissipated by the resistor.
-- mark scheme --
(a) [3] (R_Y) decreases | reading on voltmeter decreases (consistent with stated effect on R_Y) | explanation: Y has a smaller share of the total resistance so a smaller proportion of the total p.d. is across Y (OR total resistance decreases, current increases, p.d. across fixed resistor increases so p.d. across Y decreases) (ecf from their stated effect on R_Y)
(b) [0] 
(b)(i) [3] I = Q / t (C1) | (n =) Q / 1.6 x 10^{-19} OR (n =) 4(.0) / 1.6 x 10^{-19} (C1) | (n =) 2.5 x 10^{19} (A1)
(b)(ii) [2] P = IV OR 4(.0) x 24 (C1) | (P =) 96 W (A1)
```
changed: supply 12 V -> 24 V; resistance 4.0 ohm -> 6.0 ohm; current 3.0 A -> 4.0 A; time 2.0 min -> 3.0 min; answers: n 1.9 x 10^19 -> 2.5 x 10^19; P 36 W -> 96 W
**Variant 4: FAILED: most of the original's numbers are still there (0, 4): change the inputs** (solver: n/a)
**Rewritten**
```
Fig. 1 shows an electrical circuit.
[figure] circuit: supply cell, in series resistor R, ldr Y, voltmeter across Y
[figure] circuit: supply dc, in series switch, resistor R
(a) [3] The light intensity at the circuit in Fig. 1 increases from dark to bright.

State any effect on the resistance of component Y.

State and explain any effect on the reading of the voltmeter.
(b) [0] The circuit shown in Fig. 2 is switched on for 4.0 min. The supply is 10 V and the resistor has resistance 2.0 ohm.

The current in the 2.0 ohm resistor is 5.0 A and the magnitude of the charge on an electron is 1.6 x 10^{-19} C.
(b)(i) [3] Calculate the number of electrons that pass through the resistor each second.
(b)(ii) [2] Calculate the power dissipated by the resistor.
-- mark scheme --
(a) [3] (R_Y) decreases | reading on voltmeter decreases (consistent with stated effect on R_Y) | explanation: Y has a smaller share of the total resistance so a smaller proportion of the total p.d. is across Y (OR total resistance decreases, current increases, p.d. across fixed resistor increases so p.d. across Y decreases) (ecf from their stated effect on R_Y)
(b) [0] 
(b)(i) [3] I = Q / t (C1) | (n =) Q / 1.6 x 10^{-19} OR (n =) 5(.0) / 1.6 x 10^{-19} (C1) | (n =) 3.1 x 10^{19} (A1)
(b)(ii) [2] P = IV OR 5(.0) x 10 (C1) | (P =) 50 W (A1)
```
changed: supply 12 V -> 10 V; resistance 4.0 ohm -> 2.0 ohm; current 3.0 A -> 5.0 A; time 2.0 min -> 4.0 min; answers: n 1.9 x 10^19 -> 3.1 x 10^19; P 36 W -> 50 W

### numbers p4-404 (applicable: True, control right: True, 15 calls, $0.146)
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
**Variant 1: FAILED: part (a)(iii)1: the working '9.0 / (300 + 600) = 0.010' is not a plain arithmetic expression** (solver: agree, blind score 7/7)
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
(a)(iii)1 [2] C1: total resistance = 300 + 600 = 900 (Ω) (accept I = V/R in any form for this mark only if 9.0/900 is shown; do not credit 9.0/600 or 9.0/300 alone) | A1: I = 9.0 / 900 = 0.010 A (accept 10 mA)
(a)(iii)2 [1] 6.0 V
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 9.0 V; resistance of Y 400 Ω -> 600 Ω; resistance of X in bright light 350 Ω -> 300 Ω; current 0.016 A -> 0.010 A; p.d. across Y 6.4 V -> 6.0 V
notes: check: the mark scheme was corrected after review ((a)(iii)1: 9.0/900 = 0.010 A, correct. (a)(iii)2: 0.010 × 600 = 6.0 V, correct. No fault.)
**Variant 2: OK** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter.
On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 8.0 V.
Component Y has a resistance of 500 Ω.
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
(a)(iii)1 [2] C1: R_total = 500 + 300 = 800 (Ω) OR (I =) V/R in any form with R = 800 or 8.0/800 (do not credit 8.0/500 or 8.0/300) | A1: 0.010 A (accept 1.0 × 10^-2 A; 10 mA)
(a)(iii)2 [1] 5.0 V (ecf from current in (a)(iii)1: I × 500)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 8.0 V; resistance of Y 400 Ω -> 500 Ω; resistance of X in bright light 350 Ω -> 300 Ω; current 0.016 A -> 0.010 A; p.d. across Y 6.4 V -> 5.0 V
notes: check: the solver raised a concern: Fig. 1 is not provided, so the voltmeter position in (a)(ii) can only be described in words.; check: the mark scheme was corrected after review ((a)(iii)1: total R = 500 + 300 = 800 Ω, and 8.0/800 = 0.010 A, correct. (a)(iii)2: 0.010 × 500 = 5.0 V, correct. No...)
![alternatives-figures-pilot3-images/physics-p4-p4-404-numbers-2-q1.png](alternatives-figures-pilot3-images/physics-p4-p4-404-numbers-2-q1.png)
![alternatives-figures-pilot3-images/physics-p4-p4-404-numbers-2-q2.png](alternatives-figures-pilot3-images/physics-p4-p4-404-numbers-2-q2.png)
![alternatives-figures-pilot3-images/physics-p4-p4-404-numbers-2-ms1.png](alternatives-figures-pilot3-images/physics-p4-p4-404-numbers-2-ms1.png)
**Variant 3: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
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
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 9.0 V; resistance of Y 400 Ω -> 600 Ω; resistance of X in bright light 350 Ω -> 300 Ω; current 0.016 A -> 0.010 A; p.d. across Y 6.4 V -> 6.0 V
**Variant 4: FAILED: not needed (enough variants already)** (solver: concern, blind score 7/7)
**Rewritten**
```
[figure] circuit: supply battery, in series ldr X, resistor Y
(a) [0] Fig. 1 shows a circuit.
(a)(i) [1] State the name of component X.
(a)(ii) [1] The potential difference (p.d.) across component Y is measured with a voltmeter. On Fig. 1, draw the symbol for the voltmeter and its connections to the circuit.
(a)(iii) [0] The electromotive force (e.m.f.) of the battery is 6.0 V. Component Y has a resistance of 200 Ω. In a brightly lit room, the resistance of component X is 300 Ω.
(a)(iii)1 [2] Calculate the current in the circuit.
(a)(iii)2 [1] Calculate the p.d. across component Y.
(a)(iv) [1] In a dark room, the resistance of component X is very large. State the effect this will have on the p.d. across component Y.
(b) [1] Suggest a practical use for component X.
-- mark scheme --
(a) [0] 
(a)(i) [1] light-dependent resistor / LDR
(a)(ii) [1] voltmeter connected in parallel with component Y
(a)(iii) [0] 
(a)(iii)1 [2] C1: (I =) V/R in any form or 6.0/200 or 6.0/300 or 6.0/500 OR (R_total = R1 + R2 =) 500 (Ω) | A1: 0.012 A
(a)(iii)2 [1] 2.4 V (ecf from (a)(iii)1)
(a)(iv) [1] (in a dark room the p.d. across component Y) decreases
(b) [1] one named practical application of LDR e.g. switch on street lights (at night) / turn on security light (at night)
```
changed: e.m.f. 12 V -> 6.0 V; resistance of Y 400 Ω -> 200 Ω; resistance of X in bright light 350 Ω -> 300 Ω; current 0.016 A -> 0.012 A; p.d. across Y 6.4 V -> 2.4 V
notes: check: the solver raised a concern: Fig. 1 is not shown, but the circuit is described as a battery in series with LDR X and resistor Y, which is enough to answer.

### numbers p4-419 (applicable: True, control right: False, 10 calls, $0.081)
**Original**
```
Fig. 10.1 shows a circuit containing a filament lamp of resistance 0.30 Ω and two resistors, each of resistance 0.20 Ω.
[figure] Circuit diagram with an open switch gap (two open terminals) at the top of an outer loop. A 0.20 Ω resistor and a filament lamp (0.30 Ω) are connected in parall
(a) [3] Calculate the combined resistance of the lamp and the two resistors.
(b) [2] The potential difference (p.d.) of the supply is increased so that the current in the lamp increases.

State and explain any change in the resistance of the lamp.
-- mark scheme --
(a) [3] C1: 1/Rp = 1/R1 + 1/R2 OR (Rp =) 1/(1/R1 + 1/R2) OR (Rp =) R1R2/(R1 + R2) OR (0.2 × 0.3)/(0.2 + 0.3) OR 0.6 × 0.2 | C1: (Rp =) 0.12 (Ω) | A1: (Rt = 0.12 Ω + 0.20 Ω =) 0.32 Ω
(b) [2] M1: Statement: resistance of lamp increases | A1: Explanation: temperature of lamp increases
```
**Variant 1: FAILED: the mark scheme is still wrong after one repair: Part (a): 0.4×0.6/(0.4+0.6)=0.24 Ω and 0.24+0.40=0.64 Ω are correct. Part (b) is fine, with no arithmetic.** (solver: uncertain, blind score 5/5)
**Rewritten**
```
Fig. 1 shows a circuit containing a filament lamp of resistance 0.60 Ω and two resistors, each of resistance 0.40 Ω. One resistor is in parallel with the lamp. The parallel combination is in series with the other resistor.
[figure] circuit: supply cell, in series switch, resistor R2, parallel branches [['resistor R1'], ['lamp L']]
(a) [3] Calculate the combined resistance of the lamp and the two resistors.
(b) [2] The potential difference (p.d.) of the supply is increased so that the current in the lamp increases.

State and explain any change in the resistance of the lamp.
-- mark scheme --
(a) [3] C1: 1/Rp = 1/R1 + 1/R2 OR (Rp =) 1/(1/R1 + 1/R2) OR (Rp =) R1R2/(R1 + R2) OR (0.4 × 0.6)/(0.4 + 0.6) | C1: (Rp =) 0.24 (Ω) | A1: (Rt = 0.24 Ω + 0.40 Ω =) 0.64 Ω
(b) [2] Resistance of the lamp increases | Temperature of the filament increases (as current/power increases), so resistance increases (accept: metal ions vibrate more / more collisions with electrons)
```
changed: lamp resistance 0.30 Ω -> 0.60 Ω; resistors 0.20 Ω -> 0.40 Ω; parallel resistance 0.12 Ω -> 0.24 Ω; total resistance 0.32 Ω -> 0.64 Ω
notes: check: the mark scheme was corrected after review (Part (a): 0.4×0.6/(0.4+0.6)=0.24 Ω, plus 0.40 Ω = 0.64 Ω. This is correct. No fault.)
**Variant 2: FAILED: the mark scheme is still wrong after one repair: Part (a): 0.5×0.8/1.3 = 0.4/1.3 = 0.3077 Ω, so 0.31 (accept 0.308) is correct. 0.3077+0.50 = 0.8077 Ω, so 0.81 (accept 0.808) is correct. Part (b) is fine.** (solver: uncertain, blind score 5/5)
**Rewritten**
```
Fig. 1 shows a circuit containing a filament lamp of resistance 0.80 Ω and two resistors, each of resistance 0.50 Ω. One resistor is in parallel with the lamp. The parallel combination is in series with the other resistor.
[figure] circuit: supply cell, in series switch, resistor R2, parallel branches [['resistor R1'], ['lamp L']]
(a) [3] Calculate the combined resistance of the lamp and the two resistors.
(b) [2] The potential difference (p.d.) of the supply is increased so that the current in the lamp increases.

State and explain any change in the resistance of the lamp.
-- mark scheme --
(a) [3] C1: 1/Rp = 1/R1 + 1/R2 OR (Rp =) 1/(1/R1 + 1/R2) OR (Rp =) R1R2/(R1 + R2) OR (0.5 × 0.8)/(0.5 + 0.8) | C1: (Rp =) 0.31 (Ω) (accept 0.308) | A1: (Rt = 0.308 Ω + 0.50 Ω =) 0.81 Ω (accept 0.808)
(b) [2] M1: Statement: resistance of lamp increases | A1: Explanation: temperature of lamp increases
```
changed: lamp resistance 0.30 Ω -> 0.80 Ω; resistors 0.20 Ω -> 0.50 Ω; parallel resistance 0.12 Ω -> 0.31 Ω; total resistance 0.32 Ω -> 0.81 Ω
notes: check: The numbers are slightly less tidy (0.308 Ω), but the method and number of steps are the same.; check: the mark scheme was corrected after review (Part (a): 0.5×0.8/(0.5+0.8)=0.4/1.3=0.3077 Ω, which rounds to 0.31 Ω. Adding 0.50 Ω gives 0.8077 Ω, which rounds to...)
**Variant 3: FAILED: Fig. 1: the circuit's supply must be cell, battery, dc or ac** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a circuit containing a filament lamp of resistance 0.45 Ω and two resistors, each of resistance 0.30 Ω.
[figure] circuit: supply none, in series resistor R2, parallel branches [['resistor R1'], ['lamp L']]
(a) [3] Calculate the combined resistance of the lamp and the two resistors.
(b) [2] The potential difference (p.d.) of the supply is increased so that the current in the lamp increases.

State and explain any change in the resistance of the lamp.
-- mark scheme --
(a) [3] C1: 1/Rp = 1/R1 + 1/R2 OR Rp = 1/(1/R1 + 1/R2) OR Rp = R1R2/(R1 + R2) OR (0.30 × 0.45)/(0.30 + 0.45) | C1: Rp = 0.18 (Ω) | A1: R = 0.18 + 0.30 = 0.48 Ω
(b) [2] M1: Statement: resistance of lamp increases | A1: Explanation: temperature of lamp (filament) increases
```
changed: lamp resistance 0.30 Ω -> 0.45 Ω; both resistors 0.20 Ω -> 0.30 Ω; parallel resistance 0.12 Ω -> 0.18 Ω; total resistance 0.32 Ω -> 0.48 Ω
**Variant 4: FAILED: Fig. 1: the circuit's supply must be cell, battery, dc or ac** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a circuit containing a filament lamp of resistance 0.90 Ω and two resistors, each of resistance 0.60 Ω.
[figure] circuit: supply none, in series resistor R2, parallel branches [['resistor R1'], ['lamp L']]
(a) [3] Calculate the combined resistance of the lamp and the two resistors.
(b) [2] The potential difference (p.d.) of the supply is increased so that the current in the lamp increases.

State and explain any change in the resistance of the lamp.
-- mark scheme --
(a) [3] C1: 1/Rp = 1/R1 + 1/R2 OR Rp = 1/(1/R1 + 1/R2) OR Rp = R1R2/(R1 + R2) OR (0.60 × 0.90)/(0.60 + 0.90) | C1: Rp = 0.36 (Ω) | A1: R = 0.36 + 0.60 = 0.96 Ω
(b) [2] M1: Statement: resistance of lamp increases | A1: Explanation: temperature of lamp (filament) increases
```
changed: lamp resistance 0.30 Ω -> 0.90 Ω; both resistors 0.20 Ω -> 0.60 Ω; parallel resistance 0.12 Ω -> 0.36 Ω; total resistance 0.32 Ω -> 0.96 Ω
**Variant 5: FAILED: Fig. 1: the circuit's supply must be cell, battery, dc or ac** (solver: n/a)
**Rewritten**
```
Fig. 1 shows a circuit containing a filament lamp of resistance 0.75 Ω and two resistors, each of resistance 0.50 Ω.
[figure] circuit: supply none, in series resistor R2, parallel branches [['resistor R1'], ['lamp L']]
(a) [3] Calculate the combined resistance of the lamp and the two resistors.
(b) [2] The potential difference (p.d.) of the supply is increased so that the current in the lamp increases.

State and explain any change in the resistance of the lamp.
-- mark scheme --
(a) [3] C1: 1/Rp = 1/R1 + 1/R2 OR Rp = 1/(1/R1 + 1/R2) OR Rp = R1R2/(R1 + R2) OR (0.50 × 0.75)/(0.50 + 0.75) | C1: Rp = 0.30 (Ω) | A1: R = 0.30 + 0.50 = 0.80 Ω
(b) [2] M1: Statement: resistance of lamp increases | A1: Explanation: temperature of lamp (filament) increases
```
changed: lamp resistance 0.30 Ω -> 0.75 Ω; both resistors 0.20 Ω -> 0.50 Ω; parallel resistance 0.12 Ω -> 0.30 Ω; total resistance 0.32 Ω -> 0.80 Ω

### numbers p4-433 (applicable: True, control right: False, 6 calls, $0.044)
**Original**
```
Fig. 8.1 is a circuit diagram.
[figure] Circuit diagram. A 24 V supply is shown at the top with an open gap (two open terminals) in the wire. The wire runs down each side to two junction dots. Between
(a) [4] Calculate the resistance of the circuit,
(b) [2] Calculate the potential difference (p.d.) across the 8.0 Ω resistor.
-- mark scheme --
(a) [4] C1: R_S = R_A + R_B in any form OR (R_S =) R_A + R_B OR (R_S =) 4 + 8 | C1: (R_S =) 12 (Ω) | C1: (R_P =) 1 / (1/R_S + 1/R_C) in any form OR (R_P =) R_S R_C / (R_S + R_C) OR (R_P =) 1 / (1/12 + 1/6) OR (R_P =) (6 × 12) / 18 | A1: (R_P =) 4.0 Ω
(b) [2] C1: V_8 = supply V × (8/12) OR = 24 × (8/12) | A1: (V_8 =) 16 V | OR alternative route | (C1): I_8 = supply V / 12 OR = 24 / 12 OR = 2 (A) | (A1): (V_8 = 2 × 8 =) 16 V
```
**Variant 1: OK** (solver: uncertain, blind score 6/6)
**Rewritten**
```
Fig. 1 is a circuit diagram. The supply has a potential difference (p.d.) of 30 V. The upper branch contains a 12 Ω resistor in series with a 6.0 Ω resistor. The lower branch contains a single 9.0 Ω resistor.
[figure] circuit: supply battery, in series nothing, parallel branches [['resistor R1', 'resistor R2'], ['resistor R3']]
(a) [4] Calculate the resistance of the circuit.
(b) [2] Calculate the potential difference (p.d.) across the 12 Ω resistor.
-- mark scheme --
(a) [4] C1: R_S = R_A + R_B in any form OR (R_S =) 12 + 6.0 | C1: (R_S =) 18 (Ω) | C1: (R_P =) 1 / (1/R_S + 1/R_C) in any form OR (R_P =) R_S R_C / (R_S + R_C) OR (R_P =) 1 / (1/18 + 1/9) OR (R_P =) (9.0 × 18) / 27 | A1: (R_P =) 6.0 Ω
(b) [2] C1: V_12 = supply V × (12/18) OR = 30 × (12/18) OR alternative route: I = 30 / 18 (= 1.67 A) | A1: (V_12 =) 20 V OR (V_12 = 1.67 × 12 =) 20 V
```
changed: supply p.d. 24 V -> 30 V; 8.0 Ω resistor -> 12 Ω; 4.0 Ω resistor -> 6.0 Ω; 6.0 Ω resistor -> 9.0 Ω; series resistance 12 Ω -> 18 Ω; circuit resistance 4.0 Ω -> 6.0 Ω; p.d. 16 V -> 20 V
**Variant 2: OK** (solver: uncertain, blind score 6/6)
**Rewritten**
```
Fig. 1 is a circuit diagram. The supply has a potential difference (p.d.) of 18 V. The upper branch contains a 5.0 Ω resistor in series with a 10 Ω resistor. The lower branch contains a single 30 Ω resistor.
[figure] circuit: supply battery, in series nothing, parallel branches [['resistor R1', 'resistor R2'], ['resistor R3']]
(a) [4] Calculate the resistance of the circuit.
(b) [2] Calculate the potential difference (p.d.) across the 5.0 Ω resistor.
-- mark scheme --
(a) [4] C1: R_S = R_A + R_B in any form OR (R_S =) 5.0 + 10 | C1: (R_S =) 15 (Ω) | C1: (R_P =) 1 / (1/R_S + 1/R_C) in any form OR (R_P =) R_S R_C / (R_S + R_C) OR (R_P =) 1 / (1/15 + 1/30) OR (R_P =) (15 × 30) / 45 | A1: (R_P =) 10 Ω
(b) [2] C1: V_5 = supply V × (5/15) OR = 18 × (5/15) OR alternative route: I = 18 / 15 (= 1.2 A) | A1: (V_5 =) 6.0 V OR (V_5 = 1.2 × 5.0 =) 6.0 V
```
changed: supply p.d. 24 V -> 18 V; 8.0 Ω resistor -> 5.0 Ω; 4.0 Ω resistor -> 10 Ω; 6.0 Ω resistor -> 30 Ω; series resistance 12 Ω -> 15 Ω; circuit resistance 4.0 Ω -> 10 Ω; p.d. 16 V -> 6.0 V

### numbers p4-586 (applicable: True, control right: None, 2 calls, $0.124)
**Original**
```
Strontium-90 (90/38 Sr) is a radioactive isotope that contains 38 protons and 52 neutrons. Strontium-90 decays to form an isotope of yttrium (Y) by emitting beta (β) particles.
time / h | recorded count rate counts / min
0 | 68
50 | 49
100 | 38
150 | 32
200 | 26
250 | 24
300 | 20
350 | 21
400 | 20
[figure] Graph of count rate due to yttrium (counts/min, 0 to 48, gridlines every 4) against time/h (0 to about 320, labelled every 20). A smooth decreasing curve starts
(a)(i) [2] Suggest how the nucleus of a stable isotope of strontium differs from a nucleus of strontium-90. Explain your answer.
suggestion
explanation
(a)(ii) [2] Complete the nuclide equation for the decay of strontium-90 to yttrium.
90/38 Sr → [ ]/[ ] Y + [ ]/[ ] β
(a)(iii) [2] Explain why scientists limit the amount of time they are exposed to radioactive strontium.
(b) [0] Yttrium is also unstable. A scientist places a sample of yttrium near a radiation detector. Table 9.1 shows the count rate recorded by the detector as the sample decays.
Fig. 9.1 shows a graph of the count rate due to yttrium against time.
(b)(i) [3] Use Fig. 9.1 to determine the half-life of yttrium. Show your working.
half-life = ........ h
(b)(ii) [1] Explain the difference between the count rate in Table 9.1 and the count rate due to yttrium plotted on the graph in Fig. 9.1.
-- mark scheme --
(a)(i) [2] A2: (stable isotope) has fewer neutrons AND radioactive isotopes (usually) have an excess of neutrons OR (stable isotope) has fewer neutrons AND radioactive isotopes are too heavy | C1: any one from: (stable isotope) has fewer neutrons; radioactive isotopes (usually) have more neutrons; radioactive isotopes are too heavy
(a)(ii) [2] B1: 90/39 Y | B1: 0/-1 β
(a)(iii) [2] A2: ionising radiation is harmful (to humans) OR beta particles are ionising and harmful (to humans) | C1: any one from: radiation is / beta particles are harmful; beta particles ionise; it ionises AND is harmful
(b)(i) [3] A3: 72 <= half-life <= 76 (h); braille: 80 h (mark based on candidate choice of halving) | C1: evidence of count rate halved e.g. 48 ÷ 2 = 24 | C1: evidence on graph or in working that Fig. 9.1 is used to find time for count rate to halve
(b)(ii) [1] B1: any one from: table includes background radiation owtte; graph does not have background count rate owtte; graph has corrected count rate
```
**Variant 1: FAILED: keep Table 1 to at most 8 data rows** (solver: n/a)
**Rewritten**
```
Strontium-89 (89/38 Sr) is a radioactive isotope that contains 38 protons and 51 neutrons. Strontium-89 decays to form an isotope of yttrium (Y) by emitting beta (β) particles.
time / h | recorded count rate / counts per min
0 | 55
50 | 37
100 | 28
150 | 22
200 | 19
250 | 17
300 | 16
350 | 16
400 | 15
[figure] graph, x: time / h (0 to 320), y: count rate due to yttrium / counts per min (0 to 44), crosses at (0, 40); (30, 28.3); (60, 20); (90, 14.1); (120, 10); (180, 5
(a)(i) [2] Suggest how the nucleus of a stable isotope of strontium differs from a nucleus of strontium-89. Explain your answer.
(a)(ii) [2] Complete the nuclide equation for the decay of strontium-89 to yttrium.
89/38 Sr → [ ]/[ ] Y + [ ]/[ ] β
(a)(iii) [2] Explain why scientists limit the amount of time they are exposed to radioactive strontium.
(b) [0] Yttrium is also unstable. A scientist places a sample of yttrium near a radiation detector. Table 1 shows the count rate recorded by the detector as the sample decays. Fig. 1 shows a graph of the count rate due to yttrium against time.
(b)(i) [3] Use Fig. 1 to determine the half-life of yttrium. Show your working.
(b)(ii) [1] Explain the difference between the count rate in Table 1 and the count rate due to yttrium plotted on the graph in Fig. 1.
-- mark scheme --
(a)(i) [2] C1: (stable isotope) has fewer neutrons OR radioactive isotopes (usually) have more neutrons OR radioactive isotopes are too heavy | A1: the stable isotope has fewer neutrons AND radioactive isotopes (usually) have an excess of neutrons OR are too heavy
(a)(ii) [2] B1: 89/39 Y | B1: 0/-1 β
(a)(iii) [2] C1: any one from: radiation is harmful; beta particles are harmful; beta particles ionise; it ionises AND is harmful | A1: ionising radiation is harmful (to humans) OR beta particles are ionising and harmful (to humans)
(b) [0] 
(b)(i) [3] C1: evidence of count rate halved e.g. 40 ÷ 2 = 20 | C1: evidence on graph or in working that Fig. 1 is used to find the time for the count rate to halve | A1: 57 <= half-life <= 63 (h) (mark based on the candidate's choice of halving; expected value 60 h)
(b)(ii) [1] B1: any one from: table includes background radiation owtte; graph does not have background count rate owtte; graph has corrected count rate
```
changed: strontium-90 -> strontium-89 (51 neutrons instead of 52); yttrium product 89/39 Y; Table 1 count rates: background about 15 counts per min instead of about 20; initial yttrium count rate 48 -> 40 counts per min; half-life about 74 h -> 60 h; graph points recalculated; accepted range 57 to 63 h
**Variant 2: FAILED: keep Table 1 to at most 8 data rows** (solver: n/a)
**Rewritten**
```
Strontium-91 (91/38 Sr) is a radioactive isotope that contains 38 protons and 53 neutrons. Strontium-91 decays to form an isotope of yttrium (Y) by emitting beta (β) particles.
time / h | recorded count rate / counts per min
0 | 66
50 | 48
100 | 36
150 | 28
200 | 22
250 | 18
300 | 16
350 | 14
400 | 13
[figure] graph, x: time / h (0 to 400), y: count rate due to yttrium / counts per min (0 to 60), crosses at (0, 56); (45, 39.6); (90, 28); (135, 19.8); (180, 14); (225, 
(a)(i) [2] Suggest how the nucleus of a stable isotope of strontium differs from a nucleus of strontium-91. Explain your answer.
(a)(ii) [2] Complete the nuclide equation for the decay of strontium-91 to yttrium.
91/38 Sr → [ ]/[ ] Y + [ ]/[ ] β
(a)(iii) [2] Explain why scientists limit the amount of time they are exposed to radioactive strontium.
(b) [0] Yttrium is also unstable. A scientist places a sample of yttrium near a radiation detector. Table 1 shows the count rate recorded by the detector as the sample decays. Fig. 1 shows a graph of the count rate due to yttrium against time.
(b)(i) [3] Use Fig. 1 to determine the half-life of yttrium. Show your working.
(b)(ii) [1] Explain the difference between the count rate in Table 1 and the count rate due to yttrium plotted on the graph in Fig. 1.
-- mark scheme --
(a)(i) [2] C1: (stable isotope) has fewer neutrons OR radioactive isotopes (usually) have more neutrons OR radioactive isotopes are too heavy | A1: the stable isotope has fewer neutrons AND radioactive isotopes (usually) have an excess of neutrons OR are too heavy
(a)(ii) [2] B1: 91/39 Y | B1: 0/-1 β
(a)(iii) [2] C1: any one from: radiation is harmful; beta particles are harmful; beta particles ionise; it ionises AND is harmful | A1: ionising radiation is harmful (to humans) OR beta particles are ionising and harmful (to humans)
(b) [0] 
(b)(i) [3] C1: evidence of count rate halved e.g. 56 ÷ 2 = 28 | C1: evidence on graph or in working that Fig. 1 is used to find the time for the count rate to halve | A1: 86 <= half-life <= 94 (h) (mark based on the candidate's choice of halving; expected value 90 h)
(b)(ii) [1] B1: any one from: table includes background radiation owtte; graph does not have background count rate owtte; graph has corrected count rate
```
changed: strontium-90 -> strontium-91 (53 neutrons instead of 52); yttrium product 91/39 Y; Table 1 count rates: background about 10 counts per min instead of about 20; initial yttrium count rate 48 -> 56 counts per min; half-life about 74 h -> 90 h; graph points recalculated; accepted range 86 to 94 h
**Variant 3: FAILED: most of the original's numbers are still there (-90, 20, 38, 50, 52): change the inputs** (solver: n/a)
**Rewritten**
```
Strontium-90 (^{90}_{38}Sr) is a radioactive isotope that contains 38 protons and 52 neutrons. Strontium-90 decays to form an isotope of yttrium (Y) by emitting beta (β) particles.
time / h | recorded count rate / counts per min
0 | 56
50 | 38
100 | 29
150 | 23
200 | 20
250 | 18
300 | 17
350 | 17
[figure] graph, x: time / h (0 to 320), y: count rate due to yttrium / counts per min (0 to 48), crosses at (0, 40); (30, 28.3); (60, 20); (90, 14.1); (120, 10); (180, 5
(a)(i) [2] Suggest how the nucleus of a stable isotope of strontium differs from a nucleus of strontium-90. Explain your answer.
(a)(ii) [2] Complete the nuclide equation for the decay of strontium-90 to yttrium.
^{90}_{38}Sr → ^{[ ]}_{[ ]}Y + ^{[ ]}_{[ ]}β
(a)(iii) [2] Explain why scientists limit the amount of time they are exposed to radioactive strontium.
(b) [0] Yttrium is also unstable. A scientist places a sample of yttrium near a radiation detector. Table 1 shows the count rate recorded by the detector as the sample decays. Fig. 1 shows a graph of the count rate due to yttrium against time.
(b)(i) [3] Use Fig. 1 to determine the half-life of yttrium. Show your working.
(b)(ii) [1] Explain the difference between the count rate in Table 1 and the count rate due to yttrium plotted on the graph in Fig. 1.
-- mark scheme --
(a)(i) [2] C1: any one from: (stable isotope) has fewer neutrons; radioactive isotopes (usually) have more neutrons; radioactive isotopes are too heavy | A1: (stable isotope) has fewer neutrons AND radioactive isotopes (usually) have an excess of neutrons OR (stable isotope) has fewer neutrons AND radioactive isotopes are too heavy
(a)(ii) [2] B1: ^{90}_{39}Y (nucleon number 90, proton number 39) | B1: ^{0}_{-1}β
(a)(iii) [2] C1: any one from: radiation is / beta particles are harmful; beta particles ionise; it ionises AND is harmful | A1: ionising radiation is harmful (to humans) OR beta particles are ionising and harmful (to humans)
(b) [0] 
(b)(i) [3] C1: evidence of count rate halved e.g. 40 ÷ 2 = 20 | C1: evidence on graph or in working that Fig. 1 is used to find the time for the count rate to halve | A1: 57 <= half-life <= 63 (h) (mark based on candidate's choice of halving)
(b)(ii) [1] B1: any one from: table includes background radiation owtte; graph does not have background count rate owtte; graph has corrected count rate
```
changed: yttrium count rate at 0 h 48 -> 40 counts/min; half-life about 74 h -> 60 h; background count rate 20 -> 16 counts/min; Table 1 reduced to 8 rows, recorded count rates recalculated; Fig. 1 graph points recalculated; half-life acceptance range 72-76 h -> 57-63 h
**Variant 4: FAILED: most of the original's numbers are still there (-90, 20, 38, 50, 52): change the inputs** (solver: n/a)
**Rewritten**
```
Strontium-90 (^{90}_{38}Sr) is a radioactive isotope that contains 38 protons and 52 neutrons. Strontium-90 decays to form an isotope of yttrium (Y) by emitting beta (β) particles.
time / h | recorded count rate / counts per min
0 | 48
50 | 37
100 | 29
150 | 23
200 | 20
250 | 17
300 | 16
350 | 14
[figure] graph, x: time / h (0 to 320), y: count rate due to yttrium / counts per min (0 to 40), crosses at (0, 36); (45, 25.5); (90, 18); (135, 12.7); (180, 9); (225, 6
(a)(i) [2] Suggest how the nucleus of a stable isotope of strontium differs from a nucleus of strontium-90. Explain your answer.
(a)(ii) [2] Complete the nuclide equation for the decay of strontium-90 to yttrium.
^{90}_{38}Sr → ^{[ ]}_{[ ]}Y + ^{[ ]}_{[ ]}β
(a)(iii) [2] Explain why scientists limit the amount of time they are exposed to radioactive strontium.
(b) [0] Yttrium is also unstable. A scientist places a sample of yttrium near a radiation detector. Table 1 shows the count rate recorded by the detector as the sample decays. Fig. 1 shows a graph of the count rate due to yttrium against time.
(b)(i) [3] Use Fig. 1 to determine the half-life of yttrium. Show your working.
(b)(ii) [1] Explain the difference between the count rate in Table 1 and the count rate due to yttrium plotted on the graph in Fig. 1.
-- mark scheme --
(a)(i) [2] C1: any one from: (stable isotope) has fewer neutrons; radioactive isotopes (usually) have more neutrons; radioactive isotopes are too heavy | A1: (stable isotope) has fewer neutrons AND radioactive isotopes (usually) have an excess of neutrons OR (stable isotope) has fewer neutrons AND radioactive isotopes are too heavy
(a)(ii) [2] B1: ^{90}_{39}Y (nucleon number 90, proton number 39) | B1: ^{0}_{-1}β
(a)(iii) [2] C1: any one from: radiation is / beta particles are harmful; beta particles ionise; it ionises AND is harmful | A1: ionising radiation is harmful (to humans) OR beta particles are ionising and harmful (to humans)
(b) [0] 
(b)(i) [3] C1: evidence of count rate halved e.g. 36 ÷ 2 = 18 | C1: evidence on graph or in working that Fig. 1 is used to find the time for the count rate to halve | A1: 86 <= half-life <= 94 (h) (mark based on candidate's choice of halving)
(b)(ii) [1] B1: any one from: table includes background radiation owtte; graph does not have background count rate owtte; graph has corrected count rate
```
changed: yttrium count rate at 0 h 48 -> 36 counts/min; half-life about 74 h -> 90 h; background count rate 20 -> 12 counts/min; Table 1 reduced to 8 rows, recorded count rates recalculated; Fig. 1 graph points recalculated, y-axis maximum 48 -> 40; half-life acceptance range 72-76 h -> 86-94 h
**Variant 5: FAILED: part (b)(i): the working gives 50, which no mark point shows: check the science and the arithmetic** (solver: n/a)
**Rewritten**
```
Strontium-90 (^{90}_{38}Sr) is a radioactive isotope that contains 38 protons and 52 neutrons. Strontium-90 decays to form an isotope of yttrium (Y) by emitting beta (β) particles.
time / h | recorded count rate / counts per min
0 | 54
25 | 41
50 | 32
75 | 26
100 | 21
150 | 16
200 | 13
250 | 11
[figure] graph, x: time / h (0 to 300), y: count rate due to yttrium / counts per min (0 to 48), crosses at (0, 44); (25, 31.1); (50, 22); (75, 15.6); (100, 11); (150, 5
(a)(i) [2] Suggest how the nucleus of a stable isotope of strontium differs from a nucleus of strontium-90. Explain your answer.
(a)(ii) [2] Complete the nuclide equation for the decay of strontium-90 to yttrium.
^{90}_{38}Sr → ^{[ ]}_{[ ]}Y + ^{[ ]}_{[ ]}β
(a)(iii) [2] Explain why scientists limit the amount of time they are exposed to radioactive strontium.
(b) [0] Yttrium is also unstable. A scientist places a sample of yttrium near a radiation detector. Table 1 shows the count rate recorded by the detector as the sample decays. Fig. 1 shows a graph of the count rate due to yttrium against time.
(b)(i) [3] Use Fig. 1 to determine the half-life of yttrium. Show your working.
(b)(ii) [1] Explain the difference between the count rate in Table 1 and the count rate due to yttrium plotted on the graph in Fig. 1.
-- mark scheme --
(a)(i) [2] C1: any one from: (stable isotope) has fewer neutrons; radioactive isotopes (usually) have more neutrons; radioactive isotopes are too heavy | A1: (stable isotope) has fewer neutrons AND radioactive isotopes (usually) have an excess of neutrons OR (stable isotope) has fewer neutrons AND radioactive isotopes are too heavy
(a)(ii) [2] B1: ^{90}_{39}Y (nucleon number 90, proton number 39) | B1: ^{0}_{-1}β
(a)(iii) [2] C1: any one from: radiation is / beta particles are harmful; beta particles ionise; it ionises AND is harmful | A1: ionising radiation is harmful (to humans) OR beta particles are ionising and harmful (to humans)
(b) [0] 
(b)(i) [3] C1: evidence of count rate halved e.g. 44 ÷ 2 = 22 | C1: evidence on graph or in working that Fig. 1 is used to find the time for the count rate to halve | A1: 47 <= half-life <= 53 (h) (mark based on candidate's choice of halving)
(b)(ii) [1] B1: any one from: table includes background radiation owtte; graph does not have background count rate owtte; graph has corrected count rate
```
changed: yttrium count rate at 0 h 48 -> 44 counts/min; half-life about 74 h -> 50 h; background count rate 20 -> 10 counts/min; time values in Table 1 changed (0 to 250 h in uneven steps), 8 rows, recorded count rates recalculated; Fig. 1 graph points recalculated, x-axis maximum 320 -> 300; half-life acceptance range 72-76 h -> 47-53 h

### context p4-11 (applicable: True, control right: True, 6 calls, $0.086)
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
**Variant 1: OK** (solver: agree, blind score 7/7, Cyclist on a test track)
**Rewritten**
```
A cyclist is filmed on a straight test track. Four motions of the cyclist are shown by the graphs in Fig. 1, Fig. 2, Fig. 3 and Fig. 4.
[figure] graph, x: time / s (0 to 6), y: speed / m/s (0 to 14), crosses at (0, 12); (1, 10); (2, 8); (3, 6); (4, 4); (5, 2); (6, 0), line: straight
[figure] graph, x: time / s (0 to 6), y: speed / m/s (0 to 10), crosses at (0, 0); (1, 0.25); (2, 1); (3, 2.25); (4, 4); (5, 6.25); (6, 9), line: curve
[figure] graph, x: time / s (0 to 6), y: distance / m (0 to 40), crosses at (0, 0); (1, 11); (2, 20); (3, 27); (4, 32); (5, 35); (6, 36), line: curve
[figure] graph, x: time / s (0 to 6), y: distance / m (0 to 35), crosses at (0, 0); (1, 5); (2, 10); (3, 15); (4, 20); (5, 25); (6, 30), line: straight
(a) [1] State what is meant by acceleration.
(b) [0] Fig. 1 and Fig. 2 are speed–time graphs for the cyclist. Fig. 3 and Fig. 4 are distance–time graphs for the cyclist.
(b)(i) [2] Describe the motion of the cyclist shown in Fig. 1.
(b)(ii) [2] Describe the motion of the cyclist shown in Fig. 2.
(b)(iii) [1] Describe the motion of the cyclist shown in Fig. 3.
(b)(iv) [1] Describe the motion of the cyclist shown in Fig. 4.
-- mark scheme --
(a) [1] B1: rate of change of velocity OR change in speed per unit time / s
(b) [0] 
(b)(i) [2] B1: speed decreases / slows down (to zero) | B1: at a constant rate OR constant deceleration
(b)(ii) [2] B1: speed increases / accelerates (from rest) | B1: at an increasing rate OR increasing acceleration
(b)(iii) [1] B1: decreasing speed / velocity OR deceleration
(b)(iv) [1] B1: constant speed
```
changed: setting: unspecified object -> cyclist on a test track; part texts reworded; graph labels given units and numbers (speed in m/s, time in s, distance in m); graphs A to D renamed Fig. 1 to Fig. 4
notes: check: skills or steps differ from the original (Part (a) command word changed from 'Define' to 'State what is meant by', which is equivalent in demand. Graph data points are given, so the...)
**Variant 2: OK** (solver: agree, blind score 7/7, Toy boat in a water channel)
**Rewritten**
```
A remote-controlled toy boat is tested on a long straight water channel. Four motions of the boat are shown by the graphs in Fig. 1, Fig. 2, Fig. 3 and Fig. 4.
[figure] graph, x: time / s (0 to 5), y: speed / cm/s (0 to 12), crosses at (0, 10); (1, 8); (2, 6); (3, 4); (4, 2); (5, 0), line: straight
[figure] graph, x: time / s (0 to 5), y: speed / cm/s (0 to 12), crosses at (0, 0); (1, 0.4); (2, 1.6); (3, 3.6); (4, 6.4); (5, 10), line: curve
[figure] graph, x: time / s (0 to 5), y: distance / cm (0 to 30), crosses at (0, 0); (1, 9); (2, 16); (3, 21); (4, 24); (5, 25), line: curve
[figure] graph, x: time / s (0 to 5), y: distance / cm (0 to 25), crosses at (0, 0); (1, 4); (2, 8); (3, 12); (4, 16); (5, 20), line: straight
(a) [1] Define acceleration.
(b) [0] Fig. 1 and Fig. 2 are speed–time graphs for the toy boat. Fig. 3 and Fig. 4 are distance–time graphs for the toy boat.
(b)(i) [2] Describe how the boat moves in Fig. 1.
(b)(ii) [2] Describe how the boat moves in Fig. 2.
(b)(iii) [1] Describe how the boat moves in Fig. 3.
(b)(iv) [1] Describe how the boat moves in Fig. 4.
-- mark scheme --
(a) [1] B1: rate of change of velocity OR change in speed per unit time / s
(b) [0] 
(b)(i) [2] B1: speed decreases / slows down (to zero) | B1: at a constant rate OR constant deceleration
(b)(ii) [2] B1: speed increases / accelerates (from rest) | B1: at an increasing rate OR increasing acceleration
(b)(iii) [1] B1: decreasing speed / velocity OR deceleration
(b)(iv) [1] B1: constant speed
```
changed: setting: unspecified object -> remote-controlled toy boat in a water channel; part texts reworded; speed values 12 m/s -> 10 cm/s, time range 6 s -> 5 s, distance in cm; graphs A to D renamed Fig. 1 to Fig. 4

### context p4-42 (applicable: True, control right: True, 16 calls, $0.190)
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
**Variant 1: OK** (solver: uncertain, blind score 10/10, Parachuted supply crate dropped from an aircraft)
**Rewritten**
```
An emergency supply crate of mass 76 kg is released from a cargo aircraft and falls vertically in still air. At time t = 0, the crate's parachute opens.

Fig. 1 is the speed-time graph for the crate from t = 0.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 70), crosses at (0, 60); (0.2, 52); (0.5, 40); (1, 26); (2, 12); (3, 8.5); (4, 8); (5, 8); (6, 8), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the crate immediately after the parachute opens.
(a)(ii) [3] the force due to air resistance acting on the crate immediately after the parachute opens. The gravitational field strength is 10 N/kg.
(b) [3] Explain, in terms of the forces acting on the crate, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the crate to zero.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: a = (v - u) / t in any form, or gradient of the line at t = 0, or (60 - 52) / 0.2 or equivalent values from the graph | A1: any value from 35 to 43 m/s^{2}
(a)(ii) [3] C1: F = ma in any form, or 76 x candidate's (a)(i), or 760 (weight) seen | C1: 76 x candidate's (a)(i) evaluated, or 76 x (candidate's (a)(i) + 10), or 76 x candidate's (a)(i) + 760 | A1: 3800 N (ecf from (a)(i))
(b) [3] B1: the crate decelerates because the upward force (air resistance) is greater than the weight / there is an upward resultant force | B1: air resistance decreases as the speed decreases, so the deceleration / resultant force decreases | B1: finally the weight equals the air resistance / forces are balanced, so the crate falls at constant (terminal) speed
(c) [2] B1: at zero speed there would be no air resistance | B1: the weight (downward force) still acts, so there would be a downward resultant force / the crate would accelerate again OR the forces balance at a speed greater than zero so the speed cannot decrease any further
```
changed: skydiver -> supply crate released from cargo aircraft; 'his' wording removed, 'speed' graph same values; gravitational field strength 10 N/kg stated; graph data re-specified as exact points with initial gradient 40 m/s^2; mass 76 kg kept; answers 40 m/s^2 and 3800 N
notes: check: Mass, graph data and structure are unchanged. The gravitational field strength is now stated, which helps slightly, but the original mark scheme already used 10 N/kg.
**Variant 2: FAILED: the mark scheme is still wrong after one repair: (a)(i): the working (60 - 52)/0.2 = 40 m/s^2 is fine and in range. (a)(ii): 4500 N is wrong. With the scheme's own method, 90 x (40 + 10) = 4500 N, which is...** (solver: uncertain, blind score 10/10, Parachuted instrument pod released from a high-altitude balloon)
**Rewritten**
```
A balloon-launched instrument pod of mass 90 kg falls vertically in still air after being released from a high-altitude balloon. At time t = 0, the pod's parachute opens.

Fig. 1 is the speed-time graph for the pod from t = 0.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 70), crosses at (0, 60); (0.2, 52); (0.5, 40); (1, 26); (2, 12); (3, 8.5); (4, 8); (5, 8); (6, 8), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the pod immediately after the parachute opens.
(a)(ii) [3] the force due to air resistance acting on the pod immediately after the parachute opens. The gravitational field strength is 10 N/kg.
(b) [3] Describe and explain, in terms of the forces acting on the pod, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why the parachute cannot slow the pod to a speed of zero while it is still falling through the air.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: a = (v - u) / t in any form, or gradient of the line at t = 0, or (60 - 52) / 0.2 or equivalent values from the graph | A1: any value from 35 to 43 m/s^{2}
(a)(ii) [3] C1: F = ma in any form, or 90 x candidate's (a)(i), or 900 (weight) seen | C1: 90 x candidate's (a)(i) evaluated, or 90 x (candidate's (a)(i) + 10), or 90 x candidate's (a)(i) + 900 | A1: 4500 N (ecf from (a)(i))
(b) [3] Describe: the pod decelerates rapidly at first (speed falls steeply from 60 m/s), because the upward air resistance is greater than the weight, giving an upward resultant force | Explain: the deceleration decreases (graph gets less steep) because air resistance decreases as the speed decreases, so the resultant force decreases | Describe and explain: after about 4 s the speed is constant at 8 m/s (terminal speed) because the air resistance equals the weight, so the forces are balanced and the resultant force is zero
(c) [2] B1: at zero speed there would be no air resistance | B1: the weight (downward force) still acts, so there would be a downward resultant force / the pod would accelerate again OR the forces balance at a speed greater than zero so the speed cannot decrease any further
```
changed: skydiver -> instrument pod released from balloon; mass 76 kg -> 90 kg; force answer 3800 N -> 4500 N; gravitational field strength 10 N/kg stated; graph data re-specified as exact points with initial gradient 40 m/s^2
notes: check: skills or steps differ from the original (The command word in (b) changes from 'Explain' to 'Describe and explain', so the motion must now be described as well as explained. The...); check: the mark scheme was corrected after review ((a)(ii): the scheme's 4500 N is wrong. With a = 40 m/s^2, F - W = ma gives F = 90 × (40 + 10) = 4500 N, which is...)
**Variant 3: OK** (solver: agree, blind score 10/10, Supply crate dropped by parachute from a helicopter)
**Rewritten**
```
A supply crate of mass 76 kg is dropped from a helicopter and falls vertically through still air. At time t = 0, the crate's parachute opens. Fig. 1 is the speed-time graph for the crate from t = 0.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 70), crosses at (0, 60); (0.2, 52); (0.5, 40); (1, 26); (2, 12); (3, 8); (4, 8); (5, 8); (6, 8), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the crate immediately after the parachute opens.
(a)(ii) [3] the force due to air resistance acting on the crate immediately after the parachute opens. Take the gravitational field strength to be 10 N/kg.
(b) [3] Explain, in terms of the forces acting on the crate, its motion between t = 0 and t = 6.0 s.
(c) [2] Explain why opening the parachute cannot reduce the speed of the crate to zero.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (a =) (v - u) / t in any form, or gradient of the line, or (60 - 52) / 0.20, or equivalent values from the graph | A1: any value from 35 to 43 (m/s^{2}); 40 m/s^{2} expected
(a)(ii) [3] C1: (F =) ma in any form, or 76 x candidate's (a)(i), or weight 760 N seen | C1: 76 x (candidate's (a)(i) + 10), or 76 x candidate's (a)(i) + 760 (ecf from (a)(i)) | A1: 3800 N (ecf from (a)(i); 40 gives 3800)
(b) [3] B1: (deceleration because) upward force (air resistance) greater than weight, or there is an upward resultant force | B1: air resistance decreases (as speed decreases / with time), or deceleration decreases, or resultant force decreases | B1: (finally) weight equals air resistance, or forces balance, or terminal / constant speed reached
(c) [2] B1: at zero speed there is no air resistance | B1: weight / downward force is still acting, so there would be a resultant downward force (so it would accelerate again) OR forces balance at a speed greater than zero, so speed cannot decrease further
```
changed: skydiver 76 kg -> supply crate 76 kg; skydiver / parachute opening -> crate / helicopter drop; text of all parts reworded; g = 10 N/kg stated in (a)(ii); graph points redrawn so that the speed at 0.2 s is 52 m/s, giving a = 40 m/s^{2} and F = 3800 N
notes: check: Variant 1 adds g = 10 N/kg to the (a)(ii) question, which the original left implicit. The graph points and numbers are otherwise unchanged.
**Variant 4: FAILED: the mark scheme is still wrong after one repair: Gradient: (50-44)/0.2 = 30 m/s², so the (a)(i) working is fine. Accepted range 26 to 34 is consistent with this. (a)(ii): 120 × (30+10) = 4800 N, correct. The...** (solver: concern, blind score 10/10, Research package released from a high-altitude balloon)
**Rewritten**
```
A research package of mass 120 kg is released from a high-altitude balloon and falls vertically through still air. At time t = 0, the package's parachute opens. Fig. 1 is the speed-time graph for the package from t = 0.
[figure] graph, x: t / s (0 to 6), y: speed / m/s (0 to 60), crosses at (0, 50); (0.2, 44); (0.5, 36); (1, 24); (2, 12); (3, 7); (4, 6); (5, 6); (6, 6), line: curve
(a) [0] Using Fig. 1, determine:
(a)(i) [2] the deceleration of the package immediately after the parachute opens.
(a)(ii) [3] the force due to air resistance acting on the package immediately after the parachute opens. Take the gravitational field strength to be 10 N/kg.
(b) [3] Describe and explain, in terms of the forces acting on the package, how its motion changes between t = 0 and t = 6.0 s.
(c) [2] Explain why the parachute cannot bring the package to rest while it is still falling through the air.
-- mark scheme --
(a) [0] 
(a)(i) [2] C1: (a =) (v - u) / t in any form, or gradient of the line, or (50 - 44) / 0.20, or equivalent values from the graph | A1: any value from 26 to 34 (m/s^{2}); 30 m/s^{2} expected
(a)(ii) [3] C1: (F =) ma in any form, or 120 x candidate's (a)(i), or weight 1200 N seen | C1: 120 x (candidate's (a)(i) + 10), or 120 x candidate's (a)(i) + 1200 (ecf from (a)(i)) | A1: 4800 N (ecf from (a)(i); 30 gives 4800)
(b) [3] B1: (deceleration because) upward force (air resistance) greater than weight, or there is an upward resultant force | B1: air resistance decreases (as speed decreases / with time), or deceleration decreases, or resultant force decreases | B1: (finally) weight equals air resistance, or forces balance, or terminal / constant speed reached
(c) [2] B1: at zero speed there is no air resistance | B1: weight / downward force is still acting, so there would be a resultant downward force (so it would accelerate again) OR forces balance at a speed greater than zero, so speed cannot decrease further
```
changed: skydiver 76 kg -> package 120 kg; skydiver / parachute opening -> package / balloon release; initial speed 60 m/s -> 50 m/s, final constant speed 8 m/s -> 6 m/s; graph redrawn: speed at 0.2 s is 44 m/s, giving a = 30 m/s^{2}; force due to air resistance 3800 N -> 4800 N; accepted range 35-43 -> 26-34 m/s^{2}; text of all parts reworded; g = 10 N/kg stated in (a)(ii)
notes: check: the solver raised a concern: The graph shows the speed falling from 50 m/s to 6 m/s, so a 120 kg package has a terminal speed of 6 m/s with the parachute open. The deceleration at t = 0 must be estimated from a tangent and is...; check: Part (b) now says 'Describe and explain', which is a small change in command word. Part (c) is reworded to 'bring to rest while still falling'. The graph is different, but the steps are the same.; check: the mark scheme was corrected after review ((a)(i): the graph points (0, 50) and (0.2, 44) give a = 6/0.2 = 30 m/s^2, so the 26 to 34 range and the 30 expected...)

### context p4-415 (applicable: True, control right: True, 8 calls, $0.121)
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
**Variant 1: FAILED: Fig. 1: the circuit's supply must be cell, battery, dc or ac** (solver: n/a, Greenhouse controller indicator LED and plant propagator)
**Rewritten**
```
[figure] circuit: supply none, in series lamp L, heater H
(a) [4] A light-emitting diode (LED) is used as a power indicator on a greenhouse controller. It gives out light when there is a current in it. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] When the LED is lit, the p.d. across it is 3.1 V and the current in it is 0.030 A.

Calculate the resistance of the LED when it is lit.
(c) [0] Fig. 1 shows a power supply of e.m.f. 10.5 V connected in series with a lamp and a heater inside a small plant propagator. The p.d. across the lamp is 2.1 V and the current in the lamp is 1.5 A.

Calculate:
(c)(i) [2] the resistance of the heater
(c)(ii) [2] the power of the heater.
-- mark scheme --
(a) [4] B1 two circuit symbols correct | B1 three circuit symbols correct | B1 symbol for cell, battery or power supply AND two other circuit symbols in series | B1 LED correct way round (current direction from the positive terminal of the battery into the LED anode)
(b) [2] C1 R = V / I in any form OR (R =) V / I | A1 (R = 3.1 / 0.030 =) 100 Ω
(c) [0] 
(c)(i) [2] C1 uses 10.5 = 2.1 + V across heater (V = 8.4 V) OR uses the same current of 1.5 A in the heater | A1 (R = 8.4 / 1.5 =) 5.6 Ω
(c)(ii) [2] C1 P = VI in any form OR (P =) VI | A1 (P = 8.4 × 1.5 =) 12.6 W
```
changed: LED context: greenhouse controller indicator; Fig. 1 context: plant propagator with lamp and heater; Numbers unchanged: 3.1 V, 0.030 A, 10.5 V, 2.1 V, 1.5 A
**Variant 2: FAILED: Fig. 1: the circuit's supply must be cell, battery, dc or ac** (solver: n/a, Bicycle rear LED light and reptile tank lamp and heater)
**Rewritten**
```
[figure] circuit: supply none, in series lamp L, heater H
(a) [4] A light-emitting diode (LED) is fitted to a bicycle as a rear warning light. It emits light when there is a current in it. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] When the LED is lit, the p.d. across it is 2.4 V and the current in it is 0.020 A.

Calculate the resistance of the LED when it is lit.
(c) [0] Fig. 1 shows a power supply of e.m.f. 12.0 V connected in series with a lamp and a heater in a reptile tank. The p.d. across the lamp is 3.0 V and the current in the lamp is 2.0 A.

Calculate:
(c)(i) [2] the resistance of the heater
(c)(ii) [2] the power of the heater.
-- mark scheme --
(a) [4] B1 two circuit symbols correct | B1 three circuit symbols correct | B1 symbol for cell, battery or power supply AND two other circuit symbols in series | B1 LED correct way round (current direction from the positive terminal of the battery into the LED anode)
(b) [2] C1 R = V / I in any form OR (R =) V / I | A1 (R = 2.4 / 0.020 =) 120 Ω
(c) [0] 
(c)(i) [2] C1 uses 12.0 = 3.0 + V across heater (V = 9.0 V) OR uses the same current of 2.0 A in the heater | A1 (R = 9.0 / 2.0 =) 4.5 Ω
(c)(ii) [2] C1 P = VI in any form OR (P =) VI | A1 (P = 9.0 × 2.0 =) 18 W
```
changed: LED context: bicycle rear warning light; Fig. 1 context: reptile tank with lamp and heater; LED p.d. 3.1 V -> 2.4 V; LED current 0.030 A -> 0.020 A; LED resistance 100 Ω -> 120 Ω; e.m.f. 10.5 V -> 12.0 V; lamp p.d. 2.1 V -> 3.0 V; lamp current 1.5 A -> 2.0 A; heater resistance 5.6 Ω -> 4.5 Ω; heater power 12.6 W -> 18 W
**Variant 3: OK** (solver: agree, blind score 10/10, Seed propagator in a greenhouse)
**Rewritten**
```
[figure] circuit: supply dc, in series lamp L, heater H
(a) [4] A light-emitting diode (LED) is used as a 'power on' indicator on a seed propagator. An LED emits light when there is a current in it. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] When the LED is lit, the p.d. across it is 3.0 V and the current in it is 0.030 A. Calculate the resistance of the LED when it is lit.
(c) [0] Fig. 1 shows a power supply of e.m.f. 10.5 V connected in series with a lamp L and an electric heater H in a greenhouse. The p.d. across the lamp is 2.1 V and the current in the lamp is 1.5 A.
(c)(i) [2] Calculate the resistance of the heater.
(c)(ii) [2] Calculate the power of the heater.
-- mark scheme --
(a) [4] B1 symbol for battery (or cell / power supply) correct | B1 symbol for fixed resistor correct | B1 symbol for LED correct and all three components in one series loop | B1 LED correct way round (current direction from positive terminal through the LED arrow direction)
(b) [2] C1 R = V / I in any form OR (R =) V / I | A1 (R = 3.0 / 0.030 =) 100 Ω
(c) [0] 
(c)(i) [2] C1 uses 10.5 = 2.1 + V across heater (V = 8.4 V) with same current 1.5 A | A1 (R = 8.4 / 1.5 =) 5.6 Ω
(c)(ii) [2] C1 P = VI in any form OR (P =) VI | A1 (P = 8.4 × 1.5 =) 12.6 W
```
changed: setting: general to greenhouse seed propagator; LED p.d. 3.1 V -> 3.0 V (so R = 100 Ω exactly; original mark scheme value 100 Ω did not match 3.1 / 0.030); lamp and heater now in a greenhouse; figure supply drawn as dc
**Variant 4: OK** (solver: concern, blind score 10/10, Aquarium heater and lamp)
**Rewritten**
```
[figure] circuit: supply dc, in series lamp L, heater H
(a) [4] A fish-tank controller uses a light-emitting diode (LED) to show that the tank heater is switched on. An LED emits light when there is a current in it. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] The p.d. across the LED when lit is 2.4 V and the current in the LED is 0.020 A. Calculate the resistance of the LED when lit.
(c) [0] Fig. 1 shows an aquarium power supply of e.m.f. 12.0 V connected in series with a lamp L and a water heater H. The p.d. across the lamp is 2.4 V and the current in the lamp is 1.5 A.
(c)(i) [2] Calculate the resistance of the heater.
(c)(ii) [2] Calculate the power of the heater.
-- mark scheme --
(a) [4] B1 symbol for battery (or cell / power supply) correct | B1 symbol for fixed resistor correct | B1 symbol for LED correct and all three components in one series loop | B1 LED correct way round (current direction from positive terminal through the LED arrow direction)
(b) [2] C1 R = V / I in any form OR (R =) V / I | A1 (R = 2.4 / 0.020 =) 120 Ω
(c) [0] 
(c)(i) [2] C1 uses 12.0 = 2.4 + V across heater (V = 9.6 V) with same current 1.5 A | A1 (R = 9.6 / 1.5 =) 6.4 Ω
(c)(ii) [2] C1 P = VI in any form OR (P =) VI | A1 (P = 9.6 × 1.5 =) 14.4 W
```
changed: setting: aquarium / fish tank; LED p.d. 3.1 V -> 2.4 V, current 0.030 A -> 0.020 A, R = 120 Ω; e.m.f. 10.5 V -> 12.0 V; lamp p.d. 2.1 V -> 2.4 V; heater R = 6.4 Ω, P = 14.4 W
notes: check: the solver raised a concern: Fig. 1 is only described in words, not shown, and the lamp p.d. (2.4 V, 1.5 A) is taken as given; otherwise the question is consistent.
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree, blind score 10/10, Model egg incubator)
**Rewritten**
```
[figure] circuit: supply dc, in series lamp L, heater H
(a) [4] A model incubator for hatching eggs has a light-emitting diode (LED) that shows when the circuit is working. An LED emits light when there is a current in it. Draw a circuit diagram showing an LED, connected so that it is lit, in series with a battery and a fixed resistor. Use standard electrical symbols.
(b) [2] The p.d. across the LED when lit is 3.3 V and the current in the LED is 0.030 A. Calculate the resistance of the LED when lit.
(c) [0] Fig. 1 shows a power supply of e.m.f. 9.0 V connected in series with a lamp L and a heating element H inside the incubator. The p.d. across the lamp is 1.8 V and the current in the lamp is 0.50 A.
(c)(i) [2] Calculate the resistance of the heating element.
(c)(ii) [2] Calculate the power of the heating element.
-- mark scheme --
(a) [4] B1 symbol for battery (or cell / power supply) correct | B1 symbol for fixed resistor correct | B1 symbol for LED correct and all three components in one series loop | B1 LED correct way round (current direction from positive terminal through the LED arrow direction)
(b) [2] C1 R = V / I in any form OR (R =) V / I | A1 (R = 3.3 / 0.030 =) 110 Ω
(c) [0] 
(c)(i) [2] C1 uses 9.0 = 1.8 + V across heating element (V = 7.2 V) with same current 0.50 A | A1 (R = 7.2 / 0.50 =) 14.4 Ω (accept 14 Ω)
(c)(ii) [2] C1 P = VI in any form OR (P =) VI | A1 (P = 7.2 × 0.50 =) 3.6 W
```
changed: setting: model egg incubator; LED p.d. 3.1 V -> 3.3 V, R = 110 Ω; e.m.f. 10.5 V -> 9.0 V; lamp p.d. 2.1 V -> 1.8 V, current 1.5 A -> 0.50 A; heater R = 14.4 Ω, P = 3.6 W
notes: check: Part (c)(i) gives 14.4 Ω, which is not a clean value, and the scheme also accepts 14 Ω; this is slightly harder to calculate than the original's 5.6 Ω.
