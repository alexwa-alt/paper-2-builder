# Structured questions: rewriting pilot (chemistry-p6, 17 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$3.07** (626,903 tokens in, 200,252 out, 114 calls) in 6.6 minutes.

## numbers

- Tried 17; the AI judged 10 applicable (not applicable: {'the original has no numbers to change': 6, 'The only number in the question is 1000, the fixed conversion 1 dm^{3} = 1000 cm^{3}, whic': 1}).
- Variants written: 20; passed every check: **18**; blind solver agreed: 9; uncertain (it lost marks on the original): 3; questions where it did: 2.
- Questions with at least one good variant: 10 of 10. Variants corrected by a repair call after failing a check: 4.
- 114 calls (about US$0.181 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the question is worth 4 marks in total; make it 17 to 17
  - 1 x the parts must be exactly (a), (b), (c), (d), (d)(i), (d)(ii), (e), (e)(i), (e)(ii), (f), (g) in that order, not (a)
  - 1 x the mark scheme is still wrong after the final check: (a) Mass for experiment 6 is 63.7-54.1 = 9.6 (correct) but experim

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| B | numbers | 2 | 2 | 4 | 4 | 100% |
| M | numbers | 5 | 5 | 10 | 8 | 80% |
| W | numbers | 3 | 3 | 6 | 6 | 100% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 1 | 1 | the question is worth N marks in total; make it N to N |
| 1 | 1 | the parts must be exactly (P), (P), (P), (P), (P), (P), (P), (P), (P), (P), (P) in that order, not (P) |
| 1 | 1 | the mark scheme is still wrong after the final check: (P) Mass for experiment N is N = N (P) but experiment N  |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 6 x the original has no numbers to change
- 1 x The only number in the question is N the fixed conversion N dm^{N } = N cm^{N }, which cannot be changed witho

## Every question

### numbers p6-4 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
Old concrete contains calcium carbonate. Calcium carbonate reacts with dilute hydrochloric acid.

CaCO3(s) + 2HCl(aq) → CaCl2(aq) + H2O(l) + CO2(g)
(a) [6] Plan an investigation to find which of two lumps of concrete contains the larger percentage of calcium carbonate. Your plan should include how you will use your results to determine which one of the two lumps has the larger percentage of calcium carbonate.

You have access to all common laboratory materials and a supply of dilute hydrochloric acid.
-- mark scheme --
(a) [6] any 6 from: | 1 equal / known / stated mass of concrete | 2 crush concrete / lumps | 3 add excess hydrochloric acid | THEN (mass left unreacted) | 4 filter | 5 wash and dry residue | 6 find mass of residue | 7 lower mass of residue has most calcium carbonate | OR (volume of gas made by end / in a set time) | 4 collect gas produced | 5 suitable apparatus to collect gas and measure volume named/drawn | 6 and measure volume / amount of gas formed | 7 larger volume of gas means more calcium carbonate | OR (mass lost) | 4 place container on balance / weigh before | 5 cotton wool in opening of container | 6 measure mass loss / weigh after | 7 bigger mass loss is more calcium carbonate | OR (mass calcium chloride made) | 4 filter | 5 evaporate (filtrate) to dryness | 6 measure mass solid calcium chloride | 7 bigger mass is more calcium carbonate | max 6
```
Not applicable: the original has no numbers to change

### numbers p6-5 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
Many indicators are coloured substances obtained from plants.

A student extracted the coloured substances from some berries using the method shown.
name of indicator | colour in acid | colour in alkali
anthocyanin | red | blue
bromothymol blue | yellow | blue
congo red | blue | red
methyl purple | purple | green
[figure] Three-stage method with arrows. Left: apparatus A, a mortar and pestle with berries being crushed ('the berries were crushed'). Middle: B, a tripod with a gauze
[figure] Beaker with a lid on top, containing chromatography paper hanging inside. A pencil baseline is drawn across the paper near the bottom. Labels: lid, beaker, chro
[figure] Two chromatogram strips, each with a baseline near the bottom. Dipped in dilute hydrochloric acid: two spots, upper one red, lower one blue. Dipped in aqueous s
(a) [3] Name the items of apparatus labelled A, B and C.
(b) [0] The student analysed the coloured solution using chromatography.
(b)(i) [2] Complete the diagram to show:
- where the spot of coloured solution should be placed on the paper
- the level of the solvent in the beaker.
(b)(ii) [1] Explain why pencil is used to draw the baseline on the chromatography paper.
(c) [0] The student made two chromatograms. After chromatography, one chromatogram was dipped in dilute hydrochloric acid and one was dipped in aqueous sodium hydroxide.

The results are shown.
(c)(i) [1] Determine the number of coloured substances in the solution obtained from the berries.
(c)(ii) [1] The table gives the colours of some indicators in acid and alkali.

Use the data in the table and the results to give a possible identity for one indicator in the berries.
-- mark scheme --
(a) [3] A mortar | B tripod | C (filter) funnel
(b)(i) [2] M1 spot shown anywhere on baseline | M2 solvent level shown anywhere under baseline but not below paper
(b)(ii) [1] pencil is not soluble / pencil does not run / smudge / dissolve / change results
(c)(i) [1] two
(c)(ii) [1] anthocyanin
```
Not applicable: the original has no numbers to change

### numbers p6-6 (applicable: True, control right: True, 12 calls, $1.200)
**Original**
```
A student investigated the temperature decrease when sodium hydrogencarbonate reacts with dilute hydrochloric acid.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 25 cm3 of dilute hydrochloric acid was poured into a conical flask.
- The initial temperature of the acid was measured using a thermometer.
- 1 g of sodium hydrogencarbonate was added to the conical flask. At the same time a stop-clock was started.
- The acid and sodium hydrogencarbonate mixture in the conical flask was stirred continuously using the thermometer.
- The temperature of the mixture after 1 minute was measured.
- The conical flask was rinsed with distilled water.

Experiment 2
- Experiment 1 was repeated using 2 g of sodium hydrogencarbonate instead of 1 g.

Experiment 3
- Experiment 1 was repeated using 3 g of sodium hydrogencarbonate instead of 1 g.

Experiment 4
- Experiment 1 was repeated using 5 g of sodium hydrogencarbonate instead of 1 g.

Experiment 5
- Experiment 1 was repeated using 6 g of sodium hydrogencarbonate instead of 1 g.

Experiment 6
- Experiment 1 was repeated using 7 g of sodium hydrogencarbonate instead of 1 g.
experiment | mass of sodium hydrogencarbonate /g | thermometer diagram | initial temperature of acid /°C | thermometer diagram | temperature after 1 minute /°C | temperature decrease /°C
1 | 1 | diagram |  | diagram |  | 
2 | 2 | diagram |  | diagram |  | 
3 | 3 | diagram |  | diagram |  | 
4 | 5 | diagram |  | diagram |  | 
5 | 6 | diagram |  | diagram |  | 
6 | 7 | diagram |  | diagram |  | 
[figure] Thermometer diagrams for each experiment. Initial-temperature thermometers (scale 20 to 30) show mercury levels at about 22 in experiments 1-3, about 22.5 in 4,
[figure] Empty graph grid. y-axis: temperature decrease /°C, 0 to 12 labelled every 2. x-axis: mass of sodium hydrogencarbonate /g, 0 to 7 labelled every 1. Fine minor g
(a) [4] Use the thermometer diagrams to complete the table and calculate the temperature decreases.
(b) [4] Plot the results from Experiments 1 to 6 on the grid.

Draw two best-fit straight lines through your points. The first straight line should be for the first three points and must pass through (0,0). The second straight line should be for the last three points and must be horizontal. Extend your straight lines so that they meet each other.
(c)(i) [3] From your graph, determine the temperature decrease and mass of sodium hydrogencarbonate where your two straight lines meet. Include appropriate units in your answer.

Show clearly on the grid how you worked out your answer.

temperature decrease = ..............................

mass of sodium hydrogencarbonate = ..............................
(c)(ii) [1] Explain why the temperature decrease becomes constant for high masses of sodium hydrogencarbonate.
(d) [2] The investigation was repeated with dilute hydrochloric acid of half the concentration, but the same volume.

Sketch on the grid the graph you would expect to obtain.

Label your line D.
(e) [4] Suggest two changes that could be made to the apparatus that would improve the accuracy of the results. For each change explain why it would improve the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [4] all temperatures and temperature changes completed and all temperatures and temperature changes recorded to the same precision (1) | all temperatures recorded correctly (22.0, 22.0, 22.0, 22.5, 23.0, 23.0) and (19.5, 17.0, 14.5, 13.5, 14.0, 14.0) (2) | all temperature changes calculated correctly (2.5, 5.0, 7.5, 9.0, 9.0, 9.0) (1)
(b) [4] all points plotted correctly | ruler drawn straight line through first 4 points | (ruler) drawn straight line through last three points | straight lines have been extended so that they meet / cross
(c)(i) [3] values read correctly from graph (9.0 °C and 3.6 g) | correct indication on graph | units (°C and g)
(c)(ii) [1] (all) acid used up / sodium hydrogen carbonate in excess
(d) [2] correct line should be identical to plotted line up to 1.8 g and then becomes horizontal. temp change of between 4.0 and 5.0 where line becomes horizontal / levels off (1) | mass of between 1.0 and 2.5 where line becomes horizontal / levels off (1)
(e) [4] change: use a pipette | explanation: more accurate than a measuring cylinder | change: use a polystyrene / styrofoam cup | explanation: insulator / reduces heat gain
```
**Variant 1: OK** (solver: agree, blind score 17/18)
**Rewritten**
```
A student investigated the temperature decrease when sodium hydrogencarbonate reacts with dilute hydrochloric acid.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 40 cm^{3} of dilute hydrochloric acid was poured into a conical flask.
- The initial temperature of the acid was measured using a thermometer.
- 0.5 g of sodium hydrogencarbonate was added to the conical flask. At the same time a stop-clock was started.
- The mixture in the conical flask was stirred continuously using the thermometer.
- The temperature of the mixture after 1 minute was measured.
- The conical flask was rinsed with distilled water.

Experiments 2 to 6
Experiment 1 was repeated using 1.5 g, 2.5 g, 4.5 g, 5.5 g and 6.5 g of sodium hydrogencarbonate in Experiments 2, 3, 4, 5 and 6 respectively, instead of 0.5 g.

The thermometer readings were as follows.
Initial temperature of the acid: Experiments 1, 2 and 3 all showed 28.0 °C; Experiment 4 showed 28.5 °C; Experiments 5 and 6 both showed 29.0 °C.
Temperature after 1 minute: Experiment 1 showed 26.5 °C; Experiment 2 showed 23.5 °C; Experiment 3 showed 20.5 °C; Experiment 4 showed 18.0 °C; Experiments 5 and 6 both showed 18.5 °C.
experiment | mass of sodium hydrogencarbonate / g | initial temperature of acid / °C | temperature after 1 minute / °C | temperature decrease / °C
1 | 0.5 |  |  | 
2 | 1.5 |  |  | 
3 | 2.5 |  |  | 
4 | 4.5 |  |  | 
5 | 5.5 |  |  | 
6 | 6.5 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [4] Use the thermometer readings given above to complete Table 1 and calculate the temperature decreases.
(b) [4] Plot the results from Experiments 1 to 6 on the grid in Fig. 1.

Draw two best-fit straight lines through your points. The first straight line should be for the first three points and must pass through (0,0). The second straight line should be for the last three points and must be horizontal. Extend your straight lines so that they meet each other.
(c)(i) [3] From your graph, determine the temperature decrease and mass of sodium hydrogencarbonate where your two straight lines meet. Include appropriate units in your answer.

Show clearly on the grid how you worked out your answer.

temperature decrease = ..............................

mass of sodium hydrogencarbonate = ..............................
(c)(ii) [1] Explain why the temperature decrease becomes constant for high masses of sodium hydrogencarbonate.
(d) [2] The investigation was repeated with dilute hydrochloric acid of half the concentration, but the same volume.

Sketch on the grid the graph you would expect to obtain.

Label your line D.
(e) [4] Suggest two changes that could be made to the apparatus that would improve the accuracy of the results. For each change explain why it would improve the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [4] all temperatures and temperature decreases completed, and all recorded to the same precision (1) | initial temperatures recorded correctly (28.0, 28.0, 28.0, 28.5, 29.0, 29.0) (1) | temperatures after 1 minute recorded correctly (26.5, 23.5, 20.5, 18.0, 18.5, 18.5) (1) | all temperature decreases calculated correctly (1.5, 4.5, 7.5, 10.5, 10.5, 10.5) (1)
(b) [4] all points plotted correctly (1) | ruler-drawn straight line through the first three points and (0,0) (1) | ruler-drawn horizontal straight line through the last three points (1) | straight lines have been extended so that they meet / cross (1)
(c)(i) [3] temperature decrease = 10.5 °C (accept 10.4 to 10.6) with correct unit °C | mass of sodium hydrogencarbonate = 3.5 g (accept 3.4 to 3.6) with correct unit g | working shown clearly on the grid, e.g. construction lines or marks dropped from the point where the two lines meet to both axes (ecf from the student's own lines)
(c)(ii) [1] (all) the acid is used up / sodium hydrogencarbonate is in excess
(d) [2] line D starts at (0,0) and follows the same initial gradient as the first line (3.0 °C/g), i.e. it lies on the first line up to where it levels off | line D then becomes horizontal at a plateau of 5.25 °C (accept 5.0 to 5.5 °C) at a mass of 1.75 g (accept 1.6 to 1.9 g), which is to the left of and lower than the original plateau (ecf from the student's own values in (c)(i))
(e) [4] change: use a pipette / burette to measure the acid (1) | explanation: more accurate than a measuring cylinder (1) | change: use a polystyrene / styrofoam cup (with a lid) (1) | explanation: insulator / reduces heat gain from the surroundings (1)
```
changed: volume of acid 25 cm^{3} -> 40 cm^{3}; masses of sodium hydrogencarbonate 1, 2, 3, 5, 6, 7 g -> 0.5, 1.5, 2.5, 4.5, 5.5, 6.5 g; initial temperatures -> 28.0, 28.0, 28.0, 28.5, 29.0, 29.0 °C; temperatures after 1 minute -> 26.5, 23.5, 20.5, 18.0, 18.5, 18.5 °C; temperature decreases -> 1.5, 4.5, 7.5, 10.5, 10.5, 10.5 °C; meeting point 9.0 °C and 3.6 g -> 10.5 °C and 3.5 g; part (d) expected plateau -> 5.0 to 5.5 °C at 1.6 to 1.9 g
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 1 redrawn, 1 described in words; check: Thermometer diagrams are replaced by stated readings, so the reading-a-scale skill is lost in (a). Also, the original's fourth point (5 g) falls just after the break whereas the variant's (4.5 g) is...; check: the mark scheme was corrected after review ((d) Half-concentration plateau should be 10.5/2 = 5.25 °C, which fits 5.0–5.5, but the plateau mass should be half of...); check: the mark scheme was corrected after review ((d) says line D has the same gradient as the first line (3.0 °C/g) and plateaus at 5.0 to 5.5 °C at 1.6 to 1.9 g. The...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value recomputes correctly: the decreases are 1.5, 4.5, 7.5, 10.5, 10.5 and 10.5 °C, the gradient is 3.0 °C/g, the lines meet at 10.5...)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-q1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-q1.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-q2.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-q2.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-q3.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-q3.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-ms1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-1-ms1.png)
**Variant 2: OK** (solver: concern, blind score 18/18)
**Rewritten**
```
A student investigated the temperature decrease when sodium hydrogencarbonate reacts with dilute hydrochloric acid.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 50 cm^{3} of dilute hydrochloric acid was poured into a conical flask.
- The initial temperature of the acid was measured using a thermometer.
- 0.8 g of sodium hydrogencarbonate was added to the conical flask. At the same time a stop-clock was started.
- The mixture in the conical flask was stirred continuously using the thermometer.
- The temperature of the mixture after 1 minute was measured.
- The conical flask was rinsed with distilled water.

Experiments 2 to 6
Experiment 1 was repeated using 1.6 g, 2.4 g, 3.6 g, 4.8 g and 6.4 g of sodium hydrogencarbonate in Experiments 2, 3, 4, 5 and 6 respectively, instead of 0.8 g.

The thermometer readings were as follows.
Initial temperature of the acid: Experiments 1, 2 and 3 all showed 18.0 °C; Experiments 4 and 5 both showed 18.5 °C; Experiment 6 showed 19.0 °C.
Temperature after 1 minute: Experiment 1 showed 15.2 °C; Experiment 2 showed 12.4 °C; Experiment 3 showed 9.6 °C; Experiments 4 and 5 both showed 8.7 °C; Experiment 6 showed 9.2 °C.
experiment | mass of sodium hydrogencarbonate / g | initial temperature of acid / °C | temperature after 1 minute / °C | temperature decrease / °C
1 | 0.8 |  |  | 
2 | 1.6 |  |  | 
3 | 2.4 |  |  | 
4 | 3.6 |  |  | 
5 | 4.8 |  |  | 
6 | 6.4 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [4] Use the thermometer readings given above to complete Table 1 and calculate the temperature decreases.
(b) [4] Plot the results from Experiments 1 to 6 on the grid in Fig. 1.

Draw two best-fit straight lines through your points. The first straight line should be for the first three points and must pass through (0,0). The second straight line should be for the last three points and must be horizontal. Extend your straight lines so that they meet each other.
(c)(i) [3] From your graph, determine the temperature decrease and mass of sodium hydrogencarbonate where your two straight lines meet. Include appropriate units in your answer.

Show clearly on the grid how you worked out your answer.

temperature decrease = ..............................

mass of sodium hydrogencarbonate = ..............................
(c)(ii) [1] Explain why the temperature decrease becomes constant for high masses of sodium hydrogencarbonate.
(d) [2] The investigation was repeated with dilute hydrochloric acid of half the concentration, but the same volume.

Sketch on the grid the graph you would expect to obtain.

Label your line D.
(e) [4] Suggest two changes that could be made to the apparatus that would improve the accuracy of the results. For each change explain why it would improve the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [4] all temperatures and temperature decreases completed, and all recorded to the same precision (1) | initial temperatures recorded correctly (18.0, 18.0, 18.0, 18.5, 18.5, 19.0) (1) | temperatures after 1 minute recorded correctly (15.2, 12.4, 9.6, 8.7, 8.7, 9.2) (1) | all temperature decreases calculated correctly (2.8, 5.6, 8.4, 9.8, 9.8, 9.8) (1)
(b) [4] all points plotted correctly (1) | ruler-drawn straight line through the first three points and (0,0) (1) | ruler-drawn horizontal straight line through the last three points (1) | straight lines have been extended so that they meet / cross (1)
(c)(i) [3] temperature decrease = 9.8 °C (accept 9.7–9.9 °C if consistent with the candidate's own lines; correct unit °C required) | mass of sodium hydrogencarbonate = 2.8 g (accept 2.7–2.9 g if consistent with the candidate's own lines; correct unit g required) | clear indication on the grid of how the values were read, e.g. construction lines drawn from the intersection of the two lines to both axes
(c)(ii) [1] (all) the acid is used up / sodium hydrogencarbonate is in excess
(d) [2] line starts with the same gradient as the plotted first line (3.5 °C/g) from (0,0) and then becomes horizontal (a plateau lower than the original) | plateau at half the original temperature decrease, 4.9 °C (accept 4.5–5.5 °C), reached at half the original mass, 1.4 g (accept 1.2–1.6 g)
(e) [4] change: use a pipette / burette to measure the acid (1) | explanation: more accurate than a measuring cylinder (1) | change: use a polystyrene / styrofoam cup (with a lid) (1) | explanation: insulator / reduces heat gain from the surroundings (1)
```
changed: volume of acid 25 cm^{3} -> 50 cm^{3}; masses of sodium hydrogencarbonate 1, 2, 3, 5, 6, 7 g -> 0.8, 1.6, 2.4, 3.6, 4.8, 6.4 g; initial temperatures -> 18.0, 18.0, 18.0, 18.5, 18.5, 19.0 °C; temperatures after 1 minute -> 15.2, 12.4, 9.6, 8.7, 8.7, 9.2 °C; temperature decreases -> 2.8, 5.6, 8.4, 9.8, 9.8, 9.8 °C; meeting point 9.0 °C and 3.6 g -> 9.8 °C and 2.8 g; part (d) expected plateau -> 4.5 to 5.5 °C at 1.2 to 1.6 g
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; pictures: 1 redrawn, 1 described in words; check: the solver raised a concern: The initial temperatures of the acid differ between experiments (18.0, 18.5, 19.0 °C), which is a minor inconsistency but is handled by calculating the decrease for each experiment.; check: Thermometer diagrams are replaced by stated readings, so the reading-a-scale skill is lost in (a). The 4th and 5th points both lie on the plateau, so the last three points are 4.8 g, 6.4 g and 3.6 g...; check: the mark scheme was corrected after review ((c)(i) mass: the first line has gradient 3.5 °C/g (2.8/0.8), so it reaches 9.8 °C at 9.8/3.5 = 2.8 g, which is correct....)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-q1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-q1.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-q2.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-q2.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-q3.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-q3.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-ms1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-6-numbers-2-ms1.png)

### numbers p6-10 (applicable: True, control right: False, 12 calls, $1.249)
**Original**
```
A student investigated the volume of gas made when sodium carbonate reacts with dilute hydrochloric acid.

Five experiments were carried out using the apparatus shown.

Experiment 1
- Using a measuring cylinder, 16 cm3 of dilute hydrochloric acid was poured into a boiling tube.
- The apparatus was set up as shown in the diagram.
- The bung was removed from the boiling tube.
- 2.5 g of sodium carbonate was added to the boiling tube and the bung was immediately replaced.
- When no more gas was being collected, the volume of gas in the measuring cylinder was measured.

Experiment 2
- Experiment 1 was repeated using 14 cm3 of dilute hydrochloric acid instead of 16 cm3.

Experiment 3
- Experiment 2 was repeated using 12 cm3 of dilute hydrochloric acid instead of 14 cm3.

Experiment 4
- Experiment 3 was repeated using 10 cm3 of dilute hydrochloric acid instead of 12 cm3.

Experiment 5
- Experiment 4 was repeated using 6 cm3 of dilute hydrochloric acid instead of 10 cm3.
experiment | volume of dilute hydrochloric acid / cm3 | inverted measuring cylinder diagram | volume of gas collected / cm3
1 |  | diagram | 
2 |  | diagram | 
3 |  | diagram | 
4 |  | diagram | 
5 |  | diagram | 
[figure] Boiling tube closed with a bung, rubber delivery tube leading into a trough of water, ending under an inverted 100 cm3 measuring cylinder held by a clamp.
[figure] Inverted scales with grey liquid level. Exp 1: labels 40, 50, 60, level just below 50. Exp 2: 40, 50, 60, level just below 50 (slightly lower than 1 region). Ex
[figure] Blank graph grid. x-axis: volume of dilute hydrochloric acid / cm3 from 4 to 16 labelled every 2. y-axis labelled volume of gas collected / cm3 with no scale; s
(a) [3] Use the information in the description of the experiments and the inverted measuring cylinder diagrams to complete the table.
(b) [4] Write a suitable scale on the y-axis and plot the results from Experiments 1 to 5 on the grid. Draw a straight line of best fit.
(c)(i) [2] From your graph, deduce the volume of gas that would be collected if 7 cm3 of dilute hydrochloric acid was used.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The volume of gas made per cm3 of dilute hydrochloric acid can be calculated using the equation shown.

volume of gas per cm3 of acid = volume of gas collected in cm3 / volume of acid in cm3

Use this equation and your answer to (c)(i) to calculate the volume of gas made per cm3 of dilute hydrochloric acid.
(d) [0] The bung was removed and then replaced immediately after the sodium carbonate was added to the boiling tube.
(d)(i) [1] Explain why the bung must be replaced immediately after the sodium carbonate is added to the boiling tube.
(d)(ii) [2] Explain how the apparatus could be altered so that the bung does not have to be removed. You may draw a diagram to explain your answer.
(e) [1] State one advantage of using a burette rather than a measuring cylinder to measure the volume of the dilute hydrochloric acid.
(f) [2] In Experiments 1 to 5, the sodium carbonate was in excess.

Sketch on the grid the graph you would expect if all of the experiments were repeated using dilute hydrochloric acid of half the concentration.

Label your line F.
-- mark scheme --
(a) [3] all volumes of dilute hydrochloric acid correct (16, 14, 12, 10, 6) | all volumes recorded correctly, 4 correct scores 1 (56, 49, 44, 37, 26) [2 marks]
(b) [4] suitable scale for y-axis | plotting - all 5 correct scores 2, 4 correct scores 1 | line drawn is a straight line of best fit
(c)(i) [2] correct reading from graph (usually 29 cm3) | working shown on graph
(c)(ii) [1] answer to (c)(i) ÷ 7
(d)(i) [1] gas escapes before bung is replaced / so that gas does not escape
(d)(ii) [2] either: place one reagent in tube inside boiling tube / flask | tip / shake tube to start reaction | OR: use a divided flask | tip flask to start reaction
(e) [1] more accurate
(f) [2] line drawn is below plotted line | volumes are half of the values of plotted line
```
**Variant 1: OK** (solver: uncertain, blind score 16/16)
**Rewritten**
```
A student investigated the volume of gas made when sodium carbonate reacts with dilute hydrochloric acid.

Six experiments were carried out. In each experiment the apparatus was a boiling tube closed with a bung. A rubber delivery tube led from the bung into a trough of water and ended under an inverted 150 cm^{3} measuring cylinder full of water, held by a clamp.

Experiment 1
- Using a measuring cylinder, 24 cm^{3} of dilute hydrochloric acid was poured into the boiling tube.
- The apparatus was set up as described.
- The bung was removed from the boiling tube.
- 3.5 g of sodium carbonate was added to the boiling tube and the bung was immediately replaced.
- When no more gas was being collected, the volume of gas in the inverted measuring cylinder was measured from its scale.

Experiment 2
- Experiment 1 was repeated using 21 cm^{3} of dilute hydrochloric acid instead of 24 cm^{3}.

Experiment 3
- Experiment 2 was repeated using 18 cm^{3} of dilute hydrochloric acid instead of 21 cm^{3}.

Experiment 4
- Experiment 3 was repeated using 15 cm^{3} of dilute hydrochloric acid instead of 18 cm^{3}.

Experiment 5
- Experiment 4 was repeated using 12 cm^{3} of dilute hydrochloric acid instead of 15 cm^{3}.

Experiment 6
- Experiment 5 was repeated using 8 cm^{3} of dilute hydrochloric acid instead of 12 cm^{3}.

The readings on the scale of the inverted measuring cylinder showed that the volumes of gas collected in Experiments 1 to 6 were 79 cm^{3}, 69 cm^{3}, 60 cm^{3}, 50 cm^{3}, 39 cm^{3} and 27 cm^{3} respectively.
experiment | volume of dilute hydrochloric acid / cm^{3} | volume of gas collected / cm^{3}
1 |  | 
2 |  | 
3 |  | 
4 |  | 
5 |  | 
6 |  | 
[figure] blank graph grid for the student to plot on
(a) [3] Use the information in the description of the experiments to complete Table 1.
(b) [4] On the grid in Fig. 1, label the x-axis 'volume of dilute hydrochloric acid / cm^{3}' and the y-axis 'volume of gas collected / cm^{3}'. Write a suitable scale on each axis and plot the results from Experiments 1 to 6 on the grid. Draw a straight line of best fit.
(c)(i) [2] From your graph, deduce the volume of gas that would be collected if 10 cm^{3} of dilute hydrochloric acid was used.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The volume of gas made per cm^{3} of dilute hydrochloric acid can be calculated using the equation shown.

volume of gas per cm^{3} of acid = volume of gas collected in cm^{3} / volume of acid in cm^{3}

Use this equation and your answer to (c)(i) to calculate the volume of gas made per cm^{3} of dilute hydrochloric acid.
(d) [0] The bung was removed and then replaced immediately after the sodium carbonate was added to the boiling tube.
(d)(i) [1] Explain why the bung must be replaced immediately after the sodium carbonate is added to the boiling tube.
(d)(ii) [2] Explain how the apparatus could be altered so that the bung does not have to be removed. You may draw a diagram to explain your answer.
(e) [1] State one advantage of using a burette rather than a measuring cylinder to measure the volume of the dilute hydrochloric acid.
(f) [2] In Experiments 1 to 6, the sodium carbonate was in excess.

Sketch on the grid the graph you would expect if all of the experiments were repeated using dilute hydrochloric acid of half the concentration.

Label your line F.
-- mark scheme --
(a) [3] B1 all volumes of dilute hydrochloric acid correct (24, 21, 18, 15, 12, 8) | B1 at least 5 of the 6 volumes of gas correct | B1 all six volumes of gas correct (79, 69, 60, 50, 39, 27)
(b) [4] B1 suitable scales on both axes (plots occupy more than half of the grid, sensible divisions) | B1 at least 5 of the 6 points plotted correctly | B1 all 6 points plotted correctly | B1 straight line of best fit drawn (ignore extension of the line)
(c)(i) [2] B1 correct reading from the graph (33 cm^{3}, accept 32 to 34) | B1 working shown on the grid (construction lines from 10 cm^{3} on the x-axis to the line and across to the y-axis)
(c)(ii) [1] A1 answer to (c)(i) ÷ 10 (3.3 for a reading of 33; ecf from (c)(i))
(d) [0] 
(d)(i) [1] B1 gas escapes before the bung is replaced / so that gas does not escape
(d)(ii) [2] B1 either: place one reagent in a small tube inside the boiling tube / flask OR: use a divided flask | B1 tip / shake the tube (or tip the flask) to start the reaction
(e) [1] B1 more accurate
(f) [2] B1 line drawn below the plotted line | B1 volumes are half of the values of the plotted line (gradient half as steep)
```
changed: number of experiments 5 -> 6; measuring cylinder 100 cm^3 -> 150 cm^3; mass of sodium carbonate 2.5 g -> 3.5 g; acid volumes 16, 14, 12, 10, 6 cm^3 -> 24, 21, 18, 15, 12, 8 cm^3; gas volumes -> 79, 69, 60, 50, 39, 27 cm^3; interpolation volume 7 cm^3 -> 10 cm^3 (answer 33 cm^3, 3.3 cm^3 per cm^3); (f) and (c)(ii) mark points recalculated
notes: pictures: 1 redrawn, 2 described in words; check: skills or steps differ from the original (Gas volumes are given in the text rather than read from inverted measuring cylinder diagrams, so the (a) skill of reading a scale is lost....); check: the mark scheme was corrected after review ((c)(i) 33 cm3 is not what the data give. The line through 24→79, 18→60, 12→39, 8→27 has a gradient of about 3.2 to 3.3...)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-q1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-q1.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-q2.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-q2.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-q3.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-q3.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-ms1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-1-ms1.png)
**Variant 2: OK** (solver: concern, blind score 16/16)
**Rewritten**
```
A student investigated the volume of gas made when sodium carbonate reacts with dilute hydrochloric acid.

Six experiments were carried out. In each experiment the apparatus was a boiling tube closed with a bung. A rubber delivery tube led from the bung into a trough of water and ended under an inverted 250 cm^{3} measuring cylinder full of water, held by a clamp.

Experiment 1
- Using a measuring cylinder, 32 cm^{3} of dilute hydrochloric acid was poured into the boiling tube.
- The apparatus was set up as described.
- The bung was removed from the boiling tube.
- 3.8 g of sodium carbonate was added to the boiling tube and the bung was immediately replaced.
- When no more gas was being collected, the volume of gas in the inverted measuring cylinder was measured from its scale.

Experiment 2
- Experiment 1 was repeated using 28 cm^{3} of dilute hydrochloric acid instead of 32 cm^{3}.

Experiment 3
- Experiment 2 was repeated using 24 cm^{3} of dilute hydrochloric acid instead of 28 cm^{3}.

Experiment 4
- Experiment 3 was repeated using 18 cm^{3} of dilute hydrochloric acid instead of 24 cm^{3}.

Experiment 5
- Experiment 4 was repeated using 14 cm^{3} of dilute hydrochloric acid instead of 18 cm^{3}.

Experiment 6
- Experiment 5 was repeated using 10 cm^{3} of dilute hydrochloric acid instead of 14 cm^{3}.

The readings on the scale of the inverted measuring cylinder showed that the volumes of gas collected in Experiments 1 to 6 were 166 cm^{3}, 146 cm^{3}, 125 cm^{3}, 94 cm^{3}, 73 cm^{3} and 52 cm^{3} respectively.
experiment | volume of dilute hydrochloric acid / cm^{3} | volume of gas collected / cm^{3}
1 |  | 
2 |  | 
3 |  | 
4 |  | 
5 |  | 
6 |  | 
[figure] blank graph grid for the student to plot on
(a) [3] Use the information in the description of the experiments to complete Table 1.
(b) [4] On the grid in Fig. 1, label the x-axis 'volume of dilute hydrochloric acid / cm^{3}' and the y-axis 'volume of gas collected / cm^{3}'. Write a suitable scale on each axis and plot the results from Experiments 1 to 6 on the grid. Draw a straight line of best fit.
(c)(i) [2] From your graph, deduce the volume of gas that would be collected if 22 cm^{3} of dilute hydrochloric acid was used.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The volume of gas made per cm^{3} of dilute hydrochloric acid can be calculated using the equation shown.

volume of gas per cm^{3} of acid = volume of gas collected in cm^{3} / volume of acid in cm^{3}

Use this equation and your answer to (c)(i) to calculate the volume of gas made per cm^{3} of dilute hydrochloric acid.
(d) [0] The bung was removed and then replaced immediately after the sodium carbonate was added to the boiling tube.
(d)(i) [1] Explain why the bung must be replaced immediately after the sodium carbonate is added to the boiling tube.
(d)(ii) [2] Explain how the apparatus could be altered so that the bung does not have to be removed. You may draw a diagram to explain your answer.
(e) [1] State one advantage of using a burette rather than a measuring cylinder to measure the volume of the dilute hydrochloric acid.
(f) [2] In Experiments 1 to 6, the sodium carbonate was in excess.

Sketch on the grid the graph you would expect if all of the experiments were repeated using dilute hydrochloric acid of half the concentration.

Label your line F.
-- mark scheme --
(a) [3] B1 all volumes of dilute hydrochloric acid correct (32, 28, 24, 18, 14, 10) | B1 at least 5 of the 6 volumes of gas correct | B1 all six volumes of gas correct (166, 146, 125, 94, 73, 52)
(b) [4] B1 suitable scales on both axes (plots occupy more than half of the grid, sensible divisions) | B1 at least 5 of the 6 points plotted correctly | B1 all 6 points plotted correctly | B1 straight line of best fit drawn (ignore extension of the line)
(c)(i) [2] B1 reads the volume of gas from the line of best fit at 22 cm3 of acid: about 115 cm3 (data give 114.7 cm3). Accept 113 to 117 cm3. The value must agree with the student's own line (ecf). | B1 working shown on the grid: a vertical line from 22 cm3 on the x-axis up to the line, then a horizontal line across to the y-axis (or a clear mark on the line at x = 22).
(c)(ii) [1] B1 answer to (c)(i) ÷ 22, e.g. 115 / 22 = 5.2 cm3 per cm3 of acid. Accept 5.1 to 5.3 for readings of 113 to 117. ecf from (c)(i). Accept 2 or 3 significant figures.
(d) [0] 
(d)(i) [1] B1 gas escapes before the bung is replaced / so that gas does not escape
(d)(ii) [2] B1 either: place one reagent in a small tube inside the boiling tube / flask OR: use a divided flask | B1 tip / shake the tube (or tip the flask) to start the reaction
(e) [1] B1 more accurate
(f) [2] B1 line drawn below the plotted line | B1 volumes are half of the values of the plotted line (gradient half as steep)
```
changed: number of experiments 5 -> 6; measuring cylinder 100 cm^3 -> 250 cm^3; mass of sodium carbonate 2.5 g -> 3.8 g; acid volumes 16, 14, 12, 10, 6 cm^3 -> 32, 28, 24, 18, 14, 10 cm^3; gas volumes -> 166, 146, 125, 94, 73, 52 cm^3; interpolation volume 7 cm^3 -> 22 cm^3 (answer 115 cm^3, 5.2 cm^3 per cm^3); (f) and (c)(ii) mark points recalculated
notes: pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: Fig. 1 (the blank grid) is not provided, so the graph parts are described rather than drawn. Also, the data are consistent with the carbonate being in excess for all experiments, which is fine, but...; check: skills or steps differ from the original (Gas volumes are given in the text rather than read from diagrams, and there are six experiments. The acid volumes change by uneven steps...); check: the mark scheme was corrected after review ((c)(i) 115 cm3 does not match the data. Interpolating between 24→125 and 18→94 gives about 115 at 22 cm3 only if...); check: the mark scheme was corrected after review ((c)(i) The working '94 + 4 × 31/6 = 114.7' is wrong. Between 18 cm3 (94) and 24 cm3 (125) the gradient is 31/6, so at...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer's interpolation was wrong: 22 cm3 is only 2 cm3 below 24 cm3 (125 cm3 of gas), so the gas volume is 125 - 2 x 5.17 = about...)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-q1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-q1.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-q2.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-q2.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-q3.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-q3.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-ms1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-10-numbers-2-ms1.png)

### numbers p6-12 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
The mineral epsomite contains hydrated magnesium sulfate. When epsomite is heated strongly, it loses water and eventually becomes anhydrous magnesium sulfate.
(a) [6] Plan an investigation to find the percentage by mass of water in a sample of epsomite. Your plan should include how you would calculate the percentage by mass of water in epsomite. You have access to common laboratory apparatus.
-- mark scheme --
(a) [6] any 6 from: | weighed sample / stated mass (e.g. 5 g) / known mass of epsomite | in a crucible | heated (strongly using a Bunsen burner / spirit burner) | reweigh | heat again, reweigh, continue until mass stops changing | calculate mass of water lost by original mass – final mass | calculate percentage water by 100 × mass water / original mass
```
Not applicable: the original has no numbers to change

### numbers p6-14 (applicable: True, control right: True, 12 calls, $1.435)
**Original**
```
A student investigated the rate at which hydrogen gas was made when magnesium reacted with dilute sulfuric acid.

Five experiments were carried out using the apparatus shown.

Experiment 1
- Using a measuring cylinder, 25 cm3 of dilute sulfuric acid was poured into a conical flask.
- Using a different measuring cylinder, 30 cm3 of distilled water was poured into the conical flask.
- The apparatus was set up as shown in the diagram.
- The bung was removed from the conical flask.
- A coiled length of magnesium ribbon was added to the conical flask, the bung was replaced immediately and a timer started.
- The volume of gas collected in the inverted measuring cylinder after 30 seconds was measured.

Experiment 2
- Experiment 1 was repeated using 20 cm3 of distilled water instead of 30 cm3.

Experiment 3
- Experiment 1 was repeated using 10 cm3 of distilled water instead of 30 cm3.

Experiment 4
- Experiment 1 was repeated using 5 cm3 of distilled water instead of 30 cm3.

Experiment 5
- Experiment 1 was repeated without adding any distilled water to the dilute sulfuric acid.
experiment | volume of dilute sulfuric acid / cm3 | volume of distilled water / cm3 | inverted measuring cylinder diagram | volume of gas collected in 30 seconds / cm3
1 |  |  | diagram | 
2 |  |  | diagram | 
3 |  |  | diagram | 
4 |  |  | diagram | 
5 |  |  | diagram | 
[figure] Conical flask with bung and rubber delivery tube leading into a trough of water; an inverted 100 cm3 measuring cylinder held by a clamp collects gas over water.
[figure] Five inverted cylinder scales (numbers increase downward) with gas/liquid level shading. Exp 1: scale 10, 20, 30, level just below 10 (about 10). Exp 2: scale 1
[figure] Blank graph grid. x-axis: volume of distilled water / cm3, 0 to 40 labelled every 5. y-axis: volume of gas collected in 30 seconds / cm3, 0 to 100 labelled ever
[figure] Conical flask with bung and delivery tube. A glass divider inside separates dilute sulfuric acid on one side from coiled magnesium on the other. Labels: glass d
(a) [4] Use the information in the description of the experiments and the inverted measuring cylinder diagrams to complete the table.
(b) [3] Plot the results from Experiments 1 to 5 on the grid. Draw a smooth curve of best fit.
(c) [2] Extrapolate (extend) the line on your graph and deduce the volume of gas that would be collected in 30 seconds if 35 cm3 of distilled water was added to the dilute sulfuric acid.
(d) [0] The rate of reaction can be calculated using the equation shown.
rate of reaction = volume of gas collected / time taken to collect the gas
(d)(i) [2] Use this equation to calculate the rate of reaction in Experiment 3. Give the units for the rate you have calculated.
rate =
units =
(d)(ii) [1] State which Experiment, 1, 2, 3, 4 or 5, had the highest rate of reaction.
(e) [0] The volume of the dilute sulfuric acid was measured using a measuring cylinder. A 25 cm3 pipette could have been used instead of a measuring cylinder.
(e)(i) [1] State one advantage of using a 25 cm3 pipette instead of a measuring cylinder.
(e)(ii) [1] State one disadvantage of using a 25 cm3 pipette instead of a measuring cylinder.
(f) [1] Name another item of apparatus, which can be used instead of an inverted measuring cylinder, to collect and measure the volume of gas made in the reaction.
(g) [2] The diagram shows a modified conical flask that could be used in this investigation.
Explain the advantage of using this type of conical flask instead of the type used in the investigation.
-- mark scheme --
(a) [4] all experiments have volume of sulfuric acid of 25 cm3 | all volumes of water correct (30, 20, 10, 5, 0) and all volumes given to the same precision | all volume of gas collected correct (10, 19, 38, 61, 95), four volumes correct scores 1 (2 marks)
(b) [3] plotting - all 5 correct scores 2, 4 correct scores 1 (2 marks) | suitable best fit curve
(c) [2] appropriate extrapolation of line to 35 | correct reading from extrapolation
(d)(i) [2] correct calculation of volume for experiment 3; 38 / 30 = 1.27) | cm3 / s
(d)(ii) [1] 5
(e)(i) [1] more accurate
(e)(ii) [1] slower / takes more time
(f) [1] (gas) syringe
(g) [2] any 2 from: | The reaction can be started by tipping the flask | do not have to replace / remove the bung | so no gas escapes (while the bung is being removed / replaced)
```
**Variant 1: OK** (solver: concern, blind score 17/17)
**Rewritten**
```
A student investigated the rate at which hydrogen gas was made when magnesium reacted with dilute sulfuric acid. Five experiments were carried out. In each experiment the gas was collected in an inverted measuring cylinder in a trough of water. A rubber delivery tube led from the bung of a conical flask into the cylinder, which was held by a clamp. The scale on the inverted measuring cylinder has numbers that increase downwards.

Experiment 1
- Using a measuring cylinder, 15 cm^{3} of dilute sulfuric acid was poured into a conical flask.
- Using a different measuring cylinder, 28 cm^{3} of distilled water was poured into the conical flask.
- The apparatus was set up. The bung was removed from the conical flask.
- A coiled length of magnesium ribbon was added to the conical flask, the bung was replaced immediately and a timer started.
- The volume of gas collected in the inverted measuring cylinder after 15 seconds was measured.

Experiment 2: Experiment 1 was repeated using 21 cm^{3} of distilled water instead of 28 cm^{3}.
Experiment 3: Experiment 1 was repeated using 14 cm^{3} of distilled water instead of 28 cm^{3}.
Experiment 4: Experiment 1 was repeated using 7 cm^{3} of distilled water instead of 28 cm^{3}.
Experiment 5: Experiment 1 was repeated without adding any distilled water to the dilute sulfuric acid.

The gas levels read from the inverted measuring cylinder after 15 seconds were: Experiment 1, 13 cm^{3}; Experiment 2, 27 cm^{3}; Experiment 3, 46 cm^{3}; Experiment 4, 69 cm^{3}; Experiment 5, 92 cm^{3}.
experiment | volume of dilute sulfuric acid / cm^{3} | volume of distilled water / cm^{3} | volume of gas collected in 15 seconds / cm^{3}
1 |  |  | 
2 |  |  | 
3 |  |  | 
4 |  |  | 
5 |  |  | 
[figure] blank graph grid for the student to plot on
[figure] Conical flask with bung and delivery tube. A glass divider inside separates dilute sulfuric acid on one side from coiled magnesium on the other. Labels: glass d
(a) [4] Use the information in the description of the experiments and the gas levels given to complete Table 1.
(b) [3] Plot the results from Experiments 1 to 5 on the grid in Fig. 1. Draw a smooth curve of best fit.
(c) [2] Extrapolate (extend) the line on your graph and deduce the volume of gas that would be collected in 15 seconds if 33 cm^{3} of distilled water was added to the dilute sulfuric acid.
(d) [0] The rate of reaction can be calculated using the equation shown.
rate of reaction = volume of gas collected / time taken to collect the gas
(d)(i) [2] Use this equation to calculate the rate of reaction in Experiment 3. Give the units for the rate you have calculated.
(d)(ii) [1] State which Experiment, 1, 2, 3, 4 or 5, had the highest rate of reaction.
(e) [0] The volume of the dilute sulfuric acid was measured using a measuring cylinder. A 15 cm^{3} pipette could have been used instead of a measuring cylinder.
(e)(i) [1] State one advantage of using a 15 cm^{3} pipette instead of a measuring cylinder.
(e)(ii) [1] State one disadvantage of using a 15 cm^{3} pipette instead of a measuring cylinder.
(f) [1] Name another item of apparatus, which can be used instead of an inverted measuring cylinder, to collect and measure the volume of gas made in the reaction.
(g) [2] Fig. 2 shows a modified conical flask that could be used in this investigation. Explain the advantage of using this type of conical flask instead of the type used in the investigation.
-- mark scheme --
(a) [4] B1 all experiments have volume of sulfuric acid of 15 cm^{3} | B1 all volumes of water correct (28, 21, 14, 7, 0) and all given to the same precision | B1 four volumes of gas collected correct (13, 27, 46, 69, 92) | B1 all five volumes of gas collected correct
(b) [3] B1 plotting: four points correct | B1 plotting: all 5 points correct | B1 suitable smooth best fit curve
(c) [2] B1 curve extended smoothly beyond the point at 28 cm^{3} of water to 33 cm^{3}, continuing the downward trend of the plotted data (gas volume still falling as water volume increases, with the gradient getting gradually smaller); not a sudden change in direction and not rising | B1 correct reading of gas volume from the student's own extrapolated curve at 33 cm^{3} of water: about 8 cm^{3} (accept 5 to 10 cm^{3}; the value must be below 13 cm^{3}, the volume at 28 cm^{3} of water, and must match the student's curve on their own axes, so allow ecf)
(d) [0] 
(d)(i) [2] C1 correct calculation using 46 cm^{3} for Experiment 3: 46 / 15 = 3.07 (accept 3.1) | B1 units: cm^{3} / s
(d)(ii) [1] B1 5
(e) [0] 
(e)(i) [1] B1 more accurate
(e)(ii) [1] B1 slower / takes more time
(f) [1] B1 (gas) syringe
(g) [2] B1 the reaction can be started by tipping the flask / do not have to remove / replace the bung | B1 so no gas escapes (while the bung is being removed / replaced)
```
changed: volume of acid 25 cm^{3} -> 15 cm^{3}; volumes of distilled water 30, 20, 10, 5, 0 cm^{3} -> 28, 21, 14, 7, 0 cm^{3}; time 30 s -> 15 s; gas volumes 10, 19, 38, 61, 95 cm^{3} -> 13, 27, 46, 69, 92 cm^{3}; extrapolation volume 35 cm^{3} -> 33 cm^{3}; pipette 25 cm^{3} -> 15 cm^{3}; measuring cylinder capacity no longer stated; rate in Experiment 3: 1.27 -> 3.07 cm^{3}/s
notes: pictures: 1 redrawn, 1 kept unchanged, 2 described in words; check: the solver raised a concern: Part (a) does not state the volume of acid in the table, but it is given as 15 cm3 in the text. The note that the cylinder scale increases downwards is not needed because the gas levels are given...; check: skills or steps differ from the original (Gas volumes are given as numbers instead of being read from inverted measuring cylinder diagrams, so the scale-reading skill (reading a...); check: the mark scheme was corrected after review ((c) 'about 5 cm3 (accept 4 to 7)' is wrong for the data. The curve falls from 13 cm3 at 28 cm3 of water towards 0, so...); check: the mark scheme was corrected after review ((c) The mark scheme says extrapolate 'beyond 28 cm3 of water to 33 cm3' and expects about 6 cm3 with a 'flattening'...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer's 3 to 5 cm3 comes from extending the steepest slope (about 2 cm3 per cm3 of water), but the curve flattens (differences 23...)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-q1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-q1.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-q2.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-q2.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-q3.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-q3.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-ms1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-14-numbers-1-ms1.png)
**Variant 2: FAILED: the question is worth 4 marks in total; make it 17 to 17; the parts must be exactly (a), (b), (c), (d), (d)(i), (d)(ii), (e), (e)(i), (e)(ii), (f), (g) in that order, not (a)** (solver: n/a)
**Rewritten**
```
A student investigated the rate at which hydrogen gas was made when magnesium reacted with dilute sulfuric acid. Five experiments were carried out. In each experiment the gas was collected in an inverted 120 cm^{3} measuring cylinder in a trough of water. A rubber delivery tube led from the bung of a conical flask into the cylinder, which was held by a clamp. The scale on the inverted measuring cylinder has numbers that increase downwards.

Experiment 1
- Using a measuring cylinder, 15 cm^{3} of dilute sulfuric acid was poured into a conical flask. No distilled water was added.
- The apparatus was set up. The bung was removed from the conical flask.
- A coiled length of magnesium ribbon was added to the conical flask, the bung was replaced immediately and a timer started.
- The volume of gas collected in the inverted measuring cylinder after 18 seconds was measured.

Experiment 2: Experiment 1 was repeated, but 6 cm^{3} of distilled water, measured using a different measuring cylinder, was also poured into the conical flask with the acid.
Experiment 3: Experiment 1 was repeated using 12 cm^{3} of distilled water added to the acid.
Experiment 4: Experiment 1 was repeated using 18 cm^{3} of distilled water added to the acid.
Experiment 5: Experiment 1 was repeated using 24 cm^{3} of distilled water added to the acid.

The inverted measuring cylinder scales after 18 seconds showed the following. Experiment 1: the numbers 88, 90 and 92 are visible and the gas level is at 91 cm^{3}. Experiment 2: the numbers 64, 66 and 68 are visible and the gas level is at 66 cm^{3}. Experiment 3: the numbers 46, 48 and 50 are visible and the gas level is at 47 cm^{3}. Experiment 4: the numbers 32, 34 and 36 are visible and the gas level is at 33 cm^{3}. Experiment 5: the numbers 22, 24 and 26 are visible and the gas level is at 23 cm^{3}.
experiment | volume of dilute sulfuric acid / cm^{3} | volume of distilled water / cm^{3} | volume of gas collected in 18 seconds / cm^{3}
1 |  |  | 
2 |  |  | 
3 |  |  | 
4 |  |  | 
5 |  |  | 
[figure] blank graph grid for the student to plot on
[figure] Conical flask with bung and delivery tube. A glass divider inside separates dilute sulfuric acid on one side from coiled magnesium on the other. Labels: glass d
(a) [4] Use the information in the description of the experiments and the inverted measuring cylinder scales given to complete Table 1.
-- mark scheme --
(a) [4] B1 all experiments have volume of sulfuric acid of 15 cm^{3} | B1 all volumes of water correct (0, 6, 12, 18, 24) and all given to the same precision | B1 four volumes of gas collected correct (91, 66, 47, 33, 23) | B1 all volumes of gas collected correct
```
changed: volume of acid 25 cm^{3} -> 15 cm^{3}; experiment order changed: Experiment 1 now has no distilled water; volumes of distilled water 30, 20, 10, 5, 0 cm^{3} -> 0, 6, 12, 18, 24 cm^{3}; time 30 s -> 18 s; gas volumes -> 91, 66, 47, 33, 23 cm^{3}; extrapolation volume 35 cm^{3} -> 32 cm^{3}, expected reading about 14 cm^{3}; pipette 25 cm^{3} -> 15 cm^{3}; graph x-axis maximum 40 cm^{3}, y-axis maximum 100 cm^{3}; inverted cylinder capacity 100 cm^{3} -> 120 cm^{3}, stated in the text; scale numbers on the inverted cylinders given in words, with new values; rate in Experiment 3: 1.27 -> 2.61 cm^{3}/s; highest rate is now Experiment 1 (originally Experiment 5)
notes: pictures: 1 redrawn, 1 kept unchanged, 2 described in words

### numbers p6-30 (applicable: True, control right: True, 14 calls, $1.298)
**Original**
```
A student investigated the temperature change when anhydrous lithium chloride dissolves in water.

The student did six experiments.
experiment | mass of anhydrous lithium chloride / g | initial thermometer diagram | initial temperature / °C | after 30 seconds thermometer diagram | after 30 seconds temperature / °C | temperature change / °C
1 | 1.0 | thermometer diagram |  | thermometer diagram |  | 
2 | 1.5 | thermometer diagram |  | thermometer diagram |  | 
3 | 2.0 | thermometer diagram |  | thermometer diagram |  | 
4 | 2.5 | thermometer diagram |  | thermometer diagram |  | 
5 | 3.0 | thermometer diagram |  | thermometer diagram |  | 
6 | 4.0 | thermometer diagram |  | thermometer diagram |  | 
[figure] Initial thermometers all have scale 20 to 30 with mercury just above 20 (about 21). After 30 s: Exp 1 scale 20-30, mercury a little above 25; Exp 2 scale 20-30,
[figure] Blank graph grid. x-axis: mass of anhydrous lithium chloride / g, labelled 0 to 4 in steps of 0.5. y-axis labelled temperature change / °C, with 0 at the bottom
(a) [5] Experiment 1
- Using a measuring cylinder, 30 cm3 of distilled water was poured into a 100 cm3 beaker.
- The initial temperature of the water was measured using a thermometer.
- 1.0 g of anhydrous lithium chloride was added to the water in the beaker. At the same time a timer was started.
- The water and lithium chloride mixture was continually stirred using a thermometer.
- The temperature of the mixture was measured after 30 seconds.
- The beaker was rinsed with distilled water.

Experiment 2: Experiment 1 was repeated using 1.5 g of anhydrous lithium chloride instead of the 1.0 g of anhydrous lithium chloride.
Experiment 3: Experiment 1 was repeated using 2.0 g of anhydrous lithium chloride instead of the 1.0 g of anhydrous lithium chloride.
Experiment 4: Experiment 1 was repeated using 2.5 g of anhydrous lithium chloride instead of the 1.0 g of anhydrous lithium chloride.
Experiment 5: Experiment 1 was repeated using 3.0 g of anhydrous lithium chloride instead of the 1.0 g of anhydrous lithium chloride.
Experiment 6: Experiment 1 was repeated using 4.0 g of anhydrous lithium chloride instead of the 1.0 g of anhydrous lithium chloride.

Use the thermometer diagrams to complete the table and calculate the temperature changes.
(b) [5] Complete a suitable scale on the y-axis and plot the results from Experiments 1 to 6 on the grid.

Draw a straight line of best fit through your points. The straight line must pass through (0,0).
(c) [2] From your graph, deduce the temperature change when 3.2 g of anhydrous lithium chloride is dissolved in 30 cm3 of distilled water.

Show clearly on the grid how you worked out your answer.

temperature change = ............ °C
(d) [2] Estimate the temperature change if Experiment 6 is repeated using 60 cm3 of water instead of 30 cm3 of water. Give a reason for your answer.
(e) [4] Suggest two changes that could be made to the apparatus to improve the accuracy of the results. For each change explain why it improves the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [5] all initial temperatures correct (21.0, 21.0, 21.0, 21.5, 21.5, 21.5) | all final temperatures correct (25.5, 27.5, 30.0, 32.5, 34.0, 39.5) [2 marks] | all temperature changes in calculated correctly (4.5, 6.5, 9.0, 11.0, 12.5, 18.0) | all temperature readings and calculated temperature changes are show to 1 dp
(b) [5] y-axis scale is linear and points extend over halfway up scale | all points plotted correctly [2 marks] | best fit straight line | line extended to (0,0)
(c) [2] correct working shown on graph | correct reading from their working shown on graph
(d) [2] 9 °C / halved | double the volume of water (to be heated)
(e) [4] change: use a polystyrene cup / insulation / lid | explanation: reduce / less heat lost | change: use a burette (for the water) | explanation: (more) accurate (than a measuring cylinder)
```
**Variant 1: OK** (solver: concern, blind score 18/18)
**Rewritten**
```
A student investigated the temperature change when anhydrous lithium chloride dissolves in water.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 40 cm^{3} of distilled water was poured into a 150 cm^{3} beaker.
- The initial temperature of the water was measured using a thermometer.
- 0.6 g of anhydrous lithium chloride was added to the water in the beaker. At the same time a timer was started.
- The water and lithium chloride mixture was continually stirred using a thermometer.
- The temperature of the mixture was measured after 30 seconds.
- The beaker was rinsed with distilled water.

Experiment 2: Experiment 1 was repeated using 1.2 g of anhydrous lithium chloride instead of the 0.6 g of anhydrous lithium chloride.
Experiment 3: Experiment 1 was repeated using 1.8 g of anhydrous lithium chloride.
Experiment 4: Experiment 1 was repeated using 2.4 g of anhydrous lithium chloride.
Experiment 5: Experiment 1 was repeated using 3.6 g of anhydrous lithium chloride.
Experiment 6: Experiment 1 was repeated using 4.6 g of anhydrous lithium chloride.

The thermometer readings were as follows. In every experiment the initial thermometer showed 22.0 °C. After 30 seconds the thermometers showed: Experiment 1, 24.0 °C; Experiment 2, 26.0 °C; Experiment 3, 28.5 °C; Experiment 4, 30.5 °C; Experiment 5, 34.5 °C; Experiment 6, 38.0 °C.
experiment | mass of anhydrous lithium chloride / g | initial temperature / °C | after 30 seconds temperature / °C | temperature change / °C
1 | 0.6 |  |  | 
2 | 1.2 |  |  | 
3 | 1.8 |  |  | 
4 | 2.4 |  |  | 
5 | 3.6 |  |  | 
6 | 4.6 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [5] Use the thermometer readings given to complete Table 1 and calculate the temperature changes.
(b) [5] Complete a suitable scale on the y-axis and plot the results from Experiments 1 to 6 on the grid in Fig. 1.

Draw a straight line of best fit through your points. The straight line must pass through (0,0).
(c) [2] From your graph, deduce the temperature change when 2.7 g of anhydrous lithium chloride is dissolved in 40 cm^{3} of distilled water.

Show clearly on the grid how you worked out your answer.
(d) [2] Estimate the temperature change if Experiment 6 is repeated using 80 cm^{3} of water instead of 40 cm^{3} of water. Give a reason for your answer.
(e) [4] Suggest two changes that could be made to the apparatus to improve the accuracy of the results. For each change explain why it improves the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [5] all initial temperatures correct (22.0 for all six experiments) | all final temperatures correct (24.0, 26.0, 28.5, 30.5, 34.5, 38.0): 1 mark if at least four correct | all final temperatures correct: second mark for all six correct | all temperature changes calculated correctly (2.0, 4.0, 6.5, 8.5, 12.5, 16.0) | all temperature readings and calculated temperature changes shown to 1 dp
(b) [5] y-axis scale is linear and points extend over halfway up the scale | all points plotted correctly (1 mark if at least four correct) | all points plotted correctly (second mark, all six correct to within half a small square) | best fit straight line drawn | line extended to (0,0)
(c) [2] construction lines shown on the graph: vertical line from 2.7 g on the x-axis up to the best-fit line, then horizontal line across to the y-axis | temperature change read from the line = 9.4 °C (accept 9.0 to 10.0 °C; ecf from the candidate's own line)
(d) [2] temperature change = 8 °C (accept 8.0; accept 7.5 to 8.5 °C) | same mass of lithium chloride so same amount of heat released, shared between double the volume (mass) of water, so the temperature change is halved (16.0 / 2)
(e) [4] change: use a polystyrene cup / insulation / lid | explanation: reduce / less heat lost | change: use a burette (for the water) | explanation: (more) accurate (than a measuring cylinder)
```
changed: water volume 30 cm^{3} -> 40 cm^{3}; beaker 100 cm^{3} -> 150 cm^{3}; masses 1.0, 1.5, 2.0, 2.5, 3.0, 4.0 g -> 0.6, 1.2, 1.8, 2.4, 3.6, 4.6 g; initial temperatures about 21 °C -> 22.0 °C; final temperatures -> 24.0, 26.0, 28.5, 30.5, 34.5, 38.0 °C; temperature changes -> 2.0, 4.0, 6.5, 8.5, 12.5, 16.0 °C; part (c) mass 3.2 g -> 2.7 g, answer about 9.5 °C; part (d) water volume 60 cm^{3} -> 80 cm^{3}, answer 8 °C; Fig. 1 x-axis maximum 4 -> 5; thermometer diagrams replaced by readings given in words
notes: pictures: 1 redrawn, 1 described in words; check: the solver raised a concern: The graph grid in Fig. 1 is not provided, so parts (b) and (c) cannot actually be plotted and are described and calculated instead.; check: skills or steps differ from the original (Thermometer diagrams are replaced by given numerical readings, so reading a scale (including changing scales) is no longer tested in (a)...); check: the mark scheme was corrected after review ((d) '8 °C' is wrong: halving Experiment 6's change of 16.0 °C gives 8.0 °C, which is correct, but (c) 'about 9.5 °C' is...); check: the mark scheme was corrected after review (Part (d): 'same amount of heat released... temperature change is halved' is fine, but the part (c) value is wrong....); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no real error: the changes 2.0, 4.0, 6.5, 8.5, 12.5 and 16.0 are correct, the best-fit slope through the origin is about...)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-q1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-q1.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-q2.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-q2.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-q3.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-q3.png)
![alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-ms1.png](alternatives-chemistry-p6-trial2-images/chemistry-p6-p6-30-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 18/18)
**Rewritten**
```
A student investigated the temperature change when anhydrous lithium chloride dissolves in water.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 45 cm^{3} of distilled water was poured into a 250 cm^{3} beaker.
- The initial temperature of the water was measured using a thermometer.
- 0.8 g of anhydrous lithium chloride was added to the water in the beaker. At the same time a timer was started.
- The water and lithium chloride mixture was continually stirred using a thermometer.
- The temperature of the mixture was measured after 30 seconds.
- The beaker was rinsed with distilled water.

Experiment 2: Experiment 1 was repeated using 1.6 g of anhydrous lithium chloride instead of the 0.8 g of anhydrous lithium chloride.
Experiment 3: Experiment 1 was repeated using 2.2 g of anhydrous lithium chloride.
Experiment 4: Experiment 1 was repeated using 2.8 g of anhydrous lithium chloride.
Experiment 5: Experiment 1 was repeated using 3.4 g of anhydrous lithium chloride.
Experiment 6: Experiment 1 was repeated using 4.4 g of anhydrous lithium chloride.

The thermometer readings were as follows. In every experiment the initial thermometer showed 15.5 °C. After 30 seconds the thermometers showed: Experiment 1, 18.0 °C; Experiment 2, 20.5 °C; Experiment 3, 22.0 °C; Experiment 4, 24.0 °C; Experiment 5, 25.5 °C; Experiment 6, 28.5 °C.
experiment | mass of anhydrous lithium chloride / g | initial temperature / °C | after 30 seconds temperature / °C | temperature change / °C
1 | 0.8 |  |  | 
2 | 1.6 |  |  | 
3 | 2.2 |  |  | 
4 | 2.8 |  |  | 
5 | 3.4 |  |  | 
6 | 4.4 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [5] Use the thermometer readings given to complete Table 1 and calculate the temperature changes.
(b) [5] Complete a suitable scale on the y-axis and plot the results from Experiments 1 to 6 on the grid in Fig. 1.

Draw a straight line of best fit through your points. The straight line must pass through (0,0).
(c) [2] From your graph, deduce the temperature change when 3.1 g of anhydrous lithium chloride is dissolved in 45 cm^{3} of distilled water.

Show clearly on the grid how you worked out your answer.
(d) [2] Estimate the temperature change if Experiment 6 is repeated using 90 cm^{3} of water instead of 45 cm^{3} of water. Give a reason for your answer.
(e) [4] Suggest two changes that could be made to the apparatus to improve the accuracy of the results. For each change explain why it improves the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [5] all initial temperatures correct (15.5 for all six experiments) | all final temperatures correct (18.0, 20.5, 22.0, 24.0, 25.5, 28.5): 1 mark if at least four correct | all final temperatures correct: second mark for all six correct | all temperature changes calculated correctly (2.5, 5.0, 6.5, 8.5, 10.0, 13.0) | all temperature readings and calculated temperature changes shown to 1 dp
(b) [5] y-axis scale is linear and points extend over halfway up the scale | all points plotted correctly (1 mark if at least four correct) | all points plotted correctly (second mark, all six correct to within half a small square) | best fit straight line drawn | line extended to (0,0)
(c) [2] vertical construction line from 3.1 g on the x-axis up to the best-fit line, then a horizontal line across to the y-axis (working shown on the graph) | temperature change read from their line = 9.2 °C (accept 8.7 to 9.7 °C; ecf from their own line if the working on the graph is correct)
(d) [2] 6.5 °C (accept 6.0 to 7.0 °C; the temperature change is halved) | same heat released is shared between double the volume of water (double the mass of water to heat) OR heat energy spread through twice as much water
(e) [4] change: use a polystyrene cup / insulation / lid | explanation: reduce / less heat lost | change: use a burette (for the water) | explanation: (more) accurate (than a measuring cylinder)
```
changed: water volume 30 cm^{3} -> 45 cm^{3}; beaker 100 cm^{3} -> 250 cm^{3}; masses 1.0, 1.5, 2.0, 2.5, 3.0, 4.0 g -> 0.8, 1.6, 2.2, 2.8, 3.4, 4.4 g; initial temperatures about 21 °C -> 15.5 °C; final temperatures -> 18.0, 20.5, 22.0, 24.0, 25.5, 28.5 °C; temperature changes -> 2.5, 5.0, 6.5, 8.5, 10.0, 13.0 °C; part (c) mass 3.2 g -> 3.1 g, answer about 9.3 °C; part (d) water volume 60 cm^{3} -> 90 cm^{3}, answer 6.5 °C; Fig. 1 x-axis maximum 4 -> 5; thermometer diagrams replaced by readings given in words
notes: pictures: 1 redrawn, 1 described in words; check: skills or steps differ from the original (Thermometer diagrams are replaced by given numerical readings, so scale reading is not tested in (a). The data are also less linear...); check: the mark scheme was corrected after review ((c) 'about 9.3 °C' is wrong. The best-fit line through the origin has gradient about 13.0/4.4 = 2.95 °C/g, so 3.1 g...); check: the mark scheme was corrected after review (Part (c): the gradient from the data is about 13.0/4.4 ≈ 2.95 °C/g, so 3.1 g gives about 9.2 °C, which is correct. Part...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The scheme is correct: the temperature changes are 2.5, 5.0, 6.5, 8.5, 10.0 and 13.0 °C. The least-squares slope through the origin is...)

### numbers p6-32 (applicable: False, control right: None, 1 calls, $0.040)
**Original**
```
Fizzy drinks contain carbon dioxide gas dissolved in a liquid. The carbon dioxide gas can be removed from the fizzy drink by heating.
(a) [6] Plan an investigation to find the volume of carbon dioxide gas in 1 dm3 of a fizzy drink. Include in your answer how you will calculate the volume of carbon dioxide gas dissolved in 1 dm3 of a fizzy drink. You are provided with a small sample (less than 1 dm3) of the fizzy drink and common laboratory apparatus. (1 dm3 = 1000 cm3)
-- mark scheme --
(a) [6] 1 mark each for any 6 from: | known/specified volume of fizzy drink | warmed/heated | in a suitable container | gas collected in inverted measuring cylinder over water or in a (gas) syringe | until no more gas collected / all carbon dioxide given off / no more bubbles | volume of gas measured / recorded | volume of gas in 1 dm3 = volume collected × 1000 / volume used
```
Not applicable: The only number in the question is 1000, the fixed conversion 1 dm^{3} = 1000 cm^{3}, which cannot be changed without breaking the chemistry, and the question has no other measured values to change.

### numbers p6-46 (applicable: True, control right: True, 15 calls, $1.829)
**Original**
```
A student investigated how the solubility of sodium sulfate in water changes with temperature.

Eight experiments were done.

Experiment 1
- The mass of an empty evaporating basin was found.
- An excess of solid sodium sulfate was placed in a beaker.
- 100 cm3 of cold water was added to the beaker.
- The mixture in the beaker was stirred and heated until it had reached a temperature of 15 °C. Some of the sodium sulfate had dissolved to form a saturated solution.
- A 25.0 cm3 portion of the saturated solution was removed from the beaker and transferred to the evaporating basin.
- The evaporating basin was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.
- The mass of the evaporating basin and the solid sodium sulfate remaining was found.

Experiment 2
- Experiment 1 was repeated but the mixture in the beaker was heated to a higher temperature than in Experiment 1.

Experiment 3
- Experiment 2 was repeated but the mixture in the beaker was heated to a higher temperature than in Experiment 2.

Experiment 4
- Experiment 3 was repeated but the mixture in the beaker was heated to a higher temperature than in Experiment 3.

Experiment 5
- Experiment 4 was repeated but the mixture in the beaker was heated to a higher temperature than in Experiment 4.

Experiment 6
- Experiment 5 was repeated but the mixture in the beaker was heated to a higher temperature than in Experiment 5.

Experiment 7
- Experiment 6 was repeated but the mixture in the beaker was heated to a higher temperature than in Experiment 6.

Experiment 8
- Experiment 7 was repeated but the mixture in the beaker was heated to a higher temperature than in Experiment 7.
experiment | thermometer diagram | temperature /°C | mass of empty evaporating basin /g | mass of evaporating basin and solid sodium sulfate remaining /g | mass of solid sodium sulfate remaining /g
1 | (diagram) | 15 | 54.2 | 58.1 | 
2 | (diagram) |  | 56.3 | 62.2 | 
3 | (diagram) |  | 57.1 | 66.7 | 
4 | (diagram) |  | 58.0 | 69.7 | 
5 | (diagram) |  | 57.6 | 69.9 | 
6 | (diagram) |  | 56.4 | 68.1 | 
7 | (diagram) |  | 55.9 | 67.1 | 
8 | (diagram) |  | 57.6 | 68.4 | 
[figure] Eight thermometer diagrams, one per experiment, each with a shaded column and scale. Scales: Exp 1 10-20 (labelled 10, 15, 20); Exp 2 20-30; Exp 3 20-30; Exp 4 
[figure] Blank graph grid. x-axis: temperature/°C from 10 to 90, labelled every 10. y-axis: mass of solid sodium sulfate remaining/g from 2 to 14, labelled 2, 4, 6, 8, 1
(a) [4] Complete the table by using the thermometer diagrams and calculating the mass of solid sodium sulfate remaining in the evaporating basin at each temperature.
(b) [4] Plot the results from Experiments 1 to 8 on the grid.

Draw two curves of best fit, one through the first four points and one through the second four points. Extend the two curves so that they cross.
(c)(i) [2] From your graph, deduce the mass of solid sodium sulfate that remains in the evaporating basin when the mixture in the beaker is heated to 55 °C.

Show clearly on the grid how you worked out your answer.

mass of solid sodium sulfate remaining = ........ g
(c)(ii) [1] The mass of solid sodium sulfate remaining in (c)(i) is the mass of sodium sulfate that will dissolve in 25.0 cm3 of solution at 55 °C.

Use your answer to (c)(i) to calculate the concentration, in g/dm3, of saturated aqueous sodium sulfate at 55 °C.
(1 dm3 = 1000 cm3)

concentration = ........ g/dm3
(d) [2] The student repeated the experiment and found 11.0 g of solid sodium sulfate remained in the evaporating basin.

Use your graph to deduce the two possible temperatures to which the mixture in the beaker may have been heated.

........ and ........
(e) [1] Name an item of apparatus that can be used to remove the 25.0 cm3 portion of saturated solution from the beaker.
(f)(i) [1] Suggest why it is important that an excess of sodium sulfate is added to the water in the beaker.
(f)(ii) [1] Suggest why the mixture in the beaker was stirred as it was heated.
(g) [2] The saturated solution was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.

Suggest a better way of ensuring that all of the water has been evaporated.
(h) [1] Use your graph in (b) to deduce what would be observed if a saturated solution of sodium sulfate at 80 °C is cooled to 50 °C.
-- mark scheme --
(a) [4] M1 and M2 all temperature readings correct ((15), 22, 29, 32, 34, 46, 61, 84) | M3 and M4 all final masses correct (3.9, 5.9, 9.6, 11.7, 12.3, 11.7, 11.2, 10.8)
(b) [4] M1 and M2 all 8 points plotted correctly | M3 two lines drawn, one for first four points and one for last four points | M4 lines extrapolated so that they cross
(c)(i) [2] M1 appropriate working from 55 °C on graph | M2 correct value from their line (expected is 11.2 to 11.4)
(c)(ii) [1] correct evaluation of answer to c(i) × 40
(d) [2] M1 two temperatures from graph at 11 g (expected are around 31 and 67) | M2 °C
(e) [1] (volumetric / graduated) pipette
(f)(i) [1] to ensure a saturated solution is formed / so that it does not all dissolve
(f)(ii) [1] to speed up dissolving
(g) [2] M1 reheat and reweigh | M2 until mass stops changing
(h) [1] no change / remains colourless
```
**Variant 1: FAILED: the mark scheme is still wrong after the final check: (a) Mass for experiment 6 is 63.7-54.1 = 9.6 (correct) but experiment 8 is 64.0-55.7 = 8.3 (correct); experiment 7 is 62.4-53.4 = 9.0 (correct). The faulty...** (solver: agree, blind score 18/19)
**Rewritten**
```
A student investigated how the solubility of sodium sulfate in water changes with temperature.

Eight experiments were done.

Experiment 1
- The mass of an empty evaporating basin was found.
- An excess of solid sodium sulfate was placed in a beaker.
- 77 cm^{3} of cold water was added to the beaker.
- The mixture in the beaker was stirred and heated until it had reached a temperature of 9 °C. Some of the sodium sulfate had dissolved to form a saturated solution.
- A 40.0 cm^{3} portion of the saturated solution was removed from the beaker and transferred to the evaporating basin.
- The evaporating basin was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.
- The mass of the evaporating basin and the solid sodium sulfate remaining was found.

Experiments 2 to 8
- Each experiment was a repeat of the one before it, but the mixture in the beaker was heated to a higher temperature than in the previous experiment.

The temperature in each experiment was measured with a thermometer. Each thermometer has a shaded liquid column and a scale. The scale of each thermometer, with the level of the top of the liquid column, is described below. On every thermometer there are 5 small divisions between neighbouring numbered marks, so each small division is 1 °C.
Experiment 1: scale from 0 °C to 15 °C, numbered 0, 5, 10, 15; the liquid level is at 9 °C.
Experiment 2: scale from 10 °C to 20 °C, numbered 10, 15, 20; the liquid level is at 17 °C.
Experiment 3: scale from 15 °C to 25 °C, numbered 15, 20, 25; the liquid level is at 24 °C.
Experiment 4: scale from 20 °C to 35 °C, numbered 20, 25, 30, 35; the liquid level is at 30 °C.
Experiment 5: scale from 25 °C to 40 °C, numbered 25, 30, 35, 40; the liquid level is at 36 °C.
Experiment 6: scale from 40 °C to 55 °C, numbered 40, 45, 50, 55; the liquid level is at 47 °C.
Experiment 7: scale from 60 °C to 75 °C, numbered 60, 65, 70, 75; the liquid level is at 65 °C.
Experiment 8: scale from 70 °C to 90 °C, numbered 70, 75, 80, 85, 90; the liquid level is at 86 °C.

The masses measured are shown in Table 1.
experiment | temperature / °C | mass of empty evaporating basin / g | mass of evaporating basin and solid sodium sulfate remaining / g | mass of solid sodium sulfate remaining / g
1 | 9 | 52.3 | 55.1 | 
2 |  | 54.8 | 59.4 | 
3 |  | 53.6 | 60.6 | 
4 |  | 55.2 | 64.0 | 
5 |  | 52.9 | 62.9 | 
6 |  | 54.1 | 63.7 | 
7 |  | 53.4 | 62.4 | 
8 |  | 55.7 | 64.0 | 
[figure] blank graph grid for the student to plot on
(a) [4] Complete Table 1 by writing in the temperature for each experiment from the thermometer readings described above and calculating the mass of solid sodium sulfate remaining in the evaporating basin at each temperature.
(b) [4] Plot the results from Experiments 1 to 8 on the grid in Fig. 1.

Draw two curves of best fit, one through the first four points and one through the second four points. Extend the two curves so that they cross.
(c)(i) [2] From your graph, deduce the mass of solid sodium sulfate that remains in the evaporating basin when the mixture in the beaker is heated to 55 °C.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The mass of solid sodium sulfate remaining in (c)(i) is the mass of sodium sulfate that will dissolve in 40.0 cm^{3} of solution at 55 °C.

Use your answer to (c)(i) to calculate the concentration, in g/dm^{3}, of saturated aqueous sodium sulfate at 55 °C.
(1 dm^{3} = 1000 cm^{3})
(d) [2] The student repeated the experiment and found 8.5 g of solid sodium sulfate remained in the evaporating basin.

Use your graph to deduce the two possible temperatures to which the mixture in the beaker may have been heated.
(e) [1] Name an item of apparatus that can be used to remove the 40.0 cm^{3} portion of saturated solution from the beaker.
(f)(i) [1] Suggest why it is important that an excess of sodium sulfate is added to the water in the beaker.
(f)(ii) [1] Suggest why the mixture in the beaker was stirred as it was heated.
(g) [2] The saturated solution was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.

Suggest a better way of ensuring that all of the water has been evaporated.
(h) [1] Use your graph in (b) to deduce what would be observed if a saturated solution of sodium sulfate at 78 °C is cooled to 48 °C.
-- mark scheme --
(a) [4] M1 temperatures for experiments 2 to 5 correct (17, 24, 30, 36) | M2 temperatures for experiments 6 to 8 correct (47, 65, 86) | M3 masses for experiments 1 to 4 correct (2.8, 4.6, 7.0, 8.8) | M4 masses for experiments 5 to 8 correct (10.0, 9.6, 9.0, 8.3)
(b) [4] M1 first four points plotted correctly | M2 last four points plotted correctly | M3 two curves drawn, one for the first four points and one for the last four points | M4 curves extrapolated so that they cross
(c)(i) [2] M1 appropriate working shown on the graph from 55 °C | M2 correct value from their line (expected is 9.2 to 9.4)
(c)(ii) [1] correct evaluation of answer to (c)(i) × 25 (232.5 g/dm^{3} for a value of 9.3 g); ecf from (c)(i)
(d) [2] lower temperature: 29 °C read from the rising curve at 8.5 g (between 24 °C = 7.0 g and 30 °C = 8.8 g); accept 28 to 30 °C; check against the candidate's own graph | higher temperature: 80 °C read from the falling curve at 8.5 g (between 65 °C = 9.0 g and 86 °C = 8.3 g); accept 78 to 82 °C; check against the candidate's own graph
(e) [1] measuring cylinder (50 cm^3 or larger, since 40.0 cm^3 must be measured) / 40 cm^3 pipette (with pipette filler); reject 25 cm^3 pipette; reject 50 cm^3 pipette; ignore beaker
(f)(i) [1] to ensure a saturated solution is formed / so that it does not all dissolve
(f)(ii) [1] to speed up dissolving
(g) [2] M1 reheat and reweigh | M2 until mass stops changing
(h) [1] no change / remains colourless / no solid forms
```
changed: volume of water 100 cm^{3} -> 77 cm^{3}; portion of solution 25.0 cm^{3} -> 40.0 cm^{3} (conversion factor 40 -> 25); all thermometer temperatures changed (15, 22, 29, 32, 34, 46, 61, 84 -> 9, 17, 24, 30, 36, 47, 65, 86); thermometer scales, previously shown in a picture, are now described in words with new ranges and numbered marks for each experiment (0-15, 10-20, 15-25, 20-35, 25-40, 40-55, 60-75, 70-90), with 5 small divisions between numbered marks; all basin masses and final masses changed; masses remaining now 2.8, 4.6, 7.0, 8.8, 10.0, 9.6, 9.0, 8.3 g; temperature in (c) is 55 °C as in the original (query temperature); answer now 9.3 g and 232.5 g/dm^{3}; mass in (d) 11.0 g -> 8.5 g; (h) cooling 80 °C to 50 °C -> 78 °C to 48 °C
notes: check: corrected after the checks found: the question has 35 distinct numbers but the original (with its picture) had 37: state every value the picture showed (the original's were -90, -65, -50, -40...; pictures: 1 redrawn, 1 described in words; check: Thermometer readings are given as text (with scale descriptions) rather than diagrams, which makes reading easier. In (h), 78 to 48 °C crosses the curve intersection region, but the answer is still...; check: the mark scheme was corrected after review ((a) M4 masses for experiments 5 to 8: Exp 6 is 63.7 - 54.1 = 9.6 (correct), Exp 7 is 62.4 - 53.4 = 9.0 (correct), Exp 8...); check: the mark scheme was corrected after review ((c)(ii): "× 25" is wrong; 1000/40.0 = 25, so "× 25" is correct, but the example 232.5 g/dm3 is right. Real faults: (a)...); check: the mark scheme was corrected in a final check (A 50 cm^3 pipette delivers a fixed 50 cm^3, so it cannot remove a 40.0 cm^3 portion; only a measuring cylinder (50 cm^3...)
**Variant 2: OK** (solver: concern, blind score 19/19)
**Rewritten**
```
A student investigated how the solubility of sodium sulfate in water changes with temperature.

Eight experiments were done.

Experiment 1
- The mass of an empty evaporating basin was found.
- An excess of solid sodium sulfate was placed in a beaker.
- 127 cm^{3} of cold water was added to the beaker.
- The mixture in the beaker was stirred and heated until it had reached a temperature of 12 °C. Some of the sodium sulfate had dissolved to form a saturated solution.
- An 80.0 cm^{3} portion of the saturated solution was removed from the beaker and transferred to the evaporating basin.
- The evaporating basin was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.
- The mass of the evaporating basin and the solid sodium sulfate remaining was found.

Experiments 2 to 8
- Each experiment was a repeat of the one before it, but the mixture in the beaker was heated to a higher temperature than in the previous experiment.

The temperature in each experiment was measured with a thermometer. The thermometer readings were:
Experiment 1: 12 °C
Experiment 2: 19 °C
Experiment 3: 26 °C
Experiment 4: 36 °C
Experiment 5: 41 °C
Experiment 6: 53 °C
Experiment 7: 68 °C
Experiment 8: 74 °C

The masses measured are shown in Table 1.
experiment | temperature / °C | mass of empty evaporating basin / g | mass of evaporating basin and solid sodium sulfate remaining / g | mass of solid sodium sulfate remaining / g
1 | 12 | 51.8 | 54.8 | 
2 |  | 53.2 | 58.4 | 
3 |  | 54.6 | 62.4 | 
4 |  | 52.4 | 62.1 | 
5 |  | 53.9 | 64.3 | 
6 |  | 55.3 | 65.2 | 
7 |  | 52.7 | 61.9 | 
8 |  | 54.0 | 62.9 | 
[figure] blank graph grid for the student to plot on
(a) [4] Complete Table 1 by writing in the temperature for each experiment from the thermometer readings given above and calculating the mass of solid sodium sulfate remaining in the evaporating basin at each temperature.
(b) [4] Plot the results from Experiments 1 to 8 on the grid in Fig. 1.

Draw two curves of best fit, one through the first four points and one through the second four points. Extend the two curves so that they cross.
(c)(i) [2] From your graph, deduce the mass of solid sodium sulfate that remains in the evaporating basin when the mixture in the beaker is heated to 60 °C.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The mass of solid sodium sulfate remaining in (c)(i) is the mass of sodium sulfate that will dissolve in 80.0 cm^{3} of solution at 60 °C.

Use your answer to (c)(i) to calculate the concentration, in g/dm^{3}, of saturated aqueous sodium sulfate at 60 °C.
(1 dm^{3} = 1000 cm^{3})
(d) [2] The student repeated the experiment and found 9.4 g of solid sodium sulfate remained in the evaporating basin.

Use your graph to deduce the two possible temperatures to which the mixture in the beaker may have been heated.
(e) [1] Name an item of apparatus that can be used to remove the 80.0 cm^{3} portion of saturated solution from the beaker.
(f)(i) [1] Suggest why it is important that an excess of sodium sulfate is added to the water in the beaker.
(f)(ii) [1] Suggest why the mixture in the beaker was stirred as it was heated.
(g) [2] The saturated solution was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.

Suggest a better way of ensuring that all of the water has been evaporated.
(h) [1] Use your graph in (b) to deduce what would be observed if a saturated solution of sodium sulfate at 70 °C is cooled to 56 °C.
-- mark scheme --
(a) [4] M1 temperatures for experiments 2 to 5 correct (19, 26, 36, 41) | M2 temperatures for experiments 6 to 8 correct (53, 68, 74) | M3 masses for experiments 1 to 4 correct (3.0, 5.2, 7.8, 9.7) | M4 masses for experiments 5 to 8 correct (10.4, 9.9, 9.2, 8.9)
(b) [4] M1 first four points plotted correctly | M2 last four points plotted correctly | M3 two curves drawn, one for the first four points and one for the last four points | M4 curves extrapolated so that they cross
(c)(i) [2] M1 appropriate working shown on the graph from 60 °C | M2 correct value from their line (expected is 9.5 to 9.7)
(c)(ii) [1] concentration = answer to (c)(i) x 1000/80.0 (= x 12.5), e.g. 9.6 g gives 120 g/dm^3; accept 119 to 121 g/dm^3 for (c)(i) values of 9.5 to 9.7 g (118.75 to 121.25); ecf from (c)(i); ignore missing units
(d) [2] one temperature in the range 32 to 36 °C read from the rising (first) curve at 9.4 g (expected about 34 °C); ignore missing units | other temperature in the range 61 to 67 °C read from the falling (second) curve at 9.4 g (expected about 64 °C); ignore missing units
(e) [1] measuring cylinder (100 cm^3); do not accept a volumetric pipette or a burette, since neither can measure 80.0 cm^3 in one go
(f)(i) [1] to ensure a saturated solution is formed / so that it does not all dissolve
(f)(ii) [1] to speed up dissolving
(g) [2] M1 reheat and reweigh | M2 until mass stops changing
(h) [1] no change / remains colourless / no solid forms
```
changed: volume of water 100 cm^{3} -> 127 cm^{3}; portion of solution 25.0 cm^{3} -> 80.0 cm^{3} (conversion factor 40 -> 12.5); all thermometer temperatures changed (15, 22, 29, 32, 34, 46, 61, 84 -> 12, 19, 26, 36, 41, 53, 68, 74); all basin masses and final masses changed; masses remaining now 3.0, 5.2, 7.8, 9.7, 10.4, 9.9, 9.2, 8.9 g; temperature in (c) 55 °C -> 60 °C; mass in (d) 11.0 g -> 9.4 g; (h) cooling 80 °C to 50 °C -> 70 °C to 56 °C
notes: pictures: 1 redrawn, 1 described in words; check: the solver raised a concern: The ambiguity in part (h): the graph shows the solubility of sodium sulfate falls as temperature rises above about 40 °C, which is unusual, but the data support this.; check: Thermometer readings are given directly as numbers, so the reading-a-scale step is removed. Part (e) also accepts a measuring cylinder, which is less precise for a 80.0 cm3 portion. Mass of Exp 3...; check: the mark scheme was corrected after review ((a) M3: Exp 1 is 54.8 - 51.8 = 3.0, Exp 2 is 58.4 - 53.2 = 5.2, Exp 3 is 62.4 - 54.6 = 7.8, Exp 4 is 62.1 - 52.4 = 9.7...); check: the mark scheme was corrected after review ((c)(ii): "× 12.5" is correct (1000/80), and 9.6 × 12.5 = 120 is correct. Wrong item: (a) masses Exp 1-4 are 3.0, 5.2...)

### numbers p6-68 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
A metal polish is a mixture of four substances.
The properties of these substances are shown in Table 4.1.
name of substance | solubility in water | reaction with dilute nitric acid
propanol | soluble | dissolves
ethanoic acid | soluble | dissolves
iron(III) oxide | insoluble | reacts when warmed to form a soluble salt
silicon(IV) oxide | insoluble | no reaction
(a) [6] Plan an experiment to find the percentage by mass of silicon(IV) oxide in the mixture. Your plan should include how you will calculate the percentage of silicon(IV) oxide in the mixture.

You are provided with a sample of the metal polish, dilute nitric acid and common laboratory apparatus.
-- mark scheme --
(a) [6] any 6 from: | MP1 stated / known mass of polish / weigh polish | MP2 add nitric acid | MP3 nitric acid and polish / solid combined in a suitable container | MP4 warm / heat (polish and acid / water) | MP5 filter (wash) and dry residue / solid | MP6 find the mass of the silicon(IV) oxide | MP7 percentage = (mass of SiO2 / mass of polish) × 100 | max 6
```
Not applicable: the original has no numbers to change

### numbers p6-82 (applicable: True, control right: True, 8 calls, $0.718)
**Original**
```
A student investigates the reaction between dilute hydrochloric acid and aqueous sodium hydroxide.

The student does two experiments.

Experiment 1
- Fill a burette with aqueous sodium hydroxide and run some of the aqueous sodium hydroxide out of the burette so that the level is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 25 cm3 of dilute hydrochloric acid into a conical flask.
- Stand the conical flask on a white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Experiment 2
- Empty the conical flask and rinse it with distilled water.
- Refill the burette with aqueous sodium hydroxide.
- Record the initial burette reading.
- Use the measuring cylinder to pour 25 cm3 of dilute hydrochloric acid into the conical flask.
- Add 0.50 g of calcium carbonate powder to the conical flask and swirl the flask.
- Stand the conical flask on the white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.
 | Experiment 1 | Experiment 2
final burette reading / cm3 |  | 
initial burette reading / cm3 |  | 
volume of aqueous sodium hydroxide added / cm3 |  | 
[figure] Two burette scale diagrams for Experiment 1. Initial reading: scale labelled 0, 1, 2 with liquid level just below the 0 mark (between 0 and 1). Final reading: s
[figure] Two burette scale diagrams for Experiment 2. Initial reading: scale labelled 1, 2, 3 with liquid level just below the 2 mark. Final reading: scale labelled 7, 8
(a) [4] Use the burette diagrams in Fig. 2.1 and Fig. 2.2 to record the readings for Experiment 1 and Experiment 2 in Table 2.1 and complete Table 2.1.
(b) [1] State the colour change observed in the conical flask at the end-point in both experiments.
from ... to ...
(c) [1] When 0.50 g of calcium carbonate is added to the conical flask in Experiment 2, a gas is produced.

Suggest the identity of the gas.
(d) [0] In Experiment 2, the conical flask is rinsed with water but the burette is not rinsed with water.
(d)(i) [1] State why there is no need to rinse the burette with water.
(d)(ii) [1] Explain why the conical flask is rinsed with water.
(d)(iii) [2] The conical flask is not dried after being rinsed with water.

State how drying the conical flask affects the volume of aqueous sodium hydroxide needed to reach the end-point. Explain your answer.
(e)(i) [2] Compare the volumes of aqueous sodium hydroxide needed to reach the end-point in Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why different volumes of aqueous sodium hydroxide are needed in Experiment 1 and Experiment 2.
(e)(iii) [2] Calculate the volume of aqueous sodium hydroxide needed to reach the end-point if Experiment 2 is repeated using 0.25 g of calcium carbonate instead of 0.50 g.

volume of aqueous sodium hydroxide =
(f) [1] Describe how the reliability of the results obtained can be confirmed.
-- mark scheme --
(a) [4] M1 final and initial burette reading for Experiment 1 correct (19.2 and 0.6) | M2 final and initial burette reading for Experiment 2 correct (8.0 and 1.8) | M3 both titres correct (18.6 and 6.2) | M4 all volumes recorded to 1 dp or better
(b) [1] (from) red (to) orange
(c) [1] carbon dioxide / CO2
(d)(i) [1] used with same solution / same concentration (of sodium hydroxide) / solution not changed
(d)(ii) [1] to remove residue / impurities (from Experiment 1)
(d)(iii) [2] M1 no change | M2 water does not change amount of acid / acid is measured with the measuring cylinder
(e)(i) [2] M1 more in Experiment 1 | M2 quantitative description of how much more
(e)(ii) [1] the calcium carbonate reacts with / neutralises (some of) the acid (so there is less acid left)
(e)(iii) [2] M1 12.4 | M2 cm3
(f) [1] repeat and compare (results)
```
**Variant 1: OK** (solver: concern, blind score 15/16)
**Rewritten**
```
A student investigates the reaction between dilute hydrochloric acid and aqueous sodium hydroxide.

The student does two experiments.

Experiment 1
- Fill a burette with aqueous sodium hydroxide and run some of the aqueous sodium hydroxide out of the burette so that the level is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 11 cm^{3} of dilute hydrochloric acid into a conical flask.
- Stand the conical flask on a white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Experiment 2
- Empty the conical flask and rinse it with distilled water.
- Refill the burette with aqueous sodium hydroxide.
- Record the initial burette reading.
- Use the measuring cylinder to pour 11 cm^{3} of dilute hydrochloric acid into the conical flask.
- Add 0.30 g of calcium carbonate powder to the conical flask and swirl the flask.
- Stand the conical flask on the white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Fig. 1 and Fig. 2 show the initial and final burette readings for Experiment 1. Fig. 3 and Fig. 4 show the initial and final burette readings for Experiment 2.
quantity / unit | Experiment 1 | Experiment 2
final burette reading / cm^{3} |  | 
initial burette reading / cm^{3} |  | 
volume of aqueous sodium hydroxide added / cm^{3} |  | 
[figure] burette scale 0 to 2 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 0.4
[figure] burette scale 13 to 15 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 14.2
[figure] burette scale 1 to 3 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 1.6
[figure] burette scale 7 to 9 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 7.8
(a) [4] Use the burette diagrams in Fig. 1, Fig. 2, Fig. 3 and Fig. 4 to record the readings for Experiment 1 and Experiment 2 in Table 1 and complete Table 1.
(b) [1] State the colour change observed in the conical flask at the end-point in both experiments.

from ............................ to ............................
(c) [1] When 0.30 g of calcium carbonate is added to the conical flask in Experiment 2, a gas is produced.

Suggest the identity of the gas.
(d) [0] In Experiment 2, the conical flask is rinsed with water but the burette is not rinsed with water.
(d)(i) [1] State why there is no need to rinse the burette with water.
(d)(ii) [1] Explain why the conical flask is rinsed with water.
(d)(iii) [2] The conical flask is not dried after being rinsed with water.

State how drying the conical flask affects the volume of aqueous sodium hydroxide needed to reach the end-point. Explain your answer.
(e)(i) [2] Compare the volumes of aqueous sodium hydroxide needed to reach the end-point in Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why different volumes of aqueous sodium hydroxide are needed in Experiment 1 and Experiment 2.
(e)(iii) [2] Calculate the volume of aqueous sodium hydroxide needed to reach the end-point if Experiment 2 is repeated using 0.15 g of calcium carbonate instead of 0.30 g.
(f) [1] Describe how the reliability of the results obtained can be confirmed.
-- mark scheme --
(a) [4] M1 final and initial burette reading for Experiment 1 correct (14.2 and 0.4) | M2 final and initial burette reading for Experiment 2 correct (7.8 and 1.6) | M3 both volumes added correct (13.8 and 6.2) | M4 all volumes recorded to 1 dp or better
(b) [1] (from) red (to) orange
(c) [1] carbon dioxide / CO_{2}
(d) [0] 
(d)(i) [1] used with same solution / same concentration (of sodium hydroxide) / solution not changed
(d)(ii) [1] to remove residue / impurities (from Experiment 1)
(d)(iii) [2] M1 no change | M2 water does not change amount of acid / acid is measured with the measuring cylinder
(e)(i) [2] M1 more in Experiment 1 | M2 quantitative description of how much more, e.g. 7.6 cm^{3} more / 13.8 compared with 6.2 (accept ecf from Table 1)
(e)(ii) [1] the calcium carbonate reacts with / neutralises (some of) the acid (so there is less acid left)
(e)(iii) [2] M1 volume of NaOH equivalent to the acid neutralised by 0.30 g CaCO3 = 13.8 - 6.2 = 7.6 cm^3, so half of this (for 0.15 g) = 7.6 / 2 = 3.8 cm^3 (ecf from Table 1) | M2 volume of NaOH needed = 13.8 - 3.8 = 10.0 cm^3 (accept 6.2 + 3.8 = 10.0 cm^3; ecf from M1 and Table 1)
(f) [1] repeat and compare (results)
```
changed: volume of hydrochloric acid 25 cm^{3} -> 11 cm^{3}; mass of calcium carbonate in Experiment 2 0.50 g -> 0.30 g; mass of calcium carbonate in (e)(iii) 0.25 g -> 0.15 g; Experiment 1 burette readings 0.6 and 19.2 -> 0.4 and 14.2 (volume 13.8 cm^{3}); Experiment 2 burette readings 1.8 and 8.0 -> 1.6 and 7.8 (volume 6.2 cm^{3}); answer to (e)(iii) 12.4 cm^{3} -> 10.0 cm^{3}
notes: check: the solver raised a concern: (d)(i) is poorly worded as given, but the question is otherwise answerable. Also, the calcium carbonate may be in excess or not: 0.30 g is 0.003 mol, needing 0.006 mol HCl, which is consistent with...; check: Burette diagrams are now four separate figures rather than two, but the skills are the same. The calcium carbonate and acid quantities are changed, and the answer to (e)(iii) is now derived from the...; check: the mark scheme was corrected after review ((e)(iii) M2: 13.8 - 3.8 = 10.0, which is correct, but M1 is wrong. The volume neutralised by 0.30 g is 13.8 - 6.2 = 7.6...)
**Variant 2: OK** (solver: agree, blind score 15/16)
**Rewritten**
```
A student investigates the reaction between dilute hydrochloric acid and aqueous sodium hydroxide.

The student does two experiments.

Experiment 1
- Fill a burette with aqueous sodium hydroxide and run some of the aqueous sodium hydroxide out of the burette so that the level is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 13 cm^{3} of dilute hydrochloric acid into a conical flask.
- Stand the conical flask on a white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Experiment 2
- Empty the conical flask and rinse it with distilled water.
- Refill the burette with aqueous sodium hydroxide.
- Record the initial burette reading.
- Use the measuring cylinder to pour 13 cm^{3} of dilute hydrochloric acid into the conical flask.
- Add 0.70 g of calcium carbonate powder to the conical flask and swirl the flask.
- Stand the conical flask on the white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Fig. 1 and Fig. 2 show the initial and final burette readings for Experiment 1. Fig. 3 and Fig. 4 show the initial and final burette readings for Experiment 2.
quantity / unit | Experiment 1 | Experiment 2
final burette reading / cm^{3} |  | 
initial burette reading / cm^{3} |  | 
volume of aqueous sodium hydroxide added / cm^{3} |  | 
[figure] burette scale 0 to 2 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 0.8
[figure] burette scale 24 to 26 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 25.4
[figure] burette scale 1 to 3 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 2.3
[figure] burette scale 8 to 10 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 9.3
(a) [4] Use the burette diagrams in Fig. 1, Fig. 2, Fig. 3 and Fig. 4 to record the readings for Experiment 1 and Experiment 2 in Table 1 and complete Table 1.
(b) [1] State the colour change observed in the conical flask at the end-point in both experiments.

from ............................ to ............................
(c) [1] When 0.70 g of calcium carbonate is added to the conical flask in Experiment 2, a gas is produced.

Suggest the identity of the gas.
(d) [0] In Experiment 2, the conical flask is rinsed with water but the burette is not rinsed with water.
(d)(i) [1] State why there is no need to rinse the burette with water.
(d)(ii) [1] Explain why the conical flask is rinsed with water.
(d)(iii) [2] The conical flask is not dried after being rinsed with water.

State how drying the conical flask affects the volume of aqueous sodium hydroxide needed to reach the end-point. Explain your answer.
(e)(i) [2] Compare the volumes of aqueous sodium hydroxide needed to reach the end-point in Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why different volumes of aqueous sodium hydroxide are needed in Experiment 1 and Experiment 2.
(e)(iii) [2] Calculate the volume of aqueous sodium hydroxide needed to reach the end-point if Experiment 2 is repeated using 0.35 g of calcium carbonate instead of 0.70 g.
(f) [1] Describe how the reliability of the results obtained can be confirmed.
-- mark scheme --
(a) [4] M1 final and initial burette reading for Experiment 1 correct (25.4 and 0.8) | M2 final and initial burette reading for Experiment 2 correct (9.3 and 2.3) | M3 both volumes added correct (24.6 and 7.0) | M4 all volumes recorded to 1 dp or better
(b) [1] (from) red (to) orange
(c) [1] carbon dioxide / CO_{2}
(d) [0] 
(d)(i) [1] used with same solution / same concentration (of sodium hydroxide) / solution not changed
(d)(ii) [1] to remove residue / impurities (from Experiment 1)
(d)(iii) [2] M1 no change | M2 water does not change amount of acid / acid is measured with the measuring cylinder
(e)(i) [2] M1 more in Experiment 1 | M2 quantitative description of how much more, e.g. 17.6 cm^{3} more / 24.6 compared with 7.0 (accept ecf from Table 1)
(e)(ii) [1] the calcium carbonate reacts with / neutralises (some of) the acid (so there is less acid left)
(e)(iii) [2] M1 half of the volume neutralised by 0.70 g of calcium carbonate used: (24.6 - 7.0) / 2 = 8.8 cm^{3} (ecf from Table 1) | M2 15.8 cm^{3} (24.6 - 8.8)
(f) [1] repeat and compare (results)
```
changed: volume of hydrochloric acid 25 cm^{3} -> 13 cm^{3}; mass of calcium carbonate in Experiment 2 0.50 g -> 0.70 g; mass of calcium carbonate in (e)(iii) 0.25 g -> 0.35 g; Experiment 1 burette readings 0.6 and 19.2 -> 0.8 and 25.4 (volume 24.6 cm^{3}); Experiment 2 burette readings 1.8 and 8.0 -> 2.3 and 9.3 (volume 7.0 cm^{3}); answer to (e)(iii) 12.4 cm^{3} -> 15.8 cm^{3}
notes: check: Four separate burette figures are used. The quantities are changed and the (e)(iii) answer is derived from the table.

### numbers p6-89 (applicable: True, control right: True, 6 calls, $0.113)
**Original**
```
A student carries out a titration to find the concentration of a sample of dilute hydrochloric acid.

The student:
- adds 25.0 cm3 of aqueous potassium hydroxide to the apparatus labelled A in Fig. 1.1
- adds a few drops of a suitable indicator to the apparatus labelled A
- uses a burette to add dilute hydrochloric acid to the aqueous potassium hydroxide and indicator mixture in the apparatus labelled A.
[figure] A tilted pipette labelled B, with its bulb marked '25.0 cm3 aqueous potassium hydroxide', delivering into a conical flask labelled A below it.
(a) [2] Name the items of apparatus labelled A and B in Fig. 1.1.
(b) [0] The student adds the indicator after the volume of the 25.0 cm3 of aqueous potassium hydroxide has been measured.
(b)(i) [1] Explain why the student adds an indicator to the aqueous potassium hydroxide.
(b)(ii) [1] Name a suitable indicator.
(c) [2] Describe how the student can determine the volume of dilute hydrochloric acid used in this titration.
(d) [1] The student observes the colour changes that occur as they add dilute hydrochloric acid from the burette.

State one other thing the student should do as they add the dilute hydrochloric acid to the aqueous potassium hydroxide.
-- mark scheme --
(a) [2] M1 A (conical) flask | M2 B volumetric pipette
(b)(i) [1] so that it can change colour at the end point
(b)(ii) [1] methyl orange / thymolphthalein
(c) [2] M1: take initial and final (burette) readings | M2 final reading minus initial reading
(d) [1] swirl (A) / swirl (the flask) / mix (the contents of A)
```
**Variant 1: OK** (solver: concern, blind score 7/7)
**Rewritten**
```
A student carries out a titration to find the concentration of a sample of dilute hydrochloric acid.

The student:
- uses apparatus A, a wide-bottomed container with a narrow neck, and adds 30.0 cm^{3} of aqueous potassium hydroxide to it using apparatus B, a long glass tube with a bulb in the middle, which is marked to deliver exactly 30.0 cm^{3} of aqueous potassium hydroxide
- adds a few drops of a suitable indicator to apparatus A
- uses a burette to add dilute hydrochloric acid to the aqueous potassium hydroxide and indicator mixture in apparatus A.

Apparatus B is held tilted and delivers the aqueous potassium hydroxide into apparatus A, which stands below it.
(a) [2] Name the items of apparatus A and B.
(b) [0] The student adds the indicator after the 30.0 cm^{3} of aqueous potassium hydroxide has been measured.
(b)(i) [1] Explain why the student adds an indicator to the aqueous potassium hydroxide.
(b)(ii) [1] Name a suitable indicator.
(c) [2] Describe how the student can determine the volume of dilute hydrochloric acid used in this titration.
(d) [1] The student observes the colour changes that occur as they add dilute hydrochloric acid from the burette.

State one other thing the student should do as they add the dilute hydrochloric acid to the aqueous potassium hydroxide.
-- mark scheme --
(a) [2] M1 A: (conical) flask | M2 B: volumetric pipette
(b) [0] 
(b)(i) [1] so that it can change colour at the end point
(b)(ii) [1] methyl orange / thymolphthalein
(c) [2] M1 take initial and final (burette) readings | M2 final reading minus initial reading
(d) [1] swirl (A) / swirl (the flask) / mix (the contents of A)
```
changed: volume of aqueous potassium hydroxide 25.0 cm^{3} -> 30.0 cm^{3}; picture described in words
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: the solver raised a concern: Apparatus B is described as a long glass tube with a bulb in the middle, which fits a bulb pipette, but a 30.0 cm3 volumetric pipette is unusual (25.0 cm3 is standard); this is not a serious issue.; check: skills or steps differ from the original (The apparatus are now described in words rather than shown in a figure, so (a) is easier because the description gives clues. The volume...)
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
A student carries out a titration to find the concentration of a sample of dilute hydrochloric acid.

The student:
- uses apparatus A, a wide-bottomed container with a narrow neck, and adds 39.0 cm^{3} of aqueous potassium hydroxide to it using apparatus B, a long glass tube with a bulb in the middle, which is marked to deliver exactly 39.0 cm^{3} of aqueous potassium hydroxide
- adds a few drops of a suitable indicator to apparatus A
- uses a burette to add dilute hydrochloric acid to the aqueous potassium hydroxide and indicator mixture in apparatus A.

Apparatus B is held tilted and delivers the aqueous potassium hydroxide into apparatus A, which stands below it.
(a) [2] Name the items of apparatus A and B.
(b) [0] The student adds the indicator after the 39.0 cm^{3} of aqueous potassium hydroxide has been measured.
(b)(i) [1] Explain why the student adds an indicator to the aqueous potassium hydroxide.
(b)(ii) [1] Name a suitable indicator.
(c) [2] Describe how the student can determine the volume of dilute hydrochloric acid used in this titration.
(d) [1] The student observes the colour changes that occur as they add dilute hydrochloric acid from the burette.

State one other thing the student should do as they add the dilute hydrochloric acid to the aqueous potassium hydroxide.
-- mark scheme --
(a) [2] M1 A: (conical) flask | M2 B: volumetric pipette
(b) [0] 
(b)(i) [1] so that it can change colour at the end point
(b)(ii) [1] methyl orange / thymolphthalein
(c) [2] M1 take initial and final (burette) readings | M2 final reading minus initial reading
(d) [1] swirl (A) / swirl (the flask) / mix (the contents of A)
```
changed: volume of aqueous potassium hydroxide 25.0 cm^{3} -> 39.0 cm^{3}; picture described in words
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: skills or steps differ from the original (The apparatus are described in words instead of shown in a figure, which gives clues for (a). A 39.0 cm3 volumetric pipette is unrealistic...)

### numbers p6-94 (applicable: True, control right: True, 16 calls, $1.580)
**Original**
```
A student investigates the reaction between aqueous aluminium chloride and two aqueous solutions of sodium hydroxide, solution F and solution G. Solution F and solution G have different concentrations.

The student does three experiments.

Experiment 1
- Rinse a burette with distilled water and then with aqueous aluminium chloride.
- Rinse a conical flask with distilled water.
- Fill the burette with aqueous aluminium chloride. Run some of the aqueous aluminium chloride out of the burette so that the level of the aqueous aluminium chloride is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 25 cm3 of solution F into the conical flask.
- Stand the conical flask on a black or dark-coloured sheet of paper.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the mixture in the conical flask just starts to become cloudy.
- Record the final burette reading.

Experiment 2
- Refill the burette with aqueous aluminium chloride. Run some of the aqueous aluminium chloride out of the burette so that the level of the aqueous aluminium chloride is on the burette scale.
- Record the initial burette reading.
- Rinse the conical flask with distilled water.
- Rinse the measuring cylinder with distilled water and then with solution G.
- Use the measuring cylinder to pour 25 cm3 of solution G into the conical flask.
- Stand the conical flask on a black or dark-coloured sheet of paper.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the mixture in the conical flask just starts to become cloudy.
- Record the final burette reading.

Experiment 3
- Refill the burette with aqueous aluminium chloride. Run some of the aqueous aluminium chloride out of the burette so that the level of the aqueous aluminium chloride is on the burette scale.
- Record the initial burette reading.
- Rinse the conical flask with distilled water.
- Use the measuring cylinder to pour 25 cm3 of solution G into the conical flask.
- Add 5 drops of thymolphthalein indicator to the conical flask.
- Stand the conical flask on a white tile.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the thymolphthalein indicator changes colour.
- Record the final burette reading.
 | Experiment 1 | Experiment 2 | Experiment 3
final burette reading / cm3 |  |  | 
initial burette reading / cm3 |  |  | 
volume of aqueous aluminium chloride added / cm3 |  |  | 
[figure] Experiment 1 burette diagrams. Initial reading: scale 0, 1, 2 with meniscus between 1 and 2 (about 1.3). Final reading: scale 14, 15, 16 with meniscus just belo
[figure] Experiment 2 burette diagrams. Initial reading: scale 2, 3, 4 with meniscus between 2 and 3 (about 2.7). Final reading: scale 28, 29, 30 with meniscus between 2
[figure] Experiment 3 burette diagrams. Initial reading: scale 0, 1, 2 with meniscus between 0 and 1 (about 0.4). Final reading: scale 27, 28, 29 with meniscus at 28 (ab
(a) [4] Use the burette diagrams in Fig. 2.1, Fig. 2.2 and Fig. 2.3 to record the readings for Experiments 1, 2 and 3 in Table 2.1 and complete Table 2.1.
(b) [1] In Experiment 3, the aqueous sodium hydroxide in the conical flask is alkaline. At the end-point, the mixture in the flask is no longer alkaline.

State the colour change seen at the end-point in Experiment 3.
from ... to ...
(c) [1] State why the conical flask is swirled as solution F is added in Experiment 1.
(d) [1] Suggest why the conical flask is placed on black or dark-coloured paper in Experiments 1 and 2.
(e)(i) [1] Explain why the measuring cylinder is rinsed between Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why the measuring cylinder does not need rinsing between Experiment 2 and Experiment 3.
(f) [3] Compare the concentration of solution F used in Experiment 1 with the concentration of solution G used in Experiment 2.

Explain your answer.
(g) [2] Calculate the volume of aqueous aluminium chloride required when Experiment 1 is carried out with 10 cm3 of aqueous sodium hydroxide instead of 25 cm3.
(h) [1] In all three experiments it is more accurate to measure the volume of the aqueous sodium hydroxide using a volumetric pipette instead of a measuring cylinder.

Explain why it is not possible to use a volumetric pipette to measure the volume of aqueous aluminium chloride in these experiments.
-- mark scheme --
(a) [4] M1 all three final readings recorded correctly (14.7, 29.5, 28.0) | M2 all three initial readings recorded correctly (1.3, 2.7, 0.4) | M3 all three titres correct (13.4, 26.8, 27.6) | M4 all volumes recorded to 1 d.p. or better
(b) [1] (from) blue (to) colourless
(c) [1] to mix (reactants)
(d) [1] (white) precipitate / cloudiness easier to see
(e)(i) [1] to clean / to remove solution F
(e)(ii) [1] same solution (of NaOH) used / used for solution G in both
(f) [3] M1 solution G is more concentrated | M2 as larger volume (of AlCl3(aq)) required (in Experiment 2) | M3 quantitative relationship such as: twice as concentrated OR needed twice as much aluminium chloride
(g) [2] M1 5.36 / 5.4 | M2 cm3
(h) [1] volume used is not fixed / volume needed is not the same in each experiment.
```
**Variant 1: OK** (solver: agree, blind score 14/15)
**Rewritten**
```
A student investigates the reaction between aqueous aluminium chloride and two aqueous solutions of sodium hydroxide, solution F and solution G. Solution F and solution G have different concentrations.

The student does three experiments.

Experiment 1
- Rinse a burette with distilled water and then with aqueous aluminium chloride.
- Rinse a conical flask with distilled water.
- Fill the burette with aqueous aluminium chloride. Run some of the aqueous aluminium chloride out of the burette so that the level is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 33 cm^{3} of solution F into the conical flask.
- Stand the conical flask on a black or dark-coloured sheet of paper.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the mixture just starts to become cloudy.
- Record the final burette reading.

Experiment 2
- Refill the burette with aqueous aluminium chloride. Run some out so that the level is on the burette scale.
- Record the initial burette reading.
- Rinse the conical flask with distilled water.
- Rinse the measuring cylinder with distilled water and then with solution G.
- Use the measuring cylinder to pour 33 cm^{3} of solution G into the conical flask.
- Stand the conical flask on a black or dark-coloured sheet of paper.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the mixture just starts to become cloudy.
- Record the final burette reading.

Experiment 3
- Refill the burette with aqueous aluminium chloride. Run some out so that the level is on the burette scale.
- Record the initial burette reading.
- Rinse the conical flask with distilled water.
- Use the measuring cylinder to pour 33 cm^{3} of solution G into the conical flask.
- Add 7 drops of thymolphthalein indicator to the conical flask.
- Stand the conical flask on a white tile.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the thymolphthalein indicator changes colour.
- Record the final burette reading.

The burette scale is numbered in cm^{3} and is read to the nearest 0.1 cm^{3}. The burette scales at the start and end of each experiment are described below.
Experiment 1: at the start, the scale is numbered 0, 1 and 2 and the bottom of the meniscus is between 0 and 1, at 0.9 cm^{3}. At the end, the scale is numbered 18, 19 and 20 and the bottom of the meniscus is between 19 and 20, at 19.4 cm^{3}.
Experiment 2: at the start, the scale is numbered 3, 4 and 5 and the bottom of the meniscus is between 4 and 5, at 4.1 cm^{3}. At the end, the scale is numbered 40, 41 and 42 and the bottom of the meniscus is between 41 and 42, at 41.1 cm^{3}.
Experiment 3: at the start, the scale is numbered 0, 1 and 2 and the bottom of the meniscus is between 0 and 1, at 0.2 cm^{3}. At the end, the scale is numbered 36, 37 and 38 and the bottom of the meniscus is between 37 and 38, at 37.8 cm^{3}.
quantity / unit | Experiment 1 | Experiment 2 | Experiment 3
final burette reading / cm^{3} |  |  | 
initial burette reading / cm^{3} |  |  | 
volume of aqueous aluminium chloride added / cm^{3} |  |  | 
(a) [4] Use the burette readings described above to record the readings for Experiments 1, 2 and 3 in Table 1 and complete Table 1.
(b) [1] In Experiment 3, the aqueous sodium hydroxide in the conical flask is alkaline. At the end-point, the mixture in the flask is no longer alkaline.

State the colour change seen at the end-point in Experiment 3.
(c) [1] State why the conical flask is swirled as aqueous aluminium chloride is added in Experiment 1.
(d) [1] Suggest why the conical flask is placed on black or dark-coloured paper in Experiments 1 and 2.
(e)(i) [1] Explain why the measuring cylinder is rinsed between Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why the measuring cylinder does not need rinsing between Experiment 2 and Experiment 3.
(f) [3] Compare the concentration of solution F used in Experiment 1 with the concentration of solution G used in Experiment 2.

Explain your answer.
(g) [2] Calculate the volume of aqueous aluminium chloride required when Experiment 1 is carried out with 12 cm^{3} of aqueous sodium hydroxide instead of 33 cm^{3}.
(h) [1] In all three experiments it is more accurate to measure the volume of the aqueous sodium hydroxide using a volumetric pipette instead of a measuring cylinder.

Explain why it is not possible to use a volumetric pipette to measure the volume of aqueous aluminium chloride in these experiments.
-- mark scheme --
(a) [4] M1 all three final burette readings correct: 19.4 (Exp 1), 41.1 (Exp 2), 37.8 (Exp 3) | M2 all three initial burette readings correct: 0.9 (Exp 1), 4.1 (Exp 2), 0.2 (Exp 3) | M3 all three volumes of aqueous aluminium chloride correct: 18.5 (Exp 1), 37.0 (Exp 2), 37.6 (Exp 3) (ecf from readings recorded) | M4 all readings and volumes recorded to one decimal place (e.g. 37.0 not 37)
(b) [1] B1 (from) blue (to) colourless
(c) [1] B1 to mix (reactants)
(d) [1] B1 (white) precipitate / cloudiness easier to see
(e)(i) [1] B1 to clean / to remove solution F
(e)(ii) [1] B1 same solution (of NaOH) used / used for solution G in both
(f) [3] M1 solution G is more concentrated | M2 as larger volume (of AlCl_{3}(aq)) required (in Experiment 2) | M3 quantitative relationship such as: twice as concentrated OR needed twice as much aluminium chloride
(g) [2] M1 6.73 (accept 6.7; from 18.5 x 12 / 33 = 6.727 ) (ecf from the Experiment 1 volume in Table 1) | M2 cm^{3} (unit)
(h) [1] B1 volume used is not fixed / volume needed is not the same in each experiment
```
changed: volume of NaOH in flask 25 cm^{3} -> 33 cm^{3}; drops of indicator 5 -> 7; Experiment 1 initial reading 1.3 -> 0.9 cm^{3}; Experiment 1 final reading 14.7 -> 19.4 cm^{3}; Experiment 2 initial reading 2.7 -> 4.1 cm^{3}; Experiment 2 final reading 29.5 -> 41.1 cm^{3}; Experiment 3 initial reading 0.4 -> 0.2 cm^{3}; Experiment 3 final reading 28.0 -> 37.8 cm^{3}; volume of NaOH in part (g) 10 cm^{3} -> 12 cm^{3}; titres now 18.5, 37.0, 37.6 cm^{3}; answer to (g) 6.7 cm^{3}; burette scales described in words, each with its numbered marks: Experiment 1 start 0, 1, 2 (was 0, 1, 2) and end 18, 19, 20 (was 14, 15, 16); Experiment 2 start 3, 4, 5 (was 2, 3, 4) and end 40, 41, 42 (was 28, 29, 30); Experiment 3 start 0, 1, 2 (was 0, 1, 2) and end 36, 37, 38 (was 27, 28, 29)
notes: check: corrected after the checks found: the question has 10 distinct numbers but the original (with its picture) had 15: state every value the picture showed (the original's were 0.4, 1.3, 2.7, 4...; the original's picture is left out and described in words; check: Burette readings are given as text rather than diagrams, so the reading skill is slightly reduced. The part (b) answer line is also removed. Both variants make the same change.; check: the mark scheme was corrected after review ((a) M3 volumes: Experiment 1 is 19.4-0.9 = 18.5 (correct), Experiment 2 is 41.1-4.1 = 37.0 (correct), but Experiment 3...); check: the mark scheme was corrected after review ((a) M3: Experiment 3 volume should be 37.8 - 0.2 = 37.6, which is correct, but the Experiment 2 volume is 41.1 - 4.1 =...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value recomputes correctly (19.4-0.9=18.5, 41.1-4.1=37.0, 37.8-0.2=37.6, 37.0/18.5=2 so G is twice as concentrated, and...)
**Variant 2: OK** (solver: agree, blind score 15/15)
**Rewritten**
```
A student investigates the reaction between aqueous aluminium chloride and two aqueous solutions of sodium hydroxide, solution F and solution G. Solution F and solution G have different concentrations.

The student does three experiments.

Experiment 1
- Rinse a burette with distilled water and then with aqueous aluminium chloride.
- Rinse a conical flask with distilled water.
- Fill the burette with aqueous aluminium chloride. Run some of the aqueous aluminium chloride out of the burette so that the level is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 20 cm^{3} of solution F into the conical flask.
- Stand the conical flask on a black or dark-coloured sheet of paper.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the mixture just starts to become cloudy.
- Record the final burette reading.

Experiment 2
- Refill the burette with aqueous aluminium chloride. Run some out so that the level is on the burette scale.
- Record the initial burette reading.
- Rinse the conical flask with distilled water.
- Rinse the measuring cylinder with distilled water and then with solution G.
- Use the measuring cylinder to pour 20 cm^{3} of solution G into the conical flask.
- Stand the conical flask on a black or dark-coloured sheet of paper.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the mixture just starts to become cloudy.
- Record the final burette reading.

Experiment 3
- Refill the burette with aqueous aluminium chloride. Run some out so that the level is on the burette scale.
- Record the initial burette reading.
- Rinse the conical flask with distilled water.
- Use the measuring cylinder to pour 20 cm^{3} of solution G into the conical flask.
- Add 6 drops of thymolphthalein indicator to the conical flask.
- Stand the conical flask on a white tile.
- Slowly add aqueous aluminium chloride from the burette to the conical flask, while swirling the flask, until the thymolphthalein indicator changes colour.
- Record the final burette reading.

The burette is read to the nearest 0.1 cm^{3}. The numbers on the burette scale increase downwards. The burette scales at the start and end of each experiment are described below.
Experiment 1: at the start the scale is numbered 1, 2, 3 and the meniscus is between the 1 and the 2 marks, at a reading of 1.6 cm^{3}. At the end the scale is numbered 9, 10, 11 and the meniscus is just below the 10 mark, at a reading of 10.1 cm^{3}.
Experiment 2: at the start the scale is numbered 3, 4, 5 and the meniscus is between the 3 and the 4 marks, at a reading of 3.7 cm^{3}. At the end the scale is numbered 19, 20, 21 and the meniscus is between the 20 and the 21 marks, at a reading of 20.7 cm^{3}.
Experiment 3: at the start the scale is numbered 0, 1, 2 and the meniscus is between the 0 and the 1 marks, at a reading of 0.5 cm^{3}. At the end the scale is numbered 17, 18, 19 and the meniscus is between the 18 and the 19 marks, at a reading of 18.3 cm^{3}.
quantity / unit | Experiment 1 | Experiment 2 | Experiment 3
final burette reading / cm^{3} |  |  | 
initial burette reading / cm^{3} |  |  | 
volume of aqueous aluminium chloride added / cm^{3} |  |  | 
(a) [4] Use the burette readings given above to record the readings for Experiments 1, 2 and 3 in Table 1 and complete Table 1.
(b) [1] In Experiment 3, the aqueous sodium hydroxide in the conical flask is alkaline. At the end-point, the mixture in the flask is no longer alkaline.

State the colour change seen at the end-point in Experiment 3.
(c) [1] State why the conical flask is swirled as aqueous aluminium chloride is added in Experiment 1.
(d) [1] Suggest why the conical flask is placed on black or dark-coloured paper in Experiments 1 and 2.
(e)(i) [1] Explain why the measuring cylinder is rinsed between Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why the measuring cylinder does not need rinsing between Experiment 2 and Experiment 3.
(f) [3] Compare the concentration of solution F used in Experiment 1 with the concentration of solution G used in Experiment 2.

Explain your answer.
(g) [2] Calculate the volume of aqueous aluminium chloride required when Experiment 1 is carried out with 8 cm^{3} of aqueous sodium hydroxide instead of 20 cm^{3}.
(h) [1] In all three experiments it is more accurate to measure the volume of the aqueous sodium hydroxide using a volumetric pipette instead of a measuring cylinder.

Explain why it is not possible to use a volumetric pipette to measure the volume of aqueous aluminium chloride in these experiments.
-- mark scheme --
(a) [4] M1 all three final readings recorded correctly (10.1, 20.7, 18.3) | M2 all three initial readings recorded correctly (1.6, 3.7, 0.5) | M3 all three volumes added correct (8.5, 17.0, 17.8) | M4 all volumes recorded to one decimal place or better
(b) [1] B1 (from) blue (to) colourless
(c) [1] B1 to mix (reactants)
(d) [1] B1 (white) precipitate / cloudiness easier to see
(e)(i) [1] B1 to clean / to remove solution F
(e)(ii) [1] B1 same solution (of NaOH) used / used for solution G in both
(f) [3] M1 solution G is more concentrated | M2 as larger volume (of AlCl_{3}(aq)) required (in Experiment 2) | M3 quantitative relationship such as: twice as concentrated OR needed twice as much aluminium chloride
(g) [2] M1 3.4 (8.5 x 8 / 20) (accept 3.40) | M2 unit cm^{3} given with the value
(h) [1] B1 volume used is not fixed / volume needed is not the same in each experiment
```
changed: volume of NaOH in flask 25 cm^{3} -> 20 cm^{3}; drops of indicator 5 -> 6; Experiment 1 initial reading 1.3 -> 1.6 cm^{3}; scale numbers 0, 1, 2 -> 1, 2, 3; Experiment 1 final reading 14.7 -> 10.1 cm^{3}; scale numbers 14, 15, 16 -> 9, 10, 11; Experiment 2 initial reading 2.7 -> 3.7 cm^{3}; scale numbers 2, 3, 4 -> 3, 4, 5; Experiment 2 final reading 29.5 -> 20.7 cm^{3}; scale numbers 28, 29, 30 -> 19, 20, 21; Experiment 3 initial reading 0.4 -> 0.5 cm^{3}; scale numbers 0, 1, 2 kept; Experiment 3 final reading 28.0 -> 18.3 cm^{3}; scale numbers 27, 28, 29 -> 17, 18, 19; volume of NaOH in part (g) 10 cm^{3} -> 8 cm^{3}; titres now 8.5, 17.0, 17.8 cm^{3}; answer to (g) 3.4 cm^{3}; burette diagrams replaced by a description in words; repair: the unit of the part (g) answer is no longer printed after the answer line, so the student must write it and the unit mark can be earned as in the original
notes: check: corrected after the checks found: the question has 10 distinct numbers but the original (with its picture) had 15: state every value the picture showed (the original's were 0.4, 1.3, 2.7, 4...; the original's picture is left out and described in words; check: the solver raised a concern: Part (f) is ambiguous: cloudiness first appears as Al3+ is added to NaOH, so the link between volume needed and concentration is not clear from the information given (the volume at which permanent...; check: corrected after the checks found: the blind solver scored 13/15, well below the original's 15/15; check: Burette readings are given as text rather than diagrams, so the reading skill is slightly reduced. The statement that the scale numbers increase downwards is odd, because the original does not say...

### numbers p6-112 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
A mixture contains three solid compounds:
- aluminium oxide
- calcium carbonate
- calcium chloride.

Table 4.1 gives some information about the three compounds in the mixture.
name of compound | solubility in water | effect of adding aqueous sodium hydroxide
aluminium oxide | insoluble | reacts to form a soluble compound
calcium carbonate | insoluble | no effect
calcium chloride | soluble | reacts to form an insoluble compound
(a) [6] Plan an experiment to find the percentage by mass of calcium carbonate in the mixture. Your plan must include how you will calculate the percentage by mass of calcium carbonate in the mixture.

You are provided with a sample of the mixture, distilled water, aqueous sodium hydroxide and common laboratory apparatus.
-- mark scheme --
(a) [6] Any six from: | MP1 find mass of mixture | MP2 add water and stir | MP3 filter | MP4 add (excess) aqueous sodium hydroxide to residue and stir | MP5 filter and wash residue / calcium carbonate (with water) and dry | MP6 weigh residue / calcium carbonate | MP7 (mass calcium carbonate / initial mass) × 100 (%)
```
Not applicable: the original has no numbers to change

### numbers p6-122 (applicable: True, control right: False, 12 calls, $1.474)
**Original**
```
A student investigates the temperature change when anhydrous lithium chloride dissolves in water.

The student does five experiments.

Experiment 1
- Use a 50 cm3 measuring cylinder to pour 40 cm3 of distilled water into a 100 cm3 beaker.
- Use a thermometer to measure the initial temperature of the water.
- Add a 2.0 g sample of anhydrous lithium chloride to the water in the beaker.
- Continually stir the mixture in the beaker using the thermometer.
- Measure the highest temperature reached by the mixture in the beaker.
- Empty the beaker and rinse the beaker with distilled water.

Experiment 2
- Repeat Experiment 1 using 30 cm3 of distilled water instead of 40 cm3.

Experiment 3
- Repeat Experiment 1 using 25 cm3 of distilled water instead of 40 cm3.

Experiment 4
- Repeat Experiment 1 using 20 cm3 of distilled water instead of 40 cm3.

Experiment 5
- Repeat Experiment 1 using 15 cm3 of distilled water instead of 40 cm3.
experiment | mass of anhydrous lithium chloride / g | volume of distilled water / cm3 | initial temperature / °C | thermometer diagram for highest temperature reached / °C | highest temperature reached / °C | temperature change / °C
1 | 2.0 | 40 | 22.5 | see figure |  | 
2 |  | 30 | 22.5 | see figure |  | 
3 |  | 25 | 22.5 | see figure |  | 
4 |  | 20 | 22.0 | see figure |  | 
5 |  | 15 | 22.0 | see figure |  | 
[figure] Thermometer scale diagrams with mercury columns. Exp 1: scale 20-30, top of column just above 25 (about 27). Exp 2: scale 20-30, top about 29. Exp 3: scale 25-3
[figure] Blank graph grid. x-axis: volume of water / cm3 from 10 to 45 with labels every 5. y-axis: temperature change / °C, scale not given, only 0 marked at the bottom
(a) [4] Use the information in the description of the experiments and the thermometer diagrams to complete Table 2.1.
(b) [4] Complete a suitable scale on the y-axis and plot your results from Experiments 1 to 5 on Fig. 2.1.

Draw a line of best fit.
(c) [3] Extrapolate the line on your graph in Fig. 2.1 to deduce the temperature change when Experiment 1 is repeated with 45 cm3 of water instead of 40 cm3 of water.

Show clearly on Fig. 2.1 how you worked out your answer.

temperature change =
(d) [1] The energy, in J, given out when 2.0 g of anhydrous lithium chloride dissolves is calculated using the equation shown.

energy given out = temperature change × 4.2 × volume of water

Calculate the energy given out when 2.0 g of anhydrous lithium chloride dissolves in Experiment 5.

energy given out = ... J
(e) [2] Estimate the temperature change when Experiment 1 is repeated using 4.0 g of anhydrous lithium chloride instead of 2.0 g.

Give a reason for your answer.

temperature change
reason
(f) [2] Explain why the results obtained would be more accurate if the beaker used in each experiment was replaced by a polystyrene cup.
(g)(i) [1] Explain why using a burette instead of a measuring cylinder is an improvement.
(g)(ii) [1] Explain why standing the beaker in a water-bath is not an improvement.
-- mark scheme --
(a) [4] all experiments have a mass of 2.0 g of lithium chloride | all temperatures and temperature changes recorded to 1 dp | all five highest temperatures recorded correctly (27.0, 29.0, 30.5, 32.5, 35.5) | all temperature changes calculated correctly (4.5, 6.5, 8.0, 10.5, 13.5)
(b) [4] y-axis scale is linear and points extend over halfway up scale | all points plotted correctly (2 marks) | best fit line
(c) [3] extrapolation shown on graph, this must be a smooth continuation of line to at least a volume of 45 | correct reading from their extrapolation at 45 | °C
(d) [1] 850.5 OR 851
(e) [2] (temperature change approximately) doubled / 9 °C | twice as much lithium chloride dissolved / used (so twice as much energy given out)
(f) [2] polystyrene is a better insulator than glass / it is an insulator | less heat loss (to the surroundings)
(g)(i) [1] (burette more) accurate (than measuring cylinder)
(g)(ii) [1] water-bath would keep temperature constant
```
**Variant 1: OK** (solver: uncertain, blind score 0/18)
**Rewritten**
```
A student investigates the temperature change when anhydrous lithium chloride dissolves in water.

The student does five experiments.

Experiment 1
- Use a measuring cylinder to pour 54 cm^{3} of distilled water into a 250 cm^{3} beaker.
- Use a thermometer to measure the initial temperature of the water.
- Add a 3.0 g sample of anhydrous lithium chloride to the water in the beaker.
- Continually stir the mixture in the beaker using the thermometer.
- Measure the highest temperature reached by the mixture in the beaker.
- Empty the beaker and rinse the beaker with distilled water.

Experiment 2
- Repeat Experiment 1 using 42 cm^{3} of distilled water instead of 54 cm^{3}.

Experiment 3
- Repeat Experiment 1 using 36 cm^{3} of distilled water instead of 54 cm^{3}.

Experiment 4
- Repeat Experiment 1 using 27 cm^{3} of distilled water instead of 54 cm^{3}.

Experiment 5
- Repeat Experiment 1 using 18 cm^{3} of distilled water instead of 54 cm^{3}.

The initial temperatures are given in Table 1. Fig. 1 to Fig. 5 show the thermometer scales for the highest temperature reached in Experiments 1 to 5 respectively. Fig. 6 is a grid for the graph.
experiment | mass of anhydrous lithium chloride / g | volume of distilled water / cm^{3} | initial temperature / °C | highest temperature reached / °C | temperature change / °C
1 | 3.0 | 54 | 19.5 |  | 
2 |  | 42 | 19.5 |  | 
3 |  | 36 | 19.5 |  | 
4 |  | 27 | 19.0 |  | 
5 |  | 18 | 19.0 |  | 
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 24.5
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 26
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 27
[figure] thermometer scale 25 to 35 °C, numbered every 1, 2 small divisions per numbered one, showing 29
[figure] thermometer scale 30 to 40 °C, numbered every 1, 2 small divisions per numbered one, showing 34
[figure] blank graph grid for the student to plot on
(a) [4] Use the information in the description of the experiments and the thermometer diagrams in Fig. 1 to Fig. 5 to complete Table 1.
(b) [4] Complete a suitable scale on the y-axis and plot your results from Experiments 1 to 5 on Fig. 6.

Draw a line of best fit.
(c) [3] Extrapolate the line on your graph in Fig. 6 to deduce the temperature change when Experiment 1 is repeated with 60 cm^{3} of water instead of 54 cm^{3} of water.

Show clearly on Fig. 6 how you worked out your answer.
(d) [1] The energy, in J, given out when 3.0 g of anhydrous lithium chloride dissolves is calculated using the equation shown.

energy given out = temperature change × 2.7 × volume of water

Calculate the energy given out when 3.0 g of anhydrous lithium chloride dissolves in Experiment 5.
(e) [2] Estimate the temperature change when Experiment 1 is repeated using 6.0 g of anhydrous lithium chloride instead of 3.0 g.

Give a reason for your answer.

temperature change
reason
(f) [2] Explain why the results obtained would be more accurate if the beaker used in each experiment was replaced by a polystyrene cup.
(g)(i) [1] Explain why using a burette instead of a measuring cylinder is an improvement.
(g)(ii) [1] Explain why standing the beaker in a water-bath is not an improvement.
-- mark scheme --
(a) [4] all experiments have a mass of 3.0 g of lithium chloride | all temperatures and temperature changes recorded to 1 dp | all five highest temperatures recorded correctly (24.5, 26.0, 27.0, 29.0, 34.0) | all temperature changes calculated correctly (5.0, 6.5, 7.5, 10.0, 15.0)
(b) [4] y-axis scale is linear and points extend over halfway up the scale | first plotting mark: at least 3 of the 5 points plotted correctly (18, 15.0), (27, 10.0), (36, 7.5), (42, 6.5), (54, 5.0) | second plotting mark: all points plotted correctly | best fit line (smooth line through the points)
(c) [3] extrapolation shown on graph: a smooth continuation of the line to at least a volume of 60 | construction line shown on graph from 60 cm^{3} up to the extrapolated line and across to the y-axis | correct reading from their extrapolation at 60 cm^{3} (approximately 4.5; accept 4.3 to 4.7)
(d) [1] 729 (J) (temperature change in Experiment 5 = 34.0 - 19.0 = 15.0 °C; 15.0 × 2.7 × 18 = 729.0)
(e) [2] (temperature change approximately) doubled / 10 °C | twice as much lithium chloride dissolved / used (so twice as much energy given out)
(f) [2] polystyrene is a better insulator than glass / it is an insulator | less heat loss (to the surroundings)
(g)(i) [1] (burette more) accurate (than measuring cylinder)
(g)(ii) [1] water-bath would keep temperature constant
```
changed: mass of lithium chloride 2.0 g -> 3.0 g (and 4.0 g -> 6.0 g in (e)); volumes of water 40, 30, 25, 20, 15 cm^{3} -> 54, 42, 36, 27, 18 cm^{3}; initial temperatures 22.5 / 22 °C -> 19.5 / 19.0 °C; highest temperatures -> 24.5, 26.0, 27.0, 29.0, 34.0 °C; temperature changes -> 5.0, 6.5, 7.5, 10.0, 15.0 °C; extrapolation volume 45 -> 60 cm^{3}; answer about 4.5 °C; energy equation constant 4.2 -> 2.7; energy 851 J -> 729 J; estimate in (e) 9 °C -> 10 °C; measuring cylinder size and beaker size removed/changed (50, 100 cm^{3} -> unspecified cylinder, 250 cm^{3} beaker); thermometer scales redrawn as Fig. 1 to Fig. 5; graph grid is Fig. 6
notes: check: the solver also lost marks on part (d) of the ORIGINAL, so this is not held against the variant: please check that part; check: The thermometer scales are described as 'numbered every 1, 2 small divisions per numbered one', which does not match the original's 10-degree range layout, so the scale reading is slightly different....; check: the mark scheme was corrected after review ((d) 729 is wrong. Experiment 5: temperature change 15.0 × 2.7 × 18 = 729.0, which is correct. (b) and (c) are fine. No...)
**Variant 2: OK** (solver: uncertain, blind score 0/18)
**Rewritten**
```
A student investigates the temperature change when anhydrous lithium chloride dissolves in water.

The student does five experiments.

Experiment 1
- Use a measuring cylinder to pour 48 cm^{3} of distilled water into a 250 cm^{3} beaker.
- Use a thermometer to measure the initial temperature of the water.
- Add a 1.5 g sample of anhydrous lithium chloride to the water in the beaker.
- Continually stir the mixture in the beaker using the thermometer.
- Measure the highest temperature reached by the mixture in the beaker.
- Empty the beaker and rinse the beaker with distilled water.

Experiment 2
- Repeat Experiment 1 using 36 cm^{3} of distilled water instead of 48 cm^{3}.

Experiment 3
- Repeat Experiment 1 using 24 cm^{3} of distilled water instead of 48 cm^{3}.

Experiment 4
- Repeat Experiment 1 using 16 cm^{3} of distilled water instead of 48 cm^{3}.

Experiment 5
- Repeat Experiment 1 using 12 cm^{3} of distilled water instead of 48 cm^{3}.

The initial temperatures are given in Table 1. Fig. 1 to Fig. 5 show the thermometer scales for the highest temperature reached in Experiments 1 to 5 respectively. Fig. 6 is a grid for the graph.
experiment | mass of anhydrous lithium chloride / g | volume of distilled water / cm^{3} | initial temperature / °C | highest temperature reached / °C | temperature change / °C
1 | 1.5 | 48 | 17.5 |  | 
2 |  | 36 | 17.5 |  | 
3 |  | 24 | 17.5 |  | 
4 |  | 16 | 18.0 |  | 
5 |  | 12 | 18.0 |  | 
[figure] thermometer scale 15 to 25 °C, numbered every 1, 2 small divisions per numbered one, showing 20.5
[figure] thermometer scale 15 to 25 °C, numbered every 1, 2 small divisions per numbered one, showing 21.5
[figure] thermometer scale 15 to 25 °C, numbered every 1, 2 small divisions per numbered one, showing 23.5
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 27
[figure] thermometer scale 25 to 35 °C, numbered every 1, 2 small divisions per numbered one, showing 30
[figure] blank graph grid for the student to plot on
(a) [4] Use the information in the description of the experiments and the thermometer diagrams in Fig. 1 to Fig. 5 to complete Table 1.
(b) [4] Complete a suitable scale on the y-axis and plot your results from Experiments 1 to 5 on Fig. 6.

Draw a line of best fit.
(c) [3] Extrapolate the line on your graph in Fig. 6 to deduce the temperature change when Experiment 1 is repeated with 60 cm^{3} of water instead of 48 cm^{3} of water.

Show clearly on Fig. 6 how you worked out your answer.
(d) [1] The energy, in J, given out when 1.5 g of anhydrous lithium chloride dissolves is calculated using the equation shown.

energy given out = temperature change × 2.2 × volume of water

Calculate the energy given out when 1.5 g of anhydrous lithium chloride dissolves in Experiment 5.
(e) [2] Estimate the temperature change when Experiment 1 is repeated using 3.0 g of anhydrous lithium chloride instead of 1.5 g.

Give a reason for your answer.

temperature change
reason
(f) [2] Explain why the results obtained would be more accurate if the beaker used in each experiment was replaced by a polystyrene cup.
(g)(i) [1] Explain why using a burette instead of a measuring cylinder is an improvement.
(g)(ii) [1] Explain why standing the beaker in a water-bath is not an improvement.
-- mark scheme --
(a) [4] all experiments have a mass of 1.5 g of lithium chloride | all temperatures and temperature changes recorded to 1 dp | all five highest temperatures recorded correctly (20.5, 21.5, 23.5, 27.0, 30.0) | all temperature changes calculated correctly (3.0, 4.0, 6.0, 9.0, 12.0)
(b) [4] y-axis scale is linear and points extend over halfway up the scale | first plotting mark: at least 3 of the 5 points plotted correctly (12, 12.0), (16, 9.0), (24, 6.0), (36, 4.0), (48, 3.0) | second plotting mark: all points plotted correctly | best fit line (smooth line through the points)
(c) [3] extrapolation shown on graph: a smooth continuation of the line to at least a volume of 60 | construction line shown on graph from 60 cm^{3} up to the extrapolated line and across to the y-axis | correct reading from their extrapolation at 60 cm^{3} (approximately 2.4; accept 2.2 to 2.6)
(d) [1] 316.8 OR 317
(e) [2] temperature change = 6 °C (accept 5.5 to 6.5 °C; i.e. approximately double the 3.0 °C of Experiment 1) | twice as much lithium chloride dissolves in the same volume (48 cm^{3}) of water, so twice as much energy is given out and the temperature change doubles
(f) [2] polystyrene is a better insulator than glass (accept: polystyrene is an insulator) | less heat/energy is lost to the surroundings, so the measured temperature change is closer to the true value (accept: highest temperature reached is higher / more accurate)
(g)(i) [1] (burette more) accurate (than measuring cylinder)
(g)(ii) [1] water-bath would keep temperature constant
```
changed: mass of lithium chloride 2.0 g -> 1.5 g (and 4.0 g -> 3.0 g in (e)); volumes of water 40, 30, 25, 20, 15 cm^{3} -> 48, 36, 24, 16, 12 cm^{3}; initial temperatures 22.5 / 22 °C -> 17.5 / 18.0 °C; highest temperatures -> 20.5, 21.5, 23.5, 27.0, 30.0 °C; temperature changes -> 3.0, 4.0, 6.0, 9.0, 12.0 °C; extrapolation volume 45 -> 60 cm^{3}; answer about 2.4 °C; energy equation constant 4.2 -> 2.2; energy 851 J -> 317 J; estimate in (e) 9 °C -> 6 °C; measuring cylinder size and beaker size removed/changed (50, 100 cm^{3} -> unspecified cylinder, 250 cm^{3} beaker); thermometer scales redrawn as Fig. 1 to Fig. 5; graph grid is Fig. 6
notes: check: the solver also lost marks on part (d) of the ORIGINAL, so this is not held against the variant: please check that part; check: Volumes 16 and 12 cm3 are not evenly spaced and the data fits an inverse-type curve (ΔT ∝ 1/V), so the line of best fit is a curve rather than the straight line of the original. This makes the graph...; check: the mark scheme was corrected after review ((c) The expected extrapolated value of about 2.4 is inconsistent with the table: the data follow ΔT×V = 144, giving...); check: the mark scheme was corrected after review ((d) Experiment 5 energy is 12.0 × 2.2 × 12 = 316.8, which is correct, but the scheme's (e) 'temperature change = 6 °C'...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (Every value checks out: the temperature changes are 3.0, 4.0, 6.0, 9.0 and 12.0 °C, change × volume is always 144 so 60 cm³ gives 2.4 °C...)

### numbers p6-133 (applicable: True, control right: True, 6 calls, $0.526)
**Original**
```
Eggshells are made from a mixture of calcium carbonate and other insoluble substances.

Calcium carbonate reacts with dilute hydrochloric acid. The equation for the reaction is shown.

CaCO3(s) + 2HCl(aq) → CaCl2(aq) + H2O(l) + CO2(g)

The other substances in eggshells do not react with dilute hydrochloric acid.

A student finds the percentage by mass of calcium carbonate in an eggshell.

Fig. 1.1 shows the first three steps of the method the student uses.
mass of small pieces of eggshell / g | 2.00
mass of dry residue after filtration / g | 0.11
[figure] Three steps. Step 1: Grind the eggshell into small pieces; a mortar and pestle with eggshell pieces in the mortar (labelled mortar, pestle, eggshell). Step 2: F
(a)(i) [1] Describe what is seen when the calcium carbonate in the eggshell reacts with dilute hydrochloric acid.
(a)(ii) [2] Describe what the student should do to make sure the acid is in excess and all of the calcium carbonate has reacted.
(b) [0] After step 3, the student filters the mixture to obtain the unreacted solid left from the eggshell.
(b)(i) [2] Draw a labelled diagram of the apparatus the student should use to filter the mixture.
(b)(ii) [2] After the filtration, the student washes the residue.

Identify the two substances removed from the residue by washing.

substance 1
substance 2
(b)(iii) [2] After washing the residue, the student dries the residue in an oven. The student then measures the mass of the dry residue.

The masses the student records are shown in Table 1.1.

Use the data in Table 1.1 to calculate the percentage by mass of calcium carbonate in the eggshell.

percentage of calcium carbonate =
-- mark scheme --
(a)(i) [1] effervescence/fizzing/bubbles
(a)(ii) [2] M1 test with universal indicator | M2 turns red/orange | OR | M1 add (more) acid | M2 no fizzing/bubbles/effervescence
(b)(i) [2] M1 diagram showing filter paper in a funnel (both funnel and paper must be visible) | M2 labels
(b)(ii) [2] M1 (dilute) hydrochloric acid | M2 calcium chloride
(b)(iii) [2] M1 2.00 – 0.11 = 1.89 | M2 (1.89 ÷ 2.00) × 100 = 94.5
```
**Variant 1: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
Eggshells are made from a mixture of calcium carbonate and other insoluble substances.

Calcium carbonate reacts with dilute hydrochloric acid. The equation for the reaction is shown.

CaCO_{3}(s) + 2HCl(aq) → CaCl_{2}(aq) + H_{2}O(l) + CO_{2}(g)

The other substances in eggshells do not react with dilute hydrochloric acid.

A student finds the percentage by mass of calcium carbonate in an eggshell.

The student first grinds the eggshell into small pieces using a mortar and pestle. The student then finds the mass of the small pieces of eggshell using a balance. The student then adds the small pieces of eggshell to excess dilute hydrochloric acid in a conical flask. The flask stands on a gauze on a tripod and is heated gently with a Bunsen burner. The student warms the mixture while stirring it with a glass rod.

The mass of the small pieces of eggshell is 1.50 g. The mass of the dry residue after filtration is 0.30 g.
(a)(i) [1] Describe what is seen when the calcium carbonate in the eggshell reacts with dilute hydrochloric acid.
(a)(ii) [2] Describe what the student should do to make sure the acid is in excess and all of the calcium carbonate has reacted.
(b) [0] After warming, the student filters the mixture to obtain the unreacted solid left from the eggshell.
(b)(i) [2] Draw a labelled diagram of the apparatus the student should use to filter the mixture.
(b)(ii) [2] After the filtration, the student washes the residue.

Identify the two substances removed from the residue by washing.
(b)(iii) [2] After washing the residue, the student dries the residue in an oven. The student then measures the mass of the dry residue.

Use the masses given (small pieces of eggshell 1.50 g; dry residue 0.30 g) to calculate the percentage by mass of calcium carbonate in the eggshell.
-- mark scheme --
(a)(i) [1] effervescence / fizzing / bubbles
(a)(ii) [2] M1 test with universal indicator (or add more acid) | M2 turns red / orange (or no more fizzing / bubbles / effervescence) OR M1 add (more) acid, M2 no fizzing / bubbles / effervescence
(b) [0] 
(b)(i) [2] M1 diagram showing filter paper in a funnel (both funnel and paper must be visible) | M2 labels (e.g. funnel, filter paper, filtrate / conical flask)
(b)(ii) [2] M1 (dilute) hydrochloric acid | M2 calcium chloride
(b)(iii) [2] M1 1.50 – 0.30 = 1.20 | M2 (1.20 ÷ 1.50) × 100 = 80.0 (%)
```
changed: mass of eggshell pieces 2.00 g -> 1.50 g; mass of dry residue 0.11 g -> 0.30 g; answer 94.5% -> 80.0%; step numbers and Table reference removed (described in words, values given in text)
notes: the original's picture is left out and described in words; check: Figure and table replaced by text; the answer lines for (b)(ii) are not shown but the task is unchanged. Stem now says 'warming' instead of 'step 3'.
**Variant 2: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
Eggshells are made from a mixture of calcium carbonate and other insoluble substances.

Calcium carbonate reacts with dilute hydrochloric acid. The equation for the reaction is shown.

CaCO_{3}(s) + 2HCl(aq) → CaCl_{2}(aq) + H_{2}O(l) + CO_{2}(g)

The other substances in eggshells do not react with dilute hydrochloric acid.

A student finds the percentage by mass of calcium carbonate in an eggshell.

The student first grinds the eggshell into small pieces using a mortar and pestle. The student then finds the mass of the small pieces of eggshell using a balance. The student then adds the small pieces of eggshell to excess dilute hydrochloric acid in a conical flask. The flask stands on a gauze on a tripod and is heated gently with a Bunsen burner. The student warms the mixture while stirring it with a glass rod.

The mass of the small pieces of eggshell is 1.20 g. The mass of the dry residue after filtration is 0.42 g.
(a)(i) [1] Describe what is seen when the calcium carbonate in the eggshell reacts with dilute hydrochloric acid.
(a)(ii) [2] Describe what the student should do to make sure the acid is in excess and all of the calcium carbonate has reacted.
(b) [0] After warming, the student filters the mixture to obtain the unreacted solid left from the eggshell.
(b)(i) [2] Draw a labelled diagram of the apparatus the student should use to filter the mixture.
(b)(ii) [2] After the filtration, the student washes the residue.

Identify the two substances removed from the residue by washing.
(b)(iii) [2] After washing the residue, the student dries the residue in an oven. The student then measures the mass of the dry residue.

Use the masses given (small pieces of eggshell 1.20 g; dry residue 0.42 g) to calculate the percentage by mass of calcium carbonate in the eggshell.
-- mark scheme --
(a)(i) [1] effervescence / fizzing / bubbles
(a)(ii) [2] M1 test with universal indicator (or add more acid) | M2 turns red / orange (or no more fizzing / bubbles / effervescence) OR M1 add (more) acid, M2 no fizzing / bubbles / effervescence
(b) [0] 
(b)(i) [2] M1 diagram showing filter paper in a funnel (both funnel and paper must be visible) | M2 labels (e.g. funnel, filter paper, filtrate / conical flask)
(b)(ii) [2] M1 (dilute) hydrochloric acid | M2 calcium chloride
(b)(iii) [2] M1 1.20 – 0.42 = 0.78 | M2 (0.78 ÷ 1.20) × 100 = 65.0 (%)
```
changed: mass of eggshell pieces 2.00 g -> 1.20 g; mass of dry residue 0.11 g -> 0.42 g; answer 94.5% -> 65.0%; step numbers and Table reference removed (described in words, values given in text)
notes: the original's picture is left out and described in words; check: Figure and table replaced by text; the task is unchanged. Numbers are less tidy (0.78/1.20) but the calculation has the same two steps.

### numbers p6-140 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
Duralumin is an alloy containing a mixture of the metals aluminium, copper, magnesium and manganese only.

Table 4.1 gives some information about the four metals in duralumin.
metal | reaction with dilute hydrochloric acid | reaction with dilute nitric acid
aluminium | reacts to form a soluble salt | does not react
copper | does not react | reacts very slowly at room temperature and quickly when heated to form a soluble salt
magnesium | reacts quickly to form a soluble salt | reacts quickly to form a soluble salt
manganese | reacts quickly to form a soluble salt | reacts quickly to form a soluble salt
(a) [6] Plan an investigation to find the percentage by mass of aluminium in a sample of duralumin. Your plan must include how you will calculate the percentage by mass of aluminium in duralumin.

You are provided with a powdered sample of the alloy duralumin, dilute hydrochloric acid, dilute nitric acid, distilled water and common laboratory apparatus.
-- mark scheme --
(a) [6] any 6 from: | MP1 find mass of duralumin | MP2 add (dilute) nitric acid | MP3 acid in excess | MP4 heat/warm | MP5 filter | MP6 wash (the residue/solid/aluminium with distilled water) and dry the residue and then find the mass (of the aluminium) | MP7 percentage aluminium = (mass of aluminium ÷ mass alloy) × 100
```
Not applicable: the original has no numbers to change
