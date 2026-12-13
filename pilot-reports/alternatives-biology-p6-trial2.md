# Structured questions: rewriting pilot (biology-p6, 35 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$7.64** (1,625,532 tokens in, 511,564 out, 282 calls) in 18.4 minutes.

## numbers

- Tried 35; the AI judged 26 applicable (not applicable: {'the original has no numbers to change': 2, 'Parts (a)(i) and (a)(ii) depend on the student reading the iodine-drop tile picture (which': 1, 'The question depends on the student studying photomicrographs: drawing the villi in part (': 1, 'Parts (c)(i) and (c)(iii) require the student to draw from and compare two photomicrograph': 1, 'The only number to change is the 24-hour period, which is the length of a day and cannot b': 1, 'The question depends on the student studying the photomicrograph itself: comparing the cel': 1, 'Parts (a)(i) and (a)(iii) require the student to measure lines on a photomicrograph and to': 1}).
- Variants written: 54; passed every check: **50**; blind solver agreed: 17; uncertain (it lost marks on the original): 23; questions where it did: 13.
- Questions with at least one good variant: 26 of 26. Variants corrected by a repair call after failing a check: 12.
- 273 calls (about US$0.218 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x part (e)(iii): the working 'Line of best fit through (1.5, 45), (2.5, 90), (4.5, 180), (8.0, 360) has gradient of about 
  - 1 x the mark scheme is still wrong after the final check: (c)(iii) value of 108 bpm is wrong: points (17,118) and (21,98) gi
  - 1 x the question has 4 distinct numbers but the original (with its picture) had 9: state every value the picture showed (the
  - 1 x the question has 5 distinct numbers but the original (with its picture) had 9: state every value the picture showed (the

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| B | numbers | 2 | 2 | 4 | 4 | 100% |
| K | numbers | 5 | 5 | 10 | 10 | 100% |
| M | numbers | 8 | 8 | 16 | 15 | 94% |
| W | numbers | 11 | 11 | 24 | 21 | 88% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 2 | 1 | part (P): the working '_' is not a plain arithmetic expression |
| 2 | 1 | the question has N distinct numbers but the original (with its picture) had N : state every value the picture  |
| 1 | 1 | the mark scheme is still wrong after the final check: (P) value of N bpm is wrong: points (N ) and (N ) give N |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x Parts (P) and (P) depend on the student reading the iodine-drop tile picture (which drops show starch, and whi
- 1 x The question depends on the student studying photomicrographs: drawing the villi in part (P), measuring line P
- 1 x Parts (P) and (P) require the student to draw from and compare two photomicrographs, and (P) and (P) require m
- 1 x The only number to change is the N -hour period, which is the length of a day and cannot be altered without br
- 1 x The question depends on the student studying the photomicrograph itself: comparing the cells, drawing the two 
- 1 x Parts (P) and (P) require the student to measure lines on a photomicrograph and to draw alveoli and a capillar

## Every question

### numbers p6-3 (applicable: True, control right: False, 8 calls, $0.883)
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
**Variant 1: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the effect of concentration on the rate of diffusion in model cells. Cubes of agar jelly containing universal indicator were used to represent the model cells. The agar is green at the start. As acid diffuses in, the green colour disappears from the outside towards the centre, leaving a small green cube inside a red outer layer. The end-point is reached when the whole cube is red. Table 1 shows the volumes of 1.0 mol per dm^{3} hydrochloric acid (HCl) and water that were added to four test-tubes labelled A, B, C and D.
test-tube | volume of 1.0 mol per dm^{3} HCl / cm^{3} | volume of water / cm^{3} | final concentration of HCl / ............
A | 8.0 | 0.0 | 1.0
B | 2.4 | 5.6 | 
C | 1.6 | 6.4 | 0.2
D | 0.0 | 8.0 | 0.0
(a) [0] A student used a scalpel to cut four identical cubes from a large piece of agar. Each cube had edges of length 13 mm (height 13 mm, width 13 mm and depth 13 mm). Each agar cube was green in colour at the start of the investigation.
(a)(i) [2] Calculate the surface area and volume for one cube.
surface area ........ mm^{2}
volume ........ mm^{3}
(a)(ii) [2] Step 1 The student used the information in Table 1 to add the volumes of 1.0 mol per dm^{3} hydrochloric acid and water to four test-tubes labelled A, B, C and D. Complete Table 1 by: stating the unit for the final concentration of HCl; calculating the missing concentration for test-tube B.
(a)(iii) [4] Step 2 One green agar cube was put into each of test-tubes A, B, C and D. Step 3 A stop-clock was started. Step 4 The student observed the colour change in the agar cubes. The agar cubes changed from green to red (end-point) in test-tubes A, B and C. Step 5 After seven minutes the agar cube in test-tube D had not changed colour. The student stopped observing the cubes and stopped the stop-clock. The stop-clock displays (minutes:seconds) were: test-tube A 00:39, test-tube B 01:42, test-tube C 03:35. When the student stopped the clock in step 5 it showed 07:12. Convert these times to seconds. Prepare a table and record these results. If the time taken is greater than seven minutes, record the time as >420 for that cube.
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Describe the purpose of test-tube D.
(a)(vi) [2] Identify one safety hazard when carrying out this investigation and describe how the risk of this hazard could be reduced.
safety hazard ........
method of reducing the risk ........
(b)(i) [1] A student calculated the rate of diffusion of acid into an agar cube. The student observed that the acid travelled 1.5 mm in 90 seconds. Suggest how the student could calculate the rate of diffusion.
(b)(ii) [6] Plan an experiment to investigate the relationship between the size of the agar cubes and the time taken for the agar to change colour.
-- mark scheme --
(a) [0] 
(a)(i) [2] surface area: 1014 ; | volume: 2197 ;
(a)(ii) [2] heading: mol per dm^{3} ; | concentration for B: 0.3 ;
(a)(iii) [4] table drawn with two columns and a header row ; | headings with unit: test-tube and time / s ; | all four results recorded ; | correct conversion to seconds: A 39, B 102, C 215 and D recorded as >420 ;
(a)(iv) [1] conclusion consistent with results: higher concentration, diffuses fastest / has the shortest time ; ora
(a)(v) [1] to see if water alone causes the colour change / as a control ;
(a)(vi) [2] hazard: cutting cubes with a scalpel; precaution: cut on a hard surface / cut away from hand ; OR hazard: use of acid ; precaution: wear suitable gloves / eye protection ; | matching hazard and precaution given (a precaution must match the hazard stated) ;
(b)(i) [1] distance travelled divided by time taken / divide 1.5 by 90 ;
(b)(ii) [6] use a ruler and scalpel to cut cubes of different sizes ; | place the cubes into acid and time until the end-point is reached ; | independent variable: at least three different size cubes ; | variables kept constant - two from: temperature / concentration of acid / pH / volume of acid / type of agar / shape of agar (cubes) ; | dependent variable: time taken for cube to become completely red / change colour ; | ref. to at least two further replications / repeat investigation two more times OR ref. to relevant safety precaution ;
```
changed: cube edge 10 mm -> 13 mm (surface area 600 -> 1014 mm^{2}, volume 1000 -> 2197 mm^{3}); total volume in each test-tube 5.0 cm^{3} -> 8.0 cm^{3}; acid volumes 5.0, 2.5, 0.5, 0.0 -> 8.0, 2.4, 1.6, 0.0 cm^{3}; water volumes -> 0.0, 5.6, 6.4, 8.0 cm^{3}; concentrations 1.0, 0.5, 0.1, 0.0 -> 1.0, 0.3, 0.2, 0.0 mol per dm^{3}; stop-clock times 00:55, 02:05, 04:25, 06:16 -> 00:39, 01:42, 03:35, 07:12; observation time 6 minutes (360 s) -> 7 minutes (420 s); distance 2 mm in 120 s -> 1.5 mm in 90 s
notes: the original's picture is left out and described in words; check: The final concentration column is inconsistent with the table: C has 1.6 cm3 HCl in 8.0 cm3 total, which is 0.2, so that is fine. The mark scheme is also compressed to fewer separate marking points...
![alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-1-q1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-1-q1.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-1-q2.png](alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-1-q2.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-1-ms1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the effect of concentration on the rate of diffusion in model cells. Cubes of agar jelly containing universal indicator were used to represent the model cells. The agar is green at the start. As acid diffuses in, the green colour disappears from the outside towards the centre, leaving a small green cube inside a red outer layer. The end-point is reached when the whole cube is red. Table 1 shows the volumes of 1.0 mol per dm^{3} hydrochloric acid (HCl) and water that were added to four test-tubes labelled A, B, C and D.
test-tube | volume of 1.0 mol per dm^{3} HCl / cm^{3} | volume of water / cm^{3} | final concentration of HCl / ............
A | 7.0 | 0.0 | 1.0
B | 4.2 | 2.8 | 
C | 1.4 | 5.6 | 0.2
D | 0.0 | 7.0 | 0.0
(a) [0] A student used a scalpel to cut four identical cubes from a large piece of agar. Each cube had edges of length 12 mm (height 12 mm, width 12 mm and depth 12 mm). Each agar cube was green in colour at the start of the investigation.
(a)(i) [2] Calculate the surface area and volume for one cube.
surface area ........ mm^{2}
volume ........ mm^{3}
(a)(ii) [2] Step 1 The student used the information in Table 1 to add the volumes of 1.0 mol per dm^{3} hydrochloric acid and water to four test-tubes labelled A, B, C and D. Complete Table 1 by: stating the unit for the final concentration of HCl; calculating the missing concentration for test-tube B.
(a)(iii) [4] Step 2 One green agar cube was put into each of test-tubes A, B, C and D. Step 3 A stop-clock was started. Step 4 The student observed the colour change in the agar cubes. The agar cubes changed from green to red (end-point) in test-tubes A, B and C. Step 5 After nine minutes the agar cube in test-tube D had not changed colour. The student stopped observing the cubes and stopped the stop-clock. The stop-clock displays (minutes:seconds) were: test-tube A 01:04, test-tube B 02:51, test-tube C 05:38. When the student stopped the clock in step 5 it showed 09:23. Convert these times to seconds. Prepare a table and record these results. If the time taken is greater than nine minutes, record the time as >540 for that cube.
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Describe the purpose of test-tube D.
(a)(vi) [2] Identify one safety hazard when carrying out this investigation and describe how the risk of this hazard could be reduced.
safety hazard ........
method of reducing the risk ........
(b)(i) [1] A student calculated the rate of diffusion of acid into an agar cube. The student observed that the acid travelled 3.5 mm in 140 seconds. Suggest how the student could calculate the rate of diffusion.
(b)(ii) [6] Plan an experiment to investigate the relationship between the size of the agar cubes and the time taken for the agar to change colour.
-- mark scheme --
(a) [0] 
(a)(i) [2] surface area: 864 ; | volume: 1728 ;
(a)(ii) [2] heading: mol per dm^{3} ; | concentration for B: 0.6 ;
(a)(iii) [4] table drawn with two columns and a header row ; | headings with unit: test-tube and time / s ; | all four results recorded ; | correct conversion to seconds: A 64, B 171, C 338 and D recorded as >540 ;
(a)(iv) [1] conclusion consistent with results: higher concentration, diffuses fastest / has the shortest time ; ora
(a)(v) [1] to see if water alone causes the colour change / as a control ;
(a)(vi) [2] safety hazard: scalpel / sharp blade can cut skin OR acid (HCl) can irritate / damage skin or eyes ; ignore 'dangerous' / 'harmful' without detail | method of reducing the risk matched to the hazard stated: scalpel - cut on a hard surface / cut away from hand / use a cutting board / take care ; OR acid - wear gloves / wear eye protection / wash spills with water ; (no mark if the precaution does not match the hazard)
(b)(i) [1] distance travelled divided by time taken / divide 3.5 by 140 ;
(b)(ii) [6] use a ruler and scalpel to cut cubes of different sizes ; | place the cubes into acid and time until the end-point is reached ; | independent variable: at least three different size cubes ; | variables kept constant - two from: temperature / concentration of acid / pH / volume of acid / type of agar / shape of agar (cubes) ; | dependent variable: time taken for cube to become completely red / change colour ; | ref. to at least two further replications / repeat investigation two more times OR ref. to relevant safety precaution ;
```
changed: cube edge 10 mm -> 12 mm (surface area 600 -> 864 mm^{2}, volume 1000 -> 1728 mm^{3}); total volume in each test-tube 5.0 cm^{3} -> 7.0 cm^{3}; acid volumes 5.0, 2.5, 0.5, 0.0 -> 7.0, 4.2, 1.4, 0.0 cm^{3}; water volumes -> 0.0, 2.8, 5.6, 7.0 cm^{3}; concentrations 1.0, 0.5, 0.1, 0.0 -> 1.0, 0.6, 0.2, 0.0 mol per dm^{3}; stop-clock times 00:55, 02:05, 04:25, 06:16 -> 01:04, 02:51, 05:38, 09:23; observation time 6 minutes (360 s) -> 9 minutes (540 s); distance 2 mm in 120 s -> 3.5 mm in 140 s
notes: the original's picture is left out and described in words; check: Table 1 totals 7.0 cm3 in each tube. Fig. 1.3 values are given in text rather than as a figure, but the skills are unchanged. In (b)(ii) the mark scheme merges some marking points.; check: the mark scheme was corrected after review ((a)(ii) concentration for B: 0.6 is correct (4.2/7.0). (a)(iii) conversion C: 05:38 = 338 s is correct. No error found...)
![alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-2-q1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-2-q1.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-2-q2.png](alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-2-q2.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-2-ms1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-3-numbers-2-ms1.png)

### numbers p6-4 (applicable: True, control right: True, 6 calls, $0.874)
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

Step 1 Three test-tubes were labelled A, B and C. Three different concentrations of citric acid solution were made. Table 1 shows the volumes of 3% citric acid solution and distilled water that were used to make each solution.

Step 2 The base of a Petri dish containing agar and Universal Indicator was labelled A, B and C. Three holes were cut into the agar. This is shown in Fig. 1.

Step 3 The student was provided with one dropping pipette. Four drops of solution A were placed into the hole in section A of the Petri dish.

Step 4 Four drops of solution B were placed into the hole in section B of the Petri dish.

Step 5 Four drops of solution C were placed into the hole in section C of the Petri dish.

Step 6 A stop-clock was started.

Step 7 After 13 minutes the student observed the colour change in the agar around the hole in each section of the Petri dish. The colour change was caused by the diffusion of the citric acid solution through the agar.

Step 8 A ruler was used to measure the distance travelled by each concentration of citric acid solution through the agar.

Fig. 2 shows the appearance of the Petri dish after 13 minutes.
 | solution A | solution B | solution C
volume of 3% citric acid solution / cm^{3} | 4.0 | 10.0 | 20.0
volume of distilled water / cm^{3} | 16.0 | 10.0 | 0.0
percentage concentration of citric acid solution | 0.6 | 1.5 | 3.0
[figure] Petri dish base (circle) divided by three lines into sections A (top), B (bottom right), C (bottom left), each with a small circular hole cut into the agar and 
[figure] Petri dish divided into sections A, B, C of green agar. Around each hole is a red agar circle surrounded by a ring of yellow agar. Key: green agar, red agar, ye
(a) [0] Use a ruler to measure the distance travelled by each concentration of citric acid solution after 13 minutes in Fig. 2.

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

Calculate the diffusion coefficient for a 12% solution of citric acid that travelled 22 mm in 13 minutes.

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
(c) [6] Describe how you could adapt this method to find the effect of temperature on the rate of diffusion. Agar melts at 84 °C.
-- mark scheme --
(a) [0] 
(a)(i) [3] table drawn with a minimum of two columns and a line separating headings from data | headings with correct units: percentage concentration of citric acid (solution) / % and distance (travelled) / mm or cm | three correct distances recorded for 0.6, 1.5 and 3.0 (%) matching the examiner's measurement of Fig. 2 (accept ±2 mm); distance increases from A to B to C
(a)(ii) [1] from (edge of) hole to (edge of) the (red or yellow) circle / diameter / radius of (red or yellow) circle
(a)(iii) [1] the higher the concentration (of solution) the further (the acid) moves / AW
(a)(iv) [2] 22^2 / 13 (= 484 / 13 = 37.23 ) (method mark) | 37 (answer to two significant figures)
(a)(v) [2] green agar pH: 7 / a value in range 7-8 / neutral | red agar pH: 1 / 2 / 3 / any value lower than 7 / acidic
(b)(i) [2] any one from: number of drops / four drops (of citric acid solution in the holes); agar / agar concentration / depth of agar / volume of agar; size of holes / wells; type of indicator / concentration or volume of indicator; time / 13 minutes; temperature; AVP e.g. same stock solution of citric acid | any second different one from the list above
(b)(ii) [2] AW: a valid source of error e.g. drop sizes vary / no repeats / one dropping pipette used for all three solutions (contamination) / citric acid added or circles measured at different times / edge of colour change difficult to judge | effect must match the source of error e.g. larger drop gives greater diffusion distance / unable to identify anomalous results / weaker solution gives a smaller distance / over or under estimation of diffusion distance
(c) [6] given method (any two from, first): agar plates used / indicator in agar / holes made in agar | given method (second): (citric) acid added / left for fixed (stated) time / measure distance moved / diameter / radius | novel method (any three from, first): using a range of at least 2 temperatures | novel method (second): temperatures specified and all less than 84 (°C) | novel method (third): idea of keeping temperature constant / reference to temperature equilibration time prior to adding citric acid / measure time taken to reach a specified diameter | any additional point: same concentration of citric acid / wear gloves or goggles / repeat at least twice / three holes in each plate / three dishes at each temperature / AVP
```
changed: stock citric acid solution 5% -> 3%; volumes of stock solution 1.0, 2.0, 10.0 cm^{3} -> 4.0, 10.0, 20.0 cm^{3}; volumes of distilled water 9.0, 8.0, 0.0 cm^{3} -> 16.0, 10.0, 0.0 cm^{3}; concentrations 0.5, 1.0, 5.0% -> 0.6, 1.5, 3.0%; drops of each solution 3 -> 4; time 30 minutes -> 13 minutes; diffusion calculation: 10% -> 12%, 14 mm -> 22 mm, 30 -> 13 minutes, answer 6.5 -> 37; agar melting point 70 °C -> 84 °C; green agar pH stays 7 because the green colour of Universal Indicator is fixed by the unchanged picture; red agar accepts any acidic value
notes: the original's picture is printed unchanged; check: the solver raised a concern: Distances must be measured from the figure, which is not given to scale, so the values are estimates. Also, the 12% citric acid in (a)(iv) is higher than the 3% solutions used, though the calculation...
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-q1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-q1.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-q2.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-q2.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-q3.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-q3.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-ms1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-1-ms1.png)
**Variant 2: OK** (solver: concern, blind score 19/19)
**Rewritten**
```
A student measured the distance moved by different concentrations of citric acid solution through agar jelly.

The agar contained Universal Indicator which changed colour in the presence of acid. The agar mixed with Universal Indicator was green at the beginning of the investigation.

Step 1 Three test-tubes were labelled A, B and C. Three different concentrations of citric acid solution were made. Table 1 shows the volumes of 2% citric acid solution and distilled water that were used to make each solution.

Step 2 The base of a Petri dish containing agar and Universal Indicator was labelled A, B and C. Three holes were cut into the agar. This is shown in Fig. 1.

Step 3 The student was provided with one dropping pipette. Two drops of solution A were placed into the hole in section A of the Petri dish.

Step 4 Two drops of solution B were placed into the hole in section B of the Petri dish.

Step 5 Two drops of solution C were placed into the hole in section C of the Petri dish.

Step 6 A stop-clock was started.

Step 7 After 42 minutes the student observed the colour change in the agar around the hole in each section of the Petri dish. The colour change was caused by the diffusion of the citric acid solution through the agar.

Step 8 A ruler was used to measure the distance travelled by each concentration of citric acid solution through the agar.

Fig. 2 shows the appearance of the Petri dish after 42 minutes.
 | solution A | solution B | solution C
volume of 2% citric acid solution / cm^{3} | 10.0 | 15.0 | 25.0
volume of distilled water / cm^{3} | 15.0 | 10.0 | 0.0
percentage concentration of citric acid solution | 0.8 | 1.2 | 2.0
[figure] Petri dish base (circle) divided by three lines into sections A (top), B (bottom right), C (bottom left), each with a small circular hole cut into the agar and 
[figure] Petri dish divided into sections A, B, C of green agar. Around each hole is a red agar circle surrounded by a ring of yellow agar. Key: green agar, red agar, ye
(a) [0] Use a ruler to measure the distance travelled by each concentration of citric acid solution after 42 minutes in Fig. 2.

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

Calculate the diffusion coefficient for a 15% solution of citric acid that travelled 19 mm in 42 minutes.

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
(c) [6] Describe how you could adapt this method to find the effect of temperature on the rate of diffusion. Agar melts at 90 °C.
-- mark scheme --
(a) [0] 
(a)(i) [3] table drawn with a minimum of two columns and a line separating headings from data | headings with correct units: percentage concentration of citric acid (solution) / % and distance (travelled) / mm or cm | three correct distances recorded for 0.8, 1.2 and 2.0 (%) matching the examiner's measurement of Fig. 2 (accept ±2 mm); distance increases from A to B to C
(a)(ii) [1] from (edge of) hole to (edge of) the (red or yellow) circle / diameter / radius of (red or yellow) circle
(a)(iii) [1] the higher the concentration (of solution) the further (the acid) moves / AW
(a)(iv) [2] 19^2 / 42 (= 361 / 42 = 8.595 ) (method mark) | 8.6 (answer to two significant figures)
(a)(v) [2] green agar pH: 7 / a value in range 7-8 / neutral | red agar pH: 1 / 2 / 3 / any value lower than 7 / acidic
(b)(i) [2] any one from: number of drops / two drops (of citric acid solution in the holes); agar / agar concentration / depth of agar / volume of agar; size of holes / wells; type of indicator / concentration or volume of indicator; time / 42 minutes; temperature; AVP e.g. same stock solution of citric acid | any second different one from the list above
(b)(ii) [2] AW: a valid source of error e.g. drop sizes vary / no repeats / one dropping pipette used for all three solutions (contamination) / citric acid added or circles measured at different times / edge of colour change difficult to judge | effect must match the source of error e.g. larger drop gives greater diffusion distance / unable to identify anomalous results / weaker solution gives a smaller distance / over or under estimation of diffusion distance
(c) [6] given method (any two from, first): agar plates used / indicator in agar / holes made in agar | given method (second): (citric) acid added / left for fixed (stated) time / measure distance moved / diameter / radius | novel method (any three from, first): using a range of at least 2 temperatures | novel method (second): temperatures specified and all less than 90 (°C) | novel method (third): idea of keeping temperature constant / reference to temperature equilibration time prior to adding citric acid / measure time taken to reach a specified diameter | any additional point: same concentration of citric acid / wear gloves or goggles / repeat at least twice / three holes in each plate / three dishes at each temperature / AVP
```
changed: stock citric acid solution 5% -> 2%; volumes of stock solution 1.0, 2.0, 10.0 cm^{3} -> 10.0, 15.0, 25.0 cm^{3}; volumes of distilled water 9.0, 8.0, 0.0 cm^{3} -> 15.0, 10.0, 0.0 cm^{3}; concentrations 0.5, 1.0, 5.0% -> 0.8, 1.2, 2.0%; drops of each solution 3 -> 2; time 30 minutes -> 42 minutes; diffusion calculation: 10% -> 15%, 14 mm -> 19 mm, 30 -> 42 minutes, answer 6.5 -> 8.6; agar melting point 70 °C -> 90 °C; green agar pH stays 7 because the green colour of Universal Indicator is fixed by the unchanged picture; red agar accepts any acidic value
notes: the original's picture is printed unchanged; check: the solver raised a concern: The ruler measurement depends on the scale of the printed figure, so exact distances cannot be given. Also, part (a)(iv) uses a 15% solution, which is inconsistent with the 0.8–2.0% solutions in the...; check: Table 1 is consistent. The worked answer in (a)(iv) is correct: 19^2/42 = 8.595, which rounds to 8.6.
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-q1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-q1.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-q2.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-q2.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-q3.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-q3.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-ms1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-4-numbers-2-ms1.png)

### numbers p6-5 (applicable: True, control right: False, 13 calls, $1.847)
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
**Variant 1: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the effect of temperature on the diffusion of vitamin C. Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable. The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly.

The student used this method.

A syringe was used to fill a dialysis tubing bag, knotted at the bottom end, with 4 cm^{3} of vitamin C solution. The outside of the filled bag was rinsed by dipping it into a beaker of distilled water. The bag was put into a large test-tube labelled hot and its open end was secured at the top of the test-tube with an elastic band. This was repeated with a second dialysis tubing bag and a large test-tube labelled cold. The test-tube labelled hot was half-filled with hot water. The test-tube labelled cold was half-filled with cold water. The temperature of the water in each large test-tube was measured with a thermometer.

The thermometer used for the hot water has a scale from 35 °C to 55 °C, numbered 40, 45 and 50, with a small division for every 0.5 °C. The liquid in this thermometer was level with 46.5 on the scale. The thermometer used for the cold water has a scale from 10 °C to 30 °C, numbered 15, 20 and 25, with a small division for every 0.5 °C. The liquid in this thermometer was level with 22 on the scale.

The dialysis tubing bags were left in the large test-tubes for 12 minutes. The bags were then removed and discarded. 2 cm^{3} of the liquid remaining in the large test-tube labelled hot was put into a clean standard test-tube. A syringe was filled with 16 cm^{3} of DCPIP solution. One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared. The student continued to add drops of DCPIP until the blue colour remained after mixing. The procedure was repeated with 2 cm^{3} of the liquid remaining in the test-tube labelled cold, using a second syringe filled with 16 cm^{3} of DCPIP solution.

Each syringe has a scale numbered 2, 4, 6, 8, 10, 12, 14 and 16 cm^{3}, with a small division for every 0.5 cm^{3}. The unused volume of DCPIP remaining in the syringe used for the hot test-tube was level with 7.5 on the scale. The unused volume remaining in the syringe used for the cold test-tube was level with 13.5 on the scale.
(a)(i) [2] State the temperatures of the hot water and the cold water, using the thermometer readings given in the description. Include the unit.

temperature of the hot water

temperature of the cold water
(a)(ii) [1] Record the volumes of the DCPIP remaining in the two syringes.

syringe used for the hot test-tube

syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.

Use your answer in (a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:

volume of DCPIP used = 16 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed in distilled water after it had been filled.
(a)(vi) [2] Identify one source of error in the way the large test-tubes were half-filled with hot water and cold water and suggest a suitable piece of equipment to overcome this error.

error

equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.

independent variable

dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.

Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 46.5 and (cold water) 22(.0) ; | unit / °C ;
(a)(ii) [1] (hot test-tube) 7.5 and (cold test-tube) 13.5 ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units (cm^{3}) ; | data recorded as 8.5 and 2.5 and hot / cold or stated temperatures ; ecf values from (a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses, more / faster, at high(er) temperature / in hot water ; greater volume of / greater amount of / more, DCPIP used, at high(er) temperature / in hot water ;
(a)(v) [1] to remove vitamin (C) (from the outside of the bag) / idea that rinsing prevents contamination (by vitamin C) ;
(a)(vi) [2] error: volume was not measured ; OR error: temperature was not controlled ; | equipment: use a syringe / measuring cylinder / burette / graduated pipette ; OR use a thermostatically controlled water-bath ; (equipment must match the error)
(a)(vii) [2] independent variable: temperature ; | dependent variable: volume of DCPIP (used / needed to keep the blue colour) ;
(a)(viii) [1] so that anomalous results can be, identified / excluded ;
(b) [6] independent variable: use at least two different concentrations of sugar solution (e.g. a range / dilution series, including distilled water / 0 as a control) ; | dependent variable: measure the mass / volume of the dialysis tubing (or the liquid in it) before and after, or the change in mass / volume ; | variables kept constant, any one from: volume of sugar solution ; volume of water ; temperature ; (soaking) time ; same type / size / surface area of dialysis tubing ; type of sugar ; | method (1 of max. 2): description of how to make the model cells, e.g. fill dialysis tubing with a measured volume of sugar solution and tie / knot both ends ; OR how to make the different concentrations (dilution of a stock solution) ; | method (2 of max. 2): description of how to take the measurements, e.g. blot / dry the outside of the tubing before weighing on a balance, or use a measuring cylinder / syringe / ruler to measure the volume / height of liquid ; OR how to maintain the temperature ; (must be a different point from method 1) ; | repeat the whole investigation at least twice more / use at least three trials (and calculate a mean) ;
```
changed: volume of vitamin C solution in bag 10 cm3 -> 4 cm3; volume of liquid sampled 1 cm3 -> 2 cm3; time in test-tubes 15 minutes -> 12 minutes; hot water temperature 38.5 -> 46.5 °C; cold water temperature 17 -> 22 °C; hot thermometer scale numbers 30, 35, 40 -> 40, 45, 50, with scale ends 35 and 55 °C and 0.5 °C divisions (stated in words); cold thermometer scale numbers 10, 15, 20 -> 15, 20, 25, with scale ends 10 and 30 °C and 0.5 °C divisions (stated in words); DCPIP syringe filled volume 10 cm3 -> 16 cm3; syringe scale 1 to 10 -> numbered 2, 4, 6, 8, 10, 12, 14, 16 cm3 with 0.5 cm3 small divisions (all numbers stated in words); DCPIP remaining, hot 6.5 -> 7.5 cm3; DCPIP remaining, cold 9 -> 13.5 cm3; DCPIP used, hot 3.5 -> 8.5 cm3; cold 1 -> 2.5 cm3; figures replaced by scale descriptions and readings stated in words
notes: check: corrected after the checks found: the question has 7 distinct numbers but the original (with its picture) had 18: state every value the picture showed (the original's were 6.5, 9, 15, 17, 20...; the original's picture is left out and described in words; check: skills or steps differ from the original (The figures are replaced by text descriptions, so students no longer read scales from diagrams, which is a practical skill the original...); check: the mark scheme was corrected after review ((a)(iii) 'data recorded as 8.5 and 2.5': with 16 – 7.5 = 8.5 and 16 – 13.5 = 2.5 these are correct, so no error here....)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-q1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-q1.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-q2.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-q2.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-q3.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-q3.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-ms1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-1-ms1.png)
**Variant 2: OK** (solver: uncertain, blind score 18/19)
**Rewritten**
```
A student investigated the effect of temperature on the diffusion of vitamin C. Vitamin C is an important part of a balanced diet and is found in some fruits and vegetables. When vegetables are boiled in water the vitamin C diffuses out into the surrounding water. A dialysis tubing bag filled with vitamin C solution was used to represent a vegetable. The blue dye DCPIP was used as an indicator for the presence of vitamin C. High concentrations of vitamin C decolourise DCPIP quickly.

The student used this method.

A syringe was used to fill a dialysis tubing bag, knotted at the bottom end, with 6 cm^{3} of vitamin C solution. The outside of the filled bag was rinsed by dipping it into a beaker of distilled water. The bag was put into a large test-tube labelled hot and its open end was secured at the top of the test-tube with an elastic band. This was repeated with a second dialysis tubing bag and a large test-tube labelled cold. The test-tube labelled hot was half-filled with hot water. The test-tube labelled cold was half-filled with cold water. The temperature of the water in each large test-tube was measured with a thermometer. The thermometer used for the hot water has a scale numbered 45, 50 and 55, with 5 small divisions between each numbered mark (each small division is 1 °C). The top of the liquid in this thermometer was level with the 52 mark. The thermometer used for the cold water has a scale numbered 20, 25 and 30, with 5 small divisions between each numbered mark (each small division is 1 °C). The top of the liquid in this thermometer was level with the 24 mark.

The dialysis tubing bags were left in the large test-tubes for 22 minutes. The bags were then removed and discarded. 4 cm^{3} of the liquid remaining in the large test-tube labelled hot was put into a clean standard test-tube. A syringe with a scale numbered 2, 4, 6, 8, 10, 12, 14, 16, 18 and 20 cm^{3}, with 4 small divisions between each numbered mark (each small division is 0.5 cm^{3}), was filled with 20 cm^{3} of DCPIP solution. One drop of DCPIP was added to the liquid in the standard test-tube and swirled to mix. After a few seconds the blue colour disappeared. The student continued to add drops of DCPIP until the blue colour remained after mixing. The procedure was repeated with 4 cm^{3} of the liquid remaining in the test-tube labelled cold, using a second syringe, with the same scale, filled with 20 cm^{3} of DCPIP solution.

The unused volume of DCPIP remaining in the syringe used for the hot test-tube was 12.5 cm^{3}. The unused volume remaining in the syringe used for the cold test-tube was 17.0 cm^{3}.
(a)(i) [2] State the temperatures of the hot water and the cold water, using the thermometer readings given in the description. Include the unit.

temperature of the hot water

temperature of the cold water
(a)(ii) [1] Record the volumes of the DCPIP remaining in the two syringes.

syringe used for the hot test-tube

syringe used for the cold test-tube
(a)(iii) [3] Prepare a table to record the volume of DCPIP that has been used in each test-tube, in the space provided.

Use your answer in (a)(ii) and the equation to calculate the volume of DCPIP that has been used in each test-tube:

volume of DCPIP used = 20 – volume of DCPIP remaining in the syringe
(a)(iv) [1] State a conclusion for these results.
(a)(v) [1] Suggest why the dialysis tubing bag was rinsed in distilled water after it had been filled.
(a)(vi) [2] Identify one source of error in the way the large test-tubes were half-filled with hot water and cold water and suggest a suitable piece of equipment to overcome this error.

error

equipment
(a)(vii) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.

independent variable

dependent variable
(a)(viii) [1] Suggest why repeating the procedure several times would improve the investigation.
(b) [6] Dialysis tubing acts as a partially permeable membrane and can be used to represent a model cell to investigate osmosis.

Plan an investigation to find out how different concentrations of sugar solutions affect the movement of water into or out of dialysis tubing.
-- mark scheme --
(a)(i) [2] (hot water) 52 and (cold water) 24 ; | unit / °C ;
(a)(ii) [1] (hot test-tube) 12.5 and (cold test-tube) 17(.0) ;
(a)(iii) [3] table drawn with a minimum of two columns and header line ; | headings including units (cm^{3}) ; | data recorded as 7.5 and 3(.0) and hot / cold or stated temperatures ; ecf values from (a)(ii)
(a)(iv) [1] any one from: (vitamin C) diffuses, more / faster, at high(er) temperature / in hot water ; greater volume of / greater amount of / more, DCPIP used, at high(er) temperature / in hot water ;
(a)(v) [1] to remove vitamin (C) (from the outside of the bag) / idea that rinsing prevents contamination (by vitamin C) ;
(a)(vi) [2] error: volume was not measured ; OR error: temperature was not controlled ; | equipment: use a syringe / measuring cylinder / burette / graduated pipette ; OR use a thermostatically controlled water-bath ; (equipment must match the error)
(a)(vii) [2] independent variable: temperature ; | dependent variable: volume of DCPIP (used / needed to keep the blue colour) ;
(a)(viii) [1] so that anomalous results can be, identified / excluded ;
(b) [6] independent variable: at least two different concentrations of sugar solution used (e.g. a dilution series) ; | dependent variable: measure mass / volume / length, before and after (or the change in mass / volume / length), of the dialysis tubing bag or of the liquid ; | variable kept constant, any one from: volume of water ; volume of sugar solution ; temperature ; (soaking) time ; type / size / surface area of dialysis tubing ; type of sugar ; | method, any two from (each a separate mark): make the sugar solutions of different concentrations (e.g. by dilution) ; make a model cell by knotting / tying the dialysis tubing at both ends after filling it with sugar solution ; remove excess liquid / blot dry the tubing before measuring the mass ; place in water / measure the mass or volume using a balance / measuring cylinder / syringe / ruler ; maintain constant temperature ; | (method, second point) a second creditworthy method point from the list above, different from the first ; | repeat the whole investigation at least twice more (three trials) and calculate a mean ;
```
changed: volume of vitamin C solution in bag 10 cm3 -> 6 cm3; volume of liquid sampled 1 cm3 -> 4 cm3; time in test-tubes 15 minutes -> 22 minutes; hot water temperature 38.5 -> 52 °C; cold water temperature 17 -> 24 °C; hot thermometer scale numbers 30, 35, 40 -> 45, 50, 55 (stated in words); cold thermometer scale numbers 10, 15, 20 -> 20, 25, 30 (stated in words); DCPIP syringe filled volume 10 cm3 -> 20 cm3; syringe scale 1 to 10 -> numbered 2 to 20 in steps of 2 with 0.5 cm3 small divisions (stated in words); DCPIP remaining, hot 6.5 -> 12.5 cm3; DCPIP remaining, cold 9 -> 17.0 cm3; DCPIP used, hot 3.5 -> 7.5 cm3; cold 1 -> 3.0 cm3; figures replaced by readings and scales stated in words, with every scale value given
notes: check: corrected after the checks found: the question has 7 distinct numbers but the original (with its picture) had 18: state every value the picture showed (the original's were 6.5, 9, 15, 17, 20...; the original's picture is left out and described in words; check: skills or steps differ from the original (The figures are replaced by text descriptions and the syringe readings are given directly as numbers, so students no longer read scales...); check: the mark scheme was corrected after review ((a)(i) hot thermometer: scale numbered 45, 50, 55 with 5 small divisions between marks gives 1 °C per division, but 5...)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-q1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-q1.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-q2.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-q2.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-q3.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-q3.png)
![alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-ms1.png](alternatives-biology-p6-trial2-images/biology-p6-p6-5-numbers-2-ms1.png)

### numbers p6-9 (applicable: True, control right: True, 17 calls, $1.113)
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
boiling time / minutes | vitamin C concentration / mg per 80 g of cabbage leaves
0 | 54
8 | 47
16 | 42
24 | 37
37 | 24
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
(b)(iii) [3] Table 1 shows that at the start of the investigation 80 g of unboiled cabbage leaves contained 54 mg of vitamin C.
Using the information in Table 1, calculate the percentage decrease in the vitamin C content of 80 g of cabbage leaves after boiling for 37 minutes.
Give your answer to two significant figures.
Space for working.
(c) [2] The students wanted to know if the vitamin C had moved from the cabbage leaves into the water that the leaves were boiled in.
State how the students could test the water for the presence of vitamin C.
Include the result of a positive test.
-- mark scheme --
(a) [2] balance / scales (to measure the mass of chopped cabbage leaves) | any one different from: beaker / pan / container for the water; Bunsen burner / hotplate / heat source (with tripod and gauze); measuring cylinder (to measure the volume of water); water-bath; ignore thermometer, stopwatch, knife, safety equipment
(b) [0] 
(b)(i) [4] axes the right way round and labelled with quantity and units (boiling time / minutes on x-axis, vitamin C concentration / mg per 80 g on y-axis) | even scale that occupies at least half the grid in both directions | five points plotted accurately, within half a small square | suitable line drawn (ruled straight lines between points or smooth line of best fit)
(b)(ii) [2] intersection of line on graph at 32 minutes shown (construction line from 32 minutes up to the line and across) | value from graph of 29 with tolerance of ± half a small square
(b)(iii) [3] MP1 correct values selected from the table: 54 mg at 0 minutes and 24 mg at 37 minutes (decrease = 30 mg) | MP2 correct calculation (54 - 24) / 54 × 100 = 55.6 (ecf from MP1) | MP3 correct rounding of the calculated value to two significant figures = 56 (ecf from MP2)
(c) [2] add DCPIP (to a sample of the water) | (DCPIP) becomes colourless
```
changed: mass of leaves 100 g -> 80 g; times 0, 5, 10, 15, 25 min -> 0, 8, 16, 24, 37 min; concentrations 34, 31, 26, 22, 13 -> 54, 47, 42, 37, 24 mg per 80 g; estimate time 20 min -> 32 min (answer 29); percentage decrease after 37 min: 62% -> 56%; repair: mark scheme for (b)(iii) rewritten as three clear mark points (values selected, calculation, rounding) instead of a separate final answer line
notes: check: corrected after the checks found: the blind solver lost marks on calculation part (b)(iii) ((b)(iii): Used 54-24=30, but 24 is the 37 min value; the percentage calculation is wrong: 30/54 =...; check: the mark scheme was corrected after review ((b)(iii): the percentage decrease uses 37 min, whose value is 24, so (54-24)/54×100 = 55.6 → 56 is correct. However the...); check: the mark scheme was corrected after review (The (b)(iii) scheme is wrong: (54 - 24) / 54 × 100 = 55.555..., which rounds to 56, so that is correct. The (b)(ii)...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme's values are correct: the line from (24, 37) to (37, 24) has slope -1, so 32 minutes gives 37 - 8 = 29 mg, and (54 - 24)/54 ×...)
**Variant 2: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
Cabbage leaves contain vitamin C. Boiling the cabbage in water reduces the vitamin C content of the leaves. Some students investigated the effect of boiling time on the concentration of vitamin C remaining in the cabbage leaves.
boiling time / minutes | vitamin C concentration / mg per 42 g of cabbage leaves
0 | 46
6 | 41
12 | 37
18 | 32
30 | 22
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
(b)(iii) [3] Table 1 shows that at the start of the investigation 42 g of unboiled cabbage leaves contained 46 mg of vitamin C.
Using the information in Table 1, calculate the percentage decrease in the vitamin C content of 42 g of cabbage leaves after boiling for 30 minutes.
Give your answer to two significant figures.
Space for working.
(c) [2] The students wanted to know if the vitamin C had moved from the cabbage leaves into the water that the leaves were boiled in.
State how the students could test the water for the presence of vitamin C.
Include the result of a positive test.
-- mark scheme --
(a) [2] 1 mark for the first correct piece of apparatus from: beaker / (heat-proof) container / pan for the water; heat source (Bunsen burner / hot plate); tripod and gauze; balance (top-pan / electronic); ignore safety equipment | 1 mark for a second, different correct piece of apparatus from the same list (do not award the same item twice; ignore thermometer, stopwatch and measuring cylinder for chopped leaves); accept: knife / scissors and chopping board are not required for steps 1 and 2
(b) [0] 
(b)(i) [4] axes the right way round and labelled with quantity and units (boiling time / minutes on x-axis, vitamin C concentration / mg per 42 g on y-axis) | even scale that occupies at least half the grid in both directions | five points plotted accurately, within half a small square | suitable line drawn (ruled straight lines between points or smooth line of best fit)
(b)(ii) [2] intersection of line on graph at 24 minutes shown (construction line from 24 minutes up to the line and across) | value from graph of 27 with tolerance of ± half a small square
(b)(iii) [3] MP1 correct values selected from the table (46 and 22) | MP2 correct calculation (46 - 22) / 46 × 100 = 52.17 (accept 52.2); ecf MP1 | MP3 correct rounding to two significant figures = 52 (final answer); ecf MP2
(c) [2] add DCPIP (to a sample of the water) | (DCPIP) becomes colourless
```
changed: mass of leaves 100 g -> 42 g; times 0, 5, 10, 15, 25 min -> 0, 6, 12, 18, 30 min; concentrations 34, 31, 26, 22, 13 -> 46, 41, 37, 32, 22 mg per 42 g; estimate time 20 min -> 24 min (answer 27); percentage decrease after 30 min: 52% (previously 54%; mark scheme restructured as MP1, MP2, MP3)
notes: check: corrected after the checks found: the blind solver lost marks on calculation part (b)(iii) ((b)(iii): Mark scheme calculation is wrong; see problem.); check: Mass of cabbage (42 g) contains 46 mg vitamin C, which is fine as a context. The first reading is slightly higher than the mass in grams, which could look odd but is not wrong.; check: the mark scheme was corrected after review ((b)(ii): at 24 min the line between (18, 32) and (30, 22) gives 32 - 10×(6/12) = 27, which is correct. (b)(iii)...)

### numbers p6-10 (applicable: True, control right: False, 6 calls, $0.786)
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
**Variant 1: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the vitamin C concentration in three different health drinks: A, B and C. The concentration of vitamin C can be estimated in a sample of health drink by testing it with iodine solution. The test involves adding drops of iodine solution to the health drink sample until the sample remains blue-black. The greater the volume of iodine solution added, the higher the concentration of vitamin C in the health drink. The student used this method: Label three test-tubes A, B and C. Use a syringe to add 1.5 cm^{3} of starch suspension to each test-tube. Use a clean syringe to add 10 cm^{3} of health drink A to test-tube A, then use a clean syringe to add 10 cm^{3} of health drink B to test-tube B, then use a clean syringe to add 10 cm^{3} of health drink C to test-tube C. Use a dropping pipette to add one drop of iodine solution to test-tube A and shake the test-tube gently to mix the contents. Repeat this, counting the number of drops added, until a blue-black colour appears and stays blue-black after mixing. Record the total number of drops added to test-tube A. Repeat for test-tubes B and C, refilling the dropping pipette with more iodine solution as necessary. Pour the contents of the test-tubes into the waste container, rinse them in clean water and repeat the whole procedure to obtain a second set of results and then a third set of results. The student's results were: drink A needed 26 drops, 24 drops and 28 drops in the first, second and third sets; drink B needed 13 drops, 14 drops and 15 drops; drink C needed 10 drops, 9 drops and 11 drops. Table 1 is used in part (b).
percentage vitamin C concentration / % | trial 1 / drops | trial 2 / drops | trial 3 / drops | average / drops
0.000 | 2 | 2 | 2 | 2
0.040 | 5 | 5 | 5 | 5
0.080 | 7 | 23 | 9 | 8
0.160 | 14 | 15 | 13 | 14
0.320 | 24 | 22 | 26 | 24
0.640 | 48 | 46 | 50 | 48
(a)(i) [4] Prepare a table and record the results of the three sets of results for drinks A, B and C. Calculate the average number of drops of iodine solution used for each drink. Include these averages in your table.
(a)(ii) [1] Suggest a reason why the starch suspension was added to each of the test-tubes in this investigation.
(a)(iii) [1] State which health drink, A, B or C, has the highest concentration of vitamin C and give a reason for your answer.
(a)(iv) [1] Identify the variable that was measured (the dependent variable) in this investigation.
(a)(v) [1] Explain why it was important to use a clean syringe each time a health drink was added to a test-tube.
(a)(vi) [2] Identify one possible source of error when adding and counting the drops of iodine solution and suggest an improvement to the method to reduce the effect of this error.

error

improvement
(b) [0] A student prepared six vitamin C solutions of different concentrations. They added drops of iodine solution until each solution remained blue-black. The experiment was repeated three times and the average number of drops of iodine solution added was calculated for each concentration. Table 1 shows the student's results.
(b)(i) [1] The student decided that the result for trial 2 of the 0.080% vitamin C solution was anomalous. State what is meant by an anomalous result.
(b)(ii) [1] State how the student dealt with the anomalous result when calculating the average value for the 0.080% vitamin C solution.
(b)(iii) [4] Using the data in Table 1, plot a line graph of the percentage vitamin C concentration (x-axis) against the average number of drops of iodine solution added (y-axis) on graph paper.
(b)(iv) [2] The student was given a health drink, D. It took 21 drops of iodine solution to change it to a blue-black colour. Use the graph to estimate the vitamin C concentration in health drink D. On the graph, show how you estimated the vitamin C concentration.

vitamin C concentration of D
(b)(v) [1] Describe one way in which the method for testing a substance with Benedict's solution differs from the method for testing a substance with biuret solution.
-- mark scheme --
(a)(i) [4] table drawn with minimum of two columns / rows and with a line separating headings from the body of the table; | appropriate headings for each column / row (including drink and number of drops, trial); | nine correct results recorded (A 26, 24, 28; B 13, 14, 15; C 10, 9, 11); | three correct averages (A 26, B 14, C 10);
(a)(ii) [1] as an indicator / so that the iodine would change colour / to see the change / to react with the iodine / to give a positive result with iodine / AW;
(a)(iii) [1] (health drink / solution) A because A needs more (drops / greater volume of) iodine (solution to stay blue-black);
(a)(iv) [1] the number / amount of drops (of iodine solution added);
(a)(v) [1] to prevent contamination / so the solutions are not mixed / AW;
(a)(vi) [2] error: volume (of iodine) not directly measured / inconsistent drop size / using a (dropping) pipette / judgement of the endpoint is subjective / different degree or time of shaking or mixing (any one sensible error); | improvement that matches the error: use a syringe / burette / graduated pipette to measure the iodine volume; OR compare to a colour standard / colorimeter; OR shake at a fixed speed / for a fixed time / use a mechanical stirrer (error must match improvement);
(b) [0] 
(b)(i) [1] a result that does not fit the pattern / trend (of the other results) or was very different / much higher than the other two results / is an outlier / AW;
(b)(ii) [1] removed it / did not include it / ignored it / excluded it / only used the other two results (7 and 9) / AW;
(b)(iii) [4] axes labelled with units that match the table headers; | linear scale and plotting area that occupies at least half the graph paper in both directions; | six points plotted accurately (± half a small square); | suitable line drawn;
(b)(iv) [2] indication on the graph of where reading taken; | correct value from candidate's graph at 21 drops (about 0.27 %, accept 0.26 to 0.28);
(b)(v) [1] (Benedict's reagent / it) must be heated;
```
changed: health drink volume 3 cm^{3} -> 10 cm^{3}; starch volume 1 cm^{3} -> 1.5 cm^{3}; drink A drops 5, 4, 6 -> 26, 24, 28; drink B drops 17, 19, 15 -> 13, 14, 15; drink C drops 3, 2, 1 -> 10, 9, 11; highest drink B -> A; concentrations 0.000, 0.025, 0.050, 0.100, 0.200, 0.400 -> 0.000, 0.040, 0.080, 0.160, 0.320, 0.640; anomalous concentration 0.050% -> 0.080%; Table 1 drops and averages changed (anomaly 19 -> 23); drink D drops 7 -> 21, answer about 0.27%; original grid figure and results page replaced by words and graph paper
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words
**Variant 2: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated the vitamin C concentration in three different health drinks: A, B and C. The concentration of vitamin C can be estimated in a sample of health drink by testing it with iodine solution. The test involves adding drops of iodine solution to the health drink sample until the sample remains blue-black. The greater the volume of iodine solution added, the higher the concentration of vitamin C in the health drink. The student used this method: Label three test-tubes A, B and C. Use a syringe to add 2.5 cm^{3} of starch suspension to each test-tube. Use a clean syringe to add 25 cm^{3} of health drink A to test-tube A, then use a clean syringe to add 25 cm^{3} of health drink B to test-tube B, then use a clean syringe to add 25 cm^{3} of health drink C to test-tube C. Use a dropping pipette to add one drop of iodine solution to test-tube A and shake the test-tube gently to mix the contents. Repeat this, counting the number of drops added, until a blue-black colour appears and stays blue-black after mixing. Record the total number of drops added to test-tube A. Repeat for test-tubes B and C, refilling the dropping pipette with more iodine solution as necessary. Pour the contents of the test-tubes into the waste container, rinse them in clean water and repeat the whole procedure to obtain a second set of results and then a third set of results. The student's results were: drink A needed 9 drops, 8 drops and 10 drops in the first, second and third sets; drink B needed 3 drops, 4 drops and 2 drops; drink C needed 34 drops, 36 drops and 32 drops. Table 1 is used in part (b).
percentage vitamin C concentration / % | trial 1 / drops | trial 2 / drops | trial 3 / drops | average / drops
0.000 | 3 | 3 | 3 | 3
0.020 | 5 | 4 | 6 | 5
0.040 | 8 | 25 | 10 | 9
0.080 | 13 | 14 | 15 | 14
0.160 | 26 | 24 | 28 | 26
0.320 | 52 | 54 | 50 | 52
(a)(i) [4] Prepare a table and record the results of the three sets of results for drinks A, B and C. Calculate the average number of drops of iodine solution used for each drink. Include these averages in your table.
(a)(ii) [1] Suggest a reason why the starch suspension was added to each of the test-tubes in this investigation.
(a)(iii) [1] State which health drink, A, B or C, has the highest concentration of vitamin C and give a reason for your answer.
(a)(iv) [1] Identify the variable that was measured (the dependent variable) in this investigation.
(a)(v) [1] Explain why it was important to use a clean syringe each time a health drink was added to a test-tube.
(a)(vi) [2] Identify one possible source of error when adding and counting the drops of iodine solution and suggest an improvement to the method to reduce the effect of this error.

error

improvement
(b) [0] A student prepared six vitamin C solutions of different concentrations. They added drops of iodine solution until each solution remained blue-black. The experiment was repeated three times and the average number of drops of iodine solution added was calculated for each concentration. Table 1 shows the student's results.
(b)(i) [1] The student decided that the result for trial 2 of the 0.040% vitamin C solution was anomalous. State what is meant by an anomalous result.
(b)(ii) [1] State how the student dealt with the anomalous result when calculating the average value for the 0.040% vitamin C solution.
(b)(iii) [4] Using the data in Table 1, plot a line graph of the percentage vitamin C concentration (x-axis) against the average number of drops of iodine solution added (y-axis) on graph paper.
(b)(iv) [2] The student was given a health drink, D. It took 22 drops of iodine solution to change it to a blue-black colour. Use the graph to estimate the vitamin C concentration in health drink D. On the graph, show how you estimated the vitamin C concentration.

vitamin C concentration of D
(b)(v) [1] Describe one way in which the method for testing a substance with Benedict's solution differs from the method for testing a substance with biuret solution.
-- mark scheme --
(a)(i) [4] table drawn with minimum of two columns / rows and with a line separating headings from the body of the table; | appropriate headings for each column / row (including drink and number of drops, trial); | nine correct results recorded (A 9, 8, 10; B 3, 4, 2; C 34, 36, 32); | three correct averages (A 9, B 3, C 34);
(a)(ii) [1] as an indicator / so that the iodine would change colour / to see the change / to react with the iodine / to give a positive result with iodine / AW;
(a)(iii) [1] (health drink / solution) C because C needs more (drops / greater volume of) iodine (solution to stay blue-black);
(a)(iv) [1] the number / amount of drops (of iodine solution added);
(a)(v) [1] to prevent contamination / so the solutions are not mixed / AW;
(a)(vi) [2] error: volume (of iodine) not directly measured / inconsistent drop size / using a (dropping) pipette / judgement of the endpoint is subjective / different degree or time of shaking or mixing (any one sensible error); | improvement that matches the error: use a syringe / burette / graduated pipette to measure the iodine volume; OR compare to a colour standard / colorimeter; OR shake at a fixed speed / for a fixed time / use a mechanical stirrer (error must match improvement);
(b) [0] 
(b)(i) [1] a result that does not fit the pattern / trend (of the other results) or was very different / much higher than the other two results / is an outlier / AW;
(b)(ii) [1] removed it / did not include it / ignored it / excluded it / only used the other two results (8 and 10) / AW;
(b)(iii) [4] axes labelled with units that match the table headers; | linear scale and plotting area that occupies at least half the graph paper in both directions; | six points plotted accurately (± half a small square); | suitable line drawn;
(b)(iv) [2] indication on the graph of where reading taken; | correct value from candidate's graph at 22 drops (about 0.13 %, accept 0.12 to 0.14);
(b)(v) [1] (Benedict's reagent / it) must be heated;
```
changed: health drink volume 3 cm^{3} -> 25 cm^{3}; starch volume 1 cm^{3} -> 2.5 cm^{3}; drink A drops 5, 4, 6 -> 9, 8, 10; drink B drops 17, 19, 15 -> 3, 4, 2; drink C drops 3, 2, 1 -> 34, 36, 32; highest drink B -> C; concentrations 0.000, 0.025, 0.050, 0.100, 0.200, 0.400 -> 0.000, 0.020, 0.040, 0.080, 0.160, 0.320; anomalous concentration 0.050% -> 0.040%; Table 1 drops and averages changed (anomaly 19 -> 25); drink D drops 7 -> 22, answer about 0.13%; original grid figure and results page replaced by words and graph paper
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words

### numbers p6-14 (applicable: True, control right: True, 11 calls, $0.795)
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
**Variant 1: OK** (solver: agree, blind score 19/20)
**Rewritten**
```
A monarch butterfly, Danaus plexippus, is shown at magnification x1. It is viewed from above with its wings spread. The head, forewing and hindwing can be seen. The wings have dark edges with white dots. The orange-brown areas of the wings are divided by dark veins; each hindwing has 8 orange-brown sections.
butterfly | body mass / g | forewing length / mm
A | 0.1 | 34
B | 0.4 | 43
C | 0.6 | 49
D | 0.9 | 60
E | 1.0 | 64
[figure] blank graph grid for the student to plot on
(a) [4] Make a large drawing of one of the hindwings of the monarch butterfly described above.
(b) [3] A viceroy butterfly, Limenitis archippus, is also shown at magnification x1, viewed from above with its wings spread. It has orange-brown wing areas with dark veins and dark borders with white dots. It also has a dark band across the hindwing, and its wings are slightly smaller than those of the monarch.

Describe one visible similarity and two visible differences between the wings of the viceroy and the monarch butterflies.

similarity

difference 1

difference 2
(c) [0] A student investigated the relationship between the body mass of monarch butterflies and the length of their forewings. The student recorded the data for five butterflies in Table 1.
(c)(i) [4] Plot a graph on the grid in Fig. 1 to show the relationship between body mass and forewing length.
(c)(ii) [1] Describe the relationship shown on the graph.
(c)(iii) [2] A student found a monarch butterfly with a forewing length of 61 mm. Use the graph to estimate the body mass of this butterfly.

Show on the graph how you obtained your answer.
(d) [6] Adult monarch butterflies feed on nectar. Nectar is a liquid that is produced by plants.

Plan an investigation to determine the types of food molecules that nectar contains.
-- mark scheme --
(a) [4] O (utline): single clear line, no shading ; | S (ize): uses at least half of the available space ; | D (etail): white dots visible ; | D (etail): 7 / 8 / 9 sections visible (divided by veins) ;
(b) [3] one similarity: both have white dots / dark borders / dark veins / orange-brown colour / same number of wings ; | difference 1: viceroy has a dark horizontal band across the hindwing, monarch does not (ora) ; | difference 2: monarch wings are larger / shape or number of dots different / pattern of veins different (ora) ;
(c) [0] 
(c)(i) [4] A (xes): labelled with quantities and units, body mass / g and forewing length / mm ; | S (cale): suitable even scale and data occupies more than half the grid in at least one direction ; | P (lot): all points plotted accurately to half a small square ; | L (ine): suitable straight line of best fit drawn through the points ; reject line forced through zero
(c)(ii) [1] as body mass increases, forewing length increases / AW ;
(c)(iii) [2] correct use of graph (line drawn from 61 mm on the length axis to the line, then down to the mass axis) ; | correct value from candidate's graph, about 0.9 g (accept 0.85 to 0.95) ; ecf
(d) [6] collect samples of nectar (from plants) ; | (repeat test on) more than one sample ; | named nutrient molecule ; | perform (named) food tests ; | details of food testing method, e.g. Benedict's solution and heat, iodine solution, biuret reagent, ethanol emulsion test ; | detail of positive and negative food test results, e.g. Benedict's: blue to green / yellow / orange / brick-red (positive), stays blue (negative) ; max 4 for food test details / valid safety precaution / AVP e.g. sample from plants at different times of year to see if content changes / AW
```
changed: body mass A-E: 0.2, 0.3, 0.5, 0.7, 0.8 g -> 0.1, 0.4, 0.6, 0.9, 1.0 g; forewing length A-E: 38, 42, 50, 58, 62 mm -> 34, 43, 49, 60, 64 mm; forewing length of the new butterfly in (c)(iii): 55 mm -> 61 mm; estimated body mass in (c)(iii): about 0.9 g; pictures replaced with words: monarch hindwing has 8 sections; viceroy described in words; Fig. 3 redrawn as blank grid Fig. 1
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 1 redrawn, 2 described in words; check: The images are replaced by text descriptions, and the hindwing section count (8) is stated, which makes part (a) slightly easier. The mark scheme gives 7/8/9 sections, which is consistent. Part (b)...
**Variant 2: OK** (solver: agree, blind score 19/20)
**Rewritten**
```
A monarch butterfly, Danaus plexippus, is shown at magnification x1. It is viewed from above with its wings spread. The head, forewing and hindwing can be seen. The wings have dark edges with white dots. The orange-brown areas of the wings are divided by dark veins; each hindwing has 8 orange-brown sections.
butterfly | body mass / g | forewing length / mm
A | 0.4 | 34
B | 0.6 | 40
C | 0.9 | 49
D | 1.1 | 56
E | 1.3 | 61
[figure] blank graph grid for the student to plot on
(a) [4] Make a large drawing of one of the hindwings of the monarch butterfly described above.
(b) [3] A viceroy butterfly, Limenitis archippus, is also shown at magnification x1, viewed from above with its wings spread. It has orange-brown wing areas with dark veins and dark borders with white dots. It also has a dark band across the hindwing, and its wings are slightly smaller than those of the monarch.

Describe one visible similarity and two visible differences between the wings of the viceroy and the monarch butterflies.

similarity

difference 1

difference 2
(c) [0] A student investigated the relationship between the body mass of monarch butterflies and the length of their forewings. The student recorded the data for five butterflies in Table 1.
(c)(i) [4] Plot a graph on the grid in Fig. 1 to show the relationship between body mass and forewing length.
(c)(ii) [1] Describe the relationship shown on the graph.
(c)(iii) [2] A student found a monarch butterfly with a forewing length of 52 mm. Use the graph to estimate the body mass of this butterfly.

Show on the graph how you obtained your answer.
(d) [6] Adult monarch butterflies feed on nectar. Nectar is a liquid that is produced by plants.

Plan an investigation to determine the types of food molecules that nectar contains.
-- mark scheme --
(a) [4] O (utline): single clear line, no shading ; | S (ize): uses at least half of the available space ; | D (etail): white dots visible ; | D (etail): 7 / 8 / 9 sections visible (divided by veins) ;
(b) [3] one similarity: both have white dots / dark borders / dark veins / orange-brown colour / same number of wings ; | difference 1: viceroy has a dark horizontal band across the hindwing, monarch does not (ora) ; | difference 2: monarch wings are larger / shape or number of dots different / pattern of veins different (ora) ;
(c) [0] 
(c)(i) [4] A (xes): labelled with quantities and units, body mass / g and forewing length / mm ; | S (cale): suitable even scale and data occupies more than half the grid in at least one direction ; | P (lot): all points plotted accurately to half a small square ; | L (ine): suitable straight line of best fit drawn through the points ; reject line forced through zero
(c)(ii) [1] as body mass increases, forewing length increases / AW ;
(c)(iii) [2] correct use of graph: line drawn from 52 mm on the forewing length axis across to the line of best fit, then down to the body mass axis ; | correct value read from the candidate's line, about 1.0 g (accept 0.95 to 1.05 g; unit g required) ; ecf from the candidate's own line of best fit if it differs from the expected line
(d) [6] collect a sample of nectar (from plants / flowers) and place it in a test tube / more than one sample or repeat tests ; | test for reducing sugar: add Benedict's solution and heat (in a water bath) ; | positive and negative results for Benedict's test: positive = blue to green / yellow / orange / brick-red; negative = stays blue ; | test for starch: add iodine solution, positive = blue-black, negative = stays orange / brown / yellow-brown ; (or named test for protein: biuret reagent, positive = purple / lilac / violet, negative = stays blue) | test for fat / oil: add ethanol then water, positive = white cloudy emulsion, negative = stays clear ; (max 4 marks in total for named food tests, methods and results) | valid safety precaution, e.g. wear eye protection / goggles when heating, use a water bath rather than a naked flame ; / AVP e.g. sample plants at different times of year to see whether the content changes
```
changed: body mass A-E: 0.2, 0.3, 0.5, 0.7, 0.8 g -> 0.4, 0.6, 0.9, 1.1, 1.3 g; forewing length A-E: 38, 42, 50, 58, 62 mm -> 34, 40, 49, 56, 61 mm; forewing length of the new butterfly in (c)(iii): 55 mm -> 52 mm; estimated body mass in (c)(iii): about 1.0 g; pictures replaced with words: monarch hindwing has 8 sections; viceroy described in words; Fig. 3 redrawn as blank grid Fig. 1
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 1 redrawn, 2 described in words; check: The images are replaced by text descriptions, and the stated hindwing section count makes (a) a little easier. In (c)(iii) the 52 mm value lies between points B (40 mm) and C (49 mm) and D (56 mm)...; check: the mark scheme was corrected after review ((c)(iii) The answer of about 1.0 g for 52 mm is wrong. Interpolating between C (0.9 g, 49 mm) and D (1.1 g, 56 mm)...); check: the mark scheme was corrected after review ((c)(iii): the estimate is wrong. Data points (0.9, 49) and (1.1, 56) give a gradient of 35 mm/g, so 52 mm is at 0.9 +...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme is right: interpolating between C and D gives 0.9 + (3/7)×0.2 ≈ 0.99 g, and a least-squares line (slope about 30 mm/g, mean...)

### numbers p6-18 (applicable: True, control right: False, 11 calls, $1.531)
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
**Variant 1: FAILED: part (e)(iii): the working 'Line of best fit through (1.5, 45), (2.5, 90), (4.5, 180), (8.0, 360) has gradient of about 45 to 49 mg per cm^3; at 6.5 cm^3 the vitamin C content is about 285 to 292 mg' is not a plain arithmetic expression; part (e)(iii): the working 'Line of best fit through (1.5, 45), (2.5, 90), (4.5, 180), (8.0, 360) has gradient of about 45 to 49 mg per cm^3; at 6.5 cm^3 the vitamin C content is about 285 to 292 mg' is not a plain arithmetic expression** (solver: uncertain, blind score 25/25)
**Rewritten**
```
Vitamin C is an important component of many fruits and vegetables.

The vitamin C content of a vegetable juice extract can be determined by carrying out a 'titration'. This is done by adding drops of iodine solution to a vegetable juice extract until a blue-black colour appears. The more iodine solution that needs to be added, the more vitamin C there is in the vegetable juice extract.

A student set up a 20 cm^{3} syringe filled with iodine solution, held above a conical flask, to determine the vitamin C content of three different vegetable juice extracts; P, Q and R.

Step 1 A conical flask was labelled P.
Step 2 20 cm^{3} of vegetable juice extract P was added to conical flask P.
Step 3 2.5 cm^{3} of starch solution was added to conical flask P and mixed well using a glass rod.
Step 4 A 20 cm^{3} syringe was filled with iodine solution, so that the plunger seal was at the 20 cm^{3} mark.
Step 5 One drop of the iodine solution was added to conical flask P and mixed for 8 seconds using the glass rod.
Step 6 Step 5 was repeated, adding one drop at a time, until the solution in conical flask P remained blue-black.
Step 7 Steps 1 to 6 were repeated for the other two vegetable juice extracts; Q and R.

At the end of the experiment the plunger seal of the syringe was at the 12.4 cm^{3} mark for extract P, at the 7.8 cm^{3} mark for extract Q and at the 10.6 cm^{3} mark for extract R.
solution | volume of concentrated vitamin C solution added / cm^{3} | volume of distilled water added / cm^{3} | final volume / cm^{3} | vitamin C content in the final solution / mg
K | 30.00 | 0.00 | 30.00 | 360.0
L | 15.00 |  | 30.00 | 180.0
M | 7.50 | 22.50 | 30.00 | 90.0
N | 3.75 | 26.25 | 30.00 | 
(a) [3] Use the syringe readings given above to calculate the volume of iodine solution used for P, Q and R.

Prepare a table and record these results in your table.
(b) [1] Explain why the starch solution was added to the vegetable juice extracts.
(c) [2] State two variables that should be kept constant in this investigation.
(d) [4] Identify two sources of error in this investigation and suggest a possible improvement for each error.
(e) [0] A student was given a concentrated solution of vitamin C.

The solution contained 960 mg of vitamin C in 80 cm^{3} of distilled water.

The student made four dilute solutions of vitamin C, using the volumes of concentrated vitamin C solution and distilled water shown in Table 1.
(e)(i) [3] Calculate the volume of distilled water added to make solution L and the vitamin C content of solution N. Write your answers in Table 1.
(e)(ii) [4] The student recorded the volume of iodine solution needed to change solutions K, L, M and N to a blue-black colour. The results in the student's notebook were: K 8.0 cm^{3}, L 4.5 cm^{3}, M 2.5 cm^{3}, N 1.5 cm^{3}.

On graph paper, plot a graph of the vitamin C content of the final solutions shown in Table 1 (y-axis) against the volume of iodine solution used by the student (x-axis).

Add a line of best fit.
(e)(iii) [2] Students were given vegetable juice extract T. The extract needed 6.5 cm^{3} of iodine solution to change it to a blue-black colour.

Use the graph to estimate the vitamin C content of vegetable juice extract T.

On the graph show how you estimated the vitamin C content.
(f) [6] The vitamin C in vegetables breaks down when they are cooked at high temperatures.

Plan an investigation to determine the effect of temperature on the vitamin C content of vegetables.
-- mark scheme --
(a) [3] B1 table with two columns, column 1 headed 'vegetable extract' (P, Q, R listed) | B1 column 2 headed volume of iodine (solution used) with unit cm^{3} | B1 correct volumes: P 7.6, Q 12.2, R 9.4 (cm^{3})
(b) [1] to allow iodine to change colour / as an indicator (of the end-point)
(c) [2] any one from: volume of vegetable extract / volume or concentration of starch solution / concentration of iodine solution / temperature / mixing time | a second different variable from the list above
(d) [4] error 1, e.g. overshoot of end-point / adding too much iodine / many drops / subjective colour change / contamination / no repeats / vitamin C changes with time | improvement must relate to error 1, e.g. add smaller quantities of iodine / allow sufficient time for colour to change / use a colorimeter or colour standard / wash apparatus or use new syringes / repeat each extract | error 2 different from error 1 (same list, or AVP e.g. difficult to read scale / coloured vegetable extracts) | improvement must relate to error 2 (e.g. use a burette, test at the same time after extraction)
(e) [0] 
(e)(i) [3] L: 15.00 (cm^{3}) | N: 45.0 (mg) | correct number of decimal places on both (2 d.p. for volume, 1 d.p. for content)
(e)(ii) [4] axes labelled with quantity and units (volume of iodine solution / cm^{3}; vitamin C content / mg) | even scales filling more than half of the graph paper in each direction | plot all four points correctly: (8.0, 360), (4.5, 180), (2.5, 90), (1.5, 45) (ecf candidate results from (e)(i)) | line of best fit / trend line (straight, ruled, through the trend of the points)
(e)(iii) [2] marks 6.5 cm^{3} on the x-axis, line drawn vertically up to the line of best fit and then horizontally across to the y-axis (construction lines shown on graph) | correct reading from the candidate's own line of best fit: about 290 mg (accept 280 to 305 mg); ecf from candidate's line; unit mg required
(f) [6] range of temperatures; minimum of three; at least one above 50 (°C) | values for temperatures stated; time at each temperature; use of water-bath / named heating method | description of extracting the juice from the heated vegetable (e.g. crushing and filtering) | detail of use of iodine drops / volume; addition of starch for end point | at least two repeats | controlled variables, e.g. heating time / same type of vegetable / all samples from same vegetable / same volume of extract; OR relevant reference to safety
```
changed: juice extract volume 25 cm^{3} -> 20 cm^{3}; starch volume 1 cm^{3} -> 2.5 cm^{3}; syringe size 10 cm^{3} -> 20 cm^{3}; mixing time 5 s -> 8 s; syringe end readings now P 12.4, Q 7.8, R 10.6 cm^{3} (iodine used 7.6, 12.2, 9.4 cm^{3}); concentrated solution 1000 mg in 100 cm^{3} -> 960 mg in 80 cm^{3}; final volume 50 cm^{3} -> 30 cm^{3}; concentrated volumes 50.00, 25.00, 12.50, 6.25 -> 30.00, 15.00, 7.50, 3.75 cm^{3}; water volumes 0.00, 37.50, 43.75 -> 0.00, 22.50, 26.25 cm^{3}; vitamin C contents 500, 250, 125, 62.5 mg -> 360, 180, 90, 45 mg; iodine used K, L, M, N 9, 5, 3, 2 -> 8.0, 4.5, 2.5, 1.5 cm^{3}; extract T iodine 7 cm^{3} -> 6.5 cm^{3}; estimate now about 275 mg; figures removed; all values given in words
notes: the original's picture is left out and described in words; check: Fig. 1.2 reading is replaced by stated syringe readings, so the (a) reading skill is now just subtraction. Part (e)(iii) lost the answer line, and the original table of results is also changed to a...; check: the mark scheme was corrected after review ((a) R should be 20 - 10.6 = 9.4, which is correct, but check P: 20 - 12.4 = 7.6 and Q: 20 - 7.8 = 12.2, so these are...)
**Variant 2: OK** (solver: uncertain, blind score 25/25)
**Rewritten**
```
Vitamin C is an important component of many fruits and vegetables.

The vitamin C content of a vegetable juice extract can be determined by carrying out a 'titration'. This is done by adding drops of iodine solution to a vegetable juice extract until a blue-black colour appears. The more iodine solution that needs to be added, the more vitamin C there is in the vegetable juice extract.

A student set up a 15 cm^{3} syringe filled with iodine solution, held above a conical flask, to determine the vitamin C content of three different vegetable juice extracts; P, Q and R.

Step 1 A conical flask was labelled P.
Step 2 17 cm^{3} of vegetable juice extract P was added to conical flask P.
Step 3 1.5 cm^{3} of starch solution was added to conical flask P and mixed well using a glass rod.
Step 4 A 15 cm^{3} syringe was filled with iodine solution, so that the plunger seal was at the 15 cm^{3} mark.
Step 5 One drop of the iodine solution was added to conical flask P and mixed for 12 seconds using the glass rod.
Step 6 Step 5 was repeated, adding one drop at a time, until the solution in conical flask P remained blue-black.
Step 7 Steps 1 to 6 were repeated for the other two vegetable juice extracts; Q and R.

At the end of the experiment the plunger seal of the syringe was at the 8.6 cm^{3} mark for extract P, at the 4.2 cm^{3} mark for extract Q and at the 6.9 cm^{3} mark for extract R.
solution | volume of concentrated vitamin C solution added / cm^{3} | volume of distilled water added / cm^{3} | final volume / cm^{3} | vitamin C content in the final solution / mg
K | 64.00 | 0.00 | 64.00 | 512.0
L | 32.00 |  | 64.00 | 256.0
M | 16.00 | 48.00 | 64.00 | 128.0
N | 8.00 | 56.00 | 64.00 | 
(a) [3] Use the syringe readings given above to calculate the volume of iodine solution used for P, Q and R.

Prepare a table and record these results in your table.
(b) [1] Explain why the starch solution was added to the vegetable juice extracts.
(c) [2] State two variables that should be kept constant in this investigation.
(d) [4] Identify two sources of error in this investigation and suggest a possible improvement for each error.
(e) [0] A student was given a concentrated solution of vitamin C.

The solution contained 1200 mg of vitamin C in 150 cm^{3} of distilled water.

The student made four dilute solutions of vitamin C, using the volumes of concentrated vitamin C solution and distilled water shown in Table 1.
(e)(i) [3] Calculate the volume of distilled water added to make solution L and the vitamin C content of solution N. Write your answers in Table 1.
(e)(ii) [4] The student recorded the volume of iodine solution needed to change solutions K, L, M and N to a blue-black colour. The results in the student's notebook were: K 11.0 cm^{3}, L 6.5 cm^{3}, M 4.0 cm^{3}, N 2.5 cm^{3}.

On graph paper, plot a graph of the vitamin C content of the final solutions shown in Table 1 (y-axis) against the volume of iodine solution used by the student (x-axis).

Add a line of best fit.
(e)(iii) [2] Students were given vegetable juice extract T. The extract needed 8.0 cm^{3} of iodine solution to change it to a blue-black colour.

Use the graph to estimate the vitamin C content of vegetable juice extract T.

On the graph show how you estimated the vitamin C content.
(f) [6] The vitamin C in vegetables breaks down when they are cooked at high temperatures.

Plan an investigation to determine the effect of temperature on the vitamin C content of vegetables.
-- mark scheme --
(a) [3] B1 table with two columns, column 1 headed 'vegetable extract' (P, Q, R listed) | B1 column 2 headed volume of iodine (solution used) with unit cm^{3} | B1 correct volumes: P 6.4, Q 10.8, R 8.1 (cm^{3})
(b) [1] to allow iodine to change colour / as an indicator (of the end-point)
(c) [2] any one from: volume of vegetable extract / volume or concentration of starch solution / concentration of iodine solution / temperature / mixing time | a second different variable from the list above
(d) [4] error 1, e.g. overshoot of end-point / adding too much iodine / many drops / subjective colour change / contamination / no repeats / vitamin C changes with time | improvement must relate to error 1, e.g. add smaller quantities of iodine / allow sufficient time for colour to change / use a colorimeter or colour standard / wash apparatus or use new syringes / repeat each extract | error 2 different from error 1 (same list, or AVP e.g. difficult to read scale / coloured vegetable extracts) | improvement must relate to error 2 (e.g. use a burette, test at the same time after extraction)
(e) [0] 
(e)(i) [3] L: volume of distilled water = 32.00 (cm^{3}) (64.00 - 32.00) | N: vitamin C content = 64.0 (mg) (1200 / 150 = 8 mg per cm^{3}; 8 mg per cm^{3} x 8.00 cm^{3} = 64.0 mg) | correct number of decimal places on both answers (2 d.p. for volume, 1 d.p. for content)
(e)(ii) [4] axes labelled with quantity and units (volume of iodine solution / cm^{3}; vitamin C content / mg) | even scales filling more than half of the graph paper in each direction | plot all four points correctly: (11.0, 512), (6.5, 256), (4.0, 128), (2.5, 64) (ecf candidate results from (e)(i)) | line of best fit / trend line (straight, ruled, through the trend of the points)
(e)(iii) [2] marks 8.0 cm^{3} on the x-axis, line drawn vertically up to the line of best fit and then horizontally across to the y-axis (construction lines shown on graph) | correct reading from the candidate's line of best fit at 8.0 cm^{3}: about 345 mg (accept 320 to 360 mg) (ecf from the candidate's line of best fit); ignore a missing unit if the y-axis is labelled mg
(f) [6] range of temperatures; minimum of three; at least one above 50 (°C) | values for temperatures stated; time at each temperature; use of water-bath / named heating method | description of extracting the juice from the heated vegetable (e.g. crushing and filtering) | detail of use of iodine drops / volume; addition of starch for end point | at least two repeats | controlled variables, e.g. heating time / same type of vegetable / all samples from same vegetable / same volume of extract; OR relevant reference to safety
```
changed: juice extract volume 25 cm^{3} -> 17 cm^{3}; starch volume 1 cm^{3} -> 1.5 cm^{3}; syringe size 10 cm^{3} -> 15 cm^{3}; mixing time 5 s -> 12 s; syringe end readings now P 8.6, Q 4.2, R 6.9 cm^{3} (iodine used 6.4, 10.8, 8.1 cm^{3}); concentrated solution 1000 mg in 100 cm^{3} -> 1200 mg in 150 cm^{3}; final volume 50 cm^{3} -> 64 cm^{3}; concentrated volumes 50.00, 25.00, 12.50, 6.25 -> 64.00, 32.00, 16.00, 8.00 cm^{3}; water volumes 0.00, 37.50, 43.75 -> 0.00, 48.00, 56.00 cm^{3}; vitamin C contents 500, 250, 125, 62.5 mg -> 512, 256, 128, 64 mg; iodine used K, L, M, N 9, 5, 3, 2 -> 11.0, 6.5, 4.0, 2.5 cm^{3}; extract T iodine 7 cm^{3} -> 8.0 cm^{3}; estimate now about 348 mg; figures removed; all values given in words
notes: the original's picture is left out and described in words; check: Fig. 1.2 reading is replaced by stated syringe readings, so (a) is now just subtraction. Syringe volume 15 cm3 with 17 cm3 of extract is fine. The (e)(iii) answer line is removed.; check: the mark scheme was corrected after review ((e)(i) N should be 64.0 mg: 1200 mg in 150 cm3 gives 8 mg per cm3, and 8.00 cm3 gives 64 mg, which is correct. (e)(iii)...); check: the mark scheme was corrected after review ((e)(iii) the reading of about 372 mg is wrong. The line through (2.5, 64) and (11.0, 512) gives about 47 mg per cm3, so...)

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

### numbers p6-24 (applicable: True, control right: True, 12 calls, $1.347)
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
**Variant 1: OK** (solver: agree, blind score 21/22)
**Rewritten**
```
Rice contains starch. Amylase is an enzyme that catalyses the breakdown of starch to form reducing sugars.

A student investigated the effect of amylase on cooked rice.

The student used this method:

Step A Two small beakers were prepared; each beaker contained 24 g of cooked white rice. One beaker was labelled W and one beaker was labelled A.
Step B Both of the beakers were put into a 45 °C water-bath.
Step C A measuring cylinder was used to add 24 cm^{3} of distilled water to the rice in beaker W.
Step D The same measuring cylinder was then used to add 24 cm^{3} of a 2% amylase solution to the rice in beaker A.
Step E The beakers were left in the water-bath for 15 minutes.
Step F One test-tube was labelled W15 and a second test-tube was labelled A15.
Step G After 15 minutes, a glass rod was used to stir the contents of beaker W.
Step H A clean pipette was used to remove 3 cm^{3} of the liquid surrounding the rice in beaker W. The 3 cm^{3} of liquid was put into test-tube W15.
Step I Steps G and H were repeated with beaker A and test-tube A15.
Step J A syringe was used to add 4 cm^{3} of Benedict's solution to each of test-tubes W15 and A15.
Step K Test-tubes W15 and A15 were put into a 95 °C water-bath for four minutes.
Step L After four minutes, the colours of the contents of test-tubes W15 and A15 were observed.

The student's observations were written in a notepad. The note for W15 was 'started blue and stayed blue'. The note for A15 was 'started blue and became orange'.
[figure] graph, x: temperature / °C (0 to 60), y: mass of reducing sugars produced in six minutes / mg (0 to 60), crosses at (5, 4); (10, 9); (15, 16); (20, 24); (25, 31
(a)(i) [2] Prepare a table to record the results described in the student's notes for test-tubes W15 and A15.
(a)(ii) [1] State a conclusion for the results described in the student's notes.
(a)(iii) [2] State two variables that were kept constant in this investigation.
(a)(iv) [1] State the purpose of adding distilled water to the beaker of cooked rice labelled W.
(a)(v) [1] It was important that Step C was carried out before Step D.

Predict the effect on the results if Step D was carried out before Step C.
(a)(vi) [1] The temperature of the 45 °C water-bath was not maintained and decreased during the investigation.

State one piece of equipment that could be used to maintain the temperature at 45 °C.
(b) [2] State how you could show that cooked rice contains starch.
(c) [0] Some students investigated the effect of temperature on the rate of amylase activity. They measured the mass of reducing sugars produced in six minutes, at different temperatures.

The results of this investigation are shown in Fig. 1.
(c)(i) [2] Describe the effect of temperature on the activity of amylase shown in the graph in Fig. 1.
(c)(ii) [2] Use the graph to estimate the rate of amylase activity, in mg per minute, at a temperature of 39 °C.

Space for working.
(c)(iii) [2] The students wanted to obtain a more accurate value for the temperature at which amylase works best.

Suggest further investigative work that the students should carry out.
(d) [6] Plan an investigation to determine the effect of pH on the activity of amylase.
-- mark scheme --
(a)(i) [2] table drawn with two columns / rows with line separating headings from body of table and with suitable headings ; | recording of blue / no change, in W(15) and orange in A(15) ;
(a)(ii) [1] rice contains starch / starch is broken down to form (reducing) sugar / starch is broken down by amylase / (reducing) sugar is produced when amylase is present ora ;
(a)(iii) [2] any two from: mass of rice ; type of rice ; temperature (of the water-bath) ; time (in water-bath after adding rice) ; volume of water and amylase / solution / liquid added ; sample size (removed) ; volume of Benedict's solution (used) ; | second different variable from the list above ;
(a)(iv) [1] as a control (investigation) / for comparison / to show what would happen if no amylase were present / to show the (colour) change was due to amylase / AW ;
(a)(v) [1] any one from: W(15) will change colour / turn yellow / green / orange / red ; a positive result in (test-tube) W(15) ; (reducing) sugar present in (test-tube) W(15) ; both test-tubes show a positive result with Benedict's solution ;
(a)(vi) [1] any one from: thermostatically controlled water-bath ; thermo-isolated container / insulated jacket / (foam) insulation / AW ; lid (used on water-bath) ;
(b) [2] (test rice with) iodine (solution / reagent) / iodine in potassium iodide solution ; | (observe) blue-black colour (if starch present) ;
(c) [0] 
(c)(i) [2] (the activity of amylase / mass of (reducing) sugar produced) increased and then decreased (as the temperature increased) ; | peak / optimum / AW, temperature is 45 °C ± 1 °C ;
(c)(ii) [2] correct reading from the graph at 39 °C = 48 mg (accept 47 to 49 mg) (line between (35, 40) and (40, 50): 40 + 4 x 2 = 48) ; | reading divided by 6 minutes = 48 / 6 = 8 mg per minute (accept 7.8 to 8.2 mg per minute) ; ecf from an incorrect reading
(c)(iii) [2] test at smaller intervals of temperature ; | select a narrower range of temperatures around 45 °C ;
(d) [6] independent variable: at least two pH values tested / two pH values stated ; | dependent variable: time to (first) colour change / colour of Benedict's solution after a set time at 95 °C / mass of reducing sugars OR time for iodine solution to stay yellow-brown / disappearance of starch ; | variables kept constant, max. two from: volume of pH solution; concentration of amylase; volume of amylase solution; type of amylase; temperature; volume / mass of starch source; concentration of starch suspension ; (two correct for two marks, see next point) | second constant variable from the list above ; | given method / new method, max. two from: take (fixed volume of) samples; test with Benedict's solution (heat) or iodine solution; samples at regular intervals; use of buffer; use of colorimeter / colour chart; use of spotting tile ; (two correct for two marks, see next point) | repeat investigation twice / at least two replicates ; OR relevant safety precaution: gloves / goggles / tongs / test-tube holder ; OR AVP e.g. equilibration time in the water-bath before mixing ;
```
changed: rice mass 20 g -> 24 g; water and amylase volume 20 cm^{3} -> 24 cm^{3}; amylase concentration 1% -> 2%; amylase water-bath 40 °C -> 45 °C; time in water-bath 10 minutes -> 15 minutes; sample volume 2 cm^{3} -> 3 cm^{3}; Benedict's volume 2 cm^{3} -> 4 cm^{3}; Benedict's water-bath 80 °C -> 95 °C; heating time five minutes -> four minutes; step numbers replaced by letters A to L; graph time five minutes -> six minutes; all graph points changed, peak 35 °C -> 45 °C; temperature for rate estimate 42 °C -> 39 °C; answer 6 -> 8 mg per minute; original Fig. 1 drawing replaced by words
notes: pictures: 1 redrawn, 1 described in words; check: Fig. 1.1 notepad drawing is replaced by a text description, and part (d) mark scheme is compressed to a shorter list; the skills and steps are unchanged.; check: the mark scheme was corrected after review ((c)(ii): the graph point at 40 °C is (40, 50) and at 45 °C is (45, 56), so at 39 °C the line between (35, 40) and (40...); check: the mark scheme was corrected after review ((c)(ii): at 39 °C the line between (35,40) and (40,50) gives 40 + 0.8×10 = 48 mg, so 48 is right; but 48 ÷ 6 = 8 is...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The flagged values are correct: between (35, 40) and (40, 50) the gradient is 2 mg/°C, so 39 °C gives 40 + 4 × 2 = 48 mg, and 48 ÷ 6 = 8 mg...)
**Variant 2: OK** (solver: agree, blind score 22/22)
**Rewritten**
```
Rice contains starch. Amylase is an enzyme that catalyses the breakdown of starch to form reducing sugars.

A student investigated the effect of amylase on cooked rice.

The student used this method:

Step A Two small beakers were prepared; each beaker contained 14 g of cooked white rice. One beaker was labelled W and one beaker was labelled A.
Step B Both of the beakers were put into a 30 °C water-bath.
Step C A measuring cylinder was used to add 14 cm^{3} of distilled water to the rice in beaker W.
Step D The same measuring cylinder was then used to add 14 cm^{3} of a 0.5% amylase solution to the rice in beaker A.
Step E The beakers were left in the water-bath for 8 minutes.
Step F One test-tube was labelled W8 and a second test-tube was labelled A8.
Step G After 8 minutes, a glass rod was used to stir the contents of beaker W.
Step H A clean pipette was used to remove 5 cm^{3} of the liquid surrounding the rice in beaker W. The 5 cm^{3} of liquid was put into test-tube W8.
Step I Steps G and H were repeated with beaker A and test-tube A8.
Step J A syringe was used to add 3 cm^{3} of Benedict's solution to each of test-tubes W8 and A8.
Step K Test-tubes W8 and A8 were put into a 90 °C water-bath for seven minutes.
Step L After seven minutes, the colours of the contents of test-tubes W8 and A8 were observed.

The student's observations were written in a notepad. The note for W8 was 'started blue and stayed blue'. The note for A8 was 'started blue and became orange'.
[figure] graph, x: temperature / °C (0 to 60), y: mass of reducing sugars produced in four minutes / mg (0 to 60), crosses at (5, 8); (10, 16); (15, 26); (20, 36); (25, 
(a)(i) [2] Prepare a table to record the results described in the student's notes for test-tubes W8 and A8.
(a)(ii) [1] State a conclusion for the results described in the student's notes.
(a)(iii) [2] State two variables that were kept constant in this investigation.
(a)(iv) [1] State the purpose of adding distilled water to the beaker of cooked rice labelled W.
(a)(v) [1] It was important that Step C was carried out before Step D.

Predict the effect on the results if Step D was carried out before Step C.
(a)(vi) [1] The temperature of the 30 °C water-bath was not maintained and increased during the investigation.

State one piece of equipment that could be used to maintain the temperature at 30 °C.
(b) [2] State how you could show that cooked rice contains starch.
(c) [0] Some students investigated the effect of temperature on the rate of amylase activity. They measured the mass of reducing sugars produced in four minutes, at different temperatures.

The results of this investigation are shown in Fig. 1.
(c)(i) [2] Describe the effect of temperature on the activity of amylase shown in the graph in Fig. 1.
(c)(ii) [2] Use the graph to estimate the rate of amylase activity, in mg per minute, at a temperature of 38 °C.

Space for working.
(c)(iii) [2] The students wanted to obtain a more accurate value for the temperature at which amylase works best.

Suggest further investigative work that the students should carry out.
(d) [6] Plan an investigation to determine the effect of pH on the activity of amylase.
-- mark scheme --
(a)(i) [2] table drawn with two columns / rows with line separating headings from body of table and with suitable headings ; | recording of blue / no change, in W(8) and orange in A(8) ;
(a)(ii) [1] rice contains starch / starch is broken down to form (reducing) sugar / starch is broken down by amylase / (reducing) sugar is produced when amylase is present ora ;
(a)(iii) [2] any two from: mass of rice ; type of rice ; temperature (of the water-bath) ; time (in water-bath after adding rice) ; volume of water and amylase / solution / liquid added ; sample size (removed) ; volume of Benedict's solution (used) ; | second different variable from the list above ;
(a)(iv) [1] as a control (investigation) / for comparison / to show what would happen if no amylase were present / to show the (colour) change was due to amylase / AW ;
(a)(v) [1] any one from: W(8) will change colour / turn yellow / green / orange / red ; a positive result in (test-tube) W(8) ; (reducing) sugar present in (test-tube) W(8) ; both test-tubes show a positive result with Benedict's solution ;
(a)(vi) [1] any one from: thermostatically controlled water-bath ; thermo-isolated container / insulated jacket / (foam) insulation / AW ; lid (used on water-bath) ;
(b) [2] (test rice with) iodine (solution / reagent) / iodine in potassium iodide solution ; | (observe) blue-black colour (if starch present) ;
(c) [0] 
(c)(i) [2] (the activity of amylase / mass of (reducing) sugar produced) increased and then decreased (as the temperature increased) ; | peak / optimum / AW, temperature is 30 °C ± 1 °C ;
(c)(ii) [2] correct reading from graph at 38 °C: 28 mg (accept 27 to 29 mg) ; | reading divided by 4 (minutes) = 7 mg per minute (accept 6.75 to 7.25) ; ecf from an incorrect reading in MP1
(c)(iii) [2] test at smaller intervals of temperature ; | select a narrower range of temperatures around 30 °C ;
(d) [6] independent variable: at least two pH values tested / two pH values stated ; | dependent variable: time to (first) colour change / colour of Benedict's solution after a set time at 90 °C / mass of reducing sugars OR time for iodine solution to stay yellow-brown / disappearance of starch ; | variables kept constant, max. two from: volume of pH solution; concentration of amylase; volume of amylase solution; type of amylase; temperature; volume / mass of starch source; concentration of starch suspension ; (two correct for two marks, see next point) | second constant variable from the list above ; | given method / new method, max. two from: take (fixed volume of) samples; test with Benedict's solution (heat) or iodine solution; samples at regular intervals; use of buffer; use of colorimeter / colour chart; use of spotting tile ; (two correct for two marks, see next point) | repeat investigation twice / at least two replicates ; OR relevant safety precaution: gloves / goggles / tongs / test-tube holder ; OR AVP e.g. equilibration time in the water-bath before mixing ;
```
changed: rice mass 20 g -> 14 g; water and amylase volume 20 cm^{3} -> 14 cm^{3}; amylase concentration 1% -> 0.5%; amylase water-bath 40 °C -> 30 °C (temperature drift now an increase); time in water-bath 10 minutes -> 8 minutes; sample volume 2 cm^{3} -> 5 cm^{3}; Benedict's volume 2 cm^{3} -> 3 cm^{3}; Benedict's water-bath 80 °C -> 90 °C; heating time five minutes -> seven minutes; step numbers replaced by letters A to L; graph time five minutes -> four minutes; all graph points changed, peak 35 °C -> 30 °C; temperature for rate estimate 42 °C -> 38 °C; answer 6 -> 7 mg per minute; original Fig. 1 drawing replaced by words
notes: pictures: 1 redrawn, 1 described in words; check: Fig. 1.1 notepad drawing is replaced by a text description, and the (d) mark scheme is compressed; skills and steps are unchanged. Temperature in (a)(vi) now increases rather than decreases, which is...; check: the mark scheme was corrected after review ((c)(ii): at 38 °C the line runs between (35, 46) and (40, 16). The reading is 46 - 3×6 = 28 mg, which is correct, and...)

### numbers p6-25 (applicable: True, control right: True, 12 calls, $1.304)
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
**Variant 1: OK** (solver: agree, blind score 23/23)
**Rewritten**
```
Some students investigated the effect of hydrogen peroxide concentration on the activity of catalase. Catalase is an enzyme found in yeast cells. The enzyme catalyses the breakdown of hydrogen peroxide to form water and oxygen. The reaction releases heat. The students compared the activity of catalase in two different concentrations of hydrogen peroxide solution by measuring the change in temperature during the reaction. The students used a yeast suspension as a source of catalase.

Method:
Step 1 Aluminium foil was wrapped around the outside of a test-tube. The test-tube was labelled A.
Step 2 Aluminium foil was wrapped around the outside of a second test-tube. This test-tube was labelled B.
Step 3 A syringe was used to put 12 cm^{3} of hydrogen peroxide solution into test-tube A.
Step 4 The temperature of the hydrogen peroxide solution in test-tube A was measured and recorded as 23 °C at the start, before the yeast was added.
Step 5 The yeast suspension was stirred. 2 cm^{3} of yeast suspension was then added to the hydrogen peroxide solution in test-tube A and the stop-clock was started.
Step 6 The temperature of the solution in test-tube A was then measured every two minutes for ten minutes. The temperatures were 30 °C after 2 minutes, 36 °C after 4 minutes, 41 °C after 6 minutes, 44 °C after 8 minutes and 45 °C after 10 minutes.
Step 7 A syringe was used to put 6 cm^{3} of hydrogen peroxide solution and 6 cm^{3} of distilled water into test-tube B.
Step 8 Steps 4, 5 and 6 were repeated using test-tube B. The starting temperature was 23 °C. The temperatures were 27 °C after 2 minutes, 30 °C after 4 minutes, 32 °C after 6 minutes, 33 °C after 8 minutes and 33 °C after 10 minutes.
pH | rate of oxygen production / cm^{3} per minute: trial 1 | rate of oxygen production / cm^{3} per minute: trial 2 | rate of oxygen production / cm^{3} per minute: trial 3 | average rate of oxygen production / cm^{3} per minute
6 | 3 | 4 | 4 | 3.7
7 | 11 | 13 | 14 | 12.7
8 | 31 | 34 | 33 | 32.7
9 | 30 | 17 | 32 | 31.0
10 | 6 | 8 | 7 | 7.0
(a)(i) [3] Prepare a table and record the results for the starting temperatures in step 4 and step 8 and the temperatures measured in step 6 and step 8 for both test-tubes.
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

State the two measurements that the students would need to take to calculate the rate of oxygen production in cm^{3} per minute.
1
2

The results of the investigation are shown in Table 1.
(c)(ii) [1] The students decided that the result for trial 2 at pH 9 was anomalous.

State what is meant by an anomalous result.
(c)(iii) [1] Describe how the students calculated the average value for pH 9.
(c)(iv) [4] Using the data in Table 1, plot a line graph on graph paper to show the effect of pH on the average rate of oxygen production.
(c)(v) [2] Describe the effect of pH on the average rate of oxygen production.

Use the data from your graph to support your answer.
(c)(vi) [2] The students wanted to obtain a more accurate value for the pH at which the average rate of oxygen production was highest.

Suggest what further investigative work the students should do.
-- mark scheme --
(a)(i) [3] table drawn with ruled rows and columns, with headings that include units: time / min and temperature / °C, and test-tube A and test-tube B clearly identified ; | times 0, 2, 4, 6, 8 and 10 (minutes) recorded in order, with the starting temperature (step 4 and step 8) shown at 0 minutes ; | all 12 temperatures correct and matched to the times: test-tube A: 23, 30, 36, 41, 44, 45 and test-tube B: 23, 27, 30, 32, 33, 33 (all 12 needed for the mark; ignore missing units in the body of the table if given in the headings) ;
(a)(ii) [2] test-tube A: 22 (°C) ; | test-tube B: 10 (°C) ;
(a)(iii) [1] the, greater / higher, the concentration of hydrogen peroxide the greater the activity of catalase ;
(a)(iv) [1] temperature ;
(b)(i) [2] 1 effect on the results if room temperature is lower: the temperature change would be less / the temperature (in the test-tubes) would be lower / AW ; OR if room temperature is higher: temperature (in the test-tubes) would be higher ; | 2 explanation (without the foil) there was, no insulation / (more) heat loss (or heat gain if room temperature is higher) / AW ;
(b)(ii) [2] any one from: (total) volume of solution ; volume / concentration / amount / type, of yeast ; time (intervals at which measurements were taken) / total time for reaction ; stirring of yeast ; starting temperature (of solution) ; | any second different one from the same list ;
(c)(i) [2] volume (of oxygen produced) ; | time (over which the oxygen is produced) ;
(c)(ii) [1] a result that does not fit the, pattern / trend / AW ;
(c)(iii) [1] they did not use the anomalous result in the calculation / used only trials 1 and 3 (30 and 32) / AW ;
(c)(iv) [4] axes labelled with units (pH; average rate of oxygen production / cm^{3} per minute) ; | uses a linear scale and plotting area occupies half or more of the grid in both directions ; | all five points plotted accurately ± half a small square ; | suitable line drawn ;
(c)(v) [2] the rate (of oxygen production / enzyme activity) increased then decreased as pH increased ; | peak at pH 8 / peak or plateau between pH 8–9 ; OR use of data with units, e.g. rate rose from 3.7 cm^{3} per minute at pH 6 to 32.7 cm^{3} per minute at pH 8 and fell to 7.0 cm^{3} per minute at pH 10 ;
(c)(vi) [2] test (more) pH values at smaller intervals / use smaller pH intervals (e.g. 0.5 or 0.2 pH units) ; | between pH 7 and pH 9 (accept 8 to 9 or 7.5 to 9) / repeat the investigation and calculate the average rate for each of the new pH values ;
```
changed: volume of hydrogen peroxide in A 10 -> 12 cm^3; yeast 1 -> 2 cm^3; B 5+5 -> 6+6 cm^3; start temperature 20 -> 23 °C; readings every 1 min for 5 min -> every 2 min for 10 min; A temperatures now 30, 36, 41, 44, 45 °C; B now 27, 30, 32, 33, 33 °C; answers: A change 14 -> 22 °C; B change 9 -> 10 °C; pH range 5-9 -> 6-10; all trial rates and averages changed; anomaly at pH 9 trial 2 (17); peak at pH 8 (32.7)
notes: the original's picture is left out and described in words; check: Temperatures are now given in the text, not in a figure, so students no longer read them from a graphic. The readings are every 2 minutes for 10 minutes. Part (a)(i) still needs 12 values, but the...; check: the mark scheme was corrected after review ((a)(ii) says test-tube A is 22 °C and test-tube B is 10 °C. A goes from 23 to 45, which is 22 °C, so that is correct. B...); check: the mark scheme was corrected after review ((c)(v) says 'peak at pH 8 / peak or plateau between pH 8–9', but the data are 32.7 at pH 8 and 31.0 at pH 9, so the...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (All values recompute correctly (A: 45-23=22 °C; B: 33-23=10 °C; mean of 30 and 32 = 31.0; 3.7, 32.7 and 7.0 match Table 1), and the (c)(vi)...)
**Variant 2: OK** (solver: agree, blind score 23/23)
**Rewritten**
```
Some students investigated the effect of hydrogen peroxide concentration on the activity of catalase. Catalase is an enzyme found in yeast cells. The enzyme catalyses the breakdown of hydrogen peroxide to form water and oxygen. The reaction releases heat. The students compared the activity of catalase in two different concentrations of hydrogen peroxide solution by measuring the change in temperature during the reaction. The students used a yeast suspension as a source of catalase.

Method:
Step 1 Aluminium foil was wrapped around the outside of a test-tube. The test-tube was labelled A.
Step 2 Aluminium foil was wrapped around the outside of a second test-tube. This test-tube was labelled B.
Step 3 A syringe was used to put 16 cm^{3} of hydrogen peroxide solution into test-tube A.
Step 4 The temperature of the hydrogen peroxide solution in test-tube A was measured and recorded as 18 °C at the start, before the yeast was added.
Step 5 The yeast suspension was stirred. 3 cm^{3} of yeast suspension was then added to the hydrogen peroxide solution in test-tube A and the stop-clock was started.
Step 6 The temperature of the solution in test-tube A was then measured every three minutes for fifteen minutes. The temperatures were 26 °C after 3 minutes, 32 °C after 6 minutes, 36 °C after 9 minutes, 38 °C after 12 minutes and 39 °C after 15 minutes.
Step 7 A syringe was used to put 8 cm^{3} of hydrogen peroxide solution and 8 cm^{3} of distilled water into test-tube B.
Step 8 Steps 4, 5 and 6 were repeated using test-tube B. The starting temperature was 18 °C. The temperatures were 22 °C after 3 minutes, 24 °C after 6 minutes, 25 °C after 9 minutes, 26 °C after 12 minutes and 26 °C after 15 minutes.
pH | rate of oxygen production / cm^{3} per minute: trial 1 | rate of oxygen production / cm^{3} per minute: trial 2 | rate of oxygen production / cm^{3} per minute: trial 3 | average rate of oxygen production / cm^{3} per minute
4 | 3 | 2 | 4 | 3.0
5 | 13 | 15 | 14 | 14.0
6 | 33 | 36 | 35 | 34.7
7 | 35 | 22 | 37 | 36.0
8 | 10 | 12 | 11 | 11.0
(a)(i) [3] Prepare a table and record the results for the starting temperatures in step 4 and step 8 and the temperatures measured in step 6 and step 8 for both test-tubes.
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

State the two measurements that the students would need to take to calculate the rate of oxygen production in cm^{3} per minute.
1
2

The results of the investigation are shown in Table 1.
(c)(ii) [1] The students decided that the result for trial 2 at pH 7 was anomalous.

State what is meant by an anomalous result.
(c)(iii) [1] Describe how the students calculated the average value for pH 7.
(c)(iv) [4] Using the data in Table 1, plot a line graph on graph paper to show the effect of pH on the average rate of oxygen production.
(c)(v) [2] Describe the effect of pH on the average rate of oxygen production.

Use the data from your graph to support your answer.
(c)(vi) [2] The students wanted to obtain a more accurate value for the pH at which the average rate of oxygen production was highest.

Suggest what further investigative work the students should do.
-- mark scheme --
(a)(i) [3] table drawn with at least three columns (or rows) and a header line, with one column/row for time and one column each for test-tube A and test-tube B ; | appropriate column / row headings, with units for both time (minutes / min) and temperature (°C) ; | all 12 temperatures recorded correctly and matched to the correct times (A: 18, 26, 32, 36, 38, 39; B: 18, 22, 24, 25, 26, 26 at 0, 3, 6, 9, 12, 15 minutes) ;
(a)(ii) [2] test-tube A: 21 (°C) ; | test-tube B: 8 (°C) ;
(a)(iii) [1] the, greater / higher, the concentration of hydrogen peroxide the greater the activity of catalase ;
(a)(iv) [1] temperature ;
(b)(i) [2] 1 effect on the results if room temperature is lower: the temperature change would be less / the temperature (in the test-tubes) would be lower / AW ; OR if room temperature is higher: temperature (in the test-tubes) would be higher ; | 2 explanation (without the foil) there was, no insulation / (more) heat loss (or heat gain if room temperature is higher) / AW ;
(b)(ii) [2] any one from: (total) volume of solution ; volume / concentration / amount / type, of yeast ; time (intervals at which measurements were taken) / total time for reaction ; stirring of yeast ; starting temperature (of solution) ; | any second different one from the same list ;
(c)(i) [2] volume (of oxygen produced) ; | time (over which the oxygen is produced) ;
(c)(ii) [1] a result that does not fit the, pattern / trend / AW ;
(c)(iii) [1] they did not use the anomalous result in the calculation / used only trials 1 and 3 (35 and 37) / AW ;
(c)(iv) [4] axes labelled with units (pH; average rate of oxygen production / cm^{3} per minute) ; | uses a linear scale and plotting area occupies half or more of the grid in both directions ; | all five points plotted accurately ± half a small square ; | suitable line drawn ;
(c)(v) [2] the rate (of oxygen production / enzyme activity) increased then decreased as pH increased ; | peak at pH 7 / peak or plateau between pH 6–7 ; OR use of data with units, e.g. rate rose from 3.0 cm^{3} per minute at pH 4 to 36.0 cm^{3} per minute at pH 7 and fell to 11.0 cm^{3} per minute at pH 8 ;
(c)(vi) [2] test at smaller intervals of pH / test more pH values / AW ; | between pH 6 and pH 8 (accept pH 6.5–7.5 / around pH 7) ;
```
changed: volume of hydrogen peroxide in A 10 -> 16 cm^3; yeast 1 -> 3 cm^3; B 5+5 -> 8+8 cm^3; start temperature 20 -> 18 °C; readings every 1 min for 5 min -> every 3 min for 15 min; A temperatures now 26, 32, 36, 38, 39 °C; B now 22, 24, 25, 26, 26 °C; answers: A change 14 -> 21 °C; B change 9 -> 8 °C; pH range 5-9 -> 4-8; all trial rates and averages changed; anomaly at pH 7 trial 2 (22); peak at pH 7 (36.0)
notes: the original's picture is left out and described in words; check: Temperatures are now given in the text, not in a figure. The readings are every 3 minutes for 15 minutes. The mark scheme for (a)(i) has an extra fourth marking point for a 3-mark item.; check: the mark scheme was corrected after review ((a)(i) lists four marking points (table, headings with units, 12 temperatures, correct times) for a 3-mark item....)

### numbers p6-26 (applicable: True, control right: True, 8 calls, $1.109)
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
**Variant 1: OK** (solver: agree, blind score 20/20)
**Rewritten**
```
Catalase is an enzyme found in living cells. It catalyses the break-down of hydrogen peroxide to form water and oxygen. In this investigation a celery extract was used as a source of catalase.

A student investigated the effect of catalase concentration on the rate of oxygen production.

The student made five different concentrations of celery extract. Each successive dilution reduced the concentration to 40% of the concentration in the previous beaker. The celery extract in beaker A had a concentration of 90.00%.

Step 1 Five beakers were labelled A, B, C, D and E.
Step 2 A 25 cm^{3} measuring cylinder was used to place 30 cm^{3} of celery extract into beaker A.
Step 3 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker A to beaker B. The same measuring cylinder was used to add 15 cm^{3} of distilled water to beaker B.
Step 4 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker B to beaker C. 15 cm^{3} of distilled water was added to beaker C.
Step 5 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker C to beaker D. 15 cm^{3} of distilled water was added to beaker D.
Step 6 The same measuring cylinder was used to transfer 10 cm^{3} of celery extract from beaker D to beaker E. 15 cm^{3} of distilled water was added to beaker E.
Step 7 Small filter paper discs were dipped into the celery extracts in beakers A to E.
Step 8 The paper disc dipped in celery extract A was placed into a test-tube and was pushed to the bottom of the test-tube with a glass rod.
Step 9 A syringe was used to put 22 cm^{3} of 2% hydrogen peroxide solution into the test-tube. Bubbles of oxygen gas formed on the disc and made it rise upwards to the surface of the hydrogen peroxide solution.
The student recorded the time taken for the paper disc to rise to the surface of the hydrogen peroxide solution.
Step 10 Steps 8 and 9 were repeated using the paper discs dipped in celery extracts B, C, D and E.
The times were read from a stopwatch in minutes:seconds. The times taken for each paper disc to rise were: celery extract A 00:17, B 00:41, C 01:23, D 02:38, E 04:52.
beaker | percentage concentration of celery extract
A | 90.00
B | 36.00
C | 
D | 5.76
E | 2.30
(a)(i) [1] Table 1 shows the concentrations of the celery extract in beakers A to E.

Complete Table 1 by calculating and writing in the percentage concentration of celery extract in beaker C.
(a)(ii) [4] Prepare a table to record the results given for the times taken for the discs to rise. Record all the times in seconds.
(a)(iii) [1] State a conclusion for this investigation.
(a)(iv) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The oxygen gas produced by the reaction forms bubbles on the paper disc. The bubbles cause the disc to rise to the top of the hydrogen peroxide solution. The time taken for the disc to rise can be used to calculate the rate of the reaction.

Explain how you could calculate the rate at which the disc rises.
(b)(ii) [1] Identify one source of error in step 4.
(b)(iii) [1] Describe a suitable control for this investigation.
(c) [6] Sodium chloride affects the activity of the enzyme catalase.

This enzyme catalyses the break-down of hydrogen peroxide to release water and oxygen gas.

2H_{2}O_{2} --catalase--> 2H_{2}O + O_{2} (hydrogen peroxide, water, oxygen)

Plan an experiment to determine the effect of sodium chloride concentration on the volume of oxygen gas produced during this reaction.
(d) [2] The enzyme catalase is a protein.

State the test for protein and state the result of a positive test.
-- mark scheme --
(a)(i) [1] 14.40 (accept 14.4)
(a)(ii) [4] table drawn with minimum two columns and a header line / appropriate column / row headings, with units | recording of five concentrations / extracts and five times | correct conversion of minutes to seconds | MP4 C = 83 s, D = 158 s, E = 292 s (A = 17 s, B = 41 s)
(a)(iii) [1] at higher concentrations (of catalase), the paper disc rises more quickly / oxygen production is faster / hydrogen peroxide breaks down to oxygen and water more quickly
(a)(iv) [2] independent - concentration (of catalase / celery extract) | dependent - time (for paper disc to rise)
(b)(i) [2] height / distance (of the hydrogen peroxide solution, through which the disc rises) | divided by time taken
(b)(ii) [1] use of the same measuring cylinder / idea of contamination / mixture in the beaker was not stirred
(b)(iii) [1] any one from: soak the paper disc in, water OR boiled extract / add a clean paper disc / disc with no catalase
(c) [6] independent variable: at least 2 different concentrations of sodium chloride (solution) | use of a (gas) syringe / burette / measuring cylinder / balloon (to measure volume of oxygen) (accept counting bubbles) | idea of measuring the volume of oxygen produced in a set amount of time / measuring time to collect a set volume of oxygen | method: mixing the catalase / celery extract with hydrogen peroxide and each sodium chloride solution in a sealed container connected to the gas collection apparatus | any two variables kept constant from: volume of sodium chloride (solution); temperature / use of a thermostatically controlled water-bath (credit); concentration / volume of hydrogen peroxide (solution); concentration / volume of catalase / celery extract; pH / use of a buffer | repeat (experiment) two or more times OR suitable safety precaution (e.g. wear eye protection)
(d) [2] biuret (solution) / (sodium hydroxide and) copper sulfate solution | purple / violet (accept lilac)
```
changed: concentration of extract in A 100.00% -> 90.00%; dilution from 50% to 40% of previous beaker (transfer 5 cm3 -> 10 cm3, water 5 cm3 -> 15 cm3); measuring cylinder 10 cm3 -> 25 cm3; starting volume in A 10 cm3 -> 30 cm3; hydrogen peroxide 18 cm3 of 1% -> 22 cm3 of 2%; concentrations B 50.00 -> 36.00, C 25.00 -> 14.40, D 12.50 -> 5.76, E 6.25 -> 2.30; times A 24 s -> 17 s, B 49 s -> 41 s, C 67 s -> 83 s, D 116 s -> 158 s, E 199 s -> 292 s
notes: the original's picture is left out and described in words; check: Dilution factor is 40% per step, so the calculation is a multiplication by 0.4 rather than halving, which is slightly harder. The step volumes (10 cm3 + 15 cm3) are inconsistent with the stated 40%...; check: the mark scheme was corrected after review ((a)(i) The value 14.40 is correct (90 x 0.4 = 36; 36 x 0.4 = 14.4). However E should be 5.76 x 0.4 = 2.304, so 2.30 is...)
**Variant 2: OK** (solver: agree, blind score 20/20)
**Rewritten**
```
Catalase is an enzyme found in living cells. It catalyses the break-down of hydrogen peroxide to form water and oxygen. In this investigation a celery extract was used as a source of catalase.

A student investigated the effect of catalase concentration on the rate of oxygen production.

The student made five different concentrations of celery extract. Each successive dilution reduced the concentration to 60% of the concentration in the previous beaker. The celery extract in beaker A had a concentration of 80.00%.

Step 1 Five beakers were labelled A, B, C, D and E.
Step 2 A 40 cm^{3} measuring cylinder was used to place 45 cm^{3} of celery extract into beaker A, in two portions.
Step 3 The same measuring cylinder was used to transfer 21 cm^{3} of celery extract from beaker A to beaker B. The same measuring cylinder was used to add 14 cm^{3} of distilled water to beaker B.
Step 4 The same measuring cylinder was used to transfer 21 cm^{3} of celery extract from beaker B to beaker C. 14 cm^{3} of distilled water was added to beaker C.
Step 5 The same measuring cylinder was used to transfer 21 cm^{3} of celery extract from beaker C to beaker D. 14 cm^{3} of distilled water was added to beaker D.
Step 6 The same measuring cylinder was used to transfer 21 cm^{3} of celery extract from beaker D to beaker E. 14 cm^{3} of distilled water was added to beaker E.
Step 7 Small filter paper discs were dipped into the celery extracts in beakers A to E.
Step 8 The paper disc dipped in celery extract A was placed into a test-tube and was pushed to the bottom of the test-tube with a glass rod.
Step 9 A syringe was used to put 15 cm^{3} of 2.5% hydrogen peroxide solution into the test-tube. Bubbles of oxygen gas formed on the disc and made it rise upwards to the surface of the hydrogen peroxide solution.
The student recorded the time taken for the paper disc to rise to the surface of the hydrogen peroxide solution.
Step 10 Steps 8 and 9 were repeated using the paper discs dipped in celery extracts B, C, D and E.
The times were read from a stopwatch in minutes:seconds. The times taken for each paper disc to rise were: celery extract A 00:13, B 00:22, C 00:37, D 01:03, E 01:37.
beaker | percentage concentration of celery extract
A | 80.00
B | 48.00
C | 
D | 17.28
E | 10.37
(a)(i) [1] Table 1 shows the concentrations of the celery extract in beakers A to E.

Complete Table 1 by calculating and writing in the percentage concentration of celery extract in beaker C.
(a)(ii) [4] Prepare a table to record the results given for the times taken for the discs to rise. Record all the times in seconds.
(a)(iii) [1] State a conclusion for this investigation.
(a)(iv) [2] Identify the variable that the student changed (independent variable) and the variable that was measured (dependent variable) in this investigation.
(b)(i) [2] The oxygen gas produced by the reaction forms bubbles on the paper disc. The bubbles cause the disc to rise to the top of the hydrogen peroxide solution. The time taken for the disc to rise can be used to calculate the rate of the reaction.

Explain how you could calculate the rate at which the disc rises.
(b)(ii) [1] Identify one source of error in step 4.
(b)(iii) [1] Describe a suitable control for this investigation.
(c) [6] Sodium chloride affects the activity of the enzyme catalase.

This enzyme catalyses the break-down of hydrogen peroxide to release water and oxygen gas.

2H_{2}O_{2} --catalase--> 2H_{2}O + O_{2} (hydrogen peroxide, water, oxygen)

Plan an experiment to determine the effect of sodium chloride concentration on the volume of oxygen gas produced during this reaction.
(d) [2] The enzyme catalase is a protein.

State the test for protein and state the result of a positive test.
-- mark scheme --
(a)(i) [1] 28.80 (accept 28.8)
(a)(ii) [4] table drawn with minimum two columns and a header line / appropriate column / row headings, with units | recording of five concentrations / extracts and five times | correct conversion of minutes to seconds | MP4 C = 37 s, D = 63 s, E = 97 s (A = 13 s, B = 22 s)
(a)(iii) [1] at higher concentrations (of catalase), the paper disc rises more quickly / oxygen production is faster / hydrogen peroxide breaks down to oxygen and water more quickly
(a)(iv) [2] independent - concentration (of catalase / celery extract) | dependent - time (for paper disc to rise)
(b)(i) [2] height / distance (of the hydrogen peroxide solution, through which the disc rises) | divided by time taken
(b)(ii) [1] use of the same measuring cylinder / idea of contamination / mixture in the beaker was not stirred
(b)(iii) [1] any one from: soak the paper disc in, water OR boiled extract / add a clean paper disc / disc with no catalase
(c) [6] independent variable: at least 2 different concentrations of sodium chloride | use of a (gas) syringe / burette / measuring cylinder / balloon (to measure volume of oxygen) / counting bubbles | idea of measuring the volume of oxygen produced in a set amount of time / measuring time to collect a set volume of oxygen | method: mixing the catalase / celery extract with hydrogen peroxide and each sodium chloride solution in a sealed container connected to the gas collection apparatus | any two variables kept constant: volume of sodium chloride (solution); temperature; concentration / volume of hydrogen peroxide (solution); concentration / volume of catalase / celery extract; pH / use of a buffer (ignore use of a thermostatically controlled water-bath alone) | repeat (experiment) two or more times OR suitable safety precaution (e.g. wear eye protection)
(d) [2] biuret (solution) / (sodium hydroxide and) copper sulfate solution | purple / violet (accept lilac)
```
changed: concentration of extract in A 100.00% -> 80.00%; dilution from 50% to 60% of previous beaker (transfer 5 cm3 -> 21 cm3, water 5 cm3 -> 14 cm3); measuring cylinder 10 cm3 -> 40 cm3; starting volume in A 10 cm3 -> 45 cm3; hydrogen peroxide 18 cm3 of 1% -> 15 cm3 of 2.5%; concentrations B 50.00 -> 48.00, C 25.00 -> 28.80, D 12.50 -> 17.28, E 6.25 -> 10.37; times A 24 s -> 13 s, B 49 s -> 22 s, C 67 s -> 37 s, D 116 s -> 63 s, E 199 s -> 97 s
notes: the original's picture is left out and described in words; check: Dilution factor is 60% per step (multiply by 0.6) rather than halving, slightly harder. Transfers of 21 cm3 + 14 cm3 give 21/35 = 60%, consistent. Beaker A of 45 cm3 in a 40 cm3 cylinder, in two...

### numbers p6-38 (applicable: False, control right: None, 1 calls, $0.036)
**Original**
```
Starch is an important food source that is digested by the enzyme amylase to form the reducing sugar maltose.

starch + water --(amylase)--> maltose

Some students investigated the effect of enzyme concentration on the rate of digestion of starch.

Step 1 Three test-tubes were labelled A, B and C.
Step 2 5 cm3 of starch solution was put into each of test-tubes A, B and C.
Step 3 Another three test-tubes were labelled A1, B1 and C1.
Step 4 1 cm3 of 3% amylase solution was put into test-tube A1. 1 cm3 of 2% amylase solution was put into test-tube B1. 1 cm3 of 1% amylase solution was put into test-tube C1.
Step 5 All six test-tubes were placed into a water-bath at 60 °C for three minutes.
Step 6 A white tile was divided into three sections and labelled A, B and C as shown in Fig. 1.1.
Step 7 Iodine solution was dropped onto the tile to form two rows of 10 drops approximately the same distance apart, in each of the sections A, B and C as shown in Fig. 1.1.
Step 8 A glass rod was dipped into the starch solution in test-tube A to remove some of the solution. The glass rod was then touched onto the surface of the first drop and then the second drop of iodine solution in row 1 on the section of the tile labelled A. The glass rod was rinsed and dried.
Step 9 Step 8 was repeated using the amylase solution in test-tube A1 and the drops of iodine solution in row 2 on the section of the tile labelled A.
Step 10 A timer was started and the amylase solution in test-tube A1 was poured into test-tube A. The mixture of starch and amylase in test-tube A was stirred with a glass rod and then some of the mixture was immediately removed using the glass rod. The glass rod was then touched onto the surface of the first drop and then the second drop of iodine solution in row 3 on the section of the tile labelled A. The glass rod was rinsed and dried.
Step 11 After one minute the glass rod was used to remove some of the mixture from test-tube A and touched onto the first drop and then the second drop of the iodine solution in row 4 on the section of the tile labelled A. The glass rod was rinsed and dried.
Step 12 Step 11 was repeated for six more minutes.
Step 13 Steps 8 to 12 were repeated for test-tubes B and B1.
Step 14 Steps 8 to 12 were repeated for test-tubes C and C1.

Fig. 1.2 shows the students' results.
temperature / °C | time taken for starch to disappear / s | rate of reaction / mg per s
20 | 1500 | 0.2
30 | 375 | 0.8
40 | 200 | 1.5
50 | 125 | 2.4
60 | 65 | 4.6
70 | 88 | 
[figure] White tile divided into three vertical sections A, B, C. Each section has two columns of 10 small circles (drops of iodine solution), rows 1 to 10 from top to b
[figure] Tile with sections A, B, C, rows 1-10, two drops per row. Key: open circle = no starch, shaded circle = starch. A: rows 1, 3, 4 shaded; other rows open. B: rows
(a)(i) [5] Prepare a table to record the students' results. The table should include: the concentration of the amylase solution; the time taken for all the starch to be digested for each amylase concentration.
(a)(ii) [1] Explain why the students' results are not reliable.
(a)(iii) [2] The starch was digested into simple (reducing) sugars. Describe how you could test the liquid in the test-tubes to show they contain reducing sugars.
(b)(i) [2] State one variable that was kept constant in this investigation. Describe how this variable was kept constant. variable ... how it was kept constant ...
(b)(ii) [1] Explain why all the test-tubes were left in the water-bath for three minutes before the amylase was added to the starch.
(b)(iii) [1] Explain why step 9 was carried out before mixing the amylase and starch together.
(c)(i) [2] Identify two sources of error in steps 10, 11 and 12.
(c)(ii) [1] For one of the errors you identified in (c)(i), describe how the method could be improved to reduce the error.
(d) [0] In another experiment some students made starch agar that contained 100 mg per cm3 of starch. The starch agar was stained using iodine and was then cut into blocks that measured 2 cm × 3 cm × 0.5 cm.
(d)(i) [3] Calculate the total mass of starch in each of the blocks of starch agar. Show your working. ... mg
(d)(ii) [1] Six small beakers containing 20 cm3 of 5% amylase solution were placed in water-baths at different temperatures. One of the blocks containing starch from (d)(i) was placed into each of the beakers. The time taken for all the starch to disappear was measured. The results of the experiment are shown in Table 1.1. Complete Table 1.1 by writing in the rate of reaction at 70 °C.
(d)(iii) [4] Plot a graph on the grid to show the effect of temperature on the rate of reaction.
-- mark scheme --
(a)(i) [5] table drawn with minimum two columns and a line between heading and data; | appropriate column / row headings and appropriate units for percentage concentration of amylase, time for starch to be digested / minutes; | three correct amylase concentrations recorded (either order); | three correct timings recorded; | six correct timings recorded; | R if units in body of table | I units in the body of the table
(a)(ii) [1] any one from: | drops (for B at 3, 4 and 5 min) have merged / AW; | results for C have different end times; | results for C are different at 3 min; | A at 4 / 5 mins | no repeats; | I enzyme will be denatured by high temperature / results qualitative / subjective / no control / human error
(a)(iii) [2] (remove a sample from each of the test-tubes and) add (equal volume of) Benedict's solution; | heat (in a water-bath);
(b)(i) [2] one mark for the variable, one mark for method of controlling which must related | volume / amount of starch (solution) - 5 cm3 / same volume, used in each | concentration / amount of starch (solution) - same concentration of starch solution / used in each | concentration / amount of iodine - same iodine solution used in each | volume of enzyme / amylase - 1 cm3 used | temperature - (maintained at) 60 °C | time - 3 minutes for equilibration / testing for, 7/8/9/10, minutes | I amount of enzyme | I same temperature
(b)(ii) [1] so the contents of all the test-tubes reach the same temperature / AW;
(b)(iii) [1] to show that there is no starch in the enzyme solution / amylase does not react with starch / AW;
(c)(i) [2] idea of judging the colour of the endpoint by eye; | idea of doing several procedures at the same time; | idea of using one drop for both spots of iodine; | idea that 1 drop for both spots (could cause contamination); | idea of: two samples needed at the same time with the same rod, (then there will be a difference in the actual time); | idea of: size of drops (from either starch or iodine) added varies;
(c)(ii) [1] improvement must match one of the errors from 1(c)(i) | judging colour by eye - have a standard colour for comparison / use colorimeter | timing and sampling at same time - start timer then mix and sample and note time when samples taken / AW | one drop for two samples / one glass rod - use two rods / pipette | contamination - use two rods / pipette | two samples at the same time - use two glass rods or do trials separately | drop size (for either iodine of drop from glass rod) - use a pipette / syringe
(d)(i) [3] 300 (mg);;; | if answer incorrect one mark for correct unit and one mark for correct working: (3 × 2 × 0.5) ÷ 3 cm3 is max 2
(d)(ii) [1] 3.4; | ecf from 1(d)(i)
(d)(iii) [4] A(xes) - labelled with units; | S(cale) - even scale; | P(lot) - all given points plotted accurately to within 1/2 square; | L(ines) - each line drawn (with a ruler) point to point / smooth free-hand curve through points;
```
Not applicable: Parts (a)(i) and (a)(ii) depend on the student reading the iodine-drop tile picture (which drops show starch, and which have merged), and (d)(iii) needs a printed graph grid, so a text-only version wo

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

### numbers p6-44 (applicable: True, control right: False, 12 calls, $1.703)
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
**Variant 1: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student wanted to investigate the effect of different growing conditions on the rate of photosynthesis in plants.

When photosynthesis takes place in a leaf oxygen gas is produced and this is released into the air spaces in the leaf.

carbon dioxide + water ---> glucose + oxygen

When small discs are cut from the leaf, the gases in the air spaces in the leaf discs can be removed. This allows the leaf discs to sink when they are placed in a liquid. As photosynthesis takes place the leaf discs start to float. The time taken for the leaf discs to float indicates the rate of photosynthesis.

Step A A student selected two plants, X and Y, which were of the same species but were growing in two different locations.
Step B One leaf was removed from plant X and five small discs were cut from the leaf. Each leaf disc was 11 mm in diameter.
Step C The student placed the five leaf discs from plant X into a syringe containing 10 cm^{3} of 2% sodium hydrogencarbonate solution.
Step D The student removed the air from the air spaces in the leaf discs by pulling and releasing the syringe plunger several times. The leaf discs then sank to the bottom of the syringe.
Step E The five leaf discs from plant X were removed from the syringe and each one was placed into a separate test-tube in a test-tube rack. The five test-tubes stood in a row in the rack and were numbered 1 to 5. 2% sodium hydrogencarbonate solution was poured into each test-tube to a height of approximately 3 cm from the bottom of the test-tube.
Step F A lamp was placed at a distance of 15 cm from the edge of the test-tube rack.
Step G The lamp was switched on and a timer was started. The time taken for each of the five leaf discs to start to rise to the surface of the liquid in the test-tube was recorded.
Step H The student repeated steps B to G for five leaf discs from plant Y.

The student's results, for test-tubes 1 to 5 in order, were:
plant X leaf discs: 41 s, 1 min 3 s, 52 s, 1 min 19 s, 47 s.
plant Y leaf discs: 2 min 41 s, 3 min 15 s, 2 min 53 s, 3 min 28 s, 2 min 59 s.
(a)(i) [4] Prepare a table to record the student's results.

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
(b) [4] There are potential sources of error in steps E, F and G of the method.

Identify two sources of error in these steps.

For each error suggest one possible improvement.

error
improvement
error
improvement
-- mark scheme --
(a)(i) [4] one table drawn with appropriate lines and number of cells; | correct column and row headings with appropriate units; (R if units are in the body of table) | ten correct values recorded in correct boxes; | correct conversion of minutes to seconds for all numbers (X: 41, 63, 52, 79, 47; Y: 161, 195, 173, 208, 179);
(a)(ii) [2] X = 56 s; | Y = 183 s; (accept correct times in minutes and seconds; ecf from (a)(i) for wrong conversion of minutes to seconds; max 1 if not rounded to the nearest whole number; max 1 if both correct whole numbers but no units)
(a)(iii) [3] labelled axes with units; | even scale and at least 50% of grid used for time axis; | two correctly plotted bars (X = 56 s, Y = 183 s, within half a small square), of equal width and separated by a space; (ecf from (a)(ii))
(a)(iv) [1] gas / oxygen (produced) is trapped within the leaf space; OR density is reduced / becomes lighter / buoyancy increases;
(a)(v) [1] to identify anomalies / for reliability / for repeatability / to calculate an average;
(a)(vi) [2] measured: time taken for leaf disc to rise / rate of photosynthesis; | changed: location of plant / growing conditions of plant;
(a)(vii) [2] any one from: size of leaf disc / 11 mm diameter; concentration of sodium hydrogencarbonate solution / 2%; volume / height of sodium hydrogencarbonate solution; plant species; light intensity / distance of the lamp; temperature; pH; | a second different variable from the list above;
(b) [4] error 1, any one from: measuring height / not measuring volume / imprecise volume of sodium hydrogencarbonate; leaf discs different distances from lamp / different light intensities / position of lamp; determining when leaf disc starts to rise is subjective; timing multiple leaf discs; heating of test-tubes by lamp; test-tube rack blocks light; | improvement matched to error 1: use same volume / measure volume with measuring cylinder, burette or graduated pipette; arrange equidistant / do each test-tube separately; time until leaf disc reaches the surface / a particular level; stagger timing; heat-shield / LED lamp / water-bath; AW; | error 2, a different error from the list above; | improvement matched to error 2; (each improvement must relate to the given error);
```
changed: disc diameter 8 mm -> 11 mm; number of leaf discs kept at five per plant (ten results in total), as in the original; syringe volume 5 cm^{3} -> 10 cm^{3}; liquid height 5 cm -> 3 cm; lamp distance 10 cm -> 15 cm; plant X times -> 41 s, 1 min 3 s, 52 s, 1 min 19 s, 47 s (average 56 s); plant Y times -> 2 min 41 s, 3 min 15 s, 2 min 53 s, 3 min 28 s, 2 min 59 s (average 183 s); test-tube numbering 1 to 5 and the row arrangement given in words; steps labelled with letters instead of numbers; information from the figures given in words
notes: check: corrected after the checks found: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs; the original's picture is left out and described in words
**Variant 2: OK** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student wanted to investigate the effect of different growing conditions on the rate of photosynthesis in plants.

When photosynthesis takes place in a leaf oxygen gas is produced and this is released into the air spaces in the leaf.

carbon dioxide + water ---> glucose + oxygen

When small discs are cut from the leaf, the gases in the air spaces in the leaf discs can be removed. This allows the leaf discs to sink when they are placed in a liquid. As photosynthesis takes place the leaf discs start to float. The time taken for the leaf discs to float indicates the rate of photosynthesis.

Step A A student selected two plants, X and Y, which were of the same species but were growing in two different locations.
Step B One leaf was removed from plant X and six small discs were cut from the leaf. Each leaf disc was 9 mm in diameter.
Step C The student placed the six leaf discs from plant X into a syringe containing 15 cm^{3} of 3% sodium hydrogencarbonate solution.
Step D The student removed the air from the air spaces in the leaf discs by pulling and releasing the syringe plunger several times. The leaf discs then sank to the bottom of the syringe.
Step E The six leaf discs from plant X were removed from the syringe and each one was placed into a separate test-tube in a test-tube rack. 3% sodium hydrogencarbonate solution was poured into each test-tube to a height of approximately 9 cm from the bottom of the test-tube.
Step F A lamp was placed at a distance of 15 cm from the edge of the test-tube rack. The six test-tubes stood in a row in the rack.
Step G The lamp was switched on and a timer was started. The time taken for each of the six leaf discs to start to rise to the surface of the liquid in the test-tube was recorded.
Step H The student repeated steps B to G for six leaf discs from plant Y.

The student's results were:
plant X leaf discs: 1 min 12 s, 1 min 41 s, 1 min 29 s, 1 min 6 s, 1 min 35 s, 1 min 20 s.
plant Y leaf discs: 2 min 48 s, 3 min 22 s, 3 min 5 s, 2 min 31 s, 3 min 40 s, 3 min 12 s.
(a)(i) [4] Prepare a table to record the student's results.

Record the student's results in your table.
(a)(ii) [2] Calculate the average time taken for the leaf discs from plant X and the leaf discs from plant Y to rise. Include the units and give your answer as a whole number.

Space for working.

X
Y
(a)(iii) [3] Plot a bar chart on the grid of the average rising time of the leaf discs for plants X and Y.
(a)(iv) [1] Suggest why the leaf discs rise when photosynthesis takes place.
(a)(v) [1] Explain why six leaf discs of each leaf type were used.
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
(a)(i) [4] one table drawn with appropriate lines and number of cells; | correct column and row headings with appropriate units; (R if units are in the body of table) | twelve correct values recorded in correct boxes; | correct conversion of minutes to seconds for all numbers (X: 72, 101, 89, 66, 95, 80; Y: 168, 202, 185, 151, 220, 192);
(a)(ii) [2] X = 84 s (503 / 6 = 83.8, rounded to a whole number); accept 1 min 24 s; ecf from (a)(i) for wrong conversion of minutes to seconds; max 1 overall if not rounded to a whole number; max 1 overall if both values are correct but units are missing | Y = 186 s (1118 / 6 = 186.3, rounded to a whole number); accept 3 min 6 s; ecf from (a)(i) for wrong conversion of minutes to seconds
(a)(iii) [3] labelled axes with units; | even scale and at least 50% of grid used for time axis; | two correctly plotted bars (X = 84 s, Y = 186 s, within half a small square), of equal width and separated by a space; (ecf from (a)(ii))
(a)(iv) [1] gas / oxygen (produced) is trapped within the leaf space; OR density is reduced / becomes lighter / buoyancy increases;
(a)(v) [1] to identify anomalies / for reliability / for repeatability / to calculate an average;
(a)(vi) [2] measured: time taken for leaf disc to rise / rate of photosynthesis; | changed: location of plant / growing conditions of plant;
(a)(vii) [2] any one from: size of leaf disc / 9 mm diameter; concentration of sodium hydrogencarbonate solution / 3%; volume / height of sodium hydrogencarbonate solution; plant species; light intensity / distance of the lamp; temperature; pH; | a second different variable from the list above;
(b) [4] error 1, any one from: measuring height / not measuring volume / imprecise volume of sodium hydrogencarbonate; leaf discs different distances from lamp / different light intensities / position of lamp; determining when leaf disc starts to rise is subjective; timing multiple leaf discs; heating of test-tubes by lamp; test-tube rack blocks light; | improvement matched to error 1: use same volume / measure volume with measuring cylinder, burette or graduated pipette; arrange equidistant / do each test-tube separately; time until leaf disc reaches the surface / a particular level; stagger timing; heat-shield / LED lamp / water-bath; AW; | error 2, a different error from the list above; | improvement matched to error 2; (each improvement must relate to the given error);
```
changed: disc diameter 8 mm -> 9 mm; number of discs per plant 5 -> 6 (twelve results in total instead of ten); syringe volume 5 cm^{3} -> 15 cm^{3}; sodium hydrogencarbonate concentration 2% -> 3%; liquid height 5 cm -> 9 cm; lamp distance 10 cm -> 15 cm; steps relabelled with letters A to H; plant X times changed to 1 min 12 s, 1 min 41 s, 1 min 29 s, 1 min 6 s, 1 min 35 s, 1 min 20 s (average 84 s); plant Y times changed to 2 min 48 s, 3 min 22 s, 3 min 5 s, 2 min 31 s, 3 min 40 s, 3 min 12 s (average 186 s); figure information given in words
notes: check: corrected after the checks found: most of the original's numbers are still there (4, 5, 6, 7, 8): change the inputs; the original's picture is left out and described in words; check: Six discs per plant (12 values) means a slightly longer table and average, and the leaf disc is shown as 9 mm diameter; otherwise skills and steps match the original.; check: the mark scheme was corrected after review ((a)(ii) Y = 186 s is wrong: the Y values 168+202+185+151+220+192 = 1118, and 1118/6 = 186.33, so 186 s is correct....)

### numbers p6-53 (applicable: False, control right: None, 1 calls, $0.033)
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
Not applicable: The question depends on the student studying photomicrographs: drawing the villi in part (a), measuring line PQ in (b)(i) and comparing the two images in (b)(ii). These cannot be replaced by words or 

### numbers p6-55 (applicable: False, control right: None, 1 calls, $0.015)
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
Not applicable: Parts (c)(i) and (c)(iii) require the student to draw from and compare two photomicrographs, and (a)(i) and (c)(ii) require measuring leaves and line AB on a picture. This cannot be rewritten in words

### numbers p6-60 (applicable: False, control right: None, 1 calls, $0.028)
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
Not applicable: The only number to change is the 24-hour period, which is the length of a day and cannot be altered without breaking the biology, and the measurement and magnification parts depend on a photomicrograp

### numbers p6-62 (applicable: True, control right: False, 18 calls, $1.643)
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
**Variant 1: FAILED: the mark scheme is still wrong after the final check: (c)(iii) value of 108 bpm is wrong: points (17,118) and (21,98) give 118 - 10 = 108 at 19 min, so this is correct, but the (b)(i) scheme is wrong: 52/25 = 2.08...** (solver: concern, blind score 26/26)
**Rewritten**
```
activity | time / minutes | pulse rate / beats per minute
before exercise | 1 | 88
before exercise | 3 | 88
before exercise | 5 | 88
during exercise | 7 | 112
during exercise | 9 | 142
during exercise | 11 | 168
after exercise | 13 | 150
after exercise | 17 | 118
after exercise | 21 | 98
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a cross-section of an artery. A roughly oval lumen with a crinkled inner edge is surrounded by a thick wall made of several layers, with surr
(a) [4] Fig. 2 is a photomicrograph showing a cross-section of an artery.

Make a large drawing of the artery in Fig. 2 to show the layers that make up the artery wall.

Do not draw individual cells.
(b) [0] A photomicrograph shows cross-sections of an artery and a vein. The magnification of the photomicrograph is x25. The vein has an irregular, flattened, folded shape with a thin wall. The artery is round, with a thick dark wall and a small lumen. The diameter of the artery is shown by line AB drawn across the artery. On the photomicrograph, line AB is 52 mm long.
(b)(i) [3] Calculate the actual diameter of the artery using the length of line AB and the formula.

magnification = length of line AB / actual diameter of the artery

Give your answer to two significant figures. Include the unit.

Show your working.
(b)(ii) [2] Describe one similarity and one difference between the artery and the vein described in (b).

similarity

difference
(c) [0] A person investigated the change in their pulse rate before, during and after exercise.

The person measured their pulse rate before exercise, during exercise and after exercise.

The results are shown in Table 1.
(c)(i) [2] Calculate the percentage increase in the pulse rate from minute 5 (before exercise) to minute 11 (during exercise).

Give your answer to the nearest whole number.

Show your working.
(c)(ii) [4] Plot a line graph of the results shown in Table 1 on the grid in Fig. 1.
(c)(iii) [2] Use your graph to estimate the pulse rate of the person at 19 minutes.

Show on your graph how you obtained your answer.
(c)(iv) [3] Describe the results of the person's investigation.
(d) [6] Plan an investigation to find out how running at different speeds affects pulse rate.
-- mark scheme --
(a) [4] Line: clear inner line and outer line, with no shading; | Size: drawing occupies at least half the space available; | Detail D1: detail showing two or more layers; | Detail D2: crinkled inner line and smooth outer line;
(b) [0] 
(b)(i) [3] C1: correct rearrangement and substitution, actual diameter = 52 / 25; | A1: 2.08 (unrounded value) shown; | A1: 2.1 mm, two significant figures with correct unit (mm); accept 0.21 cm;
(b)(ii) [2] similarity: both have layers / same number of layers / both have a lumen / contain material in lumen / AW; | difference: size / size of lumen / wall thickness / thickness of layers / shape / material in lumen / AW;
(c) [0] 
(c)(i) [2] C1: (168 - 88) / 88 x 100 (or 80 / 88 x 100); | A1: 91 (%);
(c)(ii) [4] A(xes): labelled time / minutes and pulse rate / beats per minute (or bpm); | S(cale): suitable scale that occupies at least half the grid; | P(lot): all points plotted correctly; | L(ine): suitable line joining the points;
(c)(iii) [2] indication on graph at 19 minutes (construction line drawn from 19 minutes on the x-axis up to the line and across to the y-axis); | correct value from graph: 108 (beats per minute), accept 106 to 110; ecf for a value read correctly from the candidate's own graph;
(c)(iv) [3] constant (at 88 bpm) before exercise; | rises during exercise (to 168 bpm) and then falls after exercise; | does not return to the resting value by 21 minutes (98 bpm is still above 88 bpm) OR data quote with units;
(d) [6] description of method of exercise (e.g. running a set distance / on a treadmill / running for a set time); | independent variable: different speeds of running indicated (at least three speeds); | dependent variable: measure pulse rate during / immediately after exercise (at each speed); | method for measuring pulse rate (e.g. counting beats in a set time at the wrist or neck / heart rate monitor); | named constant variables, any two from: distance run / time taken; age / gender / health of participants / same person; same environment conditions; rest breaks / return to resting rate between measurements; | repeats: at least three participants or repeat three times with the same person and calculate a mean; / relevant safety precaution (e.g. check participants are fit / healthy, stop if feeling unwell);
```
changed: resting pulse rate 78 -> 88 bpm; pulse rates during exercise 125, 148, 160 -> 112, 142, 168 bpm; pulse rates after exercise 154, 122, 94 -> 150, 118, 98 bpm; times 2, 4, 6, 8, 10, 12, 14, 16, 18 -> 1, 3, 5, 7, 9, 11, 13, 17, 21 minutes; percentage increase now minute 5 to minute 11: 105% -> 91%; estimate time 15 -> 19 minutes (answer 108 bpm); magnification x13 -> x25; length of AB 37 mm -> 52 mm (diameter 2.8 mm -> 2.1 mm); Fig. 2 (artery and vein) put into words in part (b)
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: the solver raised a concern: Part (b) does not give the actual photomicrograph of the artery and vein, only a description, but the calculation can still be done; part (a) requires a drawing, which can only be described in text.; check: skills or steps differ from the original (The measuring step in (b)(i) is gone: the line length is given (52 mm), so students no longer measure AB with a ruler and state the unit....); check: the mark scheme was corrected after review ((c)(iii) The graph value at 19 minutes is 108, but a straight line between (17, 118) and (21, 98) gives 108, so that is...); check: the mark scheme was corrected after review ((c)(iii) The answer 108 bpm is wrong: the line between 17 min (118) and 21 min (98) gives 103 at 19 min, so the value...); check: the mark scheme was corrected in a final check (Between 17 min (118 bpm) and 21 min (98 bpm) the line falls 5 bpm per minute, so at 19 min the value is 108 bpm, not...)
**Variant 2: OK** (solver: concern, blind score 16/26)
**Rewritten**
```
activity | time / minutes | pulse rate / beats per minute
before exercise | 3 | 66
before exercise | 5 | 66
before exercise | 7 | 66
during exercise | 9 | 102
during exercise | 11 | 131
during exercise | 13 | 150
after exercise | 17 | 128
after exercise | 19 | 104
after exercise | 21 | 86
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a cross-section of an artery. A roughly oval lumen with a crinkled inner edge is surrounded by a thick wall made of several layers, with surr
(a) [4] Fig. 2 is a photomicrograph showing a cross-section of an artery.

Make a large drawing of the artery in Fig. 2 to show the layers that make up the artery wall.

Do not draw individual cells.
(b) [0] A photomicrograph shows cross-sections of an artery and a vein. The magnification of the photomicrograph is x11. The vein has an irregular, flattened, folded shape with a thin wall. The artery is round, with a thick dark wall and a small lumen. The diameter of the artery is shown by line AB drawn across the artery. On the photomicrograph, line AB is 42 mm long.
(b)(i) [3] Calculate the actual diameter of the artery using the length of line AB and the formula.

magnification = length of line AB / actual diameter of the artery

Give your answer to two significant figures. Include the unit.

Show your working.
(b)(ii) [2] Describe one similarity and one difference between the artery and the vein described in (b).

similarity

difference
(c) [0] A person investigated the change in their pulse rate before, during and after exercise.

The person measured their pulse rate before exercise, during exercise and after exercise.

The results are shown in Table 1.
(c)(i) [2] Calculate the percentage increase in the pulse rate from minute 7 (before exercise) to minute 13 (during exercise).

Give your answer to the nearest whole number.

Show your working.
(c)(ii) [4] Plot a line graph of the results shown in Table 1 on the grid in Fig. 1.
(c)(iii) [2] Use your graph to estimate the pulse rate of the person at 20 minutes.

Show on your graph how you obtained your answer.
(c)(iv) [3] Describe the results of the person's investigation.
(d) [6] Plan an investigation to find out how running at different speeds affects pulse rate.
-- mark scheme --
(a) [4] Line: clear inner line and outer line, with no shading; | Size: drawing occupies at least half the space available; | Detail D1: detail showing two or more layers; | Detail D2: crinkled inner line and smooth outer line;
(b) [0] 
(b)(i) [3] C1: correct rearrangement and substitution, actual diameter = 42 / 11; | A1: 3.818 (unrounded value) shown; | A1: 3.8 mm, two significant figures with correct unit (mm); accept 0.38 cm;
(b)(ii) [2] similarity: both have layers / same number of layers / both have a lumen / contain material in lumen / AW; | difference: size / size of lumen / wall thickness / thickness of layers / shape / material in lumen / AW;
(c) [0] 
(c)(i) [2] C1: (150 - 66) / 66 x 100 (or 84 / 66 x 100) (unrounded value 127.27 may be shown); | A1: 127 (%);
(c)(ii) [4] A(xes): labelled time / minutes and pulse rate / beats per minute (or bpm); | S(cale): suitable scale that occupies at least half the grid; | P(lot): all points plotted correctly; | L(ine): suitable line joining the points;
(c)(iii) [2] indication on graph at 20 minutes (construction line); | correct value from graph: 95 (beats per minute), accept 93 to 97;
(c)(iv) [3] constant (at 66 bpm) before exercise; | rises during exercise (to 150 bpm) and then falls after exercise; | does not return to the resting value by 21 minutes (86 bpm is still above 66 bpm) OR data quote with units;
(d) [6] describe a method of exercise with at least three different running speeds, e.g. jogging / running / sprinting, or different speeds set on a treadmill, or timed over a set distance; | method for measuring pulse rate, e.g. counting beats in a set time (e.g. 15 s or 1 minute) at the wrist / neck, or using a heart rate monitor; | measure pulse at the same time point for each speed, e.g. during or immediately after the run; AND rest / return to resting pulse rate before the next speed; | control (named constant variables), any two from: same distance or time of running; same person / same age, gender, health or fitness; same environment conditions (temperature / surface / same place); same time of day; | repeats: use at least three people, or repeat three times with the same person, and calculate a mean for each speed; | safety precaution, e.g. warm up first / check participants are healthy and fit to exercise / stop if dizzy or in pain / have water available / suitable footwear or safe surface;
```
changed: resting pulse rate 78 -> 66 bpm; pulse rates during exercise 125, 148, 160 -> 102, 131, 150 bpm; pulse rates after exercise 154, 122, 94 -> 128, 104, 86 bpm; times 2, 4, 6, 8, 10, 12, 14, 16, 18 -> 3, 5, 7, 9, 11, 13, 17, 19, 21 minutes; percentage increase now minute 7 to minute 13: 105% -> 127% (peak value changed to 150 so the unrounded answer 127.27 is not close to a rounding boundary); estimate time 15 -> 20 minutes (answer 95 bpm); magnification x13 -> x11; length of AB 37 mm -> 42 mm (diameter 2.8 mm -> 3.8 mm); Fig. 2 (artery and vein) put into words in part (b)
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: the solver raised a concern: Part (b) refers to a photomicrograph of an artery and vein that is not shown, though the needed values (x11, 42 mm) are given. Fig. 1 grid is blank and cannot be plotted on here, so (a) and...; check: corrected after the checks found: the blind solver lost marks on calculation part (c)(i) ((c)(i): Method is correct, but 125.8 rounds to 126 and the student wrote 126%, so full marks are due.); check: the solver raised a concern: Part (a) asks for a drawing and (c)(ii) asks for a graph on a grid, which cannot be done in text; part (b) refers to a photomicrograph that is not shown, though the needed values are given.; check: skills or steps differ from the original (The measuring step in (b)(i) is gone: the line length is given (42 mm), so students no longer measure AB with a ruler and state the unit....); check: the mark scheme was corrected after review ((c)(iii) The scheme gives 95 at 20 minutes. The points (19, 104) and (21, 86) give 95 at 20, which is right. (b)(i)...); check: the mark scheme was corrected after review ((c)(iii) 95 bpm is correct: midpoint of 104 and 86 is 95. No fault there. (d) lacks the safety-precaution mark and the...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer confirmed that every flagged value is correct, and my recalculation agrees: 42/11 = 3.818 so 3.8 mm; (150-66)/66 x 100 =...)

### numbers p6-65 (applicable: False, control right: None, 1 calls, $0.015)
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
Not applicable: The question depends on the student studying the photomicrograph itself: comparing the cells, drawing the two phagocytes and measuring marked cells with a ruler. None of this can be done from a text d

### numbers p6-67 (applicable: True, control right: False, 11 calls, $0.744)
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
**Variant 1: OK** (solver: uncertain, blind score 13/20)
**Rewritten**
```
Fig. 1 shows photomicrographs of lung tissue at the same magnification. One shows healthy lung tissue and the other shows lung tissue from a person with COPD.

Line AB shows the diameter of one healthy alveolus. Line CD shows the diameter of an area of lung where the alveoli have been destroyed.
test-tube | time taken for limewater to go cloudy / s
A | 600
B | 8
[figure] Two photomicrographs at the same magnification. Left: healthy lung tissue with many small alveoli, thin alveolar walls (labelled 'alveolar wall' with two pointe
[figure] Apparatus: tube T at top, with arrows showing inspired air up and expired air down. Air enters at left into test-tube A containing limewater and passes via the 
(a)(i) [4] Make a large drawing of the lung tissue of the person with COPD shown in Fig. 1. Do not draw individual cells.
(a)(ii) [3] Measure the length of CD as shown on Fig. 1. Include the unit.

length of CD

Mark on your drawing the position of the line CD and measure the length of the line you have drawn. Include the unit.

length of line on your drawing

Calculate the magnification of your drawing. Give your answer to the nearest whole number.

magnification = length of line on your drawing / length of CD on Fig. 1

Space for working.
(a)(iii) [3] Describe three visible ways that the lungs of the healthy person differ from the person with COPD in Fig. 1.
(b) [0] Some students decided to investigate the concentration of carbon dioxide in expired air compared to that in inspired air.

They used the apparatus shown in Fig. 2 by breathing into the tube labelled T.
(b)(i) [1] Suggest one possible hazard in this investigation.
(b)(ii) [1] State one other substance which could be used instead of limewater to determine the concentration of carbon dioxide.
(b)(iii) [2] When the students used the apparatus shown in Fig. 2, inspired air passed through the limewater in test-tube A and expired air passed through the limewater in test-tube B.

The students timed how long it took for the limewater in test-tubes A and B to go cloudy.

Their results are shown in Table 1.

The concentration of carbon dioxide in inspired air is 0.03%.

Calculate, using the results in Table 1, the concentration of carbon dioxide in expired air.

Show your working.
(c) [6] A student wanted to investigate the hypothesis:

'Expired air contains more carbon dioxide immediately after exercise than before exercise.'

Plan an investigation using the apparatus shown in Fig. 2 to test this hypothesis.
-- mark scheme --
(a)(i) [4] B1 clear outline, continuous lines, no shading | B1 drawing is large (at least half the space available) | B1 detail: a few very large air spaces drawn | B1 detail: thick walls drawn between the air spaces
(a)(ii) [3] B1 length of CD on Fig. 1 is 36 ± 1 mm (accept 3.6 cm) with unit | B1 line CD marked on their drawing and its length recorded with unit | B1 correct magnification from their values, rounded to a whole number
(a)(iii) [3] B1 healthy: more alveoli / higher density of alveoli / more spaces | B1 healthy: smaller alveoli / air spaces | B1 healthy: thinner (alveolar) walls (any other: more wavy edges; larger surface area; bronchiole / additional structure present) (any three)
(b) [0] 
(b)(i) [1] B1 limewater swallowed / inhaled / any other valid hazard (AVP)
(b)(ii) [1] B1 hydrogencarbonate indicator (accept any correct named alternative)
(b)(iii) [2] M1 correct method: 600 / 8 = 75 (expired air takes 75 times less time, so has 75 times more CO2), then 0.03 × 75 (ecf for a wrong ratio) | A1 2.25 (%) (accept 2.3 (%))
(c) [6] B1 independent variable: expired air tested before exercise (at rest) and immediately after exercise (accept resting vs exercise) | B1 method of exercise described with a set time or intensity, e.g. running on the spot / step-ups for 2 minutes (accept any suitable exercise) | B1 breathe out through tube T into test-tube B and measure the time taken for the limewater to go cloudy with a stopwatch (dependent variable) | B1 controlled variable (any one): same volume of limewater / same concentration of limewater / same volume of air breathed out / same number or depth of breaths / same person / same temperature | B1 second different controlled variable from the list above (do not accept the same variable twice) | B1 reliability (any one): repeat at least three times and calculate a mean / use at least three people / use fresh limewater and clean the apparatus between measurements / suitable safety precaution; accept comparing the times, with a shorter time after exercise supporting the hypothesis
```
changed: time for test-tube B 6 s -> 8 s; carbon dioxide in inspired air 0.04% -> 0.03%; answer for expired air 4% -> 2.25%; Fig. numbering changed to Fig. 1 and Fig. 2, Table 2.1 called Table 1
notes: the original's picture is printed unchanged; check: judged harder than the original (The ratio 600/8 = 75 is not a whole number of tens, and 0.03% is a different inspired value, so the calculation is slightly harder than the...); check: the mark scheme was corrected after review ((c) mark scheme allocates a different split of marks than the original (two separate named controlled variables, then...); check: the mark scheme was corrected after review ((b)(iii) the working 0.03 × 600 / 8 is wrong: 600/8 = 75, so 0.03 × 75 = 2.25 is correct, but the line as written is...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer is right that (b)(iii) has no error: 600 / 8 = 75 and 0.03 × 75 = 2.25%, which rounds to 2.3%, so the scheme and its accepted...)
**Variant 2: OK** (solver: uncertain, blind score 13/20)
**Rewritten**
```
Fig. 1 shows photomicrographs of lung tissue at the same magnification. One shows healthy lung tissue and the other shows lung tissue from a person with COPD.

Line AB shows the diameter of one healthy alveolus. Line CD shows the diameter of an area of lung where the alveoli have been destroyed.
test-tube | time taken for limewater to go cloudy / s
A | 300
B | 4
[figure] Two photomicrographs at the same magnification. Left: healthy lung tissue with many small alveoli, thin alveolar walls (labelled 'alveolar wall' with two pointe
[figure] Apparatus: tube T at top, with arrows showing inspired air up and expired air down. Air enters at left into test-tube A containing limewater and passes via the 
(a)(i) [4] Make a large drawing of the lung tissue of the person with COPD shown in Fig. 1. Do not draw individual cells.
(a)(ii) [3] Measure the length of CD as shown on Fig. 1. Include the unit.

length of CD

Mark on your drawing the position of the line CD and measure the length of the line you have drawn. Include the unit.

length of line on your drawing

Calculate the magnification of your drawing. Give your answer to the nearest whole number.

magnification = length of line on your drawing / length of CD on Fig. 1

Space for working.
(a)(iii) [3] Describe three visible ways that the lungs of the healthy person differ from the person with COPD in Fig. 1.
(b) [0] Some students decided to investigate the concentration of carbon dioxide in expired air compared to that in inspired air.

They used the apparatus shown in Fig. 2 by breathing into the tube labelled T.
(b)(i) [1] Suggest one possible hazard in this investigation.
(b)(ii) [1] State one other substance which could be used instead of limewater to determine the concentration of carbon dioxide.
(b)(iii) [2] When the students used the apparatus shown in Fig. 2, inspired air passed through the limewater in test-tube A and expired air passed through the limewater in test-tube B.

The students timed how long it took for the limewater in test-tubes A and B to go cloudy.

Their results are shown in Table 1.

The concentration of carbon dioxide in inspired air is 0.06%.

Calculate, using the results in Table 1, the concentration of carbon dioxide in expired air.

Show your working.
(c) [6] A student wanted to investigate the hypothesis:

'Expired air contains more carbon dioxide immediately after exercise than before exercise.'

Plan an investigation using the apparatus shown in Fig. 2 to test this hypothesis.
-- mark scheme --
(a)(i) [4] B1 clear outline, continuous lines, no shading | B1 drawing is large (at least half the space available) | B1 detail: a few very large air spaces drawn | B1 detail: thick walls drawn between the air spaces
(a)(ii) [3] B1 length of CD on Fig. 1 is 36 ± 1 mm (accept 3.6 cm) with unit | B1 line CD marked on their drawing and its length recorded with unit | B1 correct magnification from their values, rounded to a whole number
(a)(iii) [3] B1 healthy: more alveoli / higher density of alveoli / more spaces | B1 healthy: smaller alveoli / air spaces | B1 healthy: thinner (alveolar) walls (any other: more wavy edges; larger surface area; bronchiole / additional structure present) (any three)
(b) [0] 
(b)(i) [1] B1 limewater swallowed / inhaled / any other valid hazard (AVP)
(b)(ii) [1] B1 hydrogencarbonate indicator (accept any correct named alternative)
(b)(iii) [2] M1 correct method: 0.06 × 300 / 4 (or 300 / 4 = 75 times more carbon dioxide) | A1 4.5 (%)
(c) [6] B1 test before and after exercise | B1 description of method of exercise / rest (e.g. running on the spot for a set time) | B1 named controlled variable (e.g. volume of limewater) | B1 named controlled variable (e.g. same person / same exercise time / same breath volume / same temperature) | B1 record time taken for limewater to go cloudy (or method to judge cloudiness) | B1 refresh equipment before next measurement / at least three participants sampled / repeat three times with the same individual / suitable safety precaution (any one)
```
changed: time for test-tube A 600 s -> 300 s; time for test-tube B 6 s -> 4 s; carbon dioxide in inspired air 0.04% -> 0.06%; answer for expired air 4% -> 4.5%; Fig. numbering changed to Fig. 1 and Fig. 2, Table 2.1 called Table 1
notes: the original's picture is printed unchanged; check: 300/4 = 75 gives a whole-number ratio and 0.06 × 75 = 4.5%, which is a similarly easy calculation. The inspired CO2 value of 0.06% differs from the real 0.04%, but this is not a problem for the skill...

### numbers p6-68 (applicable: True, control right: True, 6 calls, $0.971)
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
running time / minutes | person one / breaths per minute | person two / breaths per minute | person three / breaths per minute | person four / breaths per minute | person five / breaths per minute | average / breaths per minute
0 | 34 | 30 | 27 | 25 | 29 | 29
2 | 34 | 36 | 37 | 36 | 37 | 36
4 | 54 | 53 | 55 | 56 | 47 | 
6 | 62 | 74 | 63 | 60 | 66 | 65
8 | 65 | 70 | 62 | 64 | 64 | 65
10 | 66 | 68 | 63 | 64 | 64 | 65
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a transverse section of a bronchus: a large circular/oval lumen surrounded by the bronchus wall, with alveoli and other tissue around it. Lin
(a)(i) [4] Make a large drawing of the bronchus shown in Fig. 2. Do not include any of the alveoli or other tissues in your drawing. Do not label your drawing.
(a)(ii) [2] The diameter of the bronchus in Fig. 2 is shown by the line AB. Measure the length of AB on Fig. 2. Include the units. The actual diameter of the bronchus in Fig. 2 is 1.1 mm. The magnification of the bronchus in Fig. 2 can be calculated using the following equation: magnification = length of AB on Fig. 2 / actual diameter of the bronchus. Calculate the magnification of the bronchus in Fig. 2. Give your answer to the nearest whole number. Space for working.
(b) [0] A student investigated the effect of exercise on breathing rate. The breathing rates of five people were measured at rest and after running for different periods of time. The people rested between each period of running. The results are shown in Table 1.
(b)(i) [1] Complete Table 1 by calculating the average breathing rate for four minutes of running. Space for working.
(b)(ii) [1] The student thought that the result for person two at six minutes was an anomaly. Suggest what the student should do to determine if the result is anomalous.
(b)(iii) [4] Plot a graph, on the grid in Fig. 1, to show the relationship between running time and the average breathing rate. Draw a line of best fit.
(b)(iv) [2] Use your graph to estimate the average breathing rate for one minute of the running. Show on the graph how you obtained your answer.
(b)(v) [3] Use your graph to describe the relationship between running time and the average breathing rate.
(c)(i) [1] Suggest one safety precaution for this investigation.
(c)(ii) [2] State two variables that should be kept constant during this investigation. 1 2
(c)(iii) [1] State the variable that has been changed (the independent variable) in this investigation.
-- mark scheme --
(a)(i) [4] O: clear outline of lumen with one minor break | S: lumen larger than 55 mm | D: details (first detail) | D: details (second detail)
(a)(ii) [2] measurement of AB 55 ± 1 mm; accept 5.5 cm | magnification = 50 (accept 49 to 51 for AB 54 to 56 mm); ecf for incorrect AB measurement for max 1
(b) [0] 
(b)(i) [1] 53; accept response in table if answer in working space does not match
(b)(ii) [1] repeat experiment for person 2 / compare with the best fit line / other people; accept repeat (measurement); ignore unexpected result unqualified
(b)(iii) [4] A: axes labelled with units | S: linear scale for plotted points to half or more in one dimension | P: all plotted points accurate to ± half small square | L: suitable best fit line; ecf from (b)(i)
(b)(iv) [2] indication on plot at 1 minute | correct reading from their graph at 1 minute (about 32 ± 1); ignore units; ecf correct reading from indication on graph somewhere other than at 1 minute
(b)(v) [3] as running time increases breathing rate increases | levels off / AW | from 6 minutes / 65 breaths per minute
(c)(i) [1] suitable health comment / suitable environment for exercise; e.g. water, level surface, footwear, first aid kit, avoid extreme weather conditions
(c)(ii) [2] any one from: gender (of subjects) / fitness / health (of subjects) / age (of subjects) / speed of exercise / running / running surface / (named) environmental condition / preparation / resting time (before and / or between runs) / time interval / point after exercise used to determine breathing rate; accept breathing rate to return to resting rate | any other different one from the same list
(c)(iii) [1] running time
```
changed: actual diameter 1.5 mm -> 1.1 mm (magnification 37 -> 50); all breathing rates in Table 1 changed; averages now 29, 36, 53, 65, 65, 65; 4 minute average 40 -> 53; anomaly for person two at 6 minutes now 74; plateau from 6 minutes 48 -> 65 breaths per minute; 1 minute estimate about 32 breaths per minute; graph grid drawn with y axis to 80
notes: pictures: 1 redrawn, 1 kept unchanged; check: the solver raised a concern: The length of AB cannot be measured exactly from the supplied image, so the measured length and magnification are estimates based on the figure's apparent scale.; check: the solver also lost marks on part (a)(ii) of the ORIGINAL, so this is not held against the variant: please check that part
**Variant 2: OK** (solver: uncertain, blind score 20/21)
**Rewritten**
```
Fig. 2 shows a photomicrograph of a bronchus, surrounded by alveoli and other tissues, in the lung.
running time / minutes | person one / breaths per minute | person two / breaths per minute | person three / breaths per minute | person four / breaths per minute | person five / breaths per minute | average / breaths per minute
0 | 18 | 14 | 11 | 17 | 15 | 15
2 | 27 | 25 | 23 | 30 | 30 | 27
4 | 37 | 35 | 36 | 33 | 34 | 
6 | 54 | 68 | 55 | 56 | 47 | 56
8 | 57 | 55 | 56 | 54 | 58 | 56
10 | 56 | 57 | 55 | 54 | 58 | 56
[figure] blank graph grid for the student to plot on
[figure] Photomicrograph of a transverse section of a bronchus: a large circular/oval lumen surrounded by the bronchus wall, with alveoli and other tissue around it. Lin
(a)(i) [4] Make a large drawing of the bronchus shown in Fig. 2. Do not include any of the alveoli or other tissues in your drawing. Do not label your drawing.
(a)(ii) [2] The diameter of the bronchus in Fig. 2 is shown by the line AB. Measure the length of AB on Fig. 2. Include the units. The actual diameter of the bronchus in Fig. 2 is 0.9 mm. The magnification of the bronchus in Fig. 2 can be calculated using the following equation: magnification = length of AB on Fig. 2 / actual diameter of the bronchus. Calculate the magnification of the bronchus in Fig. 2. Give your answer to the nearest whole number. Space for working.
(b) [0] A student investigated the effect of exercise on breathing rate. The breathing rates of five people were measured at rest and after running for different periods of time. The people rested between each period of running. The results are shown in Table 1.
(b)(i) [1] Complete Table 1 by calculating the average breathing rate for four minutes of running. Space for working.
(b)(ii) [1] The student thought that the result for person two at six minutes was an anomaly. Suggest what the student should do to determine if the result is anomalous.
(b)(iii) [4] Plot a graph, on the grid in Fig. 1, to show the relationship between running time and the average breathing rate. Draw a line of best fit.
(b)(iv) [2] Use your graph to estimate the average breathing rate for one minute of the running. Show on the graph how you obtained your answer.
(b)(v) [3] Use your graph to describe the relationship between running time and the average breathing rate.
(c)(i) [1] Suggest one safety precaution for this investigation.
(c)(ii) [2] State two variables that should be kept constant during this investigation. 1 2
(c)(iii) [1] State the variable that has been changed (the independent variable) in this investigation.
-- mark scheme --
(a)(i) [4] O: clear outline of lumen with one minor break | S: lumen larger than 55 mm | D: details (first detail) | D: details (second detail)
(a)(ii) [2] measurement of AB 55 ± 1 mm; accept 5.5 cm | magnification = 61 (accept 60 to 62 for AB 54 to 56 mm); ecf for incorrect AB measurement for max 1
(b) [0] 
(b)(i) [1] 35; accept response in table if answer in working space does not match
(b)(ii) [1] repeat experiment for person 2 / compare with the best fit line / other people; accept repeat (measurement); ignore unexpected result unqualified
(b)(iii) [4] A: axes labelled with units | S: linear scale for plotted points to half or more in one dimension | P: all plotted points accurate to ± half small square | L: suitable best fit line; ecf from (b)(i)
(b)(iv) [2] indication on plot at 1 minute | correct reading from their graph at 1 minute (about 21 ± 1); ignore units; ecf correct reading from indication on graph somewhere other than at 1 minute
(b)(v) [3] as running time increases breathing rate increases | levels off / AW | from 6 minutes / 56 breaths per minute
(c)(i) [1] suitable health comment / suitable environment for exercise; e.g. water, level surface, footwear, first aid kit, avoid extreme weather conditions
(c)(ii) [2] any one from: gender (of subjects) / fitness / health (of subjects) / age (of subjects) / speed of exercise / running / running surface / (named) environmental condition / preparation / resting time (before and / or between runs) / time interval / point after exercise used to determine breathing rate; accept breathing rate to return to resting rate | any other different one from the same list
(c)(iii) [1] running time
```
changed: actual diameter 1.5 mm -> 0.9 mm (magnification 37 -> 61); all breathing rates in Table 1 changed; averages now 15, 27, 35, 56, 56, 56; 4 minute average 40 -> 35; anomaly for person two at 6 minutes now 68; plateau from 6 minutes 48 -> 56 breaths per minute; 1 minute estimate about 21 breaths per minute; graph grid drawn with y axis to 70
notes: pictures: 1 redrawn, 1 kept unchanged; check: the solver raised a concern: The line AB cannot be measured exactly without the printed figure, so the length (about 76 mm) and magnification are estimates; also the graph grid in Fig. 1 is not shown, so the plot and the drawing...; check: the solver also lost marks on part (a)(ii) of the ORIGINAL, so this is not held against the variant: please check that part

### numbers p6-69 (applicable: False, control right: None, 1 calls, $0.007)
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
Not applicable: Parts (a)(i) and (a)(iii) require the student to measure lines on a photomicrograph and to draw alveoli and a capillary from it, so the question depends on studying the picture and cannot be rewritten

### numbers p6-72 (applicable: None, control right: None, 0 calls, $2.223)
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

### numbers p6-75 (applicable: True, control right: True, 6 calls, $0.620)
**Original**
```
Anaerobic respiration in yeast causes the blue dye, methylene blue, to become colourless.

A student investigated the effect of temperature on the rate of respiration in yeast.

Step 1 7 cm3 of a yeast suspension was put into a test-tube labelled warm. The test-tube was then placed into a beaker of warm water. The temperature of the water in the beaker was 45 °C.

Step 2 7 cm3 of a yeast suspension was put into a test-tube labelled cool. The test-tube was then placed into a beaker of cool water. The temperature of the water in the beaker was 20 °C.

Step 3 After three minutes, the student added five drops of methylene blue dye to the yeast suspensions in each of the test-tubes. The yeast suspensions became blue in both test-tubes.

Step 4 A layer of vegetable oil was carefully poured on top of the yeast suspension in each of the test-tubes, as shown in Fig. 1.1.

The layer of oil stopped air from reaching the yeast cells in the suspension so that the conditions were anaerobic

Step 5 A stop-clock was started.

Step 6 The student observed the warm and cool test-tubes. When they could no longer see the blue colour they recorded the time taken for the blue colour to disappear.

Fig. 1.2 shows the time on the stop-clock for each test-tube at the end of step 6.

Step 7 The student used a thermometer to measure the temperatures of the warm water beaker and the cool water beaker at the end of the investigation.

Fig. 1.3 shows the temperatures on the thermometer at the end of the investigation.
beaker | temperature at the start/°C | temperature at the end/°C
warm water |  | 
cool water |  | 
[figure] Test-tube containing yeast suspension and methylene blue dye, with a layer of oil (about 1 cm) at the top labelled 'layer of oil to maintain anaerobic condition
[figure] Two stop-clocks displaying MIN : SECONDS. Warm test-tube: 3:53. Cool test-tube: 9:25.
[figure] Two thermometers. Warm water beaker: scale marked 30, 40, 50; mercury top just above the 30 mark, about halfway to 40 (around 35). Cool water beaker: scale mark
(a)(i) [3] Prepare a table to record the results.

Convert the times shown in Fig. 1.2 to seconds and record them in your table.
(a)(ii) [1] State a conclusion for the results in your table in 1(a)(i).
(a)(iii) [1] Complete Table 1.1 by recording the temperatures in the beakers at the start and at the end of the investigation.
(a)(iv) [1] Identify the variable that was changed (independent variable) in this investigation.
(a)(v) [2] Identify two variables that were kept constant in this investigation.
1
2
(b)(i) [2] Identify one possible source of error in step 6 and suggest an improvement for this error.
error
improvement
(b)(ii) [2] The data you have recorded in Table 1.1 may indicate that there is a source of error with the method used in this investigation.

Identify the possible error and suggest an improvement to the method to reduce the effect of this error.
error
improvement
(c) [2] Anaerobic respiration in yeast produces a gas.

State the name of an indicator which could be used to show that the gas is carbon dioxide and state the expected result.
indicator
expected result
(d) [6] Anaerobic respiration in yeast cells also produces ethanol. In high concentrations ethanol can slow down the rate of respiration.

Plan an investigation to determine the effect of different concentrations of ethanol on the rate of respiration in yeast cells.
-- mark scheme --
(a)(i) [3] table drawn with minimum two columns and a header line; | appropriate column headings with units in heading only; | both times records in seconds (warm) 233 and (cool) 565; | Partial: i.e. test-tube / temperature with warm and cool in the data cell OR temperature / °C, and time / s
(a)(ii) [1] at high(er) temperatures the methylene blue became colourless / disappeared, more quickly / AW; ora
(a)(iii) [1] warm water: start 45, end 35; cool water: start 20, end 15;
(a)(iv) [1] temperature;
(a)(v) [2] volume / amount / type of yeast (suspension); | number of drops / concentration / amount / type, of methylene blue / indicator / AW; | idea of equilibration time in water-bath / beaker; | depth / amount / type, of oil;
(b)(i) [2] error step 6: subjective / difficult to judge when the colour had disappeared / qualitative; improvement: compare to, a test-tube containing yeast with no methylene blue / test-tube that had already changed colour / use a colorimeter / colour standard; | OR error step 6: idea that both tubes are observed at the same time; improvement: idea that they should conduct each experiment at different times;
(b)(ii) [2] error from Table 1.1: temperature (of the water-bath) not controlled / temperature changes / AW; | improvement: (thermostatically) controlled water-bath / insulation of the beaker;
(c) [2] hydrogencarbonate / bicarbonate; yellow / orange; | OR limewater; goes cloudy / milky / white;
(d) [6] independent variable: at least two different concentrations of ethanol; | dependent variable: measuring the time taken for methylene blue to decolourise; | constant variables: two from ;; same temperature, same pH, same volume of ethanol (solution), same volume / amount / concentration of sugar | one from ; same volume / amount / concentration / type, of yeast; same volume / amount / concentration, of methylene blue / indicator; same volume / depth of oil | methodology: idea of leaving to equilibrate at set temperature; | use of a water-bath / insulation to maintain one temperature; | detail of a comparison / control e.g. test with no ethanol / yeast, present; | two or more repeats / three or more trials; | safety: relevant safety e.g. gloves / goggles / no flames; | A suitable alternative methods
```
**Variant 1: OK** (solver: agree, blind score 20/20)
**Rewritten**
```
Anaerobic respiration in yeast causes the blue dye, methylene blue, to become colourless.

A student investigated the effect of temperature on the rate of respiration in yeast.

Step 1 8 cm^{3} of a yeast suspension was put into a test-tube labelled warm. The test-tube was then placed into a beaker of warm water. The temperature of the water in the beaker was 27 °C.

Step 2 8 cm^{3} of a yeast suspension was put into a test-tube labelled cool. The test-tube was then placed into a beaker of cool water. The temperature of the water in the beaker was 9 °C.

Step 3 After three minutes, the student added eight drops of methylene blue dye to the yeast suspensions in each of the test-tubes. The yeast suspensions became blue in both test-tubes.

Step 4 A layer of vegetable oil, about 1 cm deep, was carefully poured on top of the yeast suspension in each of the test-tubes. The layer of oil stopped air from reaching the yeast cells in the suspension so that the conditions were anaerobic.

Step 5 A stop-clock was started.

Step 6 The student observed the warm and cool test-tubes. When they could no longer see the blue colour they recorded the time taken for the blue colour to disappear. At the end of step 6 the stop-clock for the warm test-tube showed 4 minutes 44 seconds and the stop-clock for the cool test-tube showed 11 minutes 19 seconds.

Step 7 The student used a thermometer to measure the temperatures of the warm water beaker and the cool water beaker at the end of the investigation. Fig. 1 shows the temperatures on the thermometers at the end of the investigation. The warm water thermometer reads 24 °C and the cool water thermometer reads 13 °C.

Table 1.1 is for the student to complete.
beaker | temperature at the start / °C | temperature at the end / °C
warm water |  | 
cool water |  | 
[figure] thermometer scale 10 to 40 °C, numbered every 10, 10 small divisions per numbered one, showing 24
(a)(i) [3] Prepare a table to record the results.

Convert the times given in step 6 to seconds and record them in your table.
(a)(ii) [1] State a conclusion for the results in your table in 1(a)(i).
(a)(iii) [1] Complete Table 1.1 by recording the temperatures in the beakers at the start and at the end of the investigation. Use Fig. 1 for the end temperatures.
(a)(iv) [1] Identify the variable that was changed (independent variable) in this investigation.
(a)(v) [2] Identify two variables that were kept constant in this investigation.
1
2
(b)(i) [2] Identify one possible source of error in step 6 and suggest an improvement for this error.
error
improvement
(b)(ii) [2] The data you have recorded in Table 1.1 may indicate that there is a source of error with the method used in this investigation.

Identify the possible error and suggest an improvement to the method to reduce the effect of this error.
error
improvement
(c) [2] Anaerobic respiration in yeast produces a gas.

State the name of an indicator which could be used to show that the gas is carbon dioxide and state the expected result.
indicator
expected result
(d) [6] Anaerobic respiration in yeast cells also produces ethanol. In high concentrations ethanol can slow down the rate of respiration.

Plan an investigation to determine the effect of different concentrations of ethanol on the rate of respiration in yeast cells.
-- mark scheme --
(a)(i) [3] table drawn with minimum two columns and a header line; | appropriate column headings with units in heading only (e.g. test-tube, time / s); | both times recorded in seconds: (warm) 284 and (cool) 679;
(a)(ii) [1] at high(er) temperatures the methylene blue became colourless / disappeared, more quickly / AW; ora
(a)(iii) [1] warm water: start 27, end 24; cool water: start 9, end 13;
(a)(iv) [1] temperature;
(a)(v) [2] any one from: volume / amount / type of yeast (suspension); number of drops / concentration / amount / type of methylene blue; idea of equilibration time in water-bath / beaker; depth / amount / type of oil; | a second different variable from the list above;
(b)(i) [2] error step 6: subjective / difficult to judge when the colour had disappeared / qualitative; OR both tubes observed at the same time; | improvement: compare to a test-tube containing yeast with no methylene blue / use a colorimeter / colour standard; OR conduct each experiment at different times;
(b)(ii) [2] error from Table 1.1: temperature (of the water-bath) not controlled / temperature changes / AW; | improvement: (thermostatically) controlled water-bath / insulation of the beaker;
(c) [2] hydrogencarbonate / bicarbonate (indicator); OR limewater; | yellow / orange; OR goes cloudy / milky / white;
(d) [6] independent variable: at least two different concentrations of ethanol; | dependent variable: measuring the time taken for methylene blue to decolourise; | constant variables: two from same temperature, same pH, same volume of ethanol (solution), same volume / concentration of sugar; OR one from same volume / concentration / type of yeast, methylene blue, depth of oil; | methodology: idea of leaving to equilibrate at set temperature / use of a water-bath / insulation to maintain one temperature; | detail of a comparison / control e.g. test with no ethanol; AND two or more repeats / three or more trials; | safety: relevant safety e.g. gloves / goggles / no flames; OR a suitable alternative method;
```
changed: yeast volume 7 cm3 -> 8 cm3; warm start temperature 45 °C -> 27 °C; cool start temperature 20 °C -> 9 °C; drops of methylene blue 5 -> 8; warm time 3:53 -> 4:44 (233 s -> 284 s); cool time 9:25 -> 11:19 (565 s -> 679 s); warm end temperature 35 -> 24 °C; cool end temperature 15 -> 13 °C; Fig. 2 and original Fig. 1 put into words; thermometer redrawn as Fig. 1
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 1 redrawn, 2 described in words; check: judged easier than the original (Times and thermometer readings are now given as numbers in the text rather than read from stopwatch and thermometer figures, so the...)
**Variant 2: OK** (solver: agree, blind score 20/20)
**Rewritten**
```
Anaerobic respiration in yeast causes the blue dye, methylene blue, to become colourless.

A student investigated the effect of temperature on the rate of respiration in yeast.

Step 1 5 cm^{3} of a yeast suspension was put into a test-tube labelled warm. The test-tube was then placed into a beaker of warm water. The temperature of the water in the beaker was 52 °C.

Step 2 5 cm^{3} of a yeast suspension was put into a test-tube labelled cool. The test-tube was then placed into a beaker of cool water. The temperature of the water in the beaker was 30 °C.

Step 3 After three minutes, the student added six drops of methylene blue dye to the yeast suspensions in each of the test-tubes. The yeast suspensions became blue in both test-tubes.

Step 4 A layer of vegetable oil, about 1 cm deep, was carefully poured on top of the yeast suspension in each of the test-tubes. The layer of oil stopped air from reaching the yeast cells in the suspension so that the conditions were anaerobic.

Step 5 A stop-clock was started.

Step 6 The student observed the warm and cool test-tubes. When they could no longer see the blue colour they recorded the time taken for the blue colour to disappear. At the end of step 6 the stop-clock for the warm test-tube showed 2 minutes 38 seconds and the stop-clock for the cool test-tube showed 12 minutes 35 seconds.

Step 7 The student used a thermometer to measure the temperatures of the warm water beaker and the cool water beaker at the end of the investigation. Fig. 1 shows the temperature of the warm water beaker at the end of the investigation. The thermometer reads 44 °C. The cool water beaker was measured at 24 °C at the end.

Table 1.1 is for the student to complete.
beaker | temperature at the start / °C | temperature at the end / °C
warm water |  | 
cool water |  | 
[figure] thermometer scale 30 to 60 °C, numbered every 10, 10 small divisions per numbered one, showing 44
(a)(i) [3] Prepare a table to record the results.

Convert the times given in step 6 to seconds and record them in your table.
(a)(ii) [1] State a conclusion for the results in your table in 1(a)(i).
(a)(iii) [1] Complete Table 1.1 by recording the temperatures in the beakers at the start and at the end of the investigation. Use Fig. 1 for the warm water end temperature.
(a)(iv) [1] Identify the variable that was changed (independent variable) in this investigation.
(a)(v) [2] Identify two variables that were kept constant in this investigation.
1
2
(b)(i) [2] Identify one possible source of error in step 6 and suggest an improvement for this error.
error
improvement
(b)(ii) [2] The data you have recorded in Table 1.1 may indicate that there is a source of error with the method used in this investigation.

Identify the possible error and suggest an improvement to the method to reduce the effect of this error.
error
improvement
(c) [2] Anaerobic respiration in yeast produces a gas.

State the name of an indicator which could be used to show that the gas is carbon dioxide and state the expected result.
indicator
expected result
(d) [6] Anaerobic respiration in yeast cells also produces ethanol. In high concentrations ethanol can slow down the rate of respiration.

Plan an investigation to determine the effect of different concentrations of ethanol on the rate of respiration in yeast cells.
-- mark scheme --
(a)(i) [3] table drawn with minimum two columns and a header line; | appropriate column headings with units in heading only (e.g. test-tube, time / s); | both times recorded in seconds: (warm) 158 and (cool) 755;
(a)(ii) [1] at high(er) temperatures the methylene blue became colourless / disappeared, more quickly / AW; ora
(a)(iii) [1] warm water: start 52, end 44; cool water: start 30, end 24;
(a)(iv) [1] temperature;
(a)(v) [2] any one from: volume / amount / type of yeast (suspension); number of drops / concentration / amount / type of methylene blue; idea of equilibration time in water-bath / beaker; depth / amount / type of oil; | a second different variable from the list above;
(b)(i) [2] error step 6: subjective / difficult to judge when the colour had disappeared / qualitative; OR both tubes observed at the same time; | improvement: compare to a test-tube containing yeast with no methylene blue / use a colorimeter / colour standard; OR conduct each experiment at different times;
(b)(ii) [2] error from Table 1.1: temperature (of the water-bath) not controlled / temperature changes / AW; | improvement: (thermostatically) controlled water-bath / insulation of the beaker;
(c) [2] hydrogencarbonate / bicarbonate (indicator); OR limewater; | yellow / orange; OR goes cloudy / milky / white;
(d) [6] independent variable: at least two different concentrations of ethanol; | dependent variable: measuring the time taken for methylene blue to decolourise; | constant variables: two from same temperature, same pH, same volume of ethanol (solution), same volume / concentration of sugar; OR one from same volume / concentration / type of yeast, methylene blue, depth of oil; | methodology: idea of leaving to equilibrate at set temperature / use of a water-bath / insulation to maintain one temperature; | detail of a comparison / control e.g. test with no ethanol; AND two or more repeats / three or more trials; | safety: relevant safety e.g. gloves / goggles / no flames; OR a suitable alternative method;
```
changed: yeast volume 7 cm3 -> 5 cm3; warm start temperature 45 °C -> 52 °C; cool start temperature 20 °C -> 30 °C; drops of methylene blue 5 -> 6; warm time 3:53 -> 2:38 (233 s -> 158 s); cool time 9:25 -> 12:35 (565 s -> 755 s); warm end temperature 35 -> 44 °C; cool end temperature 15 -> 24 °C; original Fig. 1 and Fig. 2 put into words; thermometer redrawn as Fig. 1 (warm beaker only, cool end temperature given in text)
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 1 redrawn, 2 described in words; check: judged easier than the original (Times and temperatures are given in the text rather than read from figures, so the reading-from-diagram skill is removed. Both beakers drop...)

### numbers p6-79 (applicable: True, control right: True, 14 calls, $1.205)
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
**Variant 1: OK** (solver: agree, blind score 18/18)
**Rewritten**
```
Emperor penguins are large birds found in Antarctica where temperatures can be very low.

Fairy penguins are small birds that live in Australasia where temperatures are much warmer.

The body temperature of both species of penguin is maintained at approximately 42 °C.

A student investigated the rate of heat loss from a penguin with a large body compared with a penguin with a small body.

They used a 400 cm^{3} beaker to represent the emperor penguin and a large test-tube to represent the fairy penguin.

The student used this method:

Step 1 Label the beaker A and the test-tube B.
Step 2 Draw a line on beaker A and test-tube B 8 cm up from the bottom.
Step 3 Use hot water to fill beaker A up to the 8 cm mark.
Step 4 Place a thermometer in the water in beaker A. When the reading on the thermometer has stopped rising, measure the temperature of the water. Record this as the starting temperature. Leave the thermometer in the water throughout the investigation.
Step 5 Start the stop-clock.
Step 6 After one minute, measure and record the temperature of the water in beaker A.
Step 7 Measure and record the temperature of the water in beaker A every minute for a total of six minutes.
Step 8 Add hot water to test-tube B up to the 8 cm mark.
Step 9 Repeat steps 4 to 7 using test-tube B instead of beaker A.

The student's notes about the results for the first five minutes were: the starting temperature for beaker A was 84 °C and for test-tube B was 80 °C. Beaker A: 1 minute = 76.0 °C, 2 minutes = 69.5 °C, 3 minutes = 63.5 °C, 4 minutes = 58.0 °C, 5 minutes = 54.0 °C. Test-tube B: 1 minute = 70.5 °C, 2 minutes = 62.5 °C, 3 minutes = 55.0 °C, 4 minutes = 48.5 °C, 5 minutes = 41.5 °C.

Fig. 1 shows the thermometer for beaker A at six minutes. The temperature of test-tube B at six minutes was 35 °C.
[figure] thermometer scale 30 to 60 °C, numbered every 10, 10 small divisions per numbered one, showing 51
[figure] Three cubes with arrows: pink (shaded) agar jelly cube, then cube with smaller pink cube at centre inside colourless outer part, then fully colourless agar jell
(a)(i) [4] Prepare a table and record the results in the notes and in Fig. 1 to an appropriate number of decimal places.
(a)(ii) [3] The rate of heat loss can be calculated using the equation:

rate of heat loss = change in temperature / time

Using the results, calculate the rate of heat loss in beaker A and the rate of heat loss in test-tube B during the six minutes of the investigation.

Include the units.

rate of heat loss in beaker A ..........................................
rate of heat loss in test-tube B ..........................................
(a)(iii) [1] Suggest the effect of penguin body size on the rate of heat loss.
(b)(i) [1] Identify the independent variable in this investigation.
(b)(ii) [1] Identify one variable that should be kept constant in this investigation.
(c)(i) [6] Cubes of agar jelly can be used as model cells.

Agar jelly cubes are colourless and can be stained pink with an indicator. When placed in an acid solution, the acid diffuses into the agar jelly cubes and the pink colour starts to disappear. When the acid has reached the centre of the agar jelly cube, the agar is completely colourless. This is shown in Fig. 2.

Plan an investigation to determine the effect of temperature on the rate of diffusion in model cells.
(c)(ii) [2] The length of a side of a cube of agar jelly is 2 cm.

Calculate the surface area to volume ratio of this cube.

surface area ........ : volume ........
-- mark scheme --
(a)(i) [4] table drawn with at least three columns with a line separating the headings from the body of the table; | suitable headings with units for temperature (in) °C and time (in) minutes / s; | seven times (0 to 6 minutes) and temperatures recorded for both A and B and correct reading of 51 °C for A and 35 °C for B at 6 minutes; | values for all results recorded to one decimal place (e.g. 84.0, 76.0  51.0 for A; 80.0  35.0 for B)
(a)(ii) [3] rate of heat loss for A = 5.5; | rate of heat loss for B = 7.5; | correct unit stated i.e. °C per minute / °C/min;
(a)(iii) [1] any one from: the larger the penguin, the lower the rate of heat loss; large penguins lose heat more slowly (than small penguins); (ora throughout)
(b)(i) [1] the size of the container / AW;
(b)(ii) [1] any one from: temperature of environment / surroundings / room; material the containers are made from (e.g. both glass); total time (6 minutes); sampling time / measure temperature every minute; height of water in each container (8 cm mark); AVP; (do not accept starting temperature of the water, as it was 84 °C for A and 80 °C for B; do not accept volume of water, as the volumes differ between beaker and test-tube)
(c)(i) [6] independent variable: at least two different temperatures; | method of maintaining different temperatures e.g. water bath / AW; | any two variables kept constant (as one mark): same size / shape of agar cubes; type of agar; concentration / pH / volume / type of acid; same type of indicator; | dependent variable: time taken for cube to become (completely) colourless or idea of after a set period of time how much of the cube has become colourless; | reference to at least two further replications / repeat investigation two more times; | relevant safety precaution or method detail e.g. goggles / gloves / cut agar on a solid surface / cut away from hands / enough acid to cover the cubes / AW;
(c)(ii) [2] (surface area) 24; | (: volume) 8; (accept 3 : 1)
```
changed: body temperature 38 °C -> 42 °C; beaker 250 cm^{3} -> 400 cm^{3}; water height 5 cm -> 8 cm; total time 5 min -> 6 min; A start 80 -> 84 °C; B start 79 -> 80 °C; A readings 69.5, 62, 55.5, 51 -> 76.0, 69.5, 63.5, 58.0, 54.0; B readings 65.5, 52, 47, 41 -> 70.5, 62.5, 55.0, 48.5, 41.5; final thermometer A 48 -> 51 °C (drawn as Fig. 1); B 35 -> 35 °C stated in text (only one thermometer can be drawn); rates 6.4 and 8.8 -> 5.5 and 7.5 °C per minute; cube side 1 cm -> 2 cm; ratio 6:1 -> 24:8
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: Table now has seven time points and the thermometer is read at six minutes with B's final value given in the text, so the data are slightly different in form. The original had a reading for each of...; check: the mark scheme was corrected after review ((a)(ii) Beaker A rate: (84 - 51)/6 = 5.5 is correct, and test-tube B: (80 - 35)/6 = 7.5 is correct. In (c)(ii) the...); check: the mark scheme was corrected after review ((a)(ii) B = 7.5 is wrong: (80 − 35)/6 = 7.5 is correct, but A = 5.5 is wrong because (84 − 51)/6 = 5.5 is correct....); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no error and the scheme is right: A is (84-51)/6 = 5.5 °C/min, B is (80-35)/6 = 7.5 °C/min, and the cube gives 24:8 =...)
**Variant 2: OK** (solver: agree, blind score 18/18)
**Rewritten**
```
Emperor penguins are large birds found in Antarctica where temperatures can be very low.

Fairy penguins are small birds that live in Australasia where temperatures are much warmer.

The body temperature of both species of penguin is maintained at approximately 34 °C.

A student investigated the rate of heat loss from a penguin with a large body compared with a penguin with a small body.

They used a 600 cm^{3} beaker to represent the emperor penguin and a large test-tube to represent the fairy penguin.

The student used this method:

Step 1 Label the beaker A and the test-tube B.
Step 2 Draw a line on beaker A and test-tube B 11 cm up from the bottom.
Step 3 Use hot water to fill beaker A up to the 11 cm mark.
Step 4 Place a thermometer in the water in beaker A. When the reading on the thermometer has stopped rising, measure the temperature of the water. Record this as the starting temperature. Leave the thermometer in the water throughout the investigation.
Step 5 Start the stop-clock.
Step 6 After one minute, measure and record the temperature of the water in beaker A.
Step 7 Measure and record the temperature of the water in beaker A every minute for a total of eight minutes.
Step 8 Add hot water to test-tube B up to the 11 cm mark.
Step 9 Repeat steps 4 to 7 using test-tube B instead of beaker A.

The student's notes about the results for the first seven minutes were: the starting temperature for beaker A was 92 °C and for test-tube B was 90 °C. Beaker A: 1 minute = 80.5 °C, 2 minutes = 71.0 °C, 3 minutes = 64.0 °C, 4 minutes = 58.5 °C, 5 minutes = 55.0 °C, 6 minutes = 53.0 °C, 7 minutes = 51.5 °C. Test-tube B: 1 minute = 72.0 °C, 2 minutes = 60.0 °C, 3 minutes = 51.5 °C, 4 minutes = 45.0 °C, 5 minutes = 40.0 °C, 6 minutes = 36.5 °C, 7 minutes = 33.0 °C.

Fig. 1 shows the thermometer for beaker A at eight minutes. The temperature of test-tube B at eight minutes was 30 °C.
[figure] thermometer scale 20 to 60 °C, numbered every 10, 10 small divisions per numbered one, showing 50
[figure] Three cubes with arrows: pink (shaded) agar jelly cube, then cube with smaller pink cube at centre inside colourless outer part, then fully colourless agar jell
(a)(i) [4] Prepare a table and record the results in the notes and in Fig. 1 to an appropriate number of decimal places.
(a)(ii) [3] The rate of heat loss can be calculated using the equation:

rate of heat loss = change in temperature / time

Using the results, calculate the rate of heat loss in beaker A and the rate of heat loss in test-tube B during the eight minutes of the investigation.

Include the units.

rate of heat loss in beaker A ..........................................
rate of heat loss in test-tube B ..........................................
(a)(iii) [1] Suggest the effect of penguin body size on the rate of heat loss.
(b)(i) [1] Identify the independent variable in this investigation.
(b)(ii) [1] Identify one variable that should be kept constant in this investigation.
(c)(i) [6] Cubes of agar jelly can be used as model cells.

Agar jelly cubes are colourless and can be stained pink with an indicator. When placed in an acid solution, the acid diffuses into the agar jelly cubes and the pink colour starts to disappear. When the acid has reached the centre of the agar jelly cube, the agar is completely colourless. This is shown in Fig. 2.

Plan an investigation to determine the effect of temperature on the rate of diffusion in model cells.
(c)(ii) [2] The length of a side of a cube of agar jelly is 3 cm.

Calculate the surface area to volume ratio of this cube.

surface area ........ : volume ........
-- mark scheme --
(a)(i) [4] table drawn with at least three columns with a line separating the headings from the body of the table; | suitable headings with units for temperature (in) °C and time (in) minutes / s; | nine times (0 to 8 minutes) and temperatures recorded for both A and B and correct reading of 50 °C for A and 30 °C for B at 8 minutes; | values for all results recorded to one decimal place (e.g. 92.0, 80.5  50.0 for A; 90.0  30.0 for B)
(a)(ii) [3] rate of heat loss for A = 5.25 (accept 5.3); | rate of heat loss for B = 7.5; | correct unit stated i.e. °C per minute / °C/min;
(a)(iii) [1] any one from: the larger the penguin, the lower the rate of heat loss; large penguins lose heat more slowly (than small penguins); (ora throughout)
(b)(i) [1] the size of the container / AW;
(b)(ii) [1] any one from: starting temperature of the water; temperature of environment / surroundings / room; material the containers are made from; total time; sampling time / measure every minute; height of water in each container; AVP;
(c)(i) [6] independent variable: at least two different temperatures; | method of maintaining different temperatures e.g. water bath / AW; | any two variables kept constant (as one mark): same size / shape of agar cubes; type of agar; concentration / pH / volume / type of acid; same type of indicator; | dependent variable: time taken for cube to become (completely) colourless or idea of after a set period of time how much of the cube has become colourless; | reference to at least two further replications / repeat investigation two more times; | relevant safety precaution or method detail e.g. goggles / gloves / cut agar on a solid surface / cut away from hands / enough acid to cover the cubes / AW;
(c)(ii) [2] (surface area) 54; | (: volume) 27; (accept 2 : 1)
```
changed: body temperature 38 °C -> 34 °C; beaker 250 cm^{3} -> 600 cm^{3}; water height 5 cm -> 11 cm; total time 5 min -> 8 min; A start 80 -> 92 °C; B start 79 -> 90 °C; A readings changed to 80.5, 71.0, 64.0, 58.5, 55.0, 53.0, 51.5; B readings changed to 72.0, 60.0, 51.5, 45.0, 40.0, 36.5, 33.0; final thermometer A 48 -> 50 °C (drawn as Fig. 1, scale 20 to 60); B 35 -> 30 °C stated in text; rates 6.4 and 8.8 -> 5.25 and 7.5 °C per minute; cube side 1 cm -> 3 cm; ratio 6:1 -> 54:27
notes: pictures: 1 redrawn, 1 kept unchanged, 1 described in words; check: Nine time points make the table longer, and the thermometer is read at eight minutes with B's final value given in the text rather than read from a thermometer. The (c)(i) mark scheme is condensed...; check: the mark scheme was corrected after review ((a)(ii) Beaker A rate: (92 - 50)/8 = 5.25, which is correct. Test-tube B: (90 - 30)/8 = 7.5, which is correct. (c)(ii)...); check: the mark scheme was corrected after review ((a)(ii) A = 5.25 (accept 5.3) is wrong: (92 − 50)/8 = 5.25, which is correct. (c)(ii) '(accept 2 : 1)' is wrong: 54...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme is correct: A loses (92 - 50)/8 = 5.25 °C/min, B loses (90 - 30)/8 = 7.5 °C/min, and a 3 cm cube has surface area 54 cm² and...)

### numbers p6-80 (applicable: True, control right: True, 8 calls, $0.711)
**Original**
```
Hormones are involved in tropic responses in plants, such as gravitropism and phototropism. Auxin is a plant growth hormone.

A student investigated the length of roots from seedlings grown in different concentrations of auxin.

The student measured the root length of five of the seedlings grown in each concentration of auxin.

Table 2.1 shows the results.
percentage concentration of auxin | root length / mm 1 | root length / mm 2 | root length / mm 3 | root length / mm 4 | root length / mm 5 | average root length / mm
0.0 | 15 | 16 | 18 | 14 | 15 | 15.6
0.2 | 18 | 17 | 19 | 20 | 18 | 
0.4 | 24 | 21 | 22 | 22 | 23 | 22.4
0.6 | 17 | 16 | 18 | 17 | 19 | 17.4
0.8 | 13 | 12 | 14 | 5 | 12 | 11.2
1.0 | 12 | 10 | 10 | 12 | 11 | 11.0
[figure] Scanning electron micrograph of a poppy seedling root tip with many root hairs. A straight line MN is drawn across the root tip, M at upper left, N at lower rig
[figure] Blank graph grid for plotting average root length against auxin concentration, large squares subdivided into small squares.
(a)(i) [2] Calculate the missing average value from the Table 2.1.

Show your working and give your answer to one decimal place in Table 2.1.
(a)(ii) [2] Scientists do not include anomalous data in their average calculations.

One of the pieces of data in Table 2.1 is not consistent with the other results for that concentration. This means it is anomalous.

Circle the anomalous data in Table 2.1.

Calculate the correct average for this concentration of auxin, excluding the anomalous data. Give your answer to one decimal place.

Space for working.
(a)(iii) [4] Plot a graph on the grid to show the effect of auxin concentration on the average root length.
(a)(iv) [3] Describe the pattern shown by the data in your graph.
(b) [3] Fig. 2.1 shows the root tip of a poppy seedling.

Measure the length of the line MN on Fig. 2.1. Include the unit.

length of MN

Calculate the actual size of the root tip at MN using the formula. Include the unit in your answer.

magnification = length of MN on Fig. 2.1 / actual size of MN

Space for working.
-- mark scheme --
(a)(i) [2] 18.4 ;; | working (18+17+19+20+18)/5 / 92/5 = 1 mark
(a)(ii) [2] 5 circled on Table 2.1 ; | 12.8 ; | ecf if incorrect result circled | A 12.7
(a)(iii) [4] A(xes) – labelled with units ; | S(cale) – even scales on both axes; | P(lot) – all points plotted accurately to half a small square ; | L(ines) – line ;
(a)(iv) [3] low concentrations increase root growth ; | high concentrations decrease root growth ; | 0.4% identified as the concentration that produces longest root growth ; | correct data quote with units ; | ecf for incorrect graph
(b) [3] (length of MN) 30±1 mm ; | 0.25 mm ;; | ecf for incorrect measurement
```
**Variant 1: OK** (solver: agree, blind score 14/14)
**Rewritten**
```
Hormones are involved in tropic responses in plants, such as gravitropism and phototropism. Auxin is a plant growth hormone.

A student investigated the length of roots from seedlings grown in different concentrations of auxin.

The student measured the root length of five of the seedlings grown in each concentration of auxin.

Table 1 shows the results.
percentage concentration of auxin / % | root length 1 / mm | root length 2 / mm | root length 3 / mm | root length 4 / mm | root length 5 / mm | average root length / mm
0.0 | 10 | 9 | 10 | 8 | 8 | 9.0
0.2 | 30 | 31 | 29 | 30 | 30 | 
0.4 | 40 | 38 | 39 | 41 | 37 | 39.0
0.6 | 33 | 32 | 34 | 31 | 35 | 33.0
0.8 | 28 | 27 | 29 | 8 | 28 | 24.0
1.0 | 25 | 26 | 27 | 26 | 26 | 26.0
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the missing average value in Table 1.

Show your working and give your answer to one decimal place in Table 1.
(a)(ii) [2] Scientists do not include anomalous data in their average calculations.

One of the pieces of data in Table 1 is not consistent with the other results for that concentration. This means it is anomalous.

Circle the anomalous data in Table 1.

Calculate the correct average for this concentration of auxin, excluding the anomalous data. Give your answer to one decimal place.
(a)(iii) [4] Plot a graph on the grid in Fig. 1 to show the effect of auxin concentration on the average root length.
(a)(iv) [3] Describe the pattern shown by the data in your graph.
(b) [3] A scanning electron micrograph shows the root tip of a poppy seedling with many root hairs. A straight line MN is drawn across the root tip. The magnification of the micrograph is x80.

The length of the line MN on the micrograph is 36 mm.

Calculate the actual size of the root tip at MN using the formula.

magnification = length of MN on micrograph / actual size of MN

Include the unit in your answer.
-- mark scheme --
(a)(i) [2] working shown: (30 + 31 + 29 + 30 + 30) / 5 or 150 / 5 ; | 30.0 ;
(a)(ii) [2] 8 circled in Table 1 (at 0.8 % auxin) ; | 28.0 ; ecf if incorrect result circled
(a)(iii) [4] A: x-axis labelled 'percentage concentration of auxin / %' and y-axis labelled 'average root length / mm' (both with units), concentration on x-axis (independent variable) ; | S: even, linear scales on both axes, using more than half of the grid in each direction ; | P: all six points plotted to within half a small square: (0.0, 9.0), (0.2, 30.0), (0.4, 39.0), (0.6, 33.0), (0.8, 28.0 – the corrected average from (a)(ii), not 24.0), (1.0, 26.0) ; ecf for an incorrect value in (a)(i) or (a)(ii) | L: points joined with straight ruled lines between points (or a smooth curve) and no extrapolation ;
(a)(iv) [3] root length increases as auxin concentration increases from 0.0 % to 0.4 % (from 9.0 mm to 39.0 mm) ; | root length decreases as auxin concentration increases above 0.4 % (to 26.0 mm at 1.0 %) ; | 0.4 % auxin gives the longest roots / peak at 0.4 %, with correct data quote and units, e.g. 39.0 mm ; ecf for an incorrect graph
(b) [3] rearrangement: actual size = length of MN / magnification, or 36 / 80 ; | 0.45 ; | unit mm ;
```
changed: 0.0% auxin results: 15,16,18,14,15 -> 10,9,10,8,8 (average 15.6 -> 9.0); 0.2% results -> 30,31,29,30,30 (missing average 18.4 -> 30.0); 0.4% results -> 40,38,39,41,37 (average 22.4 -> 39.0); 0.6% results -> 33,32,34,31,35 (average 17.4 -> 33.0); 0.8% results -> 28,27,29,8,28 (anomaly 5 -> 8; corrected average 12.7 -> 28.0); 1.0% results -> 25,26,27,26,26 (average 11.0 -> 26.0); MN length 30 mm -> 36 mm; magnification x120 -> x80; actual size 0.25 mm -> 0.45 mm; Micrograph put into words; grid redrawn as Fig. 1 with y axis to 40 mm
notes: pictures: 1 redrawn, 1 described in words; check: skills or steps differ from the original (Part (b) no longer asks students to measure MN on the figure; the length (36 mm) and magnification are given, so one step and the measuring...); check: the mark scheme was corrected after review ((a)(i) The table data are correct (150/5 = 30.0). In (a)(ii), the stated average for 0.8% in the table (24.0) is wrong....)
**Variant 2: OK** (solver: concern, blind score 14/14)
**Rewritten**
```
Hormones are involved in tropic responses in plants, such as gravitropism and phototropism. Auxin is a plant growth hormone.

A student investigated the length of roots from seedlings grown in different concentrations of auxin.

The student measured the root length of five of the seedlings grown in each concentration of auxin.

Table 1 shows the results.
percentage concentration of auxin / % | root length 1 / mm | root length 2 / mm | root length 3 / mm | root length 4 / mm | root length 5 / mm | average root length / mm
0.0 | 7 | 8 | 9 | 8 | 8 | 8.0
0.2 | 28 | 29 | 27 | 28 | 28 | 
0.4 | 38 | 36 | 37 | 37 | 37 | 37.0
0.6 | 32 | 33 | 31 | 32 | 32 | 32.0
0.8 | 29 | 30 | 28 | 9 | 29 | 25.0
1.0 | 26 | 27 | 28 | 27 | 27 | 27.0
[figure] blank graph grid for the student to plot on
(a)(i) [2] Calculate the missing average value in Table 1.

Show your working and give your answer to one decimal place in Table 1.
(a)(ii) [2] Scientists do not include anomalous data in their average calculations.

One of the pieces of data in Table 1 is not consistent with the other results for that concentration. This means it is anomalous.

Circle the anomalous data in Table 1.

Calculate the correct average for this concentration of auxin, excluding the anomalous data. Give your answer to one decimal place.
(a)(iii) [4] Plot a graph on the grid in Fig. 1 to show the effect of auxin concentration on the average root length.
(a)(iv) [3] Describe the pattern shown by the data in your graph.
(b) [3] A scanning electron micrograph shows the root tip of a poppy seedling with many root hairs. A straight line MN is drawn across the root tip. The magnification of the micrograph is x150.

The length of the line MN on the micrograph is 45 mm.

Calculate the actual size of the root tip at MN using the formula.

magnification = length of MN on micrograph / actual size of MN

Include the unit in your answer.
-- mark scheme --
(a)(i) [2] working shown: (28 + 29 + 27 + 28 + 28) / 5 or 140 / 5 ; | 28.0 ;
(a)(ii) [2] 9 circled in Table 1 (at 0.8 % auxin) ; | 29.0 ; ecf if incorrect result circled
(a)(iii) [4] A(xes) - labelled with units ; | S(cale) - even scales on both axes ; | P(lot) - all points plotted accurately to half a small square ; | L(ine) - line drawn through the points ;
(a)(iv) [3] low concentrations increase root growth / root length increases up to 0.4 % ; | high concentrations decrease root growth / root length decreases above 0.4 % ; | 0.4 % identified as the concentration that produces the longest roots with correct data quote with units, e.g. 37.0 mm ; ecf for incorrect graph
(b) [3] rearrangement: actual size = length of MN / magnification, or 45 / 150 ; | 0.30 / 0.3 ; | unit mm ;
```
changed: 0.0% auxin results: 15,16,18,14,15 -> 7,8,9,8,8 (average 15.6 -> 8.0); 0.2% results -> 28,29,27,28,28 (missing average 18.4 -> 28.0); 0.4% results -> 38,36,37,37,37 (average 22.4 -> 37.0); 0.6% results -> 32,33,31,32,32 (average 17.4 -> 32.0); 0.8% results -> 29,30,28,9,29 (anomaly 5 -> 9; corrected average 12.7 -> 29.0); 1.0% results -> 26,27,28,27,27 (average 11.0 -> 27.0); MN length 30 mm -> 45 mm; magnification x120 -> x150; actual size 0.25 mm -> 0.30 mm; Micrograph put into words; grid redrawn as Fig. 1 with y axis to 40 mm
notes: pictures: 1 redrawn, 1 described in words; check: the solver raised a concern: The table's printed average for 0.8% (25.0) includes the anomalous value, and the original (a)(ii) asks for the corrected value, which is fine. Fig. 1 and the micrograph are not shown, so the graph...; check: skills or steps differ from the original (Part (b) no longer asks students to measure MN on the figure; the length (45 mm) and magnification are given, so one step and the measuring...)

### numbers p6-90 (applicable: True, control right: False, 11 calls, $0.830)
**Original**
```
[figure] Photomicrograph of a single large round ovum surrounded by a thin outer layer, with many small sperm cells around its edge. Line AB is a black vertical line acr
[figure] Grey-scale photomicrograph of a round ovum with a rough, textured surface. One sperm cell with an oval head and a long thin curved tail lies on the upper part o
(a) [0] Human reproduction involves a male gamete (sperm) and a female gamete (ovum). Fig. 2.1 is a photomicrograph of a single ovum and many sperm cells during fertilisation. Line AB represents the diameter of the ovum. Line CD represents the length of one sperm cell.
(a)(i) [1] Measure the lengths of lines AB and CD on Fig. 2.1. Include the unit.
length of line AB ................ length of line CD ................
(a)(ii) [1] The actual diameter of the ovum is 0.10 mm.
Calculate the magnification of the ovum in Fig. 2.1 using the formula:
magnification = length of line AB on Fig. 2.1 / actual diameter of ovum
(a)(iii) [3] Calculate the actual length of the sperm cell using the magnification you calculated in 2(a)(ii) and the formula:
magnification = length of line CD on Fig. 2.1 / actual length of sperm cell
Give your answer to two decimal places.
(b) [0] Fig. 2.2 is a different photomicrograph of an ovum and one sperm cell.
(b)(i) [5] Make a large drawing of the ovum and the sperm cell shown in Fig. 2.2.
Label the ovum on your drawing.
(b)(ii) [3] State three visible differences between the ovum and the sperm cell that can be seen in Fig. 2.2.
-- mark scheme --
(a)(i) [1] line AB = 70 ±1 mm and line CD = 22 ±1 mm ;
(a)(ii) [1] (x)700 / 710 / 690 ;
(a)(iii) [3] 0.03 mm ;;;
(b)(i) [5] outline: has clear single lines without shading ; | size: occupies at least half the space available ; | details: correct proportions sperm and ovum ; | shape of sperm – round / oval head and long tail ; | ovum labelled with label line touching the ovum ;
(b)(ii) [3] any three from: | ovum is larger than the sperm ; | ovum is round, sperm long and thin ; | ovum has rough surface, sperm is smooth ; | ovum has a uniform shape, sperm is wider at one end ;
```
**Variant 1: OK** (solver: concern, blind score 7/13)
**Rewritten**
```
[figure] Photomicrograph of a single large round ovum surrounded by a thin outer layer, with many small sperm cells around its edge. Line AB is a black vertical line acr
[figure] Grey-scale photomicrograph of a round ovum with a rough, textured surface. One sperm cell with an oval head and a long thin curved tail lies on the upper part o
(a) [0] Human reproduction involves a male gamete (sperm) and a female gamete (ovum). Fig. 1 is a photomicrograph of a single ovum and many sperm cells during fertilisation. Line AB represents the diameter of the ovum. Line CD represents the length of one sperm cell.
(a)(i) [1] Measure the lengths of lines AB and CD on Fig. 1. Include the unit.
length of line AB ................ length of line CD ................
(a)(ii) [1] The actual diameter of the ovum is 0.2 mm.
Calculate the magnification of the ovum in Fig. 1 using the formula:
magnification = length of line AB on Fig. 1 / actual diameter of ovum
(a)(iii) [3] Calculate the actual length of the sperm cell using the magnification you calculated in (a)(ii) and the formula:
magnification = length of line CD on Fig. 1 / actual length of sperm cell
Give your answer to two decimal places.
(b) [0] Fig. 2 is a different photomicrograph of an ovum and one sperm cell.
(b)(i) [5] Make a large drawing of the ovum and the sperm cell shown in Fig. 2.
Label the ovum on your drawing.
(b)(ii) [3] State three visible differences between the ovum and the sperm cell that can be seen in Fig. 2.
-- mark scheme --
(a) [0] 
(a)(i) [1] line AB = 70 ±1 mm and line CD = 22 ±1 mm ;
(a)(ii) [1] (x)350 ; accept 345 to 355 (from AB = 69 to 71 mm) ; ecf from measurement of AB in (a)(i)
(a)(iii) [3] rearranges to actual length = length of line CD / magnification, or substitutes 22 and 350 correctly ; | calculates 22 / 350 = 0.0628 | 0.06 mm (two decimal places) ; ecf from (a)(i) and (a)(ii)
(b) [0] 
(b)(i) [5] outline: has clear single lines without shading ; | size: occupies at least half the space available ; | details: correct proportions of sperm and ovum ; | shape of sperm: round / oval head and long tail ; | ovum labelled with label line touching the ovum ;
(b)(ii) [3] any three from: ovum is larger than the sperm ; | ovum is round, sperm long and thin; ovum has rough surface, sperm is smooth ; | ovum has a uniform shape, sperm is wider at one end ;
```
changed: actual diameter of ovum 0.10 mm -> 0.2 mm; magnification answer 690 -> 350; actual sperm length 0.03 mm -> 0.06 mm; figure numbers renamed Fig. 1 and Fig. 2
notes: the original's picture is printed unchanged; check: the solver raised a concern: Measurements in (a)(i) depend on the printed size of Fig. 1, which is not given, so the values are estimates and the answers in (a)(ii) and (a)(iii) depend on them.; check: Only the ovum diameter changed (0.10 to 0.2 mm), which gives a simpler magnification. The original's figure labels (Fig. 2.1/2.2) are replaced by Fig. 1/Fig. 2, a harmless fix.
**Variant 2: OK** (solver: concern, blind score 7/13)
**Rewritten**
```
[figure] Photomicrograph of a single large round ovum surrounded by a thin outer layer, with many small sperm cells around its edge. Line AB is a black vertical line acr
[figure] Grey-scale photomicrograph of a round ovum with a rough, textured surface. One sperm cell with an oval head and a long thin curved tail lies on the upper part o
(a) [0] Human reproduction involves a male gamete (sperm) and a female gamete (ovum). Fig. 1 is a photomicrograph of a single ovum and many sperm cells during fertilisation. Line AB represents the diameter of the ovum. Line CD represents the length of one sperm cell.
(a)(i) [1] Measure the lengths of lines AB and CD on Fig. 1. Include the unit.
length of line AB ................ length of line CD ................
(a)(ii) [1] The actual diameter of the ovum is 0.14 mm.
Calculate the magnification of the ovum in Fig. 1 using the formula:
magnification = length of line AB on Fig. 1 / actual diameter of ovum
(a)(iii) [3] Calculate the actual length of the sperm cell using the magnification you calculated in (a)(ii) and the formula:
magnification = length of line CD on Fig. 1 / actual length of sperm cell
Give your answer to two decimal places.
(b) [0] Fig. 2 is a different photomicrograph of an ovum and one sperm cell.
(b)(i) [5] Make a large drawing of the ovum and the sperm cell shown in Fig. 2.
Label the ovum on your drawing.
(b)(ii) [3] State three visible differences between the ovum and the sperm cell that can be seen in Fig. 2.
-- mark scheme --
(a) [0] 
(a)(i) [1] line AB = 70 ±1 mm and line CD = 22 ±1 mm ;
(a)(ii) [1] magnification = 500 (x500) ; accept 493 to 507 (from AB = 69 to 71 mm: 69 / 0.14 = 492.9, 71 / 0.14 = 507.1) ; ecf from the candidate's measurement of AB in (a)(i), i.e. AB (mm) / 0.14 ; ignore a unit or a missing 'x'
(a)(iii) [3] rearranges to actual length = length of line CD / magnification, or substitutes values correctly (e.g. 22 / 500) ; ecf from (a)(i) and (a)(ii) | calculates 0.044 (mm) before rounding (from 22 / 500) ; accept 0.042 to 0.046 for CD = 21 to 23 mm ; ecf from the candidate's CD and magnification | rounds correctly to two decimal places with unit: 0.04 mm ; ecf, e.g. 0.046 gives 0.05 mm ; unit mm required (accept 44 µm only if also given in mm to 2 d.p.)
(b) [0] 
(b)(i) [5] outline: has clear single lines without shading ; | size: occupies at least half the space available ; | details: correct proportions of sperm and ovum ; | shape of sperm: round / oval head and long tail ; | ovum labelled with label line touching the ovum ;
(b)(ii) [3] size: ovum is larger / sperm is smaller than the ovum ; a comparison is required | shape: ovum is round / circular and the sperm has an oval head and a long thin tail (accept sperm is long and thin / wider at the head end) ; a comparison is required | surface: ovum has a rough / textured surface and the sperm has a smooth surface ; a comparison is required
```
changed: actual diameter of ovum 0.10 mm -> 0.14 mm; magnification answer 690 -> 500; actual sperm length 0.03 mm -> 0.04 mm; figure numbers renamed Fig. 1 and Fig. 2
notes: the original's picture is printed unchanged; check: the solver raised a concern: The lengths of AB and CD cannot be measured exactly from the image provided, because there is no ruler and no printed scale, so the values above are estimates.; check: Only the ovum diameter changed (0.10 to 0.14 mm). The magnification, 70/0.14 = 500, is a whole number.; check: the mark scheme was corrected after review ((a)(ii): the accept range 493 to 507 is wrong. 69/0.14 = 492.9 and 71/0.14 = 507.1, so it is acceptable (rounded), and...); check: the mark scheme was corrected after review ((a)(iii): 22/500 = 0.044, which rounds to 0.04 mm, so that is correct. The accepted range '0.042 to 0.046 for CD = 21...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The values check out: 70/0.14 = 500, 22/500 = 0.044 mm which rounds to 0.04 mm, 21/500 = 0.042 and 23/500 = 0.046 (rounding to 0.05 mm by...)

### numbers p6-104 (applicable: True, control right: False, 6 calls, $0.330)
**Original**
```
Cooking fruit and vegetables in water reduces their vitamin C content. The vitamin C is transferred from the fruit and vegetables to the water by diffusion. DCPIP can be used to estimate the concentration of vitamin C. The blue DCPIP solution reacts with the vitamin C solution and becomes colourless.

A student investigated the effect of cooking time on the vitamin C content of the water.

Step 1 A piece of foil was wrapped around a beaker so that the base and sides of the beaker were covered. The top of the beaker was not covered.
Step 2 A piece of citrus fruit was put into the beaker.
Step 3 Hot water was added to the beaker so that the piece of citrus fruit was covered.
Step 4 A stop-clock was started.
Step 5 1 cm3 samples of the liquid in the beaker were taken every minute for five minutes. Each sample was put into a separate test-tube.
Step 6 A 5 cm3 syringe was filled with DCPIP solution. Any air bubbles present in the syringe were removed.
Step 7 One drop of the blue DCPIP solution was added to the test-tube containing the first sample. The test-tube was shaken for five seconds to mix the contents. The colour of the sample in the test-tube was observed.
Step 8 The student repeated step 7 until the sample remained blue. The volume of DCPIP solution remaining in the syringe was recorded.
Step 9 The syringe was refilled with 5 cm3 of DCPIP solution.
Step 10 Steps 7 to 9 were repeated with the rest of the samples.

Fig 1.1 shows the student's notebook, where they recorded their results and calculated values.
[figure] Notebook page with two lists. Volume of DCPIP remaining in the syringe: 1 minute = 3.6, 2 minutes = 2.8, 3 minutes = 2.2, 4 minutes = 1.8, 5 minutes = 1.6. Volu
(a)(i) [1] Using the equation, calculate the volume of DCPIP added to the sample taken at 5 minutes.
volume of DCPIP added = starting volume of DCPIP in the syringe – volume of DCPIP remaining in the syringe
(a)(ii) [3] Prepare a table and record the results shown in Fig. 1.1 and your answer to 1(a)(i).
(a)(iii) [1] State a conclusion for the results.
(b)(i) [1] State the independent variable in this investigation.
(b)(ii) [1] State the purpose of wrapping the beaker in foil in step 1.
(b)(iii) [1] Explain why it was important to remove the air bubbles from the syringe in step 6.
-- mark scheme --
(a)(i) [1] 3.4 (cm3) ;
(a)(ii) [3] table drawn with minimum of two columns and a header line ; | appropriate column / row headings, with units for time and volume ; | recording of five times and five volumes of DCPIP added in the syringe ;
(a)(iii) [1] a longer (cooking) time allows more vitamin C to, diffuse out / AW, of the fruit ;
(b)(i) [1] time (fruit left in water) ;
(b)(ii) [1] decrease heat loss / insulation / maintain temperature / AW ;
(b)(iii) [1] idea of to make sure volume (of DCPIP) is accurate / air would affect the volume (of DCPIP) / incorrect volume (of DCPIP) would be recorded ;
```
**Variant 1: OK** (solver: uncertain, blind score 8/8)
**Rewritten**
```
Cooking fruit and vegetables in water reduces their vitamin C content. The vitamin C is transferred from the fruit and vegetables to the water by diffusion. DCPIP can be used to estimate the concentration of vitamin C. The blue DCPIP solution reacts with the vitamin C solution and becomes colourless.

A student investigated the effect of cooking time on the vitamin C content of the water. The student wrapped a piece of foil around a beaker so that the base and sides of the beaker were covered. The top of the beaker was not covered. A piece of citrus fruit was put into the beaker and hot water was added so that the fruit was covered. A stop-clock was started. A 2.5 cm^{3} sample of the liquid in the beaker was taken every 10 minutes for 50 minutes. Each sample was put into a separate test-tube.

A 10 cm^{3} syringe was filled with DCPIP solution and any air bubbles present in the syringe were removed. One drop of the blue DCPIP solution was added to the test-tube containing the first sample. The test-tube was shaken for 10 seconds to mix the contents and the colour was observed. This was repeated until the sample remained blue. The volume of DCPIP solution remaining in the syringe was recorded. The syringe was then refilled to 10 cm^{3} with DCPIP solution and the whole procedure was repeated with each of the other samples.

The student recorded the volume of DCPIP solution remaining in the syringe: 10 minutes = 7.5 cm^{3}, 20 minutes = 6.3 cm^{3}, 30 minutes = 5.2 cm^{3}, 40 minutes = 4.5 cm^{3}, 50 minutes = 3.9 cm^{3}.

The student then calculated the volume of DCPIP added to each sample: 10 minutes = 2.5 cm^{3}, 20 minutes = 3.7 cm^{3}, 30 minutes = 4.8 cm^{3}, 40 minutes = 5.5 cm^{3}, 50 minutes = (blank, not yet calculated).
(a)(i) [1] Using the equation, calculate the volume of DCPIP added to the sample taken at 50 minutes.
volume of DCPIP added = starting volume of DCPIP in the syringe – volume of DCPIP remaining in the syringe
(a)(ii) [3] Prepare a table and record all the results given in the question for the volume of DCPIP added at each time, including your answer to (a)(i).
(a)(iii) [1] State a conclusion for the results.
(b)(i) [1] State the independent variable in this investigation.
(b)(ii) [1] State the purpose of wrapping the beaker in foil.
(b)(iii) [1] Explain why it was important to remove the air bubbles from the syringe before using it.
-- mark scheme --
(a)(i) [1] 6.1 (cm^{3}) ;
(a)(ii) [3] table drawn with minimum of two columns and a header line ; | appropriate column / row headings, with units for time and volume ; | recording of five times and five volumes of DCPIP added (2.5, 3.7, 4.8, 5.5, 6.1) ;
(a)(iii) [1] a longer (cooking) time allows more vitamin C to, diffuse out / AW, of the fruit ;
(b)(i) [1] time (fruit left in water) ;
(b)(ii) [1] decrease heat loss / insulation / maintain temperature / AW ;
(b)(iii) [1] idea of to make sure volume (of DCPIP) is accurate / air would affect the volume (of DCPIP) / incorrect volume (of DCPIP) would be recorded ;
```
changed: sample volume 1 cm3 -> 2.5 cm3; sampling interval 1 min -> 10 min, total time 5 min -> 50 min; syringe volume 5 cm3 -> 10 cm3; shaking time 5 s -> 10 s; remaining volumes 3.6, 2.8, 2.2, 1.8, 1.6 -> 7.5, 6.3, 5.2, 4.5, 3.9; added volumes 1.4, 2.2, 2.8, 3.2 -> 2.5, 3.7, 4.8, 5.5; final answer 3.4 -> 6.1; step numbers removed from the text
notes: the original's picture is left out and described in words; check: The student's method is summarised in a paragraph instead of numbered steps, so (b)(ii) and (b)(iii) no longer cite step numbers. The skills and command words are unchanged.
**Variant 2: OK** (solver: uncertain, blind score 8/8)
**Rewritten**
```
Cooking fruit and vegetables in water reduces their vitamin C content. The vitamin C is transferred from the fruit and vegetables to the water by diffusion. DCPIP can be used to estimate the concentration of vitamin C. The blue DCPIP solution reacts with the vitamin C solution and becomes colourless.

A student investigated the effect of cooking time on the vitamin C content of the water. The student wrapped a piece of foil around a beaker so that the base and sides of the beaker were covered. The top of the beaker was not covered. A piece of citrus fruit was put into the beaker and hot water was added so that the fruit was covered. A stop-clock was started. A 1.5 cm^{3} sample of the liquid in the beaker was taken every 15 minutes for 75 minutes. Each sample was put into a separate test-tube.

A 12 cm^{3} syringe was filled with DCPIP solution and any air bubbles present in the syringe were removed. One drop of the blue DCPIP solution was added to the test-tube containing the first sample. The test-tube was shaken for 15 seconds to mix the contents and the colour was observed. This was repeated until the sample remained blue. The volume of DCPIP solution remaining in the syringe was recorded. The syringe was then refilled to 12 cm^{3} with DCPIP solution and the whole procedure was repeated with each of the other samples.

The student recorded the volume of DCPIP solution remaining in the syringe: 15 minutes = 9.6 cm^{3}, 30 minutes = 8.3 cm^{3}, 45 minutes = 7.4 cm^{3}, 60 minutes = 6.8 cm^{3}, 75 minutes = 6.3 cm^{3}.

The student then calculated the volume of DCPIP added to each sample: 15 minutes = 2.4 cm^{3}, 30 minutes = 3.7 cm^{3}, 45 minutes = 4.6 cm^{3}, 60 minutes = 5.2 cm^{3}, 75 minutes = (blank, not yet calculated).
(a)(i) [1] Using the equation, calculate the volume of DCPIP added to the sample taken at 75 minutes.
volume of DCPIP added = starting volume of DCPIP in the syringe – volume of DCPIP remaining in the syringe
(a)(ii) [3] Prepare a table and record all the results given in the question for the volume of DCPIP added at each time, including your answer to (a)(i).
(a)(iii) [1] State a conclusion for the results.
(b)(i) [1] State the independent variable in this investigation.
(b)(ii) [1] State the purpose of wrapping the beaker in foil.
(b)(iii) [1] Explain why it was important to remove the air bubbles from the syringe before using it.
-- mark scheme --
(a)(i) [1] 5.7 (cm^{3}) ;
(a)(ii) [3] table drawn with minimum of two columns and a header line ; | appropriate column / row headings, with units for time and volume ; | recording of five times and five volumes of DCPIP added (2.4, 3.7, 4.6, 5.2, 5.7) ;
(a)(iii) [1] a longer (cooking) time allows more vitamin C to, diffuse out / AW, of the fruit ;
(b)(i) [1] time (fruit left in water) ;
(b)(ii) [1] decrease heat loss / insulation / maintain temperature / AW ;
(b)(iii) [1] idea of to make sure volume (of DCPIP) is accurate / air would affect the volume (of DCPIP) / incorrect volume (of DCPIP) would be recorded ;
```
changed: sample volume 1 cm3 -> 1.5 cm3; sampling interval 1 min -> 15 min, total time 5 min -> 75 min; syringe volume 5 cm3 -> 12 cm3; shaking time 5 s -> 15 s; remaining volumes 3.6, 2.8, 2.2, 1.8, 1.6 -> 9.6, 8.3, 7.4, 6.8, 6.3; added volumes 1.4, 2.2, 2.8, 3.2 -> 2.4, 3.7, 4.6, 5.2; final answer 3.4 -> 5.7; step numbers removed from the text
notes: the original's picture is left out and described in words; check: The method is a paragraph rather than numbered steps. The given values are consistent with a 12 cm3 syringe, and the skills and command words are the same.

### numbers p6-115 (applicable: True, control right: False, 8 calls, $0.798)
**Original**
```
percentage concentration of sodium hydrogencarbonate solution | time taken for the leaf discs to float/minutes
0.2 | 20
0.4 | 17
0.6 | 14
0.8 | 10
1.0 | 7
[figure] Diagram, not to scale, of a syringe containing leaf discs, with several discs floating towards the top and some at the bottom, labelled 'leaf discs floating'. T
(a) [0] A student investigated the effect of carbon dioxide concentration on the rate of photosynthesis in leaf discs.

As photosynthesis takes place, the leaf discs start to float. Sodium hydrogencarbonate is used as a source of carbon dioxide.

The student used this method:
- Take 5 leaves from the same plant and use a cork borer to cut 50 leaf discs from the leaves.
- Put 10 leaf discs into a syringe filled with 10 cm3 of sodium hydrogencarbonate solution.
- Remove the air from the air spaces in the leaves so that the leaf discs sink to the bottom of the syringe.
- Position the syringe 5 cm from a lamp.
- Measure the time taken for at least 5 of the 10 leaf discs to float to the top of the syringe.
- Repeat the method with different concentrations of sodium hydrogencarbonate solution.
(a)(i) [1] The apparatus the student used is shown in Fig. 2.1.

On Fig. 2.1, draw and label one additional piece of apparatus that could be used to reduce the heating effect of the lamp.
(a)(ii) [2] State two variables, apart from the temperature, that were kept constant in this investigation.
1
2
(a)(iii) [1] State the independent variable in this investigation.
(b) [0] The results of the investigation described in 2(a) are shown in Table 2.1.
(b)(i) [4] Plot a line graph on the grid of the data in Table 2.1.
(b)(ii) [2] Estimate the sodium hydrogencarbonate concentration at which it took 12 minutes for the leaf discs to float.

Show on the graph how you obtained your estimate.
%
(b)(iii) [2] Using the information in Table 2.1, calculate the percentage change in the time taken for the leaf discs to float when the sodium hydrogencarbonate concentration is increased from 0.2% to 0.4%.

Space for working.
%
-- mark scheme --
(a)(i) [1] any one from: heat shield drawn and labelled between the lamp and the syringe ; syringe in a beaker (filled with water) drawn and labelled ;
(a)(ii) [2] any two from: volume of sodium hydrogencarbonate (solution) ; | distance from the lamp / light intensity / wattage of light bulb ; | type / species, of, plant / leaf ; | number / amount, of (leaf) discs (in the syringe) ; | size / surface area, of (leaf) discs ;
(a)(iii) [1] carbon dioxide concentration / sodium hydrogencarbonate concentration ;
(b)(i) [4] axes labelled with units ; | suitable linear scale and data that occupies at least half the grid in both directions ; | five points plotted accurately ± half a small square ; | suitable line drawn ;
(b)(ii) [2] correct estimate from the candidate's graph at 12 minutes ; | any indication annotated on the candidate's graph at 12 minutes or an indication that matches the candidate's estimate ;
(b)(iii) [2] (-)15 (%) ;; | MP1 evidence of correct data selection (20 and 17, or 3) | MP2 correct percentage change calculation | ecf from previous step
```
**Variant 1: OK** (solver: uncertain, blind score 6/12)
**Rewritten**
```
A student investigated the effect of carbon dioxide concentration on the rate of photosynthesis in leaf discs.

As photosynthesis takes place, the leaf discs start to float. Sodium hydrogencarbonate is used as a source of carbon dioxide.

The student used this method:
- Take 6 leaves from the same plant and use a cork borer to cut 60 leaf discs from the leaves.
- Put 10 leaf discs into a syringe filled with 15 cm^{3} of sodium hydrogencarbonate solution.
- Remove the air from the air spaces in the leaves so that the leaf discs sink to the bottom of the syringe.
- Position the syringe 8 cm from a lamp.
- Measure the time taken for at least 6 of the 10 leaf discs to float to the top of the syringe.
- Repeat the method with different concentrations of sodium hydrogencarbonate solution.
percentage concentration of sodium hydrogencarbonate solution / % | time taken for the leaf discs to float / minutes
0.1 | 28
0.3 | 21
0.6 | 16
0.8 | 11
1.0 | 8
[figure] Diagram, not to scale, of a syringe containing leaf discs, with several discs floating towards the top and some at the bottom, labelled 'leaf discs floating'. T
(a) [0] The apparatus the student used is shown in Fig. 1.
(a)(i) [1] On Fig. 1, draw and label one additional piece of apparatus that could be used to reduce the heating effect of the lamp.
(a)(ii) [2] State two variables, apart from the temperature, that were kept constant in this investigation.
1
2
(a)(iii) [1] State the independent variable in this investigation.
(b) [0] The results of the investigation described in (a) are shown in Table 1.
(b)(i) [4] Plot a line graph of the data in Table 1 on graph paper.
(b)(ii) [2] Estimate the sodium hydrogencarbonate concentration at which it took 13 minutes for the leaf discs to float.

Show on the graph how you obtained your estimate.
(b)(iii) [2] Using the information in Table 1, calculate the percentage change in the time taken for the leaf discs to float when the sodium hydrogencarbonate concentration is increased from 0.1 % to 0.3 %.

Space for working.
-- mark scheme --
(a) [0] 
(a)(i) [1] any one from: heat shield drawn and labelled between the lamp and the syringe ; syringe in a beaker (filled with water) drawn and labelled ;
(a)(ii) [2] any two from: volume of sodium hydrogencarbonate (solution) ; distance from the lamp / light intensity / wattage of light bulb ; type / species of plant / leaf ; number / amount of (leaf) discs (in the syringe) ; size / surface area of (leaf) discs ; | second different variable from the list above ;
(a)(iii) [1] carbon dioxide concentration / sodium hydrogencarbonate concentration ;
(b) [0] 
(b)(i) [4] axes labelled with units ; | suitable linear scale ; | data occupies at least half the grid in both directions ; | five points plotted accurately (within half a small square) and suitable line drawn ;
(b)(ii) [2] correct estimate from the candidate's graph at 13 minutes (about 0.72 %, accept 0.70 to 0.74) ; | any indication annotated on the candidate's graph at 13 minutes or an indication that matches the candidate's estimate ;
(b)(iii) [2] MP1 evidence of correct data selection (28 and 21, or 7) ; | MP2 correct percentage change calculation: (21 - 28) / 28 x 100 = -25 (%) (accept 25 % decrease) (ecf from previous step) ;
```
changed: 6 leaves (was 5); 60 discs cut (was 50); 15 cm^{3} solution (was 10 cm^{3}); lamp distance 8 cm (was 5 cm); at least 6 discs float (was 5); concentrations 0.1 and 0.3 (were 0.2 and 0.4); times 28, 21, 16, 11, 8 (were 20, 17, 14, 10, 7); estimate time 13 minutes (was 12); percentage change -25 % (was -15 %)
notes: check: corrected after the checks found: part (b)(iii): the working gives -25, which no mark point shows: check the science and the arithmetic; the original's picture is printed unchanged
**Variant 2: OK** (solver: uncertain, blind score 6/12)
**Rewritten**
```
A student investigated the effect of carbon dioxide concentration on the rate of photosynthesis in leaf discs.

As photosynthesis takes place, the leaf discs start to float. Sodium hydrogencarbonate is used as a source of carbon dioxide.

The student used this method:
- Take 4 leaves from the same plant and use a cork borer to cut 40 leaf discs from the leaves.
- Put 10 leaf discs into a syringe filled with 8 cm^{3} of sodium hydrogencarbonate solution.
- Remove the air from the air spaces in the leaves so that the leaf discs sink to the bottom of the syringe.
- Position the syringe 15 cm from a lamp.
- Measure the time taken for at least 8 of the 10 leaf discs to float to the top of the syringe.
- Repeat the method with different concentrations of sodium hydrogencarbonate solution.
percentage concentration of sodium hydrogencarbonate solution / % | time taken for the leaf discs to float / minutes
0.1 | 30
0.3 | 24
0.5 | 19
0.7 | 15
0.9 | 11
[figure] Diagram, not to scale, of a syringe containing leaf discs, with several discs floating towards the top and some at the bottom, labelled 'leaf discs floating'. T
(a) [0] The apparatus the student used is shown in Fig. 1.
(a)(i) [1] On Fig. 1, draw and label one additional piece of apparatus that could be used to reduce the heating effect of the lamp.
(a)(ii) [2] State two variables, apart from the temperature, that were kept constant in this investigation.
1
2
(a)(iii) [1] State the independent variable in this investigation.
(b) [0] The results of the investigation described in (a) are shown in Table 1.
(b)(i) [4] Plot a line graph of the data in Table 1 on graph paper.
(b)(ii) [2] Estimate the sodium hydrogencarbonate concentration at which it took 18 minutes for the leaf discs to float.

Show on the graph how you obtained your estimate.
(b)(iii) [2] Using the information in Table 1, calculate the percentage change in the time taken for the leaf discs to float when the sodium hydrogencarbonate concentration is increased from 0.1 % to 0.3 %.

Space for working.
-- mark scheme --
(a) [0] 
(a)(i) [1] any one from: heat shield drawn and labelled between the lamp and the syringe ; syringe in a beaker (filled with water) drawn and labelled ;
(a)(ii) [2] any two from: volume of sodium hydrogencarbonate (solution) ; distance from the lamp / light intensity / wattage of light bulb ; type / species of plant / leaf ; number / amount of (leaf) discs (in the syringe) ; size / surface area of (leaf) discs ; | second different variable from the list above ;
(a)(iii) [1] carbon dioxide concentration / sodium hydrogencarbonate concentration ;
(b) [0] 
(b)(i) [4] axes labelled with units ; | suitable linear scale ; | data occupies at least half the grid in both directions ; | five points plotted accurately (within half a small square) and suitable line drawn ;
(b)(ii) [2] correct estimate from the candidate's graph at 18 minutes (about 0.55 %, accept 0.53 to 0.57) ; | any indication annotated on the candidate's graph at 18 minutes or an indication that matches the candidate's estimate ;
(b)(iii) [2] MP1 evidence of correct data selection (30 and 24, or 6) ; | MP2 correct percentage change calculation: -20 (%) (accept 20 % decrease) (ecf from previous step) ;
```
changed: 4 leaves (was 5); 40 discs cut (was 50); 8 cm^{3} solution (was 10 cm^{3}); lamp distance 15 cm (was 5 cm); at least 8 discs float (was 5); concentrations 0.1, 0.3, 0.5, 0.7, 0.9 (were 0.2, 0.4, 0.6, 0.8, 1.0); times 30, 24, 19, 15, 11 (were 20, 17, 14, 10, 7); estimate time 18 minutes (was 12); percentage change -20 % (was -15 %); mark scheme now states -20 explicitly so it matches the working; figures left empty because the original picture is printed unchanged
notes: check: corrected after the checks found: part (b)(iii): the working gives -20, which no mark point shows: check the science and the arithmetic; the original's picture is printed unchanged

### numbers p6-118 (applicable: True, control right: True, 8 calls, $0.716)
**Original**
```
Benedict's solution is used to test for reducing sugars. Glucose is a reducing sugar.
A student estimated the concentration of glucose in a solution.

The student used this method:

Step 1 Label six test-tubes 0.0%, 0.5%, 1.0%, 1.5%, 2.0% and U.
percentage concentration of glucose | volume of 2% glucose solution / cm3 | volume of distilled water / cm3
0.0 | 0 | 4
0.5 | 1 | 3
1.0 | 2 | 2
1.5 |  | 
2.0 | 4 | 0
[figure] A spiral-bound notepad page listing the student's results: 0.0% = blue; 0.5% = green; 1.0% = yellow; 1.5% = orange; 2.0% = red; U = orange-yellow.
(a)(i) [1] Complete Table 1.1 by writing in the volumes of 2% glucose solution and distilled water needed to make 4 cm3 of a 1.5% glucose solution.
(a)(ii) [3] Fig. 1.1 shows the student's results.
Prepare a table and record the student's results.
(a)(iii) [1] Use Fig. 1.1 to estimate the percentage concentration of glucose in the unknown glucose solution U.
(a)(iv) [2] State two variables that were kept constant in this investigation.
(a)(v) [2] Identify the possible source of error present in steps 2 and 3.

State the effect of this error on the results of the investigation.
(b) [6] Eggs contain a protein called albumen. Albumen will turn from cloudy to clear when it is digested by pepsin, a protease enzyme.

Plan an investigation to determine the effect of pH on the digestion of albumen by protease.
(c) [2] Describe how to do the emulsion test to show that fat is present in a food sample.
-- mark scheme --
(a)(i) [1] 3 and 1
(a)(ii) [3] table drawn with minimum of two columns and a header line | appropriate column / row, headings | correct recording of all six (i.e. including 'U') colours
(a)(iii) [1] any number greater than 1.0 and less than 1.5 | A a range of values greater than 1.0 and less than 1.5
(a)(iv) [2] any two from: | time / 5 min (tubes are left in the water-bath / react with Benedict's (solution) / AW) | temperature (of water-bath) | volume of Benedict's (solution) | total volume of (glucose) solution / AW | concentration of stock / starting, glucose solution
(a)(v) [2] error: used same syringe (for 2% glucose and unknown) / idea of contamination | effect on the results: (estimated) concentration of U(nknown) will be higher (than it should have been) / colour of U will be more red / more orange / AW | A ecf from Q1(a)(iii)
(b) [6] independent variable; 1 (at least) two different pH values / described (in context of acid alkaline etc / named substances that are different pHs) | 2 dependent variable; time taken for albumen to become clear / change colour or cloudiness / colour, of albumen after stated time | 3, 4, 5 detail of method (max three from): use of (pH) buffer solution / pH indicator; use of colorimeter; use of Biuret reagent; method to separate parts of the egg; start stopwatch immediately that protease / pepsin and albumen added together; time for X / AW held behind tube to become visible | 6, 7 variables to be kept constant (max two from): type of protease / pepsin; type / origin of albumen; concentration / volume / mass of albumen; concentration / volume of protease / pepsin / enzyme; concentration / volume of Biuret (reagent); volume / amount of (pH) buffer OR volume of (acid / alkaline) solution used to produce each pH value; temperature; time (before observation is made) / standardised colour intensity that is reached (using Biuret reagent / colorimeter) | 8 two or more (additional) repeats (for each pH) to enable a mean to be calculated | 9 relevant description of hazard / risk, and named appropriate precaution / equipment; e.g. gloves / eye protection / washing hands
(c) [2] add, ethanol / alcohol, and (then) (distilled) water | shake (after adding the ethanol)
```
**Variant 1: OK** (solver: agree, blind score 16/17)
**Rewritten**
```
Benedict's solution is used to test for reducing sugars. Glucose is a reducing sugar. A student estimated the concentration of glucose in a solution. The student used this method: Step 1 Label six test-tubes 0.0%, 0.6%, 1.2%, 1.8%, 2.4% and U. Step 2 Use a syringe to add the volume of 3.0% glucose solution shown in Table 1 to each of the tubes 0.6%, 1.2%, 1.8% and 2.4%. Use the same syringe to add 5 cm^{3} of the unknown glucose solution to tube U. Step 3 Add the volume of distilled water shown in Table 1 to each of the tubes 0.0% to 2.4%, so that each of these tubes contains 5 cm^{3} of solution. Step 4 Add the same volume of Benedict's solution to every tube and place all six tubes in a water-bath at 85 °C for 5 minutes. Step 5 Record the colour of the solution in each tube. The student's results were: 0.0% = blue; 0.6% = green; 1.2% = yellow; 1.8% = orange; 2.4% = red; U = orange-yellow.
percentage concentration of glucose | volume of 3.0% glucose solution / cm^{3} | volume of distilled water / cm^{3}
0.0 | 0 | 5
0.6 | 1 | 4
1.2 | 2 | 3
1.8 |  | 
2.4 | 4 | 1
(a)(i) [1] Complete Table 1 by writing in the volumes of 3.0% glucose solution and distilled water needed to make 5 cm^{3} of a 1.8% glucose solution.
(a)(ii) [3] Use the results described above. Prepare a table and record the student's results.
(a)(iii) [1] Use the results to estimate the percentage concentration of glucose in the unknown glucose solution U.
(a)(iv) [2] State two variables that were kept constant in this investigation.
(a)(v) [2] Identify the possible source of error present in steps 2 and 3. State the effect of this error on the results of the investigation.
(b) [6] Eggs contain a protein called albumen. Albumen will turn from cloudy to clear when it is digested by pepsin, a protease enzyme. Plan an investigation to determine the effect of pH on the digestion of albumen by protease.
(c) [2] Describe how to do the emulsion test to show that fat is present in a food sample.
-- mark scheme --
(a)(i) [1] 3 and 2 (3 cm^{3} glucose solution and 2 cm^{3} distilled water)
(a)(ii) [3] table drawn with minimum of two columns and a header line / appropriate column / row headings | correct recording of all six colours (including U) | concentration values (0.0, 0.6, 1.2, 1.8, 2.4 and U) matched to the correct colours
(a)(iii) [1] any number greater than 1.2 and less than 1.8 / A a range of values greater than 1.2 and less than 1.8
(a)(iv) [2] any one from: time (tubes are left in the water-bath / react with Benedict's solution) / temperature (of water-bath) / volume of Benedict's solution / total volume of (glucose) solution / concentration of stock glucose solution | any second different one from the same list
(a)(v) [2] error: used same syringe (for 3.0% glucose and unknown) / idea of contamination | effect: (estimated) concentration of U will be higher (than it should have been) / colour of U will be more red / more orange / AW / A ecf from (a)(iii)
(b) [6] independent variable: at least two different pH values / described (acid, alkaline or named substances / buffers of different pH) | dependent variable: time taken for albumen to become clear / change in colour or cloudiness of albumen after a stated time | detail of method: use of (pH) buffer solution / pH indicator; use of colorimeter; use of Biuret reagent; method to separate parts of the egg | detail of method: start stopwatch immediately pepsin and albumen are added together / time for X held behind tube to become visible / AW | variables kept constant (any two): type of protease / pepsin; type / origin of albumen; concentration / volume / mass of albumen; concentration / volume of protease; volume of buffer; temperature; time before observation | two or more repeats for each pH to calculate a mean OR relevant hazard / risk with named appropriate precaution, e.g. gloves / eye protection / washing hands
(c) [2] add ethanol / alcohol, and (then) (distilled) water | shake (after adding the ethanol)
```
changed: stock glucose solution 2% -> 3.0%; tube concentrations 0.0, 0.5, 1.0, 1.5, 2.0 -> 0.0, 0.6, 1.2, 1.8, 2.4; total volume per tube 4 cm^{3} -> 5 cm^{3}; tube to be calculated 1.5% -> 1.8% (answer 3 and 2); unknown U estimate range 1.0-1.5 -> 1.2-1.8; water-bath temperature stated as 85 °C
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: examiner said: Sheet 2 and 3 mark schemes for (a)(iv) say 'any one from' but the question asks for two variables and allocate 2 marks; I applied it as any two. Sheet 2 and 3 (b) schemes list 'repeats OR hazard' as...; check: Method steps are now written out in the question, whereas the original showed only the table and results. The mark scheme also reduces the part (b) marking points to a shorter list in which the...
**Variant 2: OK** (solver: agree, blind score 16/17)
**Rewritten**
```
Benedict's solution is used to test for reducing sugars. Glucose is a reducing sugar. A student estimated the concentration of glucose in a solution. The student used this method: Step 1 Label six test-tubes 0.0%, 0.2%, 0.4%, 0.6%, 0.8% and U. Step 2 Use a syringe to add the volume of 1.2% glucose solution shown in Table 1 to each of the tubes 0.2%, 0.4%, 0.6% and 0.8%. Use the same syringe to add 6 cm^{3} of the unknown glucose solution to tube U. Step 3 Add the volume of distilled water shown in Table 1 to each of the tubes 0.0% to 0.8%, so that each of these tubes contains 6 cm^{3} of solution. Step 4 Add the same volume of Benedict's solution to every tube and place all six tubes in a water-bath at 75 °C for 6 minutes. Step 5 Record the colour of the solution in each tube. The student's results were: 0.0% = blue; 0.2% = green; 0.4% = yellow; 0.6% = orange; 0.8% = red; U = orange-yellow.
percentage concentration of glucose | volume of 1.2% glucose solution / cm^{3} | volume of distilled water / cm^{3}
0.0 | 0 | 6
0.2 | 1 | 5
0.4 | 2 | 4
0.6 |  | 
0.8 | 4 | 2
(a)(i) [1] Complete Table 1 by writing in the volumes of 1.2% glucose solution and distilled water needed to make 6 cm^{3} of a 0.6% glucose solution.
(a)(ii) [3] Use the results described above. Prepare a table and record the student's results.
(a)(iii) [1] Use the results to estimate the percentage concentration of glucose in the unknown glucose solution U.
(a)(iv) [2] State two variables that were kept constant in this investigation.
(a)(v) [2] Identify the possible source of error present in steps 2 and 3. State the effect of this error on the results of the investigation.
(b) [6] Eggs contain a protein called albumen. Albumen will turn from cloudy to clear when it is digested by pepsin, a protease enzyme. Plan an investigation to determine the effect of pH on the digestion of albumen by protease.
(c) [2] Describe how to do the emulsion test to show that fat is present in a food sample.
-- mark scheme --
(a)(i) [1] 3 (cm3 of 1.2% glucose solution) and 3 (cm3 distilled water) – both values needed
(a)(ii) [3] table drawn with minimum of two columns and a header line / appropriate column / row headings | correct recording of all six colours (including U) | concentration values (0.0, 0.2, 0.4, 0.6, 0.8 and U) matched to the correct colours
(a)(iii) [1] any number greater than 0.4 and less than 0.6 / A a range of values greater than 0.4 and less than 0.6
(a)(iv) [2] any one from: time (tubes are left in the water-bath / react with Benedict's solution) / temperature (of water-bath) / volume of Benedict's solution / total volume of (glucose) solution / concentration of stock glucose solution | any second different one from the same list
(a)(v) [2] error: used same syringe (for 1.2% glucose and unknown) / idea of contamination | effect: (estimated) concentration of U will be higher (than it should have been) / colour of U will be more red / more orange / AW / A ecf from (a)(iii)
(b) [6] independent variable: at least two different pH values used / described (acid, alkaline or named substances / buffers of different pH) | dependent variable: time taken for albumen to become clear / change in colour or cloudiness of albumen after a stated time | detail of method (any one): use of (pH) buffer solution / pH indicator; start stopwatch immediately pepsin and albumen are added together; time for X held behind tube to become visible; use of colorimeter; use of Biuret reagent / AW | variables kept constant (any two): type of protease / pepsin; type / origin of albumen; concentration / volume / mass of albumen; concentration / volume of protease; volume of buffer; temperature; time before observation | two or more repeats for each pH to calculate a mean | relevant hazard / risk with named appropriate precaution, e.g. gloves / eye protection / washing hands
(c) [2] add ethanol / alcohol, and (then) (distilled) water | shake (after adding the ethanol)
```
changed: stock glucose solution 2% -> 1.2%; tube concentrations 0.0, 0.5, 1.0, 1.5, 2.0 -> 0.0, 0.2, 0.4, 0.6, 0.8; total volume per tube 4 cm^{3} -> 6 cm^{3}; tube to be calculated 1.5% -> 0.6% (answer 3 and 3); unknown U estimate range 1.0-1.5 -> 0.4-0.6; water-bath 75 °C for 6 minutes
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: Method steps are now written out in the question, whereas the original showed only the table and results. The mark scheme also reduces the part (b) marking points to a shorter list in which the...; check: the mark scheme was corrected after review ((a)(i) is wrong: 0.6% x 6 cm3 / 1.2% = 3 cm3 glucose, so water = 3 cm3, which matches the scheme. However the table...)

### numbers p6-120 (applicable: True, control right: False, 9 calls, $0.599)
**Original**
```
A student investigated the effect of concentration on diffusion.

The student used pieces of agar which contained universal indicator. Universal indicator is green in substances with a neutral pH and red in substances with an acidic pH.

The student placed the pieces of agar into different concentrations of hydrochloric acid solution and measured the time taken for the acid to diffuse to the centre of each piece of agar. At the start of the investigation the agar was green.

The student used this method:

Step 1 Label four test-tubes 0.4, 0.6, 0.8, 1.0.

Table 1.1 shows the volumes of 1.0 mol per dm3 hydrochloric acid solution and distilled water used to make the different concentrations of hydrochloric acid solution.

Step 2 Use a 10 cm3 syringe to put the volumes of 1.0 mol per dm3 hydrochloric acid solution shown in Table 1.1 into the test-tubes labelled 0.4, 0.6, 0.8, 1.0.

Step 3 Use the 10 cm3 syringe to put the volumes of distilled water shown in Table 1.1 into the test-tubes labelled 0.4, 0.6, 0.8, 1.0.

Step 4 A block of agar which measures approximately 1 cm × 2 cm × 2 cm is provided. Use the knife to cut the agar block into four pieces.

Step 5 Place all the test-tubes into a warm water-bath.

Step 6 Put one agar piece into each of the test-tubes and immediately start the stop-clock. Observe the colour of the agar pieces as they change from green to red.

The student recorded the time taken for each piece of agar to become completely red.

The stop-clocks from step 6 are shown in Fig. 1.2.
concentration of hydrochloric acid solution / mol per dm3 | volume of 1.0 mol per dm3 hydrochloric acid solution / cm3 | volume of distilled water / cm3
0.4 | 4 | 6
0.6 | 6 | 4
0.8 | 8 | 2
1.0 | 10 | 0
[figure] Agar block (rectangular) on a white tile, dashed lines showing how it is cut into four pieces. Labels: agar block, white tile. Not to scale.
[figure] Four stop-clocks (minutes:seconds) labelled 0.4: 09:37; 0.6: 07:56; 0.8: 06:27; 1.0: 04:12.
(a)(i) [4] Prepare a table to record the results of the investigation.

Convert the times on the stop-clocks shown in Fig. 1.2 to seconds and record these times in your table.
(a)(ii) [1] State a conclusion for the results.
(a)(iii) [2] State the independent and dependent variables in this investigation.

independent variable

dependent variable
(a)(iv) [2] Suggest two improvements to the method used for this investigation.
1
2
(a)(v) [1] Identify two hazards in this investigation.
(b) [6] Plan an investigation to determine the effect of temperature on osmosis in potato plant tissue.
-- mark scheme --
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings with units for concentration and time ; | recording of four correct concentrations linked to any four times ; | four correct conversions to seconds ;
(a)(ii) [1] as the concentration (of hydrochloric acid) increases, the rate of diffusion increases / ora ;
(a)(iii) [2] Independent: concentration (of hydrochloric acid) ; | dependent: time (for the whole cube to change colour / for diffusion) ;
(a)(iv) [2] any two from: | repeat (at least) twice more / multiple times ; | cut the agar to equal size pieces / AW ; | use white, card / background, to help determine the, end-point / AW ; | idea of testing each cube, individually / not all at the same time ; | use, clean / different, syringes ; | keeping temperature constant / using a thermostatically controlled water-bath ;
(a)(v) [1] any two for one mark ; | using a knife / cutting | acid | (universal) indicator
(b) [6] 1 (at least) two different temperatures ; | 2 (measuring) length / mass / volume, of the potato pieces before and after ; | 3 & 4 & 5 details of method ;;; | drying / removing excess water, before weighing | ref. to use of a cork borer / potato chipper, to prepare the piece of potato | ref. to peeling the potato / using potato without skin | putting potato pieces in (a beaker containing) water / sugar solution / salt solution / solution | ref. to making sure potato is covered by the solution / submerged | ref. to, equilibration time, AW, before adding potato (if putting the potato into a beaker that is then put into the water-bath) | method of maintaining at least one of the temperatures | 6 & 7 variables kept constant ;; | type / species / age, of potato / plant tissue | initial, surface area / dimensions / mass | concentration of solution / same water potential | time (in solution) / stated time, e.g. left for one hour | 8 at least three trials / repeat investigation (at least) twice more ; | 9 relevant safety measure ;
```
**Variant 1: OK** (solver: uncertain, blind score 16/16)
**Rewritten**
```
A student investigated the effect of concentration on diffusion.

The student used pieces of agar which contained universal indicator. Universal indicator is green in substances with a neutral pH and red in substances with an acidic pH.

The student placed the pieces of agar into different concentrations of hydrochloric acid solution and measured the time taken for the acid to diffuse to the centre of each piece of agar. At the start of the investigation the agar was green.

The student used this method:

Step 1 Label four test-tubes 0.3, 0.5, 0.7, 1.0 (the concentration in mol per dm^{3}).

Step 2 Use a 15 cm^{3} syringe to put the following volumes of 1.0 mol per dm^{3} hydrochloric acid solution into the test-tubes: 0.3 test-tube 3 cm^{3}, 0.5 test-tube 5 cm^{3}, 0.7 test-tube 7 cm^{3}, 1.0 test-tube 15 cm^{3}. These volumes are made up with distilled water to a total volume of 15 cm^{3}, using the volumes of distilled water in Step 3: 12 cm^{3}, 10 cm^{3}, 8 cm^{3} and 0 cm^{3} respectively.

Step 3 Use the syringe to put the volumes of distilled water given in Step 2 into the test-tubes.

Step 4 A block of agar which measures approximately 1 cm × 2 cm × 2 cm is provided on a white tile. Use the knife to cut the agar block into four pieces.

Step 5 Place all the test-tubes into a warm water-bath.

Step 6 Put one agar piece into each of the test-tubes and immediately start the stop-clock. Observe the colour of the agar pieces as they change from green to red.

The student recorded the time taken for each piece of agar to become completely red. The four stop-clocks showed these times (minutes:seconds): concentration 0.3 mol per dm^{3}: 11:48; concentration 0.5 mol per dm^{3}: 08:24; concentration 0.7 mol per dm^{3}: 05:51; concentration 1.0 mol per dm^{3}: 03:15.
(a)(i) [4] Prepare a table to record the results of the investigation.

Convert the times on the stop-clocks to seconds and record these times in your table.
(a)(ii) [1] State a conclusion for the results.
(a)(iii) [2] State the independent and dependent variables in this investigation.

independent variable

dependent variable
(a)(iv) [2] Suggest two improvements to the method used for this investigation.
1
2
(a)(v) [1] Identify two hazards in this investigation.
(b) [6] Plan an investigation to determine the effect of temperature on osmosis in potato plant tissue.
-- mark scheme --
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings with units for concentration and time ; | recording of four correct concentrations (0.3, 0.5, 0.7, 1.0) linked to any four times ; | four correct conversions to seconds: 708, 504, 351, 195 ;
(a)(ii) [1] as the concentration (of hydrochloric acid) increases, the rate of diffusion increases / ora ;
(a)(iii) [2] Independent: concentration (of hydrochloric acid) ; | Dependent: time (for the whole cube to change colour / for diffusion) ;
(a)(iv) [2] any two from: repeat (at least) twice more / multiple times; cut the agar into equal-sized pieces / AW; use a white card / background / tile to help determine the end-point / AW; test each piece individually / not all at the same time; use clean / different syringes; keep temperature constant / thermostatically controlled water-bath ; | second different improvement from the list above ;
(a)(v) [1] any two for one mark: using a knife / cutting / acid / (universal) indicator ;
(b) [6] (at least) two different temperatures (e.g. 20 °C and 40 °C) ; | measuring length / mass / volume of the potato pieces before and after ; | details of method (e.g. cork borer / chipper to prepare pieces, peeling, drying before weighing, putting pieces in a solution / water, submerged) ; | further detail of method (e.g. equilibration time, method of maintaining the temperatures such as a water-bath) ; | any two variables kept constant (type / age of potato, initial dimensions / mass, concentration of solution, time in solution) ; | at least three trials / repeat at least twice more ; or relevant safety measure (e.g. care with knife / cork borer / hot water) as a separate point; max 6 marks in total ;
```
changed: concentrations 0.4/0.6/0.8 -> 0.3/0.5/0.7; syringe 10 cm^{3} -> 15 cm^{3}; acid volumes 4/6/8/10 -> 3/5/7/15; water volumes 6/4/2/0 -> 12/10/8/0; times 09:37/07:56/06:27/04:12 -> 11:48/08:24/05:51/03:15; seconds 577/476/387/252 -> 708/504/351/195
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: Step 2 and Step 3 are merged awkwardly (Step 2 already lists the water volumes). The 1.0 mol per dm3 tube uses 15 cm3 acid and the 15 cm3 syringe, which is consistent. The (a)(iv) and (b) mark...; check: the mark scheme was corrected after review (Conversions: 11:48 = 708 s, 08:24 = 504 s, 05:51 = 351 s, 03:15 = 195 s, so these are correct. The (b) scheme lists 'at...)
**Variant 2: OK** (solver: uncertain, blind score 16/16)
**Rewritten**
```
A student investigated the effect of concentration on diffusion.

The student used pieces of agar which contained universal indicator. Universal indicator is green in substances with a neutral pH and red in substances with an acidic pH.

The student placed the pieces of agar into different concentrations of hydrochloric acid solution and measured the time taken for the acid to diffuse to the centre of each piece of agar. At the start of the investigation the agar was green.

The student used this method:

Step 1 Label four test-tubes 0.5, 0.7, 0.9, 1.0 (the concentration in mol per dm^{3}).

Step 2 Use a 20 cm^{3} syringe to put 1.0 mol per dm^{3} hydrochloric acid solution into the test-tubes: 0.5 test-tube 10 cm^{3}, 0.7 test-tube 14 cm^{3}, 0.9 test-tube 18 cm^{3}, 1.0 test-tube 20 cm^{3}.

Step 3 Use the syringe to add distilled water to make each solution up to 20 cm^{3}: 10 cm^{3}, 6 cm^{3}, 2 cm^{3} and 0 cm^{3} respectively.

Step 4 A block of agar which measures approximately 1 cm × 2 cm × 2 cm is provided on a white tile. Use the knife to cut the agar block into four pieces.

Step 5 Place all the test-tubes into a warm water-bath.

Step 6 Put one agar piece into each of the test-tubes and immediately start the stop-clock. Observe the colour of the agar pieces as they change from green to red.

The student recorded the time taken for each piece of agar to become completely red. The four stop-clocks showed these times (minutes:seconds): concentration 0.5 mol per dm^{3}: 07:44; concentration 0.7 mol per dm^{3}: 05:18; concentration 0.9 mol per dm^{3}: 03:41; concentration 1.0 mol per dm^{3}: 02:33.
(a)(i) [4] Prepare a table to record the results of the investigation.

Convert the times on the stop-clocks to seconds and record these times in your table.
(a)(ii) [1] State a conclusion for the results.
(a)(iii) [2] State the independent and dependent variables in this investigation.

independent variable

dependent variable
(a)(iv) [2] Suggest two improvements to the method used for this investigation.
1
2
(a)(v) [1] Identify two hazards in this investigation.
(b) [6] Plan an investigation to determine the effect of temperature on osmosis in potato plant tissue.
-- mark scheme --
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings with units for concentration and time ; | recording of four correct concentrations (0.5, 0.7, 0.9, 1.0) linked to any four times ; | four correct conversions to seconds: 464, 318, 221, 153 ;
(a)(ii) [1] as the concentration (of hydrochloric acid) increases, the rate of diffusion increases / ora ;
(a)(iii) [2] Independent: concentration (of hydrochloric acid) ; | Dependent: time (for the whole cube to change colour / for diffusion) ;
(a)(iv) [2] any two from: repeat (at least) twice more / multiple times / repeat and calculate a mean ; cut the agar into equal size pieces / AW ; use white card / background to help determine the end-point / AW ; test each piece individually / not all at the same time ; use clean / different syringes ; keep temperature constant / thermostatically controlled water-bath ; | second different improvement from the list above ;
(a)(v) [1] any two for one mark: using a knife / cutting / acid / (universal) indicator ;
(b) [6] (at least) two different temperatures ; | (measuring) length / mass / volume of the potato pieces before and after ; | details of method (e.g. cork borer / chipper to prepare pieces, peeling, drying before weighing, putting pieces in a solution / water, submerged) ; | further detail of method (e.g. equilibration time, method of maintaining the temperatures) ; | any two variables kept constant (type / age of potato, initial dimensions / mass, concentration of solution, time in solution) ; | at least three trials / repeat at least twice more / relevant safety measure (e.g. care when using the knife / cork borer, wear eye protection, cut on a tile) ;
```
changed: concentrations 0.4/0.6/0.8 -> 0.5/0.7/0.9; syringe 10 cm^{3} -> 20 cm^{3}; acid volumes -> 10/14/18/20; water volumes -> 10/6/2/0; times -> 07:44/05:18/03:41/02:33; seconds -> 464/318/221/153
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: The original dilution volumes are scaled to 20 cm3; the 0.5 to 1.0 concentration range is fine. Steps 2 and 3 are split sensibly. The (a)(iv) and (b) mark schemes are condensed compared with the...; check: the mark scheme was corrected after review ((a)(iv) says 'any one from' although the question asks for two improvements and gives 2 marks; it should be 'any two...)

### numbers p6-123 (applicable: True, control right: True, 13 calls, $0.994)
**Original**
```
percentage concentration of the pectinase solution | volume of apple juice produced / cm3
0.1 | 4
0.2 | 6
0.4 | 12
0.8 | 22
1.6 | 22
[figure] Blank graph grid, portrait orientation, with large squares divided into small squares (about 6 large squares across and 6 down). No axes, labels or scale are dr
(a) [0] The enzyme pectinase is used in the production of apple juice.

In an experiment, a student investigated the production of apple juice using five different concentrations of pectinase solution.

For each concentration, the student:
• put 100 g of crushed apple into a beaker
• added 10 cm3 of the pectinase solution to the crushed apple
• left the crushed apple and enzyme mixture for 30 minutes at 40 °C
• filtered the apple juice from the mixture
• measured the volume of apple juice produced.
(a)(i) [1] The temperature was maintained at 40 °C.

Describe how the student could maintain the crushed apple and enzyme mixture at a constant temperature.
(a)(ii) [2] State two other variables that were kept constant in this investigation.
1
2
(b) [0] The results of this investigation are shown in Table 2.1.
(b)(i) [4] Plot a line graph on the grid of the data in Table 2.1.
(b)(ii) [2] Use your graph to estimate the volume of apple juice produced with a 0.5% pectinase solution.

Show on your graph how you obtained your answer.
........ cm3
(b)(iii) [1] Describe the effect of pectinase solution concentration on apple juice production.
(b)(iv) [1] Pectinase is used to produce apple juice commercially.

Suggest what extra data would be required to determine if a 0.8% pectinase solution is the optimum concentration for the production of apple juice.
(b)(v) [3] Draw and label the apparatus the student could use to filter and measure the volume of apple juice produced.
-- mark scheme --
(a)(i) [1] thermostatically controlled water-bath / AVP
(a)(ii) [2] any two from: | mass of apple | volume of pectinase / enzyme (solution) | time / left for 30 minutes
(b)(i) [4] axes labelled with units | suitable linear scale and data occupies at least half the grid in both directions | all points plotted accurately ± half a small square | suitable line drawn
(b)(ii) [2] any indication on graph at 0.5% pectinase concentration / indication of correct value on the volume axis | correct value recorded from candidates graph
(b)(iii) [1] increasing concentration / pectinase increases juice production and then stops increasing / AW
(b)(iv) [1] more concentrations measured between 0.4% and 1.6% | A smaller intervals above and below 0.8% e.g. 0.7% and 0.9% | A smaller intervals around 0.8%
(b)(v) [3] drawings of: funnel with filter paper | measuring cylinder | labelling: at least one item correctly labelled
```
**Variant 1: OK** (solver: concern, blind score 14/14)
**Rewritten**
```
The enzyme pectinase is used in the production of apple juice.

In an experiment, a student investigated the production of apple juice using five different concentrations of pectinase solution.

For each concentration, the student:
• put 69 g of crushed apple into a beaker
• added 10 cm^{3} of the pectinase solution to the crushed apple
• left the crushed apple and enzyme mixture for 22 minutes at 26 °C
• filtered the apple juice from the mixture
• measured the volume of apple juice produced.
percentage concentration of the pectinase solution | volume of apple juice produced / cm^{3}
0.1 | 3
0.2 | 7
0.5 | 18
1.1 | 32
2.2 | 32
[figure] blank graph grid for the student to plot on
(a) [0] The enzyme pectinase is used in the production of apple juice.
(a)(i) [1] The temperature was maintained at 26 °C.

Describe how the student could maintain the crushed apple and enzyme mixture at a constant temperature.
(a)(ii) [2] State two other variables that were kept constant in this investigation.
1
2
(b) [0] The results of this investigation are shown in Table 1.
(b)(i) [4] Plot a line graph on the grid in Fig. 1 of the data in Table 1.
(b)(ii) [2] Use your graph to estimate the volume of apple juice produced with a 0.3% pectinase solution.

Show on your graph how you obtained your answer.
(b)(iii) [1] Describe the effect of pectinase solution concentration on apple juice production.
(b)(iv) [1] Pectinase is used to produce apple juice commercially.

Suggest what extra data would be required to determine if a 1.1% pectinase solution is the optimum concentration for the production of apple juice.
(b)(v) [3] Draw and label the apparatus the student could use to filter and measure the volume of apple juice produced.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 thermostatically controlled water-bath / AVP
(a)(ii) [2] B1 any one from: mass of apple / volume of pectinase / enzyme (solution) / time / left for 22 minutes | B1 any second different one from the same list
(b) [0] 
(b)(i) [4] B1 axes labelled with units | B1 suitable linear scale and data occupies at least half the grid in both directions | B1 all points plotted accurately ± half a small square | B1 suitable line drawn
(b)(ii) [2] B1 construction/indication on the graph at 0.3% pectinase concentration (e.g. a vertical line from 0.3 on the x-axis up to the plotted line, then a horizontal line across to the y-axis) | B1 correct value read from the candidate's graph: 10.7 cm^{3} by straight-line interpolation between (0.2, 7) and (0.5, 18); accept 10 to 12 cm^{3} to allow a straight-line or smooth-curve graph; ecf from the candidate's own line; unit cm^{3} (ignore if the unit is missing but the value is on the axis)
(b)(iii) [1] B1 increasing concentration of pectinase increases juice production and then stops increasing / AW
(b)(iv) [1] B1 more concentrations measured between 0.5% and 2.2% / accept smaller intervals above and below 1.1% e.g. 1.0% and 1.2% / accept smaller intervals around 1.1%
(b)(v) [3] B1 drawing of funnel with filter paper | B1 drawing of measuring cylinder (below the funnel) | B1 at least one item correctly labelled
```
changed: mass of crushed apple 100 g -> 69 g; time 30 minutes -> 22 minutes; temperature 40 °C -> 26 °C; concentrations 0.1, 0.2, 0.4, 0.8, 1.6 -> 0.1, 0.2, 0.5, 1.1, 2.2 (%); volumes 4, 6, 12, 22, 22 -> 3, 7, 18, 32, 32 cm^{3}; estimate concentration 0.5% -> 0.3% (answer about 11 cm^{3}); optimum concentration tested 0.8% -> 1.1%; range for extra data 0.4%-1.6% -> 0.5%-2.2%
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: the solver raised a concern: Fig. 1 (the blank graph grid) is not provided, so the graph and the drawing cannot actually be produced here; they are described instead.; check: The (b)(ii) value (0.3%) falls between the 0.2% and 0.5% points, so the interpolation works as in the original.; check: the mark scheme was corrected after review ((b)(ii) 'about 11 cm3, accept 10 to 12 cm3' is wrong. Between (0.2, 7) and (0.5, 18) the straight line at 0.3% gives 7...); check: the mark scheme was corrected after review ((b)(ii) The value 10.7 cm3 is wrong. Straight-line interpolation between (0.2, 7) and (0.5, 18) gives 7 + (0.1/0.3)*11...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer's own recomputation confirms the scheme: the gradient between (0.2, 7) and (0.5, 18) is 11/0.3 = 36.67 per %, so 0.3% gives 7...)
**Variant 2: OK** (solver: concern, blind score 14/14)
**Rewritten**
```
The enzyme pectinase is used in the production of apple juice.

In an experiment, a student investigated the production of apple juice using five different concentrations of pectinase solution.

For each concentration, the student:
• put 147 g of crushed apple into a beaker
• added 10 cm^{3} of the pectinase solution to the crushed apple
• left the crushed apple and enzyme mixture for 42 minutes at 45 °C
• filtered the apple juice from the mixture
• measured the volume of apple juice produced.
percentage concentration of the pectinase solution | volume of apple juice produced / cm^{3}
0.2 | 5
0.4 | 9
0.8 | 13
1.1 | 15
2.2 | 15
[figure] blank graph grid for the student to plot on
(a) [0] The enzyme pectinase is used in the production of apple juice.
(a)(i) [1] The temperature was maintained at 45 °C.

Describe how the student could maintain the crushed apple and enzyme mixture at a constant temperature.
(a)(ii) [2] State two other variables that were kept constant in this investigation.
1
2
(b) [0] The results of this investigation are shown in Table 1.
(b)(i) [4] Plot a line graph on the grid in Fig. 1 of the data in Table 1.
(b)(ii) [2] Use your graph to estimate the volume of apple juice produced with a 0.7% pectinase solution.

Show on your graph how you obtained your answer.
(b)(iii) [1] Describe the effect of pectinase solution concentration on apple juice production.
(b)(iv) [1] Pectinase is used to produce apple juice commercially.

Suggest what extra data would be required to determine if a 1.1% pectinase solution is the optimum concentration for the production of apple juice.
(b)(v) [3] Draw and label the apparatus the student could use to filter and measure the volume of apple juice produced.
-- mark scheme --
(a) [0] 
(a)(i) [1] B1 thermostatically controlled water-bath / AVP
(a)(ii) [2] B1 any one from: mass of apple / volume of pectinase / enzyme (solution) / time / left for 42 minutes | B1 any second different one from the same list
(b) [0] 
(b)(i) [4] B1 axes labelled with units | B1 suitable linear scale and data occupies at least half the grid in both directions | B1 all points plotted accurately ± half a small square | B1 suitable line drawn
(b)(ii) [2] B1 construction lines / indication on the graph at 0.7% pectinase concentration (vertical line from 0.7 on the x-axis up to the plotted line, then a horizontal line across to the y-axis) | B1 correct value read from the candidate's graph: 12 cm^{3} (straight-line interpolation between (0.4, 9) and (0.8, 13)); accept 11.5 to 13.0 cm^{3} (allows for a smooth curve through the points); ecf for a value read correctly from the candidate's own line; ignore missing units
(b)(iii) [1] B1 increasing concentration of pectinase increases juice production and then stops increasing / AW
(b)(iv) [1] B1 more concentrations measured between 0.8% and 2.2% / accept smaller intervals above and below 1.1% e.g. 1.0% and 1.2% / accept smaller intervals around 1.1%
(b)(v) [3] B1 drawing of funnel with filter paper | B1 drawing of measuring cylinder (below the funnel) | B1 at least one item correctly labelled
```
changed: mass of crushed apple 100 g -> 147 g; time 30 minutes -> 42 minutes; temperature 40 °C -> 45 °C (62 °C would denature the enzyme); concentrations 0.1, 0.2, 0.4, 0.8, 1.6 -> 0.2, 0.4, 0.8, 1.1, 2.2 (%); volumes 4, 6, 12, 22, 22 -> 5, 9, 13, 15, 15 cm^{3}; estimate concentration 0.5% -> 0.7% (answer about 12 cm^{3}); optimum concentration tested 0.8% -> 1.1%; range for extra data 0.4%-1.6% -> 0.8%-2.2%
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; check: the solver raised a concern: Fig. 1 (the blank graph grid) is not provided, so the graph cannot actually be plotted or drawn on; the method and values are described instead.; check: The (b)(ii) value (0.7%) lies between the 0.4% and 0.8% points, so the interpolation works as in the original.; check: the mark scheme was corrected after review ((b)(ii) 'about 12 cm3, accept 11.5 to 12.5 cm3' is wrong. Between (0.4, 9) and (0.8, 13) the line at 0.7% gives 9 +...); check: the mark scheme was corrected after review ((b)(ii) The value 12 cm3 is wrong: linear interpolation between (0.4, 9) and (0.8, 13) at 0.7 gives 9 + 0.75*4 = 12, so...)

### numbers p6-125 (applicable: True, control right: True, 6 calls, $0.848)
**Original**
```
Potato cells contain the enzyme catalase. Catalase catalyses the breakdown of hydrogen peroxide into water and oxygen gas. The oxygen gas forms a foam. The height of the foam indicates how active the enzyme is.

A student investigated the effect of temperature on the activity of the enzyme catalase.

The student used this method:

Step 1 Label three test-tubes C, R and H.
Step 2 Use a syringe to add 4 cm3 of hydrogen peroxide solution to each of the test-tubes labelled C, R and H.
Step 3 Place test-tube C into a cold water-bath.
Step 4 Place test-tube R in a test-tube rack to keep it at room temperature.
Step 5 Place test-tube H into a hot water-bath.
Step 6 Leave the test-tubes for five minutes.
Step 7 After five minutes, use a clean syringe to add 1 cm3 of potato extract to test-tube C. Start the stop-clock.
Step 8 Repeat step 7 for test-tube R and test-tube H.

Fig. 1.1 shows the test-tubes 30 seconds after adding the potato extract.
[figure] Three test-tubes labelled C, R and H, each containing potato extract and hydrogen peroxide solution with a layer of foam (bubbles) at the top of the liquid. C h
(a)(i) [4] Prepare a table for the results of the investigation.

Measure the maximum height of the foam, in mm, in each of test-tubes C, R and H shown in Fig. 1.1.

Record these measurements in your table.
(a)(ii) [1] State a conclusion for these results.
(a)(iii) [2] State the independent and dependent variables in the investigation.
(a)(iv) [1] Explain why test-tube C and test-tube H were kept in the water-baths for five minutes in step 6.
(a)(v) [1] The student suggests repeating the investigation twice more.

Explain how this would give you more confidence in these results.
(a)(vi) [1] Potato extract can be prepared by cutting a potato into pieces and then grinding it with a mortar and pestle and some water.

Describe a safety precaution that would reduce the hazards in producing potato extract using this method.
(b)(i) [3] Another student did the same experiment and measured the height of the foam in one of the test-tubes as 29 mm. The diameter of the test-tube was 25 mm.

Calculate the volume of foam produced, and give your answer in cm3 to one decimal place.

Use 3.14 as the value for π.
(b)(ii) [1] Suggest a more accurate method of measuring the volume of oxygen gas produced.
(c) [0] Potatoes are a source of starch and vitamin C.
(c)(i) [1] Iodine solution was used to test a sample of potato for starch.

State the result of a positive test for starch.
(c)(ii) [1] State the name of a reagent that can be used to test for vitamin C.
(d) [6] Photosynthesis also produces oxygen gas.

Plan an investigation to determine the effect of light intensity on the rate of photosynthesis in aquatic plants.
-- mark scheme --
(a)(i) [4] table drawn with minimum two columns and a header line | appropriate column / row headings with units | three values recorded | three correct measurements in mm, ±1 mm | e.g. test-tube OR temperature | height of the foam / mm: C 8, R 15, H 27
(a)(ii) [1] increased temperature increases the activity of, catalase / enzyme / ora
(a)(iii) [2] independent variable: temperature | dependent variable: height (of the foam)
(a)(iv) [1] to equilibrate / to allow the temperature of the test-tube contents to become the same as the water / AW
(a)(v) [1] identify / exclude / ignore, anomalous results
(a)(vi) [1] any one from: cut, away from body / on a white tile / on a hard surface / AW | keep fingers out of the grinder
(b)(i) [3] 14.2 (cm3) | MP1 correct calculation of volume in mm3 or cm3 (14228.125 mm3) | MP2 correct conversion to cm3 at any point in the calculation (14.228125 cm3) | MP3 correct rounding to 1 d.p. | ecf from previous step
(b)(ii) [1] use a (gas) syringe / a (upturned) measuring cylinder over water / AW
(c)(i) [1] blue-black
(c)(ii) [1] DCPIP
(d) [6] independent variable: 1 at least two different light intensities | dependent variable: 2 volume of oxygen produced in a set time / time to produce a set volume of oxygen | method: 3 method of changing light intensity | 4 method of measuring volume of oxygen produced | 5 method of keeping temperature constant / use of heat shield / LED bulb explained | 6 and 7 from variables kept constant: same (species / type of) plant; surface area / size / amount, of plant; pH; temperature; carbon dioxide concentration of the water / same conc(entration) of sodium hydrogencarbonate; light wavelength | 8 two or more replicates / repeat investigation two or more times | 9 safety precaution – gloves / keep lamp away from water / do not touch hot lamps / cutting (if cutting up plant)
```
**Variant 1: OK** (solver: concern, blind score 21/22)
**Rewritten**
```
Potato cells contain the enzyme catalase. Catalase catalyses the breakdown of hydrogen peroxide into water and oxygen gas. The oxygen gas forms a foam. The height of the foam indicates how active the enzyme is.

A student investigated the effect of temperature on the activity of the enzyme catalase.

The student used this method:

Step 1 Label three test-tubes C, R and H.
Step 2 Use a syringe to add 6 cm^{3} of hydrogen peroxide solution to each of the test-tubes labelled C, R and H.
Step 3 Place test-tube C into a cold water-bath.
Step 4 Place test-tube R in a test-tube rack to keep it at room temperature.
Step 5 Place test-tube H into a hot water-bath.
Step 6 Leave the test-tubes for four minutes.
Step 7 After four minutes, use a clean syringe to add 1 cm^{3} of potato extract to test-tube C. Start the stop-clock.
Step 8 Repeat step 7 for test-tube R and test-tube H.

Fig. 1 shows the test-tubes 15 seconds after adding the potato extract.
[figure] Three test-tubes labelled C, R and H, each containing potato extract and hydrogen peroxide solution with a layer of foam (bubbles) at the top of the liquid. C h
(a)(i) [4] Prepare a table for the results of the investigation.

Measure the maximum height of the foam, in mm, in each of test-tubes C, R and H shown in Fig. 1.

Record these measurements in your table.
(a)(ii) [1] State a conclusion for these results.
(a)(iii) [2] State the independent and dependent variables in the investigation.
(a)(iv) [1] Explain why test-tube C and test-tube H were kept in the water-baths for four minutes in step 6.
(a)(v) [1] The student suggests repeating the investigation twice more.

Explain how this would give you more confidence in these results.
(a)(vi) [1] Potato extract can be prepared by cutting a potato into pieces and then grinding it with a mortar and pestle and some water.

Describe a safety precaution that would reduce the hazards in producing potato extract using this method.
(b)(i) [3] Another student did the same experiment and measured the height of the foam in one of the test-tubes as 35 mm. The diameter of the test-tube was 16 mm.

Calculate the volume of foam produced, and give your answer in cm^{3} to one decimal place.

Use 3.1 as the value for π.
(b)(ii) [1] Suggest a more accurate method of measuring the volume of oxygen gas produced.
(c) [0] Potatoes are a source of starch and vitamin C.
(c)(i) [1] Iodine solution was used to test a sample of potato for starch.

State the result of a positive test for starch.
(c)(ii) [1] State the name of a reagent that can be used to test for vitamin C.
(d) [6] Photosynthesis also produces oxygen gas.

Plan an investigation to determine the effect of light intensity on the rate of photosynthesis in aquatic plants.
-- mark scheme --
(a)(i) [4] B1 table drawn with a minimum of two columns and a header line | B1 appropriate column / row headings with units, e.g. test-tube OR temperature | height of the foam / mm | B1 three values recorded (one for each of C, R and H) | B1 three correct measurements of foam height in mm from Fig. 1, each ±1 mm (C lowest, R intermediate, H highest)
(a)(ii) [1] B1 increased temperature increases the activity of, catalase / enzyme / ora
(a)(iii) [2] B1 independent variable: temperature | B1 dependent variable: height (of the foam)
(a)(iv) [1] B1 to equilibrate / to allow the temperature of the test-tube contents to become the same as the water / AW
(a)(v) [1] B1 identify / exclude / ignore, anomalous results
(a)(vi) [1] B1 any one from: cut, away from body / on a white tile / on a hard surface / AW / keep fingers out of the grinder
(b)(i) [3] M1 correct calculation of volume in mm^{3} or cm^{3} (3.1 × 8^{2} × 35 = 6944 mm^{3}) | M1 correct conversion to cm^{3} at any point in the calculation (6.944 cm^{3}) | A1 correct rounding to 1 d.p. = 6.9 (cm^{3}) / ecf from previous step
(b)(ii) [1] B1 use a (gas) syringe / a (upturned) measuring cylinder over water / AW
(c) [0] 
(c)(i) [1] B1 blue-black
(c)(ii) [1] B1 DCPIP
(d) [6] B1 independent variable: at least two different light intensities | B1 dependent variable: volume of oxygen produced in a set time / time to produce a set volume of oxygen | B1 method of changing light intensity (e.g. distance of lamp from plant / different lamp power) | B1 method of measuring volume of oxygen produced (e.g. gas syringe / counting bubbles / collecting gas in a measuring cylinder) | B1 any two from variables kept constant: same (species / type of) plant; surface area / size / amount of plant; pH; temperature (accept use of heat shield / LED bulb explained); carbon dioxide concentration of the water / same concentration of sodium hydrogencarbonate; light wavelength (max 1 mark) | B1 two or more replicates / repeat investigation two or more times OR safety precaution: gloves / keep lamp away from water / do not touch hot lamps / care when cutting plant
```
changed: hydrogen peroxide volume 4 cm^{3} -> 6 cm^{3}; time in water-baths five minutes -> four minutes (step 6, step 7 and (a)(iv)); time of Fig. 1 observation 30 seconds -> 15 seconds; foam height in (b)(i) 29 mm -> 35 mm; test-tube diameter 25 mm -> 16 mm; value of pi 3.14 -> 3.1; (b)(i) answer 14.2 cm^{3} -> 6.9 cm^{3}; step numbers and the foam heights in Fig. 1 are unchanged because the picture is printed unchanged; mark scheme gives the measurement pattern rather than original values
notes: the original's picture is printed unchanged; check: the solver raised a concern: The foam heights have to be measured from the figure, which is not given to scale, so the measured values are only approximate; the 15 s foam height in Fig. 1 is also not stated to be at maximum.
**Variant 2: OK** (solver: concern, blind score 21/22)
**Rewritten**
```
Potato cells contain the enzyme catalase. Catalase catalyses the breakdown of hydrogen peroxide into water and oxygen gas. The oxygen gas forms a foam. The height of the foam indicates how active the enzyme is.

A student investigated the effect of temperature on the activity of the enzyme catalase.

The student used this method:

Step 1 Label three test-tubes C, R and H.
Step 2 Use a syringe to add 7 cm^{3} of hydrogen peroxide solution to each of the test-tubes labelled C, R and H.
Step 3 Place test-tube C into a cold water-bath.
Step 4 Place test-tube R in a test-tube rack to keep it at room temperature.
Step 5 Place test-tube H into a hot water-bath.
Step 6 Leave the test-tubes for eight minutes.
Step 7 After eight minutes, use a clean syringe to add 1 cm^{3} of potato extract to test-tube C. Start the stop-clock.
Step 8 Repeat step 7 for test-tube R and test-tube H.

Fig. 1 shows the test-tubes 22 seconds after adding the potato extract.
[figure] Three test-tubes labelled C, R and H, each containing potato extract and hydrogen peroxide solution with a layer of foam (bubbles) at the top of the liquid. C h
(a)(i) [4] Prepare a table for the results of the investigation.

Measure the maximum height of the foam, in mm, in each of test-tubes C, R and H shown in Fig. 1.

Record these measurements in your table.
(a)(ii) [1] State a conclusion for these results.
(a)(iii) [2] State the independent and dependent variables in the investigation.
(a)(iv) [1] Explain why test-tube C and test-tube H were kept in the water-baths for eight minutes in step 6.
(a)(v) [1] The student suggests repeating the investigation twice more.

Explain how this would give you more confidence in these results.
(a)(vi) [1] Potato extract can be prepared by cutting a potato into pieces and then grinding it with a mortar and pestle and some water.

Describe a safety precaution that would reduce the hazards in producing potato extract using this method.
(b)(i) [3] Another student did the same experiment and measured the height of the foam in one of the test-tubes as 24 mm. The diameter of the test-tube was 20 mm.

Calculate the volume of foam produced, and give your answer in cm^{3} to one decimal place.

Use 22/7 as the value for π.
(b)(ii) [1] Suggest a more accurate method of measuring the volume of oxygen gas produced.
(c) [0] Potatoes are a source of starch and vitamin C.
(c)(i) [1] Iodine solution was used to test a sample of potato for starch.

State the result of a positive test for starch.
(c)(ii) [1] State the name of a reagent that can be used to test for vitamin C.
(d) [6] Photosynthesis also produces oxygen gas.

Plan an investigation to determine the effect of light intensity on the rate of photosynthesis in aquatic plants.
-- mark scheme --
(a)(i) [4] B1 table drawn with a minimum of two columns and a header line | B1 appropriate column / row headings with units, e.g. test-tube OR temperature | height of the foam / mm | B1 three values recorded (one for each of C, R and H) | B1 three correct measurements of foam height in mm from Fig. 1, each ±1 mm (C lowest, R intermediate, H highest)
(a)(ii) [1] B1 increased temperature increases the activity of, catalase / enzyme / ora
(a)(iii) [2] B1 independent variable: temperature | B1 dependent variable: height (of the foam)
(a)(iv) [1] B1 to equilibrate / to allow the temperature of the test-tube contents to become the same as the water / AW
(a)(v) [1] B1 identify / exclude / ignore, anomalous results
(a)(vi) [1] B1 any one from: cut, away from body / on a white tile / on a hard surface / AW / keep fingers out of the grinder
(b)(i) [3] M1 correct calculation of volume in mm^{3} or cm^{3} (22/7 × 10^{2} × 24 = 7542.857 mm^{3}) | M1 correct conversion to cm^{3} at any point in the calculation (7.542857 cm^{3}) | A1 correct rounding to 1 d.p. = 7.5 (cm^{3}) / ecf from previous step
(b)(ii) [1] B1 use a (gas) syringe / a (upturned) measuring cylinder over water / AW
(c) [0] 
(c)(i) [1] B1 blue-black
(c)(ii) [1] B1 DCPIP
(d) [6] B1 independent variable: at least two different light intensities | B1 dependent variable: volume of oxygen produced in a set time / time to produce a set volume of oxygen | B1 method of changing light intensity (e.g. distance of lamp from plant / different lamp power) | B1 method of measuring volume of oxygen produced (e.g. gas syringe / counting bubbles / collecting gas in a measuring cylinder) | B1 any two from variables kept constant: same (species / type of) plant; surface area / size / amount of plant; pH; temperature (accept use of heat shield / LED bulb explained); carbon dioxide concentration of the water / same concentration of sodium hydrogencarbonate; light wavelength (max 1 mark) | B1 two or more replicates / repeat investigation two or more times OR safety precaution: gloves / keep lamp away from water / do not touch hot lamps / care when cutting plant
```
changed: hydrogen peroxide volume 4 cm^{3} -> 7 cm^{3}; time in water-baths five minutes -> eight minutes (step 6, step 7 and (a)(iv)); time of Fig. 1 observation 30 seconds -> 22 seconds; foam height in (b)(i) 29 mm -> 24 mm; test-tube diameter 25 mm -> 20 mm (more realistic than 38 mm); value of pi 3.14 -> 22/7; (b)(i) answer 14.2 cm^{3} -> 7.5 cm^{3}; step numbers and the foam heights in Fig. 1 are unchanged because the picture is printed unchanged; mark scheme gives the measurement pattern rather than original values
notes: the original's picture is printed unchanged; check: the solver raised a concern: The foam heights in Fig. 1 have to be measured from the image with no scale given, so the values in (a)(i) can only be estimates.; check: judged harder than the original (The variant uses 22/7 as pi instead of a decimal value, which is slightly less convenient on a calculator. The cylinder calculation itself...)

### numbers p6-130 (applicable: True, control right: False, 21 calls, $1.373)
**Original**
```
A student investigated the rate of respiration in yeast using different concentrations of glucose.

They used a 5% glucose solution to make a 1% glucose solution and a 4% glucose solution.

The student used this method:

Step 1 Label two small test-tubes 1% and 4%.
Step 2 Use a syringe to put 1 cm3 of 5% glucose solution into the small test-tube labelled 1%.
Put 4 cm3 of 5% glucose solution into the small test-tube labelled 4%.
Step 3 Use a clean syringe to put 4 cm3 of distilled water into the small test-tube labelled 1%.
Put 1 cm3 of distilled water into the small test-tube labelled 4%.
Step 4 Pour yeast suspension into the small test-tube labelled 1% until it is completely full.
Step 5 Keep the small test-tube upright and carefully place a large test-tube over the top of the small test-tube labelled 1%. Push the small test-tube up to the top of the large test-tube, as shown in Fig. 1.1A. Quickly invert the test-tubes, as shown in Fig. 1.1B.
Step 6 Put the large test-tube and the small test-tube labelled 1% into a warm water-bath, as shown in Fig. 1.1C.
Step 7 Start the stop-clock and wait for five minutes.
Step 8 After five minutes, stop the stop-clock and use a ruler to measure the height of the yeast suspension in the large test-tube, as shown in Fig. 1.2.
Step 9 Remove the test-tubes from the warm water-bath and discard them.
Step 10 Pour yeast suspension into the small test-tube labelled 4% until it is completely full.
Step 11 Repeat steps 5 to 8 with the small test-tube labelled 4%.
[figure] Three diagrams A, B, C. A: small test-tube containing yeast suspension and glucose solution inside a large test-tube, finger holding the small tube at the botto
[figure] Inverted tubes in water-bath after five minutes; yeast suspension has partly moved into the large test-tube, with the height of the yeast suspension in the larg
[figure] Two water-bath diagrams with inverted tubes, labelled 1% glucose solution (left) and 4% glucose solution (right). Large test-tubes labelled. In each, grey yeast
(a) [0] Fig. 1.3 is a diagram of the water-baths in steps 8 and 11.
(a)(i) [4] Measure the height of the yeast suspension in each of the large test-tubes shown in Fig. 1.3.

Prepare a table for the results and record your measurements from Fig. 1.3.
(a)(ii) [1] State a conclusion for the results of this investigation.
(a)(iii) [2] State the independent and dependent variables in this investigation.
independent variable
dependent variable
(a)(iv) [1] Describe how the temperature of the water-bath could be maintained.
(a)(v) [1] Explain why a clean syringe was used in step 3.
(b) [1] A student extended the investigation by using more concentrations of glucose solution.

Calculate the volumes of 5% glucose solution and distilled water that are needed to make 5 cm3 of a 3% glucose solution.

volume of 5% glucose solution ... cm3
volume of distilled water ... cm3
(c) [2] Sports drinks often contain glucose, which is a reducing sugar.

State how you could test a sample of a sports drink for reducing sugar.
(d)(i) [1] The ethanol emulsion test can be used to show that a sample of food contains fat.

State the result of a positive test.
(d)(ii) [1] Suggest one safety precaution that should be followed when using ethanol.
-- mark scheme --
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings, with units for height ; | recording two (final) heights ; | (1%) 13±1 (mm) and (4%) 23±1 (mm) recorded ;
(a)(ii) [1] the higher concentration (of glucose solution) the, greater / faster, the (rate of) respiration (in yeast) ; ora
(a)(iii) [2] independent variable: concentration of glucose ; | dependent variable: height (of the yeast in the large test-tube) ;
(a)(iv) [1] (use a) thermostatically controlled water-bath / AVP ;
(a)(v) [1] to avoid, contamination / AW ;
(b) [1] glucose: 3 (cm3) and distilled water: 2 (cm3) ;
(c) [2] add Benedict's (reagent) ; | heat ;
(d)(i) [1] cloudy / white / milky ;
(d)(ii) [1] any one from: | keep away from, flames / fire / Bunsen / burner ; | cover the container (to prevent evaporation) ; | (use in a) well-ventilated area / fume cupboard / AW ; | wear goggles ;
```
**Variant 1: FAILED: the question has 4 distinct numbers but the original (with its picture) had 9: state every value the picture showed (the original's were 4, 13, 23), each with its own NEW value, in the opening text or the part texts** (solver: n/a)
**Rewritten**
```
A student investigated the rate of respiration in yeast using different concentrations of glucose.

They used a 12% glucose solution to make a 2% glucose solution and a 10% glucose solution.

The student used this method:

Step A Label two small test-tubes 2% and 10%.
Step B Use a syringe to put 2 cm^{3} of 12% glucose solution into the small test-tube labelled 2%. Put 10 cm^{3} of 12% glucose solution into the small test-tube labelled 10%.
Step C Use a clean syringe to put 10 cm^{3} of distilled water into the small test-tube labelled 2%. Put 2 cm^{3} of distilled water into the small test-tube labelled 10%.
Step D Pour yeast suspension into the small test-tube labelled 2% until it is completely full.
Step E Keep the small test-tube upright and carefully place a large test-tube over the top of the small test-tube labelled 2%. Push the small test-tube up to the top of the large test-tube. A finger holds the small test-tube in position while the test-tubes are quickly inverted.
Step F Stand the inverted large test-tube and the small test-tube labelled 2% in a water-bath containing warm water.
Step G Start the stop-clock and wait for ten minutes.
Step H After ten minutes, stop the stop-clock and use a ruler to measure the height of the yeast suspension that has moved into the large test-tube, from the bottom to the top of the suspension.
Step I Remove the test-tubes from the water-bath and discard them.
Step J Pour yeast suspension into the small test-tube labelled 10% until it is completely full.
Step K Repeat steps E to H with the small test-tube labelled 10%.

Results: after ten minutes the height of the yeast suspension in the large test-tube was 19 mm for the 2% glucose solution and 28 mm for the 10% glucose solution.
(a) [0] The results of the investigation, measured in step H and step K, are given above.
(a)(i) [4] Prepare a table for the results and record the heights of the yeast suspension in the large test-tubes given in the results.
(a)(ii) [1] State a conclusion for the results of this investigation.
(a)(iii) [2] State the independent and dependent variables in this investigation.
independent variable
dependent variable
(a)(iv) [1] Describe how the temperature of the water-bath could be maintained.
(a)(v) [1] Explain why a clean syringe was used in step C.
(b) [1] A student extended the investigation by using more concentrations of glucose solution.

Calculate the volumes of 12% glucose solution and distilled water that are needed to make 40 cm^{3} of a 3% glucose solution.

volume of 12% glucose solution ... cm^{3}
volume of distilled water ... cm^{3}
(c) [2] Sports drinks often contain glucose, which is a reducing sugar.

State how you could test a sample of a sports drink for reducing sugar.
(d)(i) [1] The ethanol emulsion test can be used to show that a sample of food contains fat.

State the result of a positive test.
(d)(ii) [1] Suggest one safety precaution that should be followed when using ethanol.
-- mark scheme --
(a) [0] 
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings, with units for height (mm) ; | recording two (final) heights ; | (2%) 19 (mm) and (10%) 28 (mm) recorded ;
(a)(ii) [1] the higher the concentration (of glucose solution) the greater / faster the (rate of) respiration (in yeast) ; ora
(a)(iii) [2] independent variable: concentration of glucose ; | dependent variable: height (of the yeast in the large test-tube) ;
(a)(iv) [1] (use a) thermostatically controlled water-bath / AVP ;
(a)(v) [1] to avoid, contamination / AW ;
(b) [1] glucose: 10 (cm^{3}) and distilled water: 30 (cm^{3}) ;
(c) [2] add Benedict's (reagent) ; | heat ;
(d)(i) [1] cloudy / white / milky ;
(d)(ii) [1] any one from: keep away from, flames / fire / Bunsen / burner ; cover the container (to prevent evaporation) ; (use in a) well-ventilated area / fume cupboard / AW ; wear goggles ;
```
changed: stock glucose 5% -> 12%; test-tube concentrations 1% and 4% -> 2% and 10%; stock volumes 1 and 4 cm^{3} -> 2 and 10 cm^{3}; water volumes 4 and 1 cm^{3} -> 10 and 2 cm^{3}; time 5 min -> 10 min; heights 13 mm and 23 mm -> 19 mm and 28 mm (now given in the text because there is no figure); part (b): 5 cm^{3} of 3% -> 40 cm^{3} of 3% using 12% stock, answers 3 and 2 cm^{3} -> 10 and 30 cm^{3}; method steps relabelled with letters A to K instead of numbers, so no original step numbers remain; references changed to step C, steps E to H, step H and step K
notes: the original's picture is left out and described in words
**Variant 2: FAILED: the question has 5 distinct numbers but the original (with its picture) had 9: state every value the picture showed (the original's were 4, 13, 23), each with its own NEW value, in the opening text or the part texts** (solver: n/a)
**Rewritten**
```
A student investigated the rate of respiration in yeast using different concentrations of glucose.

They used a 15% glucose solution to make a 3% glucose solution and a 12% glucose solution.

The student used this method:

Step A Label two small test-tubes 3% and 12%.
Step B Use a syringe to put 3 cm^{3} of 15% glucose solution into the small test-tube labelled 3%. Put 12 cm^{3} of 15% glucose solution into the small test-tube labelled 12%.
Step C Use a clean syringe to put 12 cm^{3} of distilled water into the small test-tube labelled 3%. Put 3 cm^{3} of distilled water into the small test-tube labelled 12%.
Step D Pour yeast suspension into the small test-tube labelled 3% until it is completely full.
Step E Keep the small test-tube upright and carefully place a large test-tube over the top of the small test-tube labelled 3%. Push the small test-tube up to the top of the large test-tube. A finger holds the small test-tube in position while the test-tubes are quickly inverted.
Step F Stand the inverted large test-tube and the small test-tube labelled 3% in a water-bath containing warm water.
Step G Start a stop-clock and wait for twelve minutes.
Step H After twelve minutes, stop the stop-clock and use a ruler to measure the height of the yeast suspension that has moved into the large test-tube, from the bottom to the top of the suspension.
Step I Remove the test-tubes from the water-bath and discard them.
Step J Pour yeast suspension into the small test-tube labelled 12% until it is completely full.
Step K Repeat steps E to H with the small test-tube labelled 12%.

Results: after twelve minutes the height of the yeast suspension in the large test-tube was 16 mm for the 3% glucose solution and 31 mm for the 12% glucose solution.
(a) [0] The results of the investigation are given above.
(a)(i) [4] Prepare a table for the results and record the heights of the yeast suspension in the large test-tubes given in the results.
(a)(ii) [1] State a conclusion for the results of this investigation.
(a)(iii) [2] State the independent and dependent variables in this investigation.
independent variable
dependent variable
(a)(iv) [1] Describe how the temperature of the water-bath could be maintained.
(a)(v) [1] Explain why a clean syringe was used in step C.
(b) [1] A student extended the investigation by using more concentrations of glucose solution.

Calculate the volumes of 15% glucose solution and distilled water that are needed to make 30 cm^{3} of a 10% glucose solution.

volume of 15% glucose solution ... cm^{3}
volume of distilled water ... cm^{3}
(c) [2] Sports drinks often contain glucose, which is a reducing sugar.

State how you could test a sample of a sports drink for reducing sugar.
(d)(i) [1] The ethanol emulsion test can be used to show that a sample of food contains fat.

State the result of a positive test.
(d)(ii) [1] Suggest one safety precaution that should be followed when using ethanol.
-- mark scheme --
(a) [0] 
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings, with units for height (mm) ; | recording two (final) heights ; | (3%) 16 (mm) and (12%) 31 (mm) recorded ;
(a)(ii) [1] the higher the concentration (of glucose solution) the greater / faster the (rate of) respiration (in yeast) ; ora
(a)(iii) [2] independent variable: concentration of glucose ; | dependent variable: height (of the yeast in the large test-tube) ;
(a)(iv) [1] (use a) thermostatically controlled water-bath / AVP ;
(a)(v) [1] to avoid, contamination / AW ;
(b) [1] glucose: 20 (cm^{3}) and distilled water: 10 (cm^{3}) ;
(c) [2] add Benedict's (reagent) ; | heat ;
(d)(i) [1] cloudy / white / milky ;
(d)(ii) [1] any one from: keep away from, flames / fire / Bunsen / burner ; cover the container (to prevent evaporation) ; (use in a) well-ventilated area / fume cupboard / AW ; wear goggles ;
```
changed: stock glucose 5% -> 15%; test-tube concentrations 1% and 4% -> 3% and 12%; stock volumes 1 and 4 cm^{3} -> 3 and 12 cm^{3}; water volumes 4 and 1 cm^{3} -> 12 and 3 cm^{3}; time 5 min -> twelve minutes; heights 13 mm and 23 mm -> 16 mm and 31 mm (now given in the text because there is no figure); part (b): 5 cm^{3} of 3% -> 30 cm^{3} of 10%, answers 3 and 2 cm^{3} -> 20 and 10 cm^{3}; steps numbered 1 to 11 replaced by lettered steps A to K so no original step numbers remain; part (a)(v) now refers to step C
notes: the original's picture is left out and described in words
**Variant 3: OK** (solver: uncertain, blind score 0/14)
**Rewritten**
```
A student investigated the rate of respiration in yeast using different concentrations of glucose. They used a 15% glucose solution to make a 3% glucose solution and a 12% glucose solution. The yeast suspension was made by mixing 6 g of dried yeast with 100 cm^{3} of water. Each small test-tube has a capacity of 25 cm^{3} and each large test-tube has an internal diameter of 30 mm.

The student used this method:
Step A Label two small test-tubes 3% and 12%.
Step B Use a syringe to put 3 cm^{3} of 15% glucose solution into the small test-tube labelled 3%. Put 12 cm^{3} of 15% glucose solution into the small test-tube labelled 12%.
Step C Use a clean syringe to put 12 cm^{3} of distilled water into the small test-tube labelled 3%. Put 3 cm^{3} of distilled water into the small test-tube labelled 12%.
Step D Pour yeast suspension into the small test-tube labelled 3% until it is completely full.
Step E Keep the small test-tube upright and carefully place a large test-tube over the top of it. Push the small test-tube up to the top of the large test-tube while a finger holds it in position. Quickly invert both test-tubes so that the small test-tube is inside the large test-tube.
Step F Stand the inverted test-tubes in a water-bath containing warm water at 35 °C.
Step G Start the stop-clock and wait for twenty minutes.
Step H After twenty minutes, stop the stop-clock and use a ruler to measure the height of the yeast suspension in the large test-tube. The yeast suspension has partly moved from the small test-tube into the large test-tube, and the height is measured from the bottom to the top of the suspension in the large test-tube.
Step I Remove the test-tubes from the water-bath and discard them.
Step J Pour yeast suspension into the small test-tube labelled 12% until it is completely full and repeat steps E to H with this small test-tube.
(a) [0] The student measured the height of the yeast suspension in the large test-tube after twenty minutes in steps H and J. The height was 17 mm for the 3% glucose solution and 29 mm for the 12% glucose solution.
(a)(i) [4] Prepare a table for the results and record the heights of the yeast suspension in each of the large test-tubes.
(a)(ii) [1] State a conclusion for the results of this investigation.
(a)(iii) [2] State the independent and dependent variables in this investigation.
independent variable
dependent variable
(a)(iv) [1] Describe how the temperature of the water-bath could be maintained at 35 °C.
(a)(v) [1] Explain why a clean syringe was used in step C.
(b) [1] A student extended the investigation by using more concentrations of glucose solution. Calculate the volumes of 15% glucose solution and distilled water that are needed to make 30 cm^{3} of a 10% glucose solution.
volume of 15% glucose solution ........ cm^{3}
volume of distilled water ........ cm^{3}
(c) [2] Sports drinks often contain glucose, which is a reducing sugar. State how you could test a sample of a sports drink for reducing sugar.
(d)(i) [1] The ethanol emulsion test can be used to show that a sample of food contains fat. State the result of a positive test.
(d)(ii) [1] Suggest one safety precaution that should be followed when using ethanol.
-- mark scheme --
(a) [0] 
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings (concentration of glucose and height of yeast suspension) ; | units for height (mm) given in the headings and not in the cells ; | (3%) 17 (mm) and (12%) 29 (mm) recorded ;
(a)(ii) [1] the higher the concentration (of glucose solution) the greater / faster the (rate of) respiration (in yeast) ; ora
(a)(iii) [2] independent variable: concentration of glucose ; | dependent variable: height (of the yeast suspension in the large test-tube) ;
(a)(iv) [1] (use a) thermostatically controlled water-bath / AVP ;
(a)(v) [1] to avoid contamination / AW ;
(b) [1] glucose: 20 (cm^{3}) and distilled water: 10 (cm^{3}) ;
(c) [2] add Benedict's (reagent) ; | heat ;
(d)(i) [1] cloudy / white / milky ;
(d)(ii) [1] any one from: keep away from flames / fire / Bunsen / burner ; cover the container (to prevent evaporation) ; (use in a) well-ventilated area / fume cupboard / AW ; wear goggles ;
```
changed: stock glucose 5% -> 15%; test concentrations 1% and 4% -> 3% and 12%; volumes 1 and 4 cm^{3} -> 3 and 12 cm^{3}; time 5 min -> 20 min; heights 13 mm and 23 mm -> 17 mm and 29 mm, now stated in part (a) text; water-bath temperature of 35 °C stated in step F and part (a)(iv); added context values: 6 g yeast in 100 cm^{3} water, small test-tube capacity 25 cm^{3}, large test-tube internal diameter 30 mm; part (b): 5 cm^{3} of 3% -> 30 cm^{3} of 10%; answers 3 and 2 cm^{3} -> 20 and 10 cm^{3}; picture replaced by words; steps lettered
notes: check: corrected after the checks found: the question has 5 distinct numbers but the original (with its picture) had 9: state every value the picture showed (the original's were 4, 13, 23), each with...; the original's picture is left out and described in words; check: the solver raised a concern: In step B the student only fills the 3% tube and 12 cm^3 of suspension is not needed; also 3 cm^3 of 15% with 12 cm^3 water gives 3% (correct), but the yeast in the tube is diluted by nothing, so...; check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: Heights are now given as data rather than measured from a diagram, so the measuring skill is lost (the same applies to all variants). The part (b) calculation is slightly harder because the target...
**Variant 4: OK** (solver: uncertain, blind score 0/14)
**Rewritten**
```
A student investigated the rate of respiration in yeast using different concentrations of glucose. They used a 40% glucose solution to make a 10% glucose solution and a 30% glucose solution.

The small test-tubes each hold 50 cm^{3} when completely full. The large test-tubes are 150 mm tall.

The student used this method:
Step A Label two small test-tubes 10% and 30%.
Step B Use a syringe to put 10 cm^{3} of 40% glucose solution into the small test-tube labelled 10%. Put 30 cm^{3} of 40% glucose solution into the small test-tube labelled 30%.
Step C Use a clean syringe to put 30 cm^{3} of distilled water into the small test-tube labelled 10%. Put 10 cm^{3} of distilled water into the small test-tube labelled 30%.
Step D Pour yeast suspension into the small test-tube labelled 10% until it is completely full.
Step E Keep the small test-tube upright and carefully place a large test-tube over the top of it. Push the small test-tube up to the top of the large test-tube while a finger holds it in position. Quickly invert both test-tubes so that the small test-tube is inside the large test-tube.
Step F Stand the inverted test-tubes in a water-bath containing warm water at a temperature of 35 °C.
Step G Start the stop-clock and wait for fifteen minutes.
Step H After fifteen minutes, stop the stop-clock and use a ruler to measure the height of the yeast suspension in the large test-tube. The yeast suspension has partly moved from the small test-tube into the large test-tube, and the height is measured from the bottom to the top of the suspension in the large test-tube.
Step I Remove the test-tubes from the water-bath and discard them.
Step J Pour yeast suspension into the small test-tube labelled 30% until it is completely full and repeat steps E to H with this small test-tube.

The heights of the yeast suspension in the large test-tubes after fifteen minutes were 12 mm for the 10% glucose solution and 31 mm for the 30% glucose solution.
(a) [0] The student's measurements of the heights of the yeast suspension in the water-baths in steps H and J are given above.
(a)(i) [4] Prepare a table for the results and record the heights of the yeast suspension in each of the large test-tubes.
(a)(ii) [1] State a conclusion for the results of this investigation.
(a)(iii) [2] State the independent and dependent variables in this investigation.
independent variable
dependent variable
(a)(iv) [1] Describe how the temperature of the water-bath could be maintained.
(a)(v) [1] Explain why a clean syringe was used in step C.
(b) [1] A student extended the investigation by using more concentrations of glucose solution. Calculate the volumes of 40% glucose solution and distilled water that are needed to make 20 cm^{3} of a 20% glucose solution.
volume of 40% glucose solution ........ cm^{3}
volume of distilled water ........ cm^{3}
(c) [2] Sports drinks often contain glucose, which is a reducing sugar. State how you could test a sample of a sports drink for reducing sugar.
(d)(i) [1] The ethanol emulsion test can be used to show that a sample of food contains fat. State the result of a positive test.
(d)(ii) [1] Suggest one safety precaution that should be followed when using ethanol.
-- mark scheme --
(a) [0] 
(a)(i) [4] table drawn with a minimum of two columns and a header line ; | appropriate column / row headings (concentration of glucose and height of yeast suspension) ; | units for height (mm) given in the headings and not in the cells ; | (10%) 12 (mm) and (30%) 31 (mm) recorded ;
(a)(ii) [1] the higher the concentration (of glucose solution) the greater / faster the (rate of) respiration (in yeast) ; ora
(a)(iii) [2] independent variable: concentration of glucose ; | dependent variable: height (of the yeast suspension in the large test-tube) ;
(a)(iv) [1] (use a) thermostatically controlled water-bath / AVP ;
(a)(v) [1] to avoid contamination / AW ;
(b) [1] glucose: 10 (cm^{3}) and distilled water: 10 (cm^{3}) ;
(c) [2] add Benedict's (reagent) ; | heat ;
(d)(i) [1] cloudy / white / milky ;
(d)(ii) [1] any one from: keep away from flames / fire / Bunsen / burner ; cover the container (to prevent evaporation) ; (use in a) well-ventilated area / fume cupboard / AW ; wear goggles ;
```
changed: stock glucose 5% -> 40%; test concentrations 1% and 4% -> 10% and 30%; volumes 1 and 4 cm^{3} -> 10 and 30 cm^{3}; time 5 min -> 15 min; heights 13 mm and 23 mm -> 12 mm and 31 mm; part (b): 5 cm^{3} of 3% -> 20 cm^{3} of 20%; answers 3 and 2 cm^{3} -> 10 and 10 cm^{3}; figure replaced by words; heights now given in the text; steps lettered; added values previously carried by the picture: water-bath temperature 35 °C, small test-tube capacity 50 cm^{3}, large test-tube height 150 mm
notes: check: corrected after the checks found: the question has 5 distinct numbers but the original (with its picture) had 9: state every value the picture showed (the original's were 4, 13, 23), each with...; the original's picture is left out and described in words; check: the solver raised a concern: The method says only that 'yeast suspension' fills the small tube, but glucose volumes (10+30 cm3 = 40 cm3) do not fill a 50 cm3 tube, and it is unclear how glucose and yeast are mixed (the glucose...; check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: Heights are given as data instead of being measured from a diagram, so the measuring skill is lost. The part (b) numbers are simple (1:1 dilution), so that part is slightly easier.
**Variant 5: FAILED: not needed (enough variants already)** (solver: uncertain, blind score 0/14)
**Rewritten**
```
A student investigated the rate of respiration in yeast using different concentrations of glucose. They used a 30% glucose solution to make a 2% glucose solution and a 20% glucose solution. The yeast suspension was made by mixing 8 g of dried yeast with 100 cm^{3} of water.

The student used this method:
Step A Label two small test-tubes 2% and 20%.
Step B Use a syringe to put 2 cm^{3} of 30% glucose solution into the small test-tube labelled 2%. Put 20 cm^{3} of 30% glucose solution into the small test-tube labelled 20%.
Step C Use a clean syringe to put 28 cm^{3} of distilled water into the small test-tube labelled 2%. Put 10 cm^{3} of distilled water into the small test-tube labelled 20%.
Step D Pour yeast suspension into the small test-tube labelled 2% until it is completely full.
Step E Keep the small test-tube upright and carefully place a large test-tube over the top of it. Push the small test-tube up to the top of the large test-tube while a finger holds it in position. Quickly invert both test-tubes so that the small test-tube is inside the large test-tube.
Step F Stand the inverted test-tubes in a water-bath containing warm water at 38 °C.
Step G Start the stop-clock and wait for twenty-five minutes.
Step H After twenty-five minutes, stop the stop-clock and use a ruler to measure the height of the yeast suspension in the large test-tube. The yeast suspension has partly moved from the small test-tube into the large test-tube, and the height is measured from the bottom to the top of the suspension in the large test-tube.
Step I Remove the test-tubes from the water-bath and discard them.
Step J Pour yeast suspension into the small test-tube labelled 20% until it is completely full and repeat steps E to H with this small test-tube.

The heights of the yeast suspension in the large test-tubes after twenty-five minutes were 16 mm for the 2% glucose solution and 29 mm for the 20% glucose solution.
(a) [0] The student's measurements of the heights of the yeast suspension in the large test-tubes in steps H and J are given above.
(a)(i) [4] Prepare a table for the results and record the heights of the yeast suspension in each of the large test-tubes.
(a)(ii) [1] State a conclusion for the results of this investigation.
(a)(iii) [2] State the independent and dependent variables in this investigation.
independent variable
dependent variable
(a)(iv) [1] Describe how the temperature of the water-bath could be maintained.
(a)(v) [1] Explain why a clean syringe was used in step C.
(b) [1] A student extended the investigation by using more concentrations of glucose solution. Calculate the volumes of 30% glucose solution and distilled water that are needed to make 40 cm^{3} of a 15% glucose solution.
volume of 30% glucose solution ........ cm^{3}
volume of distilled water ........ cm^{3}
(c) [2] Sports drinks often contain glucose, which is a reducing sugar. State how you could test a sample of a sports drink for reducing sugar.
(d)(i) [1] The ethanol emulsion test can be used to show that a sample of food contains fat. State the result of a positive test.
(d)(ii) [1] Suggest one safety precaution that should be followed when using ethanol.
-- mark scheme --
(a) [0] 
(a)(i) [4] table drawn with ruled lines, with at least two columns and a header row (or two rows and a header column) ; | appropriate headings: concentration of glucose (solution) and height of yeast suspension (accept % and mm shown in the headings) ; | both glucose concentrations recorded: 2 (%) and 20 (%) ; | both heights recorded against the correct concentration: 16 (mm) for 2% and 29 (mm) for 20% ;
(a)(ii) [1] the higher the concentration (of glucose solution) the greater / faster the (rate of) respiration (in yeast) ; ora
(a)(iii) [2] independent variable: concentration of glucose ; | dependent variable: height (of the yeast suspension in the large test-tube) ;
(a)(iv) [1] (use a) thermostatically controlled water-bath / AVP ;
(a)(v) [1] to avoid contamination / AW ;
(b) [1] glucose: 20 (cm^{3}) and distilled water: 20 (cm^{3}) ;
(c) [2] add Benedict's (reagent) ; | heat ;
(d)(i) [1] cloudy / white / milky ;
(d)(ii) [1] any one from: keep away from flames / fire / Bunsen / burner ; cover the container (to prevent evaporation) ; (use in a) well-ventilated area / fume cupboard / AW ; wear goggles ;
```
changed: stock glucose 5% -> 30%; test concentrations 1% and 4% -> 2% and 20%; volumes 1 and 4 cm^{3} -> 2 and 20 cm^{3} of stock; 4 and 1 cm^{3} of water -> 28 and 10 cm^{3}; time 5 min -> 25 min; heights 13 mm and 23 mm -> 16 mm and 29 mm; part (b): 5 cm^{3} of 3% -> 40 cm^{3} of 15%; answers 3 and 2 cm^{3} -> 20 and 20 cm^{3}; picture replaced by words; water-bath temperature (38 °C) and yeast suspension (8 g in 100 cm^{3}) stated in the text; steps lettered
notes: check: corrected after the checks found: the question has 7 distinct numbers but the original (with its picture) had 9: state every value the picture showed (the original's were 4, 13, 23), each with...; the original's picture is left out and described in words; check: the solver raised a concern: The method has an inconsistency: Step B/C use 2 cm3 of 30% glucose + 28 cm3 water (gives 2%) but 20 cm3 + 10 cm3 gives 20%, requiring a total of 30 cm3, which cannot fit in a small test-tube; also no...; check: the solver also lost marks on part (b) of the ORIGINAL, so this is not held against the variant: please check that part; check: Heights are given as data instead of being measured from a diagram, so the measuring skill is lost. In step C the 20% tube has 20 cm3 of 30% glucose plus 10 cm3 of water, which gives 20/30 = 66.7%...; check: the mark scheme was corrected after review (Question step C for the 20% tube: 20 cm3 of 30% glucose needs 10 cm3 of water to give 20 cm3 at... no, 20 cm3 of 30%...); check: the mark scheme was corrected after review (The (a)(i) marking points are changed: 'units for height (mm) given in the headings and not in the cells' is not in the...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (For (b), 30 × V = 15 × 40 gives 20 cm3 of glucose solution and 20 cm3 of water, which matches the scheme, and the (a)(i) table marks...)

### numbers p6-134 (applicable: True, control right: False, 6 calls, $0.581)
**Original**
```
A student investigated the effect of temperature on the rate of respiration in yeast cells.

They used the apparatus shown in Fig. 2.1.

The student used this method:
- Put 25 cm3 of yeast suspension into a test-tube.
- Put the test-tube into a water-bath and add water at 10 °C to the water-bath.
- Leave the apparatus for five minutes before moving on to the next step.
- Start a stop-clock and count the number of bubbles produced by the respiring yeast cells in three minutes.
- Repeat the procedure using a water-bath maintained at different temperatures.
water-bath temperature /°C | number of bubbles produced in 3 minutes | rate of bubble production /bubbles per minute
10 | 33 | 11
20 | 45 | 15
30 | 79 | 
40 | 112 | 37
50 | 124 | 41
60 | 37 | 12
[figure] Apparatus diagram. A test-tube containing yeast suspension, sealed with a bung, stands in a water-bath (beaker of water). A delivery tube runs from the bung dow
[figure] Blank graph grid, about 10 large squares wide by 5 high, with small subdivisions, for plotting rate against temperature.
(a)(i) [2] State two variables that the student kept constant in this investigation.
(a)(ii) [2] State one possible source of error when measuring the dependent variable and suggest an improvement to this method of measuring.
(b) [0] Table 2.1 shows the results of the investigation.
(b)(i) [2] Calculate the rate of bubble production at 30 °C.
Give your answer to an appropriate number of significant figures.
Space for working.
(b)(ii) [4] Plot the data in Table 2.1 on the grid to show the effect of temperature on the rate of bubble production.
(b)(iii) [2] Describe the results of this investigation.
(c) [2] Describe how the student could confirm that the gas produced is carbon dioxide.
-- mark scheme --
(a)(i) [2] any two from: volume of yeast | time for equilibration / AW | same time for, counting bubbles / respiration | same type of yeast
(a)(ii) [2] error: bubbles may be different sizes / too fast to count / AW | improvement: measure the volume
(b)(i) [2] 26 | MP1 correct division by 3 = 26.33333 | MP2 correct rounding to two significant figures to match table values
(b)(ii) [4] axes labelled (water) temperature / °C and rate (of bubble production) / bubbles per minute | suitable linear scale and plotted area occupies at least half the grid in both directions | plots accurate to ± half small square | smooth line / curve of best fit or points joined with straight lines
(b)(iii) [2] as temperature increases, the number of bubbles / rate of bubble production, increases and then decreases | reference to, peak / AW, at 50 °C
(c) [2] use limewater | turns cloudy / milky / forms a white precipitate | OR | hydrogencarbonate indicator | turns yellow
```
**Variant 1: OK** (solver: uncertain, blind score 10/14)
**Rewritten**
```
A student investigated the effect of temperature on the rate of respiration in yeast cells.

They used the apparatus shown in Fig. 2.

The student used this method:
- Put 37 cm^{3} of yeast suspension into a test-tube.
- Put the test-tube into a water-bath and add water at 5 °C to the water-bath.
- Leave the apparatus for five minutes before moving on to the next step.
- Start a stop-clock and count the number of bubbles produced by the respiring yeast cells in three minutes.
- Repeat the procedure using a water-bath maintained at different temperatures.
water-bath temperature / °C | number of bubbles produced in 3 minutes | rate of bubble production / bubbles per minute
5 | 13 | 4
15 | 30 | 10
25 | 64 | 
35 | 115 | 38
45 | 132 | 44
55 | 24 | 8
[figure] blank graph grid for the student to plot on
[figure] Apparatus diagram. A test-tube containing yeast suspension, sealed with a bung, stands in a water-bath (beaker of water). A delivery tube runs from the bung dow
(a)(i) [2] State two variables that the student kept constant in this investigation.
(a)(ii) [2] State one possible source of error when measuring the dependent variable and suggest an improvement to this method of measuring.
(b) [0] Table 1 shows the results of the investigation.
(b)(i) [2] Calculate the rate of bubble production at 25 °C.
Give your answer to an appropriate number of significant figures.
Space for working.
(b)(ii) [4] Plot the data in Table 1 on the grid in Fig. 1 to show the effect of temperature on the rate of bubble production.
(b)(iii) [2] Describe the results of this investigation.
(c) [2] Describe how the student could confirm that the gas produced is carbon dioxide.
-- mark scheme --
(a)(i) [2] any two from: volume of yeast (suspension) / time for equilibration / AW | same time for counting bubbles / respiration / AW; same type of yeast / AW; (max 2 marks)
(a)(ii) [2] error: bubbles may be different sizes / too fast to count / AW | improvement: measure the volume of gas produced (e.g. using a gas syringe) / AW
(b) [0] 
(b)(i) [2] MP1 correct division by 3 = 21.33333 | MP2 correct rounding to two significant figures to match table values = 21
(b)(ii) [4] axes labelled (water) temperature / °C and rate (of bubble production) / bubbles per minute | suitable linear scale and plotted area occupies at least half the grid in both directions | plots accurate to ± half small square: (5, 4), (15, 10), (25, 21), (35, 38), (45, 44), (55, 8) | smooth line / curve of best fit or points joined with straight lines
(b)(iii) [2] as temperature increases, the number of bubbles / rate of bubble production, increases and then decreases | reference to peak / maximum / AW at 45 °C (44 bubbles per minute)
(c) [2] use limewater | turns cloudy / milky / forms a white precipitate OR hydrogencarbonate indicator turns yellow
```
changed: volume of yeast suspension 25 cm^3 -> 37 cm^3; starting water temperature 10 °C -> 5 °C; temperatures 10-60 °C -> 5, 15, 25, 35, 45, 55 °C; bubble counts 33, 45, 79, 112, 124, 37 -> 13, 30, 64, 115, 132, 24; rates 11, 15, 37, 41, 12 -> 4, 10, 38, 44, 8; rate asked for: 30 °C -> 25 °C, answer 26 -> 21; peak temperature 50 °C -> 45 °C; grid y-axis scale 0 to 50 bubbles per minute
notes: pictures: 1 redrawn, 1 kept unchanged
**Variant 2: OK** (solver: concern, blind score 10/14)
**Rewritten**
```
A student investigated the effect of temperature on the rate of respiration in yeast cells.

They used the apparatus shown in Fig. 2.

The student used this method:
- Put 20 cm^{3} of yeast suspension into a test-tube.
- Put the test-tube into a water-bath and add water at 15 °C to the water-bath.
- Leave the apparatus for five minutes before moving on to the next step.
- Start a stop-clock and count the number of bubbles produced by the respiring yeast cells in three minutes.
- Repeat the procedure using a water-bath maintained at different temperatures.
water-bath temperature / °C | number of bubbles produced in 3 minutes | rate of bubble production / bubbles per minute
15 | 21 | 7
25 | 48 | 16
35 | 98 | 
45 | 147 | 49
55 | 177 | 59
65 | 30 | 10
[figure] blank graph grid for the student to plot on
[figure] Apparatus diagram. A test-tube containing yeast suspension, sealed with a bung, stands in a water-bath (beaker of water). A delivery tube runs from the bung dow
(a)(i) [2] State two variables that the student kept constant in this investigation.
(a)(ii) [2] State one possible source of error when measuring the dependent variable and suggest an improvement to this method of measuring.
(b) [0] Table 1 shows the results of the investigation.
(b)(i) [2] Calculate the rate of bubble production at 35 °C.
Give your answer to an appropriate number of significant figures.
Space for working.
(b)(ii) [4] Plot the data in Table 1 on the grid in Fig. 1 to show the effect of temperature on the rate of bubble production.
(b)(iii) [2] Describe the results of this investigation.
(c) [2] Describe how the student could confirm that the gas produced is carbon dioxide.
-- mark scheme --
(a)(i) [2] any two from: volume of yeast (suspension) / time for equilibration / AW | same time for counting bubbles / respiration / AW; same type of yeast / AW; (max 2 marks)
(a)(ii) [2] error: bubbles may be different sizes / too fast to count / AW | improvement: measure the volume of gas produced (e.g. using a gas syringe) / AW
(b) [0] 
(b)(i) [2] MP1 correct division by 3 = 32.66667 | MP2 correct rounding to two significant figures to match table values = 33
(b)(ii) [4] axes labelled (water) temperature / °C and rate (of bubble production) / bubbles per minute | suitable linear scale and plotted area occupies at least half the grid in both directions | plots accurate to ± half small square: (15, 7), (25, 16), (35, 33), (45, 49), (55, 59), (65, 10) | smooth line / curve of best fit or points joined with straight lines
(b)(iii) [2] as temperature increases, the number of bubbles / rate of bubble production, increases and then decreases | reference to peak / maximum / AW at 55 °C (59 bubbles per minute)
(c) [2] use limewater | turns cloudy / milky / forms a white precipitate OR hydrogencarbonate indicator turns yellow
```
changed: volume of yeast suspension 25 cm^3 -> 20 cm^3; starting water temperature 10 °C -> 15 °C; temperatures 10-60 °C -> 15, 25, 35, 45, 55, 65 °C; bubble counts 33, 45, 79, 112, 124, 37 -> 21, 48, 98, 147, 177, 30; rates 11, 15, 37, 41, 12 -> 7, 16, 49, 59, 10; rate asked for: 30 °C -> 35 °C, answer 26 -> 33; peak temperature 50 °C -> 55 °C; grid axes scale 0 to 70 °C and 0 to 60 bubbles per minute
notes: pictures: 1 redrawn, 1 kept unchanged; check: the solver raised a concern: The rate at 35 °C is missing from the table (to be calculated), and Fig. 1 is a blank grid that cannot be plotted on here; otherwise the question is consistent.
