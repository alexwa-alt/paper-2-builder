# Structured questions: rewriting pilot (physics-p6, 32 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$6.87** (1,489,106 tokens in, 481,147 out, 304 calls) in 15.4 minutes.

## numbers

- Tried 32; the AI judged 26 applicable (not applicable: {'The block outline is a kept picture that code prints unchanged, so the lengths x = 7.0 cm ': 1, 'The question depends on the student measuring distances and heights directly from scale di': 1, 'Parts (a), (b)(i) and (b)(ii) depend on measuring h_o and h_I from the printed pictures, w': 1, 'The heights h_o and h_I and the screen distance in Fig. 2.4 are measured from the unchange': 1, 'Part (b)(iii) requires the student to draw an arrow on a picture of a water meniscus (Fig.': 1, 'The object and image pictures are kept unchanged, so the measured heights and W = h_O / h_': 1}).
- Variants written: 60; passed every check: **50**; blind solver agreed: 15; uncertain (it lost marks on the original): 18; questions where it did: 11.
- Questions with at least one good variant: 25 of 26. Variants corrected by a repair call after failing a check: 19.
- 293 calls (about US$0.215 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x every calculated answer is the same as the original's: the values did not change
  - 3 x part (c)(i) asks the student to complete Table 1, but the table has no empty cells
  - 3 x write the Table 1 heading '/' as 'quantity / unit' (numbers only in the cells)
  - 2 x the question has 5 distinct numbers but the original (with its picture) had 8: state every value the picture showed (the

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| B | numbers | 5 | 5 | 10 | 10 | 100% |
| K | numbers | 5 | 5 | 13 | 10 | 77% |
| M | numbers | 12 | 11 | 29 | 22 | 76% |
| W | numbers | 4 | 4 | 8 | 8 | 100% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 5 | 1 | every calculated answer is the same as the original's: the values did not change |
| 3 | 1 | part (P) asks the student to complete Table N but the table has no empty cells |
| 3 | 1 | write the Table N heading '_' as '_' (numbers only in the cells) |
| 2 | 1 | the question has N distinct numbers but the original (with its picture) had N : state every value the picture  |

## Questions that never got a good variant (1): numbers p6-55

## Judged not applicable by the AI

- 1 x The block outline is a kept picture that code prints unchanged, so the lengths x = N cm and y = N cm read from
- 1 x The question depends on the student measuring distances and heights directly from scale diagrams (u, v, h_O an
- 1 x Parts (P), (P) and (P) depend on measuring h_o and h_I from the printed pictures, which cannot change, so thos
- 1 x The heights h_o and h_I and the screen distance in Fig. N .N are measured from the unchanged pictures, so the 
- 1 x Part (P) requires the student to draw an arrow on a picture of a water meniscus (Fig. N .N ), which cannot be 
- 1 x The object and image pictures are kept unchanged, so the measured heights and W = h_O / h_I = N in (P) cannot 

## Every question

### numbers p6-1 (applicable: True, control right: True, 14 calls, $0.821)
**Original**
```
A student investigates the period of a pendulum. Fig. 1.1 and Fig. 1.2 show the apparatus she uses.
[figure] Pendulum hanging from a clamp at the top. A vertical string with a bob at the bottom. A double-headed arrow labelled d runs from the bottom of the clamp to the 
[figure] Pendulum hanging from a clamp, with the bob shown in the central position and in dashed positions at both extremes of the swing. Arrows beneath show the bob goi
[figure] Digital stopwatch with display labelled m s 1/100 s, reading 00:28.12.
[figure] Digital balance with the pendulum bob on the pan, labelled bob. The display reads 51.65 g.
(a) [3] Explain briefly, with the help of a diagram, how you would use a metre rule and set square to measure the length d of a pendulum as accurately as possible. Diagram:
(b) [0] The student adjusts the pendulum so that d = 50.0 cm. She displaces the bob slightly and releases it so that it swings. Fig. 1.2 shows one complete oscillation of the pendulum. She measures the time t1 for 20 complete oscillations.
(b)(i) [1] Record the time t1 shown in Fig. 1.3.
(b)(ii) [1] Calculate the period T1 of the pendulum. The period is the time for one complete oscillation.
(c) [1] The student adjusts the pendulum until the distance d is 100.0 cm. She repeats the procedure and records the time t2 for 20 oscillations and the period T2. t2 = 39.80 s. T2 = 1.99 s. She measures the mass mA of the pendulum bob. The reading on the balance is shown in Fig. 1.4. Record mass mA of the pendulum bob to the nearest gram. The student repeats the procedure using a pendulum bob of mass mB. mB = 109 g. She obtains these results: distance d = 50.0 cm, period T3 = 1.39 s, distance d = 100.0 cm, period T4 = 2.02 s.
(d)(i) [1] Using the results T1, T2, T3 and T4, for the period of each of the pendulums, tick (✓) the response that matches your results within the limits of experimental accuracy. [ ] the period T is affected by d only [ ] the period T is affected by both d and m [ ] the period T is affected by m only [ ] the period T is not affected by d or m
(d)(ii) [1] Justify your answer to (d)(i) by reference to the results.
(e) [0] The student now investigates the effect of the size of the oscillations on the period of the pendulum.
(e)(i) [2] Suggest briefly how you would measure the size of an oscillation. You may draw a diagram.
(e)(ii) [1] State one variable that you would keep constant during this part of the investigation.
-- mark scheme --
(a) [3] clear diagram showing use of set square and rule with horizontal line of set square across to vertical rule from approximate centre of bob | rule positioned to enable measurement of d from bottom of clamp | wording to include perpendicular viewing of the rule
(b)(i) [1] t1 = 28.12 (s)
(b)(ii) [1] T1 = 1.406 (s)
(c) [1] mA = 52
(d)(i) [1] first box only ticked (error carried forward possible)
(d)(ii) [1] justified by correct reference to results
(e)(i) [2] rule or protractor used | method explained / diagram drawn
(e)(ii) [1] length
```
**Variant 1: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
A student investigates the period of a pendulum. The pendulum is a bob on a string hanging from a clamp. The length d is the vertical distance from the bottom of the clamp to the bottom (centre) of the bob. One complete oscillation is the bob swinging from one extreme of its swing to the other extreme and back again. The student uses a digital stopwatch that displays minutes, seconds and hundredths of a second (m s 1/100 s). She also uses a digital balance.
(a) [3] Explain briefly, with the help of a diagram, how you would use a metre rule and set square to measure the length d of a pendulum as accurately as possible.
(b) [0] The student adjusts the pendulum so that d = 42.0 cm. She displaces the bob slightly and releases it so that it swings. She measures the time t_{1} for 29 complete oscillations. The stopwatch display after 29 complete oscillations reads 00:37.82.
(b)(i) [1] Record the time t_{1} shown on the stopwatch display (00:37.82).
(b)(ii) [1] Calculate the period T_{1} of the pendulum. The period is the time for one complete oscillation.
(c) [1] The student adjusts the pendulum until the distance d is 82.0 cm. She repeats the procedure and records the time t_{2} for 29 oscillations and the period T_{2}. t_{2} = 52.70 s. T_{2} = 1.82 s. She measures the mass m_{A} of the pendulum bob. The reading on the balance is 61.48 g. Record mass m_{A} of the pendulum bob to the nearest gram. The student repeats the procedure using a pendulum bob of mass m_{B}. m_{B} = 174 g. She obtains these results: distance d = 42.0 cm, period T_{3} = 1.31 s, distance d = 82.0 cm, period T_{4} = 1.81 s.
(d)(i) [1] Using the results T_{1}, T_{2}, T_{3} and T_{4}, for the period of each of the pendulums, tick (✓) the response that matches your results within the limits of experimental accuracy.
[ ] the period T is affected by d only
[ ] the period T is affected by both d and m
[ ] the period T is affected by m only
[ ] the period T is not affected by d or m
(d)(ii) [1] Justify your answer to (d)(i) by reference to the results.
(e) [0] The student now investigates the effect of the size of the oscillations on the period of the pendulum.
(e)(i) [2] Suggest briefly how you would measure the size of an oscillation. You may draw a diagram.
(e)(ii) [1] State one variable that you would keep constant during this part of the investigation.
-- mark scheme --
(a) [3] B1 clear diagram showing use of set square and rule, with the horizontal edge of the set square across to the vertical rule from the approximate centre of the bob | B1 rule positioned to enable measurement of d from the bottom of the clamp | B1 wording to include perpendicular viewing of the rule (eye level with the reading)
(b) [0] 
(b)(i) [1] B1 t_{1} = 37.82 (s)
(b)(ii) [1] A1 T_{1} = 1.304 (s) (accept 1.30)
(c) [1] B1 m_{A} = 61 (g)
(d)(i) [1] B1 first box only ticked (error carried forward possible)
(d)(ii) [1] B1 justified by correct reference to results, e.g. period increases from about 1.3 s to about 1.8 s when d increases, but is (almost) the same for both masses at the same d
(e) [0] 
(e)(i) [2] B1 rule or protractor used | B1 method explained, e.g. measure the horizontal distance the bob is displaced from the central position, or the angle of the string from the vertical, OR diagram drawn
(e)(ii) [1] B1 length (d) (accept mass of bob)
```
changed: d: 50.0 cm -> 42.0 cm; second d: 100.0 cm -> 82.0 cm; number of oscillations: 20 -> 29; t1: 28.12 s -> 37.82 s; T1: 1.406 s -> 1.304 s; t2: 39.80 s -> 52.70 s; T2: 1.99 s -> 1.82 s; balance reading: 51.65 g -> 61.48 g (mA 52 g -> 61 g); mB: 109 g -> 174 g; T3: 1.39 s -> 1.31 s; T4: 2.02 s -> 1.81 s
notes: the original's picture is left out and described in words; check: Number of oscillations changed from 20 to 29, so the division is less convenient. The figures are now given in the text instead of read from the figures, which removes the reading skill. The (e)(ii)...; check: the mark scheme was corrected after review ((b)(ii) T1 = 37.82/29 = 1.304 is correct. (c) m_A = 61.48 g rounds to 61, which is correct. (e)(ii) 'accept mass of...); check: the mark scheme was corrected after review ((b)(ii) T1 = 37.82/29 = 1.304 is correct. (c) m_A = 61 is wrong: 61.48 g rounds to 61, which is correct. (e)(ii)...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value checks out: 37.82/29 = 1.304 s, 52.70/29 = 1.82 s, 61.48 g rounds to 61 g, and T1 ≈ T3 with T2 ≈ T4 supports 'd only'. Mass of...)
![alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-1-q1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-1-q1.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-1-q2.png](alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-1-q2.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-1-ms1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
A student investigates the period of a pendulum. The pendulum is a bob on a string hanging from a clamp. The length d is the vertical distance from the bottom of the clamp to the bottom (centre) of the bob. One complete oscillation is the bob swinging from one extreme of its swing to the other extreme and back again. The student uses a digital stopwatch that displays minutes, seconds and hundredths of a second (m s 1/100 s). She also uses a digital balance.
(a) [3] Explain briefly, with the help of a diagram, how you would use a metre rule and set square to measure the length d of a pendulum as accurately as possible.
(b) [0] The student adjusts the pendulum so that d = 71.0 cm. She displaces the bob slightly and releases it so that it swings. She measures the time t_{1} for 30 complete oscillations. The stopwatch display after 30 complete oscillations reads 00:50.71.
(b)(i) [1] Record the time t_{1} shown on the stopwatch display (00:50.71).
(b)(ii) [1] Calculate the period T_{1} of the pendulum. The period is the time for one complete oscillation.
(c) [1] The student adjusts the pendulum until the distance d is 134.0 cm. She repeats the procedure and records the time t_{2} for 30 oscillations and the period T_{2}. t_{2} = 69.66 s. T_{2} = 2.32 s. She measures the mass m_{A} of the pendulum bob. The reading on the balance is 63.51 g. Record mass m_{A} of the pendulum bob to the nearest gram. The student repeats the procedure using a pendulum bob of mass m_{B}. m_{B} = 152 g. She obtains these results: distance d = 71.0 cm, period T_{3} = 1.70 s, distance d = 134.0 cm, period T_{4} = 2.31 s.
(d)(i) [1] Using the results T_{1}, T_{2}, T_{3} and T_{4}, for the period of each of the pendulums, tick (✓) the response that matches your results within the limits of experimental accuracy.
[ ] the period T is affected by d only
[ ] the period T is affected by both d and m
[ ] the period T is affected by m only
[ ] the period T is not affected by d or m
(d)(ii) [1] Justify your answer to (d)(i) by reference to the results.
(e) [0] The student now investigates the effect of the size of the oscillations on the period of the pendulum.
(e)(i) [2] Suggest briefly how you would measure the size of an oscillation. You may draw a diagram.
(e)(ii) [1] State one variable that you would keep constant during this part of the investigation.
-- mark scheme --
(a) [3] B1 clear diagram showing use of set square and rule, with the horizontal edge of the set square across to the vertical rule from the approximate centre of the bob | B1 rule positioned to enable measurement of d from the bottom of the clamp | B1 wording to include perpendicular viewing of the rule (eye level with the reading)
(b) [0] 
(b)(i) [1] B1 t_{1} = 50.71 (s)
(b)(ii) [1] A1 T_{1} = 1.690 (s) (accept 1.69)
(c) [1] B1 m_{A} = 64 g (63.51 g rounded to the nearest gram; unit g required, ignore 63.5 or 63.51 as unrounded)
(d)(i) [1] B1 first box only ticked (error carried forward possible)
(d)(ii) [1] B1 justified by correct reference to results, e.g. period increases from about 1.7 s to about 2.3 s when d increases, but is (almost) the same for both masses at the same d
(e) [0] 
(e)(i) [2] B1 rule or protractor used | B1 method explained, e.g. measure the horizontal distance the bob is displaced from the central position, or the angle of the string from the vertical, OR diagram drawn
(e)(ii) [1] B1 length (d) (accept mass of bob)
```
changed: d: 50.0 cm -> 71.0 cm; second d: 100.0 cm -> 134.0 cm; number of oscillations: 20 -> 30; t1: 28.12 s -> 50.71 s; T1: 1.406 s -> 1.690 s; t2: 39.80 s -> 69.66 s; T2: 1.99 s -> 2.32 s; balance reading: 51.65 g -> 63.51 g (mA 52 g -> 64 g); mB: 109 g -> 152 g; T3: 1.39 s -> 1.70 s; T4: 2.02 s -> 2.31 s
notes: the original's picture is left out and described in words; check: The number of oscillations is 30 and the values are given in the text rather than read from the figures. The (e)(ii) scheme accepts 'mass of bob', which is odd.; check: the mark scheme was corrected after review ((c) m_A = 63.51 g rounds to 64, which is correct. 50.71/30 = 1.690, which is correct. T2 = 69.66/30 = 2.322, which is...); check: the mark scheme was corrected after review ((c) m_A = 64 is wrong: 63.51 g rounds to 64, which is correct. (b)(ii) T1 = 50.71/30 = 1.690 is correct. Real fault: t2...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The flagged values are correct: 63.51 g rounds to 64 g, and 50.71 s / 30 = 1.690 s, so the reviewer found no actual fault.)
![alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-2-q1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-2-q1.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-2-q2.png](alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-2-q2.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-2-ms1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-1-numbers-2-ms1.png)

### numbers p6-8 (applicable: True, control right: True, 8 calls, $0.744)
**Original**
```
The class is investigating a pendulum.

Figs. 1.1 and 1.2 show the pendulum.
[figure] Pendulum hanging vertically from a clamp at the top. A bob hangs on a string. The length l is marked with a double-headed arrow from the clamp down to the level
[figure] Pendulum hanging from a clamp, with the bob shown in the central position and in two dashed positions either side. Arrows below the bob show one complete oscill
[figure] A digital stopwatch whose display reads 0:28 40.
(a) [1] A student adjusts the pendulum until its length l = 50.0 cm.

State one precaution that you would take to measure the length l as accurately as possible. You may draw a diagram.
(b) [0] The student displaces the pendulum bob slightly and releases it so that it swings. She measures the time t for 20 complete oscillations of the pendulum (see Fig. 1.2).
(b)(i) [1] Record the time t, in s, shown on the stopwatch in Fig. 1.3.
(b)(ii) [1] Calculate the period T of the pendulum. The period is the time for one complete oscillation.
(b)(iii) [1] Explain why measuring the time for 20 oscillations, rather than 1 oscillation, gives a more accurate value for T.
(c) [2] The student adjusts the length of the pendulum until its length l = 100.0 cm. She repeats the procedure and obtains a value for the period T.

T = 2.06 s

Another student suggests that doubling the length l of the pendulum should double the period T.

State whether the results support this suggestion. Justify your answer by reference to the results.

statement
justification
(d) [2] To continue the investigation of the relationship between the length l of the pendulum and the period T, it is necessary to use a range of values of length l.

List additional l values that you would plan to use in the laboratory.
-- mark scheme --
(a) [1] any one from: reference to how to determine the centre of the bob; measure to top of bob then add on half diameter measured with blocks and rule or callipers; measure to top and bottom of bob and average; reference to perpendicular viewing (reducing parallax); rule parallel with/close to string/appropriate use of set-square
(b)(i) [1] t = 28.4(0) NOT 28:4
(b)(ii) [1] T = 1.42 (s) allow ecf from (i)
(b)(iii) [1] reduce effect of errors in starting/stopping stopwatch
(c) [2] statement to match results (expect no) | justification using results, including idea of difference is beyond limits of experimental uncertainty owtte
(d) [2] minimum of three more values | all values ≥ 20 cm and ≤ 300 cm, and three values are at least 10 cm apart
```
**Variant 1: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
The class is investigating a pendulum. The pendulum is a small metal sphere (the bob) of diameter 2.4 cm hanging on a string from a clamp. The length l of the pendulum is measured from the clamp down to the level of the centre of the bob. When the pendulum swings, one complete oscillation is the bob moving from its central position to one side, across to the other side and back to the centre.
(a) [1] A student adjusts the pendulum until its length l = 37.0 cm.

State one precaution that you would take to measure the length l as accurately as possible. You may draw a diagram.
(b) [0] The student displaces the pendulum bob slightly and releases it so that it swings. She measures the time t for 25 complete oscillations of the pendulum. The digital stopwatch display reads 0:30 55 (minutes : seconds and hundredths of a second).
(b)(i) [1] Record the time t, in s, shown on the stopwatch display.
(b)(ii) [1] Calculate the period T of the pendulum. The period is the time for one complete oscillation.
(b)(iii) [1] Explain why measuring the time for 25 oscillations, rather than 1 oscillation, gives a more accurate value for T.
(c) [2] The student adjusts the length of the pendulum until its length l = 74.0 cm. She repeats the procedure and obtains a value for the period T.

T = 1.73 s

Another student suggests that doubling the length l of the pendulum should double the period T.

State whether the results support this suggestion. Justify your answer by reference to the results.

statement ...............................................................

justification ...............................................................
(d) [2] To continue the investigation of the relationship between the length l of the pendulum and the period T, it is necessary to use a range of values of length l.

List additional l values that you would plan to use in the laboratory.
-- mark scheme --
(a) [1] B1 any one from: reference to how to determine the centre of the bob; measure to top of bob then add on half diameter measured with blocks and rule or callipers; measure to top and bottom of bob and average; reference to perpendicular viewing (reducing parallax); rule parallel with/close to string/appropriate use of set-square
(b) [0] 
(b)(i) [1] B1 t = 30.55 (s) NOT 30:55
(b)(ii) [1] A1 T = 1.22 (s) (1.222) allow ecf from (b)(i)
(b)(iii) [1] B1 reduces the effect of errors in starting/stopping the stopwatch (reaction time) OWTTE
(c) [2] B1 statement to match results: does not support / no | B1 justification using results: doubling the period would give about 2.44 s (2 x 1.22) but the measured value is 1.73 s, a difference beyond the limits of experimental uncertainty OWTTE
(d) [2] B1 minimum of three more values of l | B1 all values at least 20 cm and at most 300 cm, and the values are at least 10 cm apart
```
changed: l 50.0 cm -> 37.0 cm; number of oscillations 20 -> 25; stopwatch display 0:28 40 -> 0:30 55 (t 28.40 s -> 30.55 s); second length 100.0 cm -> 74.0 cm (still double the first); second period 2.06 s -> 1.73 s; T answer 1.42 s -> 1.22 s; doubled period in mark scheme 2.44 s; bob described as a sphere of diameter 2.4 cm (extra value stated in words)
notes: check: corrected after the checks found: the question has 6 distinct numbers but the original (with its picture) had 8: state every value the picture showed (the original's were 28, 40), each with its...; the original's picture is left out and described in words; check: Fig. 1.2 and Fig. 1.3 are replaced by text descriptions. The stopwatch reading is given in words, so the student does not need to read a diagram. Part (d) now has l = 37.0 and 74.0 cm, so the lower...
![alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-1-q1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-1-q1.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-1-q2.png](alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-1-q2.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-1-ms1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 7/8)
**Rewritten**
```
The class is investigating a pendulum. The pendulum is a small metal sphere (the bob) of diameter 2.4 cm hanging on a string from a clamp. The length l of the pendulum is measured from the clamp down to the level of the centre of the bob. When the pendulum swings, one complete oscillation is the bob moving from its central position to one side, across to the other side and back to the centre.
(a) [1] A student adjusts the pendulum until its length l = 30.0 cm.

State one precaution that you would take to measure the length l as accurately as possible. You may draw a diagram.
(b) [0] The student displaces the pendulum bob slightly and releases it so that it swings. She measures the time t for 24 complete oscillations of the pendulum. The digital stopwatch display reads 0:26 52, which means 0 minutes, 26 seconds and 52 hundredths of a second.
(b)(i) [1] Record the time t, in s, shown on the stopwatch display.
(b)(ii) [1] Calculate the period T of the pendulum. The period is the time for one complete oscillation.
(b)(iii) [1] Explain why measuring the time for 24 oscillations, rather than 1 oscillation, gives a more accurate value for T.
(c) [2] The student adjusts the length of the pendulum until its length l = 60.0 cm. She repeats the procedure and obtains a value for the period T.

T = 1.55 s

Another student suggests that doubling the length l of the pendulum should double the period T.

State whether the results support this suggestion. Justify your answer by reference to the results.

statement ...............................................................

justification ...............................................................
(d) [2] To continue the investigation of the relationship between the length l of the pendulum and the period T, it is necessary to use a range of values of length l.

List additional l values that you would plan to use in the laboratory.
-- mark scheme --
(a) [1] B1 any one from: reference to how to determine the centre of the bob; measure to top of bob then add on half diameter measured with blocks and rule or callipers; measure to top and bottom of bob and average; reference to perpendicular viewing (reducing parallax); rule parallel with/close to string/appropriate use of set-square
(b) [0] 
(b)(i) [1] B1 t = 26.52 (s) NOT 26:52
(b)(ii) [1] A1 T = 1.105 (s) (1.1 acceptable) allow ecf from (b)(i)
(b)(iii) [1] B1 reduces the effect of errors in starting/stopping the stopwatch (reaction time) OWTTE
(c) [2] B1 statement to match results: does not support / no | B1 justification using results: doubling the period would give about 2.21 s (2 x 1.105) but the measured value is 1.55 s, a difference beyond the limits of experimental uncertainty OWTTE
(d) [2] B1 minimum of three more values of l | B1 all values at least 20 cm and at most 300 cm, and the values are at least 10 cm apart
```
changed: l 50.0 cm -> 30.0 cm; number of oscillations 20 -> 24; stopwatch display 0:28 40 -> 0:26 52 (26 s and 52 hundredths; t 28.40 s -> 26.52 s), now explained in words in part (b); second length 100.0 cm -> 60.0 cm (still double the first); second period 2.06 s -> 1.55 s; T answer 1.42 s -> 1.105 s; added the bob diameter 2.4 cm to the context so the described situation carries the picture's information in words
notes: check: corrected after the checks found: the question has 6 distinct numbers but the original (with its picture) had 8: state every value the picture showed (the original's were 28, 40), each with its...; the original's picture is left out and described in words; check: The figures are replaced by text descriptions. The stopwatch reading is explained in words, which makes reading it slightly easier. The period 26.52/24 = 1.105 s needs a division that does not come...
![alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-2-q1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-2-q1.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-2-q2.png](alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-2-q2.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-2-ms1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-8-numbers-2-ms1.png)

### numbers p6-22 (applicable: True, control right: False, 6 calls, $0.636)
**Original**
```
A student uses a pendulum to determine a value for the acceleration of free fall g.

Figs. 1.1 and 1.2 show the apparatus.
[figure] Pendulum hanging vertically from a clamp at the top. A vertical double-headed arrow labelled l runs from the clamp down to a dashed horizontal line level with t
[figure] Pendulum hanging from a clamp, shown at its central position with the bob (solid circle) and at two extreme positions on either side (dashed circles, with dashe
(a) [1] On Fig. 1.1, measure the length l of the pendulum.

l = ............ cm
(b) [1] The student adjusts the pendulum until its length l = 50.0 cm. The length l is measured to the centre of the bob.

Explain briefly how the student avoids a parallax (line of sight) error when measuring length l.
(c) [0] The student displaces the pendulum bob slightly and releases it so that it swings.

He measures the time t for 20 complete oscillations of the pendulum.

t = 27.8 s
(c)(i) [1] Calculate the period T of the pendulum. The period is the time for one complete oscillation.

T = ............
(c)(ii) [1] Measuring the time for a large number of oscillations, rather than for one oscillation, gives a more accurate value for T.

Suggest one practical reason why measuring the time for 200 oscillations, rather than 20 oscillations, may not be suitable.
(c)(iii) [1] Calculate T^2.

T^2 = ............
(c)(iv) [2] Calculate the acceleration of free fall g using the equation g = 4π^2 l / T^2. Give your answer to a suitable number of significant figures for this experiment.

g = ............ m/s^2
(d) [0] The student checks the value of the acceleration of free fall g in a text book. The value in the book is 9.8 m/s^2.
(d)(i) [1] Suggest a practical reason why the result obtained from the experiment may be different.
(d)(ii) [2] Suggest two improvements to the experiment.
1. ............
2. ............
-- mark scheme --
(a) [1] l = 4.1 – 4.2 (cm)
(b) [1] Either suitable use of a horizontal straight edge, explained briefly | Or holding rule close to pendulum | Or line of sight perpendicular (to rule)
(c)(i) [1] T = 1.39 (s) OR 1.4
(c)(ii) [1] Pendulum may stop OR student may lose count
(c)(iii) [1] 1.93 s^2 (ecf allowed)
(c)(iv) [2] 10.2(2) | 2 or 3 significant figures
(d)(i) [1] Explanation of cause of inaccuracy in measurement of t or l. e.g. student did not react quickly enough when starting/stopping stopwatch OR difficulty in measuring accurately to centre of bob
(d)(ii) [2] Any two from: Use different length(s) | Repeat timing | Use of a fiducial mark | Increased number of oscillations | Plot a graph using length and time or time^2
```
**Variant 1: OK** (solver: uncertain, blind score 9/10)
**Rewritten**
```
A student uses a pendulum to determine a value for the acceleration of free fall g. Fig. 1 and Fig. 2 show the apparatus.
[figure] Pendulum hanging vertically from a clamp at the top. A vertical double-headed arrow labelled l runs from the clamp down to a dashed horizontal line level with t
[figure] Pendulum hanging from a clamp, shown at its central position with the bob (solid circle) and at two extreme positions on either side (dashed circles, with dashe
(a) [1] On Fig. 1, measure the length l of the pendulum.
(b) [1] The student adjusts the pendulum until its length l = 64.0 cm. The length l is measured to the centre of the bob.

Explain briefly how the student avoids a parallax (line of sight) error when measuring length l.
(c) [0] The student displaces the pendulum bob slightly and releases it so that it swings. He measures the time t for 21 complete oscillations of the pendulum.

t = 35.6 s
(c)(i) [1] Calculate the period T of the pendulum. The period is the time for one complete oscillation.
(c)(ii) [1] Measuring the time for a large number of oscillations, rather than for one oscillation, gives a more accurate value for T.

Suggest one practical reason why measuring the time for 250 oscillations, rather than 21 oscillations, may not be suitable.
(c)(iii) [1] Calculate T^{2}.
(c)(iv) [2] Calculate the acceleration of free fall g using the equation g = 4π^{2}l / T^{2}.

Give your answer to a suitable number of significant figures for this experiment.
(d) [0] The student checks the value of the acceleration of free fall g in a text book. The value in the book is 9.8 m/s^{2}.
(d)(i) [1] Suggest a practical reason why the result obtained from the experiment may be different.
(d)(ii) [2] Suggest two improvements to the experiment.
1. ............
2. ............
-- mark scheme --
(a) [1] l = 4.1 – 4.2 (cm)
(b) [1] Either suitable use of a horizontal straight edge, explained briefly OR holding rule close to pendulum OR line of sight perpendicular (to rule)
(c) [0] 
(c)(i) [1] T = 1.70 (s) (1.695 unrounded) accept 1.7
(c)(ii) [1] Pendulum may stop OR student may lose count
(c)(iii) [1] 2.87 s^{2} (2.874 unrounded) (ecf allowed) accept 2.9
(c)(iv) [2] Correct substitution with l converted to 0.640 m (ecf from (c)(iii)) OR 4π^{2} × 0.640 / 2.87 | g = 8.8 (8.79) with 2 or 3 significant figures (accept 8.80)
(d) [0] 
(d)(i) [1] Explanation of cause of inaccuracy in measurement of t or l, e.g. student did not react quickly enough when starting/stopping stopwatch OR difficulty in measuring accurately to centre of bob
(d)(ii) [2] Any one from: use different length(s) / repeat timing / use of a fiducial mark / increase number of oscillations / plot a graph using length and time or time^{2} | Any second different one from the same list
```
changed: length l 50.0 cm -> 64.0 cm; number of oscillations 20 -> 21; time t 27.8 s -> 35.6 s; large number of oscillations 200 -> 250; T 1.39 s -> 1.70 s; T^2 1.93 s^2 -> 2.87 s^2; g 10.2 m/s^2 -> 8.8 m/s^2; Part (a) reading unchanged because it is taken from the unchanged picture
notes: the original's picture is printed unchanged; check: Part (a) mark scheme keeps the original 4.1–4.2 cm, but the stated l = 64.0 cm in (b) is inconsistent with the figure, as in the original.
![alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-1-q1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-1-q1.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-1-q2.png](alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-1-q2.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-1-ms1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 9/10)
**Rewritten**
```
A student uses a pendulum to determine a value for the acceleration of free fall g. Fig. 1 and Fig. 2 show the apparatus.
[figure] Pendulum hanging vertically from a clamp at the top. A vertical double-headed arrow labelled l runs from the clamp down to a dashed horizontal line level with t
[figure] Pendulum hanging from a clamp, shown at its central position with the bob (solid circle) and at two extreme positions on either side (dashed circles, with dashe
(a) [1] On Fig. 1, measure the length l of the pendulum.
(b) [1] The student adjusts the pendulum until its length l = 68.0 cm. The length l is measured to the centre of the bob.

Explain briefly how the student avoids a parallax (line of sight) error when measuring length l.
(c) [0] The student displaces the pendulum bob slightly and releases it so that it swings. He measures the time t for 19 complete oscillations of the pendulum.

t = 34.7 s
(c)(i) [1] Calculate the period T of the pendulum. The period is the time for one complete oscillation.
(c)(ii) [1] Measuring the time for a large number of oscillations, rather than for one oscillation, gives a more accurate value for T.

Suggest one practical reason why measuring the time for 400 oscillations, rather than 19 oscillations, may not be suitable.
(c)(iii) [1] Calculate T^{2}.
(c)(iv) [2] Calculate the acceleration of free fall g using the equation g = 4π^{2}l / T^{2}.

Give your answer to a suitable number of significant figures for this experiment.
(d) [0] The student checks the value of the acceleration of free fall g in a text book. The value in the book is 9.8 m/s^{2}.
(d)(i) [1] Suggest a practical reason why the result obtained from the experiment may be different.
(d)(ii) [2] Suggest two improvements to the experiment.
1. ............
2. ............
-- mark scheme --
(a) [1] l = 4.1 – 4.2 (cm)
(b) [1] Either suitable use of a horizontal straight edge, explained briefly OR holding rule close to pendulum OR line of sight perpendicular (to rule)
(c) [0] 
(c)(i) [1] T = 1.83 (s) (1.826 unrounded) accept 1.8
(c)(ii) [1] Pendulum may stop OR student may lose count
(c)(iii) [1] 3.34 s^{2} (3.335 unrounded) (ecf allowed) accept 3.3
(c)(iv) [2] Correct substitution with l converted to 0.680 m (ecf from (c)(iii)) OR 4π^{2} × 0.680 / 3.34 | g = 8.05 (8.0 – 8.1) with 2 or 3 significant figures
(d) [0] 
(d)(i) [1] Explanation of cause of inaccuracy in measurement of t or l, e.g. student did not react quickly enough when starting/stopping stopwatch OR difficulty in measuring accurately to centre of bob
(d)(ii) [2] Any one from: use different length(s) / repeat timing / use of a fiducial mark / increase number of oscillations / plot a graph using length and time or time^{2} | Any second different one from the same list
```
changed: length l 50.0 cm -> 68.0 cm; number of oscillations 20 -> 19; time t 27.8 s -> 34.7 s; large number of oscillations 200 -> 400; T 1.39 s -> 1.83 s; T^2 1.93 s^2 -> 3.34 s^2; g 10.2 m/s^2 -> 8.05 m/s^2; Part (a) reading unchanged because it is taken from the unchanged picture
notes: the original's picture is printed unchanged; check: Part (a) mark scheme keeps the original 4.1–4.2 cm, but the stated l = 68.0 cm in (b) is inconsistent with the figure, as in the original.
![alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-2-q1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-2-q1.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-2-q2.png](alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-2-q2.png)
![alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-2-ms1.png](alternatives-physics-p6-trial3-images/physics-p6-p6-22-numbers-2-ms1.png)

### numbers p6-35 (applicable: True, control right: True, 10 calls, $0.796)
**Original**
```
A student investigates the balancing of a metre rule.

Fig. 1.1 shows the arrangement.
P/N | x/cm | 1/x / (1/cm)
2.0 | 40.0 | 
3.0 | 27.0 | 
4.0 | 20.0 | 
5.0 | 15.9 | 
6.0 | 13.3 | 
[figure] Metre rule resting on a pivot at the 50.0 cm mark, on a bench. The 0 end is at the left and the 100 end at the right. A load of weight P (arrow pointing down) s
[figure] Blank square grid for plotting P/N (y-axis) against 1/x / (1/cm) (x-axis), both axes to start at the origin (0,0).
(a) [2] The student places the metre rule on the pivot at the 50.0 cm mark. He places an object Q on the metre rule with its centre at the 90.0 cm mark. He places a load of weight P = 2.0 N on the metre rule and adjusts the position of the load so that the metre rule is as near as possible to being balanced.

He measures the distance x from the centre of the load to the pivot.

He repeats the procedure using loads of weight P = 3.0 N, 4.0 N, 5.0 N and 6.0 N. All the values of P and x are recorded in Table 1.1.

Calculate, and record in Table 1.1, the values of 1/x.
(b) [4] Plot a graph of P/N (y-axis) against 1/x / (1/cm) (x-axis). Start both axes at the origin (0,0).
(c) [2] In this experiment, x_max, the maximum possible value for x is 50.0 cm. Calculate 1/x_max.

1/x_max = ................ 1/cm

Use the graph to determine the minimum value of P required to balance the metre rule in this experiment. Show clearly on the graph how you determined this value.

minimum value of P = ................
(d) [1] In this experiment, the width of object Q is slightly greater than the width of the metre rule. Explain briefly how you would place the object Q as accurately as possible on the 90.0 cm mark of the metre rule. You may draw a diagram.
(e) [0] In this experiment, it is difficult to determine the exact position of the load that will make the metre rule balance.
(e)(i) [1] Explain briefly why this is difficult.
(e)(ii) [1] Explain briefly how you would find the best position of the load that will make the metre rule balance.
-- mark scheme --
(a) [2] 0.025, 0.037, 0.050, 0.063, 0.075 | Consistent significant figures
(b) [4] Graph: Axes correctly labelled and right way round | Suitable scales | All plots correct to 1/2 small square | Good line judgement, thin, continuous line
(c) [2] (0.02) Method shown clearly on graph | Value correct to 1/2 small square
(d) [1] Clear wording or diagram
(e)(i) [1] Difficult to obtain balance point
(e)(ii) [1] Idea of obtaining nearest to balance
```
**Variant 1: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
A student investigates the balancing of a metre rule. The metre rule rests on a pivot placed at the 60.0 cm mark, on a bench. The 0 end of the rule is at the left and the 100 end is at the right. An object Q sits on the rule with its centre at the 85.0 cm mark, to the right of the pivot. A load of weight P sits on the rule to the left of the pivot. The distance x is measured from the centre of the load to the pivot. The weight of the rule itself may be ignored.
P / N | x / cm | 1/x / (1/cm)
1.5 | 30.0 | 
2.0 | 22.5 | 
2.5 | 18.0 | 
3.0 | 15.0 | 
3.5 | 12.9 | 
[figure] blank graph grid for the student to plot on
(a) [2] The student places the metre rule on the pivot at the 60.0 cm mark. He places an object Q on the metre rule with its centre at the 85.0 cm mark. He places a load of weight P = 1.5 N on the metre rule and adjusts the position of the load so that the metre rule is as near as possible to being balanced. He measures the distance x from the centre of the load to the pivot. He repeats the procedure using loads of weight P = 2.0 N, 2.5 N, 3.0 N and 3.5 N. All the values of P and x are recorded in Table 1.

Calculate, and record in Table 1, the values of 1/x.
(b) [4] Plot a graph of P / N (y-axis) against 1/x / (1/cm) (x-axis) on Fig. 1. Start both axes at the origin (0,0).
(c) [2] In this experiment, x_max, the maximum possible value for x, is 60.0 cm. Calculate 1/x_max.

1/x_max = ................ 1/cm

Use the graph to determine the minimum value of P required to balance the metre rule in this experiment. Show clearly on the graph how you determined this value.

minimum value of P = ................ N
(d) [1] In this experiment, the width of object Q is slightly greater than the width of the metre rule. Explain briefly how you would place the object Q as accurately as possible on the 85.0 cm mark of the metre rule. You may draw a diagram.
(e) [0] In this experiment, it is difficult to determine the exact position of the load that will make the metre rule balance.
(e)(i) [1] Explain briefly why this is difficult.
(e)(ii) [1] Explain briefly how you would find the best position of the load that will make the metre rule balance.
-- mark scheme --
(a) [2] Values correct: 0.0333, 0.0444, 0.0556, 0.0667, 0.0775 | Consistent significant figures (accept 3 significant figures or 2 significant figures consistently)
(b) [4] Axes correctly labelled and right way round | Suitable scales | All plots correct to 1/2 small square | Good line judgement, thin, continuous straight line through the origin
(c) [2] 1/x_max = 0.0167 1/cm and method shown clearly on graph (line read at x = 0.0167) | Value of P correct to 1/2 small square: 0.75 N (accept 0.70 to 0.80)
(d) [1] Clear wording or diagram, e.g. place the centre of Q over the 85.0 cm mark, checking from above / using a set square or marking the centre of Q
(e) [0] 
(e)(i) [1] Difficult to obtain / judge the balance point (rule balances over a range of positions)
(e)(ii) [1] Idea of obtaining the position nearest to balance, e.g. find the positions where it just tips each way and take the middle / repeat and average
```
changed: pivot position 50.0 cm -> 60.0 cm (weight of rule ignored); position of Q 90.0 cm -> 85.0 cm; loads P 2.0, 3.0, 4.0, 5.0, 6.0 N -> 1.5, 2.0, 2.5, 3.0, 3.5 N; distances x 40.0, 27.0, 20.0, 15.9, 13.3 cm -> 30.0, 22.5, 18.0, 15.0, 12.9 cm; x_max 50.0 cm -> 60.0 cm; 1/x values, 1/x_max and minimum P recalculated (0.0167 1/cm, 0.75 N); graph axes scales redrawn
notes: pictures: 1 redrawn, 1 described in words; check: the solver raised a concern: Table 1 data gives P x = 45 N cm, but with Q at 85.0 cm (25.0 cm from the pivot) the weight of Q is unstated, so the data cannot be checked; also the weight of Q is not given (Q x 25 = 45 would need...; check: the mark scheme was corrected after review (Pivot 60.0, Q at 85.0, so the distance is 25 cm and P*x = 25*Q. The data give P*x = 45 N cm (1.5*30), so Q = 1.8 N....); check: the mark scheme was corrected after review (In (a), 1/12.9 = 0.0775 is correct, but 3.5 N × 12.9 cm = 45.15 whereas the others give exactly 45, so the data are...)
**Variant 2: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
A student investigates the balancing of a metre rule. The metre rule rests on a pivot placed at the 35.0 cm mark, on a bench. The 0 end of the rule is at the left and the 100 end is at the right. An object Q sits on the rule with its centre at the 71.0 cm mark, to the right of the pivot. A load of weight P sits on the rule to the left of the pivot. The distance x is measured from the centre of the load to the pivot. The weight of the rule itself may be ignored.
P / N | x / cm | 1/x / (1/cm)
2.4 | 30.0 | 
3.0 | 24.0 | 
3.6 | 20.0 | 
4.2 | 17.1 | 
4.8 | 15.0 | 
[figure] blank graph grid for the student to plot on
(a) [2] The student places the metre rule on the pivot at the 35.0 cm mark. He places an object Q on the metre rule with its centre at the 71.0 cm mark. He places a load of weight P = 2.4 N on the metre rule and adjusts the position of the load so that the metre rule is as near as possible to being balanced. He measures the distance x from the centre of the load to the pivot. He repeats the procedure using loads of weight P = 3.0 N, 3.6 N, 4.2 N and 4.8 N. All the values of P and x are recorded in Table 1.

Calculate, and record in Table 1, the values of 1/x.
(b) [4] Plot a graph of P / N (y-axis) against 1/x / (1/cm) (x-axis) on Fig. 1. Start both axes at the origin (0,0).
(c) [2] In this experiment, x_max, the maximum possible value for x, is 35.0 cm. Calculate 1/x_max.

1/x_max = ................ 1/cm

Use the graph to determine the minimum value of P required to balance the metre rule in this experiment. Show clearly on the graph how you determined this value.

minimum value of P = ................ N
(d) [1] In this experiment, the width of object Q is slightly greater than the width of the metre rule. Explain briefly how you would place the object Q as accurately as possible on the 71.0 cm mark of the metre rule. You may draw a diagram.
(e) [0] In this experiment, it is difficult to determine the exact position of the load that will make the metre rule balance.
(e)(i) [1] Explain briefly why this is difficult.
(e)(ii) [1] Explain briefly how you would find the best position of the load that will make the metre rule balance.
-- mark scheme --
(a) [2] Values correct: 0.0333, 0.0417, 0.0500, 0.0585, 0.0667 | Consistent significant figures (accept 3 significant figures or 2 significant figures consistently)
(b) [4] Axes correctly labelled and right way round | Suitable scales | All plots correct to 1/2 small square | Good line judgement, thin, continuous straight line through the origin
(c) [2] 1/x_max = 0.0286 1/cm and method shown clearly on graph (line read at x = 0.0286) | Value of P correct to 1/2 small square: 2.06 N (accept 2.0 to 2.1)
(d) [1] Clear wording or diagram, e.g. place the centre of Q over the 71.0 cm mark, checking from above / using a set square or marking the centre of Q
(e) [0] 
(e)(i) [1] Difficult to obtain / judge the balance point (rule balances over a range of positions)
(e)(ii) [1] Idea of obtaining the position nearest to balance, e.g. find the positions where it just tips each way and take the middle / repeat and average
```
changed: pivot position 50.0 cm -> 35.0 cm (weight of rule ignored); position of Q 90.0 cm -> 71.0 cm; loads P 2.0, 3.0, 4.0, 5.0, 6.0 N -> 2.4, 3.0, 3.6, 4.2, 4.8 N; distances x 40.0, 27.0, 20.0, 15.9, 13.3 cm -> 30.0, 24.0, 20.0, 17.1, 15.0 cm; x_max 50.0 cm -> 35.0 cm; 1/x values, 1/x_max and minimum P recalculated (0.0286 1/cm, 2.06 N); graph axes scales redrawn
notes: pictures: 1 redrawn, 1 described in words; check: Data are consistent: P*x = 72 N cm, so Q*36 = 72, giving Q = 2.0 N. Minimum P = 72/35 = 2.06 N.

### numbers p6-41 (applicable: True, control right: False, 6 calls, $0.716)
**Original**
```
Some students are determining the mass of a block U by a balancing method.

They are using the apparatus shown in Fig. 1.1.
position of block U/cm | a/cm | b/cm
5.0 | 45.0 | 65.5
10.0 | 40.0 | 59.0
15.0 | 35.0 | 51.8
20.0 | 30.0 | 45.0
25.0 | 25.0 | 38.6
[figure] Metre rule resting horizontally on a triangular pivot at the 50.0 cm mark. Block U sits on the rule at the left end, block M sits on the rule at the right. Dist
[figure] Blank graph grid for plotting b/cm (y-axis) against a/cm (x-axis), with small squares and heavier lines every 10 small squares; 5 large divisions across and 5 d
(a) [1] One student places the metre rule on the pivot at the 50.0 cm mark and then places block U with its centre at the 5.0 cm mark.
Suggest why it might be difficult to place block U accurately at the 5.0 cm mark. Explain how the student could overcome this difficulty. You may draw a diagram.
(b)(i) [1] The student places block M on the metre rule as shown in Fig. 1.1 and adjusts the position of block M until the metre rule is as near to being balanced as possible.

Briefly describe a method to find the position at which the metre rule is as near to being balanced as possible.
(b)(ii) [4] The student determines the distance a between the centre of block U and the pivot. He also determines the distance b between the centre of block U and the centre of block M. He repeats the procedure for positions of block U at the 10.0 cm, 15.0 cm, 20.0 cm and 25.0 cm marks.
His results are shown in Table 1.1.

Plot a graph of b/cm (y-axis) against a/cm (x-axis). You do not need to start the axes at the origin (0,0).
(c)(i) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c)(ii) [2] Calculate the mass M_U of block U using the equation M_U = (G – 1) × k, where k = 200 g.

Record the value of M_U to a suitable number of significant figures for this experiment.
(d) [2] A student suggests that a and b are proportional.
State whether the results support this suggestion.
Justify your statement by reference to some results from Table 1.1.
-- mark scheme --
(a) [1] (difficult to see centre of block) and valid method, e.g. (measure width of block and) add 1/2 width to 5.0 cm to find position for edge of block; mean value of marks at both edges of mass; mark centre line of mass and align with mark on rule
(b)(i) [1] move block back and forth to find the point of balance / owtte
(b)(ii) [4] axes labelled correct orientation, with quantity and unit | appropriate scales (plots occupying at least 1/2 grid) | plots all correct to less than 1/2 small square and precise plots | well-judged line and thin line
(c)(i) [1] G present and triangle method seen on graph
(c)(ii) [2] M_U in range 61.0 to 81.0 (g) | 2/3 sig figs and unit
(d) [2] a and b are proportional | b/a constant within limits of experimental accuracy / owtte
```
**Variant 1: OK** (solver: concern, blind score 10/11)
**Rewritten**
```
Some students are determining the mass of a block U by a balancing method. A metre rule rests horizontally on a triangular pivot placed at the 70.0 cm mark. Block U sits on the rule to the left of the pivot and block M, of mass 134 g, sits on the rule to the right of the pivot. The distance a is the distance from the centre of block U to the pivot (the 70.0 cm mark). The distance b is the distance from the centre of block U to the centre of block M. The students move block M until the rule is as near to being balanced as possible.
position of block U / cm | a / cm | b / cm
8.0 | 62.0 | 85.7
18.0 | 52.0 | 71.9
28.0 | 42.0 | 58.1
38.0 | 32.0 | 44.1
48.0 | 22.0 | 30.3
[figure] blank graph grid for the student to plot on
(a) [1] One student places the metre rule on the pivot at the 70.0 cm mark and then places block U with its centre at the 8.0 cm mark. Suggest why it might be difficult to place block U accurately at the 8.0 cm mark. Explain how the student could overcome this difficulty. You may draw a diagram.
(b)(i) [1] The student places block M on the metre rule, to the right of the pivot, and adjusts the position of block M until the metre rule is as near to being balanced as possible. Briefly describe a method to find the position at which the metre rule is as near to being balanced as possible.
(b)(ii) [4] The student determines the distance a between the centre of block U and the pivot. He also determines the distance b between the centre of block U and the centre of block M. He repeats the procedure for positions of block U at the 18.0 cm, 28.0 cm, 38.0 cm and 48.0 cm marks. His results are shown in Table 1. Plot a graph of b / cm (y-axis) against a / cm (x-axis) on Fig. 1. You do not need to start the axes at the origin (0,0).
(c)(i) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c)(ii) [2] Calculate the mass M_{U} of block U using the equation M_{U} = (G - 1) × k, where k = 134 g. Record the value of M_{U} to a suitable number of significant figures for this experiment.
(d) [2] A student suggests that a and b are proportional. State whether the results support this suggestion. Justify your statement by reference to some results from Table 1.
-- mark scheme --
(a) [1] B1: difficult to see where the centre of the block is AND a valid method, e.g. measure the width of the block and add 1/2 width to 8.0 cm to find the position for the edge of the block / take the mean of the marks at both edges of the block / mark a centre line on the block and align it with the mark on the rule
(b)(i) [1] B1: move block M back and forth (along the rule) to find the point of balance / owtte
(b)(ii) [4] B1: axes labelled with the correct orientation, with quantity and unit (b / cm on y-axis, a / cm on x-axis) AND appropriate scales (plots occupy at least 1/2 of the grid) | B1: all plots correct to less than 1/2 small square: (62.0, 85.7), (52.0, 71.9), (42.0, 58.1), (32.0, 44.1), (22.0, 30.3) | B1: plots are precise (small crosses or fine dots) | B1: well-judged straight line of best fit AND thin line
(c)(i) [1] A1: G = 1.38 to 1.39 (accept 1.385) AND triangle method seen on the graph using a large triangle (at least half the length of the line)
(c)(ii) [2] A1: M_{U} in the range 47 to 57 (g), e.g. 0.385 × 134 = 51.6 g (ecf from G in (c)(i)) | A1: given to 2 or 3 significant figures AND unit g
(d) [2] B1: yes, the results support the suggestion (a and b are proportional) | B1: b / a is constant within the limits of experimental accuracy, e.g. 85.7 / 62.0 = 1.38 and 30.3 / 22.0 = 1.38 / owtte
```
changed: pivot position 50.0 cm -> 70.0 cm; positions of block U 5.0, 10.0, 15.0, 20.0, 25.0 cm -> 8.0, 18.0, 28.0, 38.0, 48.0 cm; a values 45.0, 40.0, 35.0, 30.0, 25.0 cm -> 62.0, 52.0, 42.0, 32.0, 22.0 cm; b values 65.5, 59.0, 51.8, 45.0, 38.6 cm -> 85.7, 71.9, 58.1, 44.1, 30.3 cm; k 200 g -> 134 g; gradient about 1.35 -> 1.385; M_U about 69 g -> 51.6 g (about 52 g); position of U in (a) 5.0 cm -> 8.0 cm
notes: pictures: 1 redrawn, 1 described in words; check: the solver raised a concern: Part (d) is only weakly consistent with the physics: theory predicts b = G·a exactly through the origin, so the data do support proportionality, but the graph itself cannot be plotted here (no grid...
**Variant 2: OK** (solver: uncertain, blind score 10/11)
**Rewritten**
```
Some students are determining the mass of a block U by a balancing method. A metre rule rests horizontally on a triangular pivot placed at the 65.0 cm mark. Block U sits on the rule to the left of the pivot and block M, of mass 271 g, sits on the rule to the right of the pivot. The distance a is the distance from the centre of block U to the pivot (the 65.0 cm mark). The distance b is the distance from the centre of block U to the centre of block M. The students move block M until the rule is as near to being balanced as possible.
position of block U / cm | a / cm | b / cm
7.0 | 58.0 | 75.5
17.0 | 48.0 | 62.3
27.0 | 38.0 | 49.5
37.0 | 28.0 | 36.3
47.0 | 18.0 | 23.5
[figure] blank graph grid for the student to plot on
(a) [1] One student places the metre rule on the pivot at the 65.0 cm mark and then places block U with its centre at the 7.0 cm mark. Suggest why it might be difficult to place block U accurately at the 7.0 cm mark. Explain how the student could overcome this difficulty. You may draw a diagram.
(b)(i) [1] The student places block M on the metre rule, to the right of the pivot, and adjusts the position of block M until the metre rule is as near to being balanced as possible. Briefly describe a method to find the position at which the metre rule is as near to being balanced as possible.
(b)(ii) [4] The student determines the distance a between the centre of block U and the pivot. He also determines the distance b between the centre of block U and the centre of block M. He repeats the procedure for positions of block U at the 17.0 cm, 27.0 cm, 37.0 cm and 47.0 cm marks. His results are shown in Table 1. Plot a graph of b / cm (y-axis) against a / cm (x-axis) on Fig. 1. You do not need to start the axes at the origin (0,0).
(c)(i) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c)(ii) [2] Calculate the mass M_{U} of block U using the equation M_{U} = (G - 1) × k, where k = 271 g. Record the value of M_{U} to a suitable number of significant figures for this experiment.
(d) [2] A student suggests that a and b are proportional. State whether the results support this suggestion. Justify your statement by reference to some results from Table 1.
-- mark scheme --
(a) [1] B1: difficult to see where the centre of the block is AND a valid method, e.g. measure the width of the block and add 1/2 width to 7.0 cm to find the position for the edge of the block / take the mean of the marks at both edges of the block / mark a centre line on the block and align it with the mark on the rule
(b)(i) [1] B1: move block M back and forth (along the rule) to find the point of balance / owtte
(b)(ii) [4] B1: axes labelled with the correct orientation, with quantity and unit (b / cm on y-axis, a / cm on x-axis) AND appropriate scales (plots occupy at least 1/2 of the grid) | B1: all plots correct to less than 1/2 small square: (58.0, 75.5), (48.0, 62.3), (38.0, 49.5), (28.0, 36.3), (18.0, 23.5) | B1: plots are precise (small crosses or fine dots) | B1: well-judged straight line of best fit AND thin line
(c)(i) [1] A1: G = 1.29 to 1.31 (accept 1.30) AND triangle method seen on the graph using a large triangle (at least half the length of the line)
(c)(ii) [2] A1: M_{U} in the range 73 to 89 (g), e.g. 0.30 × 271 = 81.3 g (ecf from G in (c)(i)) | A1: given to 2 or 3 significant figures AND unit g
(d) [2] B1: yes, the results support the suggestion (a and b are proportional) | B1: b / a is constant within the limits of experimental accuracy, e.g. 75.5 / 58.0 = 1.30 and 23.5 / 18.0 = 1.31 / owtte
```
changed: pivot position 50.0 cm -> 65.0 cm; positions of block U 5.0, 10.0, 15.0, 20.0, 25.0 cm -> 7.0, 17.0, 27.0, 37.0, 47.0 cm; a values 45.0, 40.0, 35.0, 30.0, 25.0 cm -> 58.0, 48.0, 38.0, 28.0, 18.0 cm; b values 65.5, 59.0, 51.8, 45.0, 38.6 cm -> 75.5, 62.3, 49.5, 36.3, 23.5 cm; k 200 g -> 271 g; gradient about 1.35 -> 1.30; M_U about 69 g -> 81.3 g (about 81 g); position of U in (a) 5.0 cm -> 7.0 cm
notes: pictures: 1 redrawn, 1 described in words

### numbers p6-55 (applicable: True, control right: None, 12 calls, $2.821)
**Original**
```
Some students are determining the weight of a metre rule.
They use the apparatus shown in Fig. 3.1.
d/cm | F/N
10.0 | 
30.0 | 1.05
50.0 | 1.65
70.0 | 1.95
90.0 | 2.25
[figure] A metre rule held horizontally between two vertical stands with clamps. The 0.0 cm mark is at the left end, supported by the left clamp. The 100.0 cm mark is at
[figure] A forcemeter in N with a scale from 0.0 to 2.5 in steps of 0.5, with small subdivisions. The pointer/indicator is at about the midpoint between 0.5 and 1.0, wit
(a)(i) [1] The students suspend a 200 g mass at a distance d from the end of the rule.
They then adjust the height of the clamp holding the forcemeter so that the rule is horizontal.

Fig. 3.2 shows the forcemeter when the value of d is 10.0 cm.

In Table 3.1, record the forcemeter reading F, as shown in Fig. 3.2.
(a)(ii) [1] The students repeat the procedure for values of d = 30.0 cm, 50.0 cm, 70.0 cm and 90.0 cm. Their readings are shown in Table 3.1.

Explain how the students could make sure that the rule is horizontal before each reading.
You may draw a diagram.
(b) [4] Plot a graph of F/N (y-axis) against d/cm (x-axis).
Start your axes from the origin (0, 0).

Draw a best-fit line.
(c)(i) [1] From your graph, determine F0, the value of F when d = 0.0 cm.
(c)(ii) [2] Calculate the weight WR of the metre rule, using the equation WR = 2 × F0.
Give WR to a suitable number of significant figures for this experiment.
(d) [1] A student correctly plots your data points on another sheet of graph paper.

State and explain whether his best-fit line is likely to be the same as yours.
Justify your answer with reference to the plots.

statement
explanation
(e) [1] Another student, carrying out the same experiment, is not sure if some of his values of F are correct.

Suggest one improvement to the procedure which would help him to obtain more reliable F values.
-- mark scheme --
(a)(i) [1] F = 0.75
(a)(ii) [1] any reliable method e.g. equal distances between rule and bench in at least two places, line up with named horizontal surface, use of set-square between stand and rule
(b) [4] axes labelled with quantity and unit | appropriate scales (plots occupying at least 1/2 grid and scales starting at 0,0) | plots all correct to 1/2 small square AND precise plots | Well-judged line AND thin line
(c)(i) [1] F0 correct from graph
(c)(ii) [2] WR in range 0.90 to 1.4 | 2 / 3 sig figs and unit (N)
(d) [1] statement matching plotted points AND explanation referring to line and scatter of data
(e) [1] repeat all readings and take average
```
**Variant 1: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
Some students are determining the weight of a metre rule. The metre rule is held horizontally between two vertical stands. The 0.0 cm end of the rule is supported by a clamp on the left stand. The other end of the rule (the 100.0 cm mark) is hooked to a forcemeter that hangs from a clamp on the right stand. A 150 g mass hangs from the rule at a distance d from the 0.0 cm end. The stands stand on a bench.
d / cm | F / N
20.0 | 
40.0 | 1.10
55.0 | 1.30
75.0 | 1.60
95.0 | 1.90
[figure] newton_meter scale 0 to 2.5 N, numbered every 0.5, 10 small divisions per numbered one, showing 0.8
(a)(i) [1] The students suspend a 150 g mass at a distance d from the end of the rule. They then adjust the height of the clamp holding the forcemeter so that the rule is horizontal. Fig. 1 shows the forcemeter when the value of d is 20.0 cm. In Table 1, record the forcemeter reading F, as shown in Fig. 1.
(a)(ii) [1] The students repeat the procedure for values of d = 40.0 cm, 55.0 cm, 75.0 cm and 95.0 cm. Their readings are shown in Table 1. Explain how the students could make sure that the rule is horizontal before each reading. You may draw a diagram.
(b) [4] Plot a graph of F / N (y-axis) against d / cm (x-axis) on graph paper. Start your axes from the origin (0, 0). Draw a best-fit line.
(c)(i) [1] From your graph, determine F_{0}, the value of F when d = 0.0 cm.
(c)(ii) [2] Calculate the weight W_{R} of the metre rule, using the equation W_{R} = 2 × F_{0}. Give W_{R} to a suitable number of significant figures for this experiment.
(d) [1] A student correctly plots your data points on another sheet of graph paper. State and explain whether his best-fit line is likely to be the same as yours. Justify your answer with reference to the plots.
(e) [1] Another student, carrying out the same experiment, is not sure if some of his values of F are correct. Suggest one improvement to the procedure which would help him to obtain more reliable F values.
-- mark scheme --
(a)(i) [1] B1 F = 0.80 (N) entered in Table 1
(a)(ii) [1] B1 any reliable method e.g. equal distances between rule and bench in at least two places, line up with a named horizontal surface, use of set-square between stand and rule
(b) [4] B1 axes labelled with quantity and unit AND appropriate scales (plots occupy at least half the grid, scales start at 0,0) | B1 all plots correct to half a small square | B1 plots are precise (small crosses or dots) | B1 well-judged, thin best-fit line
(c)(i) [1] B1 F_{0} correct from graph, about 0.50 N (accept 0.45 to 0.55 N)
(c)(ii) [2] A1 W_{R} = 2 × F_{0}, about 1.0 N (accept 0.90 to 1.1 N), ecf from (c)(i) | B1 given to 2 (or 3) significant figures AND unit N
(d) [1] B1 statement that the line is likely to be the same or very similar AND explanation referring to the line and the scatter of the data, e.g. the points lie close to a straight line with little scatter, so the best-fit line is well defined
(e) [1] B1 repeat all readings and take an average
```
changed: mass 200 g -> 150 g; d values 10, 30, 50, 70, 90 cm -> 20, 40, 55, 75, 95 cm; forcemeter readings recalculated for the new mass and d values: 0.75 -> 0.80 N, 1.05 -> 1.10, 1.65 -> 1.30, 1.95 -> 1.60, 2.25 -> 1.90 N; Fig. 1 forcemeter reading 0.75 N -> 0.80 N; F_{0} about 0.50 N (was about 0.6 N), W_{R} about 1.0 N (was about 1.2 N); accepted range for W_{R} 0.90 to 1.1 N; figure of apparatus put into words; forcemeter figure redrawn as Fig. 1; graph is plotted on student's own graph paper (answer space) because only one figure is allowed
notes: pictures: 1 redrawn, 1 described in words
**Variant 2: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
Some students are determining the weight of a metre rule. The metre rule is held horizontally between two vertical stands. The 0.0 cm end of the rule is supported by a clamp on the left stand. The other end of the rule (the 100.0 cm mark) is hooked to a forcemeter that hangs from a clamp on the right stand. A 180 g mass hangs from the rule at a distance d from the 0.0 cm end. The stands stand on a bench.
d / cm | F / N
25.0 | 
40.0 | 1.15
60.0 | 1.55
80.0 | 1.90
95.0 | 2.15
[figure] newton_meter scale 0 to 2.5 N, numbered every 0.5, 10 small divisions per numbered one, showing 0.9
(a)(i) [1] The students suspend a 180 g mass at a distance d from the end of the rule. They then adjust the height of the clamp holding the forcemeter so that the rule is horizontal. Fig. 1 shows the forcemeter when the value of d is 25.0 cm. In Table 1, record the forcemeter reading F, as shown in Fig. 1.
(a)(ii) [1] The students repeat the procedure for values of d = 40.0 cm, 60.0 cm, 80.0 cm and 95.0 cm. Their readings are shown in Table 1. Explain how the students could make sure that the rule is horizontal before each reading. You may draw a diagram.
(b) [4] Plot a graph of F / N (y-axis) against d / cm (x-axis) on graph paper. Start your axes from the origin (0, 0). Draw a best-fit line.
(c)(i) [1] From your graph, determine F_{0}, the value of F when d = 0.0 cm.
(c)(ii) [2] Calculate the weight W_{R} of the metre rule, using the equation W_{R} = 2 × F_{0}. Give W_{R} to a suitable number of significant figures for this experiment.
(d) [1] A student correctly plots your data points on another sheet of graph paper. State and explain whether his best-fit line is likely to be the same as yours. Justify your answer with reference to the plots.
(e) [1] Another student, carrying out the same experiment, is not sure if some of his values of F are correct. Suggest one improvement to the procedure which would help him to obtain more reliable F values.
-- mark scheme --
(a)(i) [1] B1 F = 0.90 (N) entered in Table 1
(a)(ii) [1] B1 any reliable method e.g. equal distances between rule and bench in at least two places, line up with a named horizontal surface, use of set-square between stand and rule
(b) [4] B1 axes labelled with quantity and unit AND appropriate scales (plots occupy at least half the grid, scales start at 0,0) | B1 all plots correct to half a small square | B1 plots are precise (small crosses or dots) | B1 well-judged, thin best-fit line
(c)(i) [1] B1 F_{0} correct from graph, about 0.45 N (accept 0.40 to 0.50 N)
(c)(ii) [2] A1 W_{R} = 2 × F_{0}, about 0.90 N for F_{0} = 0.45 N (accept 0.80 to 1.00 N), ecf from (c)(i) | B1 given to 2 (or 3) significant figures AND unit N
(d) [1] B1 statement that the line is likely to be the same or very similar AND explanation referring to the line and the scatter of the data, e.g. the points lie close to a straight line with little scatter, so the best-fit line is well defined
(e) [1] B1 repeat all readings and take an average
```
changed: mass 200 g -> 180 g; d values 10, 30, 50, 70, 90 cm -> 25, 40, 60, 80, 95 cm; forcemeter readings recalculated from F = F_{0} + (weight of mass x d)/100 with rule weight 0.90 N (F_{0} = 0.45 N) and mass weight 1.8 N: 0.75 -> 0.90 N, 1.05 -> 1.15, 1.65 -> 1.55, 1.95 -> 1.90, 2.25 -> 2.15 N (all rounded to 0.05 N, on a straight line); F_{0} about 0.45 N (accept 0.40 to 0.50 N), W_{R} about 0.90 N (accept 0.80 to 1.00 N); figure of apparatus put into words; forcemeter figure redrawn as Fig. 1 with reading 0.90 N; graph is plotted on the student's own graph paper (answer space) because only one figure is allowed
notes: pictures: 1 redrawn, 1 described in words
**Variant 3: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
Some students are determining the weight of a metre rule. A metre rule is held horizontally. Its 0.0 cm end is supported by a clamp on a left-hand stand. Its 100.0 cm end is hooked to a forcemeter hung from a clamp on a right-hand stand. A 150 g mass hangs from the rule at a distance d from the 0.0 cm end. The stands stand on a bench.
d / cm | F / N
20.0 | 
35.0 | 1.20
55.0 | 1.50
75.0 | 1.80
85.0 | 1.90
[figure] newton_meter scale 0 to 2.5 N, numbered every 0.5, 10 small divisions per numbered one, showing 0.95
(a)(i) [1] The students suspend the 150 g mass at a distance d from the end of the rule. They then adjust the height of the clamp holding the forcemeter so that the rule is horizontal. Fig. 1 shows the forcemeter when the value of d is 20.0 cm. In Table 1, record the forcemeter reading F, as shown in Fig. 1.
(a)(ii) [1] The students repeat the procedure for values of d = 35.0 cm, 55.0 cm, 75.0 cm and 85.0 cm. Their readings are shown in Table 1. Explain how the students could make sure that the rule is horizontal before each reading. You may draw a diagram.
(b) [4] Plot a graph of F / N (y-axis) against d / cm (x-axis). Start your axes from the origin (0, 0). Draw a best-fit line.
(c)(i) [1] From your graph, determine F0, the value of F when d = 0.0 cm.
(c)(ii) [2] Calculate the weight WR of the metre rule, using the equation WR = 2 × F0. Give WR to a suitable number of significant figures for this experiment.
(d) [1] A student correctly plots your data points on another sheet of graph paper. State and explain whether his best-fit line is likely to be the same as yours. Justify your answer with reference to the plots.
(e) [1] Another student, carrying out the same experiment, is not sure if some of his values of F are correct. Suggest one improvement to the procedure which would help him to obtain more reliable F values.
-- mark scheme --
(a)(i) [1] B1: F = 0.95 (N)
(a)(ii) [1] B1: any reliable method e.g. equal distances between rule and bench in at least two places, line up with a named horizontal surface, use of a set-square between stand and rule
(b) [4] B1: axes labelled with quantity and unit / appropriate scales (plots occupy at least half the grid and scales start at 0,0) | B1: all plots correct to half a small square | B1: precise plots | B1: well-judged line AND thin line
(c)(i) [1] B1: F0 correct from graph (about 0.65 N, accept 0.60 to 0.70)
(c)(ii) [2] C1: WR = 2 × F0 correctly evaluated (ecf from (c)(i)); expected about 1.3, range 1.2 to 1.4 | A1: 2 or 3 significant figures and unit (N)
(d) [1] B1: statement matching plotted points (e.g. similar/not identical) AND explanation referring to the line and scatter of the data
(e) [1] B1: repeat all readings and take an average
```
changed: mass 200 g -> 150 g; d values 10.0, 30.0, 50.0, 70.0, 90.0 cm -> 20.0, 35.0, 55.0, 75.0, 85.0 cm; F values -> 0.95 (to be read), 1.20, 1.50, 1.80, 1.90 N (no original values kept); forcemeter reading in (a)(i) 0.75 N -> 0.95 N; expected F0 about 0.65 N (accept 0.60 to 0.70); expected WR about 1.3 N (range 1.2 to 1.4)
notes: pictures: 1 redrawn, 1 described in words
**Variant 4: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
Some students are determining the weight of a metre rule. A metre rule is held horizontally. Its 0.0 cm end is supported by a clamp on a left-hand stand. Its 100.0 cm end is hooked to a forcemeter hung from a clamp on a right-hand stand. A 300 g mass hangs from the rule at a distance d from the 0.0 cm end. The stands stand on a bench. Take the weight of 1.0 kg to be 10 N.
d / cm | F / N
12.0 | 
26.0 | 1.40
42.0 | 1.85
58.0 | 2.35
76.0 | 2.90
[figure] newton_meter scale 0 to 3 N, numbered every 0.5, 10 small divisions per numbered one, showing 0.95
(a)(i) [1] The students suspend the 300 g mass at a distance d from the end of the rule. They then adjust the height of the clamp holding the forcemeter so that the rule is horizontal. Fig. 1 shows the forcemeter when the value of d is 12.0 cm. In Table 1, record the forcemeter reading F, as shown in Fig. 1.
(a)(ii) [1] The students repeat the procedure for values of d = 26.0 cm, 42.0 cm, 58.0 cm and 76.0 cm. Their readings are shown in Table 1. Explain how the students could make sure that the rule is horizontal before each reading. You may draw a diagram.
(b) [4] Plot a graph of F / N (y-axis) against d / cm (x-axis). Start your axes from the origin (0, 0). Draw a best-fit line.
(c)(i) [1] From your graph, determine F0, the value of F when d = 0.0 cm.
(c)(ii) [2] Calculate the weight WR of the metre rule, using the equation WR = 2 × F0. Give WR to a suitable number of significant figures for this experiment.
(d) [1] A student correctly plots your data points on another sheet of graph paper. State and explain whether his best-fit line is likely to be the same as yours. Justify your answer with reference to the plots.
(e) [1] Another student, carrying out the same experiment, is not sure if some of his values of F are correct. Suggest one improvement to the procedure which would help him to obtain more reliable F values.
-- mark scheme --
(a)(i) [1] B1: F = 0.95 (N)
(a)(ii) [1] B1: any reliable method e.g. equal distances between rule and bench in at least two places, line up with a named horizontal surface, use of a set-square between stand and rule
(b) [4] B1: axes labelled with quantity and unit / appropriate scales (plots occupy at least half the grid and scales start at 0,0) | B1: all plots correct to half a small square | B1: precise plots | B1: well-judged line AND thin line
(c)(i) [1] B1: F0 correct from graph (about 0.60 N, accept 0.55 to 0.65)
(c)(ii) [2] C1: WR = 2 × F0 correctly evaluated (ecf from (c)(i)); expected about 1.2, range 1.1 to 1.3 | A1: 2 or 3 significant figures and unit (N)
(d) [1] B1: statement matching plotted points (e.g. similar/not identical) AND explanation referring to the line and scatter of the data
(e) [1] B1: repeat all readings and take an average
```
changed: mass 200 g -> 300 g; d values 10.0, 30.0, 50.0, 70.0, 90.0 cm -> 12.0, 26.0, 42.0, 58.0, 76.0 cm; F values 1.05, 1.65, 1.95, 2.25 N -> 1.40, 1.85, 2.35, 2.90 N; reading in (a)(i) 0.75 N -> 0.95 N; forcemeter scale max 2.5 N -> 3.0 N; expected F0 about 0.60 N and WR about 1.2 N (original about 0.75 N and 1.5 N)
notes: pictures: 1 redrawn, 1 described in words
**Variant 5: FAILED: every calculated answer is the same as the original's: the values did not change** (solver: n/a)
**Rewritten**
```
Some students are determining the weight of a metre rule. A metre rule is held horizontally. Its 0.0 cm end is supported by a clamp on a left-hand stand. Its 100.0 cm end is hooked to a forcemeter hung from a clamp on a right-hand stand. A 150 g mass hangs from the rule at a distance d from the 0.0 cm end. The stands stand on a bench. Take the weight of 1.0 kg to be 10 N.
d / cm | F / N
20.0 | 
40.0 | 1.20
60.0 | 1.50
80.0 | 1.80
95.0 | 2.05
[figure] newton_meter scale 0 to 2.5 N, numbered every 0.5, 10 small divisions per numbered one, showing 0.9
(a)(i) [1] The students suspend the 150 g mass at a distance d from the end of the rule. They then adjust the height of the clamp holding the forcemeter so that the rule is horizontal. Fig. 1 shows the forcemeter when the value of d is 20.0 cm. In Table 1, record the forcemeter reading F, as shown in Fig. 1.
(a)(ii) [1] The students repeat the procedure for values of d = 40.0 cm, 60.0 cm, 80.0 cm and 95.0 cm. Their readings are shown in Table 1. Explain how the students could make sure that the rule is horizontal before each reading. You may draw a diagram.
(b) [4] Plot a graph of F / N (y-axis) against d / cm (x-axis). Start your axes from the origin (0, 0). Draw a best-fit line.
(c)(i) [1] From your graph, determine F0, the value of F when d = 0.0 cm.
(c)(ii) [2] Calculate the weight WR of the metre rule, using the equation WR = 2 × F0. Give WR to a suitable number of significant figures for this experiment.
(d) [1] A student correctly plots your data points on another sheet of graph paper. State and explain whether his best-fit line is likely to be the same as yours. Justify your answer with reference to the plots.
(e) [1] Another student, carrying out the same experiment, is not sure if some of his values of F are correct. Suggest one improvement to the procedure which would help him to obtain more reliable F values.
-- mark scheme --
(a)(i) [1] B1: F = 0.90 (N) (accept 0.9)
(a)(ii) [1] B1: any reliable method e.g. equal distances between rule and bench in at least two places, line up with a named horizontal surface, use of a set-square between stand and rule
(b) [4] B1: axes labelled with quantity and unit / appropriate scales (plots occupy at least half the grid and scales start at 0,0) | B1: all plots correct to half a small square | B1: precise plots | B1: well-judged line AND thin line
(c)(i) [1] B1: F0 correct from graph (about 0.60 N, accept 0.50 to 0.70)
(c)(ii) [2] C1: WR = 2 × F0 correctly evaluated (ecf from (c)(i)); expected about 1.2, range 1.0 to 1.4 | A1: 2 or 3 significant figures and unit (N)
(d) [1] B1: statement matching plotted points (e.g. similar/not identical) AND explanation referring to the line and scatter of the data
(e) [1] B1: repeat all readings and take an average
```
changed: mass 200 g -> 150 g; d values 10.0, 30.0, 50.0, 70.0, 90.0 cm -> 20.0, 40.0, 60.0, 80.0, 95.0 cm; F values -> 0.90 (scale reading), 1.20, 1.50, 1.80, 2.05 N; (a)(i) reading 0.75 N -> 0.90 N; F0 about 0.60 N (accept 0.50 to 0.70), WR about 1.2 N (range 1.0 to 1.4)
notes: pictures: 1 redrawn, 1 described in words

### numbers p6-63 (applicable: True, control right: True, 14 calls, $0.798)
**Original**
```
A student is determining the weight of a load using a balancing method.

Fig. 1.1 shows the apparatus. It is not drawn to scale.
[figure] Side view (not to scale). A metre rule rests horizontally on a triangular pivot standing on a bench (horizontal line). A dashed vertical line passes through the
(a) [0] The student places the metre rule on the pivot and adjusts its position so that the metre rule is as near as possible to being balanced. He records the scale reading of the metre rule at the point where the rule balances on the pivot.

scale reading = 50.2 cm

He places a 2.00 N load P on the metre rule so that its centre is exactly at the 20.0 cm mark on the rule.
(a)(i) [1] Use this information to determine the distance x.

x = ............ cm
(a)(ii) [2] Explain how you would ensure that the centre of the load P is exactly at the 20.0 cm mark on the rule. You may draw a diagram.
(b) [1] The student places a load Q on the metre rule and adjusts its position so that the metre rule is as near as possible to being balanced.

He measures the distance y between the centre of load Q and the pivot.

y = 15.3 cm

Calculate the weight W of load Q using the equation W = kx/y, where k = 2.00 N.

W = ............
(c) [1] The student repeats the procedure using a different, suitably chosen, distance x.

Suggest a suitable distance x.

x = ............ cm
(d) [2] The student calculates a new value of W.

W = 4.04 N

Suggest two reasons why the values determined for W may not be the same.
1. ............
2. ............
(e) [2] Calculate the average WAV of the values for W, the weight of load Q. Give your answer to a suitable number of significant figures for this experiment.

WAV = ............ N
-- mark scheme --
(a)(i) [1] x = 30.2(cm)
(a)(ii) [2] Measure width w of load | Place w/2 either side of desired position | OR draw centre line on load / find centre (of mass) of load and mark side of rule in desired position | OR take readings on both sides of the load and find the mean
(b) [1] W = 3.95 (N)
(c) [1] new x at least 5 cm different from original and in the range 10 cm-45 cm
(d) [2] two from: | difficult to judge the best position of 'almost balanced' | is the centre of mass of the ruler exactly over the pivot / has the ruler slipped on the pivot? | the load(s) obscure the scale | the position of the centre of the load(s) is difficult to judge
(e) [2] 3.995 or 4 seen | 2 or 3 significant figures (whatever the answer)
```
**Variant 1: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
A student is determining the weight of a load using a balancing method. Fig. 1 shows the apparatus. It is not drawn to scale.
[figure] Side view (not to scale). A metre rule rests horizontally on a triangular pivot standing on a bench (horizontal line). A dashed vertical line passes through the
(a) [0] The student places the metre rule on the pivot and adjusts its position so that the metre rule is as near as possible to being balanced. He records the scale reading of the metre rule at the point where the rule balances on the pivot.

scale reading = 56.4 cm

He places a 2.00 N load P on the metre rule so that its centre is exactly at the 24.0 cm mark on the rule.
(a)(i) [1] Use this information to determine the distance x.
(a)(ii) [2] Explain how you would ensure that the centre of the load P is exactly at the 24.0 cm mark on the rule. You may draw a diagram.
(b) [1] The student places a load Q on the metre rule and adjusts its position so that the metre rule is as near as possible to being balanced.

He measures the distance y between the centre of load Q and the pivot.

y = 9.9 cm

Calculate the weight W of load Q using the equation W = kx/y, where k = 2.00 N.
(c) [1] The student repeats the procedure using a different, suitably chosen, distance x.

Suggest a suitable distance x.
(d) [2] The student calculates a new value of W.

W = 6.20 N

Suggest two reasons why the values determined for W may not be the same.
1. ............
2. ............
(e) [2] Calculate the average WAV of the values for W, the weight of load Q. Give your answer to a suitable number of significant figures for this experiment.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: x = 32.4 (cm)
(a)(ii) [2] B1: measure the width w of the load (or find its centre) / draw a centre line on the load | B1: place w/2 either side of the 24.0 cm mark / line the centre mark up with the 24.0 cm mark / OR take readings at both sides of the load and find the mean (accept any other sensible method of locating the centre exactly at the mark)
(b) [1] A1: W = 6.5 (N) or 6.55 (N) (2.00 × 32.4 / 9.9 = 6.5454 N; accept 6.545 or 6.55 or 6.5, i.e. 2 to 4 s.f.; not 1 s.f.; unit N required; ecf from (a)(i))
(c) [1] B1: new x at least 5 cm different from 32.4 cm and in the range 10 cm to 45 cm
(d) [2] B1: any one from: difficult to judge the best position of 'almost balanced' / is the centre of mass of the ruler exactly over the pivot / has the ruler slipped on the pivot? / the load(s) obscure the scale / the position of the centre of the load(s) is difficult to judge | B1: a second different reason from the list above
(e) [2] C1: average of the two W values calculated correctly, e.g. (6.545 + 6.20)/2 = 6.37 (6.3727) seen (ecf from (b): 6.35 if 6.5 is used; 6.375 if 6.55 is used) | A1: answer given to 2 or 3 significant figures, e.g. 6.4 or 6.37 (ecf from (b): 6.4 or 6.35 if 6.5 used; 6.4 or 6.38 if 6.55 used); not 1 s.f. or 4+ s.f.
```
changed: scale reading 50.2 cm -> 56.4 cm; position of load P 20.0 cm -> 24.0 cm; x answer 30.2 cm -> 32.4 cm; y 15.3 cm -> 9.9 cm; W first 3.95 N -> 6.55 N; second W 4.04 N -> 6.20 N (suggested 2.35 N replaced as unrealistic against 6.55 N); average W -> 6.37 N (6.4 N to 2 s.f.); range check for part (c) uses x = 32.4 cm
notes: the original's picture is printed unchanged; check: the mark scheme was corrected after review ((b) W = 6.55 N is wrong: 2.00 × 32.4 / 9.9 = 6.545 (6.5 to 2 s.f.), so 6.55 and 'accept 6.545' are inconsistent with...); check: the mark scheme was corrected after review ((b) 2.00 × 32.4 / 9.9 = 6.545, so the scheme's 'W = 6.5 (N)' as the main answer is inconsistent with the worked value...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer's slip: using the unrounded W = 64.8/9.9 = 6.545454 N gives (6.545454 + 6.20)/2 = 6.3727, so the scheme's 6.3727 is correct...)
**Variant 2: OK** (solver: uncertain, blind score 8/9)
**Rewritten**
```
A student is determining the weight of a load using a balancing method. Fig. 1 shows the apparatus. It is not drawn to scale.
[figure] Side view (not to scale). A metre rule rests horizontally on a triangular pivot standing on a bench (horizontal line). A dashed vertical line passes through the
(a) [0] The student places the metre rule on the pivot and adjusts its position so that the metre rule is as near as possible to being balanced. He records the scale reading of the metre rule at the point where the rule balances on the pivot.

scale reading = 60.5 cm

He places a 2.00 N load P on the metre rule so that its centre is exactly at the 32.0 cm mark on the rule.
(a)(i) [1] Use this information to determine the distance x.
(a)(ii) [2] Explain how you would ensure that the centre of the load P is exactly at the 32.0 cm mark on the rule. You may draw a diagram.
(b) [1] The student places a load Q on the metre rule and adjusts its position so that the metre rule is as near as possible to being balanced.

He measures the distance y between the centre of load Q and the pivot.

y = 24.1 cm

Calculate the weight W of load Q using the equation W = kx/y, where k = 2.00 N.
(c) [1] The student repeats the procedure using a different, suitably chosen, distance x.

Suggest a suitable distance x.
(d) [2] The student calculates a new value of W.

W = 2.52 N

Suggest two reasons why the values determined for W may not be the same.
1. ............
2. ............
(e) [2] Calculate the average WAV of the values for W, the weight of load Q. Give your answer to a suitable number of significant figures for this experiment.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: x = 28.5 (cm)
(a)(ii) [2] B1: measure the width w of the load (or find its centre) / draw a centre line on the load | B1: place w/2 either side of the 32.0 cm mark / line the centre mark up with the 32.0 cm mark / OR take readings at both sides of the load and find the mean (accept any other sensible method of locating the centre exactly at the mark)
(b) [1] A1: W = 2.37 (N) (accept 2.4 or 2.365)
(c) [1] B1: new x at least 5 cm different from 28.5 cm and in the range 10 cm to 45 cm
(d) [2] B1: any one from: difficult to judge the best position of 'almost balanced' / is the centre of mass of the ruler exactly over the pivot / has the ruler slipped on the pivot? / the load(s) obscure the scale / the position of the centre of the load(s) is difficult to judge | B1: a second different reason from the list above
(e) [2] C1: 2.44 (or 2.443) seen | A1: answer given to 2 or 3 significant figures (2.4 or 2.44) (whatever the answer)
```
changed: scale reading 50.2 cm -> 60.5 cm; position of load P 20.0 cm -> 32.0 cm; x answer 30.2 cm -> 28.5 cm; y 15.3 cm -> 24.1 cm; W first 3.95 N -> 2.37 N; second W 4.04 N -> 2.52 N (suggested 5.76 N replaced as it would not agree with 2.37 N); average W -> 2.44 N (2.4 N to 2 s.f.); range check for part (c) uses x = 28.5 cm
notes: the original's picture is printed unchanged; check: the solver also lost marks on part (e) of the ORIGINAL, so this is not held against the variant: please check that part; check: the mark scheme was corrected after review ((b) W = 2.37 N is wrong: 2.00 × 28.5 / 24.1 = 2.365 (2.4 to 2 s.f.), so 2.37 should be 2.37 only if rounded from...); check: the mark scheme was corrected after review ((b) 2.00 × 28.5 / 24.1 = 2.365 (2.37 to 3 s.f.), which is correct. (e) (2.365 + 2.52)/2 = 2.4425, so '2.44 (or 2.443)'...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme is correct: x = 60.5 − 32.0 = 28.5 cm, W = 2.00 × 28.5 / 24.1 = 2.365 N (2.37 N), and the average is (2.365 + 2.52)/2 = 2.44 N...)

### numbers p6-75 (applicable: True, control right: True, 20 calls, $1.753)
**Original**
```
The IGCSE class is carrying out a moments experiment by balancing a metre rule on a small pivot.
weight of P/N | weight of Q/N | x/ | y/
2.0 | 5.0 | 39.0 | 15.5
[figure] A horizontal metre rule resting on a triangular pivot. Load P is a small block on the left of the pivot at distance x from the pivot. Load Q is a larger block o
(a) [1] A student has a small pivot and a metre rule. Explain briefly how the student finds the position of the centre of mass of the metre rule.
(b) [1] The student finds that the centre of mass is not in the middle of the rule but at the 50.2 cm mark. Explain what the student could do to prevent this from affecting her results.
(c) [0] The student places the metre rule on a pivot so that it balances. She places a load P on one side of the metre rule at a distance x from the pivot. She places another load Q on the metre rule and adjusts the position of the load Q so that the rule balances, as shown in Fig. 1.1. The load Q is a distance y from the pivot. The readings are shown in Table 1.1.
(c)(i) [1] Complete the column headings in the table.
(c)(ii) [1] Calculate the clockwise moment and the anticlockwise moment using the equation moment of a force = force × perpendicular distance to the pivot.
(d) [1] In practice, it is difficult to adjust the loads to make the rule balance exactly. Explain briefly how you would reduce the uncertainty in the position of Q required for exact balance.
-- mark scheme --
(a) [1] rule balanced and pivot at centre of mass
(b) [1] EITHER take readings from 50.2 cm mark | OR add mass/weight/load | OR place pivot at 50.2 cm mark
(c)(i) [1] cm, cm
(c)(ii) [1] clockwise 77.5 (or 78) (N cm) | anticlockwise 78 (N cm)
(d) [1] EITHER repeats | OR estimate between two best positions that almost balance but tip opposite sides o.w.t.t.e | OR suitable method to locate centre of mass Q
```
**Variant 1: FAILED: part (c)(i) asks the student to complete Table 1, but the table has no empty cells; write the Table 1 heading '/' as 'quantity / unit' (numbers only in the cells)** (solver: n/a)
**Rewritten**
```
The IGCSE class is carrying out a moments experiment by balancing a metre rule on a small pivot.
weight of P / N | weight of Q / N |  /  |  / 
2.5 | 6.0 | 49.0 | 20.4
[figure] A horizontal metre rule resting on a triangular pivot. Load P is a small block on the left of the pivot at distance x from the pivot. Load Q is a larger block o
(a) [1] A student has a small pivot and a metre rule. Explain briefly how the student finds the position of the centre of mass of the metre rule.
(b) [1] The student finds that the centre of mass is not in the middle of the rule but at the 48.3 cm mark. Explain what the student could do to prevent this from affecting her results.
(c) [0] The student places the metre rule on a pivot so that it balances. She places a load P on one side of the metre rule at a distance x from the pivot. She places another load Q on the metre rule and adjusts the position of the load Q so that the rule balances, as shown in Fig. 1. The load Q is a distance y from the pivot. The readings are shown in Table 1.
(c)(i) [1] The headings for the last two columns of Table 1 have been left blank. Complete the column headings for the distances x and y by writing each quantity with its unit.
(c)(ii) [1] Calculate the clockwise moment and the anticlockwise moment using the equation moment of a force = force × perpendicular distance to the pivot.
(d) [1] In practice, it is difficult to adjust the loads to make the rule balance exactly. Explain briefly how you would reduce the uncertainty in the position of Q required for exact balance.
-- mark scheme --
(a) [1] B1 rule balanced and pivot at centre of mass
(b) [1] B1 EITHER take readings from 48.3 cm mark / OR add mass/weight/load / OR place pivot at 48.3 cm mark
(c) [0] 
(c)(i) [1] B1 x / cm, y / cm (units cm, cm)
(c)(ii) [1] B1 clockwise 122.4 (or 122) (N cm) / anticlockwise 122.5 (or 122) (N cm)
(d) [1] B1 EITHER repeats / OR estimate between two best positions that almost balance but tip opposite sides o.w.t.t.e / OR suitable method to locate centre of mass Q
```
changed: weight of P 2.0 N -> 2.5 N; weight of Q 5.0 N -> 6.0 N; x 39.0 cm -> 49.0 cm; y 15.5 cm -> 20.4 cm; centre of mass position 50.2 cm -> 48.3 cm; moments 78 / 77.5 N cm -> 122.5 / 122.4 N cm; x and y column headings in Table 1 are empty cells for the student to complete in (c)(i)
notes: the original's picture is printed unchanged
**Variant 2: FAILED: part (c)(i) asks the student to complete Table 1, but the table has no empty cells; write the Table 1 heading '/' as 'quantity / unit' (numbers only in the cells)** (solver: n/a)
**Rewritten**
```
The IGCSE class is carrying out a moments experiment by balancing a metre rule on a small pivot.
weight of P / N | weight of Q / N |  /  |  / 
2.2 | 4.0 | 19.0 | 10.5
[figure] A horizontal metre rule resting on a triangular pivot. Load P is a small block on the left of the pivot at distance x from the pivot. Load Q is a larger block o
(a) [1] A student has a small pivot and a metre rule. Explain briefly how the student finds the position of the centre of mass of the metre rule.
(b) [1] The student finds that the centre of mass is not in the middle of the rule but at the 47.6 cm mark. Explain what the student could do to prevent this from affecting her results.
(c) [0] The student places the metre rule on a pivot so that it balances. She places a load P on one side of the metre rule at a distance x from the pivot. She places another load Q on the metre rule and adjusts the position of the load Q so that the rule balances, as shown in Fig. 1. The load Q is a distance y from the pivot. The readings are shown in Table 1.
(c)(i) [1] Complete the last two column headings in Table 1 by writing the symbol and the unit for the distances x and y.
(c)(ii) [1] Calculate the clockwise moment and the anticlockwise moment using the equation moment of a force = force × perpendicular distance to the pivot.
(d) [1] In practice, it is difficult to adjust the loads to make the rule balance exactly. Explain briefly how you would reduce the uncertainty in the position of Q required for exact balance.
-- mark scheme --
(a) [1] B1 rule balanced and pivot at centre of mass
(b) [1] B1 EITHER take readings from 47.6 cm mark / OR add mass/weight/load / OR place pivot at 47.6 cm mark
(c) [0] 
(c)(i) [1] B1 x / cm, y / cm (accept cm, cm)
(c)(ii) [1] B1 clockwise 42 (N cm) / anticlockwise 41.8 (or 42) (N cm)
(d) [1] B1 EITHER repeats / OR estimate between two best positions that almost balance but tip opposite sides o.w.t.t.e / OR suitable method to locate centre of mass Q
```
changed: weight of P 2.0 N -> 2.2 N; weight of Q 5.0 N -> 4.0 N; x 39.0 cm -> 19.0 cm; y 15.5 cm -> 10.5 cm; centre of mass position 50.2 cm -> 47.6 cm; moments 77.5 / 78 N cm -> 42 / 41.8 N cm; Table 1: the last two heading cells are left empty for the student to complete in (c)(i); the other headings are in 'quantity / unit' form with numbers only in the data cells; figures list left empty because the picture (Fig. 1) is printed unchanged
notes: the original's picture is printed unchanged
**Variant 3: OK** (solver: concern, blind score 5/5)
**Rewritten**
```
The IGCSE class is carrying out a moments experiment by balancing a metre rule on a small pivot. The readings are shown in Table 1.
quantity | unit | reading
weight of P | N | 0.5
weight of Q | N | 4.0
x |  | 52.0
y |  | 6.5
[figure] A horizontal metre rule resting on a triangular pivot. Load P is a small block on the left of the pivot at distance x from the pivot. Load Q is a larger block o
(a) [1] A student has a small pivot and a metre rule. Explain briefly how the student finds the position of the centre of mass of the metre rule.
(b) [1] The student finds that the centre of mass is not in the middle of the rule but at the 55.2 cm mark. Explain what the student could do to prevent this from affecting her results.
(c) [0] The student places the metre rule on a pivot so that it balances. She places a load P on one side of the metre rule at a distance x from the pivot. She places another load Q on the metre rule and adjusts the position of the load Q so that the rule balances, as shown in Fig. 1. The load Q is a distance y from the pivot. The readings are shown in Table 1.
(c)(i) [1] Complete the unit column in Table 1 for x and y.
(c)(ii) [1] Calculate the clockwise moment and the anticlockwise moment using the equation moment of a force = force × perpendicular distance to the pivot.
(d) [1] In practice, it is difficult to adjust the loads to make the rule balance exactly. Explain briefly how you would reduce the uncertainty in the position of Q required for exact balance.
-- mark scheme --
(a) [1] B1 rule balanced and pivot at centre of mass
(b) [1] B1 EITHER take readings from 55.2 cm mark OR add mass/weight/load OR place pivot at 55.2 cm mark
(c) [0] 
(c)(i) [1] B1 cm, cm (for x and y)
(c)(ii) [1] B1 clockwise 26 (N cm) (4.0 × 6.5) and anticlockwise 26 (N cm) (0.5 × 52.0)
(d) [1] B1 EITHER repeats OR estimate between two best positions that almost balance but tip opposite sides o.w.t.t.e OR suitable method to locate centre of mass Q
```
changed: weight of P 2.0 N -> 0.5 N; weight of Q 5.0 N -> 4.0 N; x 39.0 cm -> 52.0 cm; y 15.5 cm -> 6.5 cm; centre of mass mark 50.2 cm -> 55.2 cm; moments 77.5/78 N cm -> 26 N cm; Table 1 laid out with a blank unit column for x and y so (c)(i) has cells to complete
notes: check: corrected after the checks found: part (c)(i) asks the student to complete Table 1, but the table has no empty cells; the original's picture is printed unchanged; check: the solver raised a concern: Table 1 gives no units for x and y, and part (c)(ii) does not say which moment is clockwise, though from Fig. 1 P (left) gives the anticlockwise moment and Q (right) the clockwise moment. Also, the...; check: Table is now laid out as rows with a unit column, but the task is the same. Variant 1 values balance exactly (26 N cm each), so the clockwise and anticlockwise moments are equal.
**Variant 4: FAILED: part (c)(i) asks the student to complete Table 1, but the table has no empty cells; write the Table 1 heading '/' as 'quantity / unit' (numbers only in the cells)** (solver: n/a)
**Rewritten**
```
The IGCSE class is carrying out a moments experiment by balancing a metre rule on a small pivot. The readings are shown in Table 1. The third and fourth column headings are left blank for you to complete.
weight of P / N | weight of Q / N |  /  |  / 
2.5 | 3.2 | 26.0 | 20.3
[figure] A horizontal metre rule resting on a triangular pivot. Load P is a small block on the left of the pivot at distance x from the pivot. Load Q is a larger block o
(a) [1] A student has a small pivot and a metre rule. Explain briefly how the student finds the position of the centre of mass of the metre rule.
(b) [1] The student finds that the centre of mass is not in the middle of the rule but at the 44.8 cm mark. Explain what the student could do to prevent this from affecting her results.
(c) [0] The student places the metre rule on a pivot so that it balances. She places a load P on one side of the metre rule at a distance x from the pivot. She places another load Q on the metre rule and adjusts the position of the load Q so that the rule balances, as shown in Fig. 1. The load Q is a distance y from the pivot. The readings are shown in Table 1.
(c)(i) [1] The third column of Table 1 is for the distance x and the fourth column is for the distance y. Complete the column headings in Table 1.
(c)(ii) [1] Calculate the clockwise moment and the anticlockwise moment using the equation moment of a force = force × perpendicular distance to the pivot.
(d) [1] In practice, it is difficult to adjust the loads to make the rule balance exactly. Explain briefly how you would reduce the uncertainty in the position of Q required for exact balance.
-- mark scheme --
(a) [1] B1 rule balanced and pivot at centre of mass
(b) [1] B1 EITHER take readings from 44.8 cm mark OR add mass/weight/load OR place pivot at 44.8 cm mark
(c) [0] 
(c)(i) [1] B1 x / cm, y / cm (cm, cm for x and y)
(c)(ii) [1] B1 clockwise 65 (or 64.96) (N cm) (3.2 × 20.3) and anticlockwise 65 (N cm) (2.5 × 26.0)
(d) [1] B1 EITHER repeats OR estimate between two best positions that almost balance but tip opposite sides o.w.t.t.e OR suitable method to locate centre of mass Q
```
changed: weight of P 2.0 N -> 2.5 N; weight of Q 5.0 N -> 3.2 N; x 39.0 cm -> 26.0 cm; y 15.5 cm -> 20.3 cm; centre of mass mark 50.2 cm -> 44.8 cm; moments 77.5/78 N cm -> 65 N cm; third and fourth column headings of Table 1 left as empty cells so that (c)(i) can be completed
notes: the original's picture is printed unchanged
**Variant 5: OK** (solver: concern, blind score 5/5)
**Rewritten**
```
The IGCSE class is carrying out a moments experiment by balancing a metre rule on a small pivot. The readings are shown in Table 1.
weight of P / N | weight of Q / N | x / /  | y / / 
3.6 | 7.0 | 48.0 | 24.6
[figure] A horizontal metre rule resting on a triangular pivot. Load P is a small block on the left of the pivot at distance x from the pivot. Load Q is a larger block o
(a) [1] A student has a small pivot and a metre rule. Explain briefly how the student finds the position of the centre of mass of the metre rule.
(b) [1] The student finds that the centre of mass is not in the middle of the rule but at the 56.4 cm mark. Explain what the student could do to prevent this from affecting her results.
(c) [0] The student places the metre rule on a pivot so that it balances. She places a load P on one side of the metre rule at a distance x from the pivot. She places another load Q on the metre rule and adjusts the position of the load Q so that the rule balances, as shown in Fig. 1. The load Q is a distance y from the pivot. The readings are shown in Table 1.
(c)(i) [1] Complete the column headings for x and y in Table 1 by writing the correct unit for each.
(c)(ii) [1] Calculate the clockwise moment and the anticlockwise moment using the equation moment of a force = force × perpendicular distance to the pivot.
(d) [1] In practice, it is difficult to adjust the loads to make the rule balance exactly. Explain briefly how you would reduce the uncertainty in the position of Q required for exact balance.
-- mark scheme --
(a) [1] B1 rule balanced and pivot at centre of mass
(b) [1] B1 EITHER take readings from 56.4 cm mark OR add mass/weight/load OR place pivot at 56.4 cm mark
(c) [0] 
(c)(i) [1] B1 cm, cm (for x and y)
(c)(ii) [1] B1 clockwise moment (Q, right of pivot) = 7.0 × 24.6 = 172.2 N cm (accept 172) AND anticlockwise moment (P, left of pivot) = 3.6 × 48.0 = 172.8 N cm (accept 173). Both values needed with correct unit N cm. Accept N m values 1.722 and 1.728 (or 1.72 and 1.73). Ignore the unit only if given consistently in the answer line.
(d) [1] B1 EITHER repeat the balancing and take an average OR find the two closest positions of Q that almost balance but tip to opposite sides and estimate the position between them o.w.t.t.e
```
changed: weight of P 2.0 N -> 3.6 N; weight of Q 5.0 N -> 7.0 N; x 39.0 cm -> 48.0 cm; y 15.5 cm -> 24.6 cm; centre of mass mark 50.2 cm -> 56.4 cm; moments 77.5/78 N cm -> 172/173 N cm; part (c)(i) now asks for the units to be written on a line, because the table has no empty cells; figure removed from the data because the original picture is printed unchanged
notes: check: corrected after the checks found: part (c)(i) asks the student to complete Table 1, but the table has no empty cells; the original's picture is printed unchanged; check: the solver raised a concern: The units for x and y are missing from Table 1 and the figure does not show scale, so cm is inferred. Also, part (c)(ii) asks for both moments but gives only 1 mark.; check: Moments are 172.2 and 172.8 N cm, close enough to count as balanced, like the original. The (c)(i) wording is slightly more explicit about writing units.; check: the mark scheme was corrected after review ((c)(ii) The anticlockwise moment 3.6 × 48.0 = 172.8 N cm rounds to 173, which is correct. The clockwise moment 7.0 ×...); check: the mark scheme was corrected after review (Arithmetic is correct (7.0 × 24.6 = 172.2; 3.6 × 48.0 = 172.8), but the rounding is wrong: 172.8 rounds to 173 and...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The values are correct (7.0×24.6=172.2 N cm and 3.6×48.0=172.8 N cm, with the N m equivalents and roundings), and the unit wording only...)

### numbers p6-91 (applicable: False, control right: None, 1 calls, $0.047)
**Original**
```
The IGCSE class is investigating pressure.

A student places a rectangular block on a sheet of paper on the bench and draws the outline.

Fig. 5.1 shows the outline.
[figure] A rectangle (outline of the block). Length x is marked with a double-headed arrow above the rectangle (horizontal). Width y is marked with a double-headed arrow
[figure] A forcemeter (spring balance) hanging vertically, labelled 'forcemeter' with N at the top. Scale runs from 0 at the top to 10 at the bottom, with tick marks in 
(a)(i) [1] On Fig. 5.1, measure the length x of the block.
(a)(ii) [1] On Fig. 5.1, measure the width y of the block.
(b) [0] Fig. 5.2 shows the block being weighed using a forcemeter.
(b)(i) [1] Using Fig. 5.2, write down the weight W of the block.
(b)(ii) [1] Calculate the pressure P that the block exerts on the bench. Use the equation P = W/A where A is the area of the block in contact with the bench (A = xy).
(c) [1] The value calculated for P is slightly too small.

Suggest one practical source of inaccuracy that would account for this.
-- mark scheme --
(a)(i) [1] x = 7.0 cm / 70 mm unit needed, accept 6.95 to 7.0 cm
(a)(ii) [1] y = 3.3 cm / 33 mm unit needed, c.a.o., accept 3.30 cm
(b)(i) [1] 6.5(N) ignore unit
(b)(ii) [1] 0.28 N/cm^2 (0.0028 N/mm^2, 2800 N/m^2 or Pa) e.c.f. unit needed, ignore significant figures
(c) [1] any one from: outline is larger than block / thickness of pencil line | zero error on forcemeter | precision with which the ruler can be read | precision of forcemeter / large gaps on scale | block not of uniform thickness/length
```
Not applicable: The block outline is a kept picture that code prints unchanged, so the lengths x = 7.0 cm and y = 3.3 cm read from it cannot be changed, and the answers to (a)(i) and (a)(ii) would stay the same as th

### numbers p6-109 (applicable: True, control right: True, 13 calls, $1.404)
**Original**
```
Some students are investigating how the volume of water affects the rate at which water in a beaker cools.

They are using the apparatus shown in Fig. 2.1.
 | beaker A with 200 cm^3 of water | beaker B with 100 cm^3 of water
t/ | θA/ | θB/
0 |  | 
 | 85.0 | 86.0
 | 83.0 | 83.0
 | 81.5 | 80.5
 | 80.0 | 78.0
 | 78.5 | 76.0
 | 77.5 | 74.5
[figure] Two sets of apparatus on a bench. Thermometer A is held by a clamp on a stand with its bulb in beaker A. Thermometer B is held by a clamp on a stand with its bu
(a)(i) [1] 200 cm^3 of hot water is poured into beaker A and the initial temperature rises to the value shown on thermometer A in Fig. 2.1.

In the first row of Table 2.1, record this temperature θA for time t = 0.

100 cm^3 of hot water is poured into beaker B. The temperature rises to the value shown on thermometer B in Fig. 2.1.

In the first row of the table, record this temperature θB for time t = 0.
(a)(ii) [2] The temperatures θA and θB of the water in each experiment at times t = 30 s, 60 s, 90 s, 120 s, 150 s and 180 s are shown in the table.

Complete the headings and the time column in the table.
(b) [1] Describe one precaution which should be taken to ensure that the temperature readings in the experiment are as accurate as possible.
(c) [2] Write a conclusion stating how the volume of water in the beaker affects the rate of cooling of the water. Justify your answer by reference to the results.
(d)(i) [1] Using the results for 100 cm^3 of water, calculate the average rate of cooling x1 for the first 90 s of the experiment. Use the readings from the table and the equation

x1 = (θ0 − θ90)/t,

where t = 90 s and θ0 and θ90 are the temperatures at time 0 and at time 90 s.
Include the unit for the rate of cooling.
(d)(ii) [1] Using the results for 100 cm^3 of water, calculate the average rate of cooling x2 in the last 90 s of the experiment. Use the readings from the table and the equation

x2 = (θ90 − θ180)/t,

where t = 90 s and θ90 and θ180 are the temperatures at time 90 s and at time 180 s.
Include the unit for the rate of cooling.
(e) [1] A student suggests that it is important that the experiments with the two volumes of water should have the same starting temperatures.

State whether your values for x1 and x2 support this suggestion. Justify your statement with reference to your results.

statement
justification
(f) [2] Another student plans to investigate whether more thermal energy is lost from the water surface than from the sides of the beakers.

Describe an experiment that could be done to investigate this.

You may draw a diagram to help your description.
-- mark scheme --
(a)(i) [1] θ for beaker A = 87(.0)(°C) and θ for beaker B = 89(.0)(°C)
(a)(ii) [2] s, °C, °C all correct | 30, 60, 90, 120, 150, 180
(b) [1] one precaution e.g.: read at 90° (to scale) / perpendicularly, stir (before reading) / wait until reading stops rising (at start)
(c) [2] conclusion matching results | justification matching conclusion with correct mention of comparative temperature change over 0 to 180 s
(d)(i) [1] unit °C / s
(d)(ii) [1] x1 = 0.094 / ecf and x2 = 0.067
(e) [1] statement matching results with results used in explanation and reference to different (starting) temperatures for x1 and x2
(f) [2] experiment with lid and no insulation | experiment with insulation and no lid
```
**Variant 1: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
Some students are investigating how the volume of water affects the rate at which water in a beaker cools. Beaker A contains 200 cm^{3} of water and beaker B contains 100 cm^{3} of water. Thermometer A is clamped with its bulb in beaker A and thermometer B is clamped with its bulb in beaker B. The scales of the two thermometers are shown in Fig. 1 (thermometer A) and Fig. 2 (thermometer B). Table 1 shows the temperatures θA and θB of the water in beakers A and B at the times shown.
t / s | θA / °C | θB / °C
 |  | 
 | 92.0 | 92.0
 | 89.5 | 88.0
 | 87.5 | 84.5
 | 85.5 | 82.0
 | 84.0 | 79.5
 | 82.5 | 77.0
[figure] thermometer scale 80 to 100 °C, numbered every 10, 10 small divisions per numbered one, showing 95
[figure] thermometer scale 80 to 100 °C, numbered every 10, 10 small divisions per numbered one, showing 97
(a)(i) [1] 200 cm^{3} of hot water is poured into beaker A and the initial temperature rises to the value shown on thermometer A in Fig. 1. In the first row of Table 1, record this temperature θA for time t = 0. 100 cm^{3} of hot water is poured into beaker B. The temperature rises to the value shown on thermometer B in Fig. 2. In the first row of the table, record this temperature θB for time t = 0.
(a)(ii) [2] The temperatures θA and θB of the water in each experiment at times t = 30 s, 60 s, 90 s, 120 s, 150 s and 180 s are shown in the table. Complete the time column in the table.
(b) [1] Describe one precaution which should be taken to ensure that the temperature readings in the experiment are as accurate as possible.
(c) [2] Write a conclusion stating how the volume of water in the beaker affects the rate of cooling of the water. Justify your answer by reference to the results.
(d)(i) [1] Using the results for 100 cm^{3} of water, calculate the average rate of cooling x1 for the first 90 s of the experiment. Use the readings from the table and the equation x1 = (θ0 − θ90)/t, where t = 90 s and θ0 and θ90 are the temperatures at time 0 and at time 90 s. Include the unit for the rate of cooling.
(d)(ii) [1] Using the results for 100 cm^{3} of water, calculate the average rate of cooling x2 in the last 90 s of the experiment. Use the readings from the table and the equation x2 = (θ90 − θ180)/t, where t = 90 s and θ90 and θ180 are the temperatures at time 90 s and at time 180 s. Include the unit for the rate of cooling.
(e) [1] A student suggests that it is important that the experiments with the two volumes of water should have the same starting temperatures. State whether your values for x1 and x2 support this suggestion. Justify your statement with reference to your results.
(f) [2] Another student plans to investigate whether more thermal energy is lost from the water surface than from the sides of the beakers. Describe an experiment that could be done to investigate this. You may draw a diagram to help your description.
-- mark scheme --
(a)(i) [1] B1: θ for beaker A = 95(.0)(°C) and θ for beaker B = 97(.0)(°C)
(a)(ii) [2] B1: t = 30, 60 and 90 entered against the 92.0/92.0, 89.5/88.0 and 87.5/84.5 rows (second, third and fourth rows), in that order (accept 30 s, 60 s, 90 s) | B1: t = 120, 150 and 180 entered against the 85.5/82.0, 84.0/79.5 and 82.5/77.0 rows (fifth, sixth and seventh rows), in that order (t = 0 belongs in the first row; do not penalise units omitted as the column heading gives t / s)
(b) [1] B1: one precaution e.g. read the thermometer at 90° to the scale / perpendicularly, OR stir (before reading), OR wait until the reading stops rising (at the start)
(c) [2] B1: conclusion matching results: the smaller volume (100 cm^{3}) cools faster / the larger volume (200 cm^{3}) cools more slowly | B1: justification matching conclusion with comparative temperature change over 0 to 180 s: A falls by 12.5 °C (95.0 to 82.5) but B falls by 20.0 °C (97.0 to 77.0)
(d)(i) [1] x1 = 0.139 °C/s (accept 0.14; unit °C/s or °C s^-1 required; allow 0.1389)
(d)(ii) [1] x2 = 0.083 °C/s (accept 0.0833; unit °C/s or °C s^-1 required; ecf from the θ readings used)
(e) [1] B1: statement: yes, supports the suggestion, because x1 (0.139) is larger than x2 (0.083) for the same water, so the rate of cooling depends on the (starting) temperature / the water was at different temperatures for x1 and x2 (ecf)
(f) [2] B1: experiment with a lid on the beaker and no insulation on the sides (same volume and starting temperature of water, compare temperature fall in the same time) | B1: experiment with insulation on the sides and no lid (compare the two temperature falls to see which loses more thermal energy)
```
changed: θA at t = 0: 87.0 -> 95.0 °C; θB at t = 0: 89.0 -> 97.0 °C; θA values: 85.0, 83.0, 81.5, 80.0, 78.5, 77.5 -> 92.0, 89.5, 87.5, 85.5, 84.0, 82.5 °C; θB values: 86.0, 83.0, 80.5, 78.0, 76.0, 74.5 -> 92.0, 88.0, 84.5, 82.0, 79.5, 77.0 °C; x1: 0.094 -> 0.139 °C / s; x2: 0.067 -> 0.083 °C / s; thermometer readings (Fig. 1 and Fig. 2) changed to 95 and 97 °C; the apparatus photograph is replaced by the two thermometer scales; Table 1 headings now written as 'quantity / unit' (t / s, θA / °C, θB / °C), so (a)(ii) now asks only for the time column, marked as two points of three values each
notes: check: corrected after the checks found: write the Table 1 heading 'θA /' as 'quantity / unit' (numbers only in the cells); check: skills or steps differ from the original (Part (a)(ii) no longer asks students to complete the column headings (only the time column), so one skill is lost. The thermometers also...); check: the mark scheme was corrected after review ((d)(i) the mark scheme gives x1 = 0.139, but with θ0 = 97.0 and θ90 = 84.5 the answer is 12.5/90 = 0.139, which is...); check: the mark scheme was corrected after review ((d)(i) x1 = 0.139 is wrong: θ0 = 97.0 and θ90 = 84.5 give 12.5/90 = 0.139, which is correct, so no fault there. (d)(ii)...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no actual error, and the scheme's values check out: x1 = (97.0 − 84.5)/90 = 0.139 °C/s, x2 = (84.5 − 77.0)/90 = 0.0833...)
**Variant 2: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
Some students are investigating how the volume of water affects the rate at which water in a beaker cools. Beaker A contains 200 cm^{3} of water and beaker B contains 100 cm^{3} of water. Thermometer A is clamped with its bulb in beaker A and thermometer B is clamped with its bulb in beaker B. The scales of the two thermometers are shown in Fig. 1 (thermometer A) and Fig. 2 (thermometer B). Table 1 shows the temperatures θA and θB of the water in beakers A and B at the times shown.
t / s | θA / °C | θB / °C
0 |  | 
 | 95.0 | 89.0
 | 92.5 | 85.5
 | 90.5 | 82.0
 | 88.5 | 79.5
 | 87.0 | 77.0
 | 85.5 | 74.0
[figure] thermometer scale 80 to 100 °C, numbered every 10, 10 small divisions per numbered one, showing 98
[figure] thermometer scale 80 to 100 °C, numbered every 10, 10 small divisions per numbered one, showing 94
(a)(i) [1] 200 cm^{3} of hot water is poured into beaker A and the initial temperature rises to the value shown on thermometer A in Fig. 1. In the first row of Table 1, record this temperature θA for time t = 0. 100 cm^{3} of hot water is poured into beaker B. The temperature rises to the value shown on thermometer B in Fig. 2. In the first row of the table, record this temperature θB for time t = 0.
(a)(ii) [2] The temperatures θA and θB of the water in each experiment at times t = 30 s, 60 s, 90 s, 120 s, 150 s and 180 s are shown in the table. Complete the time column in the table.
(b) [1] Describe one precaution which should be taken to ensure that the temperature readings in the experiment are as accurate as possible.
(c) [2] Write a conclusion stating how the volume of water in the beaker affects the rate of cooling of the water. Justify your answer by reference to the results.
(d)(i) [1] Using the results for 100 cm^{3} of water, calculate the average rate of cooling x1 for the first 90 s of the experiment. Use the readings from the table and the equation x1 = (θ0 − θ90)/t, where t = 90 s and θ0 and θ90 are the temperatures at time 0 and at time 90 s. Include the unit for the rate of cooling.
(d)(ii) [1] Using the results for 100 cm^{3} of water, calculate the average rate of cooling x2 in the last 90 s of the experiment. Use the readings from the table and the equation x2 = (θ90 − θ180)/t, where t = 90 s and θ90 and θ180 are the temperatures at time 90 s and at time 180 s. Include the unit for the rate of cooling.
(e) [1] A student suggests that it is important that the experiments with the two volumes of water should have the same starting temperatures. State whether your values for x1 and x2 support this suggestion. Justify your statement with reference to your results.
(f) [2] Another student plans to investigate whether more thermal energy is lost from the water surface than from the sides of the beakers. Describe an experiment that could be done to investigate this. You may draw a diagram to help your description.
-- mark scheme --
(a)(i) [1] B1: θ for beaker A = 98(.0)(°C) and θ for beaker B = 94(.0)(°C)
(a)(ii) [2] B1: 30, 60, 90 entered in the correct rows | B1: 120, 150, 180 entered in the correct rows
(b) [1] B1: one precaution e.g. read the thermometer at 90° to the scale / perpendicularly, OR stir (before reading), OR wait until the reading stops rising (at the start)
(c) [2] B1: conclusion matching results: the smaller volume (100 cm^{3}) cools faster / the larger volume (200 cm^{3}) cools more slowly | B1: justification matching conclusion with comparative temperature change over 0 to 180 s: A falls by 12.5 °C (98.0 to 85.5) but B falls by 20.0 °C (94.0 to 74.0)
(d)(i) [1] B1: x1 = 0.13 (0.133) with unit °C / s (accept °C s^{-1})
(d)(ii) [1] B1: x1 = 0.13 (0.133) (ecf) and x2 = 0.089 (0.0889) (°C / s)
(e) [1] B1: statement: yes, supports the suggestion, because x1 (0.13) and x2 (0.089) are different for the same water, so the rate of cooling depends on the (starting) temperature / the water was at different temperatures for x1 and x2 (ecf)
(f) [2] B1: experiment with a lid on the beaker and no insulation on the sides (same volume and starting temperature of water, compare temperature fall in the same time) | B1: experiment with insulation on the sides and no lid (compare the two temperature falls to see which loses more thermal energy)
```
changed: θA at t = 0: 87.0 -> 98.0 °C; θB at t = 0: 89.0 -> 94.0 °C; θA values: 85.0, 83.0, 81.5, 80.0, 78.5, 77.5 -> 95.0, 92.5, 90.5, 88.5, 87.0, 85.5 °C; θB values: 86.0, 83.0, 80.5, 78.0, 76.0, 74.5 -> 89.0, 85.5, 82.0, 79.5, 77.0, 74.0 °C; x1: 0.094 -> 0.13 °C / s (0.133); x2: 0.067 -> 0.089 °C / s; thermometer readings (Fig. 1 and Fig. 2) changed to 98 and 94 °C; the apparatus photograph is replaced by the two thermometer scales; Table 1 headings now written as 'quantity / unit' (t / s, θA / °C, θB / °C) and the t = 0 cell is filled in; (a)(ii) now asks only for the time column to be completed, with the 2 marks given for the times; (c) and (d)(i) mark points recalculated from the table with the first-row readings 98.0 and 94.0 °C
notes: check: corrected after the checks found: write the Table 1 heading 'θA /' as 'quantity / unit' (numbers only in the cells); check: skills or steps differ from the original (Part (a)(ii) no longer asks students to complete the column headings (only the time column), so one skill is lost. The table is also given...)

### numbers p6-132 (applicable: True, control right: True, 6 calls, $0.445)
**Original**
```
The class is investigating the cooling of water.
[figure] A beaker containing water (labelled 'water') with a thermometer standing at an angle, bulb at the bottom of the beaker and the stem leaning up and to the right 
(a) [0] A student pours 100 cm^3 of hot water into a beaker. He places a thermometer in the water. Fig. 2.1 shows the thermometer.
(a)(i) [1] Record the temperature θH of the hot water as shown on the thermometer in Fig. 2.1.
(a)(ii) [1] State one precaution that you would take to ensure that the temperature reading for the hot water is as reliable as possible.
(b) [1] The student adds 50 cm^3 of cold water to the hot water. He records the temperature θ1.
θ1 = 71 °C
Calculate the decrease in temperature θA using the equation θA = (θH − θ1).
(c) [1] The student adds a further 100 cm^3 of cold water to the water in the beaker. He records the temperature θ2.
θ2 = 57 °C
Calculate the decrease in temperature θB using the equation θB = (θ1 − θ2).
(d) [2] Suggest two factors, other than the volume and temperature of the cold water added, that affect the decrease in temperature of the hot water.
(e) [2] Describe briefly how a measuring cylinder is read to obtain an accurate value for the volume of water. You may draw a diagram.
-- mark scheme --
(a)(i) [1] θH = 92 (°C)
(a)(ii) [1] any one from: wait for thermometer reading to stop rising; perpendicular viewing of scale; stirring; thermometer bulb in middle of water/not touching beaker
(b) [1] θA = 21 (°C) allow ecf from (i)
(c) [1] θB = 14, correct unit seen, °C or deg C NOT C° or °C (misplaced), and not contradicted
(d) [2] any two from: room temperature/other environmental statement; initial hot water temperature; heat loss to surroundings/evaporation/conduction through sides of beaker; time delays in adding water
(e) [2] perpendicular viewing/eye level with meniscus | reading to bottom of meniscus
```
**Variant 1: OK** (solver: agree, blind score 8/8)
**Rewritten**
```
The class is investigating the cooling of water.
[figure] thermometer scale -10 to 110 °C, numbered every 10, 5 small divisions per numbered one, showing 78
(a) [0] A student pours 147 cm^{3} of hot water into a beaker. He places a thermometer in the water. Fig. 1 shows the thermometer.
(a)(i) [1] Record the temperature θ_{H} of the hot water as shown on the thermometer in Fig. 1.
(a)(ii) [1] State one precaution that you would take to ensure that the temperature reading for the hot water is as reliable as possible.
(b) [1] The student adds 31 cm^{3} of cold water to the hot water. He records the temperature θ_{1}.
θ_{1} = 62 °C
Calculate the decrease in temperature θ_{A} using the equation θ_{A} = (θ_{H} − θ_{1}).
(c) [1] The student adds a further 88 cm^{3} of cold water to the water in the beaker. He records the temperature θ_{2}.
θ_{2} = 51 °C
Calculate the decrease in temperature θ_{B} using the equation θ_{B} = (θ_{1} − θ_{2}).
(d) [2] Suggest two factors, other than the volume and temperature of the cold water added, that affect the decrease in temperature of the hot water.
(e) [2] Describe briefly how a measuring cylinder is read to obtain an accurate value for the volume of water. You may draw a diagram.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: θ_{H} = 78 (°C)
(a)(ii) [1] B1: any one from: wait for thermometer reading to stop rising; perpendicular viewing of scale; stirring; thermometer bulb in middle of water / not touching beaker
(b) [1] A1: θ_{A} = 16 (°C), allow ecf from (a)(i)
(c) [1] A1: θ_{B} = 11, correct unit seen, °C or deg C, NOT C° or °C (misplaced), and not contradicted
(d) [2] B1: any one from: room temperature / other environmental statement; initial hot water temperature; heat loss to surroundings / evaporation / conduction through sides of beaker; time delays in adding water | B1: a second different factor from the same list
(e) [2] B1: perpendicular viewing / eye level with meniscus | B1: reading to bottom of meniscus
```
changed: hot water volume 100 cm^3 -> 147 cm^3; first cold water volume 50 cm^3 -> 31 cm^3; second cold water volume 100 cm^3 -> 88 cm^3; θ_H reading 92 °C -> 78 °C; θ1 71 °C -> 62 °C; θ2 57 °C -> 51 °C; answers: θA 21 -> 16, θB 14 -> 11
notes: check: The thermometer reading of 78 is described only in text, so the figure itself must show 78. The original had a tilted thermometer with a different scale presentation, but the skill is the same.
**Variant 2: OK** (solver: concern, blind score 8/8)
**Rewritten**
```
The class is investigating the cooling of water.
[figure] thermometer scale -10 to 110 °C, numbered every 10, 5 small divisions per numbered one, showing 82
(a) [0] A student pours 149 cm^{3} of hot water into a beaker. He places a thermometer in the water. Fig. 1 shows the thermometer.
(a)(i) [1] Record the temperature θ_{H} of the hot water as shown on the thermometer in Fig. 1.
(a)(ii) [1] State one precaution that you would take to ensure that the temperature reading for the hot water is as reliable as possible.
(b) [1] The student adds 25 cm^{3} of cold water to the hot water. He records the temperature θ_{1}.
θ_{1} = 58 °C
Calculate the decrease in temperature θ_{A} using the equation θ_{A} = (θ_{H} − θ_{1}).
(c) [1] The student adds a further 35 cm^{3} of cold water to the water in the beaker. He records the temperature θ_{2}.
θ_{2} = 46 °C
Calculate the decrease in temperature θ_{B} using the equation θ_{B} = (θ_{1} − θ_{2}).
(d) [2] Suggest two factors, other than the volume and temperature of the cold water added, that affect the decrease in temperature of the hot water.
(e) [2] Describe briefly how a measuring cylinder is read to obtain an accurate value for the volume of water. You may draw a diagram.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: θ_{H} = 82 (°C)
(a)(ii) [1] B1: any one from: wait for thermometer reading to stop rising; perpendicular viewing of scale; stirring; thermometer bulb in middle of water / not touching beaker
(b) [1] A1: θ_{A} = 24 (°C), allow ecf from (a)(i)
(c) [1] A1: θ_{B} = 12, correct unit seen, °C or deg C, NOT C° or °C (misplaced), and not contradicted
(d) [2] B1: any one from: room temperature / other environmental statement; initial hot water temperature; heat loss to surroundings / evaporation / conduction through sides of beaker; time delays in adding water | B1: a second different factor from the same list
(e) [2] B1: perpendicular viewing / eye level with meniscus | B1: reading to bottom of meniscus
```
changed: hot water volume 100 cm^3 -> 149 cm^3; first cold water volume 50 cm^3 -> 25 cm^3; second cold water volume 100 cm^3 -> 35 cm^3; θ_H reading 92 °C -> 82 °C; θ1 71 °C -> 58 °C; θ2 57 °C -> 46 °C; answers: θA 21 -> 24, θB 14 -> 12
notes: check: the solver raised a concern: Fig. 1 scale as described has 5 small divisions per 10 °C (2 °C each), so a reading of 82 is consistent; otherwise no real problem.; check: The thermometer figure must show 82. Otherwise the question is the same as the original.

### numbers p6-157 (applicable: False, control right: None, 1 calls, $0.009)
**Original**
```
A student determines the focal length of a converging lens.
She uses the apparatus shown in Fig. 3.1.
[figure] Side-view diagram of an optical bench. At left, a lamp with an illuminated triangle (a slit in a vertical card). In the middle, a lens on a holder. At right, a 
[figure] Same arrangement as Fig. 3.1, but the lens is now much closer to the screen. The distance v between the lens and the screen is marked with an arrow. The height 
[figure] Full-size upright triangle with its height h_O marked by a double-headed arrow at its left.
[figure] Full-size small inverted triangle (the image) with its height h_I marked by a double-headed arrow at its right.
(a) [0] Method 1
The student sets the distance U between the illuminated triangle and the lens.
She moves the screen until a sharp image of the triangle is seen on the screen.
(a)(i) [1] On Fig. 3.1, measure the distance u between the illuminated triangle and the lens.
u =
On Fig. 3.1, measure the distance v between the lens and the screen.
v =
(a)(ii) [1] Fig. 3.1 is drawn to 1/5th scale.

Calculate the actual distance U between the illuminated triangle and the lens in the experiment.
U =

Calculate the actual distance V between the lens and the screen in the experiment.
V =
(a)(iii) [1] Calculate a value f1 for the focal length of the lens. Use the equation
f1 = UV / (U + V).
f1 =
(a)(iv) [1] Briefly describe a technique to obtain an image on the screen that is as sharp as possible in this experiment.
(b) [0] Method 2
The student keeps the screen in the same position.

She moves the lens closer to the screen, as shown in Fig. 3.2, until another sharp image of the triangle is seen on the screen.
(b)(i) [1] Measure the distance v between the lens and the screen as indicated in Fig. 3.2.
v =

Fig. 3.2 is drawn to 1/5th scale.

Calculate the actual distance V between the lens and the screen in the experiment.
V =
(b)(ii) [1] The illuminated triangle and its image are shown full size in Fig. 3.3 and Fig. 3.4.

Measure h_O, the height of the illuminated triangle, as shown in Fig. 3.3.
h_O =

Measure h_I, the height of the image on the screen, as shown in Fig. 3.4.
h_I =
(b)(iii) [1] Calculate a value for the magnification M using the equation M = h_I / h_O.
M =
(b)(iv) [1] Calculate a second value f2 for the focal length of the lens using the equation f2 = V / (M + 1) and the value of V from (b)(i).
f2 =
(c) [1] State one precaution the student must take to ensure that the measurements of U and V in this experiment are as reliable as possible.
(d)(i) [1] Explain why Method 2 is likely to produce a less accurate value for the focal length than Method 1.
(d)(ii) [1] Suggest one improvement to make Method 2 more accurate.
-- mark scheme --
(a)(i) [1] u = 4.0 (cm) and v = 8.6 (cm)
(a)(ii) [1] U = 20.0 (cm) and V = 43.0 (cm)
(a)(iii) [1] f1 = 13.7 and unit
(a)(iv) [1] move screen backwards and forwards / slowly
(b)(i) [1] v = 3.5 (cm) and V = 17.5 (cm)
(b)(ii) [1] h_O = 2.0 (cm) and h_I = 0.8 (cm)
(b)(iii) [1] M = 0.4 and no unit
(b)(iv) [1] f2 = 12.5 (cm)
(c) [1] any one from: | mark position of lens on holder | clamp rule / place rule on bench | ensure screen, lens and object all perpendicular | view scale perpendicularly
(d)(i) [1] difficult to measure height of image (accurately) as image is small
(d)(ii) [1] use larger object / graph paper on screen OR mark top and bottom of image and measure later
```
Not applicable: The question depends on the student measuring distances and heights directly from scale diagrams (u, v, h_O and h_I), so without the pictures those parts could only be given as stated values, which wo

### numbers p6-164 (applicable: False, control right: None, 1 calls, $0.070)
**Original**
```
A student is investigating the image produced by a converging lens.

She is using the apparatus shown in Fig. 3.1.
u/cm | h_I/cm | N
20.0 |  | 
30.0 | 1.5 | 0.93
40.0 | 0.9 | 1.6
50.0 | 0.6 | 2.3
60.0 | 0.5 | 2.8
[figure] Apparatus on a bench line: an illuminated object (lamp behind a card with a hole) at the left, a lens on a stand in the middle, and a screen on a stand at the r
[figure] Full-size card (grey rectangle) with a white upright triangular hole. Dashed lines from the apex and from the base of the triangle to a double-headed arrow on t
[figure] Screen (grey rectangle) showing a large white inverted triangle image. Dashed lines from the top edge and from the bottom apex to a double-headed arrow on the r
(a) [1] The illuminated object consists of a triangular-shaped hole in a piece of card. Fig. 3.2 shows, full size, the illuminated object. Measure and record the height h_o of the triangular-shaped hole.
h_o = ........ cm
(b) [0] The distance u between the triangular object and the centre of the lens is set to 20.0 cm. The screen is moved until a focused image of the illuminated object is seen, as shown in Fig. 3.3.

The student repeats the procedure for u values of 30.0 cm, 40.0 cm, 50.0 cm and 60.0 cm. Her results are shown in Table 3.1.
(b)(i) [1] Measure and record in the first row of Table 3.1, the height h_I of the image.
(b)(ii) [1] Calculate, and record in the table, a value N using your measurements for h_o and h_I and the equation N = h_o / h_I.
(c) [4] Plot a graph of u/cm (y-axis) against N (x-axis). You do not have to start your graph at the origin (0, 0).
(d) [2] Determine the gradient G of the graph.
Show clearly on the graph how you obtained the necessary information.
G = ........
(e) [2] Describe one difficulty that might be experienced when measuring the height of the image h_I. Suggest an improvement to the apparatus to overcome this difficulty.
difficulty ........
improvement ........
-- mark scheme --
(a) [1] h_o = 1.4 (cm)
(b)(i) [1] h_I = 4.5 (cm)
(b)(ii) [1] N = 0.31 / ecf
(c) [4] axes labelled correct orientation, with quantity and unit | appropriate scales (plots occupying at least 1/2 grid) | plots all correct to 1/2 small square and precise plots | well judged line and thin line
(d) [2] G in range 14.0 to 17.0 | triangle method seen on graph occupying at least half line
(e) [2] any inherent difficulty e.g. hand / ruler in way of image OR screen can move (when measuring) | matching improvement to apparatus e.g. use translucent screen and view from behind OR fix ruler / grid to screen OR clamp screen in place
```
Not applicable: Parts (a), (b)(i) and (b)(ii) depend on measuring h_o and h_I from the printed pictures, which cannot change, so those answers (1.4, 4.5, 0.31) cannot differ and the picture would no longer fit the da

### numbers p6-171 (applicable: True, control right: False, 14 calls, $0.707)
**Original**
```
The class is investigating images formed on a screen using a lens.

Fig. 3.1 shows the apparatus.
[figure] Apparatus on a bench: an illuminated object (a lamp on a stand with an upright object screen/slide in front of it) at the left, a lens on a holder in the middle
(a) [1] The lens has a focal length of 15.0 cm.

Suggest a suitable distance D between the illuminated object and the screen in order to form a clearly focused image on the screen.

D =
(b) [1] The student places the lens as shown in the diagram a distance u from the object. She then moves the screen until she obtains a clearly focused image on the screen.

It is difficult to decide on the exact position of the screen that gives the best image.

Explain how you would find the best position for the screen as reliably as possible.
(c) [2] Another student uses a different lens and obtains these readings:

u = 15.0 cm
v = 29.7 cm

Calculate the focal length f of the lens using the equation f = uv/(u + v).

Include the unit and give your answer to a suitable number of significant figures.

f =
(d) [1] Suggest one difference that you would expect to see in this experiment between the appearance of the object and the image.
(e) [3] Which of the following procedures, A–F, are sensible for this experiment?
Circle one or more of the letters.

A Carry out the experiment in a darkened room.
B Close one eye when taking readings.
C Draw thin lines.
D Fix the rule in position on the bench.
E Make sure the pins are at least 5 cm apart.
F Repeat the experiment using different values of u and determine an average value for f.
-- mark scheme --
(a) [1] 50 – 200 cm inclusive
(b) [1] move (the screen) slowly/carefully back and forth until the best position is found
(c) [2] 9.966/9.97/10 cm | answer to 2/3 significant figures (regardless of value – even if incorrect)
(d) [1] upside down/magnified/fainter/coloured
(e) [3] A, D, F
```
**Variant 1: OK** (solver: uncertain, blind score 6/8)
**Rewritten**
```
The class is investigating images formed on a screen using a lens.

Fig. 1 shows the apparatus.
[figure] Apparatus on a bench: an illuminated object (a lamp on a stand with an upright object screen/slide in front of it) at the left, a lens on a holder in the middle
(a) [1] The lens has a focal length of 12.0 cm.

Suggest a suitable distance D between the illuminated object and the screen in order to form a clearly focused image on the screen.
(b) [1] The student places the lens as shown in the diagram a distance u from the object. She then moves the screen until she obtains a clearly focused image on the screen.

It is difficult to decide on the exact position of the screen that gives the best image.

Explain how you would find the best position for the screen as reliably as possible.
(c) [2] Another student uses a different lens and obtains these readings:

u = 12.0 cm
v = 17.8 cm

Calculate the focal length f of the lens using the equation f = uv/(u + v).

Include the unit and give your answer to a suitable number of significant figures.
(d) [1] Suggest one difference that you would expect to see in this experiment between the appearance of the object and the image.
(e) [3] Which of the following procedures, A–F, are sensible for this experiment?
Circle one or more of the letters.

A Carry out the experiment in a darkened room.
B Close one eye when taking readings.
C Draw thin lines.
D Fix the rule in position on the bench.
E Make sure the pins are at least 3 cm apart.
F Repeat the experiment using different values of u and determine an average value for f.
-- mark scheme --
(a) [1] B1: any value from 60 cm to 200 cm inclusive (the distance must be greater than 4f = 48 cm)
(b) [1] B1: move (the screen) slowly/carefully back and forth until the best position is found
(c) [2] Correct substitution and evaluation: f = (12.0 × 17.8)/(12.0 + 17.8) = 213.6/29.8 = 7.168 cm; accept 7.17 or 7.2 (cm) | Unit cm given AND answer given to 2 or 3 significant figures (i.e. 7.2 or 7.17) (award for correct unit and s.f. consistent with the candidate's own value, ecf)
(d) [1] B1: upside down / magnified / fainter / coloured (edges)
(e) [3] B1: A | B1: D | B1: F (deduct a mark for each incorrect letter circled, minimum 0)
```
changed: focal length in (a) 15.0 cm -> 12.0 cm; u in (c) 15.0 cm -> 12.0 cm; v in (c) 29.7 cm -> 17.8 cm; pin separation in (e) 5 cm -> 3 cm; acceptable range for D now 60-200 cm; answer f about 9.97 cm -> 7.17 cm
notes: the original's picture is printed unchanged; check: The original mark scheme accepts 9.966/9.97/10 cm. In this variant the working is right, but the (e) scheme adds a 'deduct a mark for each incorrect letter' rule that the original lacks.; check: the mark scheme was corrected after review ((c) f = 12.0×17.8/29.8 = 7.168 cm is correct, but the scheme says '7.17 or 7.2 cm', which is fine. No error found in...)
**Variant 2: OK** (solver: uncertain, blind score 6/8)
**Rewritten**
```
The class is investigating images formed on a screen using a lens.

Fig. 1 shows the apparatus.
[figure] Apparatus on a bench: an illuminated object (a lamp on a stand with an upright object screen/slide in front of it) at the left, a lens on a holder in the middle
(a) [1] The lens has a focal length of 17.0 cm.

Suggest a suitable distance D between the illuminated object and the screen in order to form a clearly focused image on the screen.
(b) [1] The student places the lens as shown in the diagram a distance u from the object. She then moves the screen until she obtains a clearly focused image on the screen.

It is difficult to decide on the exact position of the screen that gives the best image.

Explain how you would find the best position for the screen as reliably as possible.
(c) [2] Another student uses a different lens and obtains these readings:

u = 18.0 cm
v = 34.2 cm

Calculate the focal length f of the lens using the equation f = uv/(u + v).

Include the unit and give your answer to a suitable number of significant figures.
(d) [1] Suggest one difference that you would expect to see in this experiment between the appearance of the object and the image.
(e) [3] Which of the following procedures, A–F, are sensible for this experiment?
Circle one or more of the letters.

A Carry out the experiment in a darkened room.
B Close one eye when taking readings.
C Draw thin lines.
D Fix the rule in position on the bench.
E Make sure the pins are at least 6 cm apart.
F Repeat the experiment using different values of u and determine an average value for f.
-- mark scheme --
(a) [1] B1: any value from 70 cm to 250 cm inclusive (the distance must be greater than 4f = 68 cm)
(b) [1] B1: move (the screen) slowly/carefully back and forth until the best position is found
(c) [2] C1/A1: f = uv/(u + v) = (18.0 × 34.2)/(18.0 + 34.2) = 615.6/52.2 = 11.79 cm (11.793 ) shown as working, leading to a value that rounds to 11.8 (accept 12) | B1: unit cm given and final answer given to 2 or 3 significant figures, i.e. 12 cm or 11.8 cm (ecf for a wrong value from a correct calculation method; do not award for 4 or more significant figures such as 11.79 cm in the final answer; ignore unrounded values in the working)
(d) [1] B1: upside down / magnified / fainter / coloured (edges)
(e) [3] B1: A | B1: D | B1: F (deduct a mark for each incorrect letter circled, minimum 0)
```
changed: focal length in (a) 15.0 cm -> 17.0 cm; u in (c) 15.0 cm -> 18.0 cm; v in (c) 29.7 cm -> 34.2 cm; pin separation in (e) 5 cm -> 6 cm; acceptable range for D now 70-250 cm; answer f about 9.97 cm -> 11.79 cm (11.8 cm)
notes: the original's picture is printed unchanged; check: corrected after the checks found: the blind solver lost marks on calculation part (c) ((c): Unit and sig figs mark earned, but the value 8.60 cm is wrong against the scheme's 8.599 which...; check: u = 18.0 cm is greater than f = 17.0 cm, but (c) uses a different lens so the data are consistent. Same skills and steps.; check: the mark scheme was corrected after review ((c) f = 18.0×34.2/52.2 = 615.6/52.2 = 11.79 cm, which is correct. No error found.); check: the mark scheme was corrected after review ((c) 615.6/52.2 = 11.793, which is correct. However, 'accept unrounded 11.79 or 11.793' contradicts the s.f. rule; this...)

### numbers p6-182 (applicable: False, control right: None, 1 calls, $0.068)
**Original**
```
Some students are determining the focal length of a converging lens by two different methods.

They are using the apparatus shown in Fig. 2.1.
[figure] Side-view diagram of apparatus on a bench: lamp with illuminated triangle at left, lens on a holder, and screen at right. The distance u between the illuminated
[figure] Small upright triangle with a vertical double-headed arrow from apex to base labelled h_o.
[figure] Large inverted triangle (apex down) with a vertical double-headed arrow labelled h_I from the base to the apex.
[figure] Scale diagram of the apparatus on a bench: lamp with illuminated triangle at left, lens in the middle (dashed vertical line through the lens), screen at right. 
(a) [0] A student sets the distance u between the illuminated triangle and the lens to 20.0 cm. She moves the screen until a sharp image of the triangle is seen on the screen.
(a)(i) [2] Measure h_o, the height of the illuminated triangle, as shown in Fig. 2.2. h_o = ... Measure h_I, the height of the image on the screen, as shown in Fig. 2.3. h_I = ...
(a)(ii) [1] Calculate a value M for the magnification, using the equation M = h_I / h_o. M = ...
(a)(iii) [2] Calculate a value for the focal length f_1 of the lens, using the equation f_1 = uM / (M + 1), where u = 20.0 cm. f_1 = ...
(a)(iv) [2] Describe one difficulty that might be experienced when measuring the height of the image. Suggest an improvement to the apparatus to overcome this. difficulty ... improvement ...
(b) [0] The student adjusts the position of the lens so that u = 40.0 cm.

She moves the screen until a sharp image of the triangle is again seen on the screen. Fig. 2.4 is a scale diagram showing her result.
(b)(i) [1] On Fig. 2.4, measure the distance between the lens and the screen. distance = ... Fig. 2.4 is drawn to 1/5th scale. Determine the actual distance v between the lens and the screen in the experiment. v = ...
(b)(ii) [2] Calculate a second value f_2 for the focal length of the lens, using the equation f_2 = uv / (u + v), where u = 40.0 cm. f_2 = ... The student suggests that f_1 and f_2 should be equal. State whether the results support this suggestion. Justify your statement with reference to the results.
(c) [1] State one precaution, not included in your answer to (a)(iv), that you would take to make the experiment reliable.
-- mark scheme --
(a)(i) [2] h_o = 1.5 (cm) | h_I = 4.0 (cm) (the 0 in 4.0 is underlined, i.e. must be given to 1 d.p.)
(a)(ii) [1] M = 2.7 (or ecf) and no unit for M
(a)(iii) [2] Answer given to 2/3 sig figs and with appropriate unit | Value given for f_1 rounds to 14.5 or 14.6 (cm)
(a)(iv) [2] any appropriate difficulty: e.g. hand/ruler in way of image | matching improvement: e.g. use translucent screen and view from behind; use transparent ruler; fix ruler/grid to screen
(b)(i) [1] distance present, and v = 25(.0) (cm)
(b)(ii) [2] f_2 present (expect 15.4 (cm)) and statement matching results | justification matching correct statement ('within limits of experimental accuracy' / owtte)
(c) [1] any suitable precaution: e.g. dark room/bright light; (centre of) lens and object same height (above bench); lens/object/screen perpendicular (any one will suffice); ruler fixed/placed on bench; mark centre of lens on holder; repeat with different values of u/different sizes of object
```
Not applicable: The heights h_o and h_I and the screen distance in Fig. 2.4 are measured from the unchanged pictures, so the magnification M = 2.7 and the measured distance cannot be changed. The required 10% differe

### numbers p6-200 (applicable: True, control right: True, 12 calls, $1.050)
**Original**
```
The IGCSE class is determining the focal length of a lens.

The apparatus is shown in Fig. 5.1.

A student places the lens a distance u = 25.0 cm from an illuminated object of height 1.5 cm. She moves the screen until a sharply focused image of the object is seen on the screen.

She measures the height h of the image on the screen. She calculates 1/h.

She repeats the procedure using a range of u values. Her results are shown in Table 5.1.
u/cm | h/cm | 1/h / (1/cm)
25.0 | 2.2 | 0.45
30.0 | 1.5 | 0.67
35.0 | 1.1 | 0.91
40.0 | 0.9 | 1.1
45.0 | 0.8 | 1.3
[figure] Apparatus on a bench: an illuminated object (a lamp with a vertical object slide) at the left, a lens on a stand to its right, and a screen at the far right. Th
[figure] Blank graph grid for plotting u/cm (y-axis) against 1/h / (1/cm) (x-axis), with fine small squares and darker lines every 10 small squares.
(a) [5] Plot a graph of u/cm (y-axis) against 1/h / (1/cm) (x-axis). You do not need to begin the axes at the origin (0,0).
(b) [2] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c) [2] Calculate the focal length f of the lens, using the equation f = G/1.5 cm. Give your answer to a suitable number of significant figures for this experiment.
(d) [2] State two precautions that you would take in this experiment in order to obtain reliable results.
-- mark scheme --
(a) [5] axes correctly labelled | suitable scales (at least half the grid used) | all plots correct to 1/2 small square | good line judgement | thin continuous line and fine plots
(b) [2] triangle method used and shown | using at least half of line
(c) [2] f = 14.0 – 16.0 (cm) | f to 2 or 3 significant figures with unit
(d) [2] any two from: darkened room / brighter lamp / no other lights | (centre of) lens and object same vertical height from bench | mark block at centre of lens | clamp rule or place on bench | lens, object and screen are vertical / perpendicular to bench | repeat the measurements | move the screen backwards and forwards (to get sharpest image)
```
**Variant 1: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
The IGCSE class is determining the focal length of a lens. The apparatus is shown in Fig. 2. A student places the lens a distance u = 20.0 cm from an illuminated object of height 1.2 cm. She moves the screen until a sharply focused image of the object is seen on the screen. She measures the height h of the image on the screen. She calculates 1/h. She repeats the procedure using a range of u values. Her results are shown in Table 1.
u / cm | h / cm | 1/h / (1/cm)
20.0 | 2.8 | 0.36
24.0 | 1.7 | 0.59
28.0 | 1.2 | 0.83
32.0 | 0.93 | 1.08
36.0 | 0.76 | 1.32
[figure] blank graph grid for the student to plot on
[figure] Apparatus on a bench: an illuminated object (a lamp with a vertical object slide) at the left, a lens on a stand to its right, and a screen at the far right. Th
(a) [5] Plot a graph of u / cm (y-axis) against 1/h / (1/cm) (x-axis) on Fig. 1. You do not need to begin the axes at the origin (0,0).
(b) [2] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c) [2] Calculate the focal length f of the lens, using the equation f = G/1.2 cm. Give your answer to a suitable number of significant figures for this experiment.
(d) [2] State two precautions that you would take in this experiment in order to obtain reliable results.
-- mark scheme --
(a) [5] B1 axes correctly labelled with quantity and unit | B1 suitable scales (at least half the grid used in each direction) | B1 all plots correct to 1/2 small square | B1 good line judgement (best-fit straight line) | B1 thin continuous line and fine plots
(b) [2] M1 triangle method used and shown on the graph, using at least half of the line | A1 gradient G = 16.0 to 17.5 (e.g. 16.7 cm^{2} from the points (0.36, 20.0) and (1.32, 36.0))
(c) [2] A1 f = 13.0 to 15.0 cm (13.9 cm for G = 16.7, ecf from (b)) | A1 f given to 2 or 3 significant figures with unit
(d) [2] B1 any one from: darkened room / brighter lamp / no other lights / (centre of) lens and object at same height above the bench / mark block at centre of lens / clamp rule or place on bench / lens, object and screen vertical or perpendicular to bench / repeat the measurements / move the screen backwards and forwards (to get the sharpest image) | B1 a second different precaution from the same list
```
changed: object height 1.5 cm -> 1.2 cm; first u 25.0 cm -> 20.0 cm; other u values changed to 24.0, 28.0, 32.0, 36.0 cm; h values changed to 2.8, 1.7, 1.2, 0.93, 0.76 cm (focal length about 14 cm); 1/h values changed to 0.36, 0.59, 0.83, 1.08, 1.32; equation in (c) f = G/1.5 cm -> f = G/1.2 cm; answers: G about 16.7 cm^{2}, f about 13.9 cm
notes: pictures: 1 redrawn, 1 kept unchanged; check: the mark scheme was corrected after review (Gradient: (36.0-20.0)/(1.32-0.36)=16.0/0.96=16.67, so G=16.7 is right, but then f=G/1.2=13.9 is right. Checking the...)
**Variant 2: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
The IGCSE class is determining the focal length of a lens. The apparatus is shown in Fig. 2. A student places the lens a distance u = 21.0 cm from an illuminated object of height 2.0 cm. She moves the screen until a sharply focused image of the object is seen on the screen. She measures the height h of the image on the screen. She calculates 1/h. She repeats the procedure using a range of u values. Her results are shown in Table 1.
u / cm | h / cm | 1/h / (1/cm)
21.0 | 5.0 | 0.20
24.0 | 3.3 | 0.30
27.0 | 2.5 | 0.40
30.0 | 2.0 | 0.50
33.0 | 1.7 | 0.59
36.0 | 1.4 | 0.71
[figure] blank graph grid for the student to plot on
[figure] Apparatus on a bench: an illuminated object (a lamp with a vertical object slide) at the left, a lens on a stand to its right, and a screen at the far right. Th
(a) [5] Plot a graph of u / cm (y-axis) against 1/h / (1/cm) (x-axis) on Fig. 1. You do not need to begin the axes at the origin (0,0).
(b) [2] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c) [2] Calculate the focal length f of the lens, using the equation f = G/2.0 cm. Give your answer to a suitable number of significant figures for this experiment.
(d) [2] State two precautions that you would take in this experiment in order to obtain reliable results.
-- mark scheme --
(a) [5] B1 axes correctly labelled with quantity and unit | B1 suitable scales (at least half the grid used in each direction) | B1 all plots correct to 1/2 small square | B1 good line judgement (best-fit straight line) | B1 thin continuous line and fine plots
(b) [2] M1 triangle method used and shown on the graph, with the triangle covering at least half of the plotted line (for a line from 0.20 to 0.71 the base of the triangle is at least 0.26 in 1/h) | A1 gradient G = 28.0 to 31.5 cm^{2} (e.g. 29.4 cm^{2} from the points (0.20, 21.0) and (0.71, 36.0))
(c) [2] C1 f = G/2.0 evaluated using own G from (b), e.g. 29.4/2.0 = 14.7 cm (ecf from (b)); expected f is about 14.0 to 15.8 cm, matching G = 28.0 to 31.5 cm^2 | A1 f given to 2 or 3 significant figures with unit cm, e.g. 14.7 cm or 15 cm (ignore 1 s.f. or 4+ s.f.; no unit, no mark)
(d) [2] B1 any one from: darkened room / brighter lamp / no other lights / (centre of) lens and object at same height above the bench / mark block at centre of lens / clamp rule or place on bench / lens, object and screen vertical or perpendicular to bench / repeat the measurements / move the screen backwards and forwards (to get the sharpest image) | B1 a second different precaution from the same list
```
changed: object height 1.5 cm -> 2.0 cm; first u 25.0 cm -> 21.0 cm; u values changed to 21.0, 24.0, 27.0, 30.0, 33.0, 36.0 cm (an extra data point added at 33.0 cm, h = 1.7 cm, 1/h = 0.59, so the line is evenly covered); h values changed to 5.0, 3.3, 2.5, 2.0, 1.7, 1.4 cm (focal length about 15 cm); 1/h values changed to 0.20, 0.30, 0.40, 0.50, 0.59, 0.71; equation in (c) f = G/1.5 cm -> f = G/2.0 cm; mark scheme (b) made explicit that the triangle must have a base of at least 0.26 in 1/h; answers: G about 29.4 cm^{2}, f about 14.7 cm
notes: pictures: 1 redrawn, 1 kept unchanged; check: corrected after the checks found: the blind solver lost marks on calculation part (b) ((b): Triangle uses less than half the line (0.20 to 0.50 of range 0.20 to 0.71), so the M1 is not earned...; check: Six data points instead of five, a slightly more demanding plot; otherwise equivalent.; check: the mark scheme was corrected after review (Gradient from (0.20, 21.0) and (0.71, 36.0): 15.0/0.51 = 29.4, correct. The base of 'at least 0.26' is half of 0.51...)

### numbers p6-221 (applicable: True, control right: True, 14 calls, $1.120)
**Original**
```
A student determines the resistance of a resistance wire.

She uses the circuit shown in Fig. 2.1.
l/cm | V/ | R/
20.0 | 0.60 | 
40.0 | 1.10 | 1.96
60.0 | 1.71 | 3.05
80.0 | 2.30 | 4.11
100.0 | 2.78 | 4.96
[figure] Circuit diagram: power supply and switch in series with an ammeter (A) and a resistance wire. P is at the left end of the wire. A sliding contact C touches the 
[figure] Analogue ammeter dial with scale 0 to 1.0 in 0.2 steps (0, 0.2, 0.4, 0.6, 0.8, 1.0) and small subdivisions. The pointer is just to the right of the 0.6 mark... 
(a) [2] She measures the current I in the circuit. Write down the current reading shown in Fig. 2.2.
(b) [0] She places the sliding contact C at a distance l = 20.0 cm from P.

She records the potential difference V across the length l of the resistance wire.

She repeats the procedure using l values of 40.0 cm, 60.0 cm, 80.0 cm and 100.0 cm.

The readings are shown in Table 2.1.
(b)(i) [2] Calculate, and record in Table 2.1, the resistance R of 20.0 cm of the resistance wire. Use the equation R = V/I.
(b)(ii) [1] Complete the column headings in Table 2.1.
(c) [0] Look carefully at the values of l and R in Table 2.1.
(c)(i) [1] Tick one box to show your conclusion from the results.
R is constant within the limits of experimental accuracy.
R is directly proportional to l within the limits of experimental accuracy.
R decreases as l increases.
There is no simple relationship between R and l.
(c)(ii) [1] Justify your conclusion by reference to the results.
(d)(i) [1] Use the values in Table 2.1 to estimate the potential difference Ve across 50.0 cm of the resistance wire.
(d)(ii) [2] Calculate the resistance of 50.0 cm of the resistance wire using the equation R = Ve/I.

Use the value of current I from part (a). Give your answer to a suitable number of significant figures for this experiment and include the unit.
(e) [1] In this type of experiment, it is sensible to keep the temperature of the resistance wire as close to room temperature as possible. Suggest one simple way to minimise the rise in temperature of the resistance wire.
-- mark scheme --
(a) [2] 0.56 | with correct unit A
(b)(i) [2] 1.07 / 1.1 | 2 or 3 significant figures
(b)(ii) [1] V, Ω
(c)(i) [1] 2nd box ticked
(c)(ii) [1] justification – only award if the 2nd box is ticked
(d)(i) [1] value approximately halfway between the 40 cm and 60 cm values
(d)(ii) [2] correct R value from candidate's value in (d)(i) | 2 or 3 significant figures
(e) [1] use a low(er) current / voltage / switch off between readings / add a resistor in series / use a thinner wire
```
**Variant 1: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
A student determines the resistance of a resistance wire. She uses the circuit shown in Fig. 1. The resistance wire is drawn as resistor W. P is at the left end of the wire. A sliding contact C touches the wire at a distance l from P. A voltmeter is connected between P and C, across length l of the wire.
l / cm | V / /  | R / / 
14.0 | 0.49 | 
34.0 | 1.19 | 1.70
54.0 | 1.89 | 2.70
74.0 | 2.59 | 3.70
94.0 | 3.29 | 4.70
[figure] circuit: supply battery, in series switch, ammeter, resistor W, voltmeter across W
(a) [2] She measures the current I in the circuit. The analogue ammeter has a scale from 0 to 1.0 A. The scale is numbered 0, 0.2, 0.4, 0.6, 0.8 and 1.0, with 10 small divisions between each pair of numbered marks. The pointer is on the fifth small division after the mark numbered 0.6. Write down the current reading shown on the ammeter.
(b) [0] She places the sliding contact C at a distance l = 14.0 cm from P.

She records the potential difference V across the length l of the resistance wire.

She repeats the procedure using l values of 34.0 cm, 54.0 cm, 74.0 cm and 94.0 cm.

The readings are shown in Table 1.
(b)(i) [2] Calculate, and record in Table 1, the resistance R of 14.0 cm of the resistance wire. Use the equation R = V / I.
(b)(ii) [1] Complete the column headings in Table 1.
(c) [0] Look carefully at the values of l and R in Table 1.
(c)(i) [1] Tick one box to show your conclusion from the results.

R is constant within the limits of experimental accuracy.
R is directly proportional to l within the limits of experimental accuracy.
R decreases as l increases.
There is no simple relationship between R and l.
(c)(ii) [1] Justify your conclusion by reference to the results.
(d)(i) [1] Use the values in Table 1 to estimate the potential difference Ve across 44.0 cm of the resistance wire.
(d)(ii) [2] Calculate the resistance of 44.0 cm of the resistance wire using the equation R = Ve / I.

Use the value of current I from (a). Give your answer to a suitable number of significant figures for this experiment and include the unit.
(e) [1] In this type of experiment, it is sensible to keep the temperature of the resistance wire as close to room temperature as possible. Suggest one simple way to minimise the rise in temperature of the resistance wire.
-- mark scheme --
(a) [2] B1: 0.70 (accept 0.7) | B1: correct unit A
(b) [0] 
(b)(i) [2] B1: 0.70 (ecf from the current in (a)) | B1: given to 2 or 3 significant figures
(b)(ii) [1] B1: V / V and R / Ω (both needed)
(c) [0] 
(c)(i) [1] B1: 2nd box ticked (R is directly proportional to l)
(c)(ii) [1] B1: R / l is constant (0.050 Ω/cm each time) OR R increases by the same amount for each equal increase in l. Only award if the 2nd box is ticked.
(d)(i) [1] B1: Ve = 1.54 V by interpolation between 1.19 V (34.0 cm) and 1.89 V (54.0 cm). Accept any value from 1.50 V to 1.58 V (the straight-line value 1.54 V and a smooth-curve value must both fall in this range). Value must be between 1.19 V and 1.89 V. Unit V required.
(d)(ii) [2] B1: R = Ve / I = 1.54 / 0.70 = 2.2 (ecf from the candidate's Ve in (d)(i) and the current in (a); accept 2.14 to 2.26 for Ve in the range 1.50 V to 1.58 V). Also accept 2.20. | B1: answer given to 2 or 3 significant figures (e.g. 2.2 or 2.20) AND unit Ω. Do not accept 1 s.f. or 4 or more s.f.
(e) [1] B1: switch off (the current) between readings OR use a low(er) current / p.d. (e.g. lower supply voltage or add a resistor in series, or use a rheostat to reduce the current) OR take readings quickly. Do NOT accept a thinner wire (this raises the resistance and the heating).
```
changed: current 0.56 A -> 0.70 A (dial description changed); l values 20.0, 40.0, 60.0, 80.0, 100.0 cm -> 14.0, 34.0, 54.0, 74.0, 94.0 cm; V values -> 0.49, 1.19, 1.89, 2.59, 3.29 V; R values -> 0.70, 1.70, 2.70, 3.70, 4.70 ohm; length in (d) 50.0 cm -> 44.0 cm; Ve = 1.54 V; R = 2.2 ohm
notes: pictures: 1 redrawn, 1 described in words; check: the solver raised a concern: In (c) the R values in Table 1 are not strictly proportional to l if the 14.0 cm value is taken as 0.70 Ω (R/l is constant at 0.050 Ω/cm, so it is proportional); the question is otherwise consistent...; check: The pointer description (fifth small division after 0.6) is clearer than the original's ambiguous dial, so the reading is now unambiguous.; check: the mark scheme was corrected after review (The current should be 0.70 A (0.6 + 5×0.02 = 0.70), and that part is right, but (d)(ii) is wrong: Ve = 1.54 V gives R =...); check: the mark scheme was corrected after review ((a) Pointer on the fifth small division after 0.6, with 10 divisions per 0.2 (0.02 each), gives 0.60+0.10=0.70 A, which...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The ammeter has 0.02 A per small division, so 0.6 + 5×0.02 = 0.70 A. This gives R = 0.49/0.70 = 0.70 Ω, matching the table, and Ve = 1.54 V...)
**Variant 2: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
A student determines the resistance of a resistance wire. She uses the circuit shown in Fig. 1. The resistance wire is drawn as resistor W. P is at the left end of the wire. A sliding contact C touches the wire at a distance l from P. A voltmeter is connected between P and C, across length l of the wire.
l / cm | V / /  | R / / 
16.0 | 0.58 | 
36.0 | 1.30 | 1.48
56.0 | 2.04 | 2.32
76.0 | 2.76 | 3.14
96.0 | 3.48 | 3.95
[figure] circuit: supply cell, in series switch, ammeter, resistor W, voltmeter across W
(a) [2] She measures the current I in the circuit. The analogue ammeter has a scale from 0 to 1.0 A. The scale is numbered 0, 0.2, 0.4, 0.6, 0.8 and 1.0, with 10 small divisions between each pair of numbered marks. The pointer is on the fourth small division after the mark numbered 0.8. Write down the current reading shown on the ammeter.
(b) [0] She places the sliding contact C at a distance l = 16.0 cm from P.

She records the potential difference V across the length l of the resistance wire.

She repeats the procedure using l values of 36.0 cm, 56.0 cm, 76.0 cm and 96.0 cm.

The readings are shown in Table 1.
(b)(i) [2] Calculate, and record in Table 1, the resistance R of 16.0 cm of the resistance wire. Use the equation R = V / I.
(b)(ii) [1] Complete the column headings in Table 1.
(c) [0] Look carefully at the values of l and R in Table 1.
(c)(i) [1] Tick one box to show your conclusion from the results.

R is constant within the limits of experimental accuracy.
R is directly proportional to l within the limits of experimental accuracy.
R decreases as l increases.
There is no simple relationship between R and l.
(c)(ii) [1] Justify your conclusion by reference to the results.
(d)(i) [1] Use the values in Table 1 to estimate the potential difference Ve across 46.0 cm of the resistance wire.
(d)(ii) [2] Calculate the resistance of 46.0 cm of the resistance wire using the equation R = Ve / I.

Use the value of current I from (a). Give your answer to a suitable number of significant figures for this experiment and include the unit.
(e) [1] In this type of experiment, it is sensible to keep the temperature of the resistance wire as close to room temperature as possible. Suggest one simple way to minimise the rise in temperature of the resistance wire.
-- mark scheme --
(a) [2] B1: 0.88 | B1: correct unit A
(b) [0] 
(b)(i) [2] B1: 0.659 / 0.66 (ecf from the current in (a)) | B1: given to 2 or 3 significant figures
(b)(ii) [1] B1: V / V and R / Ω (both needed)
(c) [0] 
(c)(i) [1] B1: 2nd box ticked (R is directly proportional to l)
(c)(ii) [1] B1: R / l is constant (about 0.041 Ω/cm each time) OR R increases in the same proportion as l. Only award if the 2nd box is ticked.
(d)(i) [1] B1: 1.67 V, approximately halfway between the values for 36.0 cm and 56.0 cm (accept 1.7)
(d)(ii) [2] B1: 1.9 (correct R from the candidate's value in (d)(i), ecf) | B1: 2 or 3 significant figures with unit Ω
(e) [1] B1: use a low(er) current / voltage (e.g. fewer cells / lower supply p.d.) OR switch off between readings OR add a resistor in series (to reduce the current) OR take readings quickly. Do not accept 'use a thinner wire' (higher resistance, so it heats more)
```
changed: current 0.56 A -> 0.88 A (dial description changed); l values 20.0, 40.0, 60.0, 80.0, 100.0 cm -> 16.0, 36.0, 56.0, 76.0, 96.0 cm; V values -> 0.58, 1.30, 2.04, 2.76, 3.48 V; R values -> 0.659, 1.48, 2.32, 3.14, 3.95 ohm; length in (d) 50.0 cm -> 46.0 cm; Ve = 1.67 V; R = 1.9 ohm
notes: pictures: 1 redrawn, 1 described in words; check: The ammeter reading of 0.88 A requires reading beyond 0.8 on the scale, which is slightly different from the original. The table values are not consistent with I = 0.88 A.; check: the mark scheme was corrected after review ((b)(i) is wrong: 0.58/0.88 = 0.659 is right, but the table's R values do not match I = 0.88 (1.30/0.88 = 1.48 is right...); check: the mark scheme was corrected after review ((b)(i) 0.58/0.88 = 0.659 Ω is correct. (c)(ii) R/l = 1.48/36.0 = 0.041 Ω/cm is correct. (d)(i) the halfway value...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value checks out: the ammeter reads 0.88 A (0.02 A per division), R = 0.58/0.88 = 0.659 Ω, R/l is about 0.041 Ω/cm throughout, Ve =...)

### numbers p6-225 (applicable: True, control right: False, 8 calls, $0.809)
**Original**
```
Some students are determining the resistance per unit length of wire X.

They are using the circuit shown in Fig. 2.1.
I/A | V/V
0.80 | 
0.70 | 1.58
0.60 | 1.34
0.50 | 1.03
0.40 | 0.81
[figure] Circuit diagram: power supply and switch at top, ammeter (A) on left side, wire X vertical on right with dots at both ends, a crocodile clip on a lead connected
[figure] Analogue voltmeter scale marked V, from 0 to 2 with labels 0, 0.5, 1, 1.5, 2; the pointer is near the 2 end, just below 2 (about 1.9).
[figure] A straight thick horizontal line representing wire X with a dot at each end; dashed vertical lines at the ends and a double-headed arrow labelled l between them
(a) [1] On Fig. 2.1, draw the symbol for a voltmeter correctly connected to measure the p.d. across wire X.
(b) [1] A student adjusts the position of the crocodile clip until the current in the circuit is 0.80 A.

In Table 2.1, record the value of the p.d. V across wire X, as shown in Fig. 2.2.
(c) [0] The student records the p.d. V for different currents, as shown in Table 2.1.
(c)(i) [4] Plot a graph of V/V (y-axis) against I/A (x-axis).
(c)(ii) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c)(iii) [1] Fig. 2.3 shows wire X.

On Fig. 2.3, measure the length l.

The wire in Fig. 2.3 is shown to 1/3rd scale. Calculate the actual length L of wire X.
(c)(iv) [2] Calculate the resistance R of each centimetre of wire X, using the equation R = (G × k)/L, where k = 1.0 Ω cm.

Give the value for R, to a suitable number of significant figures for this experiment.
(d) [1] A student notices that the resistance wire becomes very hot when the crocodile clip is connected to short lengths of the wire.

Suggest an improvement that would help to reduce this effect.
-- mark scheme --
(a) [1] correct voltmeter symbol in parallel with wire X
(b) [1] V = 1.9 (V)
(c)(i) [4] axes labelled correct orientation, with quantity and unit | appropriate scales (plots occupying at least 1/2 grid) | plots all correct to 1/2 small square and precise plots | well-judged line and thin line
(c)(ii) [1] G present and triangle method seen on graph
(c)(iii) [1] l = 4.5 (cm) and L = 13.5 (cm)
(c)(iv) [2] R in range 0.17 to 0.23 | 2 / 3 sig figs and unit = Ω or Ω/cm
(d) [1] Any one from: use smaller current / potential difference; use wire with greater resistance; open switch / switch off circuit in between readings.
```
**Variant 1: OK** (solver: uncertain, blind score 9/11)
**Rewritten**
```
Some students are determining the resistance per unit length of wire X. They are using the circuit shown in Fig. 1. A crocodile clip on a lead is connected to a resistance wire, and moving the clip changes the current in the circuit. Fig. 1 shows the power supply, a switch, an ammeter, wire X (drawn as a resistor labelled X) and the resistance wire (drawn as a variable resistor). No voltmeter is shown.
I / A | V / V
0.80 | 
0.70 | 0.97
0.60 | 0.85
0.50 | 0.68
0.40 | 0.56
[figure] circuit: supply battery, in series switch, ammeter, resistor X, variable resistor
[figure] voltmeter scale 0 to 2 V, numbered every 0.5, 10 small divisions per numbered one, showing 1.1
[figure] A straight thick horizontal line representing wire X with a dot at each end; dashed vertical lines at the ends and a double-headed arrow labelled l between them
(a) [1] On Fig. 1, draw the symbol for a voltmeter correctly connected to measure the p.d. across wire X.
(b) [1] A student adjusts the position of the crocodile clip until the current in the circuit is 0.80 A. In Table 1, record the value of the p.d. V across wire X, as shown by the voltmeter in Fig. 2.
(c) [0] The student records the p.d. V for different currents, as shown in Table 1.
(c)(i) [4] On graph paper, plot a graph of V / V (y-axis) against I / A (x-axis).
(c)(ii) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c)(iii) [1] Fig. 3 shows wire X. On Fig. 3, measure the length l. The wire in Fig. 3 is shown to 1/4 scale. Calculate the actual length L of wire X.
(c)(iv) [2] Calculate the resistance R of each centimetre of wire X, using the equation R = (G × k) / L, where k = 1.0 Ω cm. Give the value for R to a suitable number of significant figures for this experiment.
(d) [1] A student notices that the resistance wire becomes very hot when the crocodile clip is connected to short lengths of the wire. Suggest an improvement that would help to reduce this effect.
-- mark scheme --
(a) [1] B1 correct voltmeter symbol drawn in parallel with wire X only
(b) [1] B1 V = 1.1 (V) recorded in the table
(c) [0] 
(c)(i) [4] B1 axes labelled the correct way round with quantity and unit, and appropriate scales (plots occupy at least half the grid) | B1 all plots correct to within half a small square | B1 plots are precise (small crosses or dots) | B1 well-judged, thin best-fit straight line
(c)(ii) [1] A1 G = 1.4 (accept 1.3 to 1.5) and a large triangle method seen on the graph
(c)(iii) [1] B1 l = 4.5 (cm) and L = 18 (cm)
(c)(iv) [2] C1 R = (G × k) / L = (1.4 × 1.0) / 18 = 0.0778 (Ω/cm); accept any value from 0.072 to 0.083 (G of 1.3 to 1.5 over L = 18 cm); ecf from the candidate's G and L | A1 answer given to 2 or 3 significant figures (0.078 or 0.0778; do not accept 0.08 or 0.07778) with unit Ω/cm (or Ω per cm); ecf from the candidate's G and L
(d) [1] B1 any one from: use a smaller current / potential difference; use wire with greater resistance; open the switch / switch off the circuit in between readings
```
changed: V at 0.80 A: 1.9 V -> 1.1 V (voltmeter reading in Fig. 2); V at 0.70 A: 1.58 V -> 0.97 V; V at 0.60 A: 1.34 V -> 0.85 V; V at 0.50 A: 1.03 V -> 0.68 V; V at 0.40 A: 0.81 V -> 0.56 V; Scale of wire in Fig. 3: 1/3 -> 1/4 (Fig. 3 unchanged, l = 4.5 cm), so L 13.5 cm -> 18 cm; Gradient about 2.3 -> 1.4; R about 0.17 -> 0.078 Ω/cm; Plot is on student's own graph paper because only two figures can be drawn
notes: pictures: 2 redrawn, 1 kept unchanged; check: the solver raised a concern: The value of l cannot be measured exactly from the image given, so L is approximate; also the Fig. 2 reading is only stated as 1.1 V.; check: the solver also lost marks on part (c)(iv), (c)(iii) of the ORIGINAL, so this is not held against the variant: please check that part; check: Fig. 3 scale changed to 1/4, so L = 18 cm. The original data gave a gradient of about 1.0 (R about 0.074), and the variant data also gives roughly 1.4. The variant's V values are not perfectly linear...; check: the mark scheme was corrected after review (Gradient G = 1.4 is inconsistent with the table. The points (0.40, 0.56) and (0.70, 0.97) give G of about 1.37, so it...)
**Variant 2: OK** (solver: uncertain, blind score 9/11)
**Rewritten**
```
Some students are determining the resistance per unit length of wire X. They are using the circuit shown in Fig. 1. A crocodile clip on a lead is connected to a resistance wire, and moving the clip changes the current in the circuit. Fig. 1 shows the power supply, a switch, an ammeter, wire X (drawn as a resistor labelled X) and the resistance wire (drawn as a variable resistor). No voltmeter is shown.
I / A | V / V
0.80 | 
0.70 | 1.06
0.60 | 0.89
0.50 | 0.76
0.40 | 0.59
[figure] circuit: supply battery, in series switch, ammeter, resistor X, variable resistor
[figure] voltmeter scale 0 to 2 V, numbered every 0.5, 10 small divisions per numbered one, showing 1.2
[figure] A straight thick horizontal line representing wire X with a dot at each end; dashed vertical lines at the ends and a double-headed arrow labelled l between them
(a) [1] On Fig. 1, draw the symbol for a voltmeter correctly connected to measure the p.d. across wire X.
(b) [1] A student adjusts the position of the crocodile clip until the current in the circuit is 0.80 A. In Table 1, record the value of the p.d. V across wire X, as shown by the voltmeter in Fig. 2.
(c) [0] The student records the p.d. V for different currents, as shown in Table 1.
(c)(i) [4] On graph paper, plot a graph of V / V (y-axis) against I / A (x-axis).
(c)(ii) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(c)(iii) [1] Fig. 3 shows wire X. On Fig. 3, measure the length l. The wire in Fig. 3 is shown to 1/5 scale. Calculate the actual length L of wire X.
(c)(iv) [2] Calculate the resistance R of each centimetre of wire X, using the equation R = (G × k) / L, where k = 1.0 Ω cm. Give the value for R to a suitable number of significant figures for this experiment.
(d) [1] A student notices that the resistance wire becomes very hot when the crocodile clip is connected to short lengths of the wire. Suggest an improvement that would help to reduce this effect.
-- mark scheme --
(a) [1] B1 correct voltmeter symbol drawn in parallel with wire X only
(b) [1] B1 V = 1.2 (V) recorded in the table
(c) [0] 
(c)(i) [4] B1 axes labelled the correct way round with quantity and unit, and appropriate scales (plots occupy at least half the grid) | B1 all plots correct to within half a small square | B1 plots are precise (small crosses or dots) | B1 well-judged, thin best-fit straight line
(c)(ii) [1] A1 G = 1.5 (accept 1.4 to 1.6) and a large triangle method seen on the graph
(c)(iii) [1] B1 l = 4.5 (cm) and L = 22.5 (cm)
(c)(iv) [2] C1 R = (1.5 × 1.0) / 22.5 = 0.067 (range 0.062 to 0.071, ecf from G and L) | A1 given to 2 or 3 significant figures and with unit Ω/cm (or Ω per cm)
(d) [1] B1 any one from: use a smaller current / potential difference; use wire with greater resistance; open the switch / switch off the circuit in between readings
```
changed: V at 0.80 A: 1.9 V -> 1.2 V (voltmeter reading in Fig. 2); V at 0.70 A: 1.58 V -> 1.06 V; V at 0.60 A: 1.34 V -> 0.89 V; V at 0.50 A: 1.03 V -> 0.76 V; V at 0.40 A: 0.81 V -> 0.59 V; Scale of wire in Fig. 3: 1/3 -> 1/5 (Fig. 3 unchanged, l = 4.5 cm), so L 13.5 cm -> 22.5 cm; Gradient about 2.3 -> 1.5; R about 0.17 -> 0.067 Ω/cm; Plot is on student's own graph paper because only two figures can be drawn
notes: pictures: 2 redrawn, 1 kept unchanged; check: the solver raised a concern: The length l in Fig. 3 must be measured from the printed figure, so its value (and hence L and R) depends on the scale of the figure; also the Fig. 2 reading is given only as 1.2 V.; check: the solver also lost marks on part (c)(iv), (c)(iii) of the ORIGINAL, so this is not held against the variant: please check that part; check: Fig. 3 scale changed to 1/5, so L = 22.5 cm. The data is noisier than the original: 0.89 to 0.76 is a step of 0.13, while 0.76 to 0.59 is 0.17. Students may find the best-fit line slightly harder to...

### numbers p6-233 (applicable: True, control right: True, 11 calls, $0.545)
**Original**
```
A student is investigating the resistance of a lamp filament.

The circuit is shown in Fig. 3.1.
d/ | V/ | I/ | R/ | appearance of lamp filament
0.200 | 1.6 | 1.00 |  | very bright
0.400 | 1.3 | 0.86 |  | bright
0.600 | 1.0 | 0.74 |  | dim
0.800 | 0.8 | 0.66 |  | does not glow
[figure] Circuit diagram. A 2.5 V power supply and switch are in series with an ammeter (A) that connects to a sliding contact C on a resistance wire AB. Lamp L is conne
(a) [0] The student places a sliding contact C on the resistance wire at a distance d = 0.200 m from point A. He measures the current I in the circuit and the p.d. V across the lamp L.

He repeats the procedure using values for d of 0.400 m, 0.600 m and 0.800 m. The readings are shown in Table 3.1.
(a)(i) [2] Calculate the resistance R of the lamp filament for each set of readings. Use the equation R = V/I.
(a)(ii) [1] Complete the column headings in the table.
(b) [1] The student notices that the lamp does not glow when he takes the final set of readings. He thinks that the filament has broken.

State whether the student is correct and give a reason for your answer.

statement
reason
(c) [2] A student suggests that the resistance R of the lamp filament should be constant.

Suggest, referring to the observations, a reason why the resistance R may not be constant in this experiment.
(d)(i) [1] Name an electrical component that could be used, instead of the resistance wire AB and sliding contact, to vary the current I.
(d)(ii) [2] Draw a diagram of the circuit including this component instead of the resistance wire and sliding contact.
-- mark scheme --
(a)(i) [2] R values 1.60, 1.51, 1.35, 1.21 | R values all to 2 significant figures or all to 3 significant figures.
(a)(ii) [1] Column headings m, V, A, Ω
(b) [1] No; there is a current reading (current underlined)
(c) [2] filament changes brightness, owtte | increase/decrease/change in temperature of filament/lamp
(d)(i) [1] Variable resistor (rheostat)
(d)(ii) [2] Correct symbol for variable resistor | Correct diagram, with variable resistor in series with power supply
```
**Variant 1: OK** (solver: concern, blind score 9/9)
**Rewritten**
```
A student is investigating the resistance of a lamp filament. The circuit is shown in Fig. 1. The resistor labelled AB in Fig. 1 represents the resistance wire AB, and C is the sliding contact on it. The distance d is measured from A to C.
d / /  | V / /  | I / /  | R / | appearance of lamp filament
0.100 | 2.0 | 1.12 |  | very bright
0.300 | 1.6 | 0.96 |  | bright
0.500 | 1.2 | 0.82 |  | dim
0.700 | 0.6 | 0.58 |  | does not glow
[figure] circuit: supply dc, in series switch, ammeter, resistor AB, lamp L, voltmeter across L
(a) [0] The student places a sliding contact C on the resistance wire at a distance d = 0.100 m from point A. He measures the current I in the circuit and the p.d. V across the lamp L. He repeats the procedure using values for d of 0.300 m, 0.500 m and 0.700 m. The readings are shown in Table 1.
(a)(i) [2] Calculate the resistance R of the lamp filament for each set of readings. Use the equation R = V/I. Write your answers in Table 1.
(a)(ii) [1] Complete the column headings in Table 1.
(b) [1] The student notices that the lamp does not glow when he takes the final set of readings. He thinks that the filament has broken. State whether the student is correct and give a reason for your answer.
(c) [2] A student suggests that the resistance R of the lamp filament should be constant. Suggest, referring to the observations, a reason why the resistance R may not be constant in this experiment.
(d)(i) [1] Name an electrical component that could be used, instead of the resistance wire AB and sliding contact, to vary the current I.
(d)(ii) [2] Draw a diagram of the circuit including this component instead of the resistance wire and sliding contact.
-- mark scheme --
(a) [0] 
(a)(i) [2] Any two or three R values correct: 1.79 (1.8), 1.67 (1.7), 1.46 (1.5), 1.03 (1.0) (accept 1.786, 1.667, 1.463, 1.034; ignore units in the table body) | All four R values correct and given to a consistent number of significant figures (all 2 s.f. or all 3 s.f.; do not accept a mixture of 2 and 3 s.f.)
(a)(ii) [1] Column headings m, V, A, Ω (all four correct)
(b) [1] No; there is a current reading (current underlined) / the ammeter shows a current of 0.58 A so the circuit is complete
(c) [2] filament changes brightness, owtte | increase/decrease/change in temperature of filament/lamp
(d)(i) [1] Variable resistor (rheostat)
(d)(ii) [2] Correct symbol for variable resistor | Correct diagram, with variable resistor in series with power supply (and lamp, ammeter, switch, voltmeter across lamp)
```
changed: d values 0.200, 0.400, 0.600, 0.800 m -> 0.100, 0.300, 0.500, 0.700 m; V values 1.6, 1.3, 1.0, 0.8 V -> 2.0, 1.6, 1.2, 0.6 V; I values 1.00, 0.86, 0.74, 0.66 A -> 1.12, 0.96, 0.82, 0.58 A; R answers recalculated: 1.79, 1.67, 1.46, 1.03 ohm; Supply stays 2.5 V (fixed set-up value, not in Fig. 1 text values)
notes: check: the solver raised a concern: Table 1 headings and units are missing, and the values are slightly inconsistent: with a supply fixed and the filament cooling, the data are plausible, but the last reading V=0.6 V with I=0.58 A...; check: The voltage of 2.0 V at d = 0.100 m is less than the 2.5 V supply, which is plausible. The original circuit is described slightly differently, but the skills are the same.; check: the mark scheme was corrected after review ((a)(i) R values 1.79, 1.67, 1.46, 1.03 are wrong for the 3 s.f. rounding of 1.7857 and 1.0345: 1.7857 rounds to 1.79...); check: the mark scheme was corrected after review (R values: 2.0/1.12=1.786, 1.6/0.96=1.667, 1.2/0.82=1.463, 0.6/0.58=1.034. The 2 s.f. values listed are fine, so the...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The R values are correct (1.786, 1.667, 1.463, 1.034), and the two mark points (two or three values correct, then all four correct with...)
**Variant 2: OK** (solver: concern, blind score 9/9)
**Rewritten**
```
A student is investigating the resistance of a lamp filament. The circuit is shown in Fig. 1. The resistor labelled AB in Fig. 1 represents the resistance wire AB, and C is the sliding contact on it. The distance d is measured from A to C.
d / /  | V / /  | I / /  | R / | appearance of lamp filament
0.150 | 1.9 | 1.10 |  | very bright
0.350 | 1.5 | 0.94 |  | bright
0.550 | 1.1 | 0.84 |  | dim
0.750 | 0.7 | 0.60 |  | does not glow
[figure] circuit: supply dc, in series switch, ammeter, resistor AB, lamp L, voltmeter across L
(a) [0] The student places a sliding contact C on the resistance wire at a distance d = 0.150 m from point A. He measures the current I in the circuit and the p.d. V across the lamp L. He repeats the procedure using values for d of 0.350 m, 0.550 m and 0.750 m. The readings are shown in Table 1.
(a)(i) [2] Calculate the resistance R of the lamp filament for each set of readings. Use the equation R = V/I. Write your answers in Table 1.
(a)(ii) [1] Complete the column headings in Table 1.
(b) [1] The student notices that the lamp does not glow when he takes the final set of readings. He thinks that the filament has broken. State whether the student is correct and give a reason for your answer.
(c) [2] A student suggests that the resistance R of the lamp filament should be constant. Suggest, referring to the observations, a reason why the resistance R may not be constant in this experiment.
(d)(i) [1] Name an electrical component that could be used, instead of the resistance wire AB and sliding contact, to vary the current I.
(d)(ii) [2] Draw a diagram of the circuit including this component instead of the resistance wire and sliding contact.
-- mark scheme --
(a) [0] 
(a)(i) [2] R values 1.73, 1.60, 1.31, 1.17 (1.7273, 1.5957, 1.3095, 1.1667 unrounded) | R values all to 2 significant figures or all to 3 significant figures
(a)(ii) [1] Column headings m, V, A, Ω (all four correct)
(b) [1] No; there is a current reading (current underlined) / the ammeter shows a current of 0.60 A so the circuit is complete
(c) [2] filament changes brightness, owtte | increase/decrease/change in temperature of filament/lamp
(d)(i) [1] Variable resistor (rheostat)
(d)(ii) [2] Correct symbol for variable resistor | Correct diagram, with variable resistor in series with power supply (and lamp, ammeter, switch, voltmeter across lamp)
```
changed: d values 0.200, 0.400, 0.600, 0.800 m -> 0.150, 0.350, 0.550, 0.750 m; V values 1.6, 1.3, 1.0, 0.8 V -> 1.9, 1.5, 1.1, 0.7 V; I values 1.00, 0.86, 0.74, 0.66 A -> 1.10, 0.94, 0.84, 0.60 A; R answers recalculated: 1.73, 1.60, 1.31, 1.17 ohm
notes: check: the solver raised a concern: Fig. 1 is not shown, units are missing from the table headings, and the d values are given without units (metres assumed), but the question can still be answered.

### numbers p6-240 (applicable: True, control right: False, 6 calls, $0.344)
**Original**
```
The IGCSE class is investigating the resistance of a lamp filament.

The circuit is shown in Fig. 4.1.
[figure] Circuit diagram: power supply and a switch in series along the top. Ammeter A on the left side. A horizontal resistance wire with points X (left end), Y (middle
[figure] Two analogue meters. Voltmeter V has a scale 0 to 10 with the pointer a little below 2 (between 1 and 2, nearer 2). Ammeter A has a scale 0 to 1.0 with labels 0
[figure] Sketch graph with V/V on the vertical axis and I/A on the horizontal axis, both starting at 0. The curve starts near the axis at a small I, rises gently and bec
(a) [0] A student connects the sliding contact S to point X in the circuit. She measures the potential difference V across the lamp and the current I in the circuit. The meters are shown in Fig. 4.2.
(a)(i) [2] Write down the readings shown on the meters in Fig. 4.2.
V =
I =
(a)(ii) [2] Calculate the resistance R of the lamp filament using the equation R = V / I.
R =
(b) [1] The student repeats the steps in (a) with the sliding contact S at point Y and then at point Z.

Comment on the effect, if any, on the brightness of the lamp that you would expect to see when the sliding contact is moved from X to Y to Z.
(c) [1] The student moves the sliding contact S back to point X.

Suggest one practical reason why the new meter readings might be slightly different from those shown in Fig. 4.2.
(d) [2] Another student carries out the experiment using a different lamp. He takes readings using various lengths of resistance wire in the circuit. He plots a graph of V/V against I/A.

Fig. 4.3 is a sketch of the graph.

State whether the graph shows that the resistance increases, decreases or remains constant as the current increases. Justify your conclusion by reference to the graph.

The resistance
justification
-- mark scheme --
(a)(i) [2] 1.9 (V) | 0.26 (A)
(a)(ii) [2] R = 7.3 (7.3077) (Ω) accept any sig. figs. > 2, ecf allowed | all units V, A, Ω correct, symbols or words
(b) [1] brightness increases (from X to Z)
(c) [1] one from: exact placement of S; width of S; battery running down/voltage changed; wire/lamp getting hot; resistance of lamp/wire changed [max 1]
(d) [2] increases (note: if this mark is not scored, the next mark cannot be scored) | V increases more quickly than I (accept greater rate) or V increases proportionately more than I or doubling V causes I to increase by less than double; allow gradient is increasing
```
**Variant 1: OK** (solver: concern, blind score 8/8)
**Rewritten**
```
The IGCSE class is investigating the resistance of a lamp filament. The circuit is shown in Fig. 1. A resistance wire has ends X and Z with point Y at its middle. A sliding contact S touches the wire and is connected to the lamp. A voltmeter V is connected across the lamp and an ammeter A is in series with the supply.
[figure] circuit: supply battery, in series switch, ammeter A, resistor wire XYZ, lamp L, voltmeter across L
[figure] graph, x: I / A (0 to 0.8), y: V / V (0 to 6), crosses at (0.05, 0.1); (0.15, 0.5); (0.25, 1.1); (0.35, 1.9); (0.45, 2.9); (0.55, 4.1); (0.65, 5.5), line: curve
(a) [0] A student connects the sliding contact S to point X in the circuit. She measures the potential difference V across the lamp and the current I in the circuit. The voltmeter has a scale from 0 to 8 V and its pointer reads 3.2 V. The ammeter has a scale from 0 to 1.0 A and its pointer reads 0.32 A.
(a)(i) [2] Write down the readings on the meters given in (a).
V =
I =
(a)(ii) [2] Calculate the resistance R of the lamp filament using the equation R = V / I.
(b) [1] The student repeats the steps in (a) with the sliding contact S at point Y and then at point Z.
Comment on the effect, if any, on the brightness of the lamp that you would expect to see when the sliding contact is moved from X to Y to Z.
(c) [1] The student moves the sliding contact S back to point X.
Suggest one practical reason why the new meter readings might be slightly different from those given in (a).
(d) [2] Another student carries out the experiment using a different lamp. He takes readings using various lengths of resistance wire in the circuit. He plots a graph of V / V against I / A, shown in Fig. 2.
State whether the graph shows that the resistance increases, decreases or remains constant as the current increases. Justify your conclusion by reference to the graph.
The resistance
justification
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 V = 3.2 (V) | B1 I = 0.32 (A)
(a)(ii) [2] C1 R = V / I with values substituted (3.2 / 0.32) | A1 R = 10 (Ω); accept any sig. figs. > 1, ecf allowed from (a)(i)
(b) [1] B1 brightness increases (from X to Z)
(c) [1] B1 one from: exact placement of S; width of S; battery running down / voltage changed; wire / lamp getting hot; resistance of lamp / wire changed [max 1]
(d) [2] B1 increases (if this mark is not scored, the next mark cannot be scored) | B1 V increases more quickly than I (accept greater rate) OR V increases proportionately more than I OR gradient is increasing
```
changed: V reading 1.9 V -> 3.2 V (voltmeter scale 0-10 V -> 0-8 V); I reading 0.26 A -> 0.32 A; R answer 7.3 ohm -> 10 ohm; Fig. 2 graph curve redrawn with new points
notes: pictures: 2 redrawn, 1 described in words; check: the solver raised a concern: Fig. 1 is described unclearly, so it is not certain which part of the wire is in series with the lamp. Also, the meter readings in (a) (3.2 V, 0.32 A) are given in the question text, so (a)(i) just...; check: skills or steps differ from the original (The meter readings are now given as numbers in the text instead of being read from a scale in a figure, so the reading skill in (a)(i) is...)
**Variant 2: OK** (solver: concern, blind score 8/8)
**Rewritten**
```
The IGCSE class is investigating the resistance of a lamp filament. The circuit is shown in Fig. 1. A resistance wire has ends X and Z with point Y at its middle. A sliding contact S touches the wire and is connected to the lamp. A voltmeter V is connected across the lamp and an ammeter A is in series with the supply.
[figure] circuit: supply battery, in series switch, ammeter A, resistor wire XYZ, lamp L, voltmeter across L
[figure] graph, x: I / A (0 to 1.2), y: V / V (0 to 8), crosses at (0.1, 0.2); (0.3, 1); (0.5, 2.2); (0.7, 3.8); (0.9, 5.8); (1.1, 8), line: curve
(a) [0] A student connects the sliding contact S to point X in the circuit. She measures the potential difference V across the lamp and the current I in the circuit. The voltmeter has a scale from 0 to 7 V and its pointer reads 2.4 V. The ammeter has a scale from 0 to 1.5 A and its pointer reads 0.48 A.
(a)(i) [2] Write down the readings on the meters given in (a).
V =
I =
(a)(ii) [2] Calculate the resistance R of the lamp filament using the equation R = V / I.
(b) [1] The student repeats the steps in (a) with the sliding contact S at point Y and then at point Z.
Comment on the effect, if any, on the brightness of the lamp that you would expect to see when the sliding contact is moved from X to Y to Z.
(c) [1] The student moves the sliding contact S back to point X.
Suggest one practical reason why the new meter readings might be slightly different from those given in (a).
(d) [2] Another student carries out the experiment using a different lamp. He takes readings using various lengths of resistance wire in the circuit. He plots a graph of V / V against I / A, shown in Fig. 2.
State whether the graph shows that the resistance increases, decreases or remains constant as the current increases. Justify your conclusion by reference to the graph.
The resistance
justification
-- mark scheme --
(a) [0] 
(a)(i) [2] B1 V = 2.4 (V) | B1 I = 0.48 (A)
(a)(ii) [2] C1 R = V / I with values substituted (2.4 / 0.48) | A1 R = 5.0 (Ω); accept any sig. figs. > 1, ecf allowed from (a)(i)
(b) [1] B1 brightness increases (from X to Z)
(c) [1] B1 one from: exact placement of S; width of S; battery running down / voltage changed; wire / lamp getting hot; resistance of lamp / wire changed [max 1]
(d) [2] B1 increases (if this mark is not scored, the next mark cannot be scored) | B1 V increases more quickly than I (accept greater rate) OR V increases proportionately more than I OR gradient is increasing
```
changed: V reading 1.9 V -> 2.4 V (voltmeter scale 0-10 V -> 0-7 V); I reading 0.26 A -> 0.48 A (ammeter scale 0-1.0 A -> 0-1.5 A); R answer 7.3 ohm -> 5.0 ohm; Fig. 2 graph curve redrawn with new points
notes: pictures: 2 redrawn, 1 described in words; check: the solver raised a concern: Fig. 1 is described only in words, so it is unclear how the sliding contact S is connected. The direction of the brightness change in (b) therefore depends on an assumed connection. Also, the pointer...; check: skills or steps differ from the original (The meter readings are now stated in the text, so (a)(i) no longer tests reading an analogue scale. The graph in (d) is now plotted data...)

### numbers p6-248 (applicable: True, control right: True, 10 calls, $0.732)
**Original**
```
IGCSE students are investigating the current and potential difference in an electrical circuit.

The circuit is shown in Fig. 3.1.
position | V / V | I / A
A | 1.3 | 0.20
B | 1.2 | 0.35
C | 1.1 | 0.46
D | 0.9 | 0.74
E | 0.8 | 0.87
F | 0.6 | 1.13
[figure] Circuit diagram. A power supply and a switch are in the top wire. The left end of the circuit goes down to point X, then to the left end of a resistance wire (a
[figure] Blank square-ruled grid for plotting V/V (y-axis) against I/A (x-axis), with about 10 large squares across and 8 up, each divided into small squares.
(a) [1] The potential difference across part of the resistance wire, and the current in the circuit are to be measured.

On Fig. 3.1, use an appropriate circuit symbol to draw a voltmeter connected to measure the potential difference between X and Y.
(b) [0] The crocodile clip is connected in turn to the resistance wire at points A, B, C, D, E and F.

The potential difference V and current I are measured for each position and recorded in Table 3.1.
(b)(i) [4] Plot a graph of V/V (y-axis) against I/A (x-axis).
(b)(ii) [2] Determine the gradient M of the graph. Show clearly on the graph how you obtained the necessary information.

M =
(b)(iii) [2] The gradient M is numerically equal to the resistance R of the power supply.

Write down the resistance R to a number of significant figures suitable for this experiment.

R =
-- mark scheme --
(a) [1] correct symbol connected in parallel
(b)(i) [4] axes labelled, with units | appropriate scales (plots occupying at least 1/2 grid) | plots correct to 1/2 square | best-fit line and thin, neat line, neat plots
(b)(ii) [2] triangle method seen on graph | large triangle (at least 1/2 candidate's line)
(b)(iii) [2] R correct from M and in range 0.7 to 0.8 | 2 or 3 significant figures and unit Ω (symbol or word)
```
**Variant 1: OK** (solver: concern, blind score 8/9)
**Rewritten**
```
IGCSE students are investigating the current and potential difference in an electrical circuit. The circuit is shown in Fig. 1. The power supply is connected to a switch, to the resistance wire between X and Y, and to an ammeter.
position | V / V | I / A
A | 2.0 | 0.30
B | 1.8 | 0.44
C | 1.6 | 0.61
D | 1.4 | 0.72
E | 1.0 | 0.97
F | 0.7 | 1.22
[figure] circuit: supply dc, in series switch, resistor resistance wire, ammeter
[figure] blank graph grid for the student to plot on
(a) [1] The potential difference across part of the resistance wire, and the current in the circuit are to be measured. On Fig. 1, use an appropriate circuit symbol to draw a voltmeter connected to measure the potential difference between X and Y.
(b) [0] The crocodile clip is connected in turn to the resistance wire at points A, B, C, D, E and F. The potential difference V and current I are measured for each position and recorded in Table 1.
(b)(i) [4] Plot a graph of V / V (y-axis) against I / A (x-axis) on Fig. 2.
(b)(ii) [2] Determine the gradient M of the graph. Show clearly on the graph how you obtained the necessary information.
(b)(iii) [2] The gradient M is numerically equal to the resistance R of the power supply. Write down the resistance R to a number of significant figures suitable for this experiment.
-- mark scheme --
(a) [1] B1 correct voltmeter symbol (circle with V) connected in parallel between X and Y
(b) [0] 
(b)(i) [4] B1 axes labelled with quantity and units, appropriate scales (plots occupy at least half the grid) | B1 all plots correct to half a small square | B1 best-fit straight line (downward sloping, through the points) | B1 thin, neat line and neat plots (small crosses or dots)
(b)(ii) [2] C1 Large triangle drawn on the best-fit line, with the Δy and Δx read-offs shown. The hypotenuse must be at least half the length of the line. Read-offs must be taken from the line, not from table points that are off the line. Example: (0.30, 2.0) and (1.22, 0.7) both lie close to the line. | A1 M = -1.4 V/A (-1.41 from the end points; a least-squares fit gives about -1.44). Accept -1.35 to -1.50. The sign must be negative. Do not penalise a missing unit here (unit V/A or Ω is accepted if given); the unit Ω is required only in (b)(iii).
(b)(iii) [2] B1 R equal to the magnitude of M from (b)(ii), positive, and in the range 1.35 to 1.50 (ecf from M in (b)(ii)) | B1 R given to 2 or 3 significant figures with unit Ω (symbol or word), e.g. 1.4 Ω (do not accept 1 significant figure; do not accept a negative R)
```
changed: V at A 1.3 -> 2.0, V at B 1.2 -> 1.8, V at C 1.1 -> 1.6, V at D 0.9 -> 1.4, V at E 0.8 -> 1.0, V at F 0.6 -> 0.7; I at A 0.20 -> 0.30, B 0.35 -> 0.44, C 0.46 -> 0.61, D 0.74 -> 0.72, E 0.87 -> 0.97, F 1.13 -> 1.22; Gradient/resistance about 0.75 -> about 1.4 ohm; mark scheme range 0.7 to 0.8 -> 1.35 to 1.45; Grid axes: x to 1.5 A, y to 2.4 V
notes: check: the solver raised a concern: Fig. 1 and Fig. 2 are not visible, so the drawing and plotting are described rather than shown. Also the gradient is negative, while the question says it is numerically equal to the resistance R, so...; check: Data are less linear than the original, so the best-fit gradient is only approximately -1.4, but the task is unchanged.; check: the mark scheme was corrected after review (Gradient is wrong: the data give M ≈ -(2.0-0.7)/(1.22-0.30) = -1.41, so about -1.4 is acceptable. However the mark...); check: the mark scheme was corrected after review ((b)(ii) M = -1.4 V/A and the accepted range -1.35 to -1.50 do not match the data. The points (0.30, 2.0) and (1.22...)
**Variant 2: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
IGCSE students are investigating the current and potential difference in an electrical circuit. The circuit is shown in Fig. 1. The power supply is connected to a switch, to the resistance wire between X and Y, and to an ammeter.
position | V / V | I / A
A | 2.4 | 0.40
B | 2.2 | 0.76
C | 2.0 | 1.12
D | 1.9 | 1.48
E | 1.7 | 1.84
F | 1.5 | 2.20
[figure] circuit: supply dc, in series switch, resistor resistance wire, ammeter
[figure] blank graph grid for the student to plot on
(a) [1] The potential difference across part of the resistance wire, and the current in the circuit are to be measured. On Fig. 1, use an appropriate circuit symbol to draw a voltmeter connected to measure the potential difference between X and Y.
(b) [0] The crocodile clip is connected in turn to the resistance wire at points A, B, C, D, E and F. The potential difference V and current I are measured for each position and recorded in Table 1.
(b)(i) [4] Plot a graph of V / V (y-axis) against I / A (x-axis) on Fig. 2.
(b)(ii) [2] Determine the gradient M of the graph. Show clearly on the graph how you obtained the necessary information.
(b)(iii) [2] The gradient M is numerically equal to the resistance R of the power supply. Write down the resistance R to a number of significant figures suitable for this experiment.
-- mark scheme --
(a) [1] B1 correct voltmeter symbol (circle with V) connected in parallel between X and Y
(b) [0] 
(b)(i) [4] B1 axes labelled with quantity and units, appropriate scales (plots occupy at least half the grid) | B1 all plots correct to half a small square | B1 best-fit straight line (downward sloping, through the points) | B1 thin, neat line and neat plots (small crosses or dots)
(b)(ii) [2] C1 triangle method seen on graph, with a large triangle (at least half the length of the line) | A1 M = about -0.50 (accept 0.45 to 0.55; sign of gradient negative, ignore if magnitude correct)
(b)(iii) [2] B1 R correct from M and in range 0.45 to 0.55 (ecf from M) | B1 2 or 3 significant figures and unit Ω (symbol or word), e.g. 0.50 Ω
```
changed: V at A 1.3 -> 2.4, V at B 1.2 -> 2.2, V at C 1.1 -> 2.0, V at D 0.9 -> 1.9, V at E 0.8 -> 1.7, V at F 0.6 -> 1.5; I at A 0.20 -> 0.40, B 0.35 -> 0.76, C 0.46 -> 1.12, D 0.74 -> 1.48, E 0.87 -> 1.84, F 1.13 -> 2.20; Gradient/resistance about 0.75 -> about 0.50 ohm; mark scheme range 0.7 to 0.8 -> 0.45 to 0.55; Grid axes: x to 2.4 A, y to 3.0 V
notes: check: Table values are evenly spaced in I but V falls irregularly (2.4, 2.2, 2.0, 1.9, 1.7, 1.5), so the gradient is only approximately -0.5; the scheme is consistent with this.

### numbers p6-254 (applicable: True, control right: True, 11 calls, $0.823)
**Original**
```
Some students are investigating a circuit containing different resistors.

They are using the circuit shown in Fig. 3.1.
resistor combination | I/ | V/ | R/
X |  |  | 
X and Y | 0.23 | 3.3 | 
X, Y and Z | 0.21 | 5.0 | 
[figure] Circuit diagram: power supply with a switch at the top, an ammeter A on the left side, and resistors X, Y and Z in series along the bottom, forming a single loo
[figure] Analogue ammeter scale 0 to 1.0 A with labels 0, 0.2, 0.4, 0.6, 0.8, 1.0. The pointer is just past 0.2, at about 0.22.
[figure] Analogue voltmeter scale 0 to 5 V with labels 0, 1, 2, 3, 4, 5. The pointer is just past 1, at about 1.1.
(a) [1] On Fig. 3.1, draw the symbol for a voltmeter connected to measure the potential difference V across resistor X.
(b) [3] A student connects the voltmeter as described in (a) and measures the current I in the circuit and the potential difference V across resistor X.

Read, and record in Table 3.1, the values of I and V shown on the meters in Fig. 3.2 and in Fig. 3.3.

The student connects the voltmeter to measure the potential difference V across the combination of resistors X and Y together and then X, Y and Z together.
Her readings are shown in Table 3.1.

Complete the headings in Table 3.1.
(c) [1] A student suggests that the current should remain constant when the voltmeter is used to measure potential differences across the different combinations of resistors.
State whether the readings in Table 3.1 support this suggestion.
Justify your answer by reference to the readings.
(d)(i) [2] Calculate, and record in Table 3.1, the resistance R of each combination of resistors.
Use the readings from Table 3.1 and the equation R = V/I.
(d)(ii) [1] For resistors in series, the total resistance of the combination is the sum of the individual resistances.
Use your results from Table 3.1 to calculate the resistances R_Y and R_Z of resistors Y and Z.
(e)(i) [2] The circuit components are to be rearranged so that
- resistors X, Y and Z are in parallel
- the ammeter will measure the current in the circuit
- the voltmeter will measure the potential difference across the resistors.

In the space below, draw a diagram of this circuit.
(e)(ii) [1] One student sets up the circuit as described in (e)(i).
She measures the current I_P in the circuit and the potential difference V_P across the resistors.
She uses these values to calculate the resistance R_P of the resistors in parallel.

R_P = 2.31 Ω

Use the student's result and your result from Table 3.1 to compare R_P with the resistance R_S of the three resistors connected in series.
Tick the box next to the description that most closely matches the results.

R_P = R_S
R_P = 10R_S
10R_P = R_S
None of these descriptions apply
-- mark scheme --
(a) [1] correct voltmeter symbol in parallel with X
(b) [3] I = 0.22 (A) | V = 1.1 (V) | A, V, Ω
(c) [1] statement matching results and 'currents the same within limits of experimental accuracy' / owtte
(d)(i) [2] R values 5.0/ecf, 14(.3478), 24/(23.8095) (Ω) | consistent 2 or consistent 3 sig figs
(d)(ii) [1] R_Y = 9.0 (Ω) and R_Z = 10 (Ω)
(e)(i) [2] 3 resistors in parallel arrangement and circuit symbols correct | voltmeter and ammeter in correct arrangement and circuit symbols correct
(e)(ii) [1] 10R_P = R_S
```
**Variant 1: OK** (solver: uncertain, blind score 9/11)
**Rewritten**
```
Some students are investigating a circuit containing different resistors.

They are using the circuit shown in Fig. 1. Resistors X, Y and Z are in series with a switch, a battery and an ammeter.

The student connects a voltmeter to measure the potential difference V across resistor X and measures the current I in the circuit.
The ammeter has a scale from 0 to 1.0 A with small divisions of 0.02 A. Its pointer is on the 21st small division, so it reads 0.42 A.
The voltmeter has a scale from 0 to 5 V with small divisions of 0.1 V. Its pointer is on the 14th small division, so it reads 1.4 V.

The student then connects the voltmeter to measure the potential difference V across the combination of resistors X and Y together and then across X, Y and Z together. Her readings are shown in Table 1.
resistor combination | I / /  | V / /  | R /
X |  |  | 
X and Y | 0.39 | 4.0 | 
X, Y and Z | 0.38 | 6.0 | 
[figure] circuit: supply battery, in series switch, ammeter, resistor X, resistor Y, resistor Z
(a) [1] On Fig. 1, draw the symbol for a voltmeter connected to measure the potential difference V across resistor X.
(b) [3] Use the meter readings described above to record in Table 1 the values of I and V for resistor X.
Complete the headings in Table 1.
(c) [1] A student suggests that the current should remain constant when the voltmeter is used to measure potential differences across the different combinations of resistors.
State whether the readings in Table 1 support this suggestion.
Justify your answer by reference to the readings.
(d)(i) [2] Calculate, and record in Table 1, the resistance R of each combination of resistors.
Use the readings from Table 1 and the equation R = V/I.
(d)(ii) [1] For resistors in series, the total resistance of the combination is the sum of the individual resistances.
Use your results from Table 1 to calculate the resistances R_{Y} and R_{Z} of resistors Y and Z.
(e)(i) [2] The circuit components are to be rearranged so that
- resistors X, Y and Z are in parallel
- the ammeter will measure the current in the circuit
- the voltmeter will measure the potential difference across the resistors.

In the space below, draw a diagram of this circuit.
(e)(ii) [1] One student sets up the circuit as described in (e)(i).
She measures the current I_{P} in the circuit and the potential difference V_{P} across the resistors.
She uses these values to calculate the resistance R_{P} of the resistors in parallel.

R_{P} = 3.16 Ω

Use the student's result and your result from Table 1 to compare R_{P} with the resistance R_{S} of the three resistors connected in series.
Tick the box next to the description that most closely matches the results.

R_{P} = R_{S}
R_{P} = 5R_{S}
5R_{P} = R_{S}
None of these descriptions apply
-- mark scheme --
(a) [1] B1 correct voltmeter symbol (circle with V) connected in parallel with X only
(b) [3] B1 I = 0.42 (A) | B1 V = 1.4 (V) | B1 headings I / A, V / V, R / Ω (all three units correct)
(c) [1] B1 Yes, supports, as the currents (0.42, 0.39, 0.38 A) are the same within the limits of experimental accuracy / differences are small owtte
(d)(i) [2] B1 R values 3.3 (3.33), 10.3 (10.256), 15.8 (15.789) (Ω), ecf from readings | B1 consistent 2 or consistent 3 significant figures
(d)(ii) [1] B1 R_{Y} = 6.9 (Ω) (6.92) and R_{Z} = 5.5 (Ω) (5.53), ecf from (d)(i)
(e)(i) [2] B1 three resistors in parallel arrangement with supply and correct circuit symbols | B1 ammeter in series with the supply and voltmeter in parallel across the resistors, correct symbols
(e)(ii) [1] B1 5R_{P} = R_{S} ticked (R_{S} = 15.8 Ω, 15.8/3.16 = 5.0)
```
changed: X: I 0.22 A -> 0.42 A, V 1.1 V -> 1.4 V; X and Y: I 0.23 A -> 0.39 A, V 3.3 V -> 4.0 V; X, Y and Z: I 0.21 A -> 0.38 A, V 5.0 V -> 6.0 V; R_P 2.31 ohm -> 3.16 ohm; Comparison options changed from factor 10 to factor 5; answer now 5R_P = R_S; Own values chosen where the suggested ones gave a series total smaller than R_X
notes: pictures: 1 redrawn, 2 described in words; check: the solver also lost marks on part (d)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: Reading is now described in words (21st division) rather than shown on a figure, so the scale-reading skill is slightly weakened; the scale divisions are inconsistent with the stated reading.
**Variant 2: OK** (solver: concern, blind score 10/11)
**Rewritten**
```
Some students are investigating a circuit containing different resistors.

They are using the circuit shown in Fig. 1. Resistors X, Y and Z are in series with a switch, a battery and an ammeter.

The student connects a voltmeter to measure the potential difference V across resistor X and measures the current I in the circuit.
The ammeter has a scale from 0 to 1.0 A with small divisions of 0.02 A. Its pointer is on the 15th small division, so it reads 0.30 A.
The voltmeter has a scale from 0 to 10 V with small divisions of 0.2 V. Its pointer is on the 12th small division, so it reads 2.4 V.

The student then connects the voltmeter to measure the potential difference V across the combination of resistors X and Y together and then across X, Y and Z together. Her readings are shown in Table 1.
resistor combination | I / /  | V / /  | R /
X |  |  | 
X and Y | 0.28 | 5.6 | 
X, Y and Z | 0.27 | 9.0 | 
[figure] circuit: supply battery, in series switch, ammeter, resistor X, resistor Y, resistor Z
(a) [1] On Fig. 1, draw the symbol for a voltmeter connected to measure the potential difference V across resistor X.
(b) [3] Use the meter readings described above to record in Table 1 the values of I and V for resistor X.
Complete the headings in Table 1.
(c) [1] A student suggests that the current should remain constant when the voltmeter is used to measure potential differences across the different combinations of resistors.
State whether the readings in Table 1 support this suggestion.
Justify your answer by reference to the readings.
(d)(i) [2] Calculate, and record in Table 1, the resistance R of each combination of resistors.
Use the readings from Table 1 and the equation R = V/I.
(d)(ii) [1] For resistors in series, the total resistance of the combination is the sum of the individual resistances.
Use your results from Table 1 to calculate the resistances R_{Y} and R_{Z} of resistors Y and Z.
(e)(i) [2] The circuit components are to be rearranged so that
- resistors X, Y and Z are in parallel
- the ammeter will measure the current in the circuit
- the voltmeter will measure the potential difference across the resistors.

In the space below, draw a diagram of this circuit.
(e)(ii) [1] One student sets up the circuit as described in (e)(i).
She measures the current I_{P} in the circuit and the potential difference V_{P} across the resistors.
She uses these values to calculate the resistance R_{P} of the resistors in parallel.

R_{P} = 4.17 Ω

Use the student's result and your result from Table 1 to compare R_{P} with the resistance R_{S} of the three resistors connected in series.
Tick the box next to the description that most closely matches the results.

R_{P} = R_{S}
R_{P} = 8R_{S}
8R_{P} = R_{S}
None of these descriptions apply
-- mark scheme --
(a) [1] B1 correct voltmeter symbol (circle with V) connected in parallel with X only
(b) [3] B1 I = 0.30 (A) | B1 V = 2.4 (V) | B1 headings I / A, V / V, R / Ω (all three units correct)
(c) [1] B1 Yes, supports, as the currents (0.30, 0.28, 0.27 A) are the same within the limits of experimental accuracy / differences are small owtte
(d)(i) [2] B1 R values 8.0, 20 (20.0), 33 (33.3) (Ω), ecf from readings | B1 consistent 2 or consistent 3 significant figures
(d)(ii) [1] R_Y = 12 (Ω) and R_Z = 13.3 (Ω) (accept 13 Ω if 33 Ω was used); from R_Y = R(XY) - R(X) = 20 - 8.0 and R_Z = R(XYZ) - R(XY) = 33.3 - 20; ecf from (d)(i) values
(e)(i) [2] B1 three resistors in parallel arrangement with supply and correct circuit symbols | B1 ammeter in series with the supply and voltmeter in parallel across the resistors, correct symbols
(e)(ii) [1] 8R_P = R_S ticked (R_S = 33.3 Ω from Table 1; 33.3 / 4.17 ≈ 8.0, so R_S = 8R_P)
```
changed: X: I 0.22 A -> 0.30 A, V 1.1 V -> 2.4 V (voltmeter scale now 0 to 10 V); X and Y: I 0.23 A -> 0.28 A, V 3.3 V -> 5.6 V; X, Y and Z: I 0.21 A -> 0.27 A, V 5.0 V -> 9.0 V; R_P 2.31 ohm -> 4.17 ohm; Comparison options changed from factor 10 to factor 8; answer now 8R_P = R_S; Own values chosen where the suggested ones gave a series total smaller than R_X
notes: pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: The table headings are incomplete (units missing) and the Fig. 1 voltmeter position and diagrams are described only in words, but the question is otherwise answerable; also the current measured by...; check: Voltmeter range changed to 0-10 V; the reading is given in words rather than from a figure, so the scale-reading skill is slightly reduced.; check: the mark scheme was corrected after review ((d)(ii) R_Y = 20 - 8.0 = 12 is correct and R_Z = 33.3 - 20 = 13.3 is correct. (e)(ii) 33.3/4.17 = 7.99, so 8R_P = R_S...); check: the mark scheme was corrected after review ((d)(ii) R_Z = 33.3 - 20 = 13.3 Ω is fine, but R_Y = 20 - 8.0 = 12 Ω is correct; the scheme's accepted alternatives are...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value recomputes correctly: 2.4/0.30 = 8.0 Ω, 5.6/0.28 = 20 Ω, 9.0/0.27 = 33.3 Ω, R_Y = 20 − 8.0 = 12 Ω, R_Z = 33.3 − 20 = 13.3 Ω (13...)

### numbers p6-273 (applicable: True, control right: False, 15 calls, $2.457)
**Original**
```
The IGCSE class is investigating current and potential difference using identical lamps in a circuit.

The circuit is shown in Fig. 3.1.
[figure] Circuit diagram. A power source and a switch are in series in the top wire. An ammeter (A), labelled 1, is in the left-hand wire. Two branches in parallel conne
[figure] Voltmeter scale (arc) labelled V, with a pivot dot below the arc. Scale marks: 0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0. No pointer is drawn.
[figure] Three ammeter dials, each scaled 0 to 1.0 with marks at 0, 0.2, 0.4, 0.6, 0.8, 1.0. Position 1: pointer is between 0.8 and 1.0, near 0.84. Position 2: pointer i
(a) [1] On Fig. 3.1, draw the symbol for a voltmeter connected to measure the potential difference V across the combination of lamps.
(b) [1] On Fig. 3.2, draw a pointer showing the voltmeter reading V = 1.9V.
(c)(i) [1] A student measures the current at positions 1, 2 and 3 in the circuit. Record the current at each position as shown on the ammeters in Fig. 3.3.
I1 = ............ I2 = ............ I3 = ............
(c)(ii) [0] Calculate the total current IC in the combination of lamps using the equation IC = I2 + I3.
IC = ............
(c)(iii) [1] Theory indicates that I1 = IC. Suggest why a student may find the two values to be different in this experiment.
(d) [2] The student decides to investigate the effect of changing the current I1, using a variable resistor (rheostat).

In the space below, copy the diagram shown in Fig. 3.1, but with the addition of a variable resistor connected at a suitable position for the investigation.
(e) [1] A student sets up the circuit as shown in Fig. 3.1. Neither of the two lamps in series glows. He suspects that one of the lamps is faulty.

Suggest how the apparatus may be used to find out which lamp is faulty.
-- mark scheme --
(a) [1] Voltmeter symbol and position correct
(b) [1] Pointer in correct position
(c)(i) [1] I1 = 0.84 A, I2 = 0.33 A, I3 = 0.50 A, all correct no significant figures penalty | Unit at least once and not contradicted
(c)(ii) [0] No mark awarded
(c)(iii) [1] Sensible comment about experimental inaccuracy e.g. difficulty in reading meter/scale or meter has a zero error
(d) [2] Circuit: correct symbol for variable resistor (not potential divider) | Variable resistor in a correct position
(e) [1] Workable solution, e.g. short circuit each in turn/exchange of lamp from other circuit branch/put lamps in parallel and check/use voltmeter to check pd across bulbs plus what is observed
```
**Variant 1: FAILED: the question has 5 distinct numbers but the original (with its picture) had 8: state every value the picture showed (the original's were 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 0.84), each with its own NEW value, in the opening text or the part texts** (solver: n/a)
**Rewritten**
```
The IGCSE class is investigating current and potential difference using identical lamps in a circuit. The circuit is shown in Fig. 1. A student measures the current at three positions in the circuit: position 1 is the ammeter in the left-hand wire, position 2 is the upper branch containing one lamp, and position 3 is the lower branch containing two lamps in series. The pointers on the three ammeters (each scale 0 to 1.0 A, with each small division 0.01 A) show the following: position 1 reads 0.42 A, position 2 reads 0.23 A and position 3 reads 0.18 A. The voltmeter that is used to measure the potential difference V across the combination of lamps is read from Fig. 2.
[figure] circuit: supply battery, in series switch, ammeter, parallel branches [['lamp L1'], ['lamp L2', 'lamp L3']]
[figure] voltmeter scale 0 to 2.5 V, numbered every 0.5, 5 small divisions per numbered one, showing 2.2
(a) [1] On Fig. 1, draw the symbol for a voltmeter connected to measure the potential difference V across the combination of lamps.
(b) [1] On Fig. 2, draw a pointer showing the voltmeter reading V = 2.2 V.
(c)(i) [1] Record the current at each position as shown by the ammeters in the description above.
I1 = ............ I2 = ............ I3 = ............
(c)(ii) [0] Calculate the total current IC in the combination of lamps using the equation IC = I2 + I3.
(c)(iii) [1] Theory indicates that I1 = IC. Suggest why a student may find the two values to be different in this experiment.
(d) [2] The student decides to investigate the effect of changing the current I1, using a variable resistor (rheostat). In the space below, copy the diagram shown in Fig. 1, but with the addition of a variable resistor connected at a suitable position for the investigation.
(e) [1] A student sets up the circuit as shown in Fig. 1. Neither of the two lamps in series glows. He suspects that one of the lamps is faulty. Suggest how the apparatus may be used to find out which lamp is faulty.
-- mark scheme --
(a) [1] B1 Voltmeter symbol (circle with V) drawn in parallel with the combination of lamps (across both branches, between the two junctions)
(b) [1] B1 Pointer drawn from the pivot to 2.2 V, i.e. one small division beyond the 2.0 mark (accept within half a small division)
(c)(i) [1] B1 I1 = 0.42 A, I2 = 0.23 A, I3 = 0.18 A, all correct; no significant figures penalty; unit at least once and not contradicted (these give IC = I2 + I3 = 0.23 + 0.18 = 0.41 A in part (c)(ii), which is not marked)
(c)(ii) [0] 
(c)(iii) [1] B1 Sensible comment about experimental inaccuracy, e.g. difficulty in reading the meter/scale, or a meter has a zero error (IC = 0.41 A compared with I1 = 0.42 A)
(d) [2] B1 Correct symbol for a variable resistor (not a potential divider) | B1 Variable resistor in series in the main loop, in a correct position (so that it changes the current I1)
(e) [1] B1 Workable solution, e.g. short circuit each lamp in turn / exchange a lamp with one from the other branch / put the lamps in parallel and check / use the voltmeter to check the pd across each lamp, plus what is observed
```
changed: voltmeter reading 1.9 V -> 2.2 V (Fig. 2 scale extended to 2.5 V, step 0.5 V); I1 0.84 A -> 0.42 A; I2 0.33 A -> 0.23 A; I3 0.50 A -> 0.18 A; IC now 0.41 A (shown in the mark scheme of (c)(i) and (c)(iii)); (c)(ii) is a 0-mark part so has no mark points and no working expression; ammeter dials replaced by values given in the text
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 2 redrawn, 1 described in words
**Variant 2: FAILED: the question has 5 distinct numbers but the original (with its picture) had 8: state every value the picture showed (the original's were 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 0.84), each with its own NEW value, in the opening text or the part texts** (solver: n/a)
**Rewritten**
```
The IGCSE class is investigating current and potential difference using identical lamps in a circuit. The circuit is shown in Fig. 1. A student measures the current at three positions in the circuit: position 1 is the ammeter in the left-hand wire, position 2 is the upper branch containing one lamp, and position 3 is the lower branch containing two lamps in series. The three ammeters each have a scale from 0 to 2.0 A, with numbered marks at 0, 0.5, 1.0, 1.5 and 2.0 A. Between each pair of numbered marks there are 10 small divisions, so each small division is 0.05 A. On the ammeter at position 1 the pointer is between the 1.0 and 1.5 marks, 8 small divisions above the 1.0 mark. On the ammeter at position 2 the pointer is between the 0.5 and 1.0 marks, 5 small divisions above the 0.5 mark. On the ammeter at position 3 the pointer is between the 0.5 and 1.0 marks, 2 small divisions above the 0.5 mark. The voltmeter used to measure the potential difference V across the combination of lamps has the scale shown in Fig. 2.
[figure] circuit: supply battery, in series switch, ammeter, parallel branches [['lamp L1'], ['lamp L2', 'lamp L3']]
[figure] voltmeter scale 0 to 2 V, numbered every 0.2, 5 small divisions per numbered one, showing 1.5
(a) [1] On Fig. 1, draw the symbol for a voltmeter connected to measure the potential difference V across the combination of lamps.
(b) [1] On Fig. 2, draw a pointer showing the voltmeter reading V = 1.5 V.
(c)(i) [1] Record the current at each position as shown by the ammeters in the description above.
I1 = ............ I2 = ............ I3 = ............
(c)(ii) [0] Calculate the total current IC in the combination of lamps using the equation IC = I2 + I3.
(c)(iii) [1] Theory indicates that I1 = IC. Suggest why a student may find the two values to be different in this experiment.
(d) [2] The student decides to investigate the effect of changing the current I1, using a variable resistor (rheostat). In the space below, copy the diagram shown in Fig. 1, but with the addition of a variable resistor connected at a suitable position for the investigation.
(e) [1] A student sets up the circuit as shown in Fig. 1. Neither of the two lamps in series glows. He suspects that one of the lamps is faulty. Suggest how the apparatus may be used to find out which lamp is faulty.
-- mark scheme --
(a) [1] B1 Voltmeter symbol (circle with V) drawn in parallel with the combination of lamps (across both branches, between the two junctions)
(b) [1] B1 Pointer drawn from the pivot to 1.5 V, i.e. midway between the 1.4 and 1.6 marks (accept within half a small division)
(c)(i) [1] B1 I1 = 1.40 A, I2 = 0.75 A, I3 = 0.60 A, all correct; no significant figures penalty; unit at least once and not contradicted
(c)(ii) [0] 
(c)(iii) [1] B1 Sensible comment about experimental inaccuracy, e.g. difficulty in reading the meter/scale, or a meter has a zero error (IC = 1.35 A, I1 = 1.40 A)
(d) [2] B1 Correct symbol for a variable resistor (not a potential divider) | B1 Variable resistor in series in the main loop, in a correct position (so that it changes the current I1)
(e) [1] B1 Workable solution, e.g. short circuit each lamp in turn / exchange a lamp with one from the other branch / put the lamps in parallel and check / use the voltmeter to check the pd across each lamp, plus what is observed
```
changed: voltmeter reading 1.9 V -> 1.5 V; ammeter scale 0 to 1.0 A (marks every 0.2 A) -> 0 to 2.0 A (marks every 0.5 A, small division 0.05 A), now described in words; I1 0.84 A -> 1.40 A (8 small divisions above the 1.0 mark); I2 0.33 A -> 0.75 A (5 small divisions above the 0.5 mark); I3 0.50 A -> 0.60 A (2 small divisions above the 0.5 mark); IC now 1.35 A (0 marks, so shown only in the (c)(iii) mark point); ammeter dials (original Fig. 3) replaced by values and pointer positions given in the text
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 2 redrawn, 1 described in words
**Variant 3: OK** (solver: uncertain, blind score 7/7)
**Rewritten**
```
The IGCSE class is investigating current and potential difference using identical lamps in a circuit. The circuit is shown in Fig. 1. The ammeter at position 1 is in the main wire. Position 2 is the upper branch, which contains one lamp. Position 3 is the lower branch, which contains two lamps in series. Fig. 2 shows the scale of a voltmeter, which reads from 0 to 3 V. Each of the three ammeters has a scale from 0 to 1.50 A, with numbered marks every 0.25 A and 5 small divisions between the marks. The pointer of the ammeter at position 1 is slightly past the 0.75 A mark, at 0.77 A. The pointer at position 2 is slightly past the 0.50 A mark, at 0.52 A. The pointer at position 3 is slightly past the 0.25 A mark, at 0.26 A.
[figure] circuit: supply cell, in series switch, ammeter, parallel branches [['lamp L1'], ['lamp L2', 'lamp L3']]
[figure] voltmeter scale 0 to 3 V, numbered every 1, 10 small divisions per numbered one, showing 1.3
(a) [1] On Fig. 1, draw the symbol for a voltmeter connected to measure the potential difference V across the combination of lamps.
(b) [1] On Fig. 2, draw a pointer showing the voltmeter reading V = 1.3 V.
(c)(i) [1] A student measures the current at positions 1, 2 and 3 in the circuit. Record the current at each position as shown on the ammeters described above.
I1 = ............ I2 = ............ I3 = ............
(c)(ii) [0] Calculate the total current IC in the combination of lamps using the equation IC = I2 + I3.
(c)(iii) [1] Theory indicates that I1 = IC. Suggest why a student may find the two values to be different in this experiment.
(d) [2] The student decides to investigate the effect of changing the current I1, using a variable resistor (rheostat). In the space below, copy the diagram shown in Fig. 1, but with the addition of a variable resistor connected at a suitable position for the investigation.
(e) [1] A student sets up the circuit as shown in Fig. 1. Neither of the two lamps in series glows. He suspects that one of the lamps is faulty. Suggest how the apparatus may be used to find out which lamp is faulty.
-- mark scheme --
(a) [1] B1 Voltmeter symbol (circle with V) drawn in parallel across the whole parallel combination of lamps (between the two junctions)
(b) [1] B1 Pointer drawn from the pivot to the 1.3 V position (three small divisions past the 1 V mark)
(c)(i) [1] B1 I1 = 0.77 A, I2 = 0.52 A, I3 = 0.26 A, all correct, unit given at least once and not contradicted
(c)(ii) [0] 
(c)(iii) [1] B1 Sensible comment about experimental inaccuracy, e.g. difficulty in reading the meter scale, or a meter has a zero error (IC = 0.78 A and I1 = 0.77 A differ slightly)
(d) [2] B1 Correct symbol for a variable resistor (not a potential divider) | B1 Variable resistor in series in the main wire (e.g. next to the ammeter at position 1 or the switch), not in a branch
(e) [1] B1 Workable solution, e.g. short circuit each lamp in turn / exchange a lamp with one from another branch / use a voltmeter to check the pd across each lamp, plus what is observed
```
changed: voltmeter reading 1.9 V -> 1.3 V; voltmeter scale 0 to 2.0 V -> 0 to 3 V; ammeter scale 0 to 1.0 A -> 0 to 1.50 A, marks every 0.25 A; I1 0.84 A -> 0.77 A; I2 0.33 A -> 0.52 A; I3 0.50 A -> 0.26 A; IC 0.83 A -> 0.78 A (0-mark part, value shown in the (c)(iii) mark scheme); supply drawn as a cell
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: corrected after the checks found: part (c)(ii): the working gives 0.78, which no mark point shows: check the science and the arithmetic; pictures: 2 redrawn, 1 described in words; check: Ammeter scale changed to 0-1.50 A with 0.25 A marks and 5 small divisions (0.05 A each), so readings like 0.77 A need interpolation between divisions. This is slightly harder than the original 0-1.0...
**Variant 4: OK** (solver: uncertain, blind score 7/7)
**Rewritten**
```
The IGCSE class is investigating current and potential difference using identical lamps in a circuit. The circuit is shown in Fig. 1. The ammeter at position 1 is in the main wire. Position 2 is the upper branch, which contains one lamp. Position 3 is the lower branch, which contains two lamps in series. Fig. 2 shows the scale of a voltmeter, which reads from 0 to 4 V. Each of the three ammeters has a scale from 0 to 1.50 A, with numbered marks every 0.25 A and 5 small divisions between the marks. The pointer of the ammeter at position 1 is between the 1.00 A and 1.25 A marks, at 1.16 A. The pointer at position 2 is slightly past the 0.75 A mark, at 0.78 A. The pointer at position 3 is between the 0.25 A and 0.50 A marks, at 0.39 A.
[figure] circuit: supply battery, in series switch, ammeter, parallel branches [['lamp L1'], ['lamp L2', 'lamp L3']]
[figure] voltmeter scale 0 to 4 V, numbered every 1, 10 small divisions per numbered one, showing 1.2
(a) [1] On Fig. 1, draw the symbol for a voltmeter connected to measure the potential difference V across the combination of lamps.
(b) [1] On Fig. 2, draw a pointer showing the voltmeter reading V = 1.2 V.
(c)(i) [1] A student measures the current at positions 1, 2 and 3 in the circuit. Record the current at each position as shown on the ammeters described above.
I1 = ............ I2 = ............ I3 = ............
(c)(ii) [0] Calculate the total current IC in the combination of lamps using the equation IC = I2 + I3.
(c)(iii) [1] Theory indicates that I1 = IC. Suggest why a student may find the two values to be different in this experiment.
(d) [2] The student decides to investigate the effect of changing the current I1, using a variable resistor (rheostat). In the space below, copy the diagram shown in Fig. 1, but with the addition of a variable resistor connected at a suitable position for the investigation.
(e) [1] A student sets up the circuit as shown in Fig. 1. Neither of the two lamps in series glows. He suspects that one of the lamps is faulty. Suggest how the apparatus may be used to find out which lamp is faulty.
-- mark scheme --
(a) [1] B1 Voltmeter symbol (circle with V) drawn in parallel across the whole parallel combination of lamps (between the two junctions)
(b) [1] B1 Pointer drawn from the pivot to the 1.2 V position (two small divisions past the 1 V mark)
(c)(i) [1] B1 I1 = 1.16 A, I2 = 0.78 A, I3 = 0.39 A, all correct, unit given at least once and not contradicted
(c)(ii) [0] 
(c)(iii) [1] B1 Sensible comment about experimental inaccuracy, e.g. difficulty in reading the meter scale, or a meter has a zero error (IC = 1.17 A and I1 = 1.16 A differ slightly)
(d) [2] B1 Correct symbol for a variable resistor (not a potential divider) | B1 Variable resistor in series in the main wire (e.g. next to the ammeter at position 1 or the switch), not in a branch
(e) [1] B1 Workable solution, e.g. short circuit each lamp in turn / exchange a lamp with one from another branch / use a voltmeter to check the pd across each lamp, plus what is observed
```
changed: voltmeter reading 1.9 V -> 1.2 V; voltmeter scale 0 to 2.0 V -> 0 to 4 V; ammeter scale 0 to 1.0 A -> 0 to 1.50 A, marks every 0.25 A; I1 0.84 A -> 1.16 A; I2 0.33 A -> 0.78 A; I3 0.50 A -> 0.39 A; IC 0.83 A -> 1.17 A (0-mark part, answer given in the (c)(iii) note); supply drawn as a battery
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: corrected after the checks found: part (c)(ii): the working gives 1.17, which no mark point shows: check the science and the arithmetic; pictures: 2 redrawn, 1 described in words; check: Ammeter scale changed to 0-1.50 A with 0.05 A divisions, so readings such as 1.16 A and 0.39 A need interpolation between marks. This is slightly harder than the original. The (c)(ii) mark scheme is...
**Variant 5: FAILED: not needed (enough variants already)** (solver: uncertain, blind score 7/7)
**Rewritten**
```
The IGCSE class is investigating current and potential difference using identical lamps in a circuit. The circuit is shown in Fig. 1. The ammeter at position 1 is in the main wire. Position 2 is the upper branch, which contains one lamp. Position 3 is the lower branch, which contains two lamps in series. Fig. 2 shows the scale of a voltmeter, which reads from 0 to 5 V. Each of the three ammeters has a scale from 0 to 1.50 A, with numbered marks every 0.25 A and 5 small divisions between the marks. The pointer of the ammeter at position 1 is between the 1.25 A and 1.50 A marks, at 1.34 A. The pointer at position 2 is between the 0.75 A and 1.00 A marks, at 0.89 A. The pointer at position 3 is between the 0.25 A and 0.50 A marks, at 0.44 A.
[figure] circuit: supply dc, in series switch, ammeter, parallel branches [['lamp L1'], ['lamp L2', 'lamp L3']]
[figure] voltmeter scale 0 to 5 V, numbered every 1, 10 small divisions per numbered one, showing 2.4
(a) [1] On Fig. 1, draw the symbol for a voltmeter connected to measure the potential difference V across the combination of lamps.
(b) [1] On Fig. 2, draw a pointer showing the voltmeter reading V = 2.4 V.
(c)(i) [1] A student measures the current at positions 1, 2 and 3 in the circuit. Record the current at each position as shown on the ammeters described above.
I1 = ............ I2 = ............ I3 = ............
(c)(ii) [0] Calculate the total current IC in the combination of lamps using the equation IC = I2 + I3.
(c)(iii) [1] Theory indicates that I1 = IC. Suggest why a student may find the two values to be different in this experiment.
(d) [2] The student decides to investigate the effect of changing the current I1, using a variable resistor (rheostat). In the space below, copy the diagram shown in Fig. 1, but with the addition of a variable resistor connected at a suitable position for the investigation.
(e) [1] A student sets up the circuit as shown in Fig. 1. Neither of the two lamps in series glows. He suspects that one of the lamps is faulty. Suggest how the apparatus may be used to find out which lamp is faulty.
-- mark scheme --
(a) [1] B1 Voltmeter symbol (circle with V) drawn in parallel across the whole parallel combination of lamps (between the two junctions)
(b) [1] B1 Pointer drawn from the pivot to the 2.4 V position (four small divisions past the 2 V mark)
(c)(i) [1] B1 I1 = 1.34 A, I2 = 0.89 A, I3 = 0.44 A, all correct, unit given at least once and not contradicted
(c)(ii) [0] 
(c)(iii) [1] B1 Sensible comment about experimental inaccuracy, e.g. difficulty in reading the meter scale, or a meter has a zero error (IC = 1.33 A and I1 = 1.34 A differ slightly)
(d) [2] B1 Correct symbol for a variable resistor (not a potential divider) | B1 Variable resistor in series in the main wire (e.g. next to the ammeter at position 1 or the switch), not in a branch
(e) [1] B1 Workable solution, e.g. short circuit each lamp in turn / exchange a lamp with one from another branch / use a voltmeter to check the pd across each lamp, plus what is observed
```
changed: voltmeter reading 1.9 V -> 2.4 V; voltmeter scale 0 to 2.0 V -> 0 to 5 V; ammeter scale 0 to 1.0 A -> 0 to 1.50 A, marks every 0.25 A; I1 0.84 A -> 1.34 A; I2 0.33 A -> 0.89 A; I3 0.50 A -> 0.44 A; IC 0.83 A -> 1.33 A; supply drawn as a d.c. supply
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: corrected after the checks found: part (c)(ii): the working gives 1.33, which no mark point shows: check the science and the arithmetic; pictures: 2 redrawn, 1 described in words; check: Ammeter scale changed to 0-1.50 A with 0.05 A divisions, so readings such as 1.34 A need interpolation. The stated pointer positions (e.g. 1.34 A, 0.89 A, 0.44 A) do not fall on the 0.05 A divisions...

### numbers p6-283 (applicable: True, control right: True, 7 calls, $0.819)
**Original**
```
A student investigates the cooling of hot water in a beaker.

She uses the apparatus shown in Fig. 2.1.
t / s | θ / °C
0 | 93.0
30 | 90.5
60 | 88.5
90 | 87.0
120 | 85.5
150 | 84.0
180 | 83.0
210 | 82.0
240 | 81.5
270 | 81.0
[figure] Apparatus diagram: an empty beaker on a bench, and a thermometer held by a clamp on a retort stand standing on the bench. The thermometer bulb is near the bench
(a) [1] Record room temperature θR shown on the thermometer in Fig. 2.1.

θR =
(b) [1] The student pours hot water into the beaker and records the initial temperature θ in Table 2.1. She then records the temperature θ every 30 s. Her values are shown in Table 2.1.

Describe one technique that you use to ensure that temperature readings in this type of experiment are as accurate as possible.
(c) [1] Estimate what the temperature θ300 is at 300 s. Use the readings from Table 2.1 to guide you.

θ300 = ............ °C
(d)(i) [1] Calculate the average cooling rate x1 during the first 90 s of the experiment. Use the readings from Table 2.1 and the equation:

x1 = (θ0 − θ90) / T

where T = 90 s and θ0 and θ90 are the temperatures at t = 0 and t = 90 s.
Include the unit for the cooling rate.

x1 =
(d)(ii) [1] Calculate the average cooling rate x2 during the middle 90 s of the experiment. Use the readings from Table 2.1 and the equation:

x2 = (θ90 − θ180) / T

where T = 90 s and θ90 and θ180 are the temperatures at t = 90 s and t = 180 s.

x2 =
(d)(iii) [1] Calculate the average cooling rate x3 during the last 90 s of the experiment. Use the readings from Table 2.1 and the equation:

x3 = (θ180 − θ270) / T

where T = 90 s and θ180 and θ270 are the temperatures at t = 180 s and t = 270 s.

x3 =
(e)(i) [1] Use your results from (d) to describe the overall pattern of the rate of cooling of the water in the experiment. Justify your answer by reference to your results.
(e)(ii) [1] Estimate the final temperature θF of the water after several hours.

θF =
(f)(i) [2] Another student does the same experiment. He starts with the hot water at a lower initial temperature.

Suggest how his cooling rates are likely to compare with those in (b). Use your results to explain your answer.

suggestion
explanation
(f)(ii) [1] State one variable, other than the initial water temperature, that the student needs to control.
-- mark scheme --
(a) [1] θR = 21 (°C)
(b) [1] read scale perpendicularly / or words to that effect (e.g. at eye level, at right angles)
(c) [1] 81.0 > θ300 >= 80.5 (°C)
(d)(i) [1] x1 = 0.067 AND x2 = 0.044 AND x3 = 0.022
(d)(ii) [1] units °C / s
(d)(iii) [1] consistent 2 or consistent 3 significant figures
(e)(i) [1] description matching results e.g. 'cooling rate falls steadily as time goes on' AND reference to cooling rate values to show this
(e)(ii) [1] θF near or equal to θR
(f)(i) [2] cooling rates likely to be lower | (e.g.) x2 lower than x1 and second 90 s has lower starting temperature
(f)(ii) [1] any one suitable control variable from: volume of water; size / material of beaker; room temperature / other valid environmental factor
```
**Variant 1: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
A student investigates the cooling of hot water in a beaker. An empty beaker stands on a bench. A thermometer is held by a clamp on a retort stand on the bench, with its bulb in the air near the bench and not in the beaker. The thermometer scale has numbered marks at 10 °C and 20 °C, with 1 °C between each small division. The top of the liquid column is 1 small division above the 10 °C mark. The student pours hot water into the beaker and records the initial temperature θ in Table 1. She then records the temperature θ every 43 s. Her values are shown in Table 1.
t / s | θ / °C
0 | 71.0
43 | 66.0
86 | 63.0
129 | 60.5
172 | 58.5
215 | 57.5
258 | 56.0
301 | 55.0
344 | 54.5
387 | 54.0
(a) [1] Record room temperature θ_{R} shown on the thermometer described above.
(b) [1] Describe one technique that you use to ensure that temperature readings in this type of experiment are as accurate as possible.
(c) [1] Estimate what the temperature θ_{430} is at 430 s. Use the readings from Table 1 to guide you.
(d)(i) [1] Calculate the average cooling rate x_{1} during the first 129 s of the experiment. Use the readings from Table 1 and the equation: x_{1} = (θ_{0} − θ_{129}) / T where T = 129 s and θ_{0} and θ_{129} are the temperatures at t = 0 and t = 129 s. Include the unit for the cooling rate.
(d)(ii) [1] Calculate the average cooling rate x_{2} during the middle 129 s of the experiment. Use the readings from Table 1 and the equation: x_{2} = (θ_{129} − θ_{258}) / T where T = 129 s and θ_{129} and θ_{258} are the temperatures at t = 129 s and t = 258 s.
(d)(iii) [1] Calculate the average cooling rate x_{3} during the last 129 s of the experiment. Use the readings from Table 1 and the equation: x_{3} = (θ_{258} − θ_{387}) / T where T = 129 s and θ_{258} and θ_{387} are the temperatures at t = 258 s and t = 387 s.
(e)(i) [1] Use your results from (d) to describe the overall pattern of the rate of cooling of the water in the experiment. Justify your answer by reference to your results.
(e)(ii) [1] Estimate the final temperature θ_{F} of the water after several hours.
(f)(i) [2] Another student does the same experiment. He starts with the hot water at a lower initial temperature. Suggest how his cooling rates are likely to compare with those in (d). Use your results to explain your answer.
(f)(ii) [1] State one variable, other than the initial water temperature, that the student needs to control.
-- mark scheme --
(a) [1] θ_{R} = 11 (°C)
(b) [1] read scale perpendicularly / or words to that effect (e.g. at eye level, at right angles)
(c) [1] 54.0 > θ_{430} >= 53.0 (°C)
(d)(i) [1] x_{1} = 0.081 (0.0814) °C / s (unit required)
(d)(ii) [1] x_{2} = 0.035 (0.0349) °C / s
(d)(iii) [1] x_{3} = 0.016 (0.0155) °C / s, given to the same number of significant figures as x_{1} and x_{2} (2 or 3 consistently)
(e)(i) [1] cooling rate falls steadily as time goes on AND reference to the cooling rate values (e.g. 0.081 > 0.035 > 0.016 °C / s)
(e)(ii) [1] θ_{F} near or equal to θ_{R} (about 11 °C)
(f)(i) [2] suggestion: cooling rates likely to be lower | explanation: e.g. x_{2} is lower than x_{1} because the water starts the second interval at a lower temperature (smaller difference from room temperature)
(f)(ii) [1] any one suitable control variable from: volume of water; size / material of beaker; room temperature / other valid environmental factor
```
changed: thermometer reading 21 °C -> 11 °C (scale marks 20 and 10 instead of 30 and 20); time interval 30 s -> 43 s; T 90 s -> 129 s; times 0 to 387 s; temperatures changed to 71.0, 66.0, 63.0, 60.5, 58.5, 57.5, 56.0, 55.0, 54.5, 54.0; estimate time 300 s -> 430 s; answers: x1 0.081, x2 0.035, x3 0.016 °C/s, θ300 estimate 53.0 to 54.0, θF about 11 °C
notes: the original's picture is left out and described in words; check: Intervals changed to 43 s and 129 s, so the division is slightly harder by hand. The (c) range is workable.
**Variant 2: OK** (solver: agree, blind score 11/11)
**Rewritten**
```
A student investigates the cooling of hot water in a beaker. An empty beaker stands on a bench. A thermometer is held by a clamp on a retort stand on the bench, with its bulb in the air near the bench and not in the beaker. The thermometer scale has numbered marks at 15 °C and 25 °C, with 1 °C between each small division, and a mark for 5 °C is partly visible below the 15 °C mark. The top of the liquid column is 2 small divisions above the 15 °C mark. The student pours hot water into the beaker and records the initial temperature θ in Table 1. She then records the temperature θ every 37 s. Her values are shown in Table 1.
t / s | θ / °C
0 | 88.0
37 | 80.0
74 | 75.0
111 | 71.0
148 | 67.5
185 | 65.0
222 | 63.0
259 | 61.5
296 | 60.5
333 | 59.5
(a) [1] Record room temperature θ_{R} shown on the thermometer described above.
(b) [1] Describe one technique that you use to ensure that temperature readings in this type of experiment are as accurate as possible.
(c) [1] Estimate what the temperature θ_{370} is at 370 s. Use the readings from Table 1 to guide you.
(d)(i) [1] Calculate the average cooling rate x_{1} during the first 111 s of the experiment. Use the readings from Table 1 and the equation: x_{1} = (θ_{0} − θ_{111}) / T where T = 111 s and θ_{0} and θ_{111} are the temperatures at t = 0 and t = 111 s. Include the unit for the cooling rate.
(d)(ii) [1] Calculate the average cooling rate x_{2} during the middle 111 s of the experiment. Use the readings from Table 1 and the equation: x_{2} = (θ_{111} − θ_{222}) / T where T = 111 s and θ_{111} and θ_{222} are the temperatures at t = 111 s and t = 222 s.
(d)(iii) [1] Calculate the average cooling rate x_{3} during the last 111 s of the experiment. Use the readings from Table 1 and the equation: x_{3} = (θ_{222} − θ_{333}) / T where T = 111 s and θ_{222} and θ_{333} are the temperatures at t = 222 s and t = 333 s.
(e)(i) [1] Use your results from (d) to describe the overall pattern of the rate of cooling of the water in the experiment. Justify your answer by reference to your results.
(e)(ii) [1] Estimate the final temperature θ_{F} of the water after several hours.
(f)(i) [2] Another student does the same experiment. He starts with the hot water at a lower initial temperature. Suggest how his cooling rates are likely to compare with those in (d). Use your results to explain your answer.
(f)(ii) [1] State one variable, other than the initial water temperature, that the student needs to control.
-- mark scheme --
(a) [1] θ_{R} = 17 (°C)
(b) [1] read scale perpendicularly / or words to that effect (e.g. at eye level, at right angles)
(c) [1] 59.5 > θ_{370} >= 58.0 (°C)
(d)(i) [1] x_{1} = 0.15 (0.153) °C / s (unit required)
(d)(ii) [1] x_{2} = 0.072 (0.0721) °C / s
(d)(iii) [1] x_{3} = 0.032 (0.0315) °C / s, given to the same number of significant figures as x_{1} and x_{2} (2 or 3 consistently)
(e)(i) [1] cooling rate falls steadily as time goes on AND reference to the cooling rate values (e.g. 0.15 > 0.072 > 0.032 °C / s)
(e)(ii) [1] θ_{F} near or equal to θ_{R} (about 17 °C)
(f)(i) [2] suggestion: cooling rates likely to be lower | explanation: e.g. x_{2} is lower than x_{1} because the water starts the second interval at a lower temperature (smaller difference from room temperature)
(f)(ii) [1] any one suitable control variable from: volume of water; size / material of beaker; room temperature / other valid environmental factor
```
changed: thermometer scale marks 30 and 20 (10 partly visible) -> 25 and 15 (5 partly visible), each stated in the text; liquid column top about 21 °C -> 2 small divisions above the 15 °C mark, so room temperature 21 °C -> 17 °C; time interval 30 s -> 37 s; T 90 s -> 111 s; times 0 to 333 s; temperatures changed to 88.0, 80.0, 75.0, 71.0, 67.5, 65.0, 63.0, 61.5, 60.5, 59.5; estimate time 300 s -> 370 s; answers: x1 0.153, x2 0.072, x3 0.032 °C/s, θ370 estimate 58.0 to 59.5, θF about 17 °C
notes: check: corrected after the checks found: the question has 15 distinct numbers but the original (with its picture) had 17: state every value the picture showed (the original's were 20, 21, 30), each...; the original's picture is left out and described in words; check: Intervals changed to 37 s and 111 s, so the division is slightly harder by hand. The thermometer scale (15 and 25 marks) differs but the skills are the same.

### numbers p6-292 (applicable: True, control right: False, 13 calls, $1.138)
**Original**
```
A student investigates the balancing of a metre rule.

Fig. 3.1 shows the set-up.
P / N | a / cm | 1/P / 
1.0 | 80.0 | 1.00
2.0 | 59.5 | 0.50
3.0 | 54.5 | 0.33
4.0 | 50.4 | 0.25
5.0 | 47.8 | 0.20
[figure] Metre rule lying horizontally on a triangular pivot on a bench. The pivot is at point S, near the middle of the rule. The 0 end is at the left, the 90.0 cm mark
[figure] Metre rule viewed from above, 0 at left and 100 at right, with a vertical line marking the top of the pivot and the point S below it. A magnified circle shows t
(a) [1] The student places the metre rule on the pivot so that the metre rule is as near as possible to being balanced. Fig. 3.2 shows the position of the pivot.

Record the scale reading S on the metre rule at the point where the rule balances on the pivot.

S = .................... cm
(b) [1] The metre rule is 4 mm thick. The pivot is under the metre rule. The scale is on the top of the metre rule. Suggest how you would obtain an accurate value of the scale reading S.
(c) [1] The student places an object Q with its centre on the metre rule at the 90.0 cm mark. The position of Q is not changed during the experiment.
He places a load P of weight P = 1.0 N on the metre rule.
He adjusts the position of load P so that the metre rule is as near as possible to being balanced with the pivot directly below the scale reading S.
He records, in Table 3.1, the distance a from the centre of load P to the centre of load Q.
He repeats the procedure using loads of weight P = 2.0 N, 3.0 N, 4.0 N and 5.0 N.
He records all the values of a in Table 3.1.

Complete the column headings in Table 3.1 by inserting the unit in the 1/P column.
(d) [4] Plot a graph of a / cm (y-axis) against 1/P (x-axis). Start the y-axis at a / cm = 30.
(e) [3] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.

G = ....................
(f) [1] The gradient G is numerically equal to the distance d between the pivot and the centre of load Q. Record the value of d to a suitable number of significant figures for this experiment.

d = .................... cm
-- mark scheme --
(a) [1] S = 48.8 (cm)
(b) [1] perpendicular viewing (of scale)
(c) [1] 1/N or N^-1
(d) [4] axes correctly labelled with quantity and unit and correct way round | suitable scales with a axis starting from 30 | all plots correct to 1/2 small square | good line judgement with thin continuous line
(e) [3] triangle method clearly shown on graph | (triangle) covering at least 1/2 of candidate's line between the extreme plots | G = 40.0 ± 1.0 (i.e. any answer between 39.0 and 41.0 inclusive)
(f) [1] d = G and given to 2 or 3 significant figures
```
**Variant 1: OK** (solver: uncertain, blind score 9/11)
**Rewritten**
```
A student investigates the balancing of a metre rule. The metre rule lies horizontally on a triangular pivot on a bench, with the 0 end at the left and the 100 cm end at the right. The metre rule is 6 mm thick and the pivot is under the metre rule. The scale is on the top of the metre rule. The student places the metre rule on the pivot so that the metre rule is as near as possible to being balanced. A magnified view of the scale around the pivot shows the numbered marks 45, 46, 47, 48 and 49 cm, with small divisions of 0.1 cm between them. The top of the pivot is directly below a point on the scale that is 0.3 cm beyond the 46 cm mark, towards the 100 cm end.
P / N | a / cm | 1/P / 
1.0 | 63.4 | 1.00
1.5 | 52.8 | 0.67
2.5 | 44.4 | 0.40
3.5 | 40.9 | 0.29
6.0 | 37.0 | 0.17
(a) [1] Record the scale reading S on the metre rule at the point where the rule balances on the pivot.
(b) [1] The metre rule is 6 mm thick. The pivot is under the metre rule. The scale is on the top of the metre rule. Suggest how you would obtain an accurate value of the scale reading S.
(c) [1] The student places an object Q with its centre on the metre rule at the 78.0 cm mark. The position of Q is not changed during the experiment. He places a load P of weight P = 1.0 N on the metre rule. He adjusts the position of load P so that the metre rule is as near as possible to being balanced with the pivot directly below the scale reading S. He records, in Table 1, the distance a from the centre of load P to the centre of load Q. He repeats the procedure using loads of weight P = 1.5 N, 2.5 N, 3.5 N and 6.0 N. He records all the values of a in Table 1. Complete the column headings in Table 1 by inserting the unit in the 1/P column.
(d) [4] Plot a graph of a / cm (y-axis) against 1/P (x-axis). Start the y-axis at a / cm = 20.
(e) [3] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(f) [1] The gradient G is numerically equal to the distance d between the pivot and the centre of load Q. Record the value of d to a suitable number of significant figures for this experiment.
-- mark scheme --
(a) [1] B1 S = 46.3 (cm)
(b) [1] B1 perpendicular viewing (of scale) OR eye directly above the scale reading / view from directly above
(c) [1] B1 1/N or N^-1 (in the 1/P heading)
(d) [4] B1 axes correctly labelled with quantity and unit and correct way round | B1 suitable scales with a axis starting from 20 | B1 all plots correct to 1/2 small square | B1 good line judgement with thin continuous line
(e) [3] B1 triangle method clearly shown on graph | B1 triangle covering at least 1/2 of candidate's line between the extreme plots | A1 G = 31.8 ± 1.0 (i.e. any answer between 30.8 and 32.8 inclusive)
(f) [1] B1 d = G and given to 2 or 3 significant figures
```
changed: thickness 4 mm -> 6 mm; pivot reading S 48.8 cm -> 46.3 cm; numbered marks shown on the magnified scale 48, 49, 50, 51, 52 cm -> 45, 46, 47, 48, 49 cm (stated in the opening text); Q position 90.0 cm -> 78.0 cm; loads P 1.0, 2.0, 3.0, 4.0, 5.0 N -> 1.0, 1.5, 2.5, 3.5, 6.0 N; 1/P values recalculated: 1.00, 0.67, 0.40, 0.29, 0.17; a values 80.0, 59.5, 54.5, 50.4, 47.8 -> 63.4, 52.8, 44.4, 40.9, 37.0; y-axis start 30 -> 20; gradient answer 40.0 -> 31.8 (±1.0); the figures are replaced by a text description of the set-up, the 0 and 100 cm ends and the magnified scale near the pivot
notes: check: corrected after the checks found: the question has 18 distinct numbers but the original (with its picture) had 20: state every value the picture showed (the original's were 48, 48.8, 49, 50...; the original's picture is left out and described in words; check: the solver raised a concern: The unit for 1/P is missing from the table header, and the question gives no value for the axis intercept, so the graph data are not an exact straight line. This is only a minor inconsistency. Also...; check: the solver also lost marks on part (e) of the ORIGINAL, so this is not held against the variant: please check that part
**Variant 2: OK** (solver: uncertain, blind score 9/11)
**Rewritten**
```
A student investigates the balancing of a metre rule. The metre rule lies horizontally on a triangular pivot on a bench, near the middle of the rule. The 0 end is at the left and the 100 cm end is at the right. The metre rule is 2 mm thick and the pivot is under the metre rule. The scale is on the top of the metre rule. The student places the metre rule on the pivot so that the metre rule is as near as possible to being balanced. Looking at the scale from directly above, the part of the scale near the pivot is numbered 51, 52, 53, 54 and 55 (in cm), with small divisions of 0.1 cm between the numbers. The top of the pivot is directly below a point on the scale that is 0.2 cm beyond the 53 cm mark, towards the 100 cm end. The 74.0 cm mark is on the right of the pivot.
P / N | a / cm | 1/P / 
1.0 | 41.6 | 1.00
1.6 | 33.9 | 0.63
2.5 | 29.1 | 0.40
3.2 | 27.3 | 0.31
8.0 | 23.4 | 0.13
(a) [1] Record the scale reading S on the metre rule at the point where the rule balances on the pivot.
(b) [1] The metre rule is 2 mm thick. The pivot is under the metre rule. The scale is on the top of the metre rule. Suggest how you would obtain an accurate value of the scale reading S.
(c) [1] The student places an object Q with its centre on the metre rule at the 74.0 cm mark. The position of Q is not changed during the experiment. He places a load P of weight P = 1.0 N on the metre rule. He adjusts the position of load P so that the metre rule is as near as possible to being balanced with the pivot directly below the scale reading S. He records, in Table 1, the distance a from the centre of load P to the centre of load Q. He repeats the procedure using loads of weight P = 1.6 N, 2.5 N, 3.2 N and 8.0 N. He records all the values of a in Table 1. Complete the column headings in Table 1 by inserting the unit in the 1/P column.
(d) [4] Plot a graph of a / cm (y-axis) against 1/P (x-axis). Start the y-axis at a / cm = 15.
(e) [3] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(f) [1] The gradient G is numerically equal to the distance d between the pivot and the centre of load Q. Record the value of d to a suitable number of significant figures for this experiment.
-- mark scheme --
(a) [1] B1 S = 53.2 (cm)
(b) [1] B1 Use a set square / vertical ruler / plumb line (placed against the side of the pivot) to transfer the pivot position up to the scale on the top of the rule, to allow for the 2 mm thickness. Also accept a ruler held vertically with the eye level with it, or a mark at the pivot position carried up to the scale, with the scale read perpendicularly. Ignore 'repeat and average'.
(c) [1] B1 1/N or N^-1 (in the 1/P heading)
(d) [4] B1 axes correctly labelled with quantity and unit and correct way round | B1 suitable scales with a axis starting from 15 | B1 all plots correct to 1/2 small square | B1 good line judgement with thin continuous line
(e) [3] B1 Triangle method clearly shown on the graph: a large triangle is drawn, or read-off points are marked on the best-fit line (not simply table values that are off the line). | B1 Triangle (Δx) covers at least half of the candidate's line, i.e. Δ(1/P) of at least about 0.43, with the read-offs taken from the line and correctly read to half a small square. | A1 G = 20.9 (cm), accept 19.9 to 21.9 inclusive, from (41.6 - 23.4)/(1.00 - 0.13) = 18.2/0.87 = 20.9. Accept ecf from the candidate's own line. Unit cm is required but is not penalised twice.
(f) [1] B1 d = G, e.g. d = 20.9 cm (ecf from (e)), given to 2 or 3 significant figures. Accept 21 cm or 20.8 cm (= 74.0 - 53.2). Do not accept 1 s.f. or 4 s.f. Unit cm required.
```
changed: thickness 4 mm -> 2 mm; pivot reading S 48.8 cm -> 53.2 cm; numbered scale marks near the pivot 48, 49, 50, 51, 52 -> 51, 52, 53, 54, 55 (now stated in the text); Q position 90.0 cm -> 74.0 cm (now also stated in the opening text); 100 cm end of the rule stated in the opening text; loads P 1.0, 2.0, 3.0, 4.0, 5.0 N -> 1.0, 1.6, 2.5, 3.2, 8.0 N; 1/P values recalculated: 1.00, 0.63, 0.40, 0.31, 0.13; a values 80.0, 59.5, 54.5, 50.4, 47.8 -> 41.6, 33.9, 29.1, 27.3, 23.4; y-axis start 30 -> 15; gradient answer 40.0 -> 20.9 (±1.0); the figures are replaced by a text description of the set-up and the pivot position, including every scale value the figures showed
notes: check: corrected after the checks found: the question has 18 distinct numbers but the original (with its picture) had 20: state every value the picture showed (the original's were 48, 48.8, 49, 50...; the original's picture is left out and described in words; check: the solver raised a concern: The graph cannot be drawn here, so the gradient is calculated from the data and a best-fit line assumed. Also the 1/P column unit was missing in the table. Also, the question says part (b) asks for...; check: the solver also lost marks on part (e) of the ORIGINAL, so this is not held against the variant: please check that part; check: The loads (1.6, 3.2, 8.0 N) give less tidy 1/P values, and the graph's y range is narrower, but the skills are unchanged.; check: the mark scheme was corrected after review ((e) G = 20.9 ± 1.0 is wrong. The pivot is at 53.2 cm and Q is at 74.0 cm, so d = 74.0 − 53.2 = 20.8 cm. The data fit a...); check: the mark scheme was corrected after review (Data are inconsistent with the scheme: d = 74.0 - 53.2 = 20.8 cm, but the table gives a = 41.6 at 1/P = 1.00 and 23.4...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme is internally consistent: S = 53 + 0.2 = 53.2 cm, (41.6 - 23.4)/(1.00 - 0.13) = 18.2/0.87 = 20.9 cm (the true line gives about...)

### numbers p6-300 (applicable: True, control right: False, 14 calls, $0.696)
**Original**
```
A student investigates the properties of a resistance wire.

He uses the circuit shown in Fig. 3.1.
l/cm | V/V | I/A | R/Ω
20.0 |  |  | 
40.0 | 1.7 | 0.47 | 3.6
60.0 | 2.2 | 0.52 | 4.2
80.0 | 2.3 | 0.35 | 6.6
100.0 | 2.4 | 0.29 | 8.3
[figure] Circuit diagram: a resistor and a switch (open) in series at the top, an ammeter A on the left side, and a horizontal resistance wire at the bottom. A flexible 
[figure] Voltmeter, fan-shaped scale 0 to 5 V, with the pointer between 1 and 2, closer to 1.3 V.
[figure] Ammeter, fan-shaped scale 0 to 1.0 A, with the pointer between 0.8 and 1.0, near 0.86 A.
(a) [1] On Fig. 3.1, draw a voltmeter connected to measure the potential difference (p.d.) across length l of the resistance wire.
(b)(i) [2] The student connects the crocodile clip to a length l = 20.0 cm of the resistance wire. He measures the value of potential difference V and current I for the resistance wire.

Read, and record in the first line of Table 3.1, the values of V and I shown on the meters in Fig. 3.2 and Fig. 3.3.

The student repeats the process for lengths l = 40.0 cm, l = 60.0 cm, l = 80.0 cm and l = 100.0 cm of the resistance wire in turn.
His results are shown in Table 3.1.
(b)(ii) [1] For length l = 20.0 cm, calculate and record in Table 3.1 the resistance R of the resistance wire. Use your values of V and I from (b)(i) and the equation R = V/I.
(c) [4] Plot a graph of R/Ω (y-axis) against l/cm (x-axis).
Draw the straight line of best fit.
(d)(i) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(d)(ii) [1] The gradient G is numerically equal to the resistance per unit length R0 of the resistance wire.
Write down a value of R0 for this experiment.
(e) [1] Suggest one practical reason why students carrying out this experiment may not obtain the same readings as in Table 3.1. Assume that the procedure has been done carefully.
-- mark scheme --
(a) [1] voltmeter in correct parallel connection and symbol correct
(b)(i) [2] V = 1.3 (V) | I = 0.86 (A)
(b)(ii) [1] R = 1.5 (Ω)
(c) [4] axes labelled with quantity and unit | appropriate scales (plots occupying at least 1/2 grid) | plots all correct to 1/2 small square and precise plots | well-judged line and thin line
(d)(i) [1] G present and triangle method seen on graph
(d)(ii) [1] R0 in range 0.073 to 0.093 (Ω/cm)
(e) [1] any one inherent source of inaccuracy e.g.: difficult to position crocodile clip accurately / inconsistent connection with crocodile clip / resistance wire not uniform
```
**Variant 1: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
A student investigates the properties of a resistance wire.

He uses the circuit shown in Fig. 1.

The student connects the crocodile clip to a length l = 15.0 cm of the resistance wire. He measures the potential difference V and the current I for this length of wire. The voltmeter has a scale from 0 to 5 V and its pointer is between 1 and 2, reading 1.6 V. The ammeter has a scale from 0 to 1.0 A and its pointer is between 0.6 and 0.8, reading 0.76 A.

The student repeats the process for lengths l = 35.0 cm, l = 55.0 cm, l = 75.0 cm and l = 95.0 cm of the resistance wire in turn. His results are shown in Table 1.
l / cm | V / V | I / A | R / Ω
15.0 |  |  | 
35.0 | 2.4 | 0.49 | 4.9
55.0 | 2.6 | 0.34 | 7.6
75.0 | 2.8 | 0.27 | 10.4
95.0 | 3.0 | 0.23 | 13.0
[figure] circuit: supply battery, in series switch, resistor R, ammeter, resistor resistance wire
(a) [1] On Fig. 1, draw a voltmeter connected to measure the potential difference (p.d.) across length l of the resistance wire.
(b)(i) [2] Read, and record in the first line of Table 1, the values of V and I given in the description of the meters above.
(b)(ii) [1] For length l = 15.0 cm, calculate and record in Table 1 the resistance R of the resistance wire. Use your values of V and I from (b)(i) and the equation R = V/I.
(c) [4] Plot a graph of R / Ω (y-axis) against l / cm (x-axis) on graph paper. Draw the straight line of best fit.
(d)(i) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(d)(ii) [1] The gradient G is numerically equal to the resistance per unit length R0 of the resistance wire. Write down a value of R0 for this experiment.
(e) [1] Suggest one practical reason why students carrying out this experiment may not obtain the same readings as in Table 1. Assume that the procedure has been done carefully.
-- mark scheme --
(a) [1] B1 voltmeter in correct parallel connection across the length l of wire, with correct voltmeter symbol
(b)(i) [2] B1 V = 1.6 (V) | B1 I = 0.76 (A)
(b)(ii) [1] A1 R = 2.1 (Ω) (ecf from (b)(i))
(c) [4] B1 axes labelled with quantity and unit, and appropriate scales (plots occupying at least half the grid) | B1 all plots correct to half a small square | B1 plots precise (fine crosses or small dots) | B1 well-judged, thin straight line of best fit
(d)(i) [1] B1 G calculated with a large triangle method seen on the graph (G about 0.136)
(d)(ii) [1] B1 R0 in range 0.13 to 0.15 (Ω/cm), or equal to G
(e) [1] B1 any one inherent source of inaccuracy, e.g. difficult to position the crocodile clip accurately / inconsistent connection with the crocodile clip / resistance wire not uniform
```
changed: lengths 20, 40, 60, 80, 100 cm -> 15, 35, 55, 75, 95 cm; first row V 1.3 V -> 1.6 V, I 0.86 A -> 0.76 A, R 1.5 -> 2.1 ohm; other rows V, I and R replaced with new values (R0 about 0.14 ohm/cm instead of about 0.083); gradient 0.093 -> about 0.136; R0 range 0.073-0.093 -> 0.13-0.15; meters given in words; graph to be plotted on student's own graph paper
notes: pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: The table values are not fully consistent: the first row does not follow the trend smoothly, and V is stated as increasing with length while the circuit would give a constant current-voltage trend...; check: skills or steps differ from the original (Readings are given in the text instead of being read from meter diagrams, so the scale-reading skill in (b)(i) is lost. The table data are...); check: the mark scheme was corrected after review ((b)(ii) 1.6/0.76 = 2.105, so 2.1 is correct. (d)(i) 'G about 0.136' is wrong: from (15, 2.1) to (95, 13.0) the gradient...); check: the mark scheme was corrected after review ((b)(ii) R = 1.6/0.76 = 2.105, so 2.1 is correct. (d)(i) G of about 0.136 does not match the data: the table gives...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no actual error: 1.6/0.76 = 2.1 Ω, every other table R value matches V/I, and G = (13.0 − 2.1)/80 = 0.136 Ω/cm lies...)
**Variant 2: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
A student investigates the properties of a resistance wire.

He uses the circuit shown in Fig. 1.

The student connects the crocodile clip to a length l = 30.0 cm of the resistance wire. He measures the potential difference V and the current I for this length of wire. The voltmeter has a scale from 0 to 3 V with small divisions of 0.05 V, and its pointer is just below 1 V, reading 0.95 V. The ammeter has a scale from 0 to 1.0 A and its pointer is between 0.4 and 0.6, reading 0.54 A.

The student repeats the process for lengths l = 50.0 cm, l = 70.0 cm, l = 90.0 cm and l = 110.0 cm of the resistance wire in turn. His results are shown in Table 1.
l / cm | V / V | I / A | R / Ω
30.0 |  |  | 
50.0 | 1.5 | 0.51 | 2.9
70.0 | 1.9 | 0.46 | 4.1
90.0 | 2.2 | 0.41 | 5.4
110.0 | 2.4 | 0.36 | 6.7
[figure] circuit: supply battery, in series switch, resistor R, ammeter, resistor resistance wire
(a) [1] On Fig. 1, draw a voltmeter connected to measure the potential difference (p.d.) across length l of the resistance wire.
(b)(i) [2] Read, and record in the first line of Table 1, the values of V and I given in the description of the meters above.
(b)(ii) [1] For length l = 30.0 cm, calculate and record in Table 1 the resistance R of the resistance wire. Use your values of V and I from (b)(i) and the equation R = V/I.
(c) [4] Plot a graph of R / Ω (y-axis) against l / cm (x-axis) on graph paper. Draw the straight line of best fit.
(d)(i) [1] Determine the gradient G of the graph. Show clearly on the graph how you obtained the necessary information.
(d)(ii) [1] The gradient G is numerically equal to the resistance per unit length R0 of the resistance wire. Write down a value of R0 for this experiment.
(e) [1] Suggest one practical reason why students carrying out this experiment may not obtain the same readings as in Table 1. Assume that the procedure has been done carefully.
-- mark scheme --
(a) [1] B1 voltmeter in correct parallel connection across the length l of wire, with correct voltmeter symbol
(b)(i) [2] B1 V = 0.95 (V) | B1 I = 0.54 (A)
(b)(ii) [1] A1 R = 1.8 (Ω) (ecf from (b)(i))
(c) [4] B1 axes labelled with quantity and unit, and appropriate scales (plots occupying at least half the grid) | B1 all plots correct to half a small square | B1 plots precise (fine crosses or small dots) | B1 well-judged, thin straight line of best fit
(d)(i) [1] B1 G calculated with a large triangle method seen on the graph (G about 0.061)
(d)(ii) [1] B1 R0 in range 0.055 to 0.067 (Ω/cm), or equal to G
(e) [1] B1 any one inherent source of inaccuracy, e.g. difficult to position the crocodile clip accurately / inconsistent connection with the crocodile clip / resistance wire not uniform
```
changed: lengths 20, 40, 60, 80, 100 cm -> 30, 50, 70, 90, 110 cm; first row V 1.3 V -> 0.95 V (0 to 3 V scale), I 0.86 A -> 0.54 A, R 1.5 -> 1.8 ohm; other rows V, I and R replaced with new values (R0 about 0.061 ohm/cm instead of about 0.083); gradient 0.093 -> about 0.061; R0 range 0.073-0.093 -> 0.055-0.067; meters given in words; graph to be plotted on student's own graph paper
notes: pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: Fig. 1 is only described in words, not shown. Also, the question says R = 1.8 is for 30 cm in the table (calculated 1.76), so the answer depends on rounding; the line is not perfectly straight...; check: skills or steps differ from the original (Readings are given in the text instead of being read from meter diagrams, so the scale-reading skill in (b)(i) is lost. The voltmeter range...); check: the mark scheme was corrected after review ((b)(ii) R = 0.95/0.54 = 1.76, so 1.8 is correct. (d)(i) gradient from (30, 1.8) to (110, 6.7) is 4.9/80 = 0.061, which...); check: the mark scheme was corrected after review ((b)(ii) R = 0.95/0.54 = 1.76, which rounds to 1.8, so it is correct. (d)(i) G about 0.061: (6.7-1.8)/80 = 0.061, which...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer was right: 0.95/0.54 = 1.76 ≈ 1.8 Ω, the gradient (6.7 − 1.8)/80 ≈ 0.061 Ω/cm lies inside the accepted 0.055–0.067 range, and...)

### numbers p6-315 (applicable: True, control right: True, 14 calls, $1.388)
**Original**
```
A student investigates the resistance of a resistance wire.

Fig. 2.1 shows the circuit that he uses.
l/ | V/ | R/ | R/l /
20.0 |  |  | 
60.0 | 1.6 | 2.1 | 0.035
100.0 | 2.5 | 3.3 | 0.033
[figure] Circuit diagram: a switch (open) in the top wire, an ammeter A on the right side, a horizontal resistance wire from point B (left) to the right end. A sliding c
[figure] Ammeter dial labelled A, scale 0 to 1.0 with marks 0, 0.2, 0.4, 0.6, 0.8, 1.0. The pointer is just past 0.6 and before 0.8, near 0.76.
[figure] Voltmeter dial labelled V, scale 0 to 5 with marks 0, 1, 2, 3, 4, 5. The pointer is between 0 and 1, near 0.5 (left of the 1 mark).
(a) [0] The student places a sliding contact C at a distance l = 20.0 cm from B.

He measures the potential difference (p.d.) V across length l of the resistance wire.
He measures the current I in the circuit.

The meters are shown in Fig. 2.2 and Fig. 2.3.
(a)(i) [1] Write down the current I shown on the student's ammeter.
(a)(ii) [1] Record the potential difference V shown on the student's voltmeter in the first row of Table 2.1.
(a)(iii) [1] Calculate, and record in Table 2.1, the resistance R of 20.0 cm of the resistance wire.
Use the equation R = V/I.
(a)(iv) [1] Calculate, and record in the first row of Table 2.1, R/l for l = 20.0 cm.
(a)(v) [2] Complete the column headings in Table 2.1.
(b) [0] The student repeats the procedure using l = 60.0 cm and l = 100.0 cm. The readings and results are shown in Table 2.1.

Look carefully at the values of R/l in Table 2.1.
(b)(i) [1] Write a conclusion about the relationship between R and l.
(b)(ii) [1] Justify your conclusion by reference to the results.
(c) [3] Use the values in Table 2.1 to estimate the resistance R2 of 2.000 m of the resistance wire.

Show your working.
-- mark scheme --
(a)(i) [1] I = 0.76(A)
(a)(ii) [1] V = 0.5
(a)(iii) [1] R = 0.7, 0.66 or 0.658
(a)(iv) [1] R/l = 0.035 or 0.033
(a)(v) [2] cm, V, Ω | Ω/cm
(b)(i) [1] Conclusion to match results. Expect R increases as l increases / (directly) proportional / R/l constant
(b)(ii) [1] Justification matching conclusion with clear reference to the results.
(c) [3] Correct method (e.g. doubling the 100 cm value, or taking average R/L or 0.033 then multiply by length) | Correct answer | Answer quoted to one or two significant figures
```
**Variant 1: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
A student investigates the resistance of a resistance wire. Fig. 1 shows the circuit that he uses. For the first reading the ammeter has a scale from 0 to 1.5 A, with numbered marks at 0, 0.3, 0.6, 0.9, 1.2 and 1.5 A. Its pointer is just past the 0.9 mark, at 1.02 A. The voltmeter has a scale from 0 to 10 V, with numbered marks at 0, 2, 4, 6, 8 and 10 V. Its pointer is between the 0 and 2 marks, at 0.4 V.
l / /  | V / /  | R / /  | R/l /
9.0 |  |  | 
38.0 | 1.7 | 1.7 | 0.045
80.0 | 3.4 | 3.3 | 0.041
[figure] circuit: supply battery, in series switch, ammeter, resistor W, voltmeter across W
(a) [0] The student places a sliding contact C at a distance l = 9.0 cm from B. He measures the potential difference (p.d.) V across length l of the resistance wire. He measures the current I in the circuit. The meter readings are described above.
(a)(i) [1] Write down the current I shown on the student's ammeter.
(a)(ii) [1] Record the potential difference V shown on the student's voltmeter in the first row of Table 1.
(a)(iii) [1] Calculate, and record in Table 1, the resistance R of 9.0 cm of the resistance wire. Use the equation R = V/I.
(a)(iv) [1] Calculate, and record in the first row of Table 1, R/l for l = 9.0 cm.
(a)(v) [2] Complete the column headings in Table 1.
(b) [0] The student repeats the procedure using l = 38.0 cm and l = 80.0 cm. The readings and results are shown in Table 1. Look carefully at the values of R/l in Table 1.
(b)(i) [1] Write a conclusion about the relationship between R and l.
(b)(ii) [1] Justify your conclusion by reference to the results.
(c) [3] Use the values in Table 1 to estimate the resistance R_{2} of 1.500 m of the resistance wire. Show your working.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: I = 1.02 (A)
(a)(ii) [1] B1: V = 0.4 recorded in the first row of the table
(a)(iii) [1] B1: R = 0.39 (accept 0.392 or 0.4)
(a)(iv) [1] B1: R/l = 0.044 (accept 0.043 or 0.0436)
(a)(v) [2] B1: l / cm and V / V | B1: R / Ω and R/l / Ω/cm (accept Ω/cm written as Ω cm^{-1})
(b) [0] 
(b)(i) [1] B1: R is (directly) proportional to l / R increases as l increases / R/l is constant
(b)(ii) [1] B1: justification matching the conclusion with clear reference to the results, e.g. R/l is (approximately) constant at about 0.04 / values 0.044, 0.045, 0.041 are the same within experimental error
(c) [3] C1: converts 1.500 m to 150 cm and uses l = 150 cm (accept 1.500 m = 150 cm stated or used in the calculation) | C1: correct method using R/l from any row of Table 1 or the mean R/l, e.g. 3.3/80.0 × 150 = 6.19 or 1.7/38.0 × 150 = 6.71 or 0.0436 × 150 = 6.54 or mean R/l (0.0432) × 150 = 6.5; ecf from the student's own R/l values | A1: R2 = 6.2 Ω from the last row; accept any value from 6.1 to 6.8 Ω from the other valid methods (6.5 from the mean, 6.7 from row 2); unit Ω required; accept 6 or 7 Ω if rounded to 1 s.f.
```
changed: l values 20.0, 60.0, 100.0 cm -> 9.0, 38.0, 80.0 cm; ammeter scale 0 to 1.0 A (marks 0, 0.2, 0.4, 0.6, 0.8, 1.0) -> 0 to 1.5 A (marks 0, 0.3, 0.6, 0.9, 1.2, 1.5); ammeter reading 0.76 A -> 1.02 A; voltmeter scale 0 to 5 V (marks 0, 1, 2, 3, 4, 5) -> 0 to 10 V (marks 0, 2, 4, 6, 8, 10), now stated in the text; voltmeter reading 0.5 V -> 0.4 V; row 2: V 1.6 -> 1.7, R 2.1 -> 1.7, R/l 0.035 -> 0.045; row 3: V 2.5 -> 3.4, R 3.3 -> 3.3 (same), R/l 0.033 -> 0.041; (c) length 2.000 m -> 1.500 m; all final answers recalculated
notes: check: corrected after the checks found: the question has 12 distinct numbers but the original (with its picture) had 17: state every value the picture showed (the original's were 0.2, 0.4, 0.5, 0.6...; pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: The ammeter reading of 1.02 A is not realistically readable on a scale marked in 0.3 A steps (to 2 decimal places), and the table shows R values (1.7 and 3.3 ohm) inconsistent with R/l values (0.045...; check: The ammeter reading of 1.02 A is read to 2 d.p. on a 0.3 A-division scale, which is a slightly odd reading to ask for, and the circuit diagram is simplified. Skills and steps otherwise match the...; check: the mark scheme was corrected after review ((a)(iii) R = 0.4/1.02 = 0.392, which is fine, but (a)(iv) R/l = 0.392/9.0 = 0.0436, so the 'R/l = 0.044' value is fine....); check: the mark scheme was corrected after review ((a)(iii) R = 0.4/1.02 = 0.392, so 0.39 is fine. (a)(iv) R/l = 0.392/9.0 = 0.0436, which is fine. In (c), 3.3/80 × 150 =...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value recomputes correctly: 0.4/1.02 = 0.392, 0.392/9.0 = 0.0436, 1.7/38.0 = 0.0447, 3.3/80.0 = 0.0413, and 150 cm gives 6.19, 6.71...)
**Variant 2: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
A student investigates the resistance of a resistance wire. Fig. 1 shows the circuit that he uses. The ammeter has a scale from 0 to 0.5 A, numbered 0, 0.1, 0.2, 0.3, 0.4 and 0.5 A. Each 0.1 A division is divided into 5 small divisions of 0.02 A. For the first reading its pointer is between the 0.3 A mark and the 0.4 A mark, 0.04 A past the 0.3 A mark. The voltmeter has a scale from 0 to 2.5 V, numbered 0, 0.5, 1.0, 1.5, 2.0 and 2.5 V. Each 0.5 V division is divided into 10 small divisions of 0.05 V. For the first reading its pointer is between the 0.5 V mark and the 1.0 V mark, 0.2 V past the 0.5 V mark.
l / /  | V / /  | R / /  | R/l /
10.0 |  |  | 
25.0 | 1.7 | 5.0 | 0.20
35.0 | 2.4 | 7.1 | 0.20
[figure] circuit: supply battery, in series switch, ammeter, resistor W, voltmeter across W
(a) [0] The student places a sliding contact C at a distance l = 10.0 cm from B. He measures the potential difference (p.d.) V across length l of the resistance wire. He measures the current I in the circuit. The meter readings are described above: the ammeter pointer is 0.04 A past the 0.3 A mark on its 0 to 0.5 A scale and the voltmeter pointer is 0.2 V past the 0.5 V mark on its 0 to 2.5 V scale.
(a)(i) [1] Write down the current I shown on the student's ammeter.
(a)(ii) [1] Record the potential difference V shown on the student's voltmeter in the first row of Table 1.
(a)(iii) [1] Calculate, and record in Table 1, the resistance R of 10.0 cm of the resistance wire. Use the equation R = V/I.
(a)(iv) [1] Calculate, and record in the first row of Table 1, R/l for l = 10.0 cm.
(a)(v) [2] Complete the column headings in Table 1.
(b) [0] The student repeats the procedure using l = 25.0 cm and l = 35.0 cm. The readings and results are shown in Table 1. Look carefully at the values of R/l in Table 1.
(b)(i) [1] Write a conclusion about the relationship between R and l.
(b)(ii) [1] Justify your conclusion by reference to the results.
(c) [3] Use the values in Table 1 to estimate the resistance R_{2} of 1.500 m of the resistance wire. Show your working.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: I = 0.34 (A)
(a)(ii) [1] B1: V = 0.7 recorded in the first row of the table
(a)(iii) [1] B1: R = 2.06 (accept 2.1 or 2.059)
(a)(iv) [1] B1: R/l = 0.21 (accept 0.206 or 0.21 from rounded R)
(a)(v) [2] B1: l / cm and V / V | B1: R / Ω and R/l / Ω/cm (accept Ω/cm written as Ω cm^{-1})
(b) [0] 
(b)(i) [1] B1: R is (directly) proportional to l / R increases as l increases / R/l is constant
(b)(ii) [1] B1: justification matching the conclusion with clear reference to the results, e.g. R/l is (approximately) constant at about 0.20 / values 0.21, 0.20, 0.20 are the same within experimental error
(c) [3] C1: converts 1.500 m to 150 cm | C1: correct method, e.g. 5.0/25 × 150 or mean R/l (about 0.20) × 150 | A1: R_{2} = 30 Ω (accept values from 29 to 32 Ω; answer quoted to one or two significant figures)
```
changed: l values 20.0, 60.0, 100.0 cm -> 10.0, 25.0, 35.0 cm; ammeter scale 0 to 1.0 A (marks 0, 0.2, 0.4, 0.6, 0.8, 1.0) -> 0 to 0.5 A (marks 0, 0.1, 0.2, 0.3, 0.4, 0.5), now also stating small divisions of 0.02 A; ammeter reading 0.76 A -> 0.34 A (0.04 A past the 0.3 A mark); voltmeter scale 0 to 5 V (marks 0, 1, 2, 3, 4, 5) -> 0 to 2.5 V (marks 0, 0.5, 1.0, 1.5, 2.0, 2.5), now also stating small divisions of 0.05 V; voltmeter reading 0.5 V -> 0.7 V (0.2 V past the 0.5 V mark); row 2: V 1.6 -> 1.7, R 2.1 -> 5.0, R/l 0.035 -> 0.20; row 3: V 2.5 -> 2.4, R 3.3 -> 7.1, R/l 0.033 -> 0.20; (c) length 2.000 m -> 1.500 m; all final answers recalculated: R 0.7 -> 2.06 ohm, R/l 0.035 -> 0.21 ohm/cm, R2 -> 30 ohm
notes: check: corrected after the checks found: the question has 11 distinct numbers but the original (with its picture) had 17: state every value the picture showed (the original's were 0.2, 0.4, 0.5, 0.6...; pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: The 1.500 m length is far outside the measured range (10 to 35 cm), so the extrapolation is only an estimate; also the first-row R/l of 0.21 vs 0.20 is a small rounding difference.; check: Reading the finer scales (0.02 A and 0.05 V divisions) is a little more demanding, and the voltmeter reading of 0.7 V involves reading a pointer between marks. Skills and steps match.

### numbers p6-322 (applicable: False, control right: None, 1 calls, $0.007)
**Original**
```
Sand is a granular material composed of very small, irregularly-shaped mineral particles. A student determines the density of sand by two methods.

She uses the apparatus shown in Fig. 1.1 and Fig. 1.2.
[figure] An empty measuring cylinder standing on a top-pan balance on a bench. The balance display reads 76 g. Labels: measuring cylinder, top-pan balance, bench.
[figure] A measuring cylinder containing sand, standing on a top-pan balance on a bench. The balance display reads 219 g. The sand has a roughly level surface about a th
[figure] A measuring cylinder containing a sand sample at the bottom and water above it. An enlarged inset of the scale shows the water level (meniscus) between the mark
[figure] An empty measuring cylinder outline on a base, with a water meniscus curving slightly (concave) near the top. There is no scale. The student draws an arrow on i
(a)(i) [1] The student measures the mass of a 250 cm^3 measuring cylinder, as shown in Fig. 1.1.

She pours sand into the measuring cylinder and measures the mass of the measuring cylinder and sand, as shown in Fig. 1.2.

Use the values shown in Fig. 1.1 and Fig. 1.2 to calculate the mass m of the sand.
(a)(ii) [2] The student measures the volume V1 of the sand in the measuring cylinder.

V1 = 108 cm^3

Calculate a value for the density ρ1 of the sand sample. Use the values from (a)(i) and the equation ρ1 = m / V1. Include a unit.
(b)(i) [1] Method 2

The student pours 100 cm^3 of water into the measuring cylinder containing the sample of sand.
Some of the water soaks into the sand sample and she waits for the water level to become constant.

Record the reading V2 of the water level in the measuring cylinder shown in Fig. 1.3.
(b)(ii) [2] Calculate another value for the density ρ2 of the sand sample.

Use the values from (a)(i) and (b)(i) and the equation ρ2 = m / (V2 - k), where k = 100 cm^3.
(b)(iii) [1] On Fig. 1.4, draw an arrow showing the correct line of sight for reading the volume of water in the measuring cylinder.
(c) [0] Another student wants to determine the density of the particles in a similar sample of sand.
(c)(i) [1] Explain why method 1 would not be a suitable method for him to use.
(c)(ii) [1] Explain why method 2 would give a more accurate value for the density of the particles in this sample of sand.
(d) [2] Describe two possible sources of inaccuracy in the measurements taken in method 1 or method 2, even if they are carried out carefully.
-- mark scheme --
(a)(i) [1] m = 143(g)
(a)(ii) [2] ρ1 = 1.32 | unit: g / cm^3
(b)(i) [1] V2 = 154(cm^3)
(b)(ii) [2] ρ2 = 2.65 | ρ2 and ρ1 to consistent 2 or consistent 3 significant figures
(b)(iii) [1] arrow or line perpendicular to scale
(c)(i) [1] Method 1 – reference to idea of volume being larger than volume of particles in sample / (idea of) gaps between the grains
(c)(ii) [1] Method 2 – water displaces air (owtte) and (calculated) volume is actually that of particles / (idea of) gaps filled with water
(d) [2] two appropriate sources of inaccuracy from: sand surface not flat / top pan balance only to nearest gram / measuring cylinder graduations too large
```
Not applicable: Part (b)(iii) requires the student to draw an arrow on a picture of a water meniscus (Fig. 1.4), which cannot be redrawn here and cannot be reworded without changing the skill.

### numbers p6-332 (applicable: True, control right: False, 6 calls, $0.602)
**Original**
```
A student investigates the image produced by a lens.

Fig. 3.1 shows the set-up.
[figure] Side-view diagram of the set-up on a bench. From left to right: a lamp (bulb on a stand) labelled 'illuminated object' beside a vertical object slit, a lens on 
[figure] A rectangle containing an upright triangle, which is the shape of the illuminated object. Dashed horizontal lines run from the apex and from the base of the tri
(a) [2] Fig. 3.2 shows the height h_O of the illuminated object.

On Fig. 3.2, measure h_O.
(b) [0] Fig. 3.1 is drawn to scale. The actual distance u between the illuminated object and the lens is 20.0 cm.
(b)(i) [1] On Fig. 3.1, measure the distance x.
(b)(ii) [1] Calculate the scale ratio r using the equation

r = u/x,

where u = 20.0 cm.
(c) [0] The student moves the screen until a focused image is formed on the screen.
(c)(i) [1] On Fig. 3.1, measure the distance y.
(c)(ii) [1] Calculate the actual distance v between the lens and the screen using the equation v = ry. Use your value for r from (b)(ii).
(d) [2] Calculate the focal length f of the lens using the equation

f = uv/(u + v).

Give your answer to a suitable number of significant figures for this type of experiment.
(e) [2] In this type of experiment, it can be difficult to judge the screen position that produces the clearest image.

Suggest two precautions or techniques to overcome this difficulty.
1
2
(f) [1] Fig. 3.2 shows the shape of the illuminated object. The image of the object is enlarged.

Draw a diagram to show the image that you would see on the screen.
-- mark scheme --
(a) [2] 1.6 / 16 as appropriate | matching unit (cm or mm)
(b)(i) [1] 2.0 cm / 20 mm
(b)(ii) [1] 10
(c)(i) [1] 6.2 (cm) / 62 mm
(c)(ii) [1] 62 (cm) / 620 mm
(d) [2] f = 15.1 (cm) | answer is given to 2 or 3 significant figures
(e) [2] darkened room / bright object | move screen slowly / back and forth / approach clearest position from both directions (and average)
(f) [1] upside down triangle
```
**Variant 1: OK** (solver: uncertain, blind score 0/11)
**Rewritten**
```
A student investigates the image produced by a lens. Fig. 1 shows the set-up. Fig. 2 shows the shape of the illuminated object.
[figure] Side-view diagram of the set-up on a bench. From left to right: a lamp (bulb on a stand) labelled 'illuminated object' beside a vertical object slit, a lens on 
[figure] A rectangle containing an upright triangle, which is the shape of the illuminated object. Dashed horizontal lines run from the apex and from the base of the tri
(a) [2] Fig. 2 shows the height h_{O} of the illuminated object. On Fig. 2, measure h_{O}.
(b) [0] Fig. 1 is drawn to scale. The actual distance u between the illuminated object and the lens is 9.0 cm.
(b)(i) [1] On Fig. 1, measure the distance x.
(b)(ii) [1] Calculate the scale ratio r using the equation r = u/x, where u = 9.0 cm.
(c) [0] The student moves the screen until a focused image is formed on the screen.
(c)(i) [1] On Fig. 1, measure the distance y.
(c)(ii) [1] Calculate the actual distance v between the lens and the screen using the equation v = ry. Use your value for r from (b)(ii).
(d) [2] Calculate the focal length f of the lens using the equation f = uv/(u + v). Give your answer to a suitable number of significant figures for this type of experiment.
(e) [2] In this type of experiment, it can be difficult to judge the screen position that produces the clearest image. Suggest two precautions or techniques to overcome this difficulty. 1 2
(f) [1] Fig. 2 shows the shape of the illuminated object. The image of the object is enlarged. Draw a diagram to show the image that you would see on the screen.
-- mark scheme --
(a) [2] Value of h_{O} = 1.6 cm / 16 mm (allow a small tolerance as appropriate) | Unit matching the value (cm or mm)
(b) [0] 
(b)(i) [1] B1 x = 2.0 cm / 20 mm
(b)(ii) [1] A1 r = 4.5 (ecf from x)
(c) [0] 
(c)(i) [1] B1 y = 6.2 cm / 62 mm
(c)(ii) [1] A1 v = 28 cm (27.9 cm) / 279 mm (ecf from r and y)
(d) [2] C1/A1 f = 6.8 cm (6.80 from 27.9 cm; ecf from v) | Answer given to 2 or 3 significant figures
(e) [2] B1 darkened room / bright object (any one technique) | B1 move screen slowly / back and forth / approach clearest position from both directions (and average)
(f) [1] B1 upside down (inverted) triangle
```
changed: actual distance u 20.0 cm -> 9.0 cm; r 10 -> 4.5; v 62 cm -> 27.9 cm; f 15.1 cm -> 6.8 cm; measured values from the picture (h_O, x, y) unchanged
notes: the original's picture is printed unchanged; check: the solver raised a concern: The measurements in (a), (b)(i) and (c)(i) have to be read from the figures, so the values depend on the printed scale and are approximate. The question gives no values to check them against.; check: the solver also lost marks on part (d), (c)(ii), (b)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: With x = 2.0 cm and u = 9.0 cm, the object is much nearer the lens than in the original (r = 4.5 vs 10), but the steps are the same. The result v = 28 cm gives f = 6.8 cm, and v > u, so the image is...
**Variant 2: OK** (solver: uncertain, blind score 0/11)
**Rewritten**
```
A student investigates the image produced by a lens. Fig. 1 shows the set-up. Fig. 2 shows the shape of the illuminated object.
[figure] Side-view diagram of the set-up on a bench. From left to right: a lamp (bulb on a stand) labelled 'illuminated object' beside a vertical object slit, a lens on 
[figure] A rectangle containing an upright triangle, which is the shape of the illuminated object. Dashed horizontal lines run from the apex and from the base of the tri
(a) [2] Fig. 2 shows the height h_{O} of the illuminated object. On Fig. 2, measure h_{O}.
(b) [0] Fig. 1 is drawn to scale. The actual distance u between the illuminated object and the lens is 26.0 cm.
(b)(i) [1] On Fig. 1, measure the distance x.
(b)(ii) [1] Calculate the scale ratio r using the equation r = u/x, where u = 26.0 cm.
(c) [0] The student moves the screen until a focused image is formed on the screen.
(c)(i) [1] On Fig. 1, measure the distance y.
(c)(ii) [1] Calculate the actual distance v between the lens and the screen using the equation v = ry. Use your value for r from (b)(ii).
(d) [2] Calculate the focal length f of the lens using the equation f = uv/(u + v). Give your answer to a suitable number of significant figures for this type of experiment.
(e) [2] In this type of experiment, it can be difficult to judge the screen position that produces the clearest image. Suggest two precautions or techniques to overcome this difficulty. 1 2
(f) [1] Fig. 2 shows the shape of the illuminated object. The image of the object is enlarged. Draw a diagram to show the image that you would see on the screen.
-- mark scheme --
(a) [2] Value of h_{O} = 1.6 cm / 16 mm (allow a small tolerance as appropriate) | Unit matching the value (cm or mm)
(b) [0] 
(b)(i) [1] B1 x = 2.0 cm / 20 mm
(b)(ii) [1] A1 r = 13 (ecf from x)
(c) [0] 
(c)(i) [1] B1 y = 6.2 cm / 62 mm
(c)(ii) [1] A1 v = 81 cm (80.6 cm) / 806 mm (ecf from r and y)
(d) [2] C1/A1 f = 19.7 cm (19.66 from 80.6 cm; ecf from v) | Answer given to 2 or 3 significant figures (20 or 19.7)
(e) [2] B1 darkened room / bright object (any one technique) | B1 move screen slowly / back and forth / approach clearest position from both directions (and average)
(f) [1] B1 upside down (inverted) triangle
```
changed: actual distance u 20.0 cm -> 26.0 cm; r 10 -> 13; v 62 cm -> 80.6 cm; f 15.1 cm -> 19.7 cm; measured values from the picture (h_O, x, y) unchanged
notes: the original's picture is printed unchanged; check: the solver raised a concern: The measured values (h_O, x, y) depend on the scale of the printed figures, which are not given in mm, so the measurements are approximate. Also, the calculated v (about 85 cm) is not consistent with...; check: the solver also lost marks on part (d), (c)(ii), (b)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: The steps are the same, with u changed to 26.0 cm. The result v ≈ 81 cm is very large for a bench set-up, but it is consistent with the enlarged image in (f).

### numbers p6-340 (applicable: False, control right: None, 1 calls, $0.163)
**Original**
```
A student determines the focal length of a converging lens.
u/cm | h_I/cm | W
20.0 | 5.0 | 0.4
30.0 | 2.0 | 1.0
40.0 | 1.3 | 1.6
50.0 | 0.8 | 2.4
60.0 | 0.7 | 2.9
[figure] Apparatus on a bench: an illuminated object (lamp in a holder with a slit/shape in a card) on the left, a lens on a stand in the middle, and a screen on a stand
[figure] Full size grey square containing a white upright triangle (the illuminated object). Its height is marked h_O with a double-headed vertical arrow.
[figure] Full size grey square containing a white inverted triangle (the image on the screen). Its height is marked h_I with a double-headed vertical arrow.
[figure] Blank grid for plotting u/cm (y-axis) against W (x-axis); no scales given.
(a) [1] The student sets up the apparatus as shown in Fig. 3.1. He sets the distance u between the illuminated object and the lens to 25.0 cm. He places the screen near the lens and moves the screen until a focused image of the illuminated object is seen on the screen. Describe a technique for obtaining an image that is as sharp as possible.
(b) [0] The shapes of the illuminated object and the image seen on the screen are shown full size in Fig. 3.2 and Fig. 3.3.
(b)(i) [2] Measure h_O, the height of the illuminated object, as shown in Fig. 3.2. h_O = ... cm. Measure h_I, the height of the image on the screen, as shown in Fig. 3.3. h_I = ... cm
(b)(ii) [1] Calculate a value W using your measurements from (b)(i) and the equation W = h_O / h_I.
(c) [4] The student repeats this procedure for u = 20.0 cm, 30.0 cm, 40.0 cm, 50.0 cm and 60.0 cm. His results are shown in Table 3.1. Plot a graph of u/cm (y-axis) against W (x-axis). Use the results from Table 3.1. You do not need to start your axes at the origin (0,0). Draw the best-fit line.
(d)(i) [1] Determine the gradient G of the line. Show clearly on the graph how you obtained the necessary information. G = ...
(d)(ii) [1] The focal length f of the lens is numerically equal to the gradient G. Record a value of f for this experiment. f = ... cm
(e) [1] A student decides to continue the experiment using larger values of u. Explain why this produces less accurate values for W.
-- mark scheme --
(a) [1] move screen slowly / back and forth
(b)(i) [2] h_O = 2(.0) and h_I = 3.2 | both to nearest mm
(b)(ii) [1] W = 0.63
(c) [4] axes labelled with quantity and unit | appropriate scales (plots occupying at least 1/2 grid between plotted points) | plots all correct to 1/2 small square and precise plots | well-judged line and thin line
(d)(i) [1] G present and triangle method seen on graph
(d)(ii) [1] f in range 14.0 (cm) to 17.5 (cm) and to 2 or 3 significant figures
(e) [1] values of h_I become very small / difficult to measure or greater % uncertainty
```
Not applicable: The object and image pictures are kept unchanged, so the measured heights and W = h_O / h_I = 0.63 in (b)(ii) cannot change. This breaks the requirement that every calculated answer differs from 0.63 

### numbers p6-351 (applicable: True, control right: False, 7 calls, $0.986)
**Original**
```
A student investigates an electric circuit to find the resistance of an unknown resistor Z.

The student sets up the incomplete circuit shown in Fig. 2.1. There is a gap between the points labelled X and Y.
resistance R/Ω | voltmeter reading V/V | current I/A
10 | 1.35 | 
22 | 2.20 | 0.10
39 | 2.85 | 0.073
47 |  | 0.064
68 | 3.37 | 0.050
[figure] Incomplete circuit diagram: resistor Z and a switch in a loop with a cell/supply terminals marked + and - at the top; a voltmeter V connected across the middle 
[figure] Voltmeter dial, scale 0 to 5 V with small subdivisions, labelled V. The pointer points between 4 and 5, close to 4 (about 4.4 V).
[figure] Blank square grid for plotting V/V (y-axis) against I/A (x-axis); axes unlabelled; large squares divided into small squares.
(a) [1] The student:
- closes the switch
- records the voltmeter reading V0
- opens the switch.
The reading on the voltmeter is shown in Fig. 2.2.
Record the voltmeter reading V0.
(b) [0] The student:
- connects a 10Ω resistor between points X and Y
- closes the switch
- records, in Table 2.1, the reading V on the voltmeter
- opens the switch
- repeats this procedure for resistors of resistances R = 22Ω, 39Ω, 47Ω and 68Ω.
(b)(i) [2] Use the voltmeter reading in Table 2.1 when the 10Ω resistor is connected between X and Y to calculate the current I in the circuit. Use the equation:
I = V/R
Record your value of I in Table 2.1 to 2 significant figures.
(b)(ii) [1] The voltmeter reading V for the 47Ω resistor is missing. Calculate V.
Add your answer to Table 2.1.
(c) [4] Plot a graph of V/V (y-axis) against I/A (x-axis). Start your axes at the origin (0,0).
Draw a best-fit straight line.
(d) [2] Determine the gradient G of your line. Show all working and indicate on the graph the values you use.
(e) [1] The gradient of your line is numerically equal to the resistance RZ of the unknown resistor Z.
Write down the value of the resistance RZ.
Record your answer to the nearest ohm.
-- mark scheme --
(a) [1] 4.4(0) (V)
(b)(i) [2] 0.135 / 0.14 (A) | 0.14 (A)
(b)(ii) [1] 3.0(1)
(c) [4] scales labelled with quantity and unit, correct way around | suitable scales (occupying at least 1/2 the grid) | plots correct to ± 1/2 small square and precise plots | good best-fit line judgement, thin, continuous line
(d) [2] indication on the graph as to how gradient found and correct method of calculation of gradient i.e. Δy / Δx | at least 1/2 the distance between the extreme plotted points used (ΔI ≥ 0.045)
(e) [1] any integer from 19–25 inclusive
```
**Variant 1: OK** (solver: uncertain, blind score 10/11)
**Rewritten**
```
A student investigates an electric circuit to find the resistance of an unknown resistor Z. Fig. 1 shows the circuit with a resistor of resistance R connected between the points X and Y. When the circuit is incomplete there is a gap between X and Y. The voltmeter is connected across the resistor between X and Y.
resistance R / Ω | voltmeter reading V / V | current I / A
15 | 1.55 | 
24 | 1.94 | 0.081
33 | 2.20 | 0.067
43 |  | 0.056
56 | 2.57 | 0.046
[figure] circuit: supply cell, in series switch, resistor Z, resistor R, voltmeter across R
[figure] voltmeter scale 0 to 5 V, numbered every 1, 10 small divisions per numbered one, showing 3.4
[figure] blank graph grid for the student to plot on
(a) [1] The student:
- closes the switch
- records the voltmeter reading V0
- opens the switch.
The reading on the voltmeter is shown in Fig. 2.
Record the voltmeter reading V0.
(b) [0] The student:
- connects a 15 Ω resistor between points X and Y
- closes the switch
- records, in Table 1, the reading V on the voltmeter
- opens the switch
- repeats this procedure for resistors of resistances R = 24 Ω, 33 Ω, 43 Ω and 56 Ω.
(b)(i) [2] Use the voltmeter reading in Table 1 when the 15 Ω resistor is connected between X and Y to calculate the current I in the circuit. Use the equation:
I = V / R
Record your value of I in Table 1 to 2 significant figures.
(b)(ii) [1] The voltmeter reading V for the 43 Ω resistor is missing. Calculate V.
Add your answer to Table 1.
(c) [4] Plot a graph of V / V (y-axis) against I / A (x-axis) on the grid in Fig. 3. Start your axes at the origin (0,0).
Draw a best-fit straight line.
(d) [2] Determine the gradient G of your line. Show all working and indicate on the graph the values you use.
(e) [1] The gradient of your line is numerically equal to the resistance RZ of the unknown resistor Z.
Write down the value of the resistance RZ.
Record your answer to the nearest ohm.
-- mark scheme --
(a) [1] B1: 3.4 (V) (3.40 accepted)
(b) [0] 
(b)(i) [2] C1: substitution of 1.55 / 15 (or I = 0.103 ) | A1: 0.10 (A) (must be to 2 significant figures; 0.103 alone scores C1 only)
(b)(ii) [1] B1: 2.4(1) (V) (from 0.056 × 43 = 2.408)
(c) [4] B1: axes labelled with quantity and unit, correct way round (V / V on y-axis, I / A on x-axis) | B1: suitable scales, plotted points occupying at least half of the grid in each direction, axes start at (0,0) | B1: all five points plotted correctly to within ± half a small square | B1: good best-fit straight line (thin, continuous, sensible balance of points about the line)
(d) [2] C1: indication on the graph of the triangle / values used, and correct method Δy / Δx, with at least half the distance between the extreme plotted points used (ΔI ≥ 0.029) | A1: magnitude of gradient 17.79 (about 17.8) Ω from the extreme points (accept 16 to 20; the line slopes downwards so the gradient is negative, the negative sign may be ignored; ecf from the student's line)
(e) [1] B1: any integer from 16 to 20 inclusive (ecf from (d) if rounded correctly)
```
changed: V0 4.4 V -> 3.4 V (scale reading, 0 to 5 V); resistances 10, 22, 39, 47, 68 Ω -> 15, 24, 33, 43, 56 Ω; voltmeter readings 1.35, 2.20, 2.85, 3.37 V -> 1.55, 1.94, 2.20, 2.57 V; currents 0.10, 0.073, 0.064, 0.050 A -> 0.081, 0.067, 0.056, 0.046 A (first current is calculated); missing V now for the 43 Ω resistor (2.41 V); resistance of Z about 24 Ω -> about 18 Ω; gradient and (e) range 19-25 -> 16-20; minimum ΔI for gradient 0.045 -> 0.029; repair: (d) working now gives the positive magnitude 17.79 and the mark scheme states 17.79 (about 17.8), with the sign note
notes: check: corrected after the checks found: part (d): the working gives -17.79, which no mark point shows: check the science and the arithmetic; check: The data give a falling line (V decreases as I increases), whereas the original line rises. The circuit is also described differently, with the voltmeter across R. The mark scheme handles the...
**Variant 2: OK** (solver: concern, blind score 10/11)
**Rewritten**
```
A student investigates an electric circuit to find the resistance of an unknown resistor Z. Fig. 1 shows the circuit with a resistor of resistance R connected between the points X and Y. When the circuit is incomplete there is a gap between X and Y. The voltmeter is connected across the resistor between X and Y.
resistance R / Ω | voltmeter reading V / V | current I / A
12 | 1.43 | 
20 | 2.00 | 0.10
36 | 2.73 | 0.076
62 |  | 0.054
82 | 3.66 | 0.045
[figure] circuit: supply cell, in series switch, resistor Z, resistor R, voltmeter across R
[figure] voltmeter scale 0 to 6 V, numbered every 1, 5 small divisions per numbered one, showing 5
[figure] blank graph grid for the student to plot on
(a) [1] The student:
- closes the switch
- records the voltmeter reading V0
- opens the switch.
The reading on the voltmeter is shown in Fig. 2.
Record the voltmeter reading V0.
(b) [0] The student:
- connects a 12 Ω resistor between points X and Y
- closes the switch
- records, in Table 1, the reading V on the voltmeter
- opens the switch
- repeats this procedure for resistors of resistances R = 20 Ω, 36 Ω, 62 Ω and 82 Ω.
(b)(i) [2] Use the voltmeter reading in Table 1 when the 12 Ω resistor is connected between X and Y to calculate the current I in the circuit. Use the equation:
I = V / R
Record your value of I in Table 1 to 2 significant figures.
(b)(ii) [1] The voltmeter reading V for the 62 Ω resistor is missing. Calculate V.
Add your answer to Table 1.
(c) [4] Plot a graph of V / V (y-axis) against I / A (x-axis) on the grid in Fig. 3. Start your axes at the origin (0,0).
Draw a best-fit straight line.
(d) [2] Determine the gradient G of your line. Show all working and indicate on the graph the values you use.
(e) [1] The gradient of your line is numerically equal to the resistance RZ of the unknown resistor Z.
Write down the value of the resistance RZ.
Record your answer to the nearest ohm.
-- mark scheme --
(a) [1] B1: 5.0 (V) (5.00 accepted)
(b) [0] 
(b)(i) [2] C1: substitution of 1.43 / 12 (or I = 0.119 ) | A1: 0.12 (A) (must be to 2 significant figures; 0.119 alone scores C1 only)
(b)(ii) [1] B1: 3.3(5) (V) (from 0.054 × 62 = 3.348)
(c) [4] B1: axes labelled with quantity and unit, correct way round (V / V on y-axis, I / A on x-axis) | B1: suitable scales, plotted points occupying at least half of the grid in each direction, axes start at (0,0) | B1: all five points plotted correctly to within ± half a small square | B1: good best-fit straight line (thin, continuous, sensible balance of points about the line)
(d) [2] C1: indication on the graph of the triangle / values used, and correct method Δy / Δx, with at least half the distance between the extreme plotted points used (ΔI ≥ 0.037) | A1: value of gradient about 30 (30.1 from the end points; accept 27 to 33; the negative sign may be ignored; ecf from the student's line)
(e) [1] B1: any integer from 27 to 33 inclusive (ecf from (d) if rounded correctly)
```
changed: V0 4.4 V -> 5.0 V (scale now 0 to 6 V); resistances 10, 22, 39, 47, 68 Ω -> 12, 20, 36, 62, 82 Ω; voltmeter readings 1.35, 2.20, 2.85, 3.37 V -> 1.43, 2.00, 2.73, 3.66 V; currents 0.10, 0.073, 0.064, 0.050 A -> 0.10, 0.076, 0.054, 0.045 A (first current is calculated); missing V now for the 62 Ω resistor (3.35 V); resistance of Z about 24 Ω -> about 30 Ω; gradient and (e) range 19-25 -> 27-33; minimum ΔI for gradient 0.045 -> 0.037
notes: check: the solver raised a concern: The data are not consistent with Fig. 2 (V0 appears to be 5.0 V): the gradient of V against I is negative, so it equals -RZ, not +RZ, and the Fig. 2 reading and graph cannot be checked exactly...; check: The data give a falling line (V decreases as I increases), whereas the original line rises. The circuit is also described differently, with the voltmeter across R. The mark scheme handles the...

### numbers p6-363 (applicable: True, control right: False, 16 calls, $0.822)
**Original**
```
A student investigates resistance.

Refer to Figure 2.1.
[figure] Circuit diagram: a switch (open, at top) in series with an ammeter A on the right side and a resistance wire BC at the bottom/middle between points B (left) and
[figure] Two analogue meter dials. Left: ammeter A, scale 0 to 1.0 with labels 0, 0.2, 0.4, 0.6, 0.8, 1.0; pointer just past 0.4. Right: voltmeter V, scale 0 to 5 with l
[figure] Wooden rod with a length of resistance wire wound around it in turns, with free ends of wire sticking out at both ends of the winding. About 7 whole turns are v
(a) [0] Figure 2.2 shows the readings on the meters.
(a)(i) [1] Record the current I1 shown in Figure 2.2. Include the unit.
I1 = .............. unit ........
(a)(ii) [2] Record the potential difference (p.d.) V1 across the resistance wire BC shown in Figure 2.2. Include the unit.
V1 = .............. unit ........
(a)(iii) [1] Calculate the resistance R1 of the resistance wire using the equation:
R1 = V1 / I1.
R1 = ........ Ω
(a)(iv) [1] The length of the resistance wire is 50 cm.

Calculate r, the resistance per cm of the resistance wire, using the equation:
r = R1 / 50 cm.
r = ........ Ω/cm
(b) [0] The student has a length of the same resistance wire wound on a wooden rod, as shown in Figure 2.3.
(b)(i) [1] Record the number of whole turns N of wire on the rod.
N = ........
(b)(ii) [1] The student measures the diameter d of the rod.
d = 2.3 cm

Calculate a value l1 for the length of wire on the rod using the equation:
l1 = Nπd.
l1 = ........ cm
(c) [0] The student:
- disconnects the resistance wire from the circuit shown in Figure 2.1
- connects the wire on the rod to the circuit at B and C
- measures the current I2 in the circuit
I2 = 0.41 A
- measures the potential difference (p.d.) V2 across the resistance wire on the rod.
V2 = 1.8 V
(c)(i) [1] Calculate the resistance R2 of the resistance wire on the rod using the equation:
R2 = V2 / I2.
R2 = ........ Ω
(c)(ii) [1] Calculate another value l2 for the length of resistance wire on the rod using your values from 2(a)(iv) and 2(c)(i) and the equation:
l2 = R2 / r.

Give your answer in centimetres to the nearest millimetre.
l2 = ........ cm
(d) [2] The values of the lengths l1 and l2 are different from each other.

The value l1 from 2(b)(ii) is from distance measurements. The value l2 from 2(c)(ii) involves electrical measurements.

Suggest which value, l1 or l2, is more accurate. Give a reason for your answer, comparing the two methods.
suggestion ........
reason ........
-- mark scheme --
(a)(i) [1] I1 = 0.44 (cao)
(a)(ii) [2] V1 = 1.8(0) (cao) | units A and V (Allow units in words)
(a)(iii) [1] R1 = 4.1; allow 4.09 (recurring); ECF to 2 or more significant figures allowed
(a)(iv) [1] r correct; expect 0.082; ECF to 2 or more significant figures allowed; if R1 given as 4 accept r = 0.08; allow 0.0818 (recurring)
(b)(i) [1] N = 7 (cao not 7.0)
(b)(ii) [1] Correct calculation of l1; accept any answer that rounds to 51; ECF allowed for wrong N if correct to 2 significant figures; NOT in terms of π e.g. 16.1 π
(c)(i) [1] R2 = 4.4; allow two or more significant figures (4.3902439) not 4.40
(c)(ii) [1] l2 calculated and to nearest mm; any value
(d) [2] Suitable reason (that matches suggestion); no mark just for the suggestion (which could be l1 or l2) | Sensible comparison with other method | Example 1: l2 (more accurate) because whole number of turns underestimates / gives inaccurate length owtte (MP1). Electrical measurements are more precise / accurate/reliable OR electrical method uses whole length of the wire (MP2) | Example 2: l2 (more accurate) because using a ruler to measure the (rod) diameter is inaccurate owtte (MP1). Electrical measurements are more precise / accurate/reliable (MP2) | Example 3: l1 (more accurate) because fewer readings required owtte (MP1); electrical method involves more measurements (MP2) | OR other valid reasons | ignore poor experimental practice e.g. parallax / human error
```
**Variant 1: OK** (solver: uncertain, blind score 11/11)
**Rewritten**
```
A student investigates resistance. Fig. 1 shows the circuit. The resistance wire BC is connected between points B and C, with an ammeter in series and a voltmeter across the wire.
[figure] circuit: supply cell, in series switch, ammeter, resistor BC, voltmeter across BC
(a) [0] The meters in the circuit of Fig. 1 are read. The ammeter has a scale from 0 to 1.0 with numbered marks every 0.2 and the pointer is at 0.72. The voltmeter has a scale from 0 to 5 with numbered marks at 0, 1, 2, 3, 4 and 5 and the pointer is at 3.3.
(a)(i) [1] Record the current I_{1} shown by the ammeter. Include the unit.
(a)(ii) [2] Record the potential difference (p.d.) V_{1} across the resistance wire BC shown by the voltmeter. Include the unit.
(a)(iii) [1] Calculate the resistance R_{1} of the resistance wire using the equation R_{1} = V_{1} / I_{1}.
(a)(iv) [1] The length of the resistance wire is 39 cm. Calculate r, the resistance per cm of the resistance wire, using the equation r = R_{1} / 39 cm.
(b) [0] The student has a length of the same resistance wire wound in turns on a wooden rod. The ends of the wire stick out at both ends of the winding and 11 whole turns of wire can be counted on the rod.
(b)(i) [1] Record the number of whole turns N of wire on the rod.
(b)(ii) [1] The student measures the diameter d of the rod. d = 1.3 cm. Calculate a value l_{1} for the length of wire on the rod using the equation l_{1} = Nπd.
(c) [0] The student disconnects the resistance wire from the circuit in Fig. 1, connects the wire on the rod to the circuit at B and C, measures the current I_{2} in the circuit, I_{2} = 0.58 A, and measures the p.d. V_{2} across the resistance wire on the rod, V_{2} = 3.1 V.
(c)(i) [1] Calculate the resistance R_{2} of the resistance wire on the rod using the equation R_{2} = V_{2} / I_{2}.
(c)(ii) [1] Calculate another value l_{2} for the length of resistance wire on the rod using your values from (a)(iv) and (c)(i) and the equation l_{2} = R_{2} / r. Give your answer in centimetres to the nearest millimetre.
(d) [2] The values of the lengths l_{1} and l_{2} are different from each other. The value l_{1} from (b)(ii) is from distance measurements. The value l_{2} from (c)(ii) involves electrical measurements. Suggest which value, l_{1} or l_{2}, is more accurate. Give a reason for your answer, comparing the two methods.
-- mark scheme --
(a) [0] 
(a)(i) [1] I_1 = 0.72 A (value and unit both required; cao; allow 0.72 amps; do not allow 0.72 without a unit)
(a)(ii) [2] V_1 = 3.3 (cao; not 3.30) | unit V (allow volts); the unit A is not accepted for a p.d.
(a)(iii) [1] R_{1} = 4.6; allow 4.58 (4.5833); ECF to 2 or more significant figures allowed
(a)(iv) [1] r correct; expect 0.12; allow 0.1175; ECF to 2 or more significant figures allowed
(b) [0] 
(b)(i) [1] N = 11 (cao, not 11.0)
(b)(ii) [1] Correct calculation of l_{1}; accept any answer that rounds to 45 (44.9); ECF allowed for wrong N if correct to 2 significant figures; NOT in terms of π e.g. 14.3 π
(c) [0] 
(c)(i) [1] R_{2} = 5.3; allow two or more significant figures (5.3448) not 5.30
(c)(ii) [1] l_2 = 45.5 (cm) (45.48 from unrounded values), given to the nearest mm (1 d.p.); allow 45.1 if r = 0.1175 and R_2 = 5.3 are used; allow 44.2 if r = 0.12 and R_2 = 5.3 are used; ECF from (a)(iv) and (c)(i); ignore missing unit if cm is given in the question stem
(d) [2] MP1: suitable reason that matches the suggestion; no mark just for the suggestion (l_{1} or l_{2}). e.g. l_{2} more accurate because counting whole turns only / using a ruler to measure the rod diameter gives an inaccurate length OR l_{1} more accurate because fewer readings are required | MP2: sensible comparison with the other method. e.g. electrical measurements are more precise/reliable OR electrical method uses the whole length of the wire OR electrical method involves more measurements; accept other valid reasons; ignore poor experimental practice e.g. parallax / human error
```
changed: wire length 50 cm -> 39 cm; I1 0.44 A -> 0.72 A; V1 1.8 V -> 3.3 V; turns N 7 -> 11; rod diameter 2.3 cm -> 1.3 cm; I2 0.41 A -> 0.58 A; V2 1.8 V -> 3.1 V; Fig. 1 voltmeter label corrected to match the component 'resistor BC'
notes: check: corrected after the checks found: Fig. 1: the voltmeter is across 'resistor BC', which is not a labelled component in the circuit; pictures: 1 redrawn, 2 described in words; check: The ammeter pointer (0.72) and voltmeter pointer (3.3) are given as numbers rather than read from a dial figure, and the wire-on-rod figure is described rather than drawn. Reading a scale is...; check: the mark scheme was corrected after review ((a)(ii) V1 = 3.3 V is fine, but (c)(ii) is wrong: l2 = R2/r = 5.3448/0.11752 = 45.5 only if r = 0.1175; with r = 0.12...); check: the mark scheme was corrected after review ((c)(ii): the scheme gives l2 = 45.5 cm, but with R1 = 3.3/0.72 = 4.583 and r = 0.11751, R2 = 5.3448 gives l2 = 45.48 =...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer used a wrong r (0.11747); the correct r = 4.5833/39 = 0.1175, so l2 = 5.3448/0.11752 = 45.48 cm, which rounds to 45.5, and the...)
**Variant 2: OK** (solver: uncertain, blind score 11/11)
**Rewritten**
```
A student investigates resistance. Fig. 1 shows the circuit. The resistance wire BC is connected between points B and C, with an ammeter in series and a voltmeter across the wire.
[figure] circuit: supply cell, in series switch, ammeter, resistor BC, voltmeter across BC
(a) [0] The meters in the circuit of Fig. 1 are read. The ammeter has a scale from 0 to 1.0 with numbered marks every 0.2 and the pointer is at 0.34. The voltmeter has a scale from 0 to 5 with numbered marks at 0, 1, 2, 3, 4 and 5 and the pointer is at 2.7.
(a)(i) [1] Record the current I_{1} shown by the ammeter. Include the unit.
(a)(ii) [2] Record the potential difference (p.d.) V_{1} across the resistance wire BC shown by the voltmeter. Include the unit.
(a)(iii) [1] Calculate the resistance R_{1} of the resistance wire using the equation R_{1} = V_{1} / I_{1}.
(a)(iv) [1] The length of the resistance wire is 31 cm. Calculate r, the resistance per cm of the resistance wire, using the equation r = R_{1} / 31 cm.
(b) [0] The student has a length of the same resistance wire wound in turns on a wooden rod. The ends of the wire stick out at both ends of the winding and 6 whole turns of wire can be counted on the rod.
(b)(i) [1] Record the number of whole turns N of wire on the rod.
(b)(ii) [1] The student measures the diameter d of the rod. d = 3.2 cm. Calculate a value l_{1} for the length of wire on the rod using the equation l_{1} = Nπd.
(c) [0] The student disconnects the resistance wire from the circuit in Fig. 1, connects the wire on the rod to the circuit at B and C, measures the current I_{2} in the circuit, I_{2} = 0.21 A, and measures the p.d. V_{2} across the resistance wire on the rod, V_{2} = 3.3 V.
(c)(i) [1] Calculate the resistance R_{2} of the resistance wire on the rod using the equation R_{2} = V_{2} / I_{2}.
(c)(ii) [1] Calculate another value l_{2} for the length of resistance wire on the rod using your values from (a)(iv) and (c)(i) and the equation l_{2} = R_{2} / r. Give your answer in centimetres to the nearest millimetre.
(d) [2] The values of the lengths l_{1} and l_{2} are different from each other. The value l_{1} from (b)(ii) is from distance measurements. The value l_{2} from (c)(ii) involves electrical measurements. Suggest which value, l_{1} or l_{2}, is more accurate. Give a reason for your answer, comparing the two methods.
-- mark scheme --
(a) [0] 
(a)(i) [1] I_1 = 0.34 A (cao); unit A required (allow amps / amperes); no mark for 0.34 without unit or with wrong unit; not 0.340
(a)(ii) [2] V_1 = 2.7 (cao); not 2.70 | unit V (allow volts); the unit must be volts, not A
(a)(iii) [1] R_{1} = 7.9; allow 7.94 (7.941); ECF to 2 or more significant figures allowed
(a)(iv) [1] r correct; expect 0.26; allow 0.256 (0.2562); ECF to 2 or more significant figures allowed
(b) [0] 
(b)(i) [1] N = 6 (cao, not 6.0)
(b)(ii) [1] Correct calculation of l_{1}; accept any answer that rounds to 60 (60.3); ECF allowed for wrong N if correct to 2 significant figures; NOT in terms of π e.g. 19.2 π
(c) [0] 
(c)(i) [1] R_{2} = 16; allow two or more significant figures (15.714) not 15.70
(c)(ii) [1] l_2 = 61.3 cm (61.34), calculated from unrounded or 3 s.f. values and given to the nearest mm (1 d.p.); ECF from own r in (a)(iv) and own R_2 in (c)(i); allow 61.5 if r = 0.26 and R_2 = 16 are used (16/0.26 = 61.54); allow 61.6 if r = 0.2548 (7.9/31) and R_2 = 15.7 are used (61.6); must be in cm and not rounded to the nearest cm (not 61)
(d) [2] MP1: suitable reason that matches the suggestion; no mark just for the suggestion (l_{1} or l_{2}). e.g. l_{2} more accurate because counting whole turns only / using a ruler to measure the rod diameter gives an inaccurate length OR l_{1} more accurate because fewer readings are required | MP2: sensible comparison with the other method. e.g. electrical measurements are more precise/reliable OR electrical method uses the whole length of the wire OR electrical method involves more measurements; accept other valid reasons; ignore poor experimental practice e.g. parallax / human error
```
changed: wire length 50 cm -> 31 cm; I1 0.44 A -> 0.34 A; V1 1.8 V -> 2.7 V; turns N 7 -> 6; rod diameter 2.3 cm -> 3.2 cm; I2 0.41 A -> 0.21 A; V2 1.8 V -> 3.3 V; Fig. 1 voltmeter label corrected to match the component label BC
notes: check: corrected after the checks found: Fig. 1: the voltmeter is across 'resistor BC', which is not a labelled component in the circuit; pictures: 1 redrawn, 2 described in words; check: The meter readings are given as numbers rather than read from a dial figure, and the rod figure is described rather than drawn. Reading a scale is therefore less demanding.; check: the mark scheme was corrected after review ((c)(ii) l2 = 61.3 is wrong. R2 = 3.3/0.21 = 15.714 and r = 7.941/31 = 0.25616, so l2 = 15.714/0.25616 = 61.35, which...); check: the mark scheme was corrected after review ((c)(ii): the allowance 'allow 61.6 if r = 0.2548 (7.9/31) and R2 = 15.7 are used' is wrong, because 15.7/0.2548 = 61.6...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value recomputes correctly (R1 = 7.94 Ω, r = 0.2562 Ω/cm, l1 = 60.3 cm, R2 = 15.71 Ω, l2 = 61.34 cm, and the alternative answers 61.5...)
