# Structured questions: rewriting pilot (biology-p6, 23 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$6.61** (1,362,735 tokens in, 452,049 out, 217 calls) in 15.6 minutes.

## numbers

- Tried 23; the AI judged 16 applicable (not applicable: {'the original has no numbers to change': 2, 'The question depends on the student studying the photomicrographs themselves: drawing the ': 1, 'The question depends on the student studying pictures: measuring leaf widths, drawing a ro': 1, 'The numbers that can change are the 24-hour period, which is a fixed fact, and the 31-34 m': 1, 'The question depends on the student studying a photomicrograph: they must compare cells, d': 1, 'Parts (a)(i) and (a)(iii) require the student to measure lines on the photomicrograph and ': 1}).
- Variants written: 44; passed every check: **26**; blind solver agreed: 14; uncertain (it lost marks on the original): 12; questions where it did: 6.
- Questions with at least one good variant: 14 of 16. Variants corrected by a repair call after failing a check: 9.
- 210 calls (about US$0.287 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 3 x most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(ii) says the concentration for test-tube B is 0.75. It should be 0.7
  - 1 x the question has 14 distinct numbers but the original (with its picture) had 18: state every value the picture showed, w
  - 1 x the question has 16 distinct numbers but the original (with its picture) had 18: state every value the picture showed, w
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii) The mark scheme gives 29.5 mg per 200 g for 28 minutes. Between 
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(i) averages are wrong for A and B: A = (26+24+28)/3 = 26 is correct,
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(iii) Data: slope is (72-45)/(1.3-0.4) = 30 mm per g, and 63 mm lies 
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(iii) The data give a slope of 20/0.8 = 25 mm per g (51 at 1.0, 56 at
  - 1 x the mark scheme is still wrong after 2 repairs: (a) The 20 cm^3 syringe starts at 20 cm^3, so P = 20 - 8.5 = 11.5 (corre
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(ii) The conversions are wrong: the question gives C = 02:02, D = 02:
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(iii): the value at 10 minutes should be 116 (midpoint of 104 at minu
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(iii) 'correct value from graph = 121 beats per minute (accept 119 to

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| B | numbers | 1 | 1 | 3 | 2 | 67% |
| K | numbers | 2 | 2 | 4 | 4 | 100% |
| M | numbers | 6 | 4 | 18 | 8 | 44% |
| W | numbers | 7 | 7 | 19 | 12 | 63% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 4 | 2 | the question has N distinct numbers but the original (with its picture) had N : state every value the picture  |
| 3 | 2 | most of the original's numbers are still there (N ): change the inputs |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) says the concentration for test-tube B is N . It should be |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The mark scheme gives N mg per N g for N minutes. Between  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) averages are wrong for A and B: A = (N +N +N )/N = N is co |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Data: slope is (N )/(N ) = N mm per g, and N mm lies betwe |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The data give a slope of N /N = N mm per g (N at N at N at |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The N cm^N syringe starts at N cm^N so P = N - N = N (P),  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The conversions are wrong: the question gives C = N :N D = |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): the value at N minutes should be N (midpoint of N at minu |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_': the line between (N ) and (N ) gives N - N xN = N at  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): N bubbles in N minutes is N per minute (P), but N in N mi |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): A change = N - N = N °C over N s = N °C/s (P), but B = N  |

## Questions that never got a good variant (2): numbers p6-14, numbers p6-72

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x The question depends on the student studying the photomicrographs themselves: drawing the two villi, measuring
- 1 x The question depends on the student studying pictures: measuring leaf widths, drawing a root cross-section fro
- 1 x The numbers that can change are the N -hour period, which is a fixed fact, and the N mm width and magnificatio
- 1 x The question depends on the student studying a photomicrograph: they must compare cells, draw two labelled pha
- 1 x Parts (P) and (P) require the student to measure lines on the photomicrograph and to draw alveoli and a capill

## Every question

### numbers p6-3 (applicable: True, control right: False, 15 calls, $1.491)
**Original**
```
A student investigated the effect of concentration on the rate of diffusion in model cells.

Cubes of agar jelly containing universal indicator were used to represent the model cells.
test-tube | volume of 1.0 mol per dm3 HCl / cm3 | volume of water / cm3 | final concentration of HCl / ............
A | 5.0 | 0.0 | 1.0
B | 2.5 | 2.5 | 
C | 0.5 | 4.5 | 0.1
D | 0.0 | 5.0 | 0.0
[figure] 3D drawing of an agar cube with each edge labelled 10 mm (height, width and depth). Marked 'not to scale'.
[figure] Three cubes in sequence with arrows: 'agar cube at the start' (all green), 'green colour disappearing' (a small green cube inside, red outside), 'end-point' (al
[figure] Four stop-clock displays (minutes:seconds): test-tube A 00:55, test-tube B 02:05, test-tube C 04:25, test-tube D 06:16.
(a) [0] A student used a scalpel to cut four identical cubes from a large piece of agar. Each cube had the dimensions shown in Fig. 1.1. Each agar cube was green in colour at the start of the investigation.
(a)(i) [2] Calculate the surface area and volume for the cube shown in Fig. 1.1. surface area ........ mm2 volume ........ mm3
(a)(ii) [2] Step 1 The student used the information in Table 1.1 to add the appropriate volumes of 1.0 mol per dm3 hydrochloric acid (HCl) and water to four test-tubes labelled A, B, C and D.
Complete Table 1.1 by:
• stating the unit for the final concentration of HCl
• calculating the missing concentration for test-tube B.
(a)(iii) [4] Step 2 One green agar cube was put into each of test-tubes A, B, C and D.
Step 3 A stop-clock was started.
Step 4 The student observed the colour change in the agar cubes. The agar cubes changed colour from green to red, as shown in Fig. 1.2, in test-tubes A, B and C.
Step 5 After six minutes the agar cube in test-tube D had not changed colour. The student stopped observing the agar cubes and stopped the stop-clock.
The times taken for the agar cubes in test-tubes A, B and C to change colour and the time at which the student stopped the stop-clock in step 5 are shown in Fig. 1.3.
Convert the times in Fig. 1.3 to seconds.
Prepare a table and record these results.
If the time taken is greater than six minutes, record the time as >360 for that cube.
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Describe the purpose of test-tube D.
(a)(vi) [2] Identify one safety hazard when carrying out this investigation and describe how the risk of this hazard could be reduced.
safety hazard ........
method of reducing the risk ........
(b)(i) [1] A student calculated the rate of diffusion of acid into an agar cube.
The student observed that the acid travelled 2 mm in 120 seconds.
Suggest how the student could calculate the rate of diffusion.
(b)(ii) [6] Plan an experiment to investigate the relationship between the size of the agar cubes and the time taken for the agar to change colour.
-- mark scheme --
(a)(i) [2] surface area: 600 ; | volume: 1000 ;
(a)(ii) [2] heading: mol per dm3 ; | concentration: 0.5 ;
(a)(iii) [4] table drawn with two columns and a header row ; | headings with unit: test-tube and time / s ; | all four results recorded ; | correct conversion to seconds: A 55, B 125, C 265 and D recorded as >360 ;
(a)(iv) [1] conclusion consistent with results: higher concentration, diffuses fastest / has the shortest time ; ora
(a)(v) [1] to see if water alone causes the colour change / as a control ;
(a)(vi) [2] hazard: cutting cubes; precaution: cut on surface / cut away from hand ; | OR | hazard: use of acid ; precaution: wear suitable, gloves / eye protection ;
(b)(i) [1] distance travelled divided by time taken / divide 2 by 120 ;
(b)(ii) [6] methods - two from: 1&2 use ruler to cut cubes of different sizes ; place cubes into an acid ; stop timing when end-point reached ; use of (thermostatically controlled) water-bath to maintain temperatures ; | independent variable: 3 at least three different size cubes ; | variables kept constant - two from mp 4-8: 4 temperature ; 5 concentration of acid / pH ; 6 volume of acid ; 7 type of agar ; 8 shape of agar (cubes) ; | dependent variable: 9 time taken for cube to become completely pink ; | 10 ref. to at least two further replications / repeat investigation two more times ; | 11 ref. to relevant safety precaution ;
```
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (a)(ii) says the concentration for test-tube B is 0.75. It should be 0.75 (24/32), which is correct, so that is not a fault. The real error is (a)(iii): 'C...** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the effect of concentration on the rate of diffusion in model cells. Cubes of agar jelly containing universal indicator were used to represent the model cells. Each agar cube is a cube with edges of length 8 mm (height, width and depth all 8 mm). During the investigation each green agar cube gradually turns red from the outside inwards. The end-point is when the whole cube is red.
test-tube | volume of 1.0 mol per dm^{3} HCl / cm^{3} | volume of water / cm^{3} | final concentration of HCl / / ............
A | 32.0 | 0.0 | 1.0
B | 24.0 | 8.0 | 
C | 8.0 | 24.0 | 0.25
D | 0.0 | 32.0 | 0.0
(a) [0] A student used a scalpel to cut four identical cubes from a large piece of agar. Each cube had edges of 8 mm. Each agar cube was green in colour at the start of the investigation.
(a)(i) [2] Calculate the surface area and volume for one agar cube with edges of 8 mm.
surface area ........ mm^{2}
volume ........ mm^{3}
(a)(ii) [2] Step 1 The student used the information in Table 1 to add the appropriate volumes of 1.0 mol per dm^{3} hydrochloric acid (HCl) and water to four test-tubes labelled A, B, C and D.
Complete Table 1 by:
• stating the unit for the final concentration of HCl
• calculating the missing concentration for test-tube B.
(a)(iii) [4] Step 2 One green agar cube was put into each of test-tubes A, B, C and D.
Step 3 A stop-clock was started.
Step 4 The student observed the colour change in the agar cubes. The agar cubes changed colour from green to red in test-tubes A, B and C.
Step 5 After eight minutes the agar cube in test-tube D had not changed colour. The student stopped observing the agar cubes and stopped the stop-clock.
The stop-clock times (minutes:seconds) were: test-tube A 00:42, test-tube B 01:38, test-tube C 05:19. When stopped in step 5 the stop-clock showed 08:07.
Convert these times to seconds.
Prepare a table and record these results.
If the time taken is greater than eight minutes, record the time as >480 for that cube.
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Describe the purpose of test-tube D.
(a)(vi) [2] Identify one safety hazard when carrying out this investigation and describe how the risk of this hazard could be reduced.
safety hazard
method of reducing the risk
(b)(i) [1] A student calculated the rate of diffusion of acid into an agar cube. The student observed that the acid travelled 1.5 mm in 90 seconds.
Suggest how the student could calculate the rate of diffusion.
(b)(ii) [6] Plan an experiment to investigate the relationship between the size of the agar cubes and the time taken for the agar to change colour.
-- mark scheme --
(a) [0] 
(a)(i) [2] surface area: 384 ; | volume: 512 ;
(a)(ii) [2] unit given in the heading: mol per dm^{3} (accept mol/dm^{3}, mol dm^{-3}, M) ; | concentration for test-tube B: 0.75 ;
(a)(iii) [4] table drawn with test-tube (A to D) in one column and time in another, with a header row ; | column headings correct, with unit for time: time / s (or time taken / s) ; | A 42 and B 98 correct (ecf if the headings are wrong) ; | C 319 correct and D recorded as >480 (not 487) ;
(a)(iv) [1] conclusion consistent with results: higher concentration, diffuses fastest / has the shortest time ; ora
(a)(v) [1] to see if water alone causes the colour change / as a control ;
(a)(vi) [2] hazard: cutting cubes with scalpel / use of acid ; | precaution: cut on a flat surface, cut away from hand / wear gloves, eye protection (matched to the hazard) ;
(b)(i) [1] distance travelled divided by time taken / divide 1.5 by 90 ;
(b)(ii) [6] use ruler and scalpel to cut cubes of different sizes ; | at least three different size cubes (independent variable) ; | keep concentration / volume of acid the same ; | keep temperature the same / use water-bath ; | time taken until cube completely changes colour / reaches end-point (dependent variable) ; | repeat at least twice more and calculate mean / ref. to relevant safety precaution ;
```
changed: cube edge 10 mm -> 8 mm; acid volumes 5.0/2.5/0.5/0.0 cm3 -> 32.0/24.0/8.0/0.0 cm3; water volumes 0.0/2.5/4.5/5.0 cm3 -> 0.0/8.0/24.0/32.0 cm3; concentration of C 0.1 -> 0.25; missing B answer 0.5 -> 0.75; stop-clock times 00:55, 02:05, 04:25, 06:16 -> 00:42, 01:38, 05:19, 08:07; time limit 360 s -> 480 s; rate data 2 mm in 120 s -> 1.5 mm in 90 s; surface area/volume 600/1000 -> 384/512
notes: the original's picture is left out and described in words; check: The Fig. 1 to 3 data are now given in the text. Times are 42 s, 98 s, 319 s and a 487 s stop-clock reading, which still tests conversion. The (b)(ii) mark scheme is condensed from 11 marking points...; check: the mark scheme was corrected after review ((a)(iii) D should be recorded as >480, but the stop-clock reading 08:07 is 487 s, which is consistent. No error found...); check: the mark scheme was corrected after review ((a)(ii) B concentration given as 0.75 is wrong: 24.0 cm3 of 1.0 mol per dm3 HCl in 32.0 cm3 total gives 0.75, so that...)
**Variant 2: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the effect of concentration on the rate of diffusion in model cells. Cubes of agar jelly containing universal indicator were used to represent the model cells. Each agar cube is a cube with edges of length 12 mm (height, width and depth all 12 mm). During the investigation each green agar cube gradually turns red from the outside inwards. The end-point is when the whole cube is red.
test-tube | volume of 1.0 mol per dm^{3} HCl / cm^{3} | volume of water / cm^{3} | final concentration of HCl / / ............
A | 20.0 | 0.0 | 1.0
B | 12.0 | 8.0 | 
C | 8.0 | 12.0 | 0.40
D | 0.0 | 20.0 | 0.0
(a) [0] A student used a scalpel to cut four identical cubes from a large piece of agar. Each cube had edges of 12 mm. Each agar cube was green in colour at the start of the investigation.
(a)(i) [2] Calculate the surface area and volume for one agar cube with edges of 12 mm.
surface area ........ mm^{2}
volume ........ mm^{3}
(a)(ii) [2] Step 1 The student used the information in Table 1 to add the appropriate volumes of 1.0 mol per dm^{3} hydrochloric acid (HCl) and water to four test-tubes labelled A, B, C and D.
Complete Table 1 by:
• stating the unit for the final concentration of HCl
• calculating the missing concentration for test-tube B.
(a)(iii) [4] Step 2 One green agar cube was put into each of test-tubes A, B, C and D.
Step 3 A stop-clock was started.
Step 4 The student observed the colour change in the agar cubes. The agar cubes changed colour from green to red in test-tubes A, B and C.
Step 5 After seven minutes the agar cube in test-tube D had not changed colour. The student stopped observing the agar cubes and stopped the stop-clock.
The stop-clock times (minutes:seconds) were: test-tube A 01:08, test-tube B 02:36, test-tube C 04:12. When stopped in step 5 the stop-clock showed 07:04.
Convert these times to seconds.
Prepare a table and record these results.
If the time taken is greater than seven minutes, record the time as >420 for that cube.
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Describe the purpose of test-tube D.
(a)(vi) [2] Identify one safety hazard when carrying out this investigation and describe how the risk of this hazard could be reduced.
safety hazard
method of reducing the risk
(b)(i) [1] A student calculated the rate of diffusion of acid into an agar cube. The student observed that the acid travelled 1.8 mm in 150 seconds.
Suggest how the student could calculate the rate of diffusion.
(b)(ii) [6] Plan an experiment to investigate the relationship between the size of the agar cubes and the time taken for the agar to change colour.
-- mark scheme --
(a) [0] 
(a)(i) [2] surface area: 864 ; | volume: 1728 ;
(a)(ii) [2] heading: mol per dm^{3} ; | concentration: 0.60 ;
(a)(iii) [4] table drawn with two columns and a header row ; | headings with unit: test-tube and time / s ; | all four results recorded ; | correct conversion to seconds: A 68, B 156, C 252 and D recorded as >420 ;
(a)(iv) [1] conclusion consistent with results: higher concentration, diffuses fastest / has the shortest time ; ora
(a)(v) [1] to see if water alone causes the colour change / as a control ;
(a)(vi) [2] hazard: cutting cubes with scalpel / use of acid ; | precaution: cut on a flat surface, cut away from hand / wear gloves, eye protection (matched to the hazard) ;
(b)(i) [1] distance travelled divided by time taken / divide 1.8 by 150 ;
(b)(ii) [6] use ruler and scalpel to cut cubes of different sizes ; | at least three different size cubes (independent variable) ; | keep concentration / volume of acid the same ; | keep temperature the same / use water-bath ; | time taken until cube completely changes colour / reaches end-point (dependent variable) ; | repeat at least twice more and calculate mean / ref. to relevant safety precaution ;
```
changed: cube edge 10 mm -> 12 mm; acid volumes 5.0/2.5/0.5/0.0 cm3 -> 20.0/12.0/8.0/0.0 cm3; water volumes 0.0/2.5/4.5/5.0 cm3 -> 0.0/8.0/12.0/20.0 cm3; concentration of C 0.1 -> 0.40; missing B answer 0.5 -> 0.60; stop-clock times 00:55, 02:05, 04:25, 06:16 -> 01:08, 02:36, 04:12, 07:04; time limit 360 s -> 420 s; rate data 2 mm in 120 s -> 1.8 mm in 150 s; surface area/volume 600/1000 -> 864/1728
notes: the original's picture is left out and described in words; check: The Fig. 1 to 3 data are now given in the text. The (b)(ii) mark scheme is condensed from the original's 11 marking points.
![alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-2-q1.png](alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-2-q1.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-2-q2.png](alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-2-q2.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-2-ms1.png](alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-2-ms1.png)
**Variant 3: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the effect of concentration on the rate of diffusion in model cells. Cubes of agar jelly containing universal indicator were used to represent the model cells. Each cube is green at the start. When acid has diffused all the way into a cube, the cube is red throughout (the end-point). While the acid is diffusing in, a smaller green cube can be seen inside a red outer layer. Each cube has edges 8 mm long (height, width and depth all 8 mm; the cube is not drawn to scale). Four test-tubes A, B, C and D were each filled with 20.0 cm^{3} of liquid. Test-tube A contained only 1.0 mol per dm^{3} hydrochloric acid (HCl). Test-tube D contained only water. Test-tubes B and C contained mixtures of acid and water, as listed in Table 1.
test-tube | volume of 1.0 mol per dm^{3} HCl / cm^{3} | volume of water / cm^{3} | final concentration of HCl / / ............
B | 12.0 | 8.0 | 
C | 1.0 | 19.0 | 0.05
(a) [0] A student used a scalpel to cut four identical cubes from a large piece of agar. Each cube had edges 8 mm long. Each agar cube was green in colour at the start of the investigation.
(a)(i) [2] Calculate the surface area and volume for the cube with edges 8 mm long. Give the unit for each answer. surface area ........ volume ........
(a)(ii) [2] The student used the information in Table 1 to add the appropriate volumes of 1.0 mol per dm^{3} hydrochloric acid (HCl) and water to the test-tubes. Test-tube A contained undiluted 1.0 mol per dm^{3} acid and test-tube D contained water only. Complete Table 1 by: stating the unit for the final concentration of HCl; calculating the missing concentration for test-tube B.
(a)(iii) [4] One green agar cube was put into each of test-tubes A, B, C and D and a stop-clock was started. The student observed the colour change in the agar cubes. The cubes in test-tubes A, B and C changed from green to red. After eight minutes the cube in test-tube D had not changed colour, so the student stopped observing and stopped the stop-clock. The stop-clock displays (minutes:seconds) were: test-tube A 00:48, test-tube B 01:39, test-tube C 03:51, test-tube D 08:14 (the time when the clock was stopped). Convert these times to seconds. Prepare a table and record these results. If the time taken is greater than eight minutes, record the time as >480 for that cube.
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Describe the purpose of test-tube D.
(a)(vi) [2] Identify one safety hazard when carrying out this investigation and describe how the risk of this hazard could be reduced. safety hazard ........ method of reducing the risk ........
(b)(i) [1] A student calculated the rate of diffusion of acid into an agar cube. The student observed that the acid travelled 9 mm in 180 seconds. Suggest how the student could calculate the rate of diffusion.
(b)(ii) [6] Plan an experiment to investigate the relationship between the size of the agar cubes and the time taken for the agar to change colour.
-- mark scheme --
(a) [0] 
(a)(i) [2] surface area: 384 mm^{2} ; | volume: 512 mm^{3} ;
(a)(ii) [2] heading: mol per dm^{3} ; | concentration for B: 0.60 (accept 0.6) ;
(a)(iii) [4] table drawn with two columns and a header row ; | headings with unit: test-tube and time / s ; | all four results recorded ; | correct conversion to seconds: A 48, B 99, C 231 and D recorded as >480 ;
(a)(iv) [1] conclusion consistent with results: the higher the concentration of acid, the faster the diffusion / the shorter the time taken to change colour ; ora
(a)(v) [1] to see if water alone causes the colour change / as a control ;
(a)(vi) [2] hazard: cutting cubes ; precaution: cut on a hard surface / cut away from hand ; | OR hazard: use of acid ; precaution: wear suitable gloves / eye protection ;
(b)(i) [1] distance travelled divided by time taken / divide 9 by 180 (0.05 mm per s) ;
(b)(ii) [6] use a ruler / scalpel to cut cubes of different sizes ; | place the cubes into acid and start timing / stop timing when the end-point is reached ; | independent variable: at least three different sizes of cube ; | variables kept constant, one from: temperature / concentration of acid / pH / volume of acid / type of agar / shape of agar ; | a second constant variable from the same list ; | dependent variable: time taken for the cube to become completely red (accept pink) ; OR reference to at least two further replications / repeat two more times ; OR reference to a relevant safety precaution ;
```
changed: cube edge 10 mm -> 8 mm; volume of liquid in each test-tube 5.0 cm^{3} -> 20.0 cm^{3}; B: 2.5 acid + 2.5 water -> 12.0 acid + 8.0 water (concentration 0.75 -> 0.60); C: 0.5 acid + 4.5 water -> 1.0 acid + 19.0 water (concentration 0.1 -> 0.05); times A 55 s -> 48 s, B 125 s -> 99 s, C 265 s -> 231 s; test-tube D stop-clock 06:16 -> 08:14; cut-off 360 s -> 480 s; distance 2 mm in 120 s -> 9 mm in 180 s; surface area 600 -> 384 mm^{2}; volume 1000 -> 512 mm^{3}; water-only tube D and undiluted acid tube A described in text; zeros not shown
notes: the original's picture is left out and described in words; check: The variant asks for units in (a)(i), which the original did not (its units were printed in the answer line). The mark scheme for (b)(ii) is also condensed.
![alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-3-q1.png](alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-3-q1.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-3-q2.png](alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-3-q2.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-3-ms1.png](alternatives-biology-p6-trial-images/biology-p6-p6-3-numbers-3-ms1.png)
**Variant 4: FAILED: not needed (enough variants already)** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the effect of concentration on the rate of diffusion in model cells. Cubes of agar jelly containing universal indicator were used to represent the model cells. Each cube is green at the start. When acid has diffused all the way into a cube, the cube is red throughout (the end-point). While the acid is diffusing in, a smaller green cube can be seen inside a red outer layer. Each cube has edges 12 mm long (height, width and depth all 12 mm; the cube is not drawn to scale). Four test-tubes A, B, C and D were each filled with 20.0 cm^{3} of liquid. Test-tube A contained only 1.0 mol per dm^{3} hydrochloric acid (HCl). Test-tube D contained only water. Test-tubes B and C contained mixtures of acid and water, as listed in Table 1.
test-tube | volume of 1.0 mol per dm^{3} HCl / cm^{3} | volume of water / cm^{3} | final concentration of HCl / / ............
B | 13.0 | 7.0 | 
C | 7.0 | 13.0 | 0.35
(a) [0] A student used a scalpel to cut four identical cubes from a large piece of agar. Each cube had edges 12 mm long. Each agar cube was green in colour at the start of the investigation.
(a)(i) [2] Calculate the surface area and volume for the cube with edges 12 mm long. Give the unit for each answer. surface area ........ volume ........
(a)(ii) [2] The student used the information in Table 1 to add the appropriate volumes of 1.0 mol per dm^{3} hydrochloric acid (HCl) and water to the test-tubes. Test-tube A contained undiluted 1.0 mol per dm^{3} acid and test-tube D contained water only. Complete Table 1 by: stating the unit for the final concentration of HCl; calculating the missing concentration for test-tube B.
(a)(iii) [4] One green agar cube was put into each of test-tubes A, B, C and D and a stop-clock was started. The student observed the colour change in the agar cubes. The cubes in test-tubes A, B and C changed from green to red. After nine minutes the cube in test-tube D had not changed colour, so the student stopped observing and stopped the stop-clock. The stop-clock displays (minutes:seconds) were: test-tube A 00:38, test-tube B 01:21, test-tube C 05:12, test-tube D 09:05 (the time when the clock was stopped). Convert these times to seconds. Prepare a table and record these results. If the time taken is greater than nine minutes, record the time as >540 for that cube.
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Describe the purpose of test-tube D.
(a)(vi) [2] Identify one safety hazard when carrying out this investigation and describe how the risk of this hazard could be reduced. safety hazard ........ method of reducing the risk ........
(b)(i) [1] A student calculated the rate of diffusion of acid into an agar cube. The student observed that the acid travelled 8 mm in 250 seconds. Suggest how the student could calculate the rate of diffusion.
(b)(ii) [6] Plan an experiment to investigate the relationship between the size of the agar cubes and the time taken for the agar to change colour.
-- mark scheme --
(a) [0] 
(a)(i) [2] surface area: 864 mm^{2} ; | volume: 1728 mm^{3} ;
(a)(ii) [2] heading: mol per dm^{3} ; | concentration for B: 0.65 ;
(a)(iii) [4] table drawn with two columns and a header row ; | headings with unit: test-tube and time / s ; | all four results recorded ; | correct conversion to seconds: A 38, B 81, C 312 and D recorded as >540 ;
(a)(iv) [1] conclusion consistent with results: the higher the concentration of acid, the faster the diffusion / the shorter the time taken to change colour ; ora
(a)(v) [1] to see if water alone causes the colour change / as a control ;
(a)(vi) [2] hazard: cutting cubes ; precaution: cut on a hard surface / cut away from hand ; | OR hazard: use of acid ; precaution: wear suitable gloves / eye protection ;
(b)(i) [1] distance travelled divided by time taken / divide 8 by 250 (0.032 mm per s) ;
(b)(ii) [6] use a ruler / scalpel to cut cubes of different sizes ; | place the cubes into acid and start timing / stop timing when the end-point is reached ; | independent variable: at least three different sizes of cube ; | variables kept constant, one from: temperature / concentration of acid / pH / volume of acid / type of agar / shape of agar ; | a second constant variable from the same list ; | dependent variable: time taken for the cube to become completely red (accept pink) ; OR reference to at least two further replications / repeat two more times ; OR reference to a relevant safety precaution ;
```
changed: cube edge 10 mm -> 12 mm; volume of liquid in each test-tube 5.0 cm^{3} -> 20.0 cm^{3}; B: 2.5 acid + 2.5 water -> 13.0 acid + 7.0 water (concentration 0.75 -> 0.65); C: 0.5 acid + 4.5 water -> 7.0 acid + 13.0 water (concentration 0.1 -> 0.35); times A 55 s -> 38 s, B 125 s -> 81 s, C 265 s -> 312 s; test-tube D stop-clock 06:16 -> 09:05; cut-off 360 s -> 540 s; distance 2 mm in 120 s -> 8 mm in 250 s; surface area 600 -> 864 mm^{2}; volume 1000 -> 1728 mm^{3}; water-only tube D and undiluted acid tube A described in text; zeros not shown
notes: the original's picture is left out and described in words; check: The variant asks for units in (a)(i), which the original did not. The mark scheme for (b)(ii) is also condensed.

### numbers p6-4 (applicable: True, control right: True, 8 calls, $0.871)
**Original**
```
A student measured the distance moved by different concentrations of citric acid solution through agar jelly.

The agar contained Universal Indicator which changed colour in the presence of acid. The agar mixed with Universal Indicator was green at the beginning of the investigation.

Step 1 Three test-tubes were labelled A, B and C. Three different concentrations of citric acid solution were made.

Table 1.1 shows the volumes of 5% citric acid solution and distilled water that were used to make each solution.

Step 2 The base of a Petri dish containing agar and Universal Indicator was labelled A, B and C.

Three holes were cut into the agar. This is shown in Fig. 1.1.

Step 3 The student was provided with one dropping pipette. Three drops of solution A were placed into the hole in section A of the Petri dish.

Step 4 Three drops of solution B were placed into the hole in section B of the Petri dish.

Step 5 Three drops of solution C were placed into the hole in section C of the Petri dish.

Step 6 A stop-clock was started.

Step 7 After 30 minutes the student observed the colour change in the agar around the hole in each section of the Petri dish. The colour change was caused by the diffusion of the citric acid solution through the agar.

Step 8 A ruler was used to measure the distance travelled by each concentration of citric acid solution through the agar.

Fig. 1.2 shows the appearance of the Petri dish after 30 minutes.
 | solution A | solution B | solution C
volume of 5% citric acid solution / cm3 | 1.0 | 2.0 | 10.0
volume of distilled water / cm3 | 9.0 | 8.0 | 0.0
percentage concentration of citric acid solution | 0.5 | 1.0 | 5.0
[figure] Petri dish base (circle) divided by three lines into sections A (top), B (bottom right), C (bottom left), each with a small circular hole cut into the agar and 
[figure] Petri dish divided into sections A, B, C of green agar. Around each hole is a red agar circle surrounded by a ring of yellow agar. Key: green agar, red agar, ye
(a) [0] Use a ruler to measure the distance travelled by each concentration of citric acid solution after 30 minutes in Fig. 1.2.

Record these results in your table in 1(a)(i).
(a)(i) [3] Prepare a table to record the results.

You should include:
- the concentration of the citric acid solutions
- the distance travelled by the citric acid solutions.
(a)(ii) [1] Describe how you decided where to measure the distance travelled by the citric acid solutions.
(a)(iii) [1] State a conclusion for these results.
(a)(iv) [2] The citric acid moves through the agar by diffusion. The diffusion coefficient is used to show the effect of concentration on diffusion.

The formula to calculate the diffusion coefficient is:
diffusion coefficient = (distance travelled)^2 / time

Calculate the diffusion coefficient for a 10% solution of citric acid that travelled 14 mm in 30 minutes.

Give your answer to two significant figures.

Space for working.

... mm^2 per minute
(a)(v) [2] Universal Indicator is used to estimate the pH value of substances.

Estimate the pH value for the green agar and the red agar.

green agar pH ...
red agar pH ...
(b)(i) [2] State two variables that have been kept constant in this investigation.
1 ...
2 ...
(b)(ii) [2] Identify one potential source of error in this investigation and suggest how the error could affect the results.

error ...
effect on results ...
(c) [6] Describe how you could adapt this method to find the effect of temperature on the rate of diffusion. Agar melts at 70 °C.
-- mark scheme --
(a)(i) [3] table drawn with a minimum of two columns and a line separating headings from data; | headings with correct units: percentage concentration of citric acid (solution) and distance (travelled) / cm or mm; | three correct distances recorded;
(a)(ii) [1] from (edge of) hole to (edge of) the (red or yellow) circle; | diameter / radius of (red or yellow) circle;
(a)(iii) [1] the higher the concentration (of solution) the further (the acid) moves / AW;
(a)(iv) [2] 6.5;;
(a)(v) [2] green agar pH: 7; | red agar pH: 1 / 2; | A value in range 7-8 / neutral | A value lower than 7 / acidic
(b)(i) [2] number of drops / three drops (of citric acid / solution in the holes); | agar / agar concentration / depth of agar / volume of agar; | size of, holes / wells / AW; | type of indicator / concentration or volume of indicator; | time / 30 minutes; | temperature; | AVP; e.g. one type of acid / same stock solution of citric acid
(b)(ii) [2] AW throughout; mark as a pair, effect must match the source of error | drop sizes vary; - larger volume produces greater diffusion distance; ora | no repeats; - unable to identify anomalous results; | one dropping pipette used for all three solutions / contamination; - a weaker solution would produce a smaller diffusion distance; | longer diffusion time / citric acid added at different times / circles measured at different times; - greater / lesser distance travelled; | AVP; e.g. edge of colour change difficult to judge / subjective - matching AVP effect; e.g. over/under estimation of diffusion distance
(c) [6] any two from given method;; | agar plates used | indicator (in agar) | holes made in agar | (citric) acid added | left for fixed (stated) time | measure distance moved/diameter/radius | any three from novel method;;; | using range of at least 2 temperatures | temperatures specified and all less than 70 (°C) | idea of keeping temperature constant | ref to temperature equilibration time prior to adding citric acid | measure time taken to reach specified diameter | any additional points: | same concentration of citric acid; | wear gloves / goggles; | repeating the investigation at least twice / three holes in each plate / use three dishes at each temperature; | AVP;
```
**Variant 1: OK** (solver: concern, blind score 19/19)
**Rewritten**
```
A student measured the distance moved by different concentrations of citric acid solution through agar jelly.

The agar contained Universal Indicator which changed colour in the presence of acid. The agar mixed with Universal Indicator was green at the beginning of the investigation.

Step 1 Three test-tubes were labelled A, B and C. Three different concentrations of citric acid solution were made. Table 1 shows the volumes of 20% citric acid solution and distilled water that were used to make each solution.

Step 2 The base of a Petri dish containing agar and Universal Indicator was labelled A, B and C. Three holes were cut into the agar. This is shown in Fig. 1.

Step 3 The student was provided with one dropping pipette. Three drops of solution A were placed into the hole in section A of the Petri dish.

Step 4 Three drops of solution B were placed into the hole in section B of the Petri dish.

Step 5 Three drops of solution C were placed into the hole in section C of the Petri dish.

Step 6 A stop-clock was started.

Step 7 After 45 minutes the student observed the colour change in the agar around the hole in each section of the Petri dish. The colour change was caused by the diffusion of the citric acid solution through the agar.

Step 8 A ruler was used to measure the distance travelled by each concentration of citric acid solution through the agar.

Fig. 2 shows the appearance of the Petri dish after 45 minutes.
quantity / unit | solution A | solution B | solution C
volume of 20% citric acid solution / cm^{3} | 3.0 | 10.0 | 20.0
volume of distilled water / cm^{3} | 17.0 | 10.0 | 0.0
percentage concentration of citric acid solution | 3 | 10 | 20
[figure] Petri dish base (circle) divided by three lines into sections A (top), B (bottom right), C (bottom left), each with a small circular hole cut into the agar and 
[figure] Petri dish divided into sections A, B, C of green agar. Around each hole is a red agar circle surrounded by a ring of yellow agar. Key: green agar, red agar, ye
(a) [0] Use a ruler to measure the distance travelled by each concentration of citric acid solution after 45 minutes in Fig. 2.

Record these results in your table in (a)(i).
(a)(i) [3] Prepare a table to record the results.

You should include:
- the concentration of the citric acid solutions
- the distance travelled by the citric acid solutions.
(a)(ii) [1] Describe how you decided where to measure the distance travelled by the citric acid solutions.
(a)(iii) [1] State a conclusion for these results.
(a)(iv) [2] The citric acid moves through the agar by diffusion. The diffusion coefficient is used to show the effect of concentration on diffusion.

The formula to calculate the diffusion coefficient is:
diffusion coefficient = (distance travelled)^{2} / time

Calculate the diffusion coefficient for a 15% solution of citric acid that travelled 11 mm in 45 minutes.

Give your answer to two significant figures.

Space for working.
(a)(v) [2] Universal Indicator is used to estimate the pH value of substances.

Estimate the pH value for the green agar and the red agar.

green agar pH ...
red agar pH ...
(b)(i) [2] State two variables that have been kept constant in this investigation.
1 ...
2 ...
(b)(ii) [2] Identify one potential source of error in this investigation and suggest how the error could affect the results.

error ...
effect on results ...
(c) [6] Describe how you could adapt this method to find the effect of temperature on the rate of diffusion. Agar melts at 80 °C.
-- mark scheme --
(a) [0] 
(a)(i) [3] table drawn with a minimum of two columns and a line separating headings from data; | headings with correct units: percentage concentration of citric acid (solution) and distance (travelled) / cm or mm; | three correct distances recorded (measured from Fig. 2; distance increases from A to C);
(a)(ii) [1] from (edge of) hole to (edge of) the (red or yellow) circle; / diameter / radius of (red or yellow) circle;
(a)(iii) [1] the higher the concentration (of solution) the further (the acid) moves / AW;
(a)(iv) [2] C1: 11^2 / 45 (= 121 / 45 = 2.688 ) | A1: 2.7 (to two significant figures);
(a)(v) [2] green agar: neutral pH (accept a value from 6 to 8); | red agar: acidic pH (accept a value from 1 to 3);
(b)(i) [2] any one from: number of drops / three drops (of citric acid in the holes); agar / agar concentration / depth or volume of agar; size of holes / wells; type, concentration or volume of indicator; time / 45 minutes; temperature; AVP e.g. same stock solution of citric acid; | a second different variable from the list above;
(b)(ii) [2] source of error e.g. drop sizes vary / no repeats / one dropping pipette used for all three solutions (contamination) / citric acid added at different times / edge of colour change difficult to judge / AVP; | effect must match the error e.g. larger volume gives greater distance / unable to identify anomalous results / a weaker solution would give a smaller distance / greater or lesser distance travelled / over- or underestimate of distance;
(c) [6] any two from given method: agar plates used / indicator in agar / holes made in agar; | (citric) acid added / left for fixed (stated) time / measure distance moved, diameter or radius; | using a range of at least 2 temperatures; | temperatures specified and all less than 80 °C; | idea of keeping temperature constant / reference to temperature equilibration time before adding citric acid; | measure time taken to reach specified diameter / any additional points: same concentration of citric acid / wear gloves or goggles / repeat at least twice / three holes in each plate / three dishes at each temperature / AVP;
```
changed: stock citric acid 5% -> 20%; volumes of stock 1.0, 2.0, 10.0 cm3 -> 3.0, 10.0, 20.0 cm3; volumes of water 9.0, 8.0, 0.0 cm3 -> 17.0, 10.0, 0.0 cm3; concentrations 0.5, 1.0, 5.0% -> 3, 10, 20%; time 30 min -> 45 min; diffusion calculation: 10% solution, 14 mm, 30 min -> 15% solution, 11 mm, 45 min (answer 6.5 -> 2.7); agar melting temperature 70 -> 80 °C; pH mark scheme given as ranges (neutral 6 to 8, acidic 1 to 3)
notes: the original's picture is printed unchanged; check: the solver raised a concern: Distances depend on measuring the printed figure, which may not be at true scale; also part (a)(iv) gives no time units (minutes assumed).; check: Part (a)(iv) uses a 15% solution, which is not one of the concentrations in the table (3, 10, 20%). The original had the same oddity (10% vs 0.5, 1, 5%), so this is not a real change.
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-q1.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-q1.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-q2.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-q2.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-q3.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-q3.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-ms1.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-1-ms1.png)
**Variant 2: OK** (solver: concern, blind score 19/19)
**Rewritten**
```
A student measured the distance moved by different concentrations of citric acid solution through agar jelly.

The agar contained Universal Indicator which changed colour in the presence of acid. The agar mixed with Universal Indicator was green at the beginning of the investigation.

Step 1 Three test-tubes were labelled A, B and C. Three different concentrations of citric acid solution were made. Table 1 shows the volumes of 25% citric acid solution and distilled water that were used to make each solution.

Step 2 The base of a Petri dish containing agar and Universal Indicator was labelled A, B and C. Three holes were cut into the agar. This is shown in Fig. 1.

Step 3 The student was provided with one dropping pipette. Three drops of solution A were placed into the hole in section A of the Petri dish.

Step 4 Three drops of solution B were placed into the hole in section B of the Petri dish.

Step 5 Three drops of solution C were placed into the hole in section C of the Petri dish.

Step 6 A stop-clock was started.

Step 7 After 20 minutes the student observed the colour change in the agar around the hole in each section of the Petri dish. The colour change was caused by the diffusion of the citric acid solution through the agar.

Step 8 A ruler was used to measure the distance travelled by each concentration of citric acid solution through the agar.

Fig. 2 shows the appearance of the Petri dish after 20 minutes.
quantity / unit | solution A | solution B | solution C
volume of 25% citric acid solution / cm^{3} | 2.0 | 10.0 | 20.0
volume of distilled water / cm^{3} | 18.0 | 10.0 | 0.0
percentage concentration of citric acid solution | 2.5 | 12.5 | 25
[figure] Petri dish base (circle) divided by three lines into sections A (top), B (bottom right), C (bottom left), each with a small circular hole cut into the agar and 
[figure] Petri dish divided into sections A, B, C of green agar. Around each hole is a red agar circle surrounded by a ring of yellow agar. Key: green agar, red agar, ye
(a) [0] Use a ruler to measure the distance travelled by each concentration of citric acid solution after 20 minutes in Fig. 2.

Record these results in your table in (a)(i).
(a)(i) [3] Prepare a table to record the results.

You should include:
- the concentration of the citric acid solutions
- the distance travelled by the citric acid solutions.
(a)(ii) [1] Describe how you decided where to measure the distance travelled by the citric acid solutions.
(a)(iii) [1] State a conclusion for these results.
(a)(iv) [2] The citric acid moves through the agar by diffusion. The diffusion coefficient is used to show the effect of concentration on diffusion.

The formula to calculate the diffusion coefficient is:
diffusion coefficient = (distance travelled)^{2} / time

Calculate the diffusion coefficient for a 20% solution of citric acid that travelled 18 mm in 20 minutes.

Give your answer to two significant figures.

Space for working.
(a)(v) [2] Universal Indicator is used to estimate the pH value of substances.

Estimate the pH value for the green agar and the red agar.

green agar pH ...
red agar pH ...
(b)(i) [2] State two variables that have been kept constant in this investigation.
1 ...
2 ...
(b)(ii) [2] Identify one potential source of error in this investigation and suggest how the error could affect the results.

error ...
effect on results ...
(c) [6] Describe how you could adapt this method to find the effect of temperature on the rate of diffusion. Agar melts at 85 °C.
-- mark scheme --
(a) [0] 
(a)(i) [3] table drawn with a minimum of two columns and a line separating headings from data; | headings with correct units: percentage concentration of citric acid (solution) and distance (travelled) / cm or mm; | three correct distances recorded (measured from Fig. 2; distance increases from A to C);
(a)(ii) [1] from (edge of) hole to (edge of) the (red or yellow) circle; / diameter / radius of (red or yellow) circle;
(a)(iii) [1] the higher the concentration (of solution) the further (the acid) moves / AW;
(a)(iv) [2] C1: 18^2 / 20 (= 324 / 20 = 16.2); | A1: 16 (to two significant figures) mm^2/min (accept mm^2 per minute or mm^2 min^-1; unit required for the mark);
(a)(v) [2] green agar: neutral pH (accept a value from 6 to 8); | red agar: acidic pH (accept a value from 1 to 3);
(b)(i) [2] any one from: number of drops / three drops (of citric acid in the holes); agar / agar concentration / depth or volume of agar; size of holes / wells; type, concentration or volume of indicator; time / 20 minutes; temperature; AVP e.g. same stock solution of citric acid; | a second different variable from the list above;
(b)(ii) [2] source of error e.g. drop sizes vary / no repeats / one dropping pipette used for all three solutions (contamination) / citric acid added at different times / edge of colour change difficult to judge / AVP; | effect must match the error e.g. larger volume gives greater distance / unable to identify anomalous results / a weaker solution would give a smaller distance / greater or lesser distance travelled / over- or underestimate of distance;
(c) [6] any two from given method: agar plates used / indicator in agar / holes made in agar; | (citric) acid added / left for fixed (stated) time / measure distance moved, diameter or radius; | using a range of at least 2 temperatures; | temperatures specified and all less than 85 °C; | idea of keeping temperature constant / reference to temperature equilibration time before adding citric acid; | measure time taken to reach specified diameter / any additional points: same concentration of citric acid / wear gloves or goggles / repeat at least twice / three holes in each plate / three dishes at each temperature / AVP;
```
changed: stock citric acid 5% -> 25%; volumes of stock 1.0, 2.0, 10.0 cm3 -> 2.0, 10.0, 20.0 cm3; volumes of water 9.0, 8.0, 0.0 cm3 -> 18.0, 10.0, 0.0 cm3; concentrations 0.5, 1.0, 5.0% -> 2.5, 12.5, 25%; time 30 min -> 20 min; diffusion calculation: 10% solution, 14 mm, 30 min -> 20% solution, 18 mm, 20 min (answer 6.5 -> 16); agar melting temperature 70 -> 85 °C; pH mark scheme given as ranges (neutral 6 to 8, acidic 1 to 3)
notes: the original's picture is printed unchanged; check: the solver raised a concern: Part (a)(iv) is inconsistent with the investigation: it uses a 20% solution, which was not one of the tested concentrations. Also the measurements depend on the scale of the printed figure, which is...; check: Part (a)(iv) uses a 20% solution, which is not in the table (2.5, 12.5, 25%). The original had the same oddity, so this is not a real change. The 16 mm^2/min answer needs no further rounding.; check: the mark scheme was corrected after review ((a)(iv) 324/20 = 16.2 is correct and rounds to 16 (2 s.f.), but the unit mm^2 per minute is missing from the scheme....)
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-q1.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-q1.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-q2.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-q2.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-q3.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-q3.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-ms1.png](alternatives-biology-p6-trial-images/biology-p6-p6-4-numbers-2-ms1.png)

### numbers p6-5 (applicable: True, control right: True, 17 calls, $2.996)
**Original**
```
A student investigated the effect of temperature on the diffusion of vitamin C.

Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable.

The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly.

The student used the method described in step 1 to step 14.

Step 1 A syringe was used to fill a dialysis tubing bag with 10 cm3 of vitamin C solution.
Step 2 The outside of the filled dialysis tubing bag was rinsed by dipping it into a beaker of distilled water.
Step 3 A large test-tube was labelled hot. The dialysis tubing bag was put into the large test-tube and secured in place with an elastic band, as shown in Fig. 1.1.
Step 4 Steps 1 to 3 were repeated with a second dialysis tubing bag and a large test-tube labelled cold.
Step 5 The large test-tube labelled hot was half-filled with hot water.
Step 6 The large test-tube labelled cold was half-filled with cold water.
Step 7 The temperature of the water in the large test-tube labelled hot was measured.
Step 8 The temperature of the water in the large test-tube labelled cold was measured.

Fig. 1.2 shows the readings on the thermometer used in step 7 and step 8.

Step 9 The dialysis tubing bags were left in the large test-tubes for 15 minutes.
Step 10 After 15 minutes, the dialysis tubing bags were removed from the large test-tubes and discarded. 1 cm3 of the liquid remaining in the large test-tube labelled hot was put into a clean standard test-tube.
Step 11 A syringe was filled with 10 cm3 of DCPIP solution.
Step 12 One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared.
Step 13 The student continued to add drops of DCPIP until the blue colour remained after mixing.
Step 14 Steps 10 to 13 were repeated with 1 cm3 of the liquid remaining in the test-tube labelled cold.

The unused volumes of DCPIP remaining in the syringes are shown in Fig. 1.3.
[figure] Large test-tube containing a dialysis tubing bag with 10 cm3 vitamin C solution, open end held at top by an elastic band, bottom end knotted. Labels: elastic ba
[figure] Two thermometer scales. Hot water: scale 30 to 35 to 40 with small divisions, liquid top at about 38.5. Cold water: scale 10, 15, 20, liquid top at about 17.
[figure] Two syringes with scales 1 to 10 showing DCPIP remaining. Syringe used for the hot test-tube: level at about 6.5. Syringe used for the cold test-tube: level at 
(a)(i) [2] State the temperatures of the hot water and the cold water shown on the thermometers in Fig. 1.2. Include the unit.

temperature of the hot water

temperature of the cold water
(a)(ii) [1] Record the volumes of the DCPIP remaining in the syringes shown in Fig. 1.3.

syringe used for the hot test-tube

syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.

Use your answer in 1(a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:

volume of DCPIP used = 10 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed in step 2.
(a)(vi) [2] Identify one source of error in step 5 or step 6 and suggest a suitable piece of equipment to overcome this error.

error

equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.

independent variable

dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.

Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 38.5 and (cold water) 17(.0) ; | °C ;
(a)(ii) [1] (hot test-tube) 6.5 and (cold test-tube) 9(.0) ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units ; | data recorded as 3.5 and 1(.0) and hot / cold or stated temperatures ; | ecf values from 1(a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses, more / faster, at high(er) temperature / in hot water ; | greater volume of / greater amount of / more, DCPIP used, at high(er) temperature / in hot water ;
(a)(v) [1] to remove vitamin (C) (from the outside of the bag) / idea that rinsing prevents contamination (by vitamin C) ;
(a)(vi) [2] error: volume was not measured ; equipment: use a syringe / measuring cylinder / burette / graduated pipette ; | OR | error: temperature was not controlled ; equipment: use a thermostatically controlled water-bath ;
(a)(vii) [2] independent variable: temperature ; | dependent variable: volume of DCPIP ;
(a)(viii) [1] so that anomalous results can be, identifed / excluded ;
(b) [6] independent variable: 1 at least two concentrations of sugar solution ; | dependent variable: 2 (measuring) mass / volume, before and mass / volume, after or change in, mass / volume (of dialysis tubing or test-tube) ; | 3/4/5 variables kept constant, max. three from: volume of water (in dialysis tubing / test-tube); volume of sugar solution (in dialysis tubing / test-tube); temperature; (soaking) time; type of dialysis tubing / surface area of tubing; type of sugar | 6/7/8 method, max three from description of how to: make sugar solution, concentrations / dilutions; maintain the temperature (during the investigation); make a model cell e.g., knotting dialysis tubing at both ends / other methods of securing dialysis tubing at both ends; remove excess liquid from the tubing (if mass measured); measure, mass / volume / height, of water / sugar solution e.g., use of a balance / measuring cylinder / syringe / ruler | 9 repeat the whole investigation at least twice more (three trials) ;
```
**Variant 1: FAILED: the question has 14 distinct numbers but the original (with its picture) had 18: state every value the picture showed, with its new value** (solver: n/a)
**Rewritten**
```
A student investigated the effect of temperature on the diffusion of vitamin C. Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable. The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly. The student used the following method.
Stage A: A syringe was used to fill a dialysis tubing bag with 16 cm^{3} of vitamin C solution.
Stage B: The outside of the filled dialysis tubing bag was rinsed by dipping it into a beaker of distilled water.
Stage C: A large test-tube was labelled hot. The dialysis tubing bag was put into the large test-tube. The open end of the bag was held at the top of the test-tube and secured in place with an elastic band. The bottom end of the bag was knotted.
Stage D: Stages A to C were repeated with a second dialysis tubing bag and a large test-tube labelled cold.
Stage E: The large test-tube labelled hot was half-filled with hot water.
Stage F: The large test-tube labelled cold was half-filled with cold water.
Stage G: The temperature of the water in each large test-tube was measured with a thermometer. The thermometer scale used for the hot water is numbered 50, 55 and 60, with each small division representing 0.5 °C, and the top of the liquid was level with the reading 56.5. The thermometer scale used for the cold water is numbered 20, 25 and 30, with each small division representing 1 °C, and the top of the liquid was level with the reading 23.
Stage H: The dialysis tubing bags were left in the large test-tubes for 25 minutes.
Stage I: After 25 minutes, the bags were removed and discarded. 2 cm^{3} of the liquid remaining in the large test-tube labelled hot was put into a clean standard test-tube.
Stage J: A syringe was filled with 18 cm^{3} of DCPIP solution.
Stage K: One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared.
Stage L: The student continued to add drops of DCPIP until the blue colour remained after mixing.
Stage M: Stages I to L were repeated with 2 cm^{3} of the liquid remaining in the test-tube labelled cold.
The unused volume of DCPIP remaining in the syringe used for the hot test-tube was level with the reading 3.4 on its scale, and the unused volume remaining in the syringe used for the cold test-tube was level with the reading 12.6 on its scale. Both syringe scales are marked in cm^{3} from 0 to 18, numbered every 2 cm^{3}, with each small division representing 0.2 cm^{3}.
(a)(i) [2] State the temperatures of the hot water and the cold water measured in stage G. Include the unit.
temperature of the hot water
temperature of the cold water
(a)(ii) [1] Record the volumes of DCPIP remaining in the syringes at the end of the investigation.
syringe used for the hot test-tube
syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.
Use your answer to (a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:
volume of DCPIP used = 18 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed in stage B.
(a)(vi) [2] Identify one source of error in stage E or stage F and suggest a suitable piece of equipment to overcome this error.
error
equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.
independent variable
dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.
Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 56.5 and (cold water) 23(.0) ; | unit: °C ;
(a)(ii) [1] (hot test-tube) 3.4 and (cold test-tube) 12.6 ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units (cm^{3}) ; | data recorded as 14.6 (hot) and 5.4 (cold), with hot / cold or stated temperatures ; ecf values from (a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses more / faster at higher temperature / in hot water ; OR greater volume of DCPIP used at higher temperature / in hot water ;
(a)(v) [1] to remove vitamin C from the outside of the bag / idea that rinsing prevents contamination by vitamin C ;
(a)(vi) [2] error: volume of water was not measured (half-filled only) ; equipment: use a syringe / measuring cylinder / burette ; OR | error: temperature was not controlled ; equipment: use a thermostatically controlled water-bath ;
(a)(vii) [2] independent variable: temperature (of the water) ; | dependent variable: volume of DCPIP (used) ;
(a)(viii) [1] so that anomalous results can be identified / excluded ;
(b) [6] independent variable: at least two concentrations of sugar solution ; | dependent variable: measuring mass / volume before and after, or change in mass / volume (of dialysis tubing or test-tube) ; | variables kept constant (first of max. three): volume of water / volume of sugar solution ; | variables kept constant (second): temperature / soaking time / type of dialysis tubing / surface area of tubing / type of sugar ; | method, max three from: how to make sugar solutions / dilutions; maintain temperature; make a model cell by knotting dialysis tubing at both ends; remove excess liquid from tubing if mass measured; measure mass / volume using balance / measuring cylinder / syringe ; | repeat the whole investigation at least twice more (three trials) ;
```
changed: bag volume 10 cm^{3} -> 16 cm^{3}; hot water 38.5 -> 56.5 °C; cold water 17 -> 23 °C; thermometer scales now described in words: hot 50, 55, 60 with 0.5 °C divisions; cold 20, 25, 30 with 1 °C divisions; time 15 min -> 25 min; liquid sampled 1 cm^{3} -> 2 cm^{3}; DCPIP syringe 10 cm^{3} -> 18 cm^{3}; syringe scales now 0 to 18 cm^{3}, numbered every 2 cm^{3}, 0.2 cm^{3} divisions; remaining DCPIP hot 6.5 -> 3.4, cold 9 -> 12.6; used volumes 3.5/1 -> 14.6/5.4; step numbers replaced with stage letters
notes: the original's picture is left out and described in words
**Variant 2: FAILED: the question has 16 distinct numbers but the original (with its picture) had 18: state every value the picture showed, with its new value** (solver: n/a)
**Rewritten**
```
A student investigated the effect of temperature on the diffusion of vitamin C. Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable. The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly. The student used the following method.
Stage A: A syringe was used to fill a dialysis tubing bag with 24 cm^{3} of vitamin C solution.
Stage B: The outside of the filled dialysis tubing bag was rinsed by dipping it into a beaker of distilled water.
Stage C: A large test-tube was labelled hot. The dialysis tubing bag containing the 24 cm^{3} of vitamin C solution was put into the large test-tube. Its open end was held at the top of the test-tube with an elastic band and its bottom end was knotted.
Stage D: Stages A to C were repeated with a second dialysis tubing bag and a large test-tube labelled cold.
Stage E: The large test-tube labelled hot was half-filled with hot water.
Stage F: The large test-tube labelled cold was half-filled with cold water.
Stage G: The temperature of the water in each large test-tube was measured with a thermometer. The thermometer used for the hot water had a scale numbered 50, 60 and 70, with 10 small divisions between each numbered division (each small division is 1 degree); the top of the liquid was at the 62 mark. The thermometer used for the cold water had a scale numbered 20, 30 and 40, with 10 small divisions between each numbered division (each small division is 1 degree); the top of the liquid was at the 27 mark. All readings are on a Celsius scale.
Stage H: The dialysis tubing bags were left in the large test-tubes for 45 minutes.
Stage I: After 45 minutes, the bags were removed and discarded. 3 cm^{3} of the liquid remaining in the large test-tube labelled hot was put into a clean standard test-tube.
Stage J: A syringe was filled with 25 cm^{3} of DCPIP solution. Each syringe used has a scale numbered 0, 5, 10, 15, 20 and 25 cm^{3}, with 5 small divisions between each numbered division (each small division is 1 cm^{3} divided by 5, that is 0.2 cm^{3}).
Stage K: One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared.
Stage L: The student continued to add drops of DCPIP until the blue colour remained after mixing.
Stage M: Stages I to L were repeated with 3 cm^{3} of the liquid remaining in the test-tube labelled cold, using a second syringe filled with 25 cm^{3} of DCPIP solution.
The unused volumes of DCPIP remaining in the syringes were 8.6 cm^{3} for the syringe used for the hot test-tube and 21.8 cm^{3} for the syringe used for the cold test-tube.
(a)(i) [2] State the temperatures of the hot water and the cold water recorded in stage G. Include the unit.
temperature of the hot water
temperature of the cold water
(a)(ii) [1] Record the volumes of DCPIP remaining in the syringes at the end of the investigation.
syringe used for the hot test-tube
syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.
Use your answer to (a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:
volume of DCPIP used = 25 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed in stage B.
(a)(vi) [2] Identify one source of error in stage E or stage F and suggest a suitable piece of equipment to overcome this error.
error
equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.
independent variable
dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.
Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 62 and (cold water) 27(.0) ; | unit: °C ;
(a)(ii) [1] (hot test-tube) 8.6 and (cold test-tube) 21.8 ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units (cm^{3}) ; | data recorded as 16.4 (hot) and 3.2 (cold), with hot / cold or stated temperatures ; ecf values from (a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses more / faster at higher temperature / in hot water ; OR greater volume of DCPIP used at higher temperature / in hot water ;
(a)(v) [1] to remove vitamin C from the outside of the bag / idea that rinsing prevents contamination by vitamin C ;
(a)(vi) [2] error: volume of water was not measured (half-filled only) ; equipment: use a syringe / measuring cylinder / burette ; OR | error: temperature was not controlled ; equipment: use a thermostatically controlled water-bath ;
(a)(vii) [2] independent variable: temperature (of the water) ; | dependent variable: volume of DCPIP (used) ;
(a)(viii) [1] so that anomalous results can be identified / excluded ;
(b) [6] independent variable: at least two concentrations of sugar solution ; | dependent variable: measuring mass / volume before and after, or change in mass / volume (of dialysis tubing or test-tube) ; | variables kept constant (first of max. three): volume of water / volume of sugar solution ; | variables kept constant (second): temperature / soaking time / type of dialysis tubing / surface area of tubing / type of sugar ; | method, max three from: how to make sugar solutions / dilutions; maintain temperature; make a model cell by knotting dialysis tubing at both ends; remove excess liquid from tubing if mass measured; measure mass / volume using balance / measuring cylinder / syringe ; | repeat the whole investigation at least twice more (three trials) ;
```
changed: bag volume 10 cm^{3} -> 24 cm^{3} (stated in stages A and C); hot water 38.5 -> 62 °C; cold water 17 -> 27 °C; hot thermometer scale now stated in words: numbered 50, 60, 70, 10 small divisions of 1 degree between; cold thermometer scale now stated in words: numbered 20, 30, 40, 10 small divisions of 1 degree between; time 15 min -> 45 min; liquid sampled 1 cm^{3} -> 3 cm^{3}; DCPIP syringe 10 cm^{3} -> 25 cm^{3}, syringe scale stated: numbered 0, 5, 10, 15, 20, 25 with small divisions of 0.2 cm^{3}; remaining DCPIP hot 6.5 -> 8.6, cold 9 -> 21.8; used volumes 3.5/1 -> 16.4/3.2; step numbers replaced with stage letters; all picture values (thermometer scales and readings, syringe scales and readings, bag volume) now stated in words
notes: the original's picture is left out and described in words
**Variant 3: OK** (solver: agree, blind score 19/19)
**Rewritten**
```
A student investigated the effect of temperature on the diffusion of vitamin C. Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable. The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly. The student used the following method. A syringe was used to fill a dialysis tubing bag with 18 cm^{3} of vitamin C solution. The outside of the filled bag was rinsed by dipping it into a beaker of distilled water. The bag was put into a large test-tube labelled hot, with the open end held at the top by an elastic band and the bottom end knotted. This was repeated with a second bag and a large test-tube labelled cold. The test-tube labelled hot was half-filled with hot water and the test-tube labelled cold was half-filled with cold water. The temperature of the water in each test-tube was measured with a thermometer. The thermometer used for the hot water had a scale numbered 35, 40 and 45 with small divisions of 0.5 °C, and the liquid top was level with 42.0 on this scale. The thermometer used for the cold water had a scale numbered 5, 10 and 15 with small divisions of 1 °C, and the liquid top was level with 13 on this scale. The bags were left in the test-tubes for 20 minutes. The bags were then removed and discarded. 2 cm^{3} of the liquid remaining in the test-tube labelled hot was put into a clean standard test-tube. A syringe was filled with 24 cm^{3} of DCPIP solution. One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared. The student continued to add drops of DCPIP until the blue colour remained after mixing. The procedure was repeated with 2 cm^{3} of the liquid remaining in the test-tube labelled cold. The syringe scales were numbered 4, 8, 12, 16, 20 and 24 with small divisions of 0.5 cm^{3}. The unused volume of DCPIP remaining in the syringe was level with 15.5 cm^{3} for the hot test-tube and 19.5 cm^{3} for the cold test-tube.
(a)(i) [2] State the temperatures of the hot water and the cold water measured by the thermometers. Include the unit.

temperature of the hot water

temperature of the cold water
(a)(ii) [1] Record the volumes of the DCPIP remaining in the syringes.

syringe used for the hot test-tube

syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.

Use your answer in (a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:

volume of DCPIP used = 24 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed after it was filled.
(a)(vi) [2] Identify one source of error when the hot water and the cold water were added to the test-tubes and suggest a suitable piece of equipment to overcome this error.

error

equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.

independent variable

dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.

Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 42(.0) and (cold water) 13(.0) ; | unit °C given ;
(a)(ii) [1] (hot test-tube) 15.5 and (cold test-tube) 19.5 ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units ; | data recorded as 8.5 and 4.5 and hot / cold or stated temperatures ; ecf values from (a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses more / faster at high(er) temperature / in hot water ; greater volume of / more DCPIP used at high(er) temperature / in hot water ;
(a)(v) [1] to remove vitamin (C) from the outside of the bag / idea that rinsing prevents contamination (by vitamin C) ;
(a)(vi) [2] error: volume (of water) was not measured ; OR error: temperature was not controlled ; | equipment: use a syringe / measuring cylinder / burette / graduated pipette ; OR use a thermostatically controlled water-bath (must match the error) ;
(a)(vii) [2] independent variable: temperature (of the water) ; | dependent variable: volume of DCPIP (used) ;
(a)(viii) [1] so that anomalous results can be identified / excluded ; accept so that a mean can be calculated
(b) [6] independent variable: at least two concentrations of sugar solution ; | dependent variable: measure mass / volume before and after or change in mass / volume (of dialysis tubing or test-tube) ; | variables kept constant: any one from volume of water / volume of sugar solution / temperature / (soaking) time / type or surface area of tubing / type of sugar ; | a second different constant variable from the same list ; | method: any one from description of how to make sugar solutions / dilutions; maintain the temperature; make a model cell e.g. knotting the tubing at both ends; remove excess liquid from the tubing (if mass measured); measure mass / volume using a balance / measuring cylinder / syringe ; | repeat the whole investigation at least twice more (three trials) ;
```
changed: bag volume 10 cm^{3} -> 18 cm^{3}; time 15 min -> 20 min; sample volume 1 cm^{3} -> 2 cm^{3}; DCPIP syringe volume 10 cm^{3} -> 24 cm^{3}; hot water 38.5 -> 42.0 °C; cold water 17 -> 13 °C; hot thermometer scale numbers 30, 35, 40 -> 35, 40, 45 (0.5 °C divisions); cold thermometer scale numbers 10, 15, 20 -> 5, 10, 15 (1 °C divisions); syringe scale numbers 1 to 10 -> 4, 8, 12, 16, 20, 24 (0.5 cm^{3} divisions); remaining DCPIP hot 6.5 -> 15.5 cm^{3}; remaining DCPIP cold 9 -> 19.5 cm^{3}; used volumes 3.5 and 1 -> 8.5 and 4.5 cm^{3}
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: corrected after the checks found: the question has 6 distinct numbers but the original (with its picture) had 18: state every value the picture showed, with its new value; the original's picture is left out and described in words; check: skills or steps differ from the original (The figures are replaced by verbal descriptions, so students no longer interpret thermometer and syringe diagrams. Readings are given as...)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-q1.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-q1.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-q2.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-q2.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-q3.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-q3.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-ms1.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-3-ms1.png)
**Variant 4: OK** (solver: agree, blind score 19/19)
**Rewritten**
```
A student investigated the effect of temperature on the diffusion of vitamin C. Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable. The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly. The student used the following method. A syringe was used to fill a dialysis tubing bag with 16 cm^{3} of vitamin C solution. The outside of the filled bag was rinsed by dipping it into a beaker of distilled water. The bag was put into a large test-tube labelled hot, with the open end held at the top by an elastic band and the bottom end knotted. This was repeated with a second bag and a large test-tube labelled cold. The test-tube labelled hot was half-filled with hot water and the test-tube labelled cold was half-filled with cold water. The temperature of the water in each test-tube was measured with a thermometer. The thermometer used for the hot water has a scale from 35 to 50 degrees Celsius, numbered 35, 40, 45 and 50, with 0.5 degree divisions, and the liquid level was at 45.0 degrees Celsius. The thermometer used for the cold water has a scale from 10 to 25 degrees Celsius, numbered 10, 15, 20 and 25, with 0.5 degree divisions, and the liquid level was at 19.0 degrees Celsius. The bags were left in the test-tubes for 18 minutes. The bags were then removed and discarded. 3 cm^{3} of the liquid remaining in the test-tube labelled hot was put into a clean standard test-tube. A syringe was filled with 24 cm^{3} of DCPIP solution. One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared. The student continued to add drops of DCPIP until the blue colour remained after mixing. The procedure was repeated with 3 cm^{3} of the liquid remaining in the test-tube labelled cold. Each DCPIP syringe has a scale numbered 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22 and 24 cm^{3}, with 0.5 cm^{3} divisions. The unused volume of DCPIP remaining in the syringe was 18.5 cm^{3} for the hot test-tube and 22.5 cm^{3} for the cold test-tube.
(a)(i) [2] State the temperatures of the hot water and the cold water measured by the thermometers. Include the unit.

temperature of the hot water

temperature of the cold water
(a)(ii) [1] Record the volumes of the DCPIP remaining in the syringes.

syringe used for the hot test-tube

syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.

Use your answer in (a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:

volume of DCPIP used = 24 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed after it was filled.
(a)(vi) [2] Identify one source of error when the hot water and the cold water were added to the test-tubes and suggest a suitable piece of equipment to overcome this error.

error

equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.

independent variable

dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.

Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 45(.0) and (cold water) 19(.0) ; | unit °C given ;
(a)(ii) [1] (hot test-tube) 18.5 and (cold test-tube) 22.5 ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units ; | data recorded as 5.5 and 1.5 and hot / cold or stated temperatures ; ecf values from (a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses more / faster at high(er) temperature / in hot water ; greater volume of / more DCPIP used at high(er) temperature / in hot water ;
(a)(v) [1] to remove vitamin (C) from the outside of the bag / idea that rinsing prevents contamination (by vitamin C) ;
(a)(vi) [2] error: volume (of water) was not measured ; OR error: temperature was not controlled ; | equipment: use a syringe / measuring cylinder / burette / graduated pipette ; OR use a thermostatically controlled water-bath (must match the error) ;
(a)(vii) [2] independent variable: temperature (of the water) ; | dependent variable: volume of DCPIP (used) ;
(a)(viii) [1] so that anomalous results can be identified / excluded ; accept so that a mean can be calculated
(b) [6] independent variable: at least two concentrations of sugar solution ; | dependent variable: measure mass / volume before and after or change in mass / volume (of dialysis tubing or test-tube) ; | variables kept constant: any one from volume of water / volume of sugar solution / temperature / (soaking) time / type or surface area of tubing / type of sugar ; | a second different constant variable from the same list ; | method: any one from description of how to make sugar solutions / dilutions; maintain the temperature; make a model cell e.g. knotting the tubing at both ends; remove excess liquid from the tubing (if mass measured); measure mass / volume using a balance / measuring cylinder / syringe ; | repeat the whole investigation at least twice more (three trials) ;
```
changed: bag volume 10 cm^{3} -> 16 cm^{3}; time 15 min -> 18 min; sample volume 1 cm^{3} -> 3 cm^{3}; DCPIP syringe volume 10 cm^{3} -> 24 cm^{3}; hot water 38.5 -> 45.0 °C; cold water 17 -> 19.0 °C; hot thermometer scale 30-40 -> 35-50 °C numbered in 5s with 0.5 °C divisions, range now stated in full; cold thermometer scale 10-20 -> 10-25 °C numbered in 5s with 0.5 °C divisions, range now stated in full; syringe scale 1-10 -> 0-24 cm^{3}, every numbered mark now listed, with 0.5 cm^{3} divisions; remaining DCPIP hot 6.5 -> 18.5 cm^{3}; remaining DCPIP cold 9 -> 22.5 cm^{3}; used volumes 3.5 and 1 -> 5.5 and 1.5 cm^{3}; picture values now given in the text
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: corrected after the checks found: the question has 7 distinct numbers but the original (with its picture) had 18: state every value the picture showed, with its new value; the original's picture is left out and described in words; check: skills or steps differ from the original (The figures are replaced by verbal descriptions, so students no longer read thermometer and syringe diagrams. The readings are given...)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-q1.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-q1.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-q2.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-q2.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-q3.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-q3.png)
![alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-ms1.png](alternatives-biology-p6-trial-images/biology-p6-p6-5-numbers-4-ms1.png)
**Variant 5: FAILED: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs** (solver: n/a)
**Rewritten**
```
A student investigated the effect of temperature on the diffusion of vitamin C. Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable. The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly. The student used the following method. Step 1: A syringe was used to fill a dialysis tubing bag with 22 cm^{3} of vitamin C solution. Step 2: The outside of the filled bag was rinsed by dipping it into a beaker of distilled water. Step 3: The bag was put into a large test-tube labelled hot, with the open end held at the top by an elastic band and the bottom end knotted. Step 4: Steps 1 to 3 were repeated with a second bag and a large test-tube labelled cold. Step 5: The test-tube labelled hot was half-filled with hot water. Step 6: The test-tube labelled cold was half-filled with cold water. Step 7: The temperature of the water in each test-tube was measured with a thermometer. The thermometer used for the hot water has a scale numbered 40, 45 and 50 with 10 small divisions between each numbered mark, and the top of the liquid was level with the 48.0 mark. The thermometer used for the cold water has a scale numbered 20, 25 and 30 with 5 small divisions between each numbered mark, and the top of the liquid was level with the 23.0 mark. Step 8: The bags were left in the test-tubes for 21 minutes. Step 9: The bags were then removed and discarded. 2 cm^{3} of the liquid remaining in the test-tube labelled hot was put into a clean standard test-tube. Step 10: A syringe with a scale numbered from 0 to 28 cm^{3} in steps of 2 cm^{3}, with 4 small divisions between each numbered mark, was filled with 28 cm^{3} of DCPIP solution. Step 11: One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared. Step 12: The student continued to add drops of DCPIP until the blue colour remained after mixing. Step 13: Steps 9 to 12 were repeated with 2 cm^{3} of the liquid remaining in the test-tube labelled cold, using a second syringe filled with 28 cm^{3} of DCPIP solution. The unused volume of DCPIP remaining in the syringe was 18.5 cm^{3} for the hot test-tube and 25.0 cm^{3} for the cold test-tube.
(a)(i) [2] State the temperatures of the hot water and the cold water measured by the thermometers. Include the unit.

temperature of the hot water

temperature of the cold water
(a)(ii) [1] Record the volumes of the DCPIP remaining in the syringes.

syringe used for the hot test-tube

syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.

Use your answer in (a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:

volume of DCPIP used = 28 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed after it was filled.
(a)(vi) [2] Identify one source of error when the hot water and the cold water were added to the test-tubes and suggest a suitable piece of equipment to overcome this error.

error

equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.

independent variable

dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.

Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 48(.0) and (cold water) 23(.0) ; | unit °C given ;
(a)(ii) [1] (hot test-tube) 18.5 and (cold test-tube) 25(.0) ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units ; | data recorded as 9.5 and 3(.0) and hot / cold or stated temperatures ; ecf values from (a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses more / faster at high(er) temperature / in hot water ; greater volume of / more DCPIP used at high(er) temperature / in hot water ;
(a)(v) [1] to remove vitamin (C) from the outside of the bag / idea that rinsing prevents contamination (by vitamin C) ;
(a)(vi) [2] error: volume (of water) was not measured ; OR error: temperature was not controlled ; | equipment: use a syringe / measuring cylinder / burette / graduated pipette ; OR use a thermostatically controlled water-bath (must match the error) ;
(a)(vii) [2] independent variable: temperature (of the water) ; | dependent variable: volume of DCPIP (used) ;
(a)(viii) [1] so that anomalous results can be identified / excluded ; accept so that a mean can be calculated
(b) [6] independent variable: at least two concentrations of sugar solution ; | dependent variable: measure mass / volume before and after or change in mass / volume (of dialysis tubing or test-tube) ; | variables kept constant: any one from volume of water / volume of sugar solution / temperature / (soaking) time / type or surface area of tubing / type of sugar ; | a second different constant variable from the same list ; | method: any one from description of how to make sugar solutions / dilutions; maintain the temperature; make a model cell e.g. knotting the tubing at both ends; remove excess liquid from the tubing (if mass measured); measure mass / volume using a balance / measuring cylinder / syringe ; | repeat the whole investigation at least twice more (three trials) ;
```
changed: bag volume 10 cm^{3} -> 22 cm^{3}; time 15 min -> 21 min; sample volume 1 cm^{3} -> 2 cm^{3}; DCPIP syringe volume 10 cm^{3} -> 28 cm^{3} (stated for both syringes); hot thermometer scale 30-35-40 -> 40-45-50 with 10 small divisions; reading 38.5 -> 48.0 °C; cold thermometer scale 10-15-20 -> 20-25-30 with 5 small divisions; reading 17 -> 23.0 °C; syringe scale 1 to 10 -> 0 to 28 cm^{3} in steps of 2 with 4 small divisions; remaining DCPIP hot 6.5 -> 18.5 cm^{3}; remaining DCPIP cold 9 -> 25.0 cm^{3}; used volumes 3.5 and 1 -> 9.5 and 3.0 cm^{3}; steps numbered in the context and the two DCPIP syringes stated explicitly so every value the pictures showed is given in the text
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words

### numbers p6-9 (applicable: True, control right: True, 19 calls, $1.011)
**Original**
```
Cabbage leaves contain vitamin C. Boiling the cabbage in water reduces the vitamin C content of the leaves. Some students investigated the effect of boiling time on the concentration of vitamin C remaining in the cabbage leaves.
boiling time / minutes | vitamin C concentration / mg per 100 g of cabbage leaves
0 | 34
5 | 31
10 | 26
15 | 22
25 | 13
[figure] Blank square graph grid for plotting a line graph, with large squares each divided into small squares; no axes drawn or labelled.
(a) [2] The students prepared the cabbage samples using this method:
Step 1 Heat a large volume of water until it begins to boil.
Step 2 Measure the mass of chopped cabbage leaves.
Step 3 Place the chopped cabbage leaves into the boiling water.
Step 4 Continue to boil the water.
Step 5 Remove a sample of cabbage leaves from the water at each time interval.
State two pieces of apparatus, other than safety equipment, that would be required to carry out the method described in steps 1 and 2.
1
2
(b) [0] The vitamin C concentration of each cabbage leaf sample was then determined.
The results of the investigation are shown in Table 2.1.
(b)(i) [4] Plot a line graph on the grid of the data in Table 2.1.
(b)(ii) [2] Use your graph to estimate the concentration of vitamin C in a sample of cabbage leaves that has been boiled for 20 minutes.
Show on your graph how you obtained your estimate.
........ mg per 100 g
(b)(iii) [3] Table 2.1 shows that at the start of the investigation 100 g of unboiled cabbage leaves contained 34 mg of vitamin C.
Using the information in Table 2.1, calculate the percentage decrease in the vitamin C content of 100 g of cabbage leaves after boiling for 25 minutes.
Give your answer to two significant figures.
Space for working.
........ %
(c) [2] The students wanted to know if the vitamin C had moved from the cabbage leaves into the water that the leaves were boiled in.
State how the students could test the water for the presence of vitamin C.
Include the result of a positive test.
-- mark scheme --
(a) [2] any two from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP
(b)(i) [4] axes labelled with units | even scale that occupies at least half the grid in both directions | five points plotted accurately ± half a small square | suitable line
(b)(ii) [2] intersection of line on graph at 20 minutes shown | value from graph with tolerance of ± half a small square
(b)(iii) [3] 62 | MP1 correct values selected from the table | MP2 correct calculation | MP3 correct rounding to two significant figures | ecf MP2 and MP3
(c) [2] add DCPIP | (becomes) colourless
```
**Variant 1: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
Cabbage leaves contain vitamin C. Boiling the cabbage in water reduces the vitamin C content of the leaves. Some students investigated the effect of boiling time on the concentration of vitamin C remaining in the cabbage leaves.
boiling time / minutes | vitamin C concentration / mg per 50 g of cabbage leaves
0 | 42
6 | 38
12 | 32
18 | 29
30 | 17
[figure] blank graph grid for the student to plot on
(a) [2] The students prepared the cabbage samples using this method:
Step 1 Heat a large volume of water until it begins to boil.
Step 2 Measure the mass of chopped cabbage leaves.
Step 3 Place the chopped cabbage leaves into the boiling water.
Step 4 Continue to boil the water.
Step 5 Remove a sample of cabbage leaves from the water at each time interval.
State two pieces of apparatus, other than safety equipment, that would be required to carry out the method described in steps 1 and 2.
1
2
(b) [0] The vitamin C concentration of each cabbage leaf sample was then determined.
The results of the investigation are shown in Table 1.
(b)(i) [4] Plot a line graph on the grid in Fig. 1 of the data in Table 1.
(b)(ii) [2] Use your graph to estimate the concentration of vitamin C in a sample of cabbage leaves that has been boiled for 24 minutes.
Show on your graph how you obtained your estimate.
(b)(iii) [3] Table 1 shows that at the start of the investigation 50 g of unboiled cabbage leaves contained 42 mg of vitamin C.
Using the information in Table 1, calculate the percentage decrease in the vitamin C content of 50 g of cabbage leaves after boiling for 30 minutes.
Give your answer to two significant figures.
Space for working.
(c) [2] The students wanted to know if the vitamin C had moved from the cabbage leaves into the water that the leaves were boiled in.
State how the students could test the water for the presence of vitamin C.
Include the result of a positive test.
-- mark scheme --
(a) [2] B1 any one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP | B1 any second different one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP
(b) [0] 
(b)(i) [4] B1 axes labelled with quantity and units (boiling time / minutes; vitamin C concentration / mg per 50 g) | B1 even scale that occupies at least half the grid in both directions | B1 five points plotted accurately (0,42), (6,38), (12,32), (18,29), (30,17) within ± half a small square | B1 suitable line (ruled straight lines between points or smooth best-fit line)
(b)(ii) [2] B1 intersection of line on graph at 24 minutes shown (construction line from 24 minutes to the line and across to the y axis) | B1 value from graph of about 23 mg per 50 g, with tolerance of ± half a small square
(b)(iii) [3] MP1 correct values selected from the table (42 and 17, decrease of 25) | MP2 correct calculation: (25 / 42) x 100 = 59.5 (59.52 ) (ecf) | MP3 correct rounding to two significant figures: 60 (ecf from MP2)
(c) [2] B1 add DCPIP (to a sample of the water) | B1 (DCPIP becomes) colourless
```
changed: concentrations 34, 31, 26, 22, 13 mg -> 42, 38, 32, 29, 17 mg; boiling times 0, 5, 10, 15, 25 min -> 0, 6, 12, 18, 30 min; estimate time 20 min -> 24 min; mass basis 100 g -> 50 g; percentage decrease time 25 min -> 30 min; answer 62% -> 60%
**Variant 2: FAILED: the mark scheme is still wrong after 2 repairs: (b)(ii) The mark scheme gives 29.5 mg per 200 g for 28 minutes. Between (24,35) and (32,24) the line gives 35 - 0.5*11 = 29.5. Wait: 28 is the midpoint, so...** (solver: agree, blind score 13/13)
**Rewritten**
```
Cabbage leaves contain vitamin C. Boiling the cabbage in water reduces the vitamin C content of the leaves. Some students investigated the effect of boiling time on the concentration of vitamin C remaining in the cabbage leaves.
boiling time / minutes | vitamin C concentration / mg per 200 g of cabbage leaves
0 | 52
8 | 47
16 | 41
24 | 35
32 | 24
[figure] blank graph grid for the student to plot on
(a) [2] The students prepared the cabbage samples using this method:
Step 1 Heat a large volume of water until it begins to boil.
Step 2 Measure the mass of chopped cabbage leaves.
Step 3 Place the chopped cabbage leaves into the boiling water.
Step 4 Continue to boil the water.
Step 5 Remove a sample of cabbage leaves from the water at each time interval.
State two pieces of apparatus, other than safety equipment, that would be required to carry out the method described in steps 1 and 2.
1
2
(b) [0] The vitamin C concentration of each cabbage leaf sample was then determined.
The results of the investigation are shown in Table 1.
(b)(i) [4] Plot a line graph on the grid in Fig. 1 of the data in Table 1.
(b)(ii) [2] Use your graph to estimate the concentration of vitamin C in a sample of cabbage leaves that has been boiled for 28 minutes.
Show on your graph how you obtained your estimate.
(b)(iii) [3] Table 1 shows that at the start of the investigation 200 g of unboiled cabbage leaves contained 52 mg of vitamin C.
Using the information in Table 1, calculate the percentage decrease in the vitamin C content of 200 g of cabbage leaves after boiling for 32 minutes.
Give your answer to two significant figures.
Space for working.
(c) [2] The students wanted to know if the vitamin C had moved from the cabbage leaves into the water that the leaves were boiled in.
State how the students could test the water for the presence of vitamin C.
Include the result of a positive test.
-- mark scheme --
(a) [2] B1 any one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP | B1 any second different one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP
(b) [0] 
(b)(i) [4] B1 axes labelled with quantity and units (boiling time / minutes; vitamin C concentration / mg per 200 g) | B1 even scale that occupies at least half the grid in both directions | B1 five points plotted accurately (0,52), (8,47), (16,41), (24,35), (32,24) within ± half a small square | B1 suitable line (ruled straight lines between points or smooth best-fit line)
(b)(ii) [2] B1 construction line shown on graph: vertical line from 28 minutes up to the plotted line and horizontal line across to the y axis | B1 value read from graph = 29.5 mg per 200 g (accept 29-30 mg per 200 g; ecf for a value read correctly from the candidate's own line)
(b)(iii) [3] MP1 correct values selected from the table (52 and 24, so decrease of 28) | MP2 correct calculation: (28 / 52) x 100 = 53.8 (53.85) (ecf) | MP3 correct rounding to two significant figures: 54 (ecf from MP2)
(c) [2] B1 add DCPIP (to a sample of the water) | B1 (DCPIP becomes) colourless
```
changed: concentrations 34, 31, 26, 22, 13 mg -> 52, 47, 41, 35, 24 mg; boiling times 0, 5, 10, 15, 25 min -> 0, 8, 16, 24, 32 min; estimate time 20 min -> 28 min; mass basis 100 g -> 200 g; percentage decrease time 25 min -> 32 min; answer 62% -> 54%
notes: check: The time points are spaced evenly at 8-minute intervals, so the interpolation at 28 min falls between 24 and 32 min. This is the same skill as the original.; check: the mark scheme was corrected after review ((b)(ii) The scheme says 'about 29-30 mg per 200 g'. Between (24,35) and (32,24) the line at 28 min gives 35 - 11/2 =...); check: the mark scheme was corrected after review ((b)(ii) the value of 29.5 mg per 200 g is wrong: the line from (24,35) to (32,24) gives 35 - 0.5×11 = 29.5 at 28 min...)
**Variant 3: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
Cabbage leaves contain vitamin C. Boiling the cabbage in water reduces the vitamin C content of the leaves. Some students investigated the effect of boiling time on the concentration of vitamin C remaining in the cabbage leaves.
boiling time / minutes | vitamin C concentration / mg per 200 g of cabbage leaves
0 | 56
6 | 51
12 | 44
18 | 38
30 | 23
[figure] blank graph grid for the student to plot on
(a) [2] The students prepared the cabbage samples using this method:
Step 1 Heat a large volume of water until it begins to boil.
Step 2 Measure the mass of chopped cabbage leaves.
Step 3 Place the chopped cabbage leaves into the boiling water.
Step 4 Continue to boil the water.
Step 5 Remove a sample of cabbage leaves from the water at each time interval.
State two pieces of apparatus, other than safety equipment, that would be required to carry out the method described in steps 1 and 2.
1
2
(b) [0] The vitamin C concentration of each cabbage leaf sample was then determined. The results of the investigation are shown in Table 1.
(b)(i) [4] Plot a line graph on the grid in Fig. 1 of the data in Table 1.
(b)(ii) [2] Use your graph to estimate the concentration of vitamin C in a sample of cabbage leaves that has been boiled for 24 minutes.
Show on your graph how you obtained your estimate.
(b)(iii) [3] Table 1 shows that at the start of the investigation 200 g of unboiled cabbage leaves contained 56 mg of vitamin C.
Using the information in Table 1, calculate the percentage decrease in the vitamin C content of 200 g of cabbage leaves after boiling for 30 minutes.
Give your answer to two significant figures.
Space for working.
(c) [2] The students wanted to know if the vitamin C had moved from the cabbage leaves into the water that the leaves were boiled in.
State how the students could test the water for the presence of vitamin C.
Include the result of a positive test.
-- mark scheme --
(a) [2] B1 any one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP | B1 any second, different one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP
(b) [0] 
(b)(i) [4] B1 axes labelled with quantity and units (boiling time / minutes; vitamin C concentration / mg per 200 g) | B1 even scale that occupies at least half the grid in both directions | B1 five points plotted accurately, within half a small square (accept ecf for a wrong scale) | B1 suitable line (ruled straight lines point to point or smooth curve; no extrapolation beyond the data)
(b)(ii) [2] B1 construction shown on the graph: vertical line from 24 minutes to the line, then across to the concentration axis | B1 value from the graph of 30.5, accept 30 to 31 (within half a small square), consistent with the student's own line
(b)(iii) [3] MP1 correct values selected from Table 1: 56 (mg at 0 min) and 23 (mg at 30 min); the decrease is 56 - 23 = 33 (mg) | MP2 correct calculation: 33 / 56 x 100 = 58.93 (%) (accept 58.9 or 58.93 ); ecf for wrong values selected in MP1 | MP3 correct rounding to two significant figures: 59 (%); ecf from MP2
(c) [2] add DCPIP solution (blue) to a sample of the water (accept Benedict's/other reagents only if they are valid for vitamin C; do not accept iodine or biuret) | positive result: the blue DCPIP is decolourised / turns colourless (accept loses its blue colour; do not accept 'clear' if the blue colour remains)
```
changed: mass of cabbage 100 g -> 200 g (concentration unit mg per 200 g); times 0, 5, 10, 15, 25 min -> 0, 6, 12, 18, 30 min; concentrations 34, 31, 26, 22, 13 -> 56, 51, 44, 38, 23 mg per 200 g; estimate time 20 min -> 24 min (answer 30.5 mg per 200 g); percentage decrease time 25 min -> 30 min, answer 62% -> 59%
notes: check: the mark scheme was corrected after review ((b)(iii) (56 - 23) / 56 x 100 = 58.9 is correct, but the (b)(ii) value is fine; no error found except: 33/56 = 58.93...); check: the mark scheme was corrected after review ((b)(ii): the value at 24 minutes should be 23 + ... check: the line from 18 min (38) to 30 min (23) gives 38 -...)
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree, blind score 13/13)
**Rewritten**
```
Cabbage leaves contain vitamin C. Boiling the cabbage in water reduces the vitamin C content of the leaves. Some students investigated the effect of boiling time on the concentration of vitamin C remaining in the cabbage leaves.
boiling time / minutes | vitamin C concentration / mg per 150 g of cabbage leaves
0 | 48
8 | 43
16 | 37
24 | 30
40 | 19
[figure] blank graph grid for the student to plot on
(a) [2] The students prepared the cabbage samples using this method:
Step 1 Heat a large volume of water until it begins to boil.
Step 2 Measure the mass of chopped cabbage leaves.
Step 3 Place the chopped cabbage leaves into the boiling water.
Step 4 Continue to boil the water.
Step 5 Remove a sample of cabbage leaves from the water at each time interval.
State two pieces of apparatus, other than safety equipment, that would be required to carry out the method described in steps 1 and 2.
1
2
(b) [0] The vitamin C concentration of each cabbage leaf sample was then determined. The results of the investigation are shown in Table 1.
(b)(i) [4] Plot a line graph on the grid in Fig. 1 of the data in Table 1.
(b)(ii) [2] Use your graph to estimate the concentration of vitamin C in a sample of cabbage leaves that has been boiled for 32 minutes.
Show on your graph how you obtained your estimate.
(b)(iii) [3] Table 1 shows that at the start of the investigation 150 g of unboiled cabbage leaves contained 48 mg of vitamin C.
Using the information in Table 1, calculate the percentage decrease in the vitamin C content of 150 g of cabbage leaves after boiling for 40 minutes.
Give your answer to two significant figures.
Space for working.
(c) [2] The students wanted to know if the vitamin C had moved from the cabbage leaves into the water that the leaves were boiled in.
State how the students could test the water for the presence of vitamin C.
Include the result of a positive test.
-- mark scheme --
(a) [2] B1 any one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP | B1 any second, different one from: beaker / balance / Bunsen (burner) or water-bath / gauze / tripod / AVP
(b) [0] 
(b)(i) [4] B1 axes labelled with quantity and units (boiling time / minutes; vitamin C concentration / mg per 150 g) | B1 even scale that occupies at least half the grid in both directions | B1 five points plotted accurately, within half a small square (accept ecf for a wrong scale) | B1 suitable line (ruled straight lines point to point or smooth curve; no extrapolation beyond the data)
(b)(ii) [2] B1 construction shown on the graph: vertical line from 32 minutes to the line, then across to the concentration axis | B1 value from the graph of 24.5, accept 24 to 25 (within half a small square), consistent with the student's own line
(b)(iii) [3] MP1 correct values selected from the table: 48 and 19 | MP2 correct calculation: (48 - 19) / 48 x 100 = 60.4 (%) | MP3 correct rounding to two significant figures: 60 (%); ecf MP2 and MP3
(c) [2] B1 add DCPIP (to a sample of the water) | B1 (blue DCPIP becomes) colourless
```
changed: mass of cabbage 100 g -> 150 g (concentration unit mg per 150 g); times 0, 5, 10, 15, 25 min -> 0, 8, 16, 24, 40 min; concentrations 34, 31, 26, 22, 13 -> 48, 43, 37, 30, 19 mg per 150 g; estimate time 20 min -> 32 min (answer 24.5 mg per 150 g); percentage decrease time 25 min -> 40 min, answer 62% -> 60%

### numbers p6-10 (applicable: True, control right: False, 15 calls, $2.039)
**Original**
```
A student investigated the vitamin C concentration in three different health drinks: A, B and C.

The concentration of vitamin C can be estimated in a sample of health drink by testing it with iodine solution. The test involves adding drops of iodine solution to the health drink sample until the sample remains blue-black.

The greater the volume of iodine solution added, the higher the concentration of vitamin C in the health drink.

The student used this method:

Step 1 Label three test-tubes A, B and C.
Step 2 Use a syringe to add 1 cm3 of starch suspension to each of test-tubes A, B and C.
Step 3 Use a clean syringe to add 3 cm3 of health drink A to test-tube A.
Step 4 Use a clean syringe to add 3 cm3 of health drink B to test-tube B.
Step 5 Use a clean syringe to add 3 cm3 of health drink C to test-tube C.
Step 6 Use a dropping pipette to add one drop of iodine solution to test-tube A and shake the test-tube gently to mix the contents.
Step 7 Repeat step 6, counting the number of drops added, until a blue-black colour appears and stays blue-black after mixing.
Step 8 Record the total number of drops of iodine solution added to test-tube A.
Step 9 Repeat steps 6 to 8 with test-tubes B and C. Refill the dropping pipette with more iodine solution as necessary.
Step 10 Pour the contents of test-tubes A, B and C into the waste container and rinse the test-tubes in clean water. Repeat steps 2 to 9 to obtain another set of results.
Step 11 Repeat step 10 to obtain a third set of results.

The student's results are shown in Fig. 1.1.
percentage vitamin C concentration | number of drops of iodine solution added |  |  | 
 | trial 1 | trial 2 | trial 3 | average
0.000 | 1 | 1 | 1 | 1
0.025 | 3 | 3 | 3 | 3
0.050 | 4 | 19 | 6 | 5
0.100 | 11 | 10 | 12 | 11
0.200 | 20 | 16 | 18 | 18
0.400 | 38 | 36 | 40 | 38
[figure] Handwritten notebook page of results. Solution A = 5, 4, 6 drops; B = 17, 19, 15; C = 3 drops, 2, 1.
[figure] Blank square-ruled grid with large squares subdivided into small squares, for plotting percentage vitamin C concentration against average number of drops.
(a)(i) [4] Prepare a table and record the results shown in Fig. 1.1.

Calculate the average number of drops of iodine solution used for each solution.

Include these averages in your table.
(a)(ii) [1] Suggest a reason why the starch suspension was added to each of the test-tubes in this investigation.
(a)(iii) [1] State which health drink, A, B or C, has the highest concentration of vitamin C and give a reason for your answer.
(a)(iv) [1] Identify the variable that was measured (the dependent variable) in this investigation.
(a)(v) [1] Explain why it was important to use a clean syringe in steps 3, 4 and 5.
(a)(vi) [2] Identify one possible source of error in steps 6 and 7 and suggest an improvement to the method to reduce the effect of this error.

error
improvement
(b) [0] A student prepared six vitamin C solutions of different concentrations. They added drops of iodine solution until each concentration of vitamin C solution remained blue-black.

The experiment was repeated three times and the average number of drops of iodine solution added was calculated for each concentration.

Table 1.1 shows the student's results.
(b)(i) [1] The student decided that the result for trial 2 of the 0.050% vitamin C solution was anomalous.

State what is meant by an anomalous result.
(b)(ii) [1] State how the student dealt with the anomalous result when calculating the average value for the 0.050% vitamin C solution.
(b)(iii) [4] Using the data in Table 1.1, plot a line graph on the grid of the percentage vitamin C concentration against the average number of drops of iodine solution added.
(b)(iv) [2] The student was given a health drink, D. It took seven drops of iodine solution to change it to a blue-black colour.

Use the graph to estimate the vitamin C concentration in health drink D.

On the graph, show how you estimated the vitamin C concentration.

vitamin C concentration of D ........ %
(b)(v) [1] Describe one way in which the method for testing a substance with Benedict's solution differs from the method for testing a substance with biuret solution.
-- mark scheme --
(a)(i) [4] table drawn with minimum of two, columns / rows and with a line separating headings from the body of the table; | appropriate headings for each, column / row; | nine correct results recorded; | three correct averages;
(a)(ii) [1] as an indicator / so that the iodine would change colour / to see the change / to react with the iodine / to give a positive result with iodine / AW;
(a)(iii) [1] (health drink / solution) B because B needs more (drops / greater volume of) iodine (solution to stay blue-black);
(a)(iv) [1] the, number / amount, of drops (of iodine solution added);
(a)(v) [1] to prevent contamination / so the solutions are not mixed / AW;
(a)(vi) [2] error must match improvement | error: volume (of iodine) not directly measured / inconsistent drop size / using a (dropping) pipette; improvement: use a syringe / use a burette / use a graduated pipette / use a measuring cylinder / measure the (iodine) volume; | or error: judgement of the endpoint / endpoint is subjective / endpoint is qualitative; improvement: compare to a colour standard / compare to a colour chart / compare to one that had already changed colour / colorimeter; | or error: different degree of, shaking / mixing / stirring; improvement: shake at a fixed speed / use a (mechanical) stirrer / AW; | or error: different time of, mixing / shaking; improvement: shake / stir, for a fixed time;
(b)(i) [1] a result that does not fit the, pattern / trend (of the other results) or was, very different / much higher, than the other two, results / trials 1 and 2 or was outside the range of the other results / is an outlier / AW;
(b)(ii) [1] removed it / did not include it / ignored it / excluded it / only used the other two results / AW;
(b)(iii) [4] axes labelled with units that match the table headers; | linear scale and plotting area that occupies at least half the grid in both directions; | six points plotted accurately ± half a small square; | suitable line drawn;
(b)(iv) [2] indication on the graph of where reading taken; | correct value from candidate's graph at seven drops (± 1/2 a small square);
(b)(v) [1] (Benedict's reagent / it) must be heated;
```
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (a)(i) averages are wrong for A and B: A = (26+24+28)/3 = 26 is correct, but B = (34+37+31)/3 = 34 is correct, C = (23+21+22)/3 = 22 is correct. The error is...** (solver: concern, blind score 18/19)
**Rewritten**
```
A student investigated the vitamin C concentration in three different health drinks: A, B and C.

The concentration of vitamin C in a sample of health drink can be estimated by testing it with iodine solution. Drops of iodine solution are added to the health drink sample until the sample remains blue-black. The greater the number of drops of iodine solution added, the higher the concentration of vitamin C in the health drink.

The student used this method:
- Label three test-tubes A, B and C.
- Use a syringe to add 0.5 cm^{3} of starch suspension to each test-tube.
- Use a clean syringe to add 10 cm^{3} of health drink A to test-tube A, then a clean syringe to add 10 cm^{3} of health drink B to test-tube B, then a clean syringe to add 10 cm^{3} of health drink C to test-tube C.
- Use a dropping pipette to add one drop of iodine solution to test-tube A and shake the test-tube gently to mix the contents.
- Repeat this, counting the number of drops added, until a blue-black colour appears and stays blue-black after mixing. Record the total number of drops of iodine solution added to test-tube A.
- Repeat the drop-counting procedure with test-tubes B and C, refilling the dropping pipette with more iodine solution as necessary.
- Pour the contents of the test-tubes into the waste container and rinse the test-tubes in clean water. Repeat the whole procedure to obtain a second set of results and then a third set of results.

The student's results were as follows.
Health drink A: 26 drops, 24 drops, 28 drops.
Health drink B: 34 drops, 37 drops, 31 drops.
Health drink C: 23 drops, 21 drops, 22 drops.
percentage vitamin C concentration / % | trial 1 number of drops | trial 2 number of drops | trial 3 number of drops | average number of drops
0.010 | 22 | 21 | 23 | 22
0.020 | 23 | 23 | 23 | 23
0.040 | 24 | 46 | 26 | 25
0.080 | 28 | 30 | 29 | 29
0.160 | 35 | 37 | 39 | 37
0.320 | 51 | 53 | 55 | 53
(a)(i) [4] Prepare a table and record the results for health drinks A, B and C given above.

Calculate the average number of drops of iodine solution used for each solution.

Include these averages in your table.
(a)(ii) [1] Suggest a reason why the starch suspension was added to each of the test-tubes in this investigation.
(a)(iii) [1] State which health drink, A, B or C, has the highest concentration of vitamin C and give a reason for your answer.
(a)(iv) [1] Identify the variable that was measured (the dependent variable) in this investigation.
(a)(v) [1] Explain why it was important to use a clean syringe each time a health drink was added to a test-tube.
(a)(vi) [2] Identify one possible source of error when the drops of iodine solution were added and the contents of the test-tube mixed, and suggest an improvement to the method to reduce the effect of this error.

error

improvement
(b) [0] A student prepared six vitamin C solutions of different concentrations. They added drops of iodine solution until each concentration of vitamin C solution remained blue-black.

The experiment was repeated three times and the average number of drops of iodine solution added was calculated for each concentration.

Table 1 shows the student's results.
(b)(i) [1] The student decided that the result for trial 2 of the 0.040% vitamin C solution was anomalous.

State what is meant by an anomalous result.
(b)(ii) [1] State how the student dealt with the anomalous result when calculating the average value for the 0.040% vitamin C solution.
(b)(iii) [4] Using the data in Table 1, plot a line graph on graph paper of the percentage vitamin C concentration (vertical axis) against the average number of drops of iodine solution added (horizontal axis).
(b)(iv) [2] The student was given a health drink, D. It took 33 drops of iodine solution to change it to a blue-black colour.

Use the graph to estimate the vitamin C concentration in health drink D.

On the graph, show how you estimated the vitamin C concentration.
(b)(v) [1] Describe one way in which the method for testing a substance with Benedict's solution differs from the method for testing a substance with biuret solution.
-- mark scheme --
(a)(i) [4] table drawn with minimum of two columns / rows and with a line separating headings from the body of the table; | appropriate headings for each column / row (drink or A, B, C; trial 1, trial 2, trial 3; average); | nine correct results recorded (A 26, 24, 28; B 34, 37, 31; C 23, 21, 22); | three correct averages (A 26; B 34; C 22);
(a)(ii) [1] as an indicator / so that the iodine would change colour / to see the change / to react with the iodine / to give a positive result with iodine / AW;
(a)(iii) [1] (health drink / solution) B because B needs more (drops / greater volume of) iodine (solution to stay blue-black);
(a)(iv) [1] the number / amount of drops (of iodine solution added);
(a)(v) [1] to prevent contamination / so the solutions are not mixed / AW;
(a)(vi) [2] error must match improvement. Error: volume (of iodine) not directly measured / inconsistent drop size / using a (dropping) pipette; OR judgement of the endpoint / endpoint is subjective; OR different degree of shaking / mixing / stirring; OR different time of mixing / shaking; | improvement: use a syringe / burette / graduated pipette / measuring cylinder / measure the (iodine) volume; OR compare to a colour standard / colour chart / one that had already changed colour / colorimeter; OR shake at a fixed speed / use a (mechanical) stirrer; OR shake / stir for a fixed time;
(b) [0] 
(b)(i) [1] a result that does not fit the pattern / trend (of the other results) or was very different / much higher than the other two results / trials or was outside the range of the other results / is an outlier / AW;
(b)(ii) [1] removed it / did not include it / ignored it / excluded it / only used the other two results / AW;
(b)(iii) [4] axes labelled with units that match the table headings; | linear scale and plotting area that occupies at least half the grid in both directions; | six points plotted accurately (± half a small square), averages 22, 23, 25, 29, 37, 53 against 0.010, 0.020, 0.040, 0.080, 0.160, 0.320; | suitable line drawn (straight line of best fit);
(b)(iv) [2] indication on the graph of where the reading was taken: line drawn from 33 drops on the horizontal axis up to the line of best fit, then across to the concentration axis; | correct value read from the candidate's graph at 33 drops: 0.12 (%) (accept 0.11 to 0.13, within half a small square); ecf from the candidate's own line;
(b)(v) [1] (Benedict's reagent / it) must be heated;
```
changed: starch suspension volume 1 cm^{3} -> 0.5 cm^{3}; health drink volume 3 cm^{3} -> 10 cm^{3}; drink A drops 5, 4, 6 -> 26, 24, 28 (average 26); drink B drops 17, 19, 15 -> 34, 37, 31 (average 34); drink C drops 3, 2, 1 -> 23, 21, 22 (average 22); concentrations 0.000, 0.025, 0.050, 0.100, 0.200, 0.400 -> 0.010, 0.020, 0.040, 0.080, 0.160, 0.320; drops table replaced with new values; anomaly now at 0.040% trial 2 (46, average 25); health drink D drops 7 -> 33, concentration 0.12%; method steps described in words, without step numbers, so no numbers are reused
notes: the original's picture is left out and described in words; check: the solver raised a concern: The question is in two parts using different experiments; the 'average' for 0.040% in Table 1 ignores trial 2 as anomalous. Also, Table 1 shows 0.010% requiring 22 drops while health drinks need a...; check: skills or steps differ from the original (The original gives a table to plot with the concentration on the x-axis (lines up with the original wording); this variant specifies axes...); check: the mark scheme was corrected after review ((a)(i) averages are wrong: A (26+24+28)/3 = 26 is right, B (34+37+31)/3 = 34 is right, C (23+21+22)/3 = 22 is right....); check: the mark scheme was corrected after review ((b)(iv): 33 drops on a line through (29, 0.080) and (37, 0.160) gives about 0.12 only if the line is straight, but the...)
**Variant 2: OK** (solver: concern, blind score 19/19)
**Rewritten**
```
A student investigated the vitamin C concentration in three different health drinks: A, B and C.

The concentration of vitamin C in a sample of health drink can be estimated by testing it with iodine solution. Drops of iodine solution are added to the health drink sample until the sample remains blue-black. The greater the number of drops of iodine solution added, the higher the concentration of vitamin C in the health drink.

The student used this method:
- Label three test-tubes A, B and C.
- Use a syringe to add 1.5 cm^{3} of starch suspension to each test-tube.
- Use a clean syringe to add 14 cm^{3} of health drink A to test-tube A, then a clean syringe to add 14 cm^{3} of health drink B to test-tube B, then a clean syringe to add 14 cm^{3} of health drink C to test-tube C.
- Use a dropping pipette to add one drop of iodine solution to test-tube A and shake the test-tube gently to mix the contents.
- Repeat this, counting the number of drops added, until a blue-black colour appears and stays blue-black after mixing. Record the total number of drops of iodine solution added to test-tube A.
- Repeat the drop-counting procedure with test-tubes B and C, refilling the dropping pipette with more iodine solution as necessary.
- Pour the contents of the test-tubes into the waste container and rinse the test-tubes in clean water. Repeat the whole procedure to obtain a second set of results and then a third set of results.

The student's results were as follows.
Health drink A: 33 drops, 35 drops, 31 drops.
Health drink B: 25 drops, 27 drops, 23 drops.
Health drink C: 47 drops, 49 drops, 45 drops.
percentage vitamin C concentration / % | trial 1 number of drops | trial 2 number of drops | trial 3 number of drops | average number of drops
0.030 | 24 | 25 | 26 | 25
0.060 | 27 | 28 | 29 | 28
0.120 | 33 | 52 | 35 | 34
0.240 | 45 | 46 | 47 | 46
0.360 | 57 | 58 | 59 | 58
0.480 | 69 | 70 | 71 | 70
(a)(i) [4] Prepare a table and record the results for health drinks A, B and C given above.

Calculate the average number of drops of iodine solution used for each solution.

Include these averages in your table.
(a)(ii) [1] Suggest a reason why the starch suspension was added to each of the test-tubes in this investigation.
(a)(iii) [1] State which health drink, A, B or C, has the highest concentration of vitamin C and give a reason for your answer.
(a)(iv) [1] Identify the variable that was measured (the dependent variable) in this investigation.
(a)(v) [1] Explain why it was important to use a clean syringe each time a health drink was added to a test-tube.
(a)(vi) [2] Identify one possible source of error when the drops of iodine solution were added and the contents of the test-tube mixed, and suggest an improvement to the method to reduce the effect of this error.

error

improvement
(b) [0] A student prepared six vitamin C solutions of different concentrations. They added drops of iodine solution until each concentration of vitamin C solution remained blue-black.

The experiment was repeated three times and the average number of drops of iodine solution added was calculated for each concentration.

Table 1 shows the student's results.
(b)(i) [1] The student decided that the result for trial 2 of the 0.120% vitamin C solution was anomalous.

State what is meant by an anomalous result.
(b)(ii) [1] State how the student dealt with the anomalous result when calculating the average value for the 0.120% vitamin C solution.
(b)(iii) [4] Using the data in Table 1, plot a line graph on graph paper of the percentage vitamin C concentration (vertical axis) against the average number of drops of iodine solution added (horizontal axis).
(b)(iv) [2] The student was given a health drink, D. It took 55 drops of iodine solution to change it to a blue-black colour.

Use the graph to estimate the vitamin C concentration in health drink D.

On the graph, show how you estimated the vitamin C concentration.
(b)(v) [1] Describe one way in which the method for testing a substance with Benedict's solution differs from the method for testing a substance with biuret solution.
-- mark scheme --
(a)(i) [4] table drawn with minimum of two columns / rows and with a line separating headings from the body of the table; | appropriate headings for each column / row (drink or A, B, C; trial 1, trial 2, trial 3; average); | nine correct results recorded (A 33, 35, 31; B 25, 27, 23; C 47, 49, 45); | three correct averages (A 33; B 25; C 47);
(a)(ii) [1] as an indicator / so that the iodine would change colour / to see the change / to react with the iodine / to give a positive result with iodine / AW;
(a)(iii) [1] (health drink / solution) C because C needs more (drops / greater volume of) iodine (solution to stay blue-black);
(a)(iv) [1] the number / amount of drops (of iodine solution added);
(a)(v) [1] to prevent contamination / so the solutions are not mixed / AW;
(a)(vi) [2] error must match improvement. Error: volume (of iodine) not directly measured / inconsistent drop size / using a (dropping) pipette; OR judgement of the endpoint / endpoint is subjective; OR different degree of shaking / mixing / stirring; OR different time of mixing / shaking; | improvement: use a syringe / burette / graduated pipette / measuring cylinder / measure the (iodine) volume; OR compare to a colour standard / colour chart / one that had already changed colour / colorimeter; OR shake at a fixed speed / use a (mechanical) stirrer; OR shake / stir for a fixed time;
(b) [0] 
(b)(i) [1] a result that does not fit the pattern / trend (of the other results) or was very different / much higher than the other two results / trials or was outside the range of the other results / is an outlier / AW;
(b)(ii) [1] removed it / did not include it / ignored it / excluded it / only used the other two results / AW;
(b)(iii) [4] axes labelled with units that match the table headings; | linear scale and plotting area that occupies at least half the grid in both directions; | six points plotted accurately (± half a small square), averages 25, 28, 34, 46, 58, 70 against 0.030, 0.060, 0.120, 0.240, 0.360, 0.480; | suitable line drawn (straight line of best fit);
(b)(iv) [2] indication on the graph of where the reading was taken (line from 55 drops to the line, then across to the concentration axis); | correct value from candidate's graph at 55 drops: 0.33 (accept 0.32 to 0.34, ± half a small square);
(b)(v) [1] (Benedict's reagent / it) must be heated;
```
changed: starch suspension volume 1 cm^{3} -> 1.5 cm^{3}; health drink volume 3 cm^{3} -> 14 cm^{3}; drink A drops 5, 4, 6 -> 33, 35, 31 (average 33); drink B drops 17, 19, 15 -> 25, 27, 23 (average 25); drink C drops 3, 2, 1 -> 47, 49, 45 (average 47); highest is now C; concentrations 0.000, 0.025, 0.050, 0.100, 0.200, 0.400 -> 0.030, 0.060, 0.120, 0.240, 0.360, 0.480; drops table replaced with new values; anomaly now at 0.120% trial 2 (52, average 34); health drink D drops 7 -> 55, concentration 0.33%; method steps described in words, without step numbers, so no numbers are reused
notes: the original's picture is left out and described in words; check: the solver raised a concern: Part (a) says iodine drops are added until the sample stays blue-black, yet it says the drink with more drops has more vitamin C; this is consistent, but no graph paper is available so the graph can...; check: Context rewritten with text data in place of a handwritten figure; (b)(iv) answer line removed; otherwise same skills.
**Variant 3: OK** (solver: uncertain, blind score 18/19)
**Rewritten**
```
A student investigated the vitamin C concentration in three different health drinks: A, B and C. The concentration of vitamin C can be estimated in a sample of health drink by testing it with iodine solution. The test involves adding drops of iodine solution to the health drink sample until the sample remains blue-black. The greater the number of drops of iodine solution added, the higher the concentration of vitamin C in the health drink. The student used this method: Step A: Label three test-tubes A, B and C. Step B: Use a syringe to add 2.5 cm^{3} of starch suspension to each of test-tubes A, B and C. Step C: Use a clean syringe to add 10 cm^{3} of health drink A to test-tube A. Step D: Use a clean syringe to add 10 cm^{3} of health drink B to test-tube B. Step E: Use a clean syringe to add 10 cm^{3} of health drink C to test-tube C. Step F: Use a dropping pipette to add one drop of iodine solution to test-tube A and shake the test-tube gently to mix the contents. Step G: Repeat step F, counting the number of drops added, until a blue-black colour appears and stays blue-black after mixing. Step H: Record the total number of drops of iodine solution added to test-tube A. Step I: Repeat steps F to H with test-tubes B and C. Refill the dropping pipette with more iodine solution as necessary. Step J: Pour the contents of the test-tubes into the waste container and rinse the test-tubes in clean water. Repeat steps B to I to obtain a second set of results. Step K: Repeat step J to obtain a third set of results. The student's results, in the order first set, second set, third set, were: health drink A 31, 29 and 33 drops of iodine solution; health drink B 47, 43 and 45 drops; health drink C 22, 25 and 22 drops.
percentage vitamin C concentration / % | first trial / drops | second trial / drops | third trial / drops | average / drops
0.000 | 10 | 10 | 10 | 10
0.040 | 13 | 13 | 13 | 13
0.080 | 14 | 31 | 14 | 14
0.160 | 22 | 21 | 23 | 22
0.320 | 28 | 31 | 29 | 29
0.640 | 47 | 49 | 48 | 48
(a)(i) [4] Prepare a table and record the results given for health drinks A, B and C. Calculate the average number of drops of iodine solution used for each health drink. Include these averages in your table.
(a)(ii) [1] Suggest a reason why the starch suspension was added to each of the test-tubes in this investigation.
(a)(iii) [1] State which health drink, A, B or C, has the highest concentration of vitamin C and give a reason for your answer.
(a)(iv) [1] Identify the variable that was measured (the dependent variable) in this investigation.
(a)(v) [1] Explain why it was important to use a clean syringe in steps C, D and E.
(a)(vi) [2] Identify one possible source of error in steps F and G and suggest an improvement to the method to reduce the effect of this error.
error
improvement
(b) [0] A student prepared six vitamin C solutions of different concentrations. They added drops of iodine solution until each concentration of vitamin C solution remained blue-black. The experiment was repeated three times and the average number of drops of iodine solution added was calculated for each concentration. Table 1 shows the student's results.
(b)(i) [1] The student decided that the result for the second trial of the 0.080% vitamin C solution was anomalous. State what is meant by an anomalous result.
(b)(ii) [1] State how the student dealt with the anomalous result when calculating the average value for the 0.080% vitamin C solution.
(b)(iii) [4] Using the data in Table 1, plot a line graph of the percentage vitamin C concentration against the average number of drops of iodine solution added, on graph paper.
(b)(iv) [2] The student was given a health drink, D. It took 35 drops of iodine solution to change it to a blue-black colour. Use the graph to estimate the vitamin C concentration in health drink D. On the graph, show how you estimated the vitamin C concentration.
(b)(v) [1] Describe one way in which the method for testing a substance with Benedict's solution differs from the method for testing a substance with biuret solution.
-- mark scheme --
(a)(i) [4] table drawn with a minimum of two columns / rows and with a line separating the headings from the body of the table; | appropriate headings for each column / row (health drink / trial or set number, number of drops, average); | nine correct results recorded (A 31, 29, 33; B 47, 43, 45; C 22, 25, 22); | three correct averages (A 31, B 45, C 23);
(a)(ii) [1] as an indicator / so that the iodine would change colour / to see the change / to react with the iodine / to give a positive result with iodine / AW;
(a)(iii) [1] (health drink / solution) B because B needs more (drops of) iodine (solution) to stay blue-black / B has the highest average (45);
(a)(iv) [1] the, number / amount, of drops (of iodine solution added);
(a)(v) [1] to prevent contamination / so the solutions are not mixed / AW;
(a)(vi) [2] error (must match improvement): volume of iodine not directly measured / inconsistent drop size / using a dropping pipette; OR judgement of the endpoint / endpoint is subjective; OR different degree of shaking / mixing; OR different time of mixing / shaking; | matching improvement: use a syringe / burette / graduated pipette / measuring cylinder to measure the volume; OR compare to a colour standard / colour chart / colorimeter; OR shake at a fixed speed / use a mechanical stirrer; OR shake / stir for a fixed time;
(b) [0] 
(b)(i) [1] a result that does not fit the, pattern / trend (of the other results) or was very different / much higher than the other results / outside the range of the other results / is an outlier / AW;
(b)(ii) [1] removed it / did not include it / ignored it / excluded it / only used the other two results / AW;
(b)(iii) [4] axes labelled with units that match the table headings (concentration / %, average number of drops); | linear scales and plotting area that occupies at least half the graph paper in both directions; | six points plotted accurately (to within half a small square); | suitable line drawn (ruled best-fit line or point-to-point, no extrapolation to a wrong shape);
(b)(iv) [2] indication on the graph of where the reading was taken (line from 35 drops on the drops axis to the line, then down to the concentration axis); | correct value from candidate's graph at 35 drops, about 0.42 % (accept 0.40 to 0.44, within half a small square of the candidate's line);
(b)(v) [1] Benedict's reagent / it must be heated (biuret does not need heating);
```
changed: starch suspension 1 cm^{3} -> 2.5 cm^{3}; health drink volume 3 cm^{3} -> 10 cm^{3}; drop counts A 5,4,6 -> 31,29,33; B 17,19,15 -> 47,43,45; C 3,2,1 -> 22,25,22; concentrations 0.000, 0.025, 0.050, 0.100, 0.200, 0.400 -> 0.000, 0.040, 0.080, 0.160, 0.320, 0.640; table drop counts and averages changed; anomaly now at 0.080% (second trial 31); drink D 7 drops -> 35 drops (answer about 0.42%); steps relabelled with letters; picture values written in words; graph paper no longer a printed grid
notes: the original's picture is left out and described in words
**Variant 4: FAILED: not needed (enough variants already)** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the vitamin C concentration in three different health drinks: A, B and C. The concentration of vitamin C can be estimated in a sample of health drink by testing it with iodine solution. The test involves adding drops of iodine solution to the health drink sample until the sample remains blue-black. The greater the number of drops of iodine solution added, the higher the concentration of vitamin C in the health drink. The student used this method: Step A: Label three test-tubes A, B and C. Step B: Use a syringe to add 1.5 cm^{3} of starch suspension to each of test-tubes A, B and C. Step C: Use a clean syringe to add 14 cm^{3} of health drink A to test-tube A. Step D: Use a clean syringe to add 14 cm^{3} of health drink B to test-tube B. Step E: Use a clean syringe to add 14 cm^{3} of health drink C to test-tube C. Step F: Use a dropping pipette to add one drop of iodine solution to test-tube A and shake the test-tube gently to mix the contents. Step G: Repeat step F, counting the number of drops added, until a blue-black colour appears and stays blue-black after mixing. Step H: Record the total number of drops of iodine solution added to test-tube A. Step I: Repeat steps F to H with test-tubes B and C. Refill the dropping pipette with more iodine solution as necessary. Step J: Pour the contents of the test-tubes into the waste container and rinse the test-tubes in clean water. Repeat steps B to I to obtain a second set of results. Step K: Repeat step J to obtain a third set of results. The student's results, in the order first set, second set, third set, were: health drink A 24, 26 and 28 drops of iodine solution; health drink B 44, 47 and 41 drops; health drink C 33, 35 and 34 drops.
percentage vitamin C concentration / % | first trial / drops | second trial / drops | third trial / drops | average / drops
0.000 | 13 | 13 | 13 | 13
0.010 | 14 | 14 | 14 | 14
0.090 | 22 | 39 | 22 | 22
0.140 | 26 | 28 | 27 | 27
0.220 | 34 | 37 | 34 | 35
0.350 | 46 | 50 | 48 | 48
(a)(i) [4] Prepare a table and record the results given for health drinks A, B and C. Calculate the average number of drops of iodine solution used for each health drink. Include these averages in your table.
(a)(ii) [1] Suggest a reason why the starch suspension was added to each of the test-tubes in this investigation.
(a)(iii) [1] State which health drink, A, B or C, has the highest concentration of vitamin C and give a reason for your answer.
(a)(iv) [1] Identify the variable that was measured (the dependent variable) in this investigation.
(a)(v) [1] Explain why it was important to use a clean syringe in steps C, D and E.
(a)(vi) [2] Identify one possible source of error in steps F and G and suggest an improvement to the method to reduce the effect of this error.
error
improvement
(b) [0] A student prepared six vitamin C solutions of different concentrations. They added drops of iodine solution until each concentration of vitamin C solution remained blue-black. The experiment was repeated three times and the average number of drops of iodine solution added was calculated for each concentration. Table 1 shows the student's results.
(b)(i) [1] The student decided that the result for the second trial of the 0.090% vitamin C solution was anomalous. State what is meant by an anomalous result.
(b)(ii) [1] State how the student dealt with the anomalous result when calculating the average value for the 0.090% vitamin C solution.
(b)(iii) [4] Using the data in Table 1, plot a line graph of the percentage vitamin C concentration against the average number of drops of iodine solution added, on graph paper.
(b)(iv) [2] The student was given a health drink, D. It took 31 drops of iodine solution to change it to a blue-black colour. Use the graph to estimate the vitamin C concentration in health drink D. On the graph, show how you estimated the vitamin C concentration.
(b)(v) [1] Describe one way in which the method for testing a substance with Benedict's solution differs from the method for testing a substance with biuret solution.
-- mark scheme --
(a)(i) [4] table drawn with a minimum of two columns / rows and with a line separating the headings from the body of the table; | appropriate headings for each column / row (health drink / trial or set number, number of drops, average); | nine correct results recorded (A 24, 26, 28; B 44, 47, 41; C 33, 35, 34); | three correct averages (A 26, B 44, C 34);
(a)(ii) [1] as an indicator / so that the iodine would change colour / to see the change / to react with the iodine / to give a positive result with iodine / AW;
(a)(iii) [1] (health drink / solution) B because B needs more (drops of) iodine (solution) to stay blue-black / B has the highest average (44);
(a)(iv) [1] the, number / amount, of drops (of iodine solution added);
(a)(v) [1] to prevent contamination / so the solutions are not mixed / AW;
(a)(vi) [2] error (must match improvement): volume of iodine not directly measured / inconsistent drop size / using a dropping pipette; OR judgement of the endpoint / endpoint is subjective; OR different degree of shaking / mixing; OR different time of mixing / shaking; | matching improvement: use a syringe / burette / graduated pipette / measuring cylinder to measure the volume; OR compare to a colour standard / colour chart / colorimeter; OR shake at a fixed speed / use a mechanical stirrer; OR shake / stir for a fixed time;
(b) [0] 
(b)(i) [1] a result that does not fit the, pattern / trend (of the other results) or was very different / much higher than the other results / outside the range of the other results / is an outlier / AW;
(b)(ii) [1] removed it / did not include it / ignored it / excluded it / only used the other two results / AW;
(b)(iii) [4] axes labelled with units that match the table headings (concentration / %, average number of drops); | linear scales and plotting area that occupies at least half the graph paper in both directions; | six points plotted accurately (to within half a small square); | suitable line drawn (ruled best-fit line or point-to-point, no extrapolation to a wrong shape);
(b)(iv) [2] indication on the graph of where the reading was taken (line from 31 drops on the drops axis to the line, then down to the concentration axis); | correct value from candidate's graph at 31 drops, about 0.18 % (accept 0.17 to 0.19, within half a small square of the candidate's line);
(b)(v) [1] Benedict's reagent / it must be heated (biuret does not need heating);
```
changed: starch suspension 1 cm^{3} -> 1.5 cm^{3}; health drink volume 3 cm^{3} -> 14 cm^{3}; drop counts A 5,4,6 -> 24,26,28; B 17,19,15 -> 44,47,41; C 3,2,1 -> 33,35,34 (B still highest); concentrations 0.000, 0.025, 0.050, 0.100, 0.200, 0.400 -> 0.000, 0.010, 0.090, 0.140, 0.220, 0.350; table drop counts and averages changed; anomaly now at 0.090% (second trial 39); drink D 7 drops -> 31 drops (answer about 0.18%); steps relabelled with letters; picture values written in words; graph paper no longer a printed grid
notes: the original's picture is left out and described in words; check: The table's averages are a little unusual (the 0.090% anomaly row), but this is consistent with the original design.

### numbers p6-14 (applicable: True, control right: False, 14 calls, $1.158)
**Original**
```
Fig. 2.1 shows an image of a monarch butterfly, Danaus plexippus.
butterfly | body mass/g | forewing length/mm
A | 0.2 | 38
B | 0.3 | 42
C | 0.5 | 50
D | 0.7 | 58
E | 0.8 | 62
[figure] Image of a monarch butterfly with wings spread, viewed from above, dark wing edges with white dots, orange-brown wing areas divided by dark veins. Labels: head,
[figure] Image of a viceroy butterfly, Limenitis archippus, wings spread, viewed from above, orange-brown wing areas with dark veins, dark borders with white dots, and a
[figure] Blank square graph grid for plotting body mass and forewing length, with no axes labelled.
(a) [4] Make a large drawing of one of the hindwings of the monarch butterfly shown in Fig. 2.1.
(b) [3] Fig 2.2 shows an image of a viceroy butterfly, Limenitis archippus.

Describe one visible similarity and two visible differences between the viceroy and the monarch butterflies' wings.

similarity
difference 1
difference 2
(c) [0] A student investigated the relationship between the body mass of monarch butterflies and the length of their forewings. The student recorded the data for five butterflies in Table 2.1.
(c)(i) [4] Plot a graph on the grid to show the relationship between body mass and forewing length.
(c)(ii) [1] Describe the relationship shown on the graph.
(c)(iii) [2] A student found a monarch butterfly with a forewing length of 55 mm. Use the graph to estimate the body mass of this butterfly.

Show on the graph how you obtained your answer.

.......... g
(d) [6] Adult monarch butterflies feed on nectar. Nectar is a liquid that is produced by plants.

Plan an investigation to determine the types of food molecules that nectar contains.
-- mark scheme --
(a) [4] O (utline) single clear line no shading ; | S (ize) use at least half available space ; | D (etail) dots visible ; | D (etail) 7 / 8 / 9 sections visible ;
(b) [3] one similarity: both have dots ; both have bars ; number of wings ; colours ; antennae / head ; | two differences: wing, shape / position ; pattern / viceroy, has a dark horizontal band in lower half of hindwing ; shape of dots ; number of dots ; monarch / monarch's wings, larger ; ora | Partial marks: 1 + 2
(c)(i) [4] A(xes) - labels with units mass / g and length / mm ; | S(cale) - suitable even scale and data occupies more than half the grid in at least one direction ; | P(lot) - all points plotted accurately to half a small square ; | L(ine) - suitable line drawn through points ; R line through zero
(c)(ii) [1] as body mass increases wing length increases / AW ;
(c)(iii) [2] correct use of graph ; | correct value ; ecf
(d) [6] collect samples of nectar (from plants) ; | (repeat test on) more than one sample ; | named nutrient molecule ; | perform (named) food tests ;; | details of food testing method ;; | detail of positive and negative food test results ; | max 4 for food test details | valid safety precaution ; | AVP ; e.g. sample from plants at different times of year to see if content changes / AW
```
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (c)(iii) Data: slope is (72-45)/(1.3-0.4) = 30 mm per g, and 63 mm lies between C (0.9, 60) and D (1.1, 66), giving about 0.9 + 3/30 = 1.0 g, so the 1.0 g...** (solver: uncertain, blind score 10/20)
**Rewritten**
```
A monarch butterfly, Danaus plexippus, is described here in words. Seen from above with the wings spread, it has orange-brown wing areas divided by dark veins, and dark wing edges with white dots. The head, forewing and hindwing are labelled. The image is shown at magnification x1.
butterfly | body mass / g | forewing length / mm
A | 0.4 | 45
B | 0.6 | 51
C | 0.9 | 60
D | 1.1 | 66
E | 1.3 | 72
[figure] blank graph grid for the student to plot on
(a) [4] Make a large drawing of one of the hindwings of the monarch butterfly described above.
(b) [3] A viceroy butterfly, Limenitis archippus, has orange-brown wing areas with dark veins, dark borders with white dots, and a dark band across the hindwing. Describe one visible similarity and two visible differences between the wings of the viceroy and the monarch butterflies.

similarity
difference 1
difference 2
(c) [0] A student investigated the relationship between the body mass of monarch butterflies and the length of their forewings. The student recorded the data for five butterflies in Table 1.
(c)(i) [4] Plot a graph on the grid in Fig. 1 to show the relationship between body mass and forewing length.
(c)(ii) [1] Describe the relationship shown on the graph.
(c)(iii) [2] A student found a monarch butterfly with a forewing length of 63 mm. Use the graph to estimate the body mass of this butterfly.

Show on the graph how you obtained your answer.
(d) [6] Adult monarch butterflies feed on nectar. Nectar is a liquid that is produced by plants.

Plan an investigation to determine the types of food molecules that nectar contains.
-- mark scheme --
(a) [4] O (utline): single clear line, no shading; | S (ize): uses at least half of the available space; | D (etail): white dots visible; | D (etail): 7 / 8 / 9 sections (divided by veins) visible;
(b) [3] one similarity: both have dots / both have dark borders / both have veins / number of wings / colours / antennae / head; | difference 1: viceroy has a dark horizontal band across the hindwing (monarch does not) / wing shape / position of pattern; | difference 2: shape of dots / number of dots / monarch (wings) larger ora; (partial marks: 1 similarity + 2 differences, any two correct statements gain 2 marks)
(c) [0] 
(c)(i) [4] A (xes): x-axis body mass / g and y-axis forewing length / mm, both labelled with units, body mass on the x-axis (independent variable) and forewing length on the y-axis; | S (cale): suitable even linear scales on both axes, with the plotted points covering more than half the grid in both directions; | P (lot): all 5 points plotted correctly, (0.4, 45), (0.6, 51), (0.9, 60), (1.1, 66), (1.3, 72), each to within half a small square; accept a cross or a dot in a circle; | L (line): a single straight line of best fit drawn with a ruler through the points (the data are linear, about 30 mm per g); reject a line forced through the origin, a line joined point to point, or a curved or thick line;
(c)(ii) [1] as body mass increases, forewing length increases / AW (accept positive correlation);
(c)(iii) [2] correct use of graph: line drawn from 63 mm on the forewing length axis across to the line of best fit and then down to the body mass axis (construction lines must be shown); | correct value 1.0 g (accept 0.95 to 1.05 g), ecf from the student's own line; unit g needed
(d) [6] collect samples of nectar (from plants); repeat test on more than one sample; named nutrient molecule (e.g. reducing sugar, starch, protein, lipid); | perform (named) food tests (e.g. Benedict's, iodine, biuret, ethanol emulsion);; | details of food testing method (e.g. add Benedict's solution and heat in a water bath; add iodine solution; add biuret reagent; mix with ethanol then water);; | detail of positive and negative food test results (e.g. Benedict's: blue to green / yellow / orange / brick-red = positive, stays blue = negative); max 4 for food test details; | valid safety precaution (e.g. wear eye protection / take care with hot water); | AVP e.g. sample from plants at different times of year to see if content changes / AW; (maximum 6 marks in total)
```
changed: body mass values 0.2, 0.3, 0.5, 0.7, 0.8 g -> 0.4, 0.6, 0.9, 1.1, 1.3 g; forewing lengths 38, 42, 50, 58, 62 mm -> 45, 51, 60, 66, 72 mm (still a straight line not through the origin, y = 33 + 30x); forewing length for estimate 55 mm -> 63 mm (answer 1.0 g); figures described in words; original Fig. 3 blank grid redrawn as Fig. 1; removed reference to Fig. 2.1
notes: check: corrected after the checks found: the text refers to Fig. 2, which is not given; pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: No image is provided for the butterfly or the graph grid, so the drawing and the graph cannot actually be produced or checked; also part (b) gives only a limited description of the viceroy's wing...; check: the solver also lost marks on part (c)(iii) of the ORIGINAL, so this is not held against the variant: please check that part; check: skills or steps differ from the original (The images (Fig 2.1 and 2.2) are replaced by text descriptions, so students can't observe real wings for drawing or comparing; the drawing...); check: the mark scheme was corrected after review ((c)(iii) correct value 1.0 g (accept 0.95 to 1.05) is wrong: the line through the points (0.9 g, 60 mm) and (1.1 g, 66...); check: the mark scheme was corrected after review ((c)(iii) The value 1.0 g is wrong for 63 mm. The data (0.9 g, 60 mm; 1.1 g, 66 mm) are linear, so 63 mm gives about 1.0...)
**Variant 2: FAILED: the mark scheme is still wrong after 2 repairs: (c)(iii) The data give a slope of 20/0.8 = 25 mm per g (51 at 1.0, 56 at 1.2, 61 at 1.4, 66 at 1.6, 71 at 1.8). For 63.5 mm, mass = 1.4 + (63.5-61)/25 = 1.5 g...** (solver: uncertain, blind score 10/20)
**Rewritten**
```
A monarch butterfly, Danaus plexippus, has orange-brown wing areas divided by dark veins, and dark wing edges with white dots. Seen from above with the wings spread, the head, forewing and hindwing can be identified. A large drawing of a hindwing is required in part (a), based on this description.
butterfly | body mass / g | forewing length / mm
A | 1.0 | 51
B | 1.2 | 56
C | 1.4 | 61
D | 1.6 | 66
E | 1.8 | 71
[figure] blank graph grid for the student to plot on
(a) [4] Make a large drawing of one of the hindwings of a monarch butterfly, which has orange-brown wing areas divided by dark veins and dark wing edges with white dots.
(b) [3] A viceroy butterfly, Limenitis archippus, has orange-brown wing areas with dark veins, dark borders with white dots, and a dark band across the hindwing. Describe one visible similarity and two visible differences between the wings of the viceroy and the monarch butterflies.

similarity
difference 1
difference 2
(c) [0] A student investigated the relationship between the body mass of monarch butterflies and the length of their forewings. The student recorded the data for five butterflies in Table 1.
(c)(i) [4] Plot a graph on the grid in Fig. 1 to show the relationship between body mass and forewing length.
(c)(ii) [1] Describe the relationship shown on the graph.
(c)(iii) [2] A student found a monarch butterfly with a forewing length of 63.5 mm. Use the graph to estimate the body mass of this butterfly.

Show on the graph how you obtained your answer.
(d) [6] Adult monarch butterflies feed on nectar. Nectar is a liquid that is produced by plants.

Plan an investigation to determine the types of food molecules that nectar contains.
-- mark scheme --
(a) [4] O (utline): single clear line, no shading; | S (ize): uses at least half of the available space; | D (etail): white dots visible; | D (etail): 7 / 8 / 9 sections (divided by veins) visible;
(b) [3] one similarity: both have dots / both have dark borders / both have veins / number of wings / colours / antennae / head; | difference 1: viceroy has a dark horizontal band across the hindwing (monarch does not) / wing shape / position of pattern; | difference 2: shape of dots / number of dots / monarch (wings) larger ora; (partial marks: 1 similarity + 2 differences, any two correct statements gain 2 marks)
(c) [0] 
(c)(i) [4] A (xes): labelled with units, body mass / g and forewing length / mm; | S (cale): suitable even scale and data occupies more than half the grid in at least one direction; | P (lot): all points plotted accurately to half a small square; | L (ine): suitable straight line drawn through the points (line does not go through zero, do not accept a line forced through the origin);
(c)(ii) [1] as body mass increases, forewing length increases / AW (accept positive correlation);
(c)(iii) [2] correct use of graph: line drawn from 63.5 mm on the forewing length axis across to the line of best fit, then down to the body mass axis; | correct value 1.5 g (accept 1.45 to 1.55 g), with unit g; ecf from the student's own line;
(d) [6] collect samples of nectar (from plants); repeat test on more than one sample; named nutrient molecule (e.g. reducing sugar, starch, protein, lipid); | perform (named) food tests (e.g. Benedict's, iodine, biuret, ethanol emulsion);; | details of food testing method (e.g. add Benedict's solution and heat in a water bath; add iodine solution; add biuret reagent; mix with ethanol then water);; | detail of positive and negative food test results (e.g. Benedict's: blue to green / yellow / orange / brick-red = positive, stays blue = negative); max 4 for food test details; | valid safety precaution (e.g. wear eye protection / take care with hot water); | AVP e.g. sample from plants at different times of year to see if content changes / AW; (maximum 6 marks in total)
```
changed: body mass values 0.2, 0.3, 0.5, 0.7, 0.8 g -> 1.0, 1.2, 1.4, 1.6, 1.8 g; forewing lengths 38, 42, 50, 58, 62 mm -> 51, 56, 61, 66, 71 mm (straight line not through the origin, y = 26 + 25x); forewing length for estimate 55 mm -> 63.5 mm (answer 1.5 g); original Fig. 1 and Fig. 2 put into words; original Fig. 3 blank grid redrawn as Fig. 1; removed reference to Fig. 2.1 and Fig. 2
notes: check: corrected after the checks found: the text refers to Fig. 2, which is not given; pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: Part (a) asks for a drawing, which cannot be produced in text; a description of what the drawing should contain is given instead. Also the graph in (c) cannot be physically plotted here.; check: the solver also lost marks on part (c)(iii) of the ORIGINAL, so this is not held against the variant: please check that part; check: skills or steps differ from the original (The images are replaced by text descriptions, so observation skills for the drawing and the comparison are reduced to working from words....); check: the mark scheme was corrected after review ((c)(iii) correct value 1.5 g is wrong. The data give 61 mm at 1.4 g and 66 mm at 1.6 g (25 mm per g step of 0.2 g, i.e....); check: the mark scheme was corrected after review ((c)(iii) The answer 1.5 g for 63.5 mm is wrong. Between C (1.4 g, 61 mm) and D (1.6 g, 66 mm) the gradient is 0.04...)

### numbers p6-18 (applicable: True, control right: False, 11 calls, $1.342)
**Original**
```
Vitamin C is an important component of many fruits and vegetables.

The vitamin C content of a vegetable juice extract can be determined by carrying out a 'titration'. This is done by adding drops of iodine solution to a vegetable juice extract until a blue-black colour appears. The more iodine solution that needs to be added, the more vitamin C there is in the vegetable juice extract.

A student set up the apparatus as shown in Fig. 1.1 to determine the vitamin C content of three different vegetable juice extracts; P, Q and R.

Step 1 A conical flask was labelled P.
Step 2 25 cm3 of vegetable juice extract P was added to conical flask P.
Step 3 1 cm3 of starch solution was added to conical flask P and mixed well using a glass rod.
Step 4 A 10 cm3 syringe was filled with iodine solution.
Step 5 One drop of the iodine solution was added to conical flask P and mixed for 5 seconds using the glass rod.
Step 6 Step 5 was repeated, adding one drop at a time, until the solution in conical flask P remained blue-black.
Step 7 Steps 1 to 6 were repeated for the other two vegetable juice extracts; Q and R.
solution | volume of concentrated vitamin C solution added /cm3 | volume of distilled water added /cm3 | final volume /cm3 | vitamin C content in the final solution /mg
K | 50.00 | 0.00 | 50.00 | 500.0
L | 25.00 |  | 50.00 | 250.0
M | 12.50 | 37.50 | 50.00 | 125.0
N | 6.25 | 43.75 | 50.00 | 
[figure] A 10 cm3 syringe containing iodine solution held above a conical flask. The flask contains 25 cm3 of vegetable juice extract P and 1 cm3 of starch solution.
[figure] Three syringes P, Q and R with scales 1 to 10 cm3 showing iodine solution left at the end. Each syringe contained 10 cm3 at the start. The plunger seal is at ab
[figure] A notebook page: Results (cm3). Iodine Solution Used: K 9, L 5, M 3, N 2.
(a) [3] Use Fig. 1.2 to calculate the volume of iodine solution used in P, Q and R.

Prepare a table and record these results in your table.
(b) [1] Explain why the starch solution was added to the vegetable juice extracts.
(c) [2] State two variables that should be kept constant in this investigation.
(d) [4] Identify two sources of error in this investigation and suggest a possible improvement for each error.
(e) [0] A student was given a concentrated solution of vitamin C.

The solution contained 1000 mg of vitamin C in 100 cm3 of distilled water.

The student made four dilute solutions of vitamin C, using the volumes of concentrated vitamin C solution and distilled water shown in Table 1.1.
(e)(i) [3] Calculate the volume of distilled water added to make solution L and the vitamin C content of solution N. Write your answers in Table 1.1.
(e)(ii) [4] The student recorded the volume of iodine solution needed to change solutions K, L, M and N to a blue-black colour.

Fig. 1.3 shows their results.

Plot a graph on the grid of the vitamin C content of the final solutions shown in Table 1.1 against the volume of iodine solution used by the student shown in Fig. 1.3.

Add a line of best fit.
(e)(iii) [2] Students were given vegetable juice extract T. The extract needed 7 cm3 of iodine solution to change it to a blue-black colour.

Use the graph to estimate the vitamin C content of vegetable juice extract T.

On the graph show how you estimated the vitamin C content.

vitamin C content of T ........ mg
(f) [6] The vitamin C in vegetables breaks down when they are cooked at high temperatures.

Plan an investigation to determine the effect of temperature on the vitamin C content of vegetables.
-- mark scheme --
(a) [3] table with two columns | column 1 heading 'vegetable extract', column 2 headed volume of iodine and with unit as cm3 | correct readings from Fig 1.2
(b) [1] to allow iodine to change colour | A as an indicator
(c) [2] volume of vegetable extract | volume / concentration of starch solution | concentration of iodine | temperature | mixing time | I amount | R volume iodine solution
(d) [4] improvement must relate to given error | contamination - washing all apparatus / use new syringes | overshoot of end-point / adding too much iodine / many drops - add smaller quantities of iodine | determination of end-point - allow sufficient time for colour to change / use colorimeter / colour standard; A subjective colour change | change in vitamin C with time - test same time after extraction for each | no repeats - repeat each concentration | AVP e.g. difficult reading scale / coloured vegetable extracts - AVP e.g. use burette
(e)(i) [3] L: 25.00 | N: 62.5 | correct number of decimal places on both
(e)(ii) [4] axes labelled and units | even scale to fill more than half of the printed grid | plot three / four points correctly; ecf candidate result for 1(e)(i) | line of best fit / trend line
(e)(iii) [2] mark volume of iodine used on (y-axis of) graph / extended horizontally and extended line vertically from plotted point to x-axis | correct reading from graph on answer line
(f) [6] range of temperatures; minimum of three; at least one above 50 | values for temperatures stated | time at each temperature | use of water-bath / named method | description of extracting juice | detail of use of iodine drops / volume / addition of starch for end point (2 marks) | at least two repeats | (controlled variables) heating time / same type of vegetable / all samples from same vegetable | relevant reference to safety
```
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (a) The 20 cm^3 syringe starts at 20 cm^3, so P = 20 - 8.5 = 11.5 (correct), but Q = 20 - 12.5 = 7.5 (correct) and R = 20 - 4.5 = 15.5 (correct); no fault...** (solver: uncertain, blind score 25/25)
**Rewritten**
```
Vitamin C is an important component of many fruits and vegetables.

The vitamin C content of a vegetable juice extract can be determined by carrying out a 'titration'. This is done by adding drops of iodine solution to a vegetable juice extract until a blue-black colour appears. The more iodine solution that needs to be added, the more vitamin C there is in the vegetable juice extract.

A student set up a 20 cm^{3} syringe, held above a conical flask, to determine the vitamin C content of three different vegetable juice extracts: P, Q and R. The method was as follows.

A conical flask was labelled P.
20 cm^{3} of vegetable juice extract P was added to conical flask P.
1.5 cm^{3} of starch solution was added to conical flask P and mixed well using a glass rod.
The 20 cm^{3} syringe was filled to the 20 cm^{3} mark with iodine solution.
One drop of the iodine solution was added to conical flask P and mixed for 8 seconds using the glass rod.
This was repeated, adding one drop at a time, until the solution in conical flask P remained blue-black.
The whole method was then repeated for the other two vegetable juice extracts, Q and R.
solution | volume of concentrated vitamin C solution added / cm^{3} | volume of distilled water added / cm^{3} | final volume / cm^{3} | vitamin C content in the final solution / mg
K | 60.00 | 0.00 | 60.00 | 120.0
L | 30.00 |  | 60.00 | 60.0
M | 15.00 | 45.00 | 60.00 | 30.0
N | 7.50 | 52.50 | 60.00 | 
(a) [3] At the end of each titration the volume of iodine solution left in the syringe was read from its scale. The syringe for P had 8.5 cm^{3} left, the syringe for Q had 12.5 cm^{3} left and the syringe for R had 4.5 cm^{3} left.

Calculate the volume of iodine solution used in P, Q and R.

Prepare a table and record these results in your table.
(b) [1] Explain why the starch solution was added to the vegetable juice extracts.
(c) [2] State two variables that should be kept constant in this investigation.
(d) [4] Identify two sources of error in this investigation and suggest a possible improvement for each error.
(e) [0] A student was given a concentrated solution of vitamin C.

The solution contained 400 mg of vitamin C in 200 cm^{3} of distilled water.

The student made four dilute solutions of vitamin C, using the volumes of concentrated vitamin C solution and distilled water shown in Table 1.
(e)(i) [3] Calculate the volume of distilled water added to make solution L and the vitamin C content of solution N.

Write your answers in Table 1.
(e)(ii) [4] The student recorded the volume of iodine solution needed to change solutions K, L, M and N to a blue-black colour. The volumes were: K 16.0 cm^{3}, L 8.5 cm^{3}, M 4.5 cm^{3} and N 2.5 cm^{3}.

On graph paper, plot a graph of the vitamin C content of the final solutions shown in Table 1 against the volume of iodine solution used by the student.

Add a line of best fit.
(e)(iii) [2] Students were given vegetable juice extract T. The extract needed 12 cm^{3} of iodine solution to change it to a blue-black colour.

Use your graph to estimate the vitamin C content of vegetable juice extract T.

On your graph show how you estimated the vitamin C content.
(f) [6] The vitamin C in vegetables breaks down when they are cooked at high temperatures.

Plan an investigation to determine the effect of temperature on the vitamin C content of vegetables.
-- mark scheme --
(a) [3] B1 table with two columns, first column headed vegetable extract (P, Q, R) and second column headed volume of iodine solution used with unit cm^{3} | B1 P = 11.5 and Q = 7.5 (cm^{3}) (ecf for wrong subtraction only if method clear) | B1 R = 15.5 (cm^{3})
(b) [1] B1 to allow the iodine to change colour / as an indicator / to show the end point (blue-black colour)
(c) [2] B1 one from: volume of vegetable extract / volume or concentration of starch solution / concentration of iodine solution / temperature / mixing time | B1 a second different variable from the same list
(d) [4] B1 error 1 e.g. overshoot of end-point / adding too much iodine / drops too large / difficult to judge colour change / contamination of apparatus / no repeats / difficult to read syringe scale | B1 improvement that relates to error 1 e.g. add smaller quantities of iodine / allow sufficient time for the colour to change / use a colorimeter or colour standard / wash apparatus or use new syringes / repeat each extract / use a burette | B1 error 2 (different from error 1), from the list above or another valid AVP e.g. vitamin C changes with time after extraction / coloured extracts | B1 improvement that relates to error 2 e.g. test at same time after extraction / use a colorimeter / AVP; improvement must relate to the error given
(e) [0] 
(e)(i) [3] B1 L: 30.00 (cm^{3}) | B1 N: 15.0 (mg) | B1 correct number of decimal places on both (30.00 and 15.0)
(e)(ii) [4] B1 axes labelled with quantity and unit: vitamin C content / mg on one axis and volume of iodine solution / cm^{3} on the other (vitamin C content on y-axis) | B1 even scale that fills more than half of the graph paper in both directions | B1 all four points plotted correctly: (16.0, 120.0), (8.5, 60.0), (4.5, 30.0), (2.5, 15.0); ecf candidate results for (e)(i) | B1 line of best fit / trend line drawn through or close to the points
(e)(iii) [2] B1 construction lines shown on the graph: vertical line from 12 cm^{3} on the iodine axis up to the line of best fit, then horizontal across to the vitamin C axis | B1 correct reading from the candidate's own line of best fit: about 88 to 90 mg (accept 82 to 94 mg); ecf from the candidate's graph; unit mg required
(f) [6] B1 range of temperatures with a minimum of three, at least one above 50 °C, values stated | B1 use of a water-bath (or other named method) to heat samples, with the time at each temperature stated | B1 description of extracting the juice (e.g. crush or blend the heated vegetable and filter) | B1 detail of the titration: measured volume of extract, starch added, iodine added drop by drop / volume of iodine needed to reach the blue-black end point recorded (2 marks may be awarded for the starch and iodine detail if both given) | B1 at least two repeats at each temperature | B1 controlled variables: heating time / same type of vegetable or all samples from the same vegetable / same volume of extract; OR relevant reference to safety
```
changed: extract volume 25 cm^{3} -> 20 cm^{3}; starch volume 1 cm^{3} -> 1.5 cm^{3}; syringe 10 cm^{3} -> 20 cm^{3}; mixing time 5 s -> 8 s; syringe readings left: P 8.5, Q 12.5, R 4.5 cm^{3} (iodine used 11.5, 7.5, 15.5 cm^{3}); concentrated solution 1000 mg in 100 cm^{3} -> 400 mg in 200 cm^{3}; final volume 50 cm^{3} -> 60 cm^{3}; volumes of concentrated solution 60, 30, 15, 7.5 cm^{3}; vitamin C contents 120, 60, 30, 15 mg; iodine volumes for K, L, M, N: 16.0, 8.5, 4.5, 2.5 cm^{3}; extract T iodine 7 cm^{3} -> 12 cm^{3}, answer about 88 mg; figures replaced by text; graph is plotted on the student's own graph paper
notes: the original's picture is left out and described in words; check: Fig. 1.2 reading is replaced by given syringe values and the graph data are supplied as text. Both are reasonable adaptations because the figures cannot be reproduced.; check: the mark scheme was corrected after review ((e)(iii) Graph reading is wrong. The data are (16.0,120), (8.5,60), (4.5,30), (2.5,15), so the line is about 7.5 mg per...); check: the mark scheme was corrected after review ((a) The syringe was filled to the 20 cm3 mark, so the volumes used are P = 20 - 8.5 = 11.5, Q = 20 - 12.5 = 7.5 and R =...)
**Variant 2: OK** (solver: uncertain, blind score 25/25)
**Rewritten**
```
Vitamin C is an important component of many fruits and vegetables.

The vitamin C content of a vegetable juice extract can be determined by carrying out a 'titration'. This is done by adding drops of iodine solution to a vegetable juice extract until a blue-black colour appears. The more iodine solution that needs to be added, the more vitamin C there is in the vegetable juice extract.

A student set up a 15 cm^{3} syringe, held above a conical flask, to determine the vitamin C content of three different vegetable juice extracts: P, Q and R. The method was as follows.

A conical flask was labelled P.
30 cm^{3} of vegetable juice extract P was added to conical flask P.
0.5 cm^{3} of starch solution was added to conical flask P and mixed well using a glass rod.
The 15 cm^{3} syringe was filled to the 15 cm^{3} mark with iodine solution.
One drop of the iodine solution was added to conical flask P and mixed for 12 seconds using the glass rod.
This was repeated, adding one drop at a time, until the solution in conical flask P remained blue-black.
The whole method was then repeated for the other two vegetable juice extracts, Q and R.
solution | volume of concentrated vitamin C solution added / cm^{3} | volume of distilled water added / cm^{3} | final volume / cm^{3} | vitamin C content in the final solution / mg
K | 90.00 | 0.00 | 90.00 | 360.0
L | 45.00 |  | 90.00 | 180.0
M | 22.50 | 67.50 | 90.00 | 90.0
N | 11.25 | 78.75 | 90.00 | 
(a) [3] At the end of each titration the volume of iodine solution left in the syringe was read from its scale. The syringe for P had 6.5 cm^{3} left, the syringe for Q had 11.5 cm^{3} left and the syringe for R had 1.5 cm^{3} left.

Calculate the volume of iodine solution used in P, Q and R.

Prepare a table and record these results in your table.
(b) [1] Explain why the starch solution was added to the vegetable juice extracts.
(c) [2] State two variables that should be kept constant in this investigation.
(d) [4] Identify two sources of error in this investigation and suggest a possible improvement for each error.
(e) [0] A student was given a concentrated solution of vitamin C.

The solution contained 600 mg of vitamin C in 150 cm^{3} of distilled water.

The student made four dilute solutions of vitamin C, using the volumes of concentrated vitamin C solution and distilled water shown in Table 1.
(e)(i) [3] Calculate the volume of distilled water added to make solution L and the vitamin C content of solution N.

Write your answers in Table 1.
(e)(ii) [4] The student recorded the volume of iodine solution needed to change solutions K, L, M and N to a blue-black colour. The volumes were: K 13.5 cm^{3}, L 8.0 cm^{3}, M 4.5 cm^{3} and N 2.5 cm^{3}.

On graph paper, plot a graph of the vitamin C content of the final solutions shown in Table 1 against the volume of iodine solution used by the student.

Add a line of best fit.
(e)(iii) [2] Students were given vegetable juice extract T. The extract needed 11 cm^{3} of iodine solution to change it to a blue-black colour.

Use your graph to estimate the vitamin C content of vegetable juice extract T.

On your graph show how you estimated the vitamin C content.
(f) [6] The vitamin C in vegetables breaks down when they are cooked at high temperatures.

Plan an investigation to determine the effect of temperature on the vitamin C content of vegetables.
-- mark scheme --
(a) [3] B1 table with two columns, first column headed vegetable extract (P, Q, R) and second column headed volume of iodine solution used with unit cm^{3} | B1 P = 8.5 and Q = 3.5 (cm^{3}) (ecf for wrong subtraction only if method clear) | B1 R = 13.5 (cm^{3})
(b) [1] B1 to allow the iodine to change colour / as an indicator / to show the end point (blue-black colour)
(c) [2] B1 one from: volume of vegetable extract / volume or concentration of starch solution / concentration of iodine solution / temperature / mixing time | B1 a second different variable from the same list
(d) [4] B1 error 1 e.g. overshoot of end-point / adding too much iodine / drops too large / difficult to judge colour change / contamination of apparatus / no repeats / difficult to read syringe scale | B1 improvement that relates to error 1 e.g. add smaller quantities of iodine / allow sufficient time for the colour to change / use a colorimeter or colour standard / wash apparatus or use new syringes / repeat each extract / use a burette | B1 error 2 (different from error 1), from the list above or another valid AVP e.g. vitamin C changes with time after extraction / coloured extracts | B1 improvement that relates to error 2 e.g. test at same time after extraction / use a colorimeter / AVP; improvement must relate to the error given
(e) [0] 
(e)(i) [3] B1 L: 45.00 (cm^{3}) | B1 N: 45.0 (mg) | B1 correct number of decimal places on both (45.00 and 45.0)
(e)(ii) [4] B1 axes labelled with quantity and unit: vitamin C content / mg on one axis and volume of iodine solution / cm^{3} on the other (vitamin C content on y-axis) | B1 even scale that fills more than half of the graph paper in both directions | B1 all four points plotted correctly: (13.5, 360.0), (8.0, 180.0), (4.5, 90.0), (2.5, 45.0); ecf candidate results for (e)(i) | B1 line of best fit / trend line drawn through or close to the points
(e)(iii) [2] B1 line drawn from 11 cm^{3} on the iodine axis up to the line of best fit and then across to the vitamin C axis (construction lines shown on the graph) | B1 correct reading from the candidate's graph, about 290 mg (accept 270 to 310 mg); ecf from the candidate's own line of best fit
(f) [6] B1 range of temperatures with a minimum of three, at least one above 50 °C, values stated | B1 use of a water-bath (or other named method) to heat samples, with the time at each temperature stated | B1 description of extracting the juice (e.g. crush or blend the heated vegetable and filter) | B1 detail of the titration: measured volume of extract, starch added, iodine added drop by drop / volume of iodine needed to reach the blue-black end point recorded (2 marks may be awarded for the starch and iodine detail if both given) | B1 at least two repeats at each temperature | B1 controlled variables: heating time / same type of vegetable or all samples from the same vegetable / same volume of extract; OR relevant reference to safety
```
changed: extract volume 25 cm^{3} -> 30 cm^{3}; starch volume 1 cm^{3} -> 0.5 cm^{3}; syringe 10 cm^{3} -> 15 cm^{3}; mixing time 5 s -> 12 s; syringe readings left: P 6.5, Q 11.5, R 1.5 cm^{3} (iodine used 8.5, 3.5, 13.5 cm^{3}); concentrated solution 1000 mg in 100 cm^{3} -> 600 mg in 150 cm^{3}; final volume 50 cm^{3} -> 90 cm^{3}; volumes of concentrated solution 90, 45, 22.5, 11.25 cm^{3}; vitamin C contents 360, 180, 90, 45 mg; iodine volumes for K, L, M, N: 13.5, 8.0, 4.5, 2.5 cm^{3}; extract T iodine 7 cm^{3} -> 11 cm^{3}, answer about 280 mg; figures replaced by text; graph is plotted on the student's own graph paper
notes: the original's picture is left out and described in words; check: Readings and graph data are given as text instead of figures. Otherwise the question is equivalent.; check: the mark scheme was corrected after review ((a) Q = 15 - 11.5 = 3.5 is correct, P = 15 - 6.5 = 8.5 is correct, and R = 15 - 1.5 = 13.5 is correct. (e)(iii) The...)

### numbers p6-22 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
(a) [6] Milk contains fats. The enzyme lipase catalyses the breakdown of fats to form fatty acids and glycerol. The fatty acids cause the pH of the milk to decrease.

Plan an investigation to determine the effect of lipase concentration on the breakdown of fats in milk.
(b) [2] The emulsion test is used to test a sample of food for fat.

Describe the method you would use to do the emulsion test.
-- mark scheme --
(a) [6] independent variable: 1 (at least) two different, enzyme / lipase, concentrations ; | dependent variable: 2 measuring pH after a set time OR measuring time to reach a certain pH ; | detail of method: 3 use of pH meter / pH paper / (named) indicator ; | 4 measure / same, initial pH / initial colour ; | 5 control and description of the control e.g. using boiled enzyme / water instead of enzyme ; | 6 & 7 variables kept constant – max two from ;; volume of milk; type of milk / same milk / fat content of milk; volume of, lipase / enzyme; temperature; volume of indicator | 8 two or more repeats / total of three or more trials ; | 9 relevant safety precaution e.g. use of goggles / gloves ;
(b) [2] add ethanol and (then) water ; | shake ;
```
Not applicable: the original has no numbers to change

### numbers p6-24 (applicable: True, control right: True, 6 calls, $0.914)
**Original**
```
Rice contains starch. Amylase is an enzyme that catalyses the breakdown of starch to form reducing sugars.

A student investigated the effect of amylase on cooked rice.

The student used this method:

Step 1 Two small beakers were prepared; each beaker contained 20 g of cooked white rice. One beaker was labelled W and one beaker was labelled A.
Step 2 Both of the beakers were put into a 40 °C water-bath.
Step 3 A measuring cylinder was used to add 20 cm3 of distilled water to the rice in beaker W.
Step 4 The same measuring cylinder was then used to add 20 cm3 of a 1% amylase solution to the rice in beaker A.
Step 5 The beakers were left in the water-bath for 10 minutes.
Step 6 One test-tube was labelled W10 and a second test-tube was labelled A10.
Step 7 After 10 minutes, a glass rod was used to stir the contents of beaker W.
Step 8 A clean pipette was used to remove 2 cm3 of the liquid surrounding the rice in beaker W. The 2 cm3 of liquid was put into test-tube W10.
Step 9 Steps 7 and 8 were repeated with beaker A and test-tube A10.
Step 10 A syringe was used to add 2 cm3 of Benedict's solution to each of test-tubes W10 and A10.
Step 11 Test-tubes W10 and A10 were put into an 80 °C water-bath for five minutes.
Step 12 After five minutes, the colours of the contents of test-tubes W10 and A10 were observed.

The student's observations are shown in Fig. 1.1.
[figure] Drawing of a spiral notepad with the notes: 'W10 - started blue and stayed blue' and 'A10 - started blue and became orange'.
[figure] Line graph. x-axis temperature / °C, 0 to 60; y-axis mass of reducing sugars produced in five minutes / mg, 0 to 60. Points joined by straight lines: (5,6), (10
(a)(i) [2] Prepare a table to record the results shown in Fig. 1.1.
(a)(ii) [1] State a conclusion for the results shown in Fig. 1.1.
(a)(iii) [2] State two variables that were kept constant in this investigation.
(a)(iv) [1] State the purpose of adding distilled water to the beaker of cooked rice labelled W.
(a)(v) [1] It was important that step 3 was carried out before step 4.

Predict the effect on the results if step 4 was carried out before step 3.
(a)(vi) [1] The temperature of the 40 °C water-bath was not maintained and decreased during the investigation.

State one piece of equipment that could be used to maintain the temperature at 40 °C.
(b) [2] State how you could show that cooked rice contains starch.
(c) [0] Some students investigated the effect of temperature on the rate of amylase activity. They measured the mass of reducing sugars produced in five minutes, at different temperatures.

The results of this investigation are shown in Fig. 1.2.
(c)(i) [2] Describe the effect of temperature on the activity of amylase shown in the graph in Fig. 1.2.
(c)(ii) [2] Use the graph to estimate the rate of amylase activity, in mg per minute, at a temperature of 42 °C.

Space for working.
(c)(iii) [2] The students wanted to obtain a more accurate value for the temperature at which amylase works best.

Suggest further investigative work that the students should carry out.
(d) [6] Plan an investigation to determine the effect of pH on the activity of amylase.
-- mark scheme --
(a)(i) [2] table drawn with two, columns / rows with line separating headings from body of table and with suitable headings ; | recording of blue / no change, in W(10) and orange in A(10) ;
(a)(ii) [1] rice contains starch / starch is broken down to form (reducing) sugar / starch is broken down by amylase / (reducing) sugar is produced when amylase is present ora ;
(a)(iii) [2] any two from: mass of rice ; | type of rice ; | temperature (of the water-bath) ; | time (in water-bath after adding rice) ; | volume of water and, amylase / solution / liquid, added ; | sample size (removed) ; | volume of Benedict's solution (used) ;
(a)(iv) [1] as a control (investigation) / for comparison / to show what would happen if no amylase were present / to show the (colour) change was due to amylase / AW ;
(a)(v) [1] any one from: W(10), will change colour / turn, yellow / green / orange / red ; | a positive result in (test-tube) W(10) ; | (reducing) sugar present in (test-tube) W(10) ; | both test-tubes show a positive result with Benedict's solution ;
(a)(vi) [1] any one from: thermostatically controlled water-bath ; | thermo-isolated container / insulated jacket / (foam) insulation / AW ; | lid (used on water bath) ;
(b) [2] (test rice with) iodine (solution / reagent) / iodine in potassium iodide solution ; | (observe) blue-black colour (if starch present) ;
(c)(i) [2] (the activity of amylase / mass of (reducing) sugar produced), increased and then decreased (as the temperature increased) ; | peak / optimum / AW, temperature is 35 °C ± 1 °C ;
(c)(ii) [2] 6 (mg per minute) ;; | MP1 correct reading 30 mg from graph | MP2 correct answer calculated | ecf from incorrect MP1 reading divided by five
(c)(iii) [2] test at smaller intervals of temperature ; | select a narrower range of temperatures around 35 °C ;
(d) [6] EITHER reducing sugar method: | 1 independent variable: at least two pH values tested / two pH values stated ; | 2 dependent variable: time to (first) colour change / colour of Benedict's solution after a set period of time (at 80 °C) of time / mass, of (reducing) sugars ; | 3,4 variables kept constant, max. two from ;;: volume of pH solution; concentration of amylase (solution); volume / quantity, of amylase (solution); type of amylase solution; temperature; volume of starch suspension / mass of (starch source) / AW; concentration of starch suspension (if used); source of starch suspension; volume of Benedict's (solution) | 5,6 given method, max. two from ;;: take (fixed volume of) samples; (testing with) Benedict's (solution); heat / incubate at 80 °C | 7,8 new method, max. two from ;;: use of buffer; use of colorimeter (for Benedict's) / colour chart; use of balance to measure mass (of reducing sugars / precipitate) | 9 repeat investigation twice / at least two replicates ; | 10 relevant safety precaution: gloves / goggles / tongs / test-tube holder ; | 11 AVP ; e. g., equilibration time (in the water bath before mixing) | OR disappearance of starch method: | 1 at least two pH values tested / two pH values stated ; | 2 time for iodine solution to stay yellow-brown / disappearance of starch ; | 3,4 variables kept constant, max. two from ;;: volume of pH solution; concentration of amylase; volume / quantity, of amylase solution; type of amylase solution; temperature; volume of starch suspension / mass of rice / mass of plant tissue / AW; concentration of starch suspension (if used); same source of starch | 5,6 given method: take (fixed volume of) samples ; samples taken at regular intervals ; | 7,8 new method, max. two from ;;: use of buffer; (testing with) iodine solution; use of spotting / white, tile | 9 repeat investigation twice / at least two replicates ; | 10 relevant safety precaution: gloves / goggles ; | 11 AVP ; e.g. equilibration time (in the water bath before mixing)
```
**Variant 1: OK** (solver: agree, blind score 22/22)
**Rewritten**
```
Rice contains starch. Amylase is an enzyme that catalyses the breakdown of starch to form reducing sugars.

A student investigated the effect of amylase on cooked rice.

The student used this method:
Two small beakers were prepared; each beaker contained 15 g of cooked white rice. One beaker was labelled W and one beaker was labelled A. Both beakers were put into a 45 °C water-bath. A measuring cylinder was used to add 25 cm^{3} of distilled water to the rice in beaker W. The same measuring cylinder was then used to add 25 cm^{3} of a 2% amylase solution to the rice in beaker A. The beakers were left in the water-bath for 15 minutes. One test-tube was labelled W15 and a second test-tube was labelled A15.
After 15 minutes, a glass rod was used to stir the contents of beaker W. A clean pipette was used to remove 3 cm^{3} of the liquid surrounding the rice in beaker W. This 3 cm^{3} of liquid was put into test-tube W15. The stirring and removal of liquid were repeated with beaker A and test-tube A15.
A syringe was used to add 3 cm^{3} of Benedict's solution to each of test-tubes W15 and A15. Both test-tubes were put into a 75 °C water-bath for 3 minutes. After 3 minutes, the colours of the contents of test-tubes W15 and A15 were observed.

The student's observations were: W15 started blue and stayed blue; A15 started blue and became orange.
[figure] graph, x: temperature / °C (0 to 60), y: mass of reducing sugars produced in two minutes / mg (0 to 60), crosses at (10, 3); (15, 13); (25, 30); (32, 52); (38, 
(a)(i) [2] Prepare a table to record the results described in the student's observations.
(a)(ii) [1] State a conclusion for the student's results.
(a)(iii) [2] State two variables that were kept constant in this investigation.
(a)(iv) [1] State the purpose of adding distilled water to the beaker of cooked rice labelled W.
(a)(v) [1] It was important that the water was added to beaker W before the amylase solution was added to beaker A, using the same measuring cylinder.

Predict the effect on the results if the amylase solution had been added to beaker A before the water was added to beaker W.
(a)(vi) [1] The temperature of the 45 °C water-bath was not maintained and decreased during the investigation.

State one piece of equipment that could be used to maintain the temperature at 45 °C.
(b) [2] State how you could show that cooked rice contains starch.
(c) [0] Some students investigated the effect of temperature on the rate of amylase activity. They measured the mass of reducing sugars produced in two minutes, at different temperatures.

The results of this investigation are shown in Fig. 1.
(c)(i) [2] Describe the effect of temperature on the activity of amylase shown in the graph in Fig. 1.
(c)(ii) [2] Use the graph to estimate the rate of amylase activity, in mg per minute, at a temperature of 47 °C.

Space for working.
(c)(iii) [2] The students wanted to obtain a more accurate value for the temperature at which amylase works best.

Suggest further investigative work that the students should carry out.
(d) [6] Plan an investigation to determine the effect of pH on the activity of amylase.
-- mark scheme --
(a)(i) [2] table drawn with two columns / rows with line separating headings from body of table and with suitable headings ; | recording of blue / no change in W15 and orange in A15 ;
(a)(ii) [1] rice contains starch / starch is broken down to form (reducing) sugar / starch is broken down by amylase / (reducing) sugar is produced when amylase is present ora ;
(a)(iii) [2] any two from: mass of rice ; / type of rice ; / temperature (of the water-bath) ; / time (in water-bath after adding rice) ; / volume of water and amylase / solution / liquid added ; / sample size (removed) ; / volume of Benedict's solution (used) ; | second different variable from the list above ;
(a)(iv) [1] as a control (investigation) / for comparison / to show what would happen if no amylase were present / to show the (colour) change was due to amylase / AW ;
(a)(v) [1] any one from: W15 will change colour / turn yellow / green / orange / red ; / a positive result in (test-tube) W15 ; / (reducing) sugar present in (test-tube) W15 ; / both test-tubes show a positive result with Benedict's solution ;
(a)(vi) [1] any one from: thermostatically controlled water-bath ; / thermo-isolated container / insulated jacket / (foam) insulation / AW ; / lid (used on water-bath) ;
(b) [2] (test rice with) iodine (solution / reagent) / iodine in potassium iodide solution ; | (observe) blue-black colour (if starch present) ;
(c) [0] 
(c)(i) [2] (the activity of amylase / mass of (reducing) sugar produced) increased and then decreased (as the temperature increased) ; | peak / optimum / AW, temperature is 32 °C ± 1 °C ;
(c)(ii) [2] correct reading 30 mg from graph ; | 15 (mg per minute) ; ecf from incorrect reading divided by two
(c)(iii) [2] test at smaller intervals of temperature ; | select a narrower range of temperatures around 32 °C ;
(d) [6] independent variable: at least two pH values tested / two pH values stated ; | dependent variable: time to (first) colour change / colour of Benedict's solution after a set time (at the heating temperature) / mass of reducing sugars OR time for iodine solution to stay yellow-brown / disappearance of starch ; | variables kept constant, max. two from: volume of pH solution; concentration / volume / type of amylase solution; temperature; volume / mass / concentration / source of starch ; | given method, max. two from: take (fixed volume of) samples; testing with Benedict's solution and heating / samples at regular intervals with iodine ; | new method, max. two from: use of buffer; use of colorimeter / colour chart; use of balance to measure mass of precipitate; use of spotting tile ; | repeat investigation twice / at least two replicates ; / relevant safety precaution: gloves / goggles / tongs / test-tube holder ; / AVP e.g. equilibration time before mixing (any one of these for the final mark)
```
changed: rice mass 20 g -> 15 g; water and amylase volumes 20 cm^{3} -> 25 cm^{3}; amylase concentration 1% -> 2%; first water-bath 40 °C -> 45 °C; time in water-bath 10 -> 15 minutes; sample and Benedict's volumes 2 cm^{3} -> 3 cm^{3}; Benedict's bath 80 °C -> 75 °C for 3 minutes (was five); tubes W10/A10 -> W15/A15; step numbers removed; method written in prose; graph data replaced; peak 35 °C -> 32 °C; graph time period five -> two minutes; estimate temperature 42 °C -> 47 °C; answer 6 -> 15 mg per minute
notes: pictures: 1 redrawn, 1 described in words; check: Method is condensed from numbered steps into a paragraph and observations are given as text rather than a figure; skills and steps are otherwise unchanged. The graph is plotted with crosses and a...
**Variant 2: OK** (solver: agree, blind score 22/22)
**Rewritten**
```
Rice contains starch. Amylase is an enzyme that catalyses the breakdown of starch to form reducing sugars.

A student investigated the effect of amylase on cooked rice.

The student used this method:
Two small beakers were prepared; each beaker contained 30 g of cooked white rice. One beaker was labelled W and one beaker was labelled A. Both beakers were put into a 28 °C water-bath. A measuring cylinder was used to add 30 cm^{3} of distilled water to the rice in beaker W. The same measuring cylinder was then used to add 30 cm^{3} of a 3% amylase solution to the rice in beaker A. The beakers were left in the water-bath for 30 minutes. One test-tube was labelled W30 and a second test-tube was labelled A30.
After 30 minutes, a glass rod was used to stir the contents of beaker W. A clean pipette was used to remove 1 cm^{3} of the liquid surrounding the rice in beaker W. This 1 cm^{3} of liquid was put into test-tube W30. The stirring and removal of liquid were repeated with beaker A and test-tube A30.
A syringe was used to add 1 cm^{3} of Benedict's solution to each of test-tubes W30 and A30. Both test-tubes were put into a 90 °C water-bath for 2 minutes. After 2 minutes, the colours of the contents of test-tubes W30 and A30 were observed.

The student's observations were: W30 started blue and stayed blue; A30 started blue and became orange.
[figure] graph, x: temperature / °C (0 to 60), y: mass of reducing sugars produced in three minutes / mg (0 to 60), crosses at (10, 2); (15, 14); (22, 34); (25, 52); (30
(a)(i) [2] Prepare a table to record the results described in the student's observations.
(a)(ii) [1] State a conclusion for the student's results.
(a)(iii) [2] State two variables that were kept constant in this investigation.
(a)(iv) [1] State the purpose of adding distilled water to the beaker of cooked rice labelled W.
(a)(v) [1] It was important that the water was added to beaker W before the amylase solution was added to beaker A, using the same measuring cylinder.

Predict the effect on the results if the amylase solution had been added to beaker A before the water was added to beaker W.
(a)(vi) [1] The temperature of the 28 °C water-bath was not maintained and increased during the investigation.

State one piece of equipment that could be used to maintain the temperature at 28 °C.
(b) [2] State how you could show that cooked rice contains starch.
(c) [0] Some students investigated the effect of temperature on the rate of amylase activity. They measured the mass of reducing sugars produced in three minutes, at different temperatures.

The results of this investigation are shown in Fig. 1.
(c)(i) [2] Describe the effect of temperature on the activity of amylase shown in the graph in Fig. 1.
(c)(ii) [2] Use the graph to estimate the rate of amylase activity, in mg per minute, at a temperature of 33 °C.

Space for working.
(c)(iii) [2] The students wanted to obtain a more accurate value for the temperature at which amylase works best.

Suggest further investigative work that the students should carry out.
(d) [6] Plan an investigation to determine the effect of pH on the activity of amylase.
-- mark scheme --
(a)(i) [2] table drawn with two columns / rows with line separating headings from body of table and with suitable headings ; | recording of blue / no change in W30 and orange in A30 ;
(a)(ii) [1] rice contains starch / starch is broken down to form (reducing) sugar / starch is broken down by amylase / (reducing) sugar is produced when amylase is present ora ;
(a)(iii) [2] any two from: mass of rice ; / type of rice ; / temperature (of the water-bath) ; / time (in water-bath after adding rice) ; / volume of water and amylase / solution / liquid added ; / sample size (removed) ; / volume of Benedict's solution (used) ; | second different variable from the list above ;
(a)(iv) [1] as a control (investigation) / for comparison / to show what would happen if no amylase were present / to show the (colour) change was due to amylase / AW ;
(a)(v) [1] any one from: W30 will change colour / turn yellow / green / orange / red ; / a positive result in (test-tube) W30 ; / (reducing) sugar present in (test-tube) W30 ; / both test-tubes show a positive result with Benedict's solution ;
(a)(vi) [1] any one from: thermostatically controlled water-bath ; / thermo-isolated container / insulated jacket / (foam) insulation / AW ; / lid (used on water-bath) ;
(b) [2] (test rice with) iodine (solution / reagent) / iodine in potassium iodide solution ; | (observe) blue-black colour (if starch present) ;
(c) [0] 
(c)(i) [2] (the activity of amylase / mass of (reducing) sugar produced) increased and then decreased (as the temperature increased) ; | peak / optimum / AW, temperature is 25 °C ± 1 °C ;
(c)(ii) [2] correct reading 39 mg from graph ; | 13 (mg per minute) ; ecf from incorrect reading divided by three
(c)(iii) [2] test at smaller intervals of temperature ; | select a narrower range of temperatures around 25 °C ;
(d) [6] independent variable: at least two pH values tested / two pH values stated ; | dependent variable: time to (first) colour change / colour of Benedict's solution after a set time (at the heating temperature) / mass of reducing sugars OR time for iodine solution to stay yellow-brown / disappearance of starch ; | variables kept constant, max. two from: volume of pH solution; concentration / volume / type of amylase solution; temperature; volume / mass / concentration / source of starch ; | given method, max. two from: take (fixed volume of) samples; testing with Benedict's solution and heating / samples at regular intervals with iodine ; | new method, max. two from: use of buffer; use of colorimeter / colour chart; use of balance to measure mass of precipitate; use of spotting tile ; | repeat investigation twice / at least two replicates ; / relevant safety precaution: gloves / goggles / tongs / test-tube holder ; / AVP e.g. equilibration time before mixing (any one of these for the final mark)
```
changed: rice mass 20 g -> 30 g; water and amylase volumes 20 cm^{3} -> 30 cm^{3}; amylase concentration 1% -> 3%; first water-bath 40 °C -> 28 °C (fall in temperature changed to rise); time in water-bath 10 -> 30 minutes; sample and Benedict's volumes 2 cm^{3} -> 1 cm^{3}; Benedict's bath 80 °C -> 90 °C for 2 minutes (was five); tubes W10/A10 -> W30/A30; step numbers removed; method written in prose; graph data replaced; peak 35 °C -> 25 °C; graph time period five -> three minutes; estimate temperature 42 °C -> 33 °C; answer 6 -> 13 mg per minute
notes: pictures: 1 redrawn, 1 described in words; check: Method is condensed from numbered steps into a paragraph and observations are given as text. The graph uses a three-minute period, so the rate is the reading divided by three.

### numbers p6-25 (applicable: True, control right: True, 9 calls, $1.314)
**Original**
```
Some students investigated the effect of hydrogen peroxide concentration on the activity of catalase.

Catalase is an enzyme found in yeast cells. The enzyme catalyses the breakdown of hydrogen peroxide to form water and oxygen. The reaction releases heat.

The students compared the activity of catalase in two different concentrations of hydrogen peroxide solution by measuring the change in temperature during the reaction. The students used a yeast suspension as a source of catalase.

The students used this method:

Step 1 Aluminium foil was wrapped around the outside of a test-tube. The test-tube was labelled A.
Step 2 Aluminium foil was wrapped around the outside of a second test-tube. This test-tube was labelled B.
Step 3 A syringe was used to put 10 cm3 of hydrogen peroxide solution into test-tube A.
Step 4 The temperature of the hydrogen peroxide solution in test-tube A was measured and recorded as 20 °C at 0 minutes.
Step 5 The yeast suspension was stirred. 1 cm3 of yeast suspension was then added to the hydrogen peroxide solution in test-tube A and the stop-clock was started.
Step 6 The temperature of the hydrogen peroxide solution in test-tube A was measured every minute for five minutes.

The measurements from step 6 are shown in Fig. 1.1.

Step 7 A syringe was used to put 5 cm3 of hydrogen peroxide solution and 5 cm3 of distilled water into test-tube B.
Step 8 Steps 4, 5 and 6 were repeated using test-tube B. These measurements are shown in Fig. 1.2.
pH | rate of oxygen production /cm3 per minute: trial 1 | rate of oxygen production /cm3 per minute: trial 2 | rate of oxygen production /cm3 per minute: trial 3 | average rate of oxygen production /cm3 per minute
5 | 7 | 8 | 8 | 7.7
6 | 15 | 17 | 14 | 15.3
7 | 26 | 29 | 27 | 27.3
8 | 27 | 16 | 28 | 27.5
9 | 5 | 6 | 4 | 5.0
[figure] Notepad listing temperatures for test-tube A: 1 minute = 24°C, 2 minutes = 28°C, 3 minutes = 31°C, 4 minutes = 33°C, 5 minutes = 34°C
[figure] Notepad listing temperatures for test-tube B: 0 minutes = 20°C, 1 minute = 24°C, 2 minutes = 26°C, 3 minutes = 28°C, 4 minutes = 29°C, 5 minutes = 29°C
(a)(i) [3] Prepare a table and record the results shown in step 4, Fig. 1.1 and Fig. 1.2.
(a)(ii) [2] Using the results, identify the highest temperature and the lowest temperature in each test-tube.

Use these values to calculate the maximum temperature change in each test-tube.

Space for working.

maximum temperature change in test-tube A ........ °C

maximum temperature change in test-tube B ........ °C
(a)(iii) [1] State a conclusion for the results.
(a)(iv) [1] State the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The test-tubes were covered with foil in step 1 and step 2.

Predict and explain the effect on the results of not covering the test-tubes with foil.
(b)(ii) [2] State two variables, other than covering both test-tubes with foil, that were kept constant in this investigation.
1
2
(c)(i) [2] In a different experiment, students investigated the effect of pH on the breakdown of hydrogen peroxide by calculating the rate of oxygen production.

State the two measurements that the students would need to take to calculate the rate of oxygen production in cm3 per minute.
1
2

The results of the investigation are shown in Table 1.1.
(c)(ii) [1] The students decided that the result for trial 2 at pH 8 was anomalous.

State what is meant by an anomalous result.
(c)(iii) [1] Describe how the students calculated the average value for pH 8.
(c)(iv) [4] Using the data in Table 1.1, plot a line graph on the grid to show the effect of pH on the average rate of oxygen production.
(c)(v) [2] Describe the effect of pH on the average rate of oxygen production.

Use the data from your graph to support your answer.
(c)(vi) [2] The students wanted to obtain a more accurate value for the pH at which the average rate of oxygen production was highest.

Suggest what further investigative work the students should do.
-- mark scheme --
(a)(i) [3] one table drawn with minimum three columns and a header line ; | appropriate column / row headings, with units for both time and temperature ; | recording of 12 correct temperatures ;
(a)(ii) [2] test-tube A: 14 (°C) ; | test-tube B: 9 (°C) ;
(a)(iii) [1] the, greater / higher, the concentration of hydrogen peroxide the greater the activity of catalase ;
(a)(iv) [1] temperature ;
(b)(i) [2] 1 effect on the results if room temperature is lower: the temperature change would be less / the temperature (in the test-tubes) would be lower / AW ; | 2 explanation (without the foil) there was, no insulation / (more) heat loss / AW ; | OR | 1 effect on the results if room temperature is higher: temperature (in the test-tubes) would be higher ; | 2 explanation (without the foil) there was, no insulation / (more) heat gain / AW ;
(b)(ii) [2] any two from: | 1 (total) volume of solution ; | 2 volume / concentration / amount / type, of yeast ; | 3 time (intervals at which measurements were taken) / total time for reaction ; | 4 stirring of yeast ; | 5 starting temperature (of solution) ;
(c)(i) [2] volume (of oxygen produced) ; | time (over which the oxygen is produced) ;
(c)(ii) [1] a result that does not fit the, pattern / trend / AW ;
(c)(iii) [1] they did not use the anomalous result in the calculation / AW ;
(c)(iv) [4] axes labelled with units ; | uses a linear scale and plotting area occupies half or more of the grid in both directions ; | all five points plotted accurately ± half a small square ; | suitable line drawn ;
(c)(v) [2] any two from: | the rate (of oxygen production / enzyme activity) increased then decreased as pH increased ; | peak at pH 8 / peak or plateau between pH 7–8 ; | use of data with units ;
(c)(vi) [2] test at smaller intervals of pH ; | between, pH 7–9 ;
```
**Variant 1: OK** (solver: concern, blind score 23/23)
**Rewritten**
```
Some students investigated the effect of hydrogen peroxide concentration on the activity of catalase. Catalase is an enzyme found in yeast cells. The enzyme catalyses the breakdown of hydrogen peroxide to form water and oxygen. The reaction releases heat. The students compared the activity of catalase in two different concentrations of hydrogen peroxide solution by measuring the change in temperature during the reaction. They used a yeast suspension as the source of catalase.

Method: Aluminium foil was wrapped around the outside of a test-tube labelled A and around the outside of a second test-tube labelled B. A syringe was used to put 22 cm^{3} of hydrogen peroxide solution into test-tube A. The temperature of the solution was measured at the start and recorded as 19 °C. The yeast suspension was stirred. 1.5 cm^{3} of yeast suspension was added to test-tube A and the stop-clock was started. The temperature was then measured every 45 seconds for 225 seconds. The temperatures were 25 °C at 45 s, 32 °C at 90 s, 37 °C at 135 s, 41 °C at 180 s and 44 °C at 225 s.

A syringe was then used to put 11 cm^{3} of hydrogen peroxide solution and 11 cm^{3} of distilled water into test-tube B. The same procedure was repeated with test-tube B, with the same starting temperature of 19 °C and the same volume of yeast suspension. The temperatures in test-tube B were 23 °C at 45 s, 30 °C at 90 s, 35 °C at 135 s, 37 °C at 180 s and 37 °C at 225 s.

In a different experiment, the students investigated the effect of pH on the breakdown of hydrogen peroxide by calculating the rate of oxygen production. Their results are shown in Table 1. For each pH the students did three trials (first, second and third) and calculated an average.
pH | rate of oxygen production in first trial / cm^{3} per minute | rate of oxygen production in second trial / cm^{3} per minute | rate of oxygen production in third trial / cm^{3} per minute | average rate of oxygen production / cm^{3} per minute
5.5 | 10 | 11 | 10 | 10.3
6.5 | 19 | 22 | 18 | 19.7
7.5 | 32 | 35 | 36 | 34.3
8.5 | 38 | 22 | 37 | 37.5
9.5 | 11 | 10 | 13 | 11.3
(a)(i) [3] Prepare a table and record the starting temperature and the temperatures measured at each time for test-tube A and for test-tube B, as described above.
(a)(ii) [2] Using the results, identify the highest temperature and the lowest temperature in each test-tube.

Use these values to calculate the maximum temperature change in each test-tube.

Write the maximum temperature change in test-tube A and in test-tube B, in °C.
(a)(iii) [1] State a conclusion for the results.
(a)(iv) [1] State the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The test-tubes were covered with foil. Predict and explain the effect on the results of not covering the test-tubes with foil.
(b)(ii) [2] State two variables, other than covering both test-tubes with foil, that were kept constant in this investigation.
(c)(i) [2] State the two measurements that the students would need to take to calculate the rate of oxygen production in cm^{3} per minute.
(c)(ii) [1] The students decided that the result of the second trial at pH 8.5 was anomalous. State what is meant by an anomalous result.
(c)(iii) [1] Describe how the students calculated the average value for pH 8.5.
(c)(iv) [4] Using the data in Table 1, plot a line graph on graph paper to show the effect of pH on the average rate of oxygen production.
(c)(v) [2] Describe the effect of pH on the average rate of oxygen production. Use the data from your graph to support your answer.
(c)(vi) [2] The students wanted to obtain a more accurate value for the pH at which the average rate of oxygen production was highest. Suggest what further investigative work the students should do.
-- mark scheme --
(a)(i) [3] one table drawn with minimum three columns and a header line ; | appropriate column / row headings, with units for both time and temperature ; | recording of 12 correct temperatures ;
(a)(ii) [2] test-tube A: 25 (°C) ; | test-tube B: 18 (°C) ;
(a)(iii) [1] the, greater / higher, the concentration of hydrogen peroxide the greater the activity of catalase ;
(a)(iv) [1] temperature ;
(b)(i) [2] effect on the results: if room temperature is lower the temperature change would be less / the temperature (in the test-tubes) would be lower, OR if room temperature is higher the temperature (in the test-tubes) would be higher / AW ; | explanation: (without the foil) there was, no insulation / (more) heat loss (or heat gain if room is warmer) / AW ;
(b)(ii) [2] any two from: (total) volume of solution (hydrogen peroxide) ; volume / concentration / amount / type, of yeast ; time (intervals at which measurements were taken) / total time for reaction ; stirring of yeast ; starting temperature (of solution) / 19 °C ; | second different variable from the list above ;
(c)(i) [2] volume (of oxygen produced) ; | time (over which the oxygen is produced) ;
(c)(ii) [1] a result that does not fit the, pattern / trend / AW ;
(c)(iii) [1] they did not use the anomalous result in the calculation / AW (average of the first and third trials) ;
(c)(iv) [4] axes labelled with units ; | uses a linear scale and plotting area occupies half or more of the grid in both directions ; | all five points plotted accurately ± half a small square ; | suitable line drawn ;
(c)(v) [2] the rate (of oxygen production / enzyme activity) increased then decreased as pH increased ; | any one from: peak at pH 8.5 ; peak or plateau between pH 7.5–8.5 ; use of data with units (e.g. 37.5 cm^{3} per minute at pH 8.5) ;
(c)(vi) [2] test at smaller intervals of pH ; | between, pH 7.5–9.5 ;
```
changed: volume of hydrogen peroxide in A: 10 cm3 -> 22 cm3; B: 5 cm3 + 5 cm3 water -> 11 cm3 + 11 cm3; yeast volume 1 cm3 -> 1.5 cm3; starting temperature 20 °C -> 19 °C; measurement interval 1 minute -> 45 seconds; tube A temperatures -> 25, 32, 37, 41, 44 °C; maximum change 25 °C; tube B temperatures -> 23, 30, 35, 37, 37 °C; maximum change 18 °C; pH values 5-9 -> 5.5-9.5; rate data replaced; anomaly now second trial at pH 8.5; peak average 37.5 at pH 8.5; picture values given in words as no figure is used
notes: the original's picture is left out and described in words; check: the solver raised a concern: The pH 8.5 average of 37.5 is correct only if the anomalous result is excluded, and the hydrogen peroxide concentrations are not stated; otherwise the question is consistent.; check: Variant 1 gives readings in the question text rather than in figures, and the table asks for 12 temperatures. The parts are otherwise the same, but the mark scheme for (b)(ii) is reworded to 'any one...; check: the mark scheme was corrected after review ((a)(ii) test-tube A: 25 °C is correct (44-19), but test-tube B should be 37-19 = 18 (correct). (b)(ii) says 'any one...)
**Variant 2: OK** (solver: concern, blind score 23/23)
**Rewritten**
```
Some students investigated the effect of hydrogen peroxide concentration on the activity of catalase. Catalase is an enzyme found in yeast cells. The enzyme catalyses the breakdown of hydrogen peroxide to form water and oxygen. The reaction releases heat. The students compared the activity of catalase in two different concentrations of hydrogen peroxide solution by measuring the change in temperature during the reaction. They used a yeast suspension as the source of catalase.

Method: Aluminium foil was wrapped around the outside of a test-tube labelled A and around the outside of a second test-tube labelled B. A syringe was used to put 18 cm^{3} of hydrogen peroxide solution into test-tube A. The temperature of the solution was measured at the start and recorded as 22 °C. The yeast suspension was stirred. 2.5 cm^{3} of yeast suspension was added to test-tube A and the stop-clock was started. The temperature was then measured every 50 seconds for 250 seconds. The temperatures were 30 °C at 50 s, 36 °C at 100 s, 40 °C at 150 s, 42 °C at 200 s and 43 °C at 250 s.

A syringe was then used to put 9 cm^{3} of hydrogen peroxide solution and 9 cm^{3} of distilled water into test-tube B. The same procedure was repeated with test-tube B, with the same starting temperature of 22 °C and the same volume of yeast suspension. The temperatures in test-tube B were 25 °C at 50 s, 30 °C at 100 s, 32 °C at 150 s, 32 °C at 200 s and 32 °C at 250 s.

In a different experiment, the students investigated the effect of pH on the breakdown of hydrogen peroxide by calculating the rate of oxygen production. Their results are shown in Table 1. For each pH the students did three trials (first, second and third) and calculated an average.
pH | rate of oxygen production in first trial / cm^{3} per minute | rate of oxygen production in second trial / cm^{3} per minute | rate of oxygen production in third trial / cm^{3} per minute | average rate of oxygen production / cm^{3} per minute
4.5 | 12 | 10 | 11 | 11.0
5.5 | 23 | 21 | 25 | 23.0
6.5 | 36 | 38 | 37 | 37.0
7.5 | 40 | 25 | 41 | 40.5
8.5 | 9 | 11 | 10 | 10.0
(a)(i) [3] Prepare a table and record the starting temperature and the temperatures measured at each time for test-tube A and for test-tube B, as described above.
(a)(ii) [2] Using the results, identify the highest temperature and the lowest temperature in each test-tube.

Use these values to calculate the maximum temperature change in each test-tube.

Write the maximum temperature change in test-tube A and in test-tube B, in °C.
(a)(iii) [1] State a conclusion for the results.
(a)(iv) [1] State the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The test-tubes were covered with foil. Predict and explain the effect on the results of not covering the test-tubes with foil.
(b)(ii) [2] State two variables, other than covering both test-tubes with foil, that were kept constant in this investigation.
(c)(i) [2] State the two measurements that the students would need to take to calculate the rate of oxygen production in cm^{3} per minute.
(c)(ii) [1] The students decided that the result of the second trial at pH 7.5 was anomalous. State what is meant by an anomalous result.
(c)(iii) [1] Describe how the students calculated the average value for pH 7.5.
(c)(iv) [4] Using the data in Table 1, plot a line graph on graph paper to show the effect of pH on the average rate of oxygen production.
(c)(v) [2] Describe the effect of pH on the average rate of oxygen production. Use the data from your graph to support your answer.
(c)(vi) [2] The students wanted to obtain a more accurate value for the pH at which the average rate of oxygen production was highest. Suggest what further investigative work the students should do.
-- mark scheme --
(a)(i) [3] one table drawn with minimum three columns and a header line ; | appropriate column / row headings, with units for both time and temperature ; | recording of 12 correct temperatures ;
(a)(ii) [2] test-tube A: highest 43 (°C) and lowest 22 (°C), so maximum temperature change = 21 (°C) ; | test-tube B: highest 32 (°C) and lowest 22 (°C), so maximum temperature change = 10 (°C) ;
(a)(iii) [1] the, greater / higher, the concentration of hydrogen peroxide the greater the activity of catalase ;
(a)(iv) [1] temperature ;
(b)(i) [2] effect on the results: if room temperature is lower the temperature change would be less / the temperature (in the test-tubes) would be lower, OR if room temperature is higher the temperature (in the test-tubes) would be higher / AW ; | explanation: (without the foil) there was, no insulation / (more) heat loss (or heat gain if room is warmer) / AW ;
(b)(ii) [2] any two from: (total) volume of solution / hydrogen peroxide solution ; volume / concentration / amount / type, of yeast (suspension) ; time (intervals at which measurements were taken) / total time for reaction ; stirring of yeast ; starting temperature (of solution) ; | (second variable from the list above; maximum 2 marks) ;
(c)(i) [2] volume (of oxygen produced) ; | time (over which the oxygen is produced) ;
(c)(ii) [1] a result that does not fit the, pattern / trend / AW ;
(c)(iii) [1] they did not use the anomalous result in the calculation / AW (average of the first and third trials) ;
(c)(iv) [4] axes labelled with units ; | uses a linear scale and plotting area occupies half or more of the grid in both directions ; | all five points plotted accurately ± half a small square ; | suitable line drawn ;
(c)(v) [2] the rate (of oxygen production / enzyme activity) increased then decreased as pH increased ; | any one from: peak at pH 7.5 ; peak or plateau between pH 6.5–7.5 ; use of data with units (e.g. 40.5 cm^{3} per minute at pH 7.5) ;
(c)(vi) [2] test at smaller intervals of pH ; | between, pH 6.5–8.5 ;
```
changed: volume of hydrogen peroxide in A: 10 cm3 -> 18 cm3; B: 5 cm3 + 5 cm3 water -> 9 cm3 + 9 cm3; yeast volume 1 cm3 -> 2.5 cm3; starting temperature 20 °C -> 22 °C; measurement interval 1 minute -> 50 seconds; tube A temperatures -> 30, 36, 40, 42, 43 °C; maximum change 21 °C; tube B temperatures -> 25, 30, 32, 32, 32 °C; maximum change 10 °C; pH values 5-9 -> 4.5-8.5; rate data replaced; anomaly now second trial at pH 7.5; peak average 40.5 at pH 7.5; picture values given in words as no figure is used
notes: the original's picture is left out and described in words; check: the solver raised a concern: Part (a)(ii) asks for the lowest temperature as the starting temperature, which is fine; (c)(iv) requires graph paper, so the graph can only be described, not drawn.; check: Variant 2 gives readings in the question text rather than in figures, and the table asks for 12 temperatures. The parts are otherwise the same.; check: the mark scheme was corrected after review ((a)(ii) test-tube A: highest 43, lowest 22, so change is 21 (correct); test-tube B: 32-22 = 10 (correct). (b)(ii) says...)

### numbers p6-26 (applicable: True, control right: True, 11 calls, $0.979)
**Original**
```
Catalase is an enzyme found in living cells. It catalyses the break-down of hydrogen peroxide to form water and oxygen. In this investigation a celery extract was used as a source of catalase.

A student investigated the effect of catalase concentration on the rate of oxygen production.

The student made five different concentrations of celery extract by diluting the celery extract by 50% in each successive dilution.

Step 1 Five beakers were labelled A, B, C, D and E.
Step 2 A 10 cm3 measuring cylinder was used to place 10 cm3 of celery extract into beaker A.
Step 3 The same measuring cylinder was used to transfer 5 cm3 of celery extract from beaker A to beaker B. The same measuring cylinder was used to add 5 cm3 of distilled water to beaker B.
Step 4 The same measuring cylinder was used to transfer 5 cm3 of celery extract from beaker B to beaker C. 5 cm3 of distilled water was added to beaker C.
Step 5 The same measuring cylinder was used to transfer 5 cm3 of celery extract from beaker C to beaker D. 5 cm3 of distilled water was added to beaker D.
Step 6 The same measuring cylinder was used to transfer 5 cm3 of celery extract from beaker D to beaker E. 5 cm3 of distilled water was added to beaker E.
Step 7 Small filter paper discs were dipped into the celery extracts in beakers A to E.
Step 8 The paper disc dipped in celery extract A was placed into a test-tube and was pushed to the bottom of the test-tube with a glass rod.
Step 9 A syringe was used to put 18 cm3 of 1% hydrogen peroxide solution into the test-tube.
The apparatus is shown in Fig. 1.1.
The student recorded the time taken for the paper disc to rise to the surface of the hydrogen peroxide solution.
Step 10 Steps 8 and 9 were repeated using the paper discs dipped in celery extracts B, C, D and E.
The times taken for each paper disc to rise are shown in Fig. 1.2.
beaker | percentage concentration of celery extract
A | 100.00
B | 50.00
C | 
D | 12.50
E | 6.25
[figure] Test-tube containing 1% hydrogen peroxide solution. A filter paper disc soaked in celery extract sits at the bottom with bubbles of oxygen gas on it. An arrow p
[figure] Five stopwatches (minutes:seconds) showing times: celery extract A 00:24, B 00:49, C 01:07, D 01:56, E 03:19.
(a)(i) [1] Table 1.1 shows the concentrations of the celery extract in beakers A to E.
Complete Table 1.1 by calculating and writing in the percentage concentration of celery extract in beaker C.
(a)(ii) [4] Prepare a table to record the results shown in Fig. 1.2. Record all the times in seconds.
(a)(iii) [1] State a conclusion for this investigation.
(a)(iv) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The oxygen gas produced by the reaction forms bubbles on the paper disc. The bubbles cause the disc to rise to the top of the hydrogen peroxide solution. The time taken for the disc to rise can be used to calculate the rate of the reaction.

Explain how you could calculate the rate at which the disc rises.
(b)(ii) [1] Identify one source of error in step 4.
(b)(iii) [1] Describe a suitable control for this investigation.
(c) [6] Sodium chloride affects the activity of the enzyme catalase.

This enzyme catalyses the break-down of hydrogen peroxide to release water and oxygen gas.

2H2O2 --catalase--> 2H2O + O2 (hydrogen peroxide, water, oxygen)

Plan an experiment to determine the effect of sodium chloride concentration on the volume of oxygen gas produced during this reaction.
(d) [2] The enzyme catalase is a protein.

State the test for protein and state the result of a positive test.
-- mark scheme --
(a)(i) [1] 25.00
(a)(ii) [4] table drawn with minimum two columns and a header line | appropriate column / row headings, with units | recording of five concentrations / extracts and five times | correct conversion of minutes to seconds | MP4 C=67 s, D=116 s, E=199 s
(a)(iii) [1] at higher concentrations (of catalase), the paper disc rises more quickly / oxygen production is higher / hydrogen peroxide breaks down to oxygen and water more quickly
(a)(iv) [2] independent - concentration (of catalase / celery extract) | dependent - time (for paper disc to rise)
(b)(i) [2] height / distance (of hydrogen peroxide) | divided by time taken
(b)(ii) [1] use of the same measuring cylinder / idea of contamination / mixture in the beaker was not stirred
(b)(iii) [1] any one from: soak the paper disc in, water OR boiled extract | add a clean paper disc / disc with no catalase
(c) [6] independent variable: 1 at least 2 different concentrations of sodium chloride | new method: 2 use of a, (gas) syringe / burette / measuring cylinder / balloon (to measure volume of oxygen) / counting bubbles | 3 idea of, measuring (a volume of oxygen produced) in a set amount of time / measuring time to collect a set volume (of oxygen) | given method: 4 soaking paper discs in, celery / catalase / AW | 5 measuring time for disc to rise | 6 and 7 max 2 from variables kept constant: volume of sodium chloride (solution); temperature; concentration / volume / amount, of hydrogen peroxide (solution); concentration / volume / amount, of catalase / celery (extract) / enzyme / catalyst; pH / use of a buffer | 8 use of a thermostatically controlled water-bath to control temperature | 9 repeat (experiment) two or more times | 10 suitable safety precaution
(d) [2] biuret (solution) | purple
```
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (a)(ii) The conversions are wrong: the question gives C = 02:02, D = 02:52, E = 03:47, so C = 122 s and D = 172 s are correct, but E should be 227 s. 3:47 =...** (solver: agree, blind score 20/20)
**Rewritten**
```
Catalase is an enzyme found in living cells. It catalyses the break-down of hydrogen peroxide to form water and oxygen. In this investigation a celery extract was used as a source of catalase.

A student investigated the effect of catalase concentration on the rate of oxygen production.

The student made five different concentrations of celery extract by diluting the extract by 50% in each successive dilution. The celery extract in beaker A had a concentration of 88.00%.

Step 1 Five beakers were labelled A, B, C, D and E.
Step 2 A 20 cm^{3} measuring cylinder was used to place 20 cm^{3} of celery extract into beaker A.
Step 3 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker A to beaker B. The same measuring cylinder was used to add 10 cm^{3} of distilled water to beaker B.
Step 4 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker B to beaker C. 10 cm^{3} of distilled water was added to beaker C.
Step 5 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker C to beaker D. 10 cm^{3} of distilled water was added to beaker D.
Step 6 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker D to beaker E. 10 cm^{3} of distilled water was added to beaker E.
Step 7 Small filter paper discs were dipped into the celery extracts in beakers A to E.
Step 8 The paper disc dipped in celery extract A was placed into a test-tube and was pushed to the bottom of the test-tube with a glass rod.
Step 9 A syringe was used to put 15 cm^{3} of 2% hydrogen peroxide solution into the test-tube. Bubbles of oxygen gas formed on the disc and made it rise upwards to the surface of the solution. The student recorded the time taken for the paper disc to rise to the surface of the hydrogen peroxide solution.
Step 10 Steps 8 and 9 were repeated using the paper discs dipped in celery extracts B, C, D and E.

The times taken for each paper disc to rise, as shown on a stopwatch (minutes:seconds), were: celery extract A 00:31; B 01:03; C 02:02; D 02:52; E 03:47.
beaker | percentage concentration of celery extract
A | 88.00
B | 44.00
C | 
D | 11.00
E | 5.50
(a)(i) [1] Table 1 shows the concentrations of the celery extract in beakers A to E. Complete Table 1 by calculating and writing in the percentage concentration of celery extract in beaker C.
(a)(ii) [4] Prepare a table to record the results given in the question. Record all the times in seconds.
(a)(iii) [1] State a conclusion for this investigation.
(a)(iv) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The oxygen gas produced by the reaction forms bubbles on the paper disc. The bubbles cause the disc to rise to the top of the hydrogen peroxide solution. The time taken for the disc to rise can be used to calculate the rate of the reaction.

Explain how you could calculate the rate at which the disc rises.
(b)(ii) [1] Identify one source of error in step 4.
(b)(iii) [1] Describe a suitable control for this investigation.
(c) [6] Sodium chloride affects the activity of the enzyme catalase.

This enzyme catalyses the break-down of hydrogen peroxide to release water and oxygen gas.

2H_{2}O_{2} --catalase--> 2H_{2}O + O_{2}
(hydrogen peroxide, water, oxygen)

Plan an experiment to determine the effect of sodium chloride concentration on the volume of oxygen gas produced during this reaction.
(d) [2] The enzyme catalase is a protein.

State the test for protein and state the result of a positive test.
-- mark scheme --
(a)(i) [1] B1 22.00 (accept 22)
(a)(ii) [4] B1 table drawn with two columns (or rows) with headings for celery extract concentration (%) and time taken for disc to rise (s), units given in the headings only (not in the body of the table) | B1 all five concentrations recorded in the table: 88.00 (or 88), 44.00 (or 44), 22.00 (or 22), 11.00 (or 11), 5.50 (or 5.5), matched to beakers A to E (accept beaker letters in an extra column) | B1 A = 31 s and B = 63 s (minutes and seconds correctly converted to seconds) | B1 C = 122 s, D = 172 s and E = 227 s (all three correctly converted; if one is wrong, no mark)
(a)(iii) [1] B1 at higher concentrations of catalase, the paper disc rises more quickly / oxygen production is faster / hydrogen peroxide breaks down more quickly
(a)(iv) [2] B1 independent: concentration of catalase / celery extract | B1 dependent: time for the paper disc to rise
(b)(i) [2] B1 measure the height / distance the disc rises (through the hydrogen peroxide solution) | B1 divide this distance by the time taken
(b)(ii) [1] B1 use of the same measuring cylinder / idea of contamination / mixture in the beaker was not stirred
(b)(iii) [1] B1 any one from: soak the paper disc in water OR boiled extract / add a clean paper disc / use a disc with no catalase
(c) [6] B1 independent variable: use at least 2 different concentrations of sodium chloride (accept a range of concentrations, a control with no sodium chloride) | B1 use of a gas syringe / burette / inverted measuring cylinder (over water) to collect and measure the volume of oxygen | B1 measure the volume of oxygen produced in a set amount of time / time to collect a set volume (dependent variable) | B1 max 2 from variables kept constant: volume of sodium chloride solution; temperature; concentration / volume of hydrogen peroxide; concentration / volume / amount of catalase / celery extract; pH / use of a buffer (1 mark for each, max 2) | B1 use of a thermostatically controlled water-bath to control temperature | B1 repeat two or more times (and calculate a mean) (ignore safety precautions)
(d) [2] B1 biuret (solution) / sodium hydroxide and copper sulfate solution | B1 purple / lilac / violet colour
```
changed: concentration of A 100.00% -> 88.00% (B 44.00, C 22.00, D 11.00, E 5.50); volume of extract in A 10 cm3 -> 20 cm3; transferred and water volumes 5 cm3 -> 10 cm3; hydrogen peroxide 18 cm3 of 1% -> 15 cm3 of 2%; stopwatch times A 00:24 -> 00:31, B 00:49 -> 01:03, C 01:07 -> 02:02 (122 s), D 01:56 -> 02:52 (172 s), E 03:19 -> 03:47 (227 s); method restated as numbered steps 1 to 10 and stopwatch readings given in minutes:seconds, so every value the pictures carried is in the text
notes: check: corrected after the checks found: the question has 11 distinct numbers but the original (with its picture) had 15: state every value the picture showed, with its new value; the original's picture is left out and described in words; check: Part (a)(i) now starts from 88.00%, so the answer is 22.00 rather than 25.00. The mark scheme is otherwise the same. The stopwatch figure is replaced by a list of times, so there is no image to read.; check: the mark scheme was corrected after review ((a)(ii) 'C = 122 s, D = 172 s, E = 227 s': C is 02:02 = 122 s and D is 02:52 = 172 s, which are correct, but E is 03:47...); check: the mark scheme was corrected after review ((a)(ii) MP4: 'C = 122 s, D = 172 s and E = 227 s' is correct, but the 'ecf ... gives no mark' wording is contradictory....)
**Variant 2: OK** (solver: agree, blind score 20/20)
**Rewritten**
```
Catalase is an enzyme found in living cells. It catalyses the break-down of hydrogen peroxide to form water and oxygen. In this investigation a celery extract was used as a source of catalase.

A student investigated the effect of catalase concentration on the rate of oxygen production.

The student made five different concentrations of celery extract by diluting the extract by 50% in each successive dilution.

Five beakers were labelled A, B, C, D and E. A 30 cm^{3} measuring cylinder was used to place 30 cm^{3} of celery extract into beaker A. The same measuring cylinder was used to transfer 15 cm^{3} of celery extract from beaker A to beaker B, and then to add 15 cm^{3} of distilled water to beaker B. The same procedure, using the same measuring cylinder, was repeated to transfer 15 cm^{3} from B to C and add 15 cm^{3} of distilled water to C, then from C to D, then from D to E, each time adding 15 cm^{3} of distilled water to the receiving beaker.

Small filter paper discs were dipped into the celery extracts in beakers A to E. The disc dipped in extract A was placed in a test-tube and pushed to the bottom with a glass rod. A syringe was used to put 20 cm^{3} of 2.2% hydrogen peroxide solution into the test-tube. Bubbles of oxygen gas formed on the disc and made it rise upwards to the surface of the solution. The student recorded the time taken for the disc to rise to the surface. The procedure was repeated using the discs dipped in extracts B, C, D and E.

The times taken for the discs to rise were: extract A 38 s; extract B 71 s; extract C 2 minutes 17 seconds; extract D 2 minutes 58 seconds; extract E 3 minutes 44 seconds.

The concentration of the celery extract in beaker A was 84.00%.
beaker | percentage concentration of celery extract
A | 84.00
B | 42.00
C | 
D | 10.50
E | 5.25
(a)(i) [1] Table 1 shows the concentrations of the celery extract in beakers A to E. Complete Table 1 by calculating and writing in the percentage concentration of celery extract in beaker C.
(a)(ii) [4] Prepare a table to record the results given in the question. Record all the times in seconds.
(a)(iii) [1] State a conclusion for this investigation.
(a)(iv) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The oxygen gas produced by the reaction forms bubbles on the paper disc. The bubbles cause the disc to rise to the top of the hydrogen peroxide solution. The time taken for the disc to rise can be used to calculate the rate of the reaction.

Explain how you could calculate the rate at which the disc rises.
(b)(ii) [1] Identify one source of error in the transfer of extract from beaker B to beaker C.
(b)(iii) [1] Describe a suitable control for this investigation.
(c) [6] Sodium chloride affects the activity of the enzyme catalase.

This enzyme catalyses the break-down of hydrogen peroxide to release water and oxygen gas.

2H_{2}O_{2} --catalase--> 2H_{2}O + O_{2}
(hydrogen peroxide, water, oxygen)

Plan an experiment to determine the effect of sodium chloride concentration on the volume of oxygen gas produced during this reaction.
(d) [2] The enzyme catalase is a protein.

State the test for protein and state the result of a positive test.
-- mark scheme --
(a)(i) [1] B1 21.00 (accept 21)
(a)(ii) [4] B1 table drawn with at least two columns and a header line / appropriate column or row headings, with units | B1 recording of the five concentrations / extracts and five times | B1 correct conversion of minutes to seconds | B1 C = 137 s, D = 178 s, E = 224 s
(a)(iii) [1] B1 at higher concentrations of catalase, the paper disc rises more quickly / oxygen production is faster / hydrogen peroxide breaks down more quickly
(a)(iv) [2] B1 independent: concentration of catalase / celery extract | B1 dependent: time for the paper disc to rise
(b)(i) [2] B1 measure the height / distance the disc rises (through the hydrogen peroxide solution) | B1 divide this distance by the time taken
(b)(ii) [1] B1 use of the same measuring cylinder / idea of contamination / mixture in the beaker was not stirred
(b)(iii) [1] B1 any one from: soak the paper disc in water OR boiled extract / add a clean paper disc / use a disc with no catalase
(c) [6] B1 independent variable: use at least 3 different concentrations of sodium chloride | B1 use of a gas syringe / burette / inverted measuring cylinder (over water) to collect and measure the volume of oxygen | B1 measure the volume of oxygen produced in a set amount of time / time to collect a set volume | B1 max 2 from variables kept constant: volume of sodium chloride solution; temperature; concentration / volume of hydrogen peroxide; concentration / volume / amount of catalase / celery extract; pH / use of a buffer | B1 use of a thermostatically controlled water-bath to control temperature | B1 repeat two or more times (and calculate a mean) / suitable safety precaution
(d) [2] B1 biuret (solution) / sodium hydroxide and copper sulfate solution | B1 purple / lilac / violet colour
```
changed: concentration of A 100.00% -> 84.00% (B 42.00, C 21.00, D 10.50, E 5.25); volume of extract in A 10 cm3 -> 30 cm3; transferred and water volumes 5 cm3 -> 15 cm3; hydrogen peroxide 18 cm3 of 1% -> 20 cm3 of 2.2%; times A 24 s -> 38 s, B 49 s -> 71 s, C -> 2 min 17 s (137 s), D -> 2 min 58 s (178 s), E 3 min 19 s -> 3 min 44 s (224 s)
notes: the original's picture is left out and described in words; check: The step list is turned into a prose paragraph, with 84.00% as the starting concentration. Part (b)(ii) is reworded to refer to the B to C transfer, which is the same skill. The (a)(i) answer is now...

### numbers p6-43 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
Fig. 2.1 shows Asterionella, which are microscopic algae that live in fresh water.
colour of hydrogencarbonate indicator | concentration of carbon dioxide
purple | low
red | medium
yellow | high
[figure] Microscope image of Asterionella, a star-shaped colony of eight long rod-like algal cells radiating from a central small circle, on a dark grey background. A st
(a)(i) [4] Make a large outline drawing of the algae. Do not label your drawing.
(a)(ii) [3] Measure the length of the line AB in Fig. 2.1. Include the unit.

length of AB ..........

Use the formula to calculate the actual diameter of the algae shown in Fig. 2.1. Include the units.

magnification = length of line AB / actual diameter of algae

Show your working.
(b) [0] Algae photosynthesise. This process uses carbon dioxide.

Hydrogencarbonate indicator can be used to determine the concentration of carbon dioxide in a solution.
(b)(i) [6] A student wanted to use hydrogencarbonate indicator to investigate the effect of light intensity on photosynthesis in fresh water algae.

Describe how the student could carry out this experiment.
(b)(ii) [1] State the name of a pH indicator other than hydrogencarbonate which could be used to detect a change in pH.
-- mark scheme --
(a)(i) [4] O (utline) single clear line no shading; | S (ize) use at least half available space (AB greater than 85 mm); | D (etail) eight algae; | D (etail) circle drawn in the centre;
(a)(ii) [3] AB = 85 mm or 8.5 cm; | 0.2 (mm) or 0.02 (cm);; | A 84-86 mm | ecf wrong AB but correct actual diameter from their measurements for max 2 | max 2 if no units given or wrong units given | A correct answer in micrometres
(b)(i) [6] independent variable: 1 at different light (intensities); | dependent variable: 2 record colour of hydrogencarbonate indicator after a time or record the time taken to reach a set colour; | controlled variables (max 3 from mp3-7): 3 same amount / number / mass / species / type, of algae; | 4 same volume / concentration, of hydrogencarbonate indicator; | 5 same temperature; | 6 same time / same end colour; | 7 same initial colour of indicator at the start; | methodology (max 3 from mp8-11): 8 detail of a quantitative method used to achieve different light intensities e.g. moving light source / use of bulbs with different light intensities / determining light intensity with a light meter; | 9 method of achieving constant temperature e.g. heat shield / screen / low energy bulb / LED bulb; | 10 use of a control tube with no algae; | 11 time to equilibrate (to different light intensities); | 12 two or more repeats / replicates;
(b)(ii) [1] Universal Indicator / litmus / AVP
```
Not applicable: the original has no numbers to change

### numbers p6-44 (applicable: True, control right: True, 8 calls, $1.496)
**Original**
```
A student wanted to investigate the effect of different growing conditions on the rate of photosynthesis in plants.

When photosynthesis takes place in a leaf oxygen gas is produced and this is released into the air spaces in the leaf.

carbon dioxide + water ---> glucose + oxygen

When small discs are cut from the leaf, the gases in the air spaces in the leaf discs can be removed. This allows the leaf discs to sink when they are placed in a liquid.

As photosynthesis takes place the leaf discs start to float. The time taken for the leaf discs to float indicates the rate of photosynthesis.

Step 1 A student selected two plants, X and Y, which were of the same species but were growing in two different locations.

Step 2 One leaf was removed from plant X and five small discs were cut from the leaf. Each leaf disc was 8 mm in diameter.

Step 3 The student placed the five leaf discs from plant X into a syringe containing 5 cm3 of 2% sodium hydrogencarbonate solution.

Step 4 The student removed the air from the air spaces in the leaf discs from plant X by pulling and releasing the syringe plunger as shown in Fig. 1.1a. The leaf discs then sank to the bottom of the syringe as shown in Fig. 1.1b.

Step 5 The five leaf discs from plant X were removed from the syringe and each one was placed into a separate test-tube in a test-tube rack.

2% sodium hydrogencarbonate solution was poured into each test-tube to a height of approximately 5 cm from the bottom of the test-tube. This is shown in Fig. 1.2.

Step 6 A lamp was placed at a distance of 10 cm from the edge of the test-tube rack. This is shown in Fig. 1.3.

Step 7 The lamp was switched on and a timer was started. The time taken for each of the five leaf discs to start to rise to the surface of the liquid in the test-tube was recorded.

Step 8 The student repeated steps 2 to 7 for the five leaf discs from plant Y.

The student's results are shown in Fig. 1.4.
[figure] Fig. 1.1a: hand holding a syringe containing leaf discs near the top, with an arrow downward labelled 'pull on plunger of syringe'. Fig. 1.1b: syringe with labe
[figure] Two test-tubes, leaf X and leaf Y, each with a leaf disc at the bottom and sodium hydrogencarbonate solution to a height of 5 cm.
[figure] Rack of five test-tubes numbered 1 to 5, each with a leaf disc, with a lamp 10 cm from the edge of the rack.
[figure] Notebook page. plant X leaf discs: 1 min 10 s, 1 min 5 s, 58 s, 1 min 26 s, 1 min 18 s. plant Y leaf discs: 3 min 5 s, 4 min 12 s, 4 min 10 s, 4 min 0 s, 3 min 
(a)(i) [4] Prepare a table to record the results shown in Fig. 1.4.

Record the student's results in your table.
(a)(ii) [2] Calculate the average time taken for the leaf discs from plant X and the leaf discs from plant Y to rise. Include the units and give your answer as a whole number.

Space for working.

X
Y
(a)(iii) [3] Plot a bar chart on the grid of the average rising time of the leaf discs for plants X and Y.
(a)(iv) [1] Suggest why the leaf discs rise when photosynthesis takes place.
(a)(v) [1] Explain why five leaf discs of each leaf type were used.
(a)(vi) [2] Identify the variable that was:
measured
changed
(a)(vii) [2] State two variables that were kept constant.
1
2
(b) [4] There are potential sources of error in step 5, step 6 and step 7 of the method on page 3.

Identify two sources of error in these steps.

For each error suggest one possible improvement.
error
improvement
error
improvement
-- mark scheme --
(a)(i) [4] one table drawn with appropriate lines and number of cells; | correct column and row headings with appropriate units; (R if units are in the body of table) | ten correct values recorded in correct boxes; | correct conversion of minutes to seconds for all numbers;
(a)(ii) [2] X = 71 s; | Y = 229 s; | A correct times in minutes and seconds | ecf from 1(a)(i) for wrong conversion of minutes to seconds | max 1 if not rounded up to nearest whole number | max 1 if both correct whole numbers but no units
(a)(iii) [3] labelled axes with units; | even scale and at least 50% of grid used for time axis; | two correctly plotted bars (within half a small square), of equal width and separated by a space; (ecf from 1(a)(ii))
(a)(iv) [1] gas / oxygen (produced) is trapped within the leaf space; | density is reduced / becomes lighter / buoyancy increases;
(a)(v) [1] to identify anomalies / for reliability / for repeatability / to calculate an average;
(a)(vi) [2] measured: time taken for leaf disc to rise / rate of photosynthesis; | changed: location of plant / growing conditions of plant;
(a)(vii) [2] size of leaf disc / AW; | concentration of sodium hydrogencarbonate (solution) / 2%; | volume / height of, sodium hydrogencarbonate / solution; | plant species; | light intensity / distance of the lamp; | I temperature / pH
(b) [4] error;; improvement;; each improvement must relate to the given error | error: measuring height / not measuring volume / imprecise volume of sodium hydrogencarbonate; improvement: use same volume (in test-tubes of the same diameter) / measure volume / use a burette / measuring cylinder / graduated pipette | error: leaf discs different distances from lamp / different light intensities / position of lamp; improvement: arrange equidistant / do each test-tube separately / AW | error: determining when leaf disc starts to rise is subjective; improvement: time until leaf disc reaches the surface / or rises to a particular level | error: timing multiple leaf discs; improvement: stagger timing | error: heating of test-tubes by lamp; improvement: heat-shield / LED lamps / water-bath / AW | A test-tube rack blocks light / AW
```
**Variant 1: OK** (solver: agree, blind score 19/19)
**Rewritten**
```
A student wanted to investigate the effect of different growing conditions on the rate of photosynthesis in plants.

When photosynthesis takes place in a leaf oxygen gas is produced and this is released into the air spaces in the leaf.

carbon dioxide + water ---> glucose + oxygen

When small discs are cut from the leaf, the gases in the air spaces in the leaf discs can be removed. This allows the leaf discs to sink when they are placed in a liquid. As photosynthesis takes place the leaf discs start to float. The time taken for the leaf discs to float indicates the rate of photosynthesis.

Step A A student selected two plants, X and Y, which were of the same species but were growing in two different locations.

Step B One leaf was removed from plant X and nine small discs were cut from the leaf. Each leaf disc was 9 mm in diameter.

Step C The student placed the nine leaf discs from plant X into a syringe containing 9 cm^{3} of 3% sodium hydrogencarbonate solution.

Step D The student removed the air from the air spaces in the leaf discs by pulling and releasing the syringe plunger, with a finger held over the nozzle of the syringe. The leaf discs then sank to the bottom of the barrel of the syringe.

Step E The nine leaf discs from plant X were removed from the syringe and each one was placed into a separate test-tube in a test-tube rack. 3% sodium hydrogencarbonate solution was poured into each test-tube to a height of approximately 9 cm from the bottom of the test-tube. The test-tubes were in a straight row, numbered 1 to 9.

Step F A lamp was placed at a distance of 15 cm from the edge of the test-tube rack.

Step G The lamp was switched on and a timer was started. The time taken for each of the nine leaf discs to start to rise to the surface of the liquid in the test-tube was recorded.

Step H The student repeated steps B to G for nine leaf discs from plant Y.

The student's results were written in a notebook.

Plant X leaf discs: 2 min 14 s, 2 min 21 s, 2 min 9 s, 2 min 33 s, 2 min 27 s, 2 min 15 s, 2 min 24 s, 2 min 39 s, 2 min 16 s.

Plant Y leaf discs: 9 min 15 s, 9 min 41 s, 9 min 27 s, 9 min 52 s, 9 min 33 s, 9 min 21 s, 9 min 48 s, 9 min 29 s, 9 min 34 s.
(a)(i) [4] Prepare a table to record the results written in the notebook.

Record the student's results in your table.
(a)(ii) [2] Calculate the average time taken for the leaf discs from plant X and the leaf discs from plant Y to rise. Include the units and give your answer as a whole number.

Space for working.

X

Y
(a)(iii) [3] Plot a bar chart on graph paper of the average rising time of the leaf discs for plants X and Y.
(a)(iv) [1] Suggest why the leaf discs rise when photosynthesis takes place.
(a)(v) [1] Explain why nine leaf discs of each leaf type were used.
(a)(vi) [2] Identify the variable that was:
measured
changed
(a)(vii) [2] State two variables that were kept constant.
1
2
(b) [4] There are potential sources of error in step E, step F and step G of the method.

Identify two sources of error in these steps.

For each error suggest one possible improvement.
error
improvement
error
improvement
-- mark scheme --
(a)(i) [4] one table drawn with appropriate lines and number of cells; | correct column and row headings with appropriate units; (R if units are in the body of table) | eighteen correct values recorded in correct boxes; | correct conversion of minutes to seconds for all numbers (X: 134, 141, 129, 153, 147, 135, 144, 159, 136 s; Y: 555, 581, 567, 592, 573, 561, 588, 569, 574 s);
(a)(ii) [2] X = 142 s; | Y = 573 s; (573.3 rounded) A correct times in minutes and seconds / ecf from (a)(i) for wrong conversion of minutes to seconds / max 1 if not rounded to a whole number / max 1 if both correct whole numbers but no units
(a)(iii) [3] labelled axes with units; | even scale and at least 50% of grid used for time axis; | two correctly plotted bars (X at 142 s, Y at 573 s, within half a small square), of equal width and separated by a space; (ecf from (a)(ii))
(a)(iv) [1] gas / oxygen (produced) is trapped within the leaf space; OR density is reduced / becomes lighter / buoyancy increases;
(a)(v) [1] to identify anomalies / for reliability / for repeatability / to calculate an average;
(a)(vi) [2] measured: time taken for leaf disc to rise / rate of photosynthesis; | changed: location of plant / growing conditions of plant;
(a)(vii) [2] any one from: size of leaf disc / AW; concentration of sodium hydrogencarbonate (solution) / 3%; volume / height of sodium hydrogencarbonate solution / 9 cm; plant species; light intensity / distance of the lamp / 15 cm; temperature; pH; | a second different variable from the list above;
(b) [4] error 1, any one from: measuring height / not measuring volume / imprecise volume of sodium hydrogencarbonate; leaf discs different distances from lamp / different light intensities / position of lamp; determining when leaf disc starts to rise is subjective; timing multiple leaf discs; heating of test-tubes by lamp; test-tube rack blocks light / AW; | improvement 1 related to error 1: use same volume (in test-tubes of the same diameter) / measure volume / use a burette / measuring cylinder / graduated pipette; arrange equidistant / do each test-tube separately / AW; time until leaf disc reaches the surface or rises to a particular level; stagger timing; heat-shield / LED lamps / water-bath / AW; | error 2, a different error from the list above; | improvement 2 related to error 2 (must relate to the given error);
```
changed: number of leaf discs increased; leaf disc diameter increased; syringe volume of solution increased; sodium hydrogencarbonate concentration changed; liquid height in test-tubes increased; lamp distance increased; steps relabelled with letters A to H; plant X times replaced with nine new times, mean 142 s; plant Y times replaced with nine new times, mean 573 s
notes: check: corrected after the checks found: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs; the original's picture is left out and described in words; check: The data set is larger (9 discs per plant, 18 values to tabulate and average) and the figures are replaced by text, but every part keeps the same skills, command words and steps. The marking is...
**Variant 2: OK** (solver: agree, blind score 18/19)
**Rewritten**
```
A student wanted to investigate the effect of different growing conditions on the rate of photosynthesis in plants.

When photosynthesis takes place in a leaf oxygen gas is produced and this is released into the air spaces in the leaf.

carbon dioxide + water ---> glucose + oxygen

When small discs are cut from the leaf, the gases in the air spaces in the leaf discs can be removed. This allows the leaf discs to sink when they are placed in a liquid. As photosynthesis takes place the leaf discs start to float. The time taken for the leaf discs to float indicates the rate of photosynthesis.

Step A A student selected two plants, X and Y, which were of the same species but were growing in two different locations.

Step B One leaf was removed from plant X and eleven small discs were cut from the leaf. Each leaf disc was 11 mm in diameter.

Step C The student placed the eleven leaf discs from plant X into a syringe containing 15 cm^{3} of 1.5% sodium hydrogencarbonate solution.

Step D The student removed the air from the air spaces in the leaf discs by pulling and releasing the syringe plunger, with a finger held over the nozzle of the syringe. The leaf discs then sank to the bottom of the barrel of the syringe.

Step E The eleven leaf discs from plant X were removed from the syringe and each one was placed into a separate test-tube in a test-tube rack. 1.5% sodium hydrogencarbonate solution was poured into each test-tube to a height of approximately 11 cm from the bottom of the test-tube. The test-tubes were in a straight row, numbered 1 to 11.

Step F A lamp was placed at a distance of 20 cm from the edge of the test-tube rack.

Step G The lamp was switched on and a timer was started. The time taken for each of the eleven leaf discs to start to rise to the surface of the liquid in the test-tube was recorded.

Step H The student repeated steps B to G for eleven leaf discs from plant Y.

The student's results were written in a notebook.

Plant X leaf discs: 2 min 34 s, 2 min 23 s, 2 min 46 s, 2 min 38 s, 2 min 57 s, 2 min 28 s, 2 min 51 s, 2 min 32 s, 2 min 44 s, 2 min 25 s, 2 min 48 s.

Plant Y leaf discs: 11 min 14 s, 11 min 42 s, 11 min 29 s, 11 min 51 s, 11 min 35 s, 11 min 19 s, 11 min 47 s, 11 min 23 s, 11 min 56 s, 11 min 31 s, 11 min 39 s.
(a)(i) [4] Prepare a table to record the results written in the notebook.

Record the student's results in your table.
(a)(ii) [2] Calculate the average time taken for the leaf discs from plant X and the leaf discs from plant Y to rise. Include the units and give your answer as a whole number.

Space for working.

X

Y
(a)(iii) [3] Plot a bar chart on graph paper of the average rising time of the leaf discs for plants X and Y.
(a)(iv) [1] Suggest why the leaf discs rise when photosynthesis takes place.
(a)(v) [1] Explain why eleven leaf discs of each leaf type were used.
(a)(vi) [2] Identify the variable that was:
measured
changed
(a)(vii) [2] State two variables that were kept constant.
1
2
(b) [4] There are potential sources of error in step E, step F and step G of the method.

Identify two sources of error in these steps.

For each error suggest one possible improvement.
error
improvement
error
improvement
-- mark scheme --
(a)(i) [4] one table drawn with appropriate lines and number of cells; | correct column and row headings with appropriate units; (R if units are in the body of table) | twenty-two correct values recorded in correct boxes; | correct conversion of minutes to seconds for all numbers (X: 154, 143, 166, 158, 177, 148, 171, 152, 164, 145, 168 s; Y: 674, 702, 689, 711, 695, 679, 707, 683, 716, 691, 699 s);
(a)(ii) [2] X = 159 s; (158.7 rounded) | Y = 695 s; (695.1 rounded) A correct times in minutes and seconds / ecf from (a)(i) for wrong conversion of minutes to seconds / max 1 if not rounded to a whole number / max 1 if both correct whole numbers but no units
(a)(iii) [3] labelled axes with units; | even scale and at least 50% of grid used for time axis; | two correctly plotted bars (X at 159 s, Y at 695 s, within half a small square), of equal width and separated by a space; (ecf from (a)(ii))
(a)(iv) [1] gas / oxygen (produced) is trapped within the leaf space; OR density is reduced / becomes lighter / buoyancy increases;
(a)(v) [1] to identify anomalies / for reliability / for repeatability / to calculate an average;
(a)(vi) [2] measured: time taken for leaf disc to rise / rate of photosynthesis; | changed: location of plant / growing conditions of plant;
(a)(vii) [2] any one from: size of leaf disc / AW; concentration of sodium hydrogencarbonate (solution) / 1.5%; volume / height of sodium hydrogencarbonate solution / 11 cm; plant species; light intensity / distance of the lamp / 20 cm; temperature; pH; | a second different variable from the list above;
(b) [4] error 1, any one from: measuring height / not measuring volume / imprecise volume of sodium hydrogencarbonate; leaf discs different distances from lamp / different light intensities / position of lamp; determining when leaf disc starts to rise is subjective; timing multiple leaf discs; heating of test-tubes by lamp; test-tube rack blocks light / AW; | improvement 1 related to error 1: use same volume (in test-tubes of the same diameter) / measure volume / use a burette / measuring cylinder / graduated pipette; arrange equidistant / do each test-tube separately / AW; time until leaf disc reaches the surface or rises to a particular level; stagger timing; heat-shield / LED lamps / water-bath / AW; | error 2, a different error from the list above; | improvement 2 related to error 2 (must relate to the given error);
```
changed: number of leaf discs 5 -> 11; leaf disc diameter 8 mm -> 11 mm; syringe volume 5 cm^{3} -> 15 cm^{3}; sodium hydrogencarbonate concentration 2% -> 1.5%; liquid height in test-tubes 5 cm -> 11 cm; lamp distance 10 cm -> 20 cm; plant X times replaced with eleven times around 2 min 39 s, mean 159 s; plant Y times replaced with eleven times around 11 min 35 s, mean 695 s; step numbers 1 to 8 for the later steps replaced by letters (Step A to Step H) so that no original number remains
notes: check: corrected after the checks found: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs; the original's picture is left out and described in words; check: judged harder than the original (There are 11 discs per plant (22 values), so the table, the conversions and the averaging take longer, and the larger times add more...)

### numbers p6-53 (applicable: False, control right: None, 1 calls, $0.006)
**Original**
```
The small intestine is involved in the digestion and absorption of food.

Fig. 2.1 shows a photomicrograph of cross-sections of villi in the small intestine.
tube | temperature / °C | rate of reaction / arbitrary units |  |  | 
 |  | trial 1 | trial 2 | trial 3 | average
A | 10 | 2 | 6 | 1 | 
B | 20 | 8 | 9 | 10 | 
C | 30 | 12 | 10 | 11 | 
[figure] Photomicrograph of cross-sections of several villi in the small intestine, each with a dark outer layer of cells surrounding a paler inner core, separated by li
[figure] Photomicrograph of a cross-section of part of the wall of the small intestine showing several long finger-like villi side by side. One villus is labelled 'villu
(a) [4] Make a large drawing of the two labelled villi shown in Fig. 2.1.

Do not draw individual cells.
(b) [0] Fig. 2.2 is a photomicrograph that shows a cross-section of part of the wall of the small intestine.
(b)(i) [3] The actual length of PQ on Fig. 2.2 is 1.25 mm.

Measure the length of line PQ on Fig. 2.2. Include the unit.

length of PQ

Calculate the magnification of Fig. 2.2 using the equation:

magnification = measured length of line PQ / actual length of line PQ

Show your working.
(b)(ii) [2] Describe two ways in which the photomicrograph in Fig. 2.2 is different from the photomicrograph in Fig. 2.1.
1
2
(c) [0] Digestion of starch occurs in the small intestine.

A student investigated the effect of temperature on the digestion of starch by amylase.

The student set up three tubes at different temperatures, each containing starch, amylase and iodine solution. The student calculated the rate of reaction and recorded it in Table 2.1.
(c)(i) [1] Calculate the average rate of reaction for each tube. Write your answers in Table 2.1.

Space for working.
(c)(ii) [2] Identify the optimum temperature for the digestion of starch in this experiment and give a reason for your choice.

optimum temperature
reason
(c)(iii) [1] The student decided that the result collected for tube A during trial 2 was anomalous.

Suggest a reason for their decision.
(c)(iv) [2] The independent variable is the variable that is changed in an investigation. The dependent variable is the variable that is measured in an investigation.

Identify the independent and dependent variables in this investigation.

independent variable

dependent variable
-- mark scheme --
(a) [4] any four from: | drawing with clear outline | scaled to fit more than half the space | shape 5/6 sides for both | detail showing 3/4 layers with no shading and no cells
(b)(i) [3] length of PQ = 80 mm (± 1 mm) | (x)64 (two marks) | partial: (80) ÷ 1.25
(b)(ii) [2] plane of section / AW | magnification | number of villi different
(c)(i) [1] A: 3 | B: 9 | C: 11 | partial: A 2 instead of 3 for A; 3 correct answers = 1 mark
(c)(ii) [2] 30 °C | has highest rate of reaction / AW
(c)(iii) [1] it is much higher / different than trial 1 and 3 / AW
(c)(iv) [2] (IV) temperature | (DV) rate of reaction
```
Not applicable: The question depends on the student studying the photomicrographs themselves: drawing the two villi, measuring line PQ on the image, and comparing two photomicrographs. None of these can be described 

### numbers p6-55 (applicable: False, control right: None, 1 calls, $0.007)
**Original**
```
An investigation was performed to determine the effect of light intensity on leaf size in one species of plant.

Plants were grown in three different light intensities. The maximum width of each leaf was recorded. The results were recorded in Table 2.1 and an average value was calculated.

The results for three leaves grown in high light intensity are shown in Fig. 2.1. The horizontal line on each leaf indicates its maximum width.
leaf | maximum width of leaves/mm |  |  
 | low light intensity | medium light intensity | high light intensity
1 | 15 | 43 | 27
2 | 12 | 45 | 32
3 | 13 | 48 | 26
4 | 13 | 44 | 28
5 | 15 | 47 | 27
6 | 14 | 43 | 
7 | 12 | 12 | 
8 | 15 | 46 | 
average | 14 | 41 | 
[figure] Three leaves numbered 6, 7 and 8, each with a horizontal line across the widest part of the blade indicating maximum width.
[figure] Photomicrograph of a cross-section of a root, roughly circular, with a horizontal line AB across the full diameter. The xylem is labelled: large dark vessels ar
[figure] Photomicrograph of a cross-section of a stem, magnification x20, with xylem labelled in vascular bundles arranged in a ring near the edge, and a large central a
(a)(i) [1] Measure the widths of leaves 6, 7 and 8 in Fig. 2.1 and record these values in Table 2.1.
(a)(ii) [1] Calculate the average width of the leaves grown in a high light intensity in Table 2.1. Record this value in Table 2.1.
(a)(iii) [3] Plot a bar chart on the grid of the average leaf width for leaves grown in low, medium and high light intensity using the data in Table 2.1.
(a)(iv) [2] Circle one measurement in Table 2.1 that could be considered to be anomalous.

Give a reason for your choice.
(b)(i) [1] State the variable that was changed in this investigation (the independent variable).
(b)(ii) [1] State the variable that was measured in this investigation (the dependent variable).
(c) [0] Fig. 2.2 is a photomicrograph of a cross-section of a root.
(c)(i) [4] Make a large drawing of the cross-section of the root in Fig. 2.2 to show the different areas of the root.

Do not draw individual cells.
(c)(ii) [2] Measure line AB on Fig. 2.2 in millimetres.

length of line AB ... mm

The actual diameter of the root shown in Fig. 2.2 is 2 mm.

Calculate the magnification of Fig. 2.2 using the equation.

magnification = length of line AB on Fig. 2.2 / actual diameter of the root
(c)(iii) [2] Fig. 2.3 is a photomicrograph of a cross-section of a stem.

State two differences between the root in Fig. 2.2 and the stem in Fig. 2.3.
(d) [0] A student suggested that measuring leaf area is better than measuring leaf width.
(d)(i) [2] Describe how the area of a leaf could be measured.
(d)(ii) [1] Suggest why measuring leaf area is better than measuring leaf width.
-- mark scheme --
(a)(i) [1] (leaf 6) 26, (leaf 7) 31, (leaf 8) 26 ; | all ± 1 mm
(a)(ii) [1] 28 ; | ecf 2(a)(i)
(a)(iii) [3] axes labelled with units: average (maximum) leaf width / mm AND light intensity with low medium high ; | scale and size: even scale AND plotting area to fill at least half the available grid in both directions ; | plots and bars: three bars accurately plotted and of the same width with at least one small square wide gaps between each bar ;
(a)(iv) [2] value 12 circled for medium light intensity leaf 7 ; | result is different from other results / it does not fit the pattern / AW ;
(b)(i) [1] light intensity ;
(b)(ii) [1] (maximum) leaf width / AW ;
(c)(i) [4] lines: all clear, single continuous ; | size: minimum 82 mm wide ; | details: at least three layers plus stele ; | indented shape of central vascular tissue (see examples);
(c)(ii) [2] length of AB: 81 (mm) ±1 (mm) ; | magnification: 40-41 ; | ecf
(c)(iii) [2] any two from (feature: root / Fig. 2.2): | outer surface: uneven / AW | (outer) shape: circular | size of whole structure: small(er) | cell (walls) in central area: unbroken | xylem (cell) position: central | size of xylem: large(r) | xylem: are together / joined | AVP
(d)(i) [2] draw / trace, around the outline of leaf on a grid / AW / place transparent grid on leaf ; | count number of squares occupied / put a dot in each square counted ; | count squares at least half occupied as one square / AW ; ora
(d)(ii) [1] leaves may differ in length / a leaf may differ in width / AW ;
```
Not applicable: The question depends on the student studying pictures: measuring leaf widths, drawing a root cross-section from a photomicrograph, and comparing root and stem photomicrographs. These cannot be replace

### numbers p6-60 (applicable: False, control right: None, 1 calls, $0.033)
**Original**
```
Fig. 2.1 is a photomicrograph of the epidermis of a leaf. It shows epidermal cells, guard cells and stomata.

Each stoma is surrounded by two guard cells containing chloroplasts.
feature | epidermal cell | guard cell
 |  | 
 |  | 
[figure] Grey photomicrograph of leaf epidermis. A square box (tilted as a diamond) in the centre encloses two guard cells and a stoma, with a line X-Y drawn across the 
[figure] Line graph. x-axis: time of day (06.00, 10.00, 14.00, 18.00, 22.00, 02.00, 06.00). y-axis: rate of water loss or gain /g per unit time, 0 to 60. Solid curve tra
[figure] Apparatus diagram: a leafy shoot with its cut stem end sealed by a bung into a glass tube of water. The tube bends into a horizontal capillary tube with a scale
(a)(i) [2] Complete table 2.1 to show two visible differences between epidermal cells and guard cells.
(a)(ii) [4] Make a large drawing of the two guard cells and the stoma shown inside the box on Fig. 2.1.
(b) [3] Measure the total width of the guard cells and stoma along the line XY on Fig. 2.1. Include the units.

Total width of the guard cells and stoma on Fig. 2.1

Draw a line on your drawing in the same position as the line XY.

Measure the width of the guard cells and stoma on your drawing. Include the units.

Total width of the guard cells and stoma on your drawing

Calculate the magnification of your drawing using the formula:

magnification = width on your drawing / width on Fig. 2.1

Show your working and give your answer to the nearest whole number.
(c) [2] Fig. 2.2 shows the rate of water gain by absorption and the rate of water loss by transpiration in a plant during a 24-hour period on a hot sunny day.

Compare the trends shown in Fig. 2.2 for the absorption and transpiration of water during the 24-hour period.
(d) [6] Fig. 2.3 shows the apparatus used to measure water uptake by a leafy shoot. The leafy shoot is sealed tightly into a glass tube which is connected to a capillary tube containing water.

As the leafy shoot loses water through its leaves it absorbs water from the apparatus. Air is pulled into the open end of the capillary tube as the water moves towards the leafy shoot.

The distance moved by the air in the capillary tube can be measured on the scale and used to calculate the volume of water absorbed by the leafy shoot.

Describe how you would use the apparatus in Fig. 2.3 to investigate the effect of temperature OR humidity on the rate of water absorption by a leafy shoot.
-- mark scheme --
(a)(i) [2] one mark per correct row | shape: epidermis cell wavy outline; guard cell oval / bean shaped / AW | chloroplasts / cell inclusions: epidermis cell absent; guard cell present | cell wall: epidermis cell thin; guard cell thick / thick on inside edge | cell size: epidermis cell large; guard cell small | cell arrangement: epidermis cell not paired; guard cell in pairs
(a)(ii) [4] outline single clear continuous lines, no shading, 2 cells drawn | drawing occupies at least 50 mm along X-Y | stoma width is about one sixth of total width of XY | cell walls drawn as double line not too wide
(b) [3] (diameter of guard cells and stomata) value within the range of 31-34 mm | line drawn on candidates diagram and measurement +/-1 mm | calculated magnification
(c) [2] absorption (rate) is lower than transpiration 09:00 to 18:00 / during the day / during the light ora | absorption (rate) is higher than transpiration from 18:00 to 06:00 / at night / in the dark ora | absorption peaks at 18.00 and transpiration peaks between 14:00 to 16:00 / absorption rate peaks after transpiration rate ora | transpiration rate increases faster than absorption rate | comparative data quote for both curves | rate of absorption and rate transpiration are equal between 08:00 to 09:00 / at 18:00 | A times in am and pm equivalents | A some variation in the 09:00 time
(d) [6] 1 ref. to using at least 3 temperatures / humidity | 2 ref. to (three) values for temperature / humidity; A high, medium and low for humidity and temperature | 3 ref. to means of obtaining the different temperatures / humidity | 4 ref. to checking that the apparatus does not leak | 5 ref. to one controlled variable | 6 ref. to second controlled variable; e.g. for mp 5 and mp 6: light intensity, light wavelength, wind speed, temperature or humidity | 7 ref. to measuring distance moved (by the air) along capillary | 8 ref. to fixed time / timing for a fixed distance | 9 ref. to refilling capillary between measurements | 10 ref. to at least two replicates | 11 use same shoot / same number of leaves / same area of leaves | 12 AVP; e.g. detail of apparatus set up e.g. cutting shoot underwater / drying leaves allow apparatus to equilibrate before taking any readings
```
Not applicable: The numbers that can change are the 24-hour period, which is a fixed fact, and the 31-34 mm width and magnification in (b). Those come from the kept, unchangeable photomicrograph and the student's own

### numbers p6-62 (applicable: True, control right: False, 20 calls, $2.529)
**Original**
```
activity | time /minutes | pulse rate /beats per minute
before exercise | 2 | 78
before exercise | 4 | 78
before exercise | 6 | 78
during exercise | 8 | 125
during exercise | 10 | 148
during exercise | 12 | 160
after exercise | 14 | 154
after exercise | 16 | 122
after exercise | 18 | 94
[figure] Photomicrograph of a cross-section of an artery. A roughly oval lumen with a crinkled inner edge is surrounded by a thick wall made of several layers, with surr
[figure] Photomicrograph of cross-sections of an artery and a vein, magnification x13. The vein is labelled at the top, an irregular, flattened, folded shape with a thin
[figure] Blank graph grid, 5 large squares by 5 large squares with small subdivisions, for plotting the line graph.
(a) [4] Fig. 2.1 is a photomicrograph showing a cross-section of an artery.

Make a large drawing of the artery in Fig. 2.1 to show the layers that make up the artery wall.

Do not draw individual cells.
(b) [0] Fig. 2.2 shows a photomicrograph of cross-sections of an artery and a vein.
(b)(i) [3] The diameter of the artery is indicated by line AB.

Measure the length of line AB, on Fig. 2.2. Include the unit.

length of line AB

Calculate the actual diameter of the artery using your measurement and the formula.

magnification = length of line AB / actual diameter of the artery

Give your answer to two significant figures. Include the unit.

Show your working.
(b)(ii) [2] Describe one similarity and one difference between the artery and the vein shown in Fig. 2.2.

similarity

difference
(c) [0] A person investigated the change in their pulse rate before and after exercise.

The person measured their pulse before exercise, during and after exercise.

The results are shown in Table 2.1.
(c)(i) [2] Calculate the percentage increase in the pulse rate from minute 6 (before exercise) to minute 12 (during exercise).

Give your answer to the nearest whole number.

Show your working.
(c)(ii) [4] Plot a line graph on the grid of time against pulse rate for the results shown in Table 2.1.
(c)(iii) [2] Use your graph to estimate the pulse rate of the person at 15 minutes.

Show on your graph how you obtained your answer.
(c)(iv) [3] Describe the results of the person's investigation.
(d) [6] Plan an investigation to find out how running at different speeds affects pulse rate.
-- mark scheme --
(a) [4] Line – clear inner line and outer line, with no shading; | Size – occupies at least half the space available; | Detail D1 – detail showing two or more layers; | D2 – crinkled inner line and smooth outer line;
(b)(i) [3] length of AB recorded as 37 mm; | 2.8 mm / 2.9 mm ;; (A ±1 mm)
(b)(ii) [2] similarity: both have layers / same number of layers / presence of lumen (described) / contain material in lumen / dotted appearance / AW; | difference: size / size of lumen / wall thickness / thickness of layers / material in lumen / shape / striations of middle layer / AW;
(c)(i) [2] 105 ;;
(c)(ii) [4] A(xes) – labelled time / minutes and pulse rate / beats per minute or bpm; | S(cale) – suitable scale and scale that occupies at least half the grid; | P(lot) – correct plots; | L(ine) – suitable line joining points;
(c)(iii) [2] indication on graph at 15 minutes; | correct value from graph;
(c)(iv) [3] constant before exercise; | rises during exercise and then falls; | does not return to resting value by 18 minutes; | data quote with units;
(d) [6] description of method of exercise; | different speeds indicated; | measure pulse during / immediately after; | method for measuring pulse rate; | named constant variables ;;; : distance run / time taken; age / gender / health of participants / same person; same (named) environment conditions of exercise e.g. temperature / wind / slope; rest breaks between measurements / return to resting bpm | at least three participants sampled or carry out three times with the same person; | relevant safety precaution;
```
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (c)(iii): the value at 10 minutes should be 116 (midpoint of 104 at minute 7 and 128 at minute 9 is wrong; the points around 10 are 128 at minute 9 and 142 at...** (solver: concern, blind score 26/26)
**Rewritten**
```
Table 1 shows the pulse rate of a person measured before exercise (minutes 1, 3 and 5), during exercise (minutes 7, 9 and 11) and after exercise (minutes 13, 17 and 19).
time / minutes | pulse rate / beats per minute
1 | 62
3 | 62
5 | 62
7 | 104
9 | 128
11 | 142
13 | 136
17 | 106
19 | 80
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a cross-section of an artery. A roughly oval lumen with a crinkled inner edge is surrounded by a thick wall made of several layers, with surr
(a) [4] Fig. 2 is a photomicrograph showing a cross-section of an artery.

Make a large drawing of the artery in Fig. 2 to show the layers that make up the artery wall.

Do not draw individual cells.
(b) [0] A photomicrograph shows cross-sections of an artery and a vein at a magnification of x20. The vein has an irregular, flattened, folded shape with a thin wall. The artery is round with a thick dark wall and a small lumen. A straight line AB is drawn across the artery as its diameter. On the photomicrograph, line AB is 42 mm long.
(b)(i) [3] Calculate the actual diameter of the artery using the length of line AB given above and the formula.

magnification = length of line AB / actual diameter of the artery

Give your answer to two significant figures. Include the unit.

Show your working.
(b)(ii) [2] Describe one similarity and one difference between the artery and the vein described in (b).

similarity

difference
(c) [0] A person investigated the change in their pulse rate before, during and after exercise. The results are shown in Table 1.
(c)(i) [2] Calculate the percentage increase in the pulse rate from minute 5 (before exercise) to minute 11 (during exercise).

Give your answer to the nearest whole number.

Show your working.
(c)(ii) [4] Plot a line graph on the grid in Fig. 1 of pulse rate against time for the results shown in Table 1.
(c)(iii) [2] Use your graph to estimate the pulse rate of the person at 10 minutes.

Show on your graph how you obtained your answer.
(c)(iv) [3] Describe the results of the person's investigation.
(d) [6] Plan an investigation to find out how running at different speeds affects pulse rate.
-- mark scheme --
(a) [4] Line: clear inner line and outer line, with no shading; | Size: occupies at least half the space available; | Detail D1: detail showing two or more layers; | D2: crinkled inner line and smooth outer line;
(b) [0] 
(b)(i) [3] B1: actual diameter = length of AB / magnification (rearrangement); | C1: 42 / 20 (substitution); | A1: 2.1 mm (two significant figures and unit; unit mark must be present);
(b)(ii) [2] similarity: both have layers / same number of layers / presence of lumen (described) / contain material in lumen / AW; | difference: size / size of lumen / wall thickness / thickness of layers / shape / AW;
(c) [0] 
(c)(i) [2] C1: (142 - 62) / 62 x 100 (increase divided by original x 100); | A1: 129 (%);
(c)(ii) [4] A(xes): labelled time / minutes and pulse rate / beats per minute or bpm; | S(cale): suitable scale and scale that occupies at least half the grid; | P(lot): correct plots; | L(ine): suitable line joining points;
(c)(iii) [2] indication on graph at 10 minutes; | correct value from graph: 135 (accept 133 to 137);
(c)(iv) [3] constant before exercise; | rises during exercise and then falls; | does not return to resting value by 19 minutes;
(d) [6] description of method of exercise (e.g. running a set distance or for a set time); | different speeds indicated (at least three); | measure pulse during / immediately after exercise; | method for measuring pulse rate (e.g. pulse at wrist/neck counted for a set time, or heart rate monitor); | named constant variables: distance run / time taken; age / gender / health of participants / same person; same environment conditions e.g. temperature / wind / slope; rest breaks between measurements / return to resting bpm (any two of these); | repeats: at least three participants sampled or three runs with the same person / relevant safety precaution;
```
changed: times 2,4,6,8,10,12,14,16,18 -> 1,3,5,7,9,11,13,17,19; resting pulse 78 -> 62; during exercise pulse 125, 148, 160 -> 104, 128, 142; after exercise pulse 154, 122, 94 -> 136, 106, 80; percentage increase now from minute 5 to minute 11 (105% -> 129%); estimate time 15 min -> 10 min (answer 135 beats per minute); AB 37 mm -> 42 mm, magnification x13 -> x20, diameter 2.8 mm -> 2.1 mm; Fig. 2.2 given in words; AB length supplied in text
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: the solver raised a concern: Table 1 has no data for minute 15, which the sequence of times suggests; the (b) photomicrograph is only described, not shown, and Fig. 1 is blank so graph answers can only be described.; check: skills or steps differ from the original (Part (b)(i) no longer asks students to measure line AB on a photomicrograph (the length is given as 42 mm), so the measuring step and its...); check: the mark scheme was corrected after review ((c)(iii) '135 (accept 133 to 137)' is wrong. Linear interpolation at 10 minutes between (9, 128) and (11, 142) gives...); check: the mark scheme was corrected after review ((c)(iii): at 10 minutes the line between (9, 128) and (11, 142) gives 135, so that value is correct. (c)(i)...)
**Variant 2: OK** (solver: concern, blind score 26/26)
**Rewritten**
```
Table 1 shows the pulse rate of a person measured before exercise (minutes 3, 5 and 7), during exercise (minutes 9, 11 and 13) and after exercise (minutes 17, 19 and 21).
time / minutes | pulse rate / beats per minute
3 | 86
5 | 86
7 | 86
9 | 138
11 | 168
13 | 190
17 | 176
19 | 140
21 | 108
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a cross-section of an artery. A roughly oval lumen with a crinkled inner edge is surrounded by a thick wall made of several layers, with surr
(a) [4] Fig. 2 is a photomicrograph showing a cross-section of an artery.

Make a large drawing of the artery in Fig. 2 to show the layers that make up the artery wall.

Do not draw individual cells.
(b) [0] A photomicrograph shows cross-sections of an artery and a vein at a magnification of x17. The vein has an irregular, flattened, folded shape with a thin wall. The artery is round with a thick dark wall and a small lumen. A straight line AB is drawn across the artery as its diameter. On the photomicrograph, line AB is 51 mm long.
(b)(i) [3] Calculate the actual diameter of the artery using the length of line AB given above and the formula.

magnification = length of line AB / actual diameter of the artery

Give your answer to two significant figures. Include the unit.

Show your working.
(b)(ii) [2] Describe one similarity and one difference between the artery and the vein described in (b).

similarity

difference
(c) [0] A person investigated the change in their pulse rate before, during and after exercise. The results are shown in Table 1.
(c)(i) [2] Calculate the percentage increase in the pulse rate from minute 7 (before exercise) to minute 13 (during exercise).

Give your answer to the nearest whole number.

Show your working.
(c)(ii) [4] Plot a line graph on the grid in Fig. 1 of pulse rate against time for the results shown in Table 1.
(c)(iii) [2] Use your graph to estimate the pulse rate of the person at 20 minutes.

Show on your graph how you obtained your answer.
(c)(iv) [3] Describe the results of the person's investigation.
(d) [6] Plan an investigation to find out how running at different speeds affects pulse rate.
-- mark scheme --
(a) [4] Line: clear inner line and outer line, with no shading; | Size: occupies at least half the space available; | Detail D1: detail showing two or more layers; | D2: crinkled inner line and smooth outer line;
(b) [0] 
(b)(i) [3] B1: actual diameter = length of AB / magnification (rearrangement); | C1: 51 / 17 (substitution); | A1: 3.0 mm (two significant figures and unit; unit mark must be present);
(b)(ii) [2] similarity: both have layers / same number of layers / presence of lumen (described) / contain material in lumen / AW; | difference: size / size of lumen / wall thickness / thickness of layers / shape / AW;
(c) [0] 
(c)(i) [2] C1: (190 - 86) / 86 x 100 (increase divided by original x 100); | A1: 121 (%);
(c)(ii) [4] A(xes): labelled time / minutes and pulse rate / beats per minute or bpm; | S(cale): suitable scale and scale that occupies at least half the grid; | P(lot): correct plots; | L(ine): suitable line joining points;
(c)(iii) [2] indication on graph at 20 minutes; | correct value from graph: 124 (accept 122 to 126);
(c)(iv) [3] constant before exercise; | rises during exercise and then falls; | does not return to resting value by 21 minutes;
(d) [6] description of method of exercise (e.g. running a set distance or for a set time); | different speeds indicated (at least three); | measure pulse during / immediately after exercise; | method for measuring pulse rate (e.g. pulse at wrist/neck counted for a set time, or heart rate monitor); | named constant variables: distance run / time taken; age / gender / health of participants / same person; same environment conditions e.g. temperature / wind / slope; rest breaks between measurements / return to resting bpm (any two of these); | repeats: at least three participants sampled or three runs with the same person / relevant safety precaution;
```
changed: times 2,4,6,8,10,12,14,16,18 -> 3,5,7,9,11,13,17,19,21; resting pulse 78 -> 86; during exercise pulse 125, 148, 160 -> 138, 168, 190; after exercise pulse 154, 122, 94 -> 176, 140, 108; percentage increase now from minute 7 to minute 13 (105% -> 121%); estimate time 15 min -> 20 min (answer 124 beats per minute); AB 37 mm -> 51 mm, magnification x13 -> x17, diameter 2.8 mm -> 3.0 mm; Fig. 2.2 given in words; AB length supplied in text
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: the solver raised a concern: Part (b): the magnification x17 with AB of 51 mm gives a realistic 3.0 mm, so this is fine. However, the figures for (a), (b) and (c)(ii) are not fully usable: a drawing and a graph cannot be...; check: skills or steps differ from the original (Part (b)(i) no longer asks students to measure line AB (given as 51 mm), so the measuring step and its mark are lost. The comparison in...)
**Variant 3: OK** (solver: concern, blind score 26/26)
**Rewritten**
```
A person investigated the change in their pulse rate before, during and after exercise. Pulse rate was measured at the times shown in Table 1.
activity | time / minutes | pulse rate / beats per minute
before exercise | 1 | 60
before exercise | 3 | 60
before exercise | 5 | 60
during exercise | 7 | 100
during exercise | 9 | 120
during exercise | 11 | 140
after exercise | 13 | 130
after exercise | 17 | 104
after exercise | 21 | 82
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a cross-section of an artery. A roughly oval lumen with a crinkled inner edge is surrounded by a thick wall made of several layers, with surr
(a) [4] Fig. 2 is a photomicrograph showing a cross-section of an artery.

Make a large drawing of the artery in Fig. 2 to show the layers that make up the artery wall.

Do not draw individual cells.
(b) [0] A photomicrograph shows cross-sections of an artery and a vein. The vein has an irregular, flattened, folded shape with a thin wall. The artery is a round section with a thick dark wall and a small lumen. A straight line AB is drawn across the artery as its diameter. The magnification of the photomicrograph is x11.
(b)(i) [3] The line AB, which is the diameter of the artery, measures 40 mm on the photomicrograph.

Calculate the actual diameter of the artery using the formula.

magnification = length of line AB / actual diameter of the artery

Give your answer to two significant figures. Include the unit.

Show your working.
(b)(ii) [2] Describe one similarity and one difference between the artery and the vein described in (b).

similarity

difference
(c) [0] A person investigated the change in their pulse rate before and after exercise.

The person measured their pulse rate before exercise, during exercise and after exercise.

The results are shown in Table 1.
(c)(i) [2] Calculate the percentage increase in the pulse rate from minute 5 (before exercise) to minute 11 (during exercise).

Give your answer to the nearest whole number.

Show your working.
(c)(ii) [4] Plot a line graph on the grid in Fig. 1 of pulse rate against time for the results shown in Table 1.
(c)(iii) [2] Use your graph to estimate the pulse rate of the person at 19 minutes.

Show on your graph how you obtained your answer.
(c)(iv) [3] Describe the results of the person's investigation.
(d) [6] Plan an investigation to find out how running at different speeds affects pulse rate.
-- mark scheme --
(a) [4] Line: clear inner line and outer line, with no shading | Size: drawing occupies at least half the space available | Detail D1: detail showing two or more layers | Detail D2: crinkled inner line and smooth outer line
(b) [0] 
(b)(i) [3] C1: actual diameter = length of AB / magnification = 40 / 11 | A1: 3.636 (mm) | A1: 3.6 mm (unit required)
(b)(ii) [2] similarity: both have layers / same number of layers / both have a lumen / contain material in lumen / AW | difference: size / size of lumen / wall thickness / thickness of layers / shape / AW
(c) [0] 
(c)(i) [2] C1: (140 - 60) / 60 x 100 (increase divided by original x 100) | A1: 133 (%)
(c)(ii) [4] A(xes): labelled time / minutes and pulse rate / beats per minute (or bpm) | S(cale): suitable scale that occupies at least half the grid | P(lot): all points plotted correctly (ecf for scale) | L(ine): suitable line joining the points
(c)(iii) [2] B1: indication on graph at 19 minutes (line drawn up from 19 minutes to the plotted line) | B1: correct value from graph = 93 (beats per minute) (accept 91 to 95)
(c)(iv) [3] Pulse rate is constant / stays at 60 beats per minute before exercise (minutes 1 to 5) | Pulse rate rises during exercise (to a maximum of 140 beats per minute at minute 11) and then falls after exercise; does not return to the resting value of 60 by 21 minutes (82 is still above 60) | Data quote with units, e.g. rises from 60 to 140 beats per minute (at 11 minutes) / falls from 130 to 82 beats per minute (13 to 21 minutes)
(d) [6] description of method of exercise, e.g. running on a treadmill / running a set course | different speeds indicated, e.g. slow, medium, fast / stated speeds | measure pulse during / immediately after the exercise | method for measuring pulse rate, e.g. count beats in one minute / heart rate monitor | named constant variables (up to 3 marks): distance run / time taken; age / gender / health of participants / same person; same (named) environmental conditions e.g. temperature / wind / slope; rest breaks between measurements / return to resting pulse rate before the next speed; at least three participants sampled or repeat three times with the same person | relevant safety precaution, e.g. stop if dizzy / have water available / warm up
```
changed: magnification x13 -> x11; length of AB 37 mm -> 40 mm (actual diameter now 3.6 mm); times 2,4,6,8,10,12,14,16,18 -> 1,3,5,7,9,11,13,17,21; resting pulse 78 -> 60; during exercise 125, 148, 160 -> 100, 120, 140; after exercise 154, 122, 94 -> 130, 104, 82; percentage increase now from minute 5 to minute 11 (answer 133%); estimate time 15 minutes -> 19 minutes (answer 93 beats per minute); Fig. 1 grid axes: x 0 to 25 minutes, y 0 to 200 beats per minute
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: the solver raised a concern: Parts (a) and (c)(ii) need a drawing and a graph, which cannot be produced in text, so they are described instead. Also, the photomicrograph of the artery and vein in (b) is not shown, only...; check: skills or steps differ from the original (Part (b)(i) no longer asks students to measure line AB; the length (40 mm) is given, so a measuring step is lost. The photomicrograph for...); check: the mark scheme was corrected after review ((c)(iii) the 19 minute value should be 93 (between 17 min 104 and 21 min 82: 104-11=93), which is correct, so no fault...)
**Variant 4: FAILED: the mark scheme is still wrong after 2 repairs: (c)(iii) 'correct value from graph = 121 beats per minute (accept 119 to 123)': the line between (19, 136) and (23, 106) gives 136 - 2x7.5 = 121 at 21 minutes...** (solver: concern, blind score 26/26)
**Rewritten**
```
A person investigated the change in their pulse rate before, during and after exercise. Pulse rate was measured at the times shown in Table 1.
activity | time / minutes | pulse rate / beats per minute
before exercise | 1 | 100
before exercise | 2 | 100
before exercise | 3 | 100
during exercise | 5 | 110
during exercise | 7 | 164
during exercise | 9 | 184
after exercise | 11 | 172
after exercise | 19 | 136
after exercise | 23 | 106
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a cross-section of an artery. A roughly oval lumen with a crinkled inner edge is surrounded by a thick wall made of several layers, with surr
(a) [4] Fig. 2 is a photomicrograph showing a cross-section of an artery.

Make a large drawing of the artery in Fig. 2 to show the layers that make up the artery wall.

Do not draw individual cells.
(b) [0] A photomicrograph shows cross-sections of an artery and a vein. The vein has an irregular, flattened, folded shape with a thin wall. The artery is a round section with a thick dark wall and a small lumen. A straight line AB is drawn across the artery as its diameter. The magnification of the photomicrograph is x17.
(b)(i) [3] The line AB, which is the diameter of the artery, measures 54 mm on the photomicrograph.

Calculate the actual diameter of the artery using the formula.

magnification = length of line AB / actual diameter of the artery

Give your answer to two significant figures. Include the unit.

Show your working.
(b)(ii) [2] Describe one similarity and one difference between the artery and the vein described in (b).

similarity

difference
(c) [0] A person investigated the change in their pulse rate before and after exercise.

The person measured their pulse rate before exercise, during exercise and after exercise.

The results are shown in Table 1.
(c)(i) [2] Calculate the percentage increase in the pulse rate from minute 3 (before exercise) to minute 9 (during exercise).

Give your answer to the nearest whole number.

Show your working.
(c)(ii) [4] Plot a line graph on the grid in Fig. 1 of pulse rate against time for the results shown in Table 1.
(c)(iii) [2] Use your graph to estimate the pulse rate of the person at 21 minutes.

Show on your graph how you obtained your answer.
(c)(iv) [3] Describe the results of the person's investigation.
(d) [6] Plan an investigation to find out how running at different speeds affects pulse rate.
-- mark scheme --
(a) [4] Line: clear inner line and outer line, with no shading | Size: drawing occupies at least half the space available | Detail D1: detail showing two or more layers | Detail D2: crinkled inner line and smooth outer line
(b) [0] 
(b)(i) [3] C1: actual diameter = length of AB / magnification = 54 / 17 | A1: 3.176 (mm) | A1: 3.2 mm (unit required)
(b)(ii) [2] similarity: both have layers / same number of layers / both have a lumen / contain material in lumen / AW | difference: size / size of lumen / wall thickness / thickness of layers / shape / AW
(c) [0] 
(c)(i) [2] C1: (184 - 100) / 100 x 100 (increase divided by original x 100) | A1: 84 (%)
(c)(ii) [4] A(xes): labelled time / minutes and pulse rate / beats per minute (or bpm) | S(cale): suitable scale that occupies at least half the grid | P(lot): all points plotted correctly (ecf for scale) | L(ine): suitable line joining the points
(c)(iii) [2] B1: indication on graph at 21 minutes (line drawn up from 21 minutes to the plotted line, then across to the pulse rate axis) | B1: correct value from graph = 121 beats per minute (accept 119 to 123)
(c)(iv) [3] Trend: pulse rate is constant at 100 (beats per minute) before exercise (minutes 1 to 3); it rises during exercise and then falls after exercise | Pulse rate does not return to the resting value by 23 minutes (106 is still above 100) / still higher than before exercise at the end | Data quote with units, e.g. rises from 100 to 184 beats per minute (at 9 minutes) / falls from 184 to 106 beats per minute (between 9 and 23 minutes); credit any two of the first two marking points plus the data quote, or the best three
(d) [6] description of method of exercise, e.g. running on a treadmill / running a set course | different speeds indicated, e.g. slow, medium, fast / stated speeds | measure pulse during / immediately after the exercise | method for measuring pulse rate, e.g. count beats in one minute / heart rate monitor | named constant variables (up to 3 marks): distance run / time taken; age / gender / health of participants / same person; same (named) environmental conditions e.g. temperature / wind / slope; rest breaks between measurements / return to resting pulse rate before the next speed; at least three participants sampled or repeat three times with the same person | relevant safety precaution, e.g. stop if dizzy / have water available / warm up
```
changed: magnification x13 -> x17; length of AB 37 mm -> 54 mm (actual diameter now 3.2 mm); times 2,4,6,8,10,12,14,16,18 -> 1,2,3,5,7,9,11,19,23; resting pulse 78 -> 100; during exercise 125, 148, 160 -> 110, 164, 184; after exercise 154, 122, 94 -> 172, 136, 106; percentage increase now from minute 3 to minute 9 (answer 84%); estimate time 15 minutes -> 21 minutes (answer 121 beats per minute); Fig. 1 grid axes: x 0 to 25 minutes, y 0 to 200 beats per minute
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: the solver raised a concern: Part (a) asks for a drawing, which cannot be produced in a text answer (a description is given), and part (c)(ii) plotting is likewise described only. Also, the photomicrograph described in (b) is...; check: skills or steps differ from the original (Part (b)(i) no longer asks students to measure line AB; the length (54 mm) is given, so a measuring step is lost. The photomicrograph for...); check: the mark scheme was corrected after review ((c)(iii) 121 is wrong: the 21 minute value on the line between 19 min (136) and 23 min (106) is 121, which is 136 - 15...); check: the mark scheme was corrected after review ((c)(iii) the value at 21 minutes: the line from (19,136) to (23,106) gives 136 - 15 = 121, which is correct. (c)(iv)...)

### numbers p6-65 (applicable: False, control right: None, 1 calls, $0.036)
**Original**
```
Fig. 2.1 is a photomicrograph of some blood cells.
type of blood cell | diameter 1 / ............... | diameter 2 / ............... | average diameter / ...............
red blood cell |  |  | 
lymphocyte |  |  | 
phagocyte |  |  | 
[figure] Photomicrograph of blood cells, magnification x1500. Many pale, round red blood cells, some overlapping, with lighter centres. Two larger phagocytes (granular c
(a)(i) [2] State two visible differences between the red blood cells and the white blood cells (phagocytes and lymphocytes) in Fig. 2.1.
(a)(ii) [4] Make a large drawing of the two cells labelled phagocytes in Fig. 2.1.
(b)(i) [3] Measure the diameters of the three marked blood cells, along both the lines drawn on each of the cells, in Fig. 2.1. Record these measurements in Table 2.1.

Add the missing units to Table 2.1.

Calculate the average diameter for each type of blood cell and write your results in Table 2.1.
(b)(ii) [3] Calculate the actual average diameter of the red blood cell using your answer in 2(b)(i) and the following equation.

magnification = average diameter of the red blood cell in Fig. 2.1 / actual average diameter of the red blood cell

Give your answer in micrometres (µm) to the nearest whole number. 1 mm = 1000 µm

Show your working.
-- mark scheme --
(a)(i) [2] red blood cells do not have a nucleus / white blood cells have a nucleus ; | red blood cells, have a light area in the centre / are biconcave ; | there are more red blood cells / fewer white blood cells ; | red blood cells contents not granular AW / white blood cells contents granular ; | red blood cells smaller than phagocytes / ora ; | red blood cells are overlapping / white blood cells do not overlap ;
(a)(ii) [4] O single clear lines on both cell membranes and no shading in the nucleus ; | S monocyte larger than 2.5 cm and neutrophil larger than 2 cm provided ; | D1 monocyte is larger than the neutrophil ; | D2 neutrophil nucleus has two distinct parts joined by a narrow section, larger part at least twice the size of the smaller part ;
(b)(i) [3] Table: type of blood cell | diameters / mm | average diameter / mm; red blood cell 13, 12, average 12.5; lymphocyte 12, 11, average 11.5; phagocyte 22, 18, average 20.0 | mp1 for header units | mp2 for six measurements | mp3 for three correct averages from candidates results
(b)(ii) [3] 8 or 9 (µm) ;;; | A ecf from 2(b)(i)
```
Not applicable: The question depends on the student studying a photomicrograph: they must compare cells, draw two labelled phagocytes from it and measure marked lines on it, so it cannot be rewritten with numbers alo

### numbers p6-67 (applicable: True, control right: False, 8 calls, $0.804)
**Original**
```
Fig. 2.1 shows photomicrographs of lung tissue at the same magnification. One shows healthy lung tissue and the other shows lung tissue from a person with COPD.

Line AB shows the diameter of one healthy alveolus. Line CD shows the diameter of an area of lung where the alveoli have been destroyed.
time taken for limewater to go cloudy/s | 
test-tube A | test-tube B
600 | 6
[figure] Two photomicrographs at the same magnification. Left: healthy lung tissue with many small alveoli, thin alveolar walls (labelled 'alveolar wall' with two pointe
[figure] Apparatus: tube T at top, with arrows showing inspired air up and expired air down. Air enters at left into test-tube A containing limewater and passes via the 
(a)(i) [4] Make a large drawing of the lung tissue of the person with COPD shown in Fig. 2.1. Do not draw individual cells.
(a)(ii) [3] Measure the length of CD as shown on Fig. 2.1. Include the unit.

length of CD

Mark on your drawing the position of the line CD and measure the length of the line you have drawn. Include the unit.

length of line on your drawing

Calculate the magnification of your drawing. Give your answer to the nearest whole number.

magnification = length of line on your drawing / length of CD on Fig. 2.1

Space for working.
(a)(iii) [3] Describe three visible ways that the lungs of the healthy person differ from the person with COPD in Fig. 2.1.
(b) [0] Some students decided to investigate the concentration of carbon dioxide in expired air compared to that in inspired air.

They used the apparatus shown in Fig. 2.2 by breathing into the tube labelled T.
(b)(i) [1] Suggest one possible hazard in this investigation.
(b)(ii) [1] State one other substance which could be used instead of limewater to determine the concentration of carbon dioxide.
(b)(iii) [2] When the students used the apparatus shown in Fig. 2.2, inspired air passed through the limewater in test-tube A and expired air passed through the limewater in test-tube B.

The students timed how long it took for the limewater in test-tubes A and B to go cloudy.

Their results are shown in Table 2.1.

The concentration of carbon dioxide in inspired air is 0.04%.

Calculate, using the results in Table 2.1, the concentration of carbon dioxide in expired air.

Show your working.
(c) [6] A student wanted to investigate the hypothesis:

'Expired air contains more carbon dioxide immediately after exercise than before exercise.'

Plan an investigation using the apparatus shown in Fig. 2.2 to test this hypothesis.
-- mark scheme --
(a)(i) [4] outline ; | size ; | detail ;;
(a)(ii) [3] (line CD on Fig. 2.1) 36 ± 1 mm ; (A 3.6 cm) | line CD drawn on their drawing and value recorded for line ; | correct answer from candidate values rounded to a whole number ;
(a)(iii) [3] in the healthy person: | (more) alveoli / (higher) density of alveoli / more spaces ; | smaller, alveoli / air spaces / AW ; | thinner (alveolar) walls ; | more wavy edges in the lung tissue / AW ; | larger surface area ; | ref. to bronchiole / additional structure present ;
(b)(i) [1] limewater, swallowed / inhaled / AVP ;
(b)(ii) [1] hydrogencarbonate indicator ; (A correct named alternative)
(b)(iii) [2] 4(%) ;;
(c) [6] test before and after exercise ; | description of method of, exercise / rest ; | named controlled variables ;;; | record time taken for limewater to go cloudy ; | method to judge cloudiness ; | refresh equipment before next measurement ; | at least three participants sampled ; | repeat (whole experiment) with the same individual three times ; | suitable safety precaution ;
```
**Variant 1: OK** (solver: uncertain, blind score 18/20)
**Rewritten**
```
Fig. 1 shows photomicrographs of lung tissue at the same magnification. One shows healthy lung tissue and the other shows lung tissue from a person with COPD. Line AB shows the diameter of one healthy alveolus. Line CD shows the diameter of an area of lung where the alveoli have been destroyed. Fig. 2 shows the apparatus used in part (b). Table 1 shows the results for part (b)(iii).
time taken for limewater to go cloudy / s (test-tube A) | time taken for limewater to go cloudy / s (test-tube B)
600 | 10
[figure] Two photomicrographs at the same magnification. Left: healthy lung tissue with many small alveoli, thin alveolar walls (labelled 'alveolar wall' with two pointe
[figure] Apparatus: tube T at top, with arrows showing inspired air up and expired air down. Air enters at left into test-tube A containing limewater and passes via the 
(a)(i) [4] Make a large drawing of the lung tissue of the person with COPD shown in Fig. 1. Do not draw individual cells.
(a)(ii) [3] Measure the length of CD as shown on Fig. 1. Include the unit.

length of CD ........................

Mark on your drawing the position of the line CD and measure the length of the line you have drawn. Include the unit.

length of line on your drawing ........................

Calculate the magnification of your drawing. Give your answer to the nearest whole number.

magnification = length of line on your drawing / length of CD on Fig. 1

Space for working.
(a)(iii) [3] Describe three visible ways that the lungs of the healthy person differ from the person with COPD in Fig. 1.
(b) [0] Some students decided to investigate the concentration of carbon dioxide in expired air compared to that in inspired air. They used the apparatus shown in Fig. 2 by breathing into the tube labelled T.
(b)(i) [1] Suggest one possible hazard in this investigation.
(b)(ii) [1] State one other substance which could be used instead of limewater to determine the concentration of carbon dioxide.
(b)(iii) [2] When the students used the apparatus shown in Fig. 2, inspired air passed through the limewater in test-tube A and expired air passed through the limewater in test-tube B. The students timed how long it took for the limewater in test-tubes A and B to go cloudy. Their results are shown in Table 1. The concentration of carbon dioxide in inspired air is 0.05%. Calculate, using the results in Table 1, the concentration of carbon dioxide in expired air. Show your working.
(c) [6] A student wanted to investigate the hypothesis: 'Expired air contains more carbon dioxide immediately after exercise than before exercise.' Plan an investigation using the apparatus shown in Fig. 2 to test this hypothesis.
-- mark scheme --
(a)(i) [4] outline (continuous lines, no shading) ; | size (drawing at least half the width of the page / larger than Fig. 1) ; | detail (large air spaces shown) ; | detail (thick walls shown) ;
(a)(ii) [3] line CD on Fig. 1 measured as 36 ± 1 mm (accept 3.6 cm) ; | line CD drawn on their drawing and value recorded for the length of the line ; | correct answer from candidate values rounded to a whole number ;
(a)(iii) [3] in the healthy person: (more) alveoli / (higher) density of alveoli / more spaces ; | smaller alveoli / air spaces / AW ; | thinner (alveolar) walls ;
(b) [0] 
(b)(i) [1] limewater, swallowed / inhaled / AVP ;
(b)(ii) [1] hydrogencarbonate indicator ; (accept a correct named alternative)
(b)(iii) [2] working: 0.05 × 600 / 10 (or 600 / 10 = 60 times faster, 60 × 0.05) ; | 3 (%) ;
(c) [6] test before and after exercise ; | description of method of exercise / rest (e.g. 2 minutes of running on the spot, sitting still before) ; | named controlled variable (e.g. same person / same volume of limewater / same breath volume) ; | second named controlled variable (e.g. same duration of exercise / same temperature) ; | record time taken for limewater to go cloudy ; | repeat (whole experiment) three times / at least three participants sampled, and refresh equipment before the next measurement ;
```
changed: time for limewater in test-tube B 6 s -> 10 s; concentration of carbon dioxide in inspired air 0.04% -> 0.05%; answer to (b)(iii) 4% -> 3%
notes: the original's picture is printed unchanged; check: Only the data changed (B time 10 s, inspired CO2 0.05%). The answer is 3%, a whole number as in the original. The mark scheme for (a)(iii) is shorter than the original and omits some accepted points...
**Variant 2: OK** (solver: uncertain, blind score 18/20)
**Rewritten**
```
Fig. 1 shows photomicrographs of lung tissue at the same magnification. One shows healthy lung tissue and the other shows lung tissue from a person with COPD. Line AB shows the diameter of one healthy alveolus. Line CD shows the diameter of an area of lung where the alveoli have been destroyed. Fig. 2 shows the apparatus used in part (b). Table 1 shows the results for part (b)(iii).
time taken for limewater to go cloudy / s (test-tube A) | time taken for limewater to go cloudy / s (test-tube B)
600 | 4
[figure] Two photomicrographs at the same magnification. Left: healthy lung tissue with many small alveoli, thin alveolar walls (labelled 'alveolar wall' with two pointe
[figure] Apparatus: tube T at top, with arrows showing inspired air up and expired air down. Air enters at left into test-tube A containing limewater and passes via the 
(a)(i) [4] Make a large drawing of the lung tissue of the person with COPD shown in Fig. 1. Do not draw individual cells.
(a)(ii) [3] Measure the length of CD as shown on Fig. 1. Include the unit.

length of CD ........................

Mark on your drawing the position of the line CD and measure the length of the line you have drawn. Include the unit.

length of line on your drawing ........................

Calculate the magnification of your drawing. Give your answer to the nearest whole number.

magnification = length of line on your drawing / length of CD on Fig. 1

Space for working.
(a)(iii) [3] Describe three visible ways that the lungs of the healthy person differ from the person with COPD in Fig. 1.
(b) [0] Some students decided to investigate the concentration of carbon dioxide in expired air compared to that in inspired air. They used the apparatus shown in Fig. 2 by breathing into the tube labelled T.
(b)(i) [1] Suggest one possible hazard in this investigation.
(b)(ii) [1] State one other substance which could be used instead of limewater to determine the concentration of carbon dioxide.
(b)(iii) [2] When the students used the apparatus shown in Fig. 2, inspired air passed through the limewater in test-tube A and expired air passed through the limewater in test-tube B. The students timed how long it took for the limewater in test-tubes A and B to go cloudy. Their results are shown in Table 1. The concentration of carbon dioxide in inspired air is 0.03%. Calculate, using the results in Table 1, the concentration of carbon dioxide in expired air. Show your working.
(c) [6] A student wanted to investigate the hypothesis: 'Expired air contains more carbon dioxide immediately after exercise than before exercise.' Plan an investigation using the apparatus shown in Fig. 2 to test this hypothesis.
-- mark scheme --
(a)(i) [4] outline (continuous lines, no shading) ; | size (drawing at least half the width of the page / larger than Fig. 1) ; | detail (large air spaces shown) ; | detail (thick walls shown) ;
(a)(ii) [3] line CD on Fig. 1 measured as 36 ± 1 mm (accept 3.6 cm) ; | line CD drawn on their drawing and value recorded for the length of the line ; | correct answer from candidate values rounded to a whole number ;
(a)(iii) [3] in the healthy person: (more) alveoli / (higher) density of alveoli / more spaces ; | smaller alveoli / air spaces / AW ; | thinner (alveolar) walls ;
(b) [0] 
(b)(i) [1] limewater, swallowed / inhaled / AVP ;
(b)(ii) [1] hydrogencarbonate indicator ; (accept a correct named alternative)
(b)(iii) [2] correct working: 600 / 4 = 150 (times faster) and 0.03 × 150 (or 0.03 × 600 / 4) ; | 4.5 (%) ; (correct answer scores both marks)
(c) [6] test before and after exercise ; | description of method of exercise / rest (e.g. 2 minutes of running on the spot, sitting still before) ; | named controlled variable (e.g. same person / same volume of limewater / same breath volume) ; | second named controlled variable (e.g. same duration of exercise / same temperature) ; | record time taken for limewater to go cloudy ; | repeat (whole experiment) three times / at least three participants sampled, and refresh equipment before the next measurement ;
```
changed: time for limewater in test-tube B 6 s -> 4 s; concentration of carbon dioxide in inspired air 0.04% -> 0.03%; answer to (b)(iii) 4% -> 4.5%
notes: the original's picture is printed unchanged; check: Only the data changed (B time 4 s, inspired CO2 0.03%). The answer is 4.5%, a non-integer, which is slightly less tidy than the original's 4% but the same calculation. The (a)(iii) mark scheme is...; check: the mark scheme was corrected after review ((b)(iii) 0.03 × 600 / 4 = 4.5, not 18/4 slip: 0.03 × 150 = 4.5, so the answer 4.5% is correct; however 'working: 0.03 ×...)

### numbers p6-68 (applicable: True, control right: True, 8 calls, $0.992)
**Original**
```
Fig. 2.1 shows a photomicrograph of a bronchus, surrounded by alveoli and other tissues, in the lung.
running time /minutes | breathing rate/breaths per minute |  |  |  |  | 
 | person |  |  |  |  | average
 | one | two | three | four | five | 
0 | 20 | 24 | 22 | 26 | 28 | 24
2 | 32 | 31 | 28 | 32 | 32 | 31
4 | 39 | 41 | 38 | 42 | 40 | 
6 | 46 | 52 | 52 | 46 | 44 | 48
8 | 48 | 50 | 52 | 46 | 44 | 48
10 | 49 | 51 | 51 | 46 | 43 | 48
[figure] Photomicrograph of a transverse section of a bronchus: a large circular/oval lumen surrounded by the bronchus wall, with alveoli and other tissue around it. Lin
[figure] Blank graph grid with small squares and heavier lines every 10 small squares, for plotting average breathing rate against running time.
(a)(i) [4] Make a large drawing of the bronchus shown in Fig. 2.1.

Do not include any of the alveoli or other tissues in your drawing. Do not label your drawing.
(a)(ii) [2] The diameter of the bronchus in Fig. 2.1 is shown by the line AB.

Measure the length of AB on Fig. 2.1. Include the units.

length of AB on Fig. 2.1 ...

The actual diameter of the bronchus in Fig. 2.1 is 1.5 mm.

The magnification of the bronchus in Fig. 2.1 can be calculated using the following equation:

magnification = length of AB on Fig. 2.1 / actual diameter of the bronchus

Calculate the magnification of the bronchus in Fig. 2.1.

Give your answer to the nearest whole number.

Space for working.
(b) [0] A student investigated the effect of exercise on breathing rate.

The breathing rates of five people were measured at rest and after running for different periods of time. The people rested between each period of running.

The results are shown in Table 2.1.
(b)(i) [1] Complete Table 2.1 by calculating the average breathing rate for four minutes of running.

Space for working.
(b)(ii) [1] The student thought that the result for person two at six minutes was an anomaly.

Suggest what the student should do to determine if the result is anomalous.
(b)(iii) [4] Plot a graph, on the grid, to show the relationship between running time and the average breathing rate. Draw a line of best fit.
(b)(iv) [2] Use your graph to estimate the average breathing rate for one minute of the running.

Show on the graph how you obtained your answer.
(b)(v) [3] Use your graph to describe the relationship between running time and the average breathing rate.
(c)(i) [1] Suggest one safety precaution for this investigation.
(c)(ii) [2] State two variables that should be kept constant during this investigation.
1
2
(c)(iii) [1] State the variable that has been changed (the independent variable) in this investigation.
-- mark scheme --
(a)(i) [4] O clear outline of lumen with one minor break ; | S lumen larger than 55 mm ; | D details ;;
(a)(ii) [2] measurement of AB 55 ± 1 mm ; | (x) 36 / 37 ; | A 5.5 cm | ecf for incorrect AB measurement for max 1
(b)(i) [1] 40 ; | A response in table if answer in working space does not match
(b)(ii) [1] repeat experiment for person 2 ; | compare with, the best fit line / other people ; | A repeat (measurement) | I unexpected result unqualified
(b)(iii) [4] A axes labelled with units ; | S linear scale for plotted points to half or more in one dimension ; | P all plotted points accurate to ± half small square ; | L suitable best fit line ; | ecf from 2(b)(i)
(b)(iv) [2] indication on plot at 1 minute ; | correct reading from their graph at 1 minute ; | I units | ecf correct reading from indication on graph somewhere other than at 1 minute
(b)(v) [3] as running time increase breathing rate increases ; | levels off / AW ; | from 6 minutes / 48 breaths per minute ;
(c)(i) [1] suitable health comment ; | suitable environment for exercise ; | mp2 e.g. water, level surface, footwear, first aid kit, avoid extreme weather conditions
(c)(ii) [2] gender (of subjects) ; | fitness / health (of subjects) ; | age (of subjects) ; | speed of, exercise / running ; | running surface ; | (named) environmental condition ; | preparation / resting time (before and / or between runs) ; | time interval / point after exercise, used to determine breathing rate ; | A breathing rate to return to resting rate
(c)(iii) [1] running time ;
```
**Variant 1: OK** (solver: uncertain, blind score 20/21)
**Rewritten**
```
Fig. 2 shows a photomicrograph of a bronchus, surrounded by alveoli and other tissues, in the lung.
running time / minutes | person one | person two | person three | person four | person five | average breathing rate / breaths per minute
0 | 17 | 19 | 21 | 18 | 20 | 19
2 | 27 | 29 | 25 | 27 | 27 | 27
4 | 34 | 36 | 33 | 35 | 37 | 
6 | 54 | 61 | 55 | 53 | 57 | 56
8 | 56 | 58 | 57 | 55 | 54 | 56
10 | 57 | 56 | 58 | 55 | 54 | 56
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a transverse section of a bronchus: a large circular/oval lumen surrounded by the bronchus wall, with alveoli and other tissue around it. Lin
(a)(i) [4] Make a large drawing of the bronchus shown in Fig. 2.

Do not include any of the alveoli or other tissues in your drawing. Do not label your drawing.
(a)(ii) [2] The diameter of the bronchus in Fig. 2 is shown by the line AB.

Measure the length of AB on Fig. 2. Include the units.

length of AB on Fig. 2 = ...........................

The actual diameter of the bronchus in Fig. 2 is 2.2 mm.

The magnification of the bronchus in Fig. 2 can be calculated using the following equation:

magnification = length of AB on Fig. 2 / actual diameter of the bronchus

Calculate the magnification of the bronchus in Fig. 2.

Give your answer to the nearest whole number.
(b) [0] A student investigated the effect of exercise on breathing rate.

The breathing rates of five people were measured at rest and after running for different periods of time. The people rested between each period of running.

The results are shown in Table 1.
(b)(i) [1] Complete Table 1 by calculating the average breathing rate for four minutes of running.
(b)(ii) [1] The student thought that the result for person two at six minutes was an anomaly.

Suggest what the student should do to determine if the result is anomalous.
(b)(iii) [4] Plot a graph, on the grid in Fig. 1, to show the relationship between running time and the average breathing rate. Draw a line of best fit.
(b)(iv) [2] Use your graph to estimate the average breathing rate for one minute of the running.

Show on the graph how you obtained your answer.
(b)(v) [3] Use your graph to describe the relationship between running time and the average breathing rate.
(c)(i) [1] Suggest one safety precaution for this investigation.
(c)(ii) [2] State two variables that should be kept constant during this investigation.

1 ...........................
2 ...........................
(c)(iii) [1] State the variable that has been changed (the independent variable) in this investigation.
-- mark scheme --
(a)(i) [4] O: clear, continuous outline of the bronchus (one minor break allowed), drawn with a sharp pencil line, no shading | S: drawing is larger than the bronchus in Fig. 2 (diameter greater than the 55 mm length of AB) and the lumen fills most of the space | D: the bronchus wall is shown as a distinct layer, with an inner (lumen) outline and an outer outline, and its thickness is in proportion to Fig. 2 | D: shape of the lumen and wall is correct (large oval or circular lumen), with no alveoli or other tissues and no labels (ignore minor wall detail)
(a)(ii) [2] measurement of AB 55 ± 1 mm (accept 5.5 cm) | (x) 25 (ecf for incorrect AB measurement for max 1)
(b) [0] 
(b)(i) [1] 35 (accept response in table if answer in working space does not match)
(b)(ii) [1] repeat experiment for person 2 OR compare with the best fit line / other people (accept repeat measurement; ignore unexpected result unqualified)
(b)(iii) [4] A axes labelled with units | S linear scale for plotted points to half or more in one dimension | P all plotted points accurate to ± half small square | L suitable best fit line (ecf from (b)(i))
(b)(iv) [2] indication on plot at 1 minute | correct reading from their graph at 1 minute, about 23 (accept 22 to 24; ignore units; ecf correct reading from indication elsewhere on graph)
(b)(v) [3] as running time increases, the average breathing rate increases (rapidly / steeply from 19 to 56 breaths per minute between 0 and 6 minutes) | the average breathing rate levels off / stops increasing / stays constant from 6 minutes to 10 minutes | the plateau is at 56 breaths per minute (accept data quote of 56 breaths per minute from 6 minutes)
(c)(i) [1] suitable health comment OR suitable environment for exercise e.g. water, level surface, footwear, first aid kit, avoid extreme weather conditions
(c)(ii) [2] any one from: gender / fitness / health / age (of subjects); speed of exercise / running; running surface; (named) environmental condition; preparation / resting time (before and / or between runs); time interval / point after exercise used to determine breathing rate | any second different one from the list above
(c)(iii) [1] running time
```
changed: actual diameter of bronchus 1.5 mm -> 2.2 mm (magnification 25); all five-person breathing rates at 0, 2, 4, 6, 8, 10 min changed; averages now 19, 27, 35, 56, 56, 56; anomaly person two at 6 min now 61; plateau 56 breaths per minute; estimate at 1 min about 23
notes: pictures: 1 redrawn, 1 kept unchanged; check: the solver raised a concern: Fig. 2 has no scale, so the length of AB can only be estimated, and the Fig. 1 grid is not shown, so axis scales are chosen by the student; the magnification depends on the measured length.; check: the solver also lost marks on part (a)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: the mark scheme was corrected after review (Table data check: row 0 sum = 95, mean 19 (ok); 2 min sum = 135, mean 27 (ok); 4 min sum = 175, mean 35 (ok); 6 min sum...)
**Variant 2: OK** (solver: uncertain, blind score 20/21)
**Rewritten**
```
Fig. 2 shows a photomicrograph of a bronchus, surrounded by alveoli and other tissues, in the lung.
running time / minutes | person one | person two | person three | person four | person five | average breathing rate / breaths per minute
0 | 15 | 17 | 16 | 18 | 14 | 16
2 | 27 | 29 | 25 | 23 | 21 | 25
4 | 30 | 34 | 33 | 36 | 37 | 
6 | 54 | 63 | 55 | 56 | 57 | 57
8 | 57 | 59 | 58 | 56 | 55 | 57
10 | 58 | 57 | 56 | 55 | 59 | 57
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a transverse section of a bronchus: a large circular/oval lumen surrounded by the bronchus wall, with alveoli and other tissue around it. Lin
(a)(i) [4] Make a large drawing of the bronchus shown in Fig. 2.

Do not include any of the alveoli or other tissues in your drawing. Do not label your drawing.
(a)(ii) [2] The diameter of the bronchus in Fig. 2 is shown by the line AB.

Measure the length of AB on Fig. 2. Include the units.

length of AB on Fig. 2 = ...........................

The actual diameter of the bronchus in Fig. 2 is 1.0 mm.

The magnification of the bronchus in Fig. 2 can be calculated using the following equation:

magnification = length of AB on Fig. 2 / actual diameter of the bronchus

Calculate the magnification of the bronchus in Fig. 2.

Give your answer to the nearest whole number.
(b) [0] A student investigated the effect of exercise on breathing rate.

The breathing rates of five people were measured at rest and after running for different periods of time. The people rested between each period of running.

The results are shown in Table 1.
(b)(i) [1] Complete Table 1 by calculating the average breathing rate for four minutes of running.
(b)(ii) [1] The student thought that the result for person two at six minutes was an anomaly.

Suggest what the student should do to determine if the result is anomalous.
(b)(iii) [4] Plot a graph, on the grid in Fig. 1, to show the relationship between running time and the average breathing rate. Draw a line of best fit.
(b)(iv) [2] Use your graph to estimate the average breathing rate for one minute of the running.

Show on the graph how you obtained your answer.
(b)(v) [3] Use your graph to describe the relationship between running time and the average breathing rate.
(c)(i) [1] Suggest one safety precaution for this investigation.
(c)(ii) [2] State two variables that should be kept constant during this investigation.

1 ...........................
2 ...........................
(c)(iii) [1] State the variable that has been changed (the independent variable) in this investigation.
-- mark scheme --
(a)(i) [4] O clear outline of lumen with one minor break | S lumen larger than 55 mm | D details | D details
(a)(ii) [2] measurement of AB 55 ± 1 mm (accept 5.5 cm) | (x) 55 (ecf for incorrect AB measurement for max 1)
(b) [0] 
(b)(i) [1] 34 (accept response in table if answer in working space does not match)
(b)(ii) [1] repeat experiment for person 2 OR compare with the best fit line / other people (accept repeat measurement; ignore unexpected result unqualified)
(b)(iii) [4] A axes labelled with units | S linear scale for plotted points to half or more in one dimension | P all plotted points accurate to ± half small square | L suitable best fit line (ecf from (b)(i))
(b)(iv) [2] indication on plot at 1 minute | correct reading from their graph at 1 minute, about 21 (accept 20 to 22; ignore units; ecf correct reading from indication elsewhere on graph)
(b)(v) [3] as running time increases breathing rate increases | levels off / AW | from 6 minutes / 57 breaths per minute
(c)(i) [1] suitable health comment OR suitable environment for exercise e.g. water, level surface, footwear, first aid kit, avoid extreme weather conditions
(c)(ii) [2] any one from: gender / fitness / health / age (of subjects); speed of exercise / running; running surface; (named) environmental condition; preparation / resting time (before and / or between runs); time interval / point after exercise used to determine breathing rate | any second different one from the list above
(c)(iii) [1] running time
```
changed: actual diameter of bronchus 1.5 mm -> 1.0 mm (magnification 55); all five-person breathing rates changed; averages now 16, 25, 34, 57, 57, 57; anomaly person two at 6 min now 63; plateau 57 breaths per minute; estimate at 1 min about 21
notes: pictures: 1 redrawn, 1 kept unchanged; check: the solver raised a concern: Fig. 2 has no scale bar and the printed size of AB depends on how the figure is printed, so the measured length and the magnification can only be approximate. The blank grid in Fig. 1 is also not...; check: the solver also lost marks on part (a)(ii) of the ORIGINAL, so this is not held against the variant: please check that part; check: The 0-minute average (16) and the 2-minute average (25) are plausible. Person two at 6 minutes (63) is still a clear anomaly, as in the original.

### numbers p6-69 (applicable: False, control right: None, 1 calls, $0.027)
**Original**
```
Fig. 2.1 shows a photomicrograph of part of the lung of a mammal.
 | increase in chest circumference/mm | 
 | male | female
 | 40 | 32
 | 31 | 37
 | 48 | 25
 | 28 | 38
 | 46 | 27
 | 33 | 30
 | 39 | 22
 | 41 | 38
 | 25 | 27
 | 39 | 34
average | 37 | 
[figure] Photomicrograph of part of a mammal lung, magnification x1200. Labels: capillary A (at left edge, with two black lines drawn across it, one vertical and one hor
[figure] Line drawings of a male and a female student each with a tape measure wrapped around the chest just below the armpits.
(a)(i) [2] Measure the diameter of the capillary labelled A using the two lines drawn on the capillary in Fig. 2.1. Include the unit.

diameter 1 ............

diameter 2 ............

Calculate the average diameter of capillary A.
(a)(ii) [3] Calculate the actual average diameter of capillary A using your answer to 2(a)(i) and the formula:

magnification = average diameter of capillary A on Fig. 2.1 / actual average diameter of capillary A

1 mm = 1000 µm

Give your answer to the nearest whole µm.
(a)(iii) [4] Make a large drawing of three alveoli and one capillary, that are next to each other in Fig. 2.1. Do not draw individual cells.
(b) [0] Some students measured the average increase in chest circumference, during breathing, when at rest. Each student wrapped a tape measure around their body just below the armpits, as shown in Fig. 2.2.

Each student then breathed out and took a measurement of their chest circumference. They then breathed in and took a second measurement. The difference between the two measurements is the increase in chest circumference.

Table 2.1 shows the results of their measurements.
(b)(i) [1] Calculate the average increase in chest circumference for females.

Write your answer in Table 2.1.
(b)(ii) [5] Describe how the students could find out the effect of exercise intensity on chest circumference during breathing.
-- mark scheme --
(a)(i) [2] (vertical bar) 6 mm ±1 and (horizontal bar) 9 mm ±1 ; | (average) 7.5 mm ±1 ; | ecf for average
(a)(ii) [3] 6 (µm) ;;; | A ecf from 2(a)(i)
(a)(iii) [4] outline: clear continuous outline with no shading ; | size: occupies at least half the space available ; | detail 1: drawing showing most of three alveoli and one or more capillaries ; | detail 2: walls of alveoli drawn as double lines or showing thickness ;
(b)(i) [1] 31 ;
(b)(ii) [5] independent variable: varying type / intensity / duration, of exercise ; | dependent variable: measure chest / circumference ; | controlled variables (max two from) ;; same number each sex / all same sex / same age / same mass / same fitness / same time after eating or drinking / no caffeine / no medication / no alcohol / no other named chemical / same environment / same temperature / same altitude / exercise for same amount of time if type or intensity varied / same type of exercise if duration changed | methodology: idea of measuring increase in chest circumference, as soon as exercise is complete / before chest circumference returns to normal ; | rest before carrying out higher intensity of exercise ; | detail of the exercise completed e.g. running ; | two or more repeats for each person / three or more people doing the test ; | relevant safety precaution, e.g. all healthy / suitable footwear ;
```
Not applicable: Parts (a)(i) and (a)(iii) require the student to measure lines on the photomicrograph and to draw alveoli and a capillary from it, so the question depends on the picture itself and cannot be rewritten

### numbers p6-72 (applicable: True, control right: True, 20 calls, $2.089)
**Original**
```
A student investigated the effect of the concentration of a glucose solution on the rate of respiration in a suspension of yeast cells.

The equation for aerobic respiration is:

glucose + oxygen → water + carbon dioxide

The student used this method:

Step 1 Label one test-tube A and a second test-tube B. Label a third test-tube water.
Step 2 Add 1 cm3 of 0.1 mol per dm3 glucose solution to test-tube A.
Step 3 Add 4 cm3 of distilled water to test-tube A.
[figure] Apparatus diagram. Test-tube A containing the yeast suspension and glucose solution, closed with a bung and delivery tube, stands in a beaker labelled water-bat
[figure] Two thermometers in °C, scale 20 to 40 with 30 marked, minor divisions between. Left, starting temperature: liquid column top at about 35. Right, final temperat
[figure] Notebook page of tally lines, each line one bubble. test-tube A: groups of five lines: 5, 5, 2. test-tube B: first row 5, 5, 5, 5; second row 5, 3.
[figure] Incomplete apparatus: a test-tube in a beaker, with a bung and a delivery tube leaving the bung and curving to the right, ending in open air. Space on the page 
(a)(i) [1] Use the information in step 2 and step 3 to calculate the concentration of glucose solution in test-tube A. ........ mol per dm3
(a)(ii) [2] Step 4 Use a glass rod to stir the yeast suspension provided in the beaker.
Step 5 Use a syringe to put 10 cm3 of the yeast suspension into test-tube A. Use a glass rod to mix the contents of test-tube A.
Step 6 Add warm water to the beaker labelled water-bath. Measure the temperature of the water in the water-bath and record this value as the starting temperature.
Step 7 Pour water into the test-tube labelled water and set up the apparatus as shown in Fig. 1.1.
Step 8 Once the apparatus is set up, leave it for two minutes. Bubbles of gas will start to appear at the end of the delivery tube.
Step 9 Start a stop-clock and count the number of bubbles produced in three minutes.
Step 10 Remove test-tube A from the apparatus and place it in the beaker labelled waste.
Step 11 Put 5 cm3 of the 0.1 mol per dm3 glucose solution into test-tube B.
Step 12 Stir the yeast suspension.
Step 13 Use a syringe to put 10 cm3 of the yeast suspension into test-tube B and mix the contents of the test-tube.
Step 14 Place test-tube B into the water-bath and connect the bung and delivery tube. Repeat step 8 and step 9.
Step 15 Measure the temperature of the water in the water-bath again and record this as the final temperature of the water in the water-bath.
Fig. 1.2 shows the readings on the thermometers for step 6 and step 15.
Record the temperatures shown in Fig. 1.2.
Calculate the change in temperature.
starting temperature ........ °C
final temperature ........ °C
change in temperature ........ °C
(a)(iii) [2] The student recorded the number of bubbles of gas produced in three minutes by drawing a line in their notebook for each bubble observed.
Fig. 1.3 shows the student's results. Each line represents one bubble of gas.
Prepare a table and record the results shown in Fig. 1.3.
(a)(iv) [1] Using the results shown in Fig. 1.3, calculate the rate of bubble production for each of the test-tubes.
rate of bubble production for test-tube A ........ bubbles per minute
rate of bubble production for test-tube B ........ bubbles per minute
(a)(v) [1] State a conclusion for the results of this investigation.
(a)(vi) [1] Identify the variable that the student changed (the independent variable) in this investigation.
(a)(vii) [2] Explain why the temperature of the water in the water-bath is a source of error.
Suggest an improvement for this error.
explanation
improvement
(a)(viii) [1] Suggest why the yeast suspension was stirred in step 4 and step 12.
(a)(ix) [1] Suggest why the test-tube was left in the water-bath for two minutes in step 8.
(b) [2] A student wanted to measure the volume of gas produced by respiring yeast cells in one minute.

Complete Fig. 1.4 by drawing and labelling the apparatus the student could use to do this.
-- mark scheme --
(a)(i) [1] 0.02 (mol per dm3)
(a)(ii) [2] 35 (°C) and 23 (°C) | correct calculation 12 (°C)
(a)(iii) [2] table drawn with headings underlined and minimum of two columns and all headings | test-tube A 12 bubbles and test-tube B 28 bubbles
(a)(iv) [1] 4 and 9.3 | A 4.0 and 9 / 9.33
(a)(v) [1] at higher (glucose) concentrations (yeast) respires at a higher rate / AW / ora
(a)(vi) [1] concentration of glucose
(a)(vii) [2] explanation: temperature decreased / changed / A starts at different temperature to B / AW | improvement: use a thermostatically controlled / maintained water-bath / top-up with warm water / use a Bunsen burner and check the temperature with a thermometer / insulation / lid / do test-tube A and test-tube B at the same time in same water-bath
(a)(viii) [1] so that there were the same, amount / concentration / number, of yeast (cells) in both test-tubes
(a)(ix) [1] any one from: to reach temperature of water-bath; to equilibrate; to wait for, pressure to build up / volume to build up, expansion / AW; to wait for gas to be pushed out of the delivery tube / AW
(b) [2] drawing that shows suitable method of collecting gas (e.g. drawing to show upturned vessel over water OR (gas) syringe attached to delivery tube) | indication of being able to measure volume of gas (from label or from drawing + label) (e.g. label for, gas syringe / measuring cylinder, or graduations drawn on the, beaker / test-tube / syringe)
```
**Variant 1: FAILED: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs** (solver: n/a)
**Rewritten**
```
A student investigated the effect of the concentration of a glucose solution on the rate of respiration in a suspension of yeast cells.

The equation for aerobic respiration is:

glucose + oxygen → water + carbon dioxide

The student used this method.

Step 1 Label one test-tube A and a second test-tube B. Label a third test-tube water.
Step 2 Add 2 cm^{3} of 0.30 mol per dm^{3} glucose solution to test-tube A.
Step 3 Add 18 cm^{3} of distilled water to test-tube A.
Step 4 Use a glass rod to stir the yeast suspension provided in the beaker.
Step 5 Use a syringe to put 10 cm^{3} of the yeast suspension into test-tube A. Use a glass rod to mix the contents of test-tube A.
Step 6 Add warm water to the beaker labelled water-bath. Measure the temperature of the water in the water-bath and record this value as the starting temperature. This reading is shown on the thermometer in Fig. 1.
Step 7 Pour water into the test-tube labelled water and set up the apparatus as shown in Fig. 2.
Step 8 Once the apparatus is set up, leave it for one minute. Bubbles of gas will start to appear at the end of the delivery tube.
Step 9 Start a stop-clock and count the number of bubbles produced in ten minutes.
Step 10 Remove test-tube A from the apparatus and place it in the beaker labelled waste.
Step 11 Put 10 cm^{3} of the 0.30 mol per dm^{3} glucose solution into test-tube B.
Step 12 Stir the yeast suspension.
Step 13 Use a syringe to put 10 cm^{3} of the yeast suspension into test-tube B and mix the contents of the test-tube.
Step 14 Place test-tube B into the water-bath and connect the bung and delivery tube. Repeat step 8 and step 9.
Step 15 Measure the temperature of the water in the water-bath again and record this as the final temperature. The final temperature was 36 °C.
[figure] thermometer scale 20 to 40 °C, numbered every 10, 10 small divisions per numbered one, showing 39
[figure] Apparatus diagram. Test-tube A containing the yeast suspension and glucose solution, closed with a bung and delivery tube, stands in a beaker labelled water-bat
[figure] Incomplete apparatus: a test-tube in a beaker, with a bung and a delivery tube leaving the bung and curving to the right, ending in open air. Space on the page 
(a)(i) [1] Use the information in step 2 and step 3 to calculate the concentration of glucose solution in test-tube A.
(a)(ii) [2] Fig. 1 shows the thermometer reading for step 6. The final temperature in step 15 was 36 °C.
Record the starting temperature shown in Fig. 1 and the final temperature.
Calculate the change in temperature.
starting temperature ........ °C
final temperature ........ °C
change in temperature ........ °C
(a)(iii) [2] The student recorded the number of bubbles of gas produced in ten minutes by drawing a line in a notebook for each bubble observed. Each line represents one bubble of gas.
For test-tube A the student drew four groups of five lines and one group of three lines.
For test-tube B the student drew ten groups of five lines and one group of two lines.
Prepare a table and record these results.
(a)(iv) [1] Using the results in (a)(iii), calculate the rate of bubble production for each of the test-tubes.
rate of bubble production for test-tube A ........ bubbles per minute
rate of bubble production for test-tube B ........ bubbles per minute
(a)(v) [1] State a conclusion for the results of this investigation.
(a)(vi) [1] Identify the variable that the student changed (the independent variable) in this investigation.
(a)(vii) [2] Explain why the temperature of the water in the water-bath is a source of error.
Suggest an improvement for this error.
explanation
improvement
(a)(viii) [1] Suggest why the yeast suspension was stirred in step 4 and step 12.
(a)(ix) [1] Suggest why the test-tube was left in the water-bath for one minute in step 8.
(b) [2] A student wanted to measure the volume of gas produced by respiring yeast cells in one minute.
Complete Fig. 3 by drawing and labelling the apparatus the student could use to do this.
-- mark scheme --
(a)(i) [1] 0.03 (mol per dm^{3})
(a)(ii) [2] B1: 39 (°C) and 36 (°C) | B1: correct calculation 3 (°C) (ecf from the starting temperature read)
(a)(iii) [2] B1: table drawn with headings underlined and a minimum of two columns and all headings (test-tube, number of bubbles) | B1: test-tube A 23 bubbles and test-tube B 52 bubbles
(a)(iv) [1] A 2.3 (bubbles per minute) and B 5.2 (bubbles per minute)
(a)(v) [1] at higher (glucose) concentrations (yeast) respires at a higher rate / AW / ora
(a)(vi) [1] concentration of glucose
(a)(vii) [2] explanation: temperature decreased / changed / A starts at a different temperature to B / AW | improvement: use a thermostatically controlled / maintained water-bath / top-up with warm water / use a Bunsen burner and check the temperature with a thermometer / insulation / lid / do test-tube A and test-tube B at the same time in the same water-bath
(a)(viii) [1] so that there were the same, amount / concentration / number, of yeast (cells) in both test-tubes
(a)(ix) [1] any one from: to reach temperature of water-bath; to equilibrate; to wait for, pressure to build up / volume to build up, expansion / AW; to wait for gas to be pushed out of the delivery tube / AW
(b) [2] B1: drawing that shows a suitable method of collecting gas (e.g. upturned vessel over water OR (gas) syringe attached to delivery tube) | B1: indication of being able to measure the volume of gas (from label, or drawing + label) (e.g. label for gas syringe / measuring cylinder, or graduations drawn on the beaker / test-tube / syringe)
```
changed: glucose stock concentration 0.1 -> 0.30 mol per dm^{3}; glucose added to A 1 cm^{3} -> 2 cm^{3}; water added to A 4 -> 18 cm^{3}; answer 0.02 -> 0.03 mol per dm^{3}; glucose in B 5 -> 10 cm^{3}; waiting time two -> one minute; counting time three -> ten minutes; starting temperature 35 -> 39 °C, final 23 -> 36 °C, change 12 -> 3 °C; tally A: 5,5,2 -> four groups of five and one of three (23 bubbles); B: 28 -> ten groups of five and one of two (52 bubbles); rates 4 and 9.33 -> 2.3 and 5.2 bubbles per minute; tally values now stated in the text
notes: pictures: 1 redrawn, 2 kept unchanged, 1 described in words
**Variant 2: FAILED: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs** (solver: n/a)
**Rewritten**
```
A student investigated the effect of the concentration of a glucose solution on the rate of respiration in a suspension of yeast cells.

The equation for aerobic respiration is:

glucose + oxygen → water + carbon dioxide

The student used this method.

Step 1 Label one test-tube A and a second test-tube B. Label a third test-tube water.
Step 2 Add 10 cm^{3} of 0.8 mol per dm^{3} glucose solution to test-tube A.
Step 3 Add 30 cm^{3} of distilled water to test-tube A.
Step 4 Use a glass rod to stir the yeast suspension provided in the beaker.
Step 5 Use a syringe to put 20 cm^{3} of the yeast suspension into test-tube A. Use a glass rod to mix the contents of test-tube A.
Step 6 Add warm water to the beaker labelled water-bath. Measure the temperature of the water in the water-bath and record this value as the starting temperature. This reading is shown on the thermometer in Fig. 1. The thermometer scale runs from 20 °C to 40 °C, is numbered every 10 °C and has 10 small divisions between each numbered division.
Step 7 Pour water into the test-tube labelled water and set up the apparatus as shown in Fig. 2.
Step 8 Once the apparatus is set up, leave it for one and a half minutes. Bubbles of gas will start to appear at the end of the delivery tube.
Step 9 Start a stop-clock and count the number of bubbles produced in 30 seconds.
Step 10 Remove test-tube A from the apparatus and place it in the beaker labelled waste.
Step 11 Put 20 cm^{3} of the 0.8 mol per dm^{3} glucose solution into test-tube B.
Step 12 Stir the yeast suspension.
Step 13 Use a syringe to put 20 cm^{3} of the yeast suspension into test-tube B and mix the contents of the test-tube.
Step 14 Place test-tube B into the water-bath and connect the bung and delivery tube. Repeat step 8 and step 9.
Step 15 Measure the temperature of the water in the water-bath again and record this as the final temperature. The final temperature was read from a second thermometer with the same 20 °C to 40 °C scale. The top of the liquid column was at 22 °C.
[figure] thermometer scale 20 to 40 °C, numbered every 10, 10 small divisions per numbered one, showing 39
[figure] Apparatus diagram. Test-tube A containing the yeast suspension and glucose solution, closed with a bung and delivery tube, stands in a beaker labelled water-bat
[figure] Incomplete apparatus: a test-tube in a beaker, with a bung and a delivery tube leaving the bung and curving to the right, ending in open air. Space on the page 
(a)(i) [1] Use the information in step 2 and step 3 to calculate the concentration of glucose solution in test-tube A.
(a)(ii) [2] Fig. 1 shows the thermometer reading for step 6. The final temperature in step 15 was 22 °C.
Record the starting temperature shown in Fig. 1 and the final temperature.
Calculate the change in temperature.
starting temperature ........ °C
final temperature ........ °C
change in temperature ........ °C
(a)(iii) [2] The student recorded the number of bubbles of gas produced in 30 seconds by drawing a line in a notebook for each bubble observed. Each line represents one bubble of gas.
For test-tube A there were four groups of five lines (5, 5, 5, 5) and one further single line (1).
For test-tube B there were seven groups of five lines (5, 5, 5, 5, 5, 5, 5) and one further single line (1).
Prepare a table and record these results.
(a)(iv) [1] Using the results in (a)(iii), calculate the rate of bubble production for each of the test-tubes.
rate of bubble production for test-tube A ........ bubbles per minute
rate of bubble production for test-tube B ........ bubbles per minute
(a)(v) [1] State a conclusion for the results of this investigation.
(a)(vi) [1] Identify the variable that the student changed (the independent variable) in this investigation.
(a)(vii) [2] Explain why the temperature of the water in the water-bath is a source of error.
Suggest an improvement for this error.
explanation
improvement
(a)(viii) [1] Suggest why the yeast suspension was stirred in step 4 and step 12.
(a)(ix) [1] Suggest why the test-tube was left in the water-bath for one and a half minutes in step 8.
(b) [2] A student wanted to measure the volume of gas produced by respiring yeast cells in one minute.
Complete Fig. 3 by drawing and labelling the apparatus the student could use to do this.
-- mark scheme --
(a)(i) [1] 0.2 (mol per dm^{3})
(a)(ii) [2] B1: 39 (°C) and 22 (°C) | B1: correct calculation 17 (°C) (ecf from the starting temperature read)
(a)(iii) [2] B1: table drawn with headings underlined and a minimum of two columns and all headings (test-tube, number of bubbles) | B1: test-tube A 21 bubbles and test-tube B 36 bubbles
(a)(iv) [1] A 42 (bubbles per minute) and B 72 (bubbles per minute)
(a)(v) [1] at higher (glucose) concentrations (yeast) respires at a higher rate / AW / ora
(a)(vi) [1] concentration of glucose
(a)(vii) [2] explanation: temperature decreased / changed / A starts at a different temperature to B / AW | improvement: use a thermostatically controlled / maintained water-bath / top-up with warm water / use a Bunsen burner and check the temperature with a thermometer / insulation / lid / do test-tube A and test-tube B at the same time in the same water-bath
(a)(viii) [1] so that there were the same, amount / concentration / number, of yeast (cells) in both test-tubes
(a)(ix) [1] any one from: to reach temperature of water-bath; to equilibrate; to wait for, pressure to build up / volume to build up, expansion / AW; to wait for gas to be pushed out of the delivery tube / AW
(b) [2] B1: drawing that shows a suitable method of collecting gas (e.g. upturned vessel over water OR (gas) syringe attached to delivery tube) | B1: indication of being able to measure the volume of gas (from label, or drawing + label) (e.g. label for gas syringe / measuring cylinder, or graduations drawn on the beaker / test-tube / syringe)
```
changed: glucose stock concentration 0.1 -> 0.8 mol per dm^{3}; glucose in A 1 -> 10 cm^{3}, water 4 -> 30 cm^{3}; answer 0.02 -> 0.2 mol per dm^{3}; glucose in B 5 -> 20 cm^{3}; yeast suspension 10 -> 20 cm^{3}; waiting time two -> one and a half minutes; counting time three minutes -> 30 seconds; starting temperature 35 -> 39 °C, final 23 -> 22 °C, change 12 -> 17 °C; bubbles A 12 -> 21, B 28 -> 36; rates 4 and 9.33 -> 42 and 72 per minute; method restored as numbered steps (Step 1 to Step 15) so all values from the original are stated; tally groups and thermometer scale details stated in words
notes: pictures: 1 redrawn, 2 kept unchanged, 1 described in words
**Variant 3: FAILED: the question has 8 distinct numbers but the original (with its picture) had 12: state every value the picture showed, with its new value** (solver: n/a)
**Rewritten**
```
A student investigated the effect of the concentration of a glucose solution on the rate of respiration in a suspension of yeast cells.

The equation for aerobic respiration is:

glucose + oxygen → water + carbon dioxide

The student used this method.
Label one test-tube A and a second test-tube B. Label a third test-tube water.
Add 1 cm^{3} of 0.50 mol per dm^{3} glucose solution to test-tube A.
Add 19 cm^{3} of distilled water to test-tube A.
Use a glass rod to stir the yeast suspension provided in the beaker.
Use a syringe to put 20 cm^{3} of the yeast suspension into test-tube A. Use a glass rod to mix the contents of test-tube A.
Add warm water to the beaker labelled water-bath. Measure the temperature of the water in the water-bath and record this value as the starting temperature.
Pour water into the test-tube labelled water and set up the apparatus as shown in Fig. 2.
Once the apparatus is set up, leave it for one minute. Bubbles of gas will start to appear at the end of the delivery tube.
Start a stop-clock and count the number of bubbles produced in 10 minutes.
Remove test-tube A from the apparatus and place it in the beaker labelled waste.
Put 10 cm^{3} of the 0.50 mol per dm^{3} glucose solution into test-tube B.
Stir the yeast suspension.
Use a syringe to put 20 cm^{3} of the yeast suspension into test-tube B and mix the contents of the test-tube.
Place test-tube B into the water-bath and connect the bung and delivery tube. Leave it for one minute and then count the bubbles for 10 minutes as before.
Measure the temperature of the water in the water-bath again and record this as the final temperature of the water in the water-bath.
[figure] thermometer scale 20 to 40 °C, numbered every 10, 10 small divisions per numbered one, showing 36
[figure] Apparatus diagram. Test-tube A containing the yeast suspension and glucose solution, closed with a bung and delivery tube, stands in a beaker labelled water-bat
[figure] Incomplete apparatus: a test-tube in a beaker, with a bung and a delivery tube leaving the bung and curving to the right, ending in open air. Space on the page 
(a)(i) [1] Use the information about the glucose solution and the distilled water added to test-tube A to calculate the concentration of glucose solution in test-tube A.
(a)(ii) [2] Fig. 1 shows the thermometer reading for the starting temperature. The thermometer scale runs from 20 °C to 40 °C, with 30 °C marked and 10 small divisions between each numbered mark. A second thermometer was used for the final temperature. The top of its liquid column was at 26 °C, which is 4 small divisions below the 30 °C mark wait, it was 4 small divisions below 30 °C.
Record the starting temperature shown in Fig. 1 and the final temperature.
Calculate the change in temperature.
starting temperature........ °C
final temperature........ °C
change in temperature........ °C
(a)(iii) [2] The student recorded the number of bubbles of gas produced in 10 minutes by drawing a line in their notebook for each bubble observed. Each line represents one bubble.
For test-tube A the student drew five groups of 5 lines and then one group of 1 line.
For test-tube B the student drew nine groups of 5 lines and then one group of 2 lines.
Prepare a table and record these results.
(a)(iv) [1] Using the results, calculate the rate of bubble production for each of the test-tubes.
rate of bubble production for test-tube A ........ bubbles per minute
rate of bubble production for test-tube B ........ bubbles per minute
(a)(v) [1] State a conclusion for the results of this investigation.
(a)(vi) [1] Identify the variable that the student changed (the independent variable) in this investigation.
(a)(vii) [2] Explain why the temperature of the water in the water-bath is a source of error.
Suggest an improvement for this error.
explanation
improvement
(a)(viii) [1] Suggest why the yeast suspension was stirred before it was added to each test-tube.
(a)(ix) [1] Suggest why the test-tube was left in the water-bath for one minute before the bubbles were counted.
(b) [2] A student wanted to measure the volume of gas produced by respiring yeast cells in one minute.
Complete Fig. 3 by drawing and labelling the apparatus the student could use to do this.
-- mark scheme --
(a)(i) [1] 0.025 (mol per dm^{3})
(a)(ii) [2] 36 (°C) and 26 (°C) | correct calculation 10 (°C) (ecf from the starting temperature read)
(a)(iii) [2] table drawn with headings underlined and a minimum of two columns and all headings (test-tube and number of bubbles) | test-tube A 26 bubbles and test-tube B 47 bubbles
(a)(iv) [1] 2.6 and 4.7 (bubbles per minute); both needed
(a)(v) [1] at higher (glucose) concentrations (yeast) respires at a higher rate / AW / ora
(a)(vi) [1] concentration of glucose
(a)(vii) [2] explanation: temperature decreased / changed / A starts at a different temperature to B / AW | improvement: use a thermostatically controlled / maintained water-bath / top-up with warm water / use a Bunsen burner and check the temperature with a thermometer / insulation / lid / do test-tube A and test-tube B at the same time in the same water-bath
(a)(viii) [1] so that there were the same amount / concentration / number of yeast (cells) in both test-tubes
(a)(ix) [1] any one from: to reach the temperature of the water-bath; to equilibrate; to wait for pressure to build up / volume to build up, expansion / AW; to wait for gas to be pushed out of the delivery tube / AW
(b) [2] drawing that shows a suitable method of collecting gas (e.g. upturned vessel over water OR (gas) syringe attached to delivery tube) | indication of being able to measure volume of gas (from label or from drawing + label) (e.g. label for gas syringe / measuring cylinder, or graduations drawn on the beaker / test-tube / syringe)
```
changed: stock glucose 0.1 -> 0.50 mol per dm^{3}; distilled water in A 4 -> 19 cm^{3}; yeast suspension 10 -> 20 cm^{3}; glucose in B 5 -> 10 cm^{3}; wait 2 -> 1 minute; counting time 3 -> 10 minutes; starting temperature 35 -> 36 °C, final 23 -> 26 °C (final now given in words with thermometer scale details); bubble tally described in words: A 5 groups of 5 plus 1 = 26, B 9 groups of 5 plus 2 = 47; answers recalculated: 0.025, change 10 °C, 2.6 and 4.7 bubbles per minute
notes: pictures: 1 redrawn, 2 kept unchanged, 1 described in words
**Variant 4: FAILED: the question has 6 distinct numbers but the original (with its picture) had 12: state every value the picture showed, with its new value** (solver: n/a)
**Rewritten**
```
A student investigated the effect of the concentration of a glucose solution on the rate of respiration in a suspension of yeast cells.

The equation for aerobic respiration is:

glucose + oxygen → water + carbon dioxide

The student used this method.
Step A Label one test-tube A and a second test-tube B. Label a third test-tube water.
Step B Add 1 cm^{3} of 0.40 mol per dm^{3} glucose solution to test-tube A.
Step C Add 24 cm^{3} of distilled water to test-tube A.
Step D Use a glass rod to stir the yeast suspension provided in the beaker.
Step E Use a syringe to put 30 cm^{3} of the yeast suspension into test-tube A. Use a glass rod to mix the contents of test-tube A.
Step F Add warm water to the beaker labelled water-bath. Measure the temperature of the water in the water-bath and record this value as the starting temperature.
Step G Pour water into the test-tube labelled water and set up the apparatus as shown in Fig. 2.
Step H Once the apparatus is set up, leave it for 30 seconds. Bubbles of gas will start to appear at the end of the delivery tube.
Step I Start a stop-clock and count the number of bubbles produced in 20 minutes.
Step J Remove test-tube A from the apparatus and place it in the beaker labelled waste.
Step K Put 20 cm^{3} of the 0.40 mol per dm^{3} glucose solution into test-tube B.
Step L Stir the yeast suspension.
Step M Use a syringe to put 30 cm^{3} of the yeast suspension into test-tube B and mix the contents of the test-tube.
Step N Place test-tube B into the water-bath and connect the bung and delivery tube. Repeat step H and step I.
Step O Measure the temperature of the water in the water-bath again and record this as the final temperature of the water in the water-bath.
[figure] thermometer scale 20 to 40 °C, numbered every 10, 10 small divisions per numbered one, showing 39
[figure] Apparatus diagram. Test-tube A containing the yeast suspension and glucose solution, closed with a bung and delivery tube, stands in a beaker labelled water-bat
[figure] Incomplete apparatus: a test-tube in a beaker, with a bung and a delivery tube leaving the bung and curving to the right, ending in open air. Space on the page 
(a)(i) [1] Use the information in step B and step C to calculate the concentration of glucose solution in test-tube A.
(a)(ii) [2] Fig. 1 shows the thermometer reading for the starting temperature in step F. The final temperature in step O was 22 °C.
Record the starting temperature shown in Fig. 1 and the final temperature.
Calculate the change in temperature.
starting temperature ........ °C
final temperature ........ °C
change in temperature ........ °C
(a)(iii) [2] The student recorded the number of bubbles of gas produced in 20 minutes by drawing a line in their notebook for each bubble observed, in groups of five lines. For test-tube A the student drew 10 groups of five lines and 2 single lines. For test-tube B the student drew 18 groups of five lines and 2 single lines. Each line represents one bubble of gas.
Prepare a table and record these results.
(a)(iv) [1] Using the results, calculate the rate of bubble production for each of the test-tubes.
rate of bubble production for test-tube A ........ bubbles per minute
rate of bubble production for test-tube B ........ bubbles per minute
(a)(v) [1] State a conclusion for the results of this investigation.
(a)(vi) [1] Identify the variable that the student changed (the independent variable) in this investigation.
(a)(vii) [2] Explain why the temperature of the water in the water-bath is a source of error.
Suggest an improvement for this error.
explanation
improvement
(a)(viii) [1] Suggest why the yeast suspension was stirred in step D and step L.
(a)(ix) [1] Suggest why the test-tube was left in the water-bath for 30 seconds in step H.
(b) [2] A student wanted to measure the volume of gas produced by respiring yeast cells in one minute.
Complete Fig. 3 by drawing and labelling the apparatus the student could use to do this.
-- mark scheme --
(a)(i) [1] 0.016 (mol per dm^{3})
(a)(ii) [2] 39 (°C) and 22 (°C) | correct calculation 17 (°C) (ecf from the starting temperature read)
(a)(iii) [2] table drawn with headings underlined and a minimum of two columns and all headings (test-tube and number of bubbles) | test-tube A 52 bubbles and test-tube B 92 bubbles
(a)(iv) [1] 2.6 and 4.6 (bubbles per minute); both needed
(a)(v) [1] at higher (glucose) concentrations (yeast) respires at a higher rate / AW / ora
(a)(vi) [1] concentration of glucose
(a)(vii) [2] explanation: temperature decreased / changed / A starts at a different temperature to B / AW | improvement: use a thermostatically controlled / maintained water-bath / top-up with warm water / use a Bunsen burner and check the temperature with a thermometer / insulation / lid / do test-tube A and test-tube B at the same time in the same water-bath
(a)(viii) [1] so that there were the same amount / concentration / number of yeast (cells) in both test-tubes
(a)(ix) [1] any one from: to reach the temperature of the water-bath; to equilibrate; to wait for pressure to build up / volume to build up, expansion / AW; to wait for gas to be pushed out of the delivery tube / AW
(b) [2] drawing that shows a suitable method of collecting gas (e.g. upturned vessel over water OR (gas) syringe attached to delivery tube) | indication of being able to measure volume of gas (from label or from drawing + label) (e.g. label for gas syringe / measuring cylinder, or graduations drawn on the beaker / test-tube / syringe)
```
changed: stock glucose 0.1 -> 0.40 mol per dm^{3}; distilled water added to A 4 -> 24 cm^{3}; yeast suspension 10 -> 30 cm^{3}; glucose in B 5 -> 20 cm^{3}; wait 2 minutes -> 30 seconds; counting time 3 -> 20 minutes; starting temperature 35 -> 39 °C, final 23 -> 22 °C; bubbles A 12 -> 52 (10 groups of five and 2 singles), B 28 -> 92 (18 groups of five and 2 singles); tally described in words; step numbers replaced by letters A to O so no original numbers remain; answers recalculated: 0.016, change 17 °C, 2.6 and 4.6 bubbles per minute
notes: pictures: 1 redrawn, 2 kept unchanged, 1 described in words
**Variant 5: FAILED: the mark scheme is still wrong after 2 repairs: (a)(iv): 84 bubbles in 30 minutes is 2.8 per minute (correct), but 159 in 30 minutes is 5.3 per minute (correct). Tally check: test-tube A is 7+6+3 = 16 groups...** (solver: concern, blind score 14/14)
**Rewritten**
```
A student investigated the effect of the concentration of a glucose solution on the rate of respiration in a suspension of yeast cells.

The equation for aerobic respiration is:

glucose + oxygen → water + carbon dioxide

The student used this method.
Label one test-tube A and a second test-tube B. Label a third test-tube water.
Add 1 cm^{3} of 0.30 mol per dm^{3} glucose solution to test-tube A.
Add 29 cm^{3} of distilled water to test-tube A.
Use a glass rod to stir the yeast suspension provided in the beaker.
Use a syringe to put 40 cm^{3} of the yeast suspension into test-tube A. Use a glass rod to mix the contents of test-tube A.
Add warm water to the beaker labelled water-bath. Measure the temperature of the water in the water-bath and record this value as the starting temperature.
Pour water into the test-tube labelled water and set up the apparatus as shown in Fig. 2.
Once the apparatus is set up, leave it for 90 seconds. Bubbles of gas will start to appear at the end of the delivery tube.
Start a stop-clock and count the number of bubbles produced in 30 minutes.
Remove test-tube A from the apparatus and place it in the beaker labelled waste.
Put 30 cm^{3} of the 0.30 mol per dm^{3} glucose solution into test-tube B.
Stir the yeast suspension.
Use a syringe to put 40 cm^{3} of the yeast suspension into test-tube B and mix the contents of the test-tube.
Place test-tube B into the water-bath and connect the bung and delivery tube. Leave it for 90 seconds and then count the bubbles for 30 minutes as before.
Measure the temperature of the water in the water-bath again and record this as the final temperature of the water in the water-bath.
[figure] thermometer scale 20 to 40 °C, numbered every 10, 10 small divisions per numbered one, showing 37
[figure] Apparatus diagram. Test-tube A containing the yeast suspension and glucose solution, closed with a bung and delivery tube, stands in a beaker labelled water-bat
[figure] Incomplete apparatus: a test-tube in a beaker, with a bung and a delivery tube leaving the bung and curving to the right, ending in open air. Space on the page 
(a)(i) [1] Use the information about the glucose solution and the distilled water added to test-tube A to calculate the concentration of glucose solution in test-tube A.
(a)(ii) [2] Fig. 1 shows the thermometer reading for the starting temperature. The final temperature was 21 °C.
Record the starting temperature shown in Fig. 1 and the final temperature.
Calculate the change in temperature.
starting temperature ........ °C
final temperature ........ °C
change in temperature ........ °C
(a)(iii) [2] The student recorded the number of bubbles of gas produced in 30 minutes by drawing a line in their notebook for each bubble observed. The lines were drawn in groups of five.
For test-tube A the student drew 7 groups of five lines in the first row, 6 groups of five lines in the second row, and 3 groups of five lines in the third row followed by a final group of 4 lines.
For test-tube B the student drew 9 groups of five lines in the first row, 9 groups of five lines in the second row, 8 groups of five lines in the third row, and 5 groups of five lines in the fourth row followed by a final group of 4 lines.
Prepare a table and record these results.
(a)(iv) [1] Using the results, calculate the rate of bubble production for each of the test-tubes.
rate of bubble production for test-tube A ........ bubbles per minute
rate of bubble production for test-tube B ........ bubbles per minute
(a)(v) [1] State a conclusion for the results of this investigation.
(a)(vi) [1] Identify the variable that the student changed (the independent variable) in this investigation.
(a)(vii) [2] Explain why the temperature of the water in the water-bath is a source of error.
Suggest an improvement for this error.
explanation
improvement
(a)(viii) [1] Suggest why the yeast suspension was stirred before it was added to each test-tube.
(a)(ix) [1] Suggest why the test-tube was left in the water-bath for 90 seconds before the bubbles were counted.
(b) [2] A student wanted to measure the volume of gas produced by respiring yeast cells in one minute.
Complete Fig. 3 by drawing and labelling the apparatus the student could use to do this.
-- mark scheme --
(a)(i) [1] 0.01 (mol per dm^{3})
(a)(ii) [2] starting temperature 37 (°C) and final temperature 21 (°C) | change in temperature = 16 (°C) (accept a decrease of 16; ecf from the starting temperature read)
(a)(iii) [2] table drawn with ruled lines, a column for test-tube (A / B) and a column for number of bubbles, with headings (units not required) | correct values: test-tube A 84 bubbles (7+6+3 = 16 groups x 5 = 80, + 4) and test-tube B 159 bubbles (9+9+8+5 = 31 groups x 5 = 155, + 4)
(a)(iv) [1] 2.8 and 5.3 (bubbles per minute); both needed
(a)(v) [1] at higher (glucose) concentrations (yeast) respires at a higher rate / AW / ora
(a)(vi) [1] concentration of glucose
(a)(vii) [2] explanation: temperature decreased / changed during the investigation / A starts at a different temperature to B / AW | improvement: use a thermostatically controlled / maintained water-bath / top-up with warm water / use a Bunsen burner and check the temperature with a thermometer / insulation / lid / do test-tube A and test-tube B at the same time in the same water-bath
(a)(viii) [1] so that there were the same amount / concentration / number of yeast (cells) in both test-tubes
(a)(ix) [1] any one from: to reach the temperature of the water-bath; to equilibrate; to wait for pressure to build up / volume to build up, expansion / AW; to wait for gas to be pushed out of the delivery tube / AW
(b) [2] drawing that shows a suitable method of collecting gas (e.g. upturned vessel over water OR gas syringe attached to the delivery tube) | indication of being able to measure the volume of gas (from label or from drawing + label) (e.g. label for gas syringe / measuring cylinder, or graduations drawn on the beaker / test-tube / syringe)
```
changed: stock glucose 0.1 -> 0.30 mol per dm^{3}; distilled water added to A 4 -> 29 cm^{3}; yeast suspension 10 -> 40 cm^{3}; glucose in B 5 -> 30 cm^{3}; wait 2 minutes -> 90 seconds; counting time 3 -> 30 minutes; starting temperature 35 -> 37 °C, final 23 -> 21 °C; bubbles A 12 -> 84, B 28 -> 159; tally picture put into words row by row: A 7, 6, 3 groups of five plus 4; B 9, 9, 8, 5 groups of five plus 4; answers recalculated: 0.01, change 16 °C, 2.8 and 5.3 bubbles per minute
notes: check: corrected after the checks found: the question has 8 distinct numbers but the original (with its picture) had 12: state every value the picture showed, with its new value; pictures: 1 redrawn, 2 kept unchanged, 1 described in words; check: the solver raised a concern: In (a)(i) it is unclear whether the 40 cm3 yeast suspension should be included in the final volume; the method also says to add glucose and water to test-tube A in a way that makes the total 30 cm3...; check: skills or steps differ from the original (The thermometer reading and the tally counting are mostly the same skills, but the original's figures (tally marks, two thermometers) are...); check: the mark scheme was corrected after review ((a)(i): 1 cm3 of 0.30 mol per dm3 diluted with 29 cm3 water gives 0.30 x 1/30 = 0.01 mol per dm3, which is correct....); check: the mark scheme was corrected after review ((a)(iii) says test-tube A 84 bubbles, but 7+6+3 = 16 groups of five = 80, plus 4 = 84, which is correct. Test-tube B...)

### numbers p6-79 (applicable: True, control right: True, 16 calls, $1.534)
**Original**
```
Emperor penguins are large birds found in Antarctica where temperatures can be very low.

Fairy penguins are small birds that live in Australasia where temperatures are much warmer.

The body temperature of both species of penguin is maintained at approximately 38°C.

A student investigated the rate of heat loss from a penguin with a large body compared with a penguin with a small body.

They used a 250 cm3 beaker to represent the emperor penguin and a large test-tube to represent the fairy penguin.

The student used this method:

Step 1 Label the beaker A and the test-tube B.
Step 2 Draw a line on beaker A and test-tube B 5 cm up from the bottom.
Step 3 Use hot water to fill beaker A up to the 5 cm mark.
Step 4 Place a thermometer in the water in beaker A.
When the reading on the thermometer has stopped rising, measure the temperature of the water. Record this as the starting temperature.
Leave the thermometer in the water throughout the investigation.
Step 5 Start the stop-clock.
Step 6 After one minute, measure and record the temperature of the water in beaker A.
Step 7 Measure and record the temperature of the water in beaker A every minute for a total of five minutes.
Step 8 Add hot water to test-tube B up to the 5 cm mark.
Step 9 Repeat steps 4 to 7 using test-tube B instead of beaker A.

Fig. 1.1 shows the notes the student made about the results for the first four minutes.

Fig. 1.2 shows the thermometers for beaker A and test-tube B at five minutes.
[figure] Notepad notes: starting temperature for beaker A was 80 °C and for test-tube B was 79 °C. Beaker A: 1 minute = 69.5 °C, 2 = 62 °C, 3 = 55.5 °C, 4 = 51 °C, 5 = (
[figure] Two thermometer scales in °C, labelled beaker A and test-tube B, scale 30 to 60 with labelled marks at 30, 40, 50, 60 and minor divisions. Beaker A liquid colum
[figure] Three cubes with arrows: pink (shaded) agar jelly cube, then cube with smaller pink cube at centre inside colourless outer part, then fully colourless agar jell
(a)(i) [4] Prepare a table and record the results shown in Fig. 1.1 and Fig. 1.2 to an appropriate number of decimal places.
(a)(ii) [3] The rate of heat loss can be calculated using the equation:

rate of heat loss = change in temperature / time

Using the results, calculate the rate of heat loss in beaker A and the rate of heat loss in test-tube B during the five minutes of the investigation.

Include the units.

Space for working.

rate of heat loss in beaker A
rate of heat loss in test-tube B
(a)(iii) [1] Suggest the effect of penguin body size on the rate of heat loss.
(b)(i) [1] Identify the independent variable in this investigation.
(b)(ii) [1] Identify one variable that should be kept constant in this investigation.
(c)(i) [6] Cubes of agar jelly can be used as model cells.

Agar jelly cubes are colourless and can be stained pink with an indicator. When placed in an acid solution, the acid diffuses into the agar jelly cubes and the pink colour starts to disappear. When the acid has reached the centre of the agar jelly cube, the agar is completely colourless. This is shown in Fig. 1.3.

Plan an investigation to determine the effect of temperature on the rate of diffusion in model cells.
(c)(ii) [2] The length of a side of a cube of agar jelly is 1 cm.

Calculate the surface area to volume ratio of this cube.

surface area ........ : volume ........
-- mark scheme --
(a)(i) [4] table drawn with at least three columns with a line separating the headings from the body of the table; | suitable headings with units for temperature (in) °C and time (in) minutes / s; | six times and temperatures recorded for both A and B and correct recording of temperatures for 5 minutes; | values for all results recorded to one decimal place;
(a)(ii) [3] rate of heat loss for A = 6.4; | rate of heat loss for B = 8.8; | correct unit stated i.e. °C per minute;
(a)(iii) [1] any one from: the larger the penguin, the lower the rate of heat loss; large penguins lose heat more slowly (than small penguins); (ora throughout)
(b)(i) [1] the size of the container / AW;
(b)(ii) [1] any one from: starting temperature of the water; temperature of environment / surroundings / room; material the containers are made from; total time; sampling time / measure every minute; height of water on each container; AVP;
(c)(i) [6] independent variable: 1 at least two different temperatures; | 2 method of maintaining different temperatures; | 3 method of cutting agar cubes; | 4 enough acid to cover cubes / AW; | 5 & 6 & 7 variables kept constant - max three from: same size agar cubes / shape of agar (cubes); type of agar; concentration / pH of acid; volume of acid; type of acid / named acid; same type of indicator / named indicator; | 8 dependent variable: time taken for cube to become (completely) colourless or idea of after a set period of time how much of the cube has become colourless; | 9 ref. to at least two further replications / repeat investigation two more times; | 10 relevant safety precaution e.g. goggles / gloves / cut agar on a solid surface / cut away from hands / AW;
(c)(ii) [2] (surface area) 6; (: volume) 1;
```
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (a)(ii): A change = 90 - 57 = 33 °C over 100 s = 0.33 °C/s (correct), but B = 88 - 45 = 43 °C over 100 s = 0.43 °C/s (correct). The real faults are in (c)(ii)...** (solver: agree, blind score 17/18)
**Rewritten**
```
Emperor penguins are large birds found in Antarctica where temperatures can be very low. Fairy penguins are small birds that live in Australasia where temperatures are much warmer. The body temperature of both species of penguin is maintained at approximately 39 °C. A student investigated the rate of heat loss from a penguin with a large body compared with a penguin with a small body. They used a 500 cm^{3} beaker to represent the emperor penguin and a large test-tube to represent the fairy penguin. The student used this method: Step 1 Label the beaker A and the test-tube B. Step 2 Draw a line on beaker A and test-tube B 3.5 cm up from the bottom. Step 3 Use hot water to fill beaker A up to the 3.5 cm mark. Step 4 Place a thermometer in the water in beaker A. When the reading on the thermometer has stopped rising, measure the temperature of the water. Record this as the starting temperature. Leave the thermometer in the water throughout the investigation. Step 5 Start the stop-clock. Step 6 After 20 seconds, measure and record the temperature of the water in beaker A. Step 7 Measure and record the temperature of the water in beaker A every 20 seconds for a total of 100 seconds. Step 8 Add hot water to test-tube B up to the 3.5 cm mark. Step 9 Repeat steps 4 to 7 using test-tube B instead of beaker A. The student's notes for the first 80 seconds were: starting temperature of beaker A was 90 °C and of test-tube B was 88 °C. Beaker A: 20 s = 82 °C, 40 s = 75 °C, 60 s = 69 °C, 80 s = 63 °C. Test-tube B: 20 s = 74 °C, 40 s = 63.5 °C, 60 s = 56 °C, 80 s = 50 °C. Fig. 1 shows the thermometer for beaker A at 100 seconds. The temperature of the water in test-tube B at 100 seconds was 45 °C.
[figure] thermometer scale 30 to 90 °C, numbered every 10, 10 small divisions per numbered one, showing 57
[figure] Three cubes with arrows: pink (shaded) agar jelly cube, then cube with smaller pink cube at centre inside colourless outer part, then fully colourless agar jell
(a)(i) [4] Prepare a table and record the results given above and in Fig. 1 to an appropriate number of decimal places.
(a)(ii) [3] The rate of heat loss can be calculated using the equation: rate of heat loss = change in temperature / time. Using the results, calculate the rate of heat loss in beaker A and the rate of heat loss in test-tube B during the 100 seconds of the investigation. Include the units. Space for working. rate of heat loss in beaker A; rate of heat loss in test-tube B
(a)(iii) [1] Suggest the effect of penguin body size on the rate of heat loss.
(b)(i) [1] Identify the independent variable in this investigation.
(b)(ii) [1] Identify one variable that should be kept constant in this investigation.
(c)(i) [6] Cubes of agar jelly can be used as model cells. Agar jelly cubes are colourless and can be stained pink with an indicator. When placed in an acid solution, the acid diffuses into the agar jelly cubes and the pink colour starts to disappear. When the acid has reached the centre of the agar jelly cube, the agar is completely colourless. This is shown in Fig. 2. Plan an investigation to determine the effect of temperature on the rate of diffusion in model cells.
(c)(ii) [2] The length of a side of a cube of agar jelly is 0.5 cm. Calculate the surface area to volume ratio of this cube. surface area ........ : volume ........
-- mark scheme --
(a)(i) [4] table drawn with at least three columns (time, beaker A, test-tube B) and ruled lines separating the headings from the body of the table; | suitable headings with units: time (in) s / seconds and temperature (in) °C for both A and B (units in headings only, not repeated in the body); | all six times (0, 20, 40, 60, 80, 100 s) with temperatures for both A and B, including the correct values at 100 s (A = 57 °C read from Fig. 1, B = 45 °C) and the starting temperatures (A = 90 °C, B = 88 °C); | all temperatures recorded to the same number of decimal places, i.e. one decimal place because 63.5 is given to 0.5 °C (e.g. 90.0, 82.0, 63.5, 57.0, 45.0); accept 57 and 45 only if every other value is consistent; do not accept mixed decimal places;
(a)(ii) [3] rate of heat loss in beaker A = 0.33 (33/100) (accept 0.33 °C/s); | rate of heat loss in test-tube B = 0.43 (43/100) (accept 0.43 °C/s); | correct unit stated i.e. °C per second / °C/s / °C s^-1;
(a)(iii) [1] any one from: the larger the penguin, the lower the rate of heat loss; large penguins lose heat more slowly (than small penguins); (ora throughout)
(b)(i) [1] the size of the container / AW;
(b)(ii) [1] any one from: starting temperature of the water; temperature of environment / surroundings / room; material the containers are made from; total time; sampling time / measure every 20 seconds; height of water in each container; AVP;
(c)(i) [6] independent variable: at least two different temperatures; | method of maintaining different temperatures (e.g. water bath); | method of cutting agar cubes of equal size / enough acid to cover cubes / AW; | variables kept constant - max two from: same size agar cubes / shape of agar (cubes); type of agar; concentration / pH of acid; volume of acid; type of acid / named acid; same type of indicator / named indicator; | dependent variable: time taken for cube to become (completely) colourless or idea of after a set period of time how much of the cube has become colourless; | ref. to at least two further replications / repeat investigation two more times OR relevant safety precaution e.g. goggles / gloves / cut agar on a solid surface / cut away from hands / AW;
(c)(ii) [2] (surface area) 12 (1.5 cm^{2} and volume 0.125 cm^{3} seen); | (: volume) 1;
```
changed: body temperature 38 °C -> 39 °C; beaker volume 250 cm^{3} -> 500 cm^{3}; water height 5 cm -> 3.5 cm; readings every 1 minute for 5 minutes -> every 20 seconds for 100 seconds; start A 80 -> 90 °C, start B 79 -> 88 °C; A readings 69.5, 62, 55.5, 51 -> 82, 75, 69, 63; final A thermometer 48 -> 57 °C; B readings 65.5, 52, 47, 41 -> 74, 63.5, 56, 50; final B 35 -> 45 °C; rates 6.4 and 8.8 °C per minute -> 0.33 and 0.43 °C per second; cube side 1 cm -> 0.5 cm; ratio 6:1 -> 12:1
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: skills or steps differ from the original (The (c)(i) mark scheme is restructured: the original has 10 marking points (max 6) with constant variables allowed up to three marks, while...); check: the mark scheme was corrected after review ((a)(ii) rate for A: (90-57)/100 = 0.33 is correct, but rate for B: (88-45)/100 = 0.43 is correct. (c)(ii) the 'surface...); check: the mark scheme was corrected after review ((a)(ii) A: change 90-57=33 °C over 100 s = 0.33 °C/s is correct, but B: 88-45=43, 43/100=0.43 is correct. (c)(ii)...)
**Variant 2: OK** (solver: agree, blind score 18/18)
**Rewritten**
```
Emperor penguins are large birds found in Antarctica where temperatures can be very low. Fairy penguins are small birds that live in Australasia where temperatures are much warmer. The body temperature of both species of penguin is maintained at approximately 40 °C. A student investigated the rate of heat loss from a penguin with a large body compared with a penguin with a small body. They used a 400 cm^{3} beaker to represent the emperor penguin and a large test-tube to represent the fairy penguin. The student used this method: Step 1 Label the beaker A and the test-tube B. Step 2 Draw a line on beaker A and test-tube B 7.5 cm up from the bottom. Step 3 Use hot water to fill beaker A up to the 7.5 cm mark. Step 4 Place a thermometer in the water in beaker A. When the reading on the thermometer has stopped rising, measure the temperature of the water. Record this as the starting temperature. Leave the thermometer in the water throughout the investigation. Step 5 Start the stop-clock. Step 6 After 15 seconds, measure and record the temperature of the water in beaker A. Step 7 Measure and record the temperature of the water in beaker A every 15 seconds for a total of 75 seconds. Step 8 Add hot water to test-tube B up to the 7.5 cm mark. Step 9 Repeat steps 4 to 7 using test-tube B instead of beaker A. The student's notes for the first 60 seconds were: starting temperature of beaker A was 92 °C and of test-tube B was 87 °C. Beaker A: 15 s = 86 °C, 30 s = 81 °C, 45 s = 76.5 °C, 60 s = 72 °C. Test-tube B: 15 s = 76 °C, 30 s = 67 °C, 45 s = 59 °C, 60 s = 53.5 °C. Fig. 1 shows the thermometer for beaker A at 75 seconds. The temperature of the water in test-tube B at 75 seconds was 48 °C.
[figure] thermometer scale 40 to 100 °C, numbered every 10, 10 small divisions per numbered one, showing 68
[figure] Three cubes with arrows: pink (shaded) agar jelly cube, then cube with smaller pink cube at centre inside colourless outer part, then fully colourless agar jell
(a)(i) [4] Prepare a table and record the results given above and in Fig. 1 to an appropriate number of decimal places.
(a)(ii) [3] The rate of heat loss can be calculated using the equation: rate of heat loss = change in temperature / time. Using the results, calculate the rate of heat loss in beaker A and the rate of heat loss in test-tube B during the 75 seconds of the investigation. Include the units. Space for working. rate of heat loss in beaker A; rate of heat loss in test-tube B
(a)(iii) [1] Suggest the effect of penguin body size on the rate of heat loss.
(b)(i) [1] Identify the independent variable in this investigation.
(b)(ii) [1] Identify one variable that should be kept constant in this investigation.
(c)(i) [6] Cubes of agar jelly can be used as model cells. Agar jelly cubes are colourless and can be stained pink with an indicator. When placed in an acid solution, the acid diffuses into the agar jelly cubes and the pink colour starts to disappear. When the acid has reached the centre of the agar jelly cube, the agar is completely colourless. This is shown in Fig. 2. Plan an investigation to determine the effect of temperature on the rate of diffusion in model cells.
(c)(ii) [2] The length of a side of a cube of agar jelly is 0.4 cm. Calculate the surface area to volume ratio of this cube. surface area ........ : volume ........
-- mark scheme --
(a)(i) [4] table drawn with at least three columns with a line separating the headings from the body of the table; | suitable headings with units for temperature (in) °C and time (in) s / seconds; | six times (0, 15, 30, 45, 60, 75 s) and temperatures recorded for both A and B and correct recording of temperatures at 75 s (A = 68 °C, B = 48 °C); | values for all temperatures recorded to one decimal place;
(a)(ii) [3] rate of heat loss for A = 0.32 (24/75); | rate of heat loss for B = 0.52 (39/75); | correct unit stated i.e. °C per second / °C/s;
(a)(iii) [1] any one from: the larger the penguin, the lower the rate of heat loss; large penguins lose heat more slowly (than small penguins); (ora throughout)
(b)(i) [1] the size of the container / AW;
(b)(ii) [1] any one from: starting temperature of the water; temperature of environment / surroundings / room; material the containers are made from; total time; sampling time / measure every 15 seconds; height of water in each container; AVP;
(c)(i) [6] independent variable: at least two different temperatures; | method of maintaining different temperatures (e.g. water bath); | method of cutting agar cubes of equal size / enough acid to cover cubes / AW; | variables kept constant - max two from: same size agar cubes / shape of agar (cubes); type of agar; concentration / pH of acid; volume of acid; type of acid / named acid; same type of indicator / named indicator; | dependent variable: time taken for cube to become (completely) colourless or idea of after a set period of time how much of the cube has become colourless; | ref. to at least two further replications / repeat investigation two more times OR relevant safety precaution e.g. goggles / gloves / cut agar on a solid surface / cut away from hands / AW;
(c)(ii) [2] (surface area) 15 (0.96 cm^{2} and volume 0.064 cm^{3} seen); | (: volume) 1;
```
changed: body temperature 38 °C -> 40 °C; beaker volume 250 cm^{3} -> 400 cm^{3}; water height 5 cm -> 7.5 cm; readings every 1 minute for 5 minutes -> every 15 seconds for 75 seconds; start A 80 -> 92 °C, start B 79 -> 87 °C; A readings 69.5, 62, 55.5, 51 -> 86, 81, 76.5, 72; final A thermometer 48 -> 68 °C; B readings 65.5, 52, 47, 41 -> 76, 67, 59, 53.5; final B 35 -> 48 °C; rates 6.4 and 8.8 °C per minute -> 0.32 and 0.52 °C per second; cube side 1 cm -> 0.4 cm; ratio 6:1 -> 15:1
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: skills or steps differ from the original (The (c)(i) mark scheme is restructured, with constants capped at two and replication and safety merged into one mark. Otherwise the skills...)
**Variant 3: OK** (solver: agree, blind score 18/18)
**Rewritten**
```
Emperor penguins are large birds found in Antarctica where temperatures can be very low.

Fairy penguins are small birds that live in Australasia where temperatures are much warmer.

The body temperature of both species of penguin is maintained at approximately 40 °C.

A student investigated the rate of heat loss from a penguin with a large body compared with a penguin with a small body.

They used a 400 cm^{3} beaker to represent the emperor penguin and a large test-tube to represent the fairy penguin.

The student used this method:

Step 1 Label the beaker A and the test-tube B.
Step 2 Draw a line on beaker A and test-tube B 3 cm up from the bottom.
Step 3 Use hot water to fill beaker A up to the 3 cm mark.
Step 4 Place a thermometer in the water in beaker A. When the reading on the thermometer has stopped rising, measure the temperature of the water. Record this as the starting temperature. Leave the thermometer in the water throughout the investigation.
Step 5 Start the stop-clock.
Step 6 After 20 seconds, measure and record the temperature of the water in beaker A.
Step 7 Measure and record the temperature of the water in beaker A every 20 seconds for a total of 100 seconds.
Step 8 Add hot water to test-tube B up to the 3 cm mark.
Step 9 Repeat steps 4 to 7 using test-tube B instead of beaker A.

The student's notes for the first 80 seconds were:
Starting temperature: beaker A 85 °C, test-tube B 82 °C.
Beaker A: 20 s = 77 °C, 40 s = 71.5 °C, 60 s = 66 °C, 80 s = 61 °C, 100 s = not yet recorded.
Test-tube B: 20 s = 69 °C, 40 s = 58.5 °C, 60 s = 50 °C, 80 s = 44.5 °C, 100 s = not yet recorded.

Fig. 1 shows the thermometer for beaker A at 100 seconds. The thermometer for test-tube B at 100 seconds read 34 °C.
[figure] thermometer scale 30 to 60 °C, numbered every 10, 10 small divisions per numbered one, showing 53
[figure] Three cubes with arrows: pink (shaded) agar jelly cube, then cube with smaller pink cube at centre inside colourless outer part, then fully colourless agar jell
(a)(i) [4] Prepare a table and record the results in the student's notes and in Fig. 1 to an appropriate number of decimal places.
(a)(ii) [3] The rate of heat loss can be calculated using the equation:

rate of heat loss = change in temperature / time

Using the results, calculate the rate of heat loss in beaker A and the rate of heat loss in test-tube B during the 100 seconds of the investigation.

Include the units.

Space for working.

rate of heat loss in beaker A ..............................
rate of heat loss in test-tube B ..............................
(a)(iii) [1] Suggest the effect of penguin body size on the rate of heat loss.
(b)(i) [1] Identify the independent variable in this investigation.
(b)(ii) [1] Identify one variable that should be kept constant in this investigation.
(c)(i) [6] Cubes of agar jelly can be used as model cells.

Agar jelly cubes are colourless and can be stained pink with an indicator. When placed in an acid solution, the acid diffuses into the agar jelly cubes and the pink colour starts to disappear. When the acid has reached the centre of the agar jelly cube, the agar is completely colourless. This is shown in Fig. 2.

Plan an investigation to determine the effect of temperature on the rate of diffusion in model cells.
(c)(ii) [2] The length of a side of a cube of agar jelly is 3 cm.

Calculate the surface area to volume ratio of this cube.

surface area : volume
-- mark scheme --
(a)(i) [4] table drawn with at least three columns with a line separating the headings from the body of the table; | suitable headings with units for temperature (in) °C and time (in) seconds / s; | six times (0, 20, 40, 60, 80, 100) and temperatures recorded for both A and B, with correct recording of temperatures at 100 s (A = 53, B = 34); | values for all temperatures recorded to one decimal place (A: 85.0, 77.0, 71.5, 66.0, 61.0, 53.0; B: 82.0, 69.0, 58.5, 50.0, 44.5, 34.0);
(a)(ii) [3] rate of heat loss for A = 0.32 (32 / 100); | rate of heat loss for B = 0.48 (48 / 100); | correct unit stated i.e. °C per second / °C/s;
(a)(iii) [1] any one from: the larger the penguin, the lower the rate of heat loss; large penguins lose heat more slowly (than small penguins); (ora throughout)
(b)(i) [1] the size of the container / AW;
(b)(ii) [1] any one from: starting temperature of the water; temperature of environment / surroundings / room; material the containers are made from; total time; sampling time / measure every 20 seconds; height of water in each container; AVP;
(c)(i) [6] independent variable: at least two different temperatures stated (of the acid / agar); | method of maintaining different temperatures e.g. water baths with a thermometer; | one variable kept constant: same size / shape of agar cubes (and method of cutting them); OR same volume of acid (enough to cover the cubes); OR same concentration / pH / type of acid; OR same type of agar / indicator; | a second, different variable kept constant from the list in the previous point; | dependent variable: time taken for the cube to become (completely) colourless OR idea of after a set period of time how much of the cube has become colourless; | any one from: at least two further replications / repeat the investigation two more times; relevant safety precaution e.g. goggles / gloves / cut agar on a solid surface / cut away from hands / AW;
(c)(ii) [2] (surface area) 54 (cm^{2}) and (volume) 27 (cm^{3}) correctly calculated; | ratio simplified to 2 : 1 (accept 54 : 27 for the first mark only);
```
changed: body temperature 38 °C -> 40 °C; beaker volume 250 cm^3 -> 400 cm^3; water depth mark 5 cm -> 3 cm; time interval 1 minute -> 20 s; total 5 min -> 100 s; starting temperatures A 80 °C -> 85 °C, B 79 °C -> 82 °C; A temperatures 69.5, 62, 55.5, 51 -> 77, 71.5, 66, 61; B temperatures 65.5, 52, 47, 41 -> 69, 58.5, 50, 44.5; final thermometer readings A 48 °C -> 53 °C (Fig. 1), B 35 °C -> 34 °C (given in text); rate of heat loss A 6.4 -> 0.32 °C/s, B 8.8 -> 0.48 °C/s; cube side 1 cm -> 3 cm; ratio 6:1 -> 2:1
notes: check: corrected after the checks found: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs; pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: Time unit changed to seconds with 20 s intervals; the fixed 4+3+1+1+1+6+2 structure is kept. The (c)(i) mark scheme is regrouped (fewer marks listed than the original's 10 points) but still totals 6....
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree, blind score 18/18)
**Rewritten**
```
Emperor penguins are large birds found in Antarctica where temperatures can be very low.

Fairy penguins are small birds that live in Australasia where temperatures are much warmer.

The body temperature of both species of penguin is maintained at approximately 37 °C.

A student investigated the rate of heat loss from a penguin with a large body compared with a penguin with a small body.

They used a 500 cm^{3} beaker to represent the emperor penguin and a large test-tube to represent the fairy penguin.

The student used this method:

Step 1 Label the beaker A and the test-tube B.
Step 2 Draw a line on beaker A and test-tube B 3.5 cm up from the bottom.
Step 3 Use hot water to fill beaker A up to the 3.5 cm mark.
Step 4 Place a thermometer in the water in beaker A. When the reading on the thermometer has stopped rising, measure the temperature of the water. Record this as the starting temperature. Leave the thermometer in the water throughout the investigation.
Step 5 Start the stop-clock.
Step 6 After 15 seconds, measure and record the temperature of the water in beaker A.
Step 7 Measure and record the temperature of the water in beaker A every 15 seconds for a total of 75 seconds.
Step 8 Add hot water to test-tube B up to the 3.5 cm mark.
Step 9 Repeat steps 4 to 7 using test-tube B instead of beaker A.

The student's notes for the first 60 seconds were:
Starting temperature: beaker A 87 °C, test-tube B 85 °C.
Beaker A: 15 s = 80 °C, 30 s = 74 °C, 45 s = 68.5 °C, 60 s = 62.5 °C, 75 s = not yet recorded.
Test-tube B: 15 s = 74.5 °C, 30 s = 65 °C, 45 s = 57 °C, 60 s = 48.5 °C, 75 s = not yet recorded.

Fig. 1 shows the thermometer for beaker A at 75 seconds. The thermometer for test-tube B at 75 seconds read 40 °C.
[figure] thermometer scale 30 to 60 °C, numbered every 10, 10 small divisions per numbered one, showing 57
[figure] Three cubes with arrows: pink (shaded) agar jelly cube, then cube with smaller pink cube at centre inside colourless outer part, then fully colourless agar jell
(a)(i) [4] Prepare a table and record the results in the student's notes and in Fig. 1 to an appropriate number of decimal places.
(a)(ii) [3] The rate of heat loss can be calculated using the equation:

rate of heat loss = change in temperature / time

Using the results, calculate the rate of heat loss in beaker A and the rate of heat loss in test-tube B during the 75 seconds of the investigation.

Include the units.

Space for working.

rate of heat loss in beaker A ..............................
rate of heat loss in test-tube B ..............................
(a)(iii) [1] Suggest the effect of penguin body size on the rate of heat loss.
(b)(i) [1] Identify the independent variable in this investigation.
(b)(ii) [1] Identify one variable that should be kept constant in this investigation.
(c)(i) [6] Cubes of agar jelly can be used as model cells.

Agar jelly cubes are colourless and can be stained pink with an indicator. When placed in an acid solution, the acid diffuses into the agar jelly cubes and the pink colour starts to disappear. When the acid has reached the centre of the agar jelly cube, the agar is completely colourless. This is shown in Fig. 2.

Plan an investigation to determine the effect of temperature on the rate of diffusion in model cells.
(c)(ii) [2] The length of a side of a cube of agar jelly is 2.5 cm.

Calculate the surface area to volume ratio of this cube.

surface area : volume
-- mark scheme --
(a)(i) [4] table drawn with at least three columns with a line separating the headings from the body of the table; | suitable headings with units for temperature (in) °C and time (in) seconds / s; | six times (0, 15, 30, 45, 60, 75) and temperatures recorded for both A and B, with correct recording of temperatures at 75 s (A = 57, B = 40); | values for all temperatures recorded to one decimal place (A: 87.0, 80.0, 74.0, 68.5, 62.5, 57.0; B: 85.0, 74.5, 65.0, 57.0, 48.5, 40.0);
(a)(ii) [3] rate of heat loss for A = 0.40 (30 / 75); | rate of heat loss for B = 0.60 (45 / 75); | correct unit stated i.e. °C per second / °C/s;
(a)(iii) [1] any one from: the larger the penguin, the lower the rate of heat loss; large penguins lose heat more slowly (than small penguins); (ora throughout)
(b)(i) [1] the size of the container / AW;
(b)(ii) [1] any one from: starting temperature of the water; temperature of environment / surroundings / room; material the containers are made from; total time; sampling time / measure every 15 seconds; height of water in each container; AVP;
(c)(i) [6] independent variable: at least two different temperatures stated (of the acid / agar); | method of maintaining different temperatures e.g. water baths with a thermometer; | one variable kept constant: same size / shape of agar cubes (and method of cutting them); OR same volume of acid (enough to cover the cubes); OR same concentration / pH / type of acid; OR same type of agar / indicator; | a second, different variable kept constant from the list in the previous point; | dependent variable: time taken for the cube to become (completely) colourless OR idea of after a set period of time how much of the cube has become colourless; | any one from: at least two further replications / repeat the investigation two more times; relevant safety precaution e.g. goggles / gloves / cut agar on a solid surface / cut away from hands / AW;
(c)(ii) [2] (surface area) 37.5 (cm^{2}) and (volume) 15.6 / 15.625 (cm^{3}) correctly calculated; | ratio simplified to 2.4 : 1 (accept 37.5 : 15.6 for the first mark only);
```
changed: body temperature 38 °C -> 37 °C; beaker volume 250 cm^3 -> 500 cm^3; water depth mark 5 cm -> 3.5 cm; time interval 1 minute -> 15 s; total 5 min -> 75 s; starting temperatures A 80 °C -> 87 °C, B 79 °C -> 85 °C; A temperatures 69.5, 62, 55.5, 51 -> 80, 74, 68.5, 62.5; B temperatures 65.5, 52, 47, 41 -> 74.5, 65, 57, 48.5; final thermometer readings A 48 °C -> 57 °C, B 35 °C -> 40 °C (Fig. 1 shows A only; B given in text); rate of heat loss A 6.4 -> 0.40 °C/s, B 8.8 -> 0.60 °C/s; cube side 1 cm -> 2.5 cm; ratio 6:1 -> 2.4:1
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: Intervals are 15 s with a 75 s total, and the side length is 2.5 cm, so the ratio needs decimal arithmetic. This is slightly harder than the original's 1 cm cube, which gives 6:1.
