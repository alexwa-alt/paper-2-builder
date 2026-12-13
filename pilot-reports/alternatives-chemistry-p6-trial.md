# Structured questions: rewriting pilot (chemistry-p6, 17 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$3.61** (779,733 tokens in, 243,883 out, 136 calls) in 7.5 minutes.

## numbers

- Tried 17; the AI judged 9 applicable (not applicable: {'the original has no numbers to change': 6, 'The only number in this planning question is the fixed conversion 1 dm^{3} = 1000 cm^{3}, ': 1}).
- Variants written: 25; passed every check: **13**; blind solver agreed: 12; uncertain (it lost marks on the original): 7; questions where it did: 3.
- Questions with at least one good variant: 8 of 9. Variants corrected by a repair call after failing a check: 6.
- 130 calls (about US$0.212 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(i) 'about 35 cm^3 (accept 34 to 36)' is wrong. Between 8 cm^3 (31) a
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(i) 'about 50 cm3 (accept 48 to 51)' is wrong for the data. Interpola
  - 1 x the mark scheme is still wrong after 2 repairs: (f) is wrong in places: 'about 26-27 cm3 at 19 cm3 of acid' is half of 5
  - 1 x the mark scheme is still wrong after 2 repairs: In (c) the expected reading of 'about 11-12 cm3 (accept 10 to 12)' is un
  - 1 x the mark scheme is still wrong after 2 repairs: (c) The justification is wrong: the curve's gradient between 24 and 32 c
  - 1 x the mark scheme is still wrong after 2 repairs: Part (d): 6.5 °C is wrong. Experiment 6 gives 13.0 °C, so halving gives 
  - 1 x the mark scheme is still wrong after 2 repairs: (a) Experiment 3 change should be 32.5 - 24.0 = 8.5, which is correct, b
  - 1 x the mark scheme is still wrong after 2 repairs: (a) Experiment 5 mass: 75.3 - 56.1 = 19.2 is correct, but the (c)(ii) wo
  - 1 x the mark scheme is still wrong after 2 repairs: (g) M1 '4.32 / 4.3' is correct (10.8 x 8/20 = 4.32), so there is no erro
  - 1 x the mark scheme is still wrong after 2 repairs: (a) Experiment 3 volume: 20.4 - 0.9 = 19.5, correct. Experiment 1: 11.4 
  - 1 x the mark scheme is still wrong after 2 repairs: (c) The scheme gives 2.5 °C at 54 cm3. The line through the data (46 cm3
  - 1 x write the Table 1 heading 'value' as 'quantity / unit' (numbers only in the cells)

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| B | numbers | 2 | 2 | 4 | 3 | 75% |
| M | numbers | 4 | 4 | 14 | 6 | 43% |
| W | numbers | 3 | 2 | 7 | 4 | 57% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is wrong. Between N cm^N (P) and N cm^N (P) the gradie |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is wrong for the data. Interpolating between (N ) and  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) is wrong in places: '_' is half of N (N ), which is fine.  |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P) the expected reading of '_' is unreliable. The data fal |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The justification is wrong: the curve's gradient between N |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): N °C is wrong. Experiment N gives N °C, so halving g |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Experiment N change should be N - N = N which is correct,  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Experiment N mass: N - N = N is correct, but the (P) worki |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) MN '_' is correct (N x N /N = N ), so there is no error th |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) Experiment N volume: N - N = N correct. Experiment N : N - |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The scheme gives N °C at N cmN . The line through the data |
| 1 | 1 | write the Table N heading '_' as '_' (numbers only in the cells) |

## Questions that never got a good variant (1): numbers p6-94

## Judged not applicable by the AI

- 6 x the original has no numbers to change
- 1 x The only number in this planning question is the fixed conversion N dm^{N } = N cm^{N }, which cannot be chang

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

### numbers p6-6 (applicable: None, control right: None, 0 calls, $2.073)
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

### numbers p6-10 (applicable: True, control right: False, 21 calls, $1.897)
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
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (c)(i) 'about 35 cm^3 (accept 34 to 36)' is wrong. Between 8 cm^3 (31) and 11 cm^3 (43) the gradient is 4 cm^3 per cm^3, so 9 cm^3 gives about 35 only if the...** (solver: concern, blind score 16/16)
**Rewritten**
```
A student investigated the volume of gas made when sodium carbonate reacts with dilute hydrochloric acid.

Five experiments were carried out. In each experiment the boiling tube was closed with a bung. A rubber delivery tube led from the bung into a trough of water and ended under an inverted 250 cm^{3} measuring cylinder, which was full of water and held by a clamp.

Experiment 1
- Using a measuring cylinder, 18 cm^{3} of dilute hydrochloric acid was poured into a boiling tube.
- The apparatus was set up as described.
- The bung was removed from the boiling tube.
- 3.5 g of sodium carbonate was added to the boiling tube and the bung was immediately replaced.
- When no more gas was being collected, the volume of gas in the measuring cylinder was measured.

Experiment 2
- Experiment 1 was repeated using 15 cm^{3} of dilute hydrochloric acid instead of 18 cm^{3}.

Experiment 3
- Experiment 2 was repeated using 13 cm^{3} of dilute hydrochloric acid instead of 15 cm^{3}.

Experiment 4
- Experiment 3 was repeated using 11 cm^{3} of dilute hydrochloric acid instead of 13 cm^{3}.

Experiment 5
- Experiment 4 was repeated using 8 cm^{3} of dilute hydrochloric acid instead of 11 cm^{3}.

The volumes of gas read from the scale of the inverted measuring cylinder were: Experiment 1, 70 cm^{3}; Experiment 2, 59 cm^{3}; Experiment 3, 51 cm^{3}; Experiment 4, 43 cm^{3}; Experiment 5, 31 cm^{3}.
experiment | volume of dilute hydrochloric acid / cm^{3} | volume of gas collected / cm^{3}
1 |  | 
2 |  | 
3 |  | 
4 |  | 
5 |  | 
[figure] blank graph grid for the student to plot on
(a) [3] Use the information in the description of the experiments to complete Table 1.
(b) [4] Write a suitable scale on the y-axis and plot the results from Experiments 1 to 5 on the grid in Fig. 1. Draw a straight line of best fit.
(c)(i) [2] From your graph, deduce the volume of gas that would be collected if 9 cm^{3} of dilute hydrochloric acid was used.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The volume of gas made per cm^{3} of dilute hydrochloric acid can be calculated using the equation shown.

volume of gas per cm^{3} of acid = volume of gas collected in cm^{3} / volume of acid in cm^{3}

Use this equation and your answer to (c)(i) to calculate the volume of gas made per cm^{3} of dilute hydrochloric acid.
(d) [0] The bung was removed and then replaced immediately after the sodium carbonate was added to the boiling tube.
(d)(i) [1] Explain why the bung must be replaced immediately after the sodium carbonate is added to the boiling tube.
(d)(ii) [2] Explain how the apparatus could be altered so that the bung does not have to be removed. You may draw a diagram to explain your answer.
(e) [1] State one advantage of using a burette rather than a measuring cylinder to measure the volume of the dilute hydrochloric acid.
(f) [2] In Experiments 1 to 5, the sodium carbonate was in excess.

Sketch on the grid the graph you would expect if all of the experiments were repeated using dilute hydrochloric acid of half the concentration.

Label your line F.
-- mark scheme --
(a) [3] all five volumes of acid entered correctly in Table 1 (18, 15, 13, 11, 8) | at least 4 volumes of gas entered correctly (70, 59, 51, 43, 31) | all five volumes of gas entered correctly (70, 59, 51, 43, 31)
(b) [4] suitable scale on y-axis: uses more than half the grid, even steps (e.g. 10 cm^3 per 2 cm), axis labelled with units | plots 4 or 5 points correctly to within half a small square | all 5 points plotted correctly | straight line of best fit drawn through the points (ruled, no kinks, not forced through the origin)
(c)(i) [2] correct reading from the line of best fit at 9 cm^3 of acid: about 35 cm^3 (accept 34 to 36 cm^3, or the corresponding value from the student's line) | working shown on graph: vertical line from 9 cm^3 on the x-axis to the line and horizontal line across to the y-axis
(c)(ii) [1] answer to (c)(i) divided by 9 (usually 3.9 cm^3, accept 3.8 to 4.0), ecf from (c)(i)
(d) [0] 
(d)(i) [1] gas escapes before bung is replaced / so that gas does not escape
(d)(ii) [2] either: place one reagent in a small tube inside the boiling tube / flask | tip / shake the tube to start the reaction OR: use a divided flask / tip flask to start the reaction
(e) [1] more accurate
(f) [2] line F is a straight line below the plotted line (volumes lower than the original line at every acid volume), not required to pass through the origin | volumes of gas are half those of the plotted line at every acid volume (e.g. about 17.5 cm^3 at 9 cm^3 of acid, accept 17 to 18)
```
changed: cylinder size 100 cm^{3} -> 250 cm^{3}; mass of sodium carbonate 2.5 g -> 3.5 g; acid volumes 16, 14, 12, 10, 6 -> 18, 15, 13, 11, 8 cm^{3}; gas volumes 56, 49, 44, 37, 26 -> 70, 59, 51, 43, 31 cm^{3}; volume read from graph 7 cm^{3} -> 9 cm^{3} of acid (answer 29 -> 35 cm^{3}, ratio 3.9); x-axis of grid 4 to 16 -> 0 to 20 cm^{3}; scale diagrams replaced by readings given in words
notes: pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: The stated 3.5 g of sodium carbonate is not enough to be in excess in Experiment 1 for 18 cm3 of acid unless the acid is dilute (this depends on the unspecified concentration). Also, the graph is not...; check: skills or steps differ from the original (The cylinder readings are given as numbers, so students no longer read the inverted measuring cylinder diagram. Part (a) is easier as a...); check: the mark scheme was corrected after review ((c)(i) the reading of 35 cm3 is too high. The line through the data gives about 37 cm3 at 9 cm3, so the accepted range...); check: the mark scheme was corrected after review ((c)(i) 9 cm3: the data points (8, 31) and (11, 43) give a gradient of 4 per cm3, so 9 cm3 gives about 35 cm3, not 37...)
**Variant 2: OK** (solver: uncertain, blind score 15/16)
**Rewritten**
```
A student investigated the volume of gas made when sodium carbonate reacts with dilute hydrochloric acid.

Five experiments were carried out. In each experiment the boiling tube was closed with a bung. A rubber delivery tube led from the bung into a trough of water and ended under an inverted 150 cm^{3} measuring cylinder, which was full of water and held by a clamp.

Experiment 1
- Using a measuring cylinder, 22 cm^{3} of dilute hydrochloric acid was poured into a boiling tube.
- The apparatus was set up as described.
- The bung was removed from the boiling tube.
- 4.2 g of sodium carbonate was added to the boiling tube and the bung was immediately replaced.
- When no more gas was being collected, the volume of gas in the measuring cylinder was measured.

Experiment 2
- Experiment 1 was repeated using 19 cm^{3} of dilute hydrochloric acid instead of 22 cm^{3}.

Experiment 3
- Experiment 2 was repeated using 17 cm^{3} of dilute hydrochloric acid instead of 19 cm^{3}.

Experiment 4
- Experiment 3 was repeated using 13 cm^{3} of dilute hydrochloric acid instead of 17 cm^{3}.

Experiment 5
- Experiment 4 was repeated using 9 cm^{3} of dilute hydrochloric acid instead of 13 cm^{3}.

The volumes of gas read from the scale of the inverted measuring cylinder were: Experiment 1, 62 cm^{3}; Experiment 2, 53 cm^{3}; Experiment 3, 48 cm^{3}; Experiment 4, 36 cm^{3}; Experiment 5, 25 cm^{3}.
experiment | volume of dilute hydrochloric acid / cm^{3} | volume of gas collected / cm^{3}
1 |  | 
2 |  | 
3 |  | 
4 |  | 
5 |  | 
[figure] blank graph grid for the student to plot on
(a) [3] Use the information in the description of the experiments to complete Table 1.
(b) [4] Write a suitable scale on the y-axis and plot the results from Experiments 1 to 5 on the grid in Fig. 1. Draw a straight line of best fit.
(c)(i) [2] From your graph, deduce the volume of gas that would be collected if 11 cm^{3} of dilute hydrochloric acid was used.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The volume of gas made per cm^{3} of dilute hydrochloric acid can be calculated using the equation shown.

volume of gas per cm^{3} of acid = volume of gas collected in cm^{3} / volume of acid in cm^{3}

Use this equation and your answer to (c)(i) to calculate the volume of gas made per cm^{3} of dilute hydrochloric acid.
(d) [0] The bung was removed and then replaced immediately after the sodium carbonate was added to the boiling tube.
(d)(i) [1] Explain why the bung must be replaced immediately after the sodium carbonate is added to the boiling tube.
(d)(ii) [2] Explain how the apparatus could be altered so that the bung does not have to be removed. You may draw a diagram to explain your answer.
(e) [1] State one advantage of using a burette rather than a measuring cylinder to measure the volume of the dilute hydrochloric acid.
(f) [2] In Experiments 1 to 5, the sodium carbonate was in excess.

Sketch on the grid the graph you would expect if all of the experiments were repeated using dilute hydrochloric acid of half the concentration.

Label your line F.
-- mark scheme --
(a) [3] all volumes of dilute hydrochloric acid correct (22, 19, 17, 13, 9) | volumes of gas recorded correctly, at least 4 correct | all five volumes of gas correct (62, 53, 48, 36, 25)
(b) [4] suitable scale for y-axis (uses more than half the grid, even steps) | plotting: all 5 points correct | plotting: 4 points correct scores 1 (so 2 marks for all 5, 1 mark for 4; this mark is for all 5 points correct) | line drawn is a straight line of best fit
(c)(i) [2] correct reading from graph (usually 31 cm^{3}, accept 30 to 32) | working shown on graph
(c)(ii) [1] answer to (c)(i) ÷ 11 (usually 2.8 cm^{3}), ecf from (c)(i)
(d) [0] 
(d)(i) [1] gas escapes before bung is replaced / so that gas does not escape
(d)(ii) [2] either: place one reagent in a small tube inside the boiling tube / flask | tip / shake the tube to start the reaction OR: use a divided flask / tip flask to start the reaction
(e) [1] more accurate
(f) [2] line drawn is below plotted line | volumes are half of the values of plotted line (e.g. about 15.5 cm^{3} at 11 cm^{3} of acid)
```
changed: cylinder size 100 cm^{3} -> 150 cm^{3}; mass of sodium carbonate 2.5 g -> 4.2 g; acid volumes 16, 14, 12, 10, 6 -> 22, 19, 17, 13, 9 cm^{3}; gas volumes 56, 49, 44, 37, 26 -> 62, 53, 48, 36, 25 cm^{3}; volume read from graph 7 cm^{3} -> 11 cm^{3} of acid (answer 29 -> 31 cm^{3}, ratio 2.8); x-axis of grid 4 to 16 -> 0 to 24 cm^{3}; scale diagrams replaced by readings given in words
notes: pictures: 1 redrawn, 2 described in words; check: skills or steps differ from the original (The cylinder readings are given as numbers, so students no longer read the inverted measuring cylinder diagram. Part (a) is easier as a...)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-q1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-q1.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-q2.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-q2.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-q3.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-q3.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-ms1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-10-numbers-2-ms1.png)
**Variant 3: FAILED: the mark scheme is still wrong after 2 repairs: (c)(i) 'about 50 cm3 (accept 48 to 51)' is wrong for the data. Interpolating between (8, 44) and (11, 61) gives about 50.9 at 9 cm3 (9 cm3 reads about 50 on a...** (solver: concern, blind score 16/16)
**Rewritten**
```
A student investigated the volume of gas made when sodium carbonate reacts with dilute hydrochloric acid.

Five experiments were carried out using the same apparatus. The apparatus was a boiling tube closed with a bung. A rubber delivery tube led from the bung into a trough of water and ended under an inverted 250 cm^{3} measuring cylinder full of water, held by a clamp.

Experiment 1
- Using a measuring cylinder, 18 cm^{3} of dilute hydrochloric acid was poured into a boiling tube.
- The apparatus was set up as described.
- The bung was removed from the boiling tube.
- 3.5 g of sodium carbonate was added to the boiling tube and the bung was immediately replaced.
- When no more gas was being collected, the volume of gas in the measuring cylinder was measured.

Experiment 2
- Experiment 1 was repeated using 15 cm^{3} of dilute hydrochloric acid instead of 18 cm^{3}.

Experiment 3
- Experiment 2 was repeated using 13 cm^{3} of dilute hydrochloric acid instead of 15 cm^{3}.

Experiment 4
- Experiment 3 was repeated using 11 cm^{3} of dilute hydrochloric acid instead of 13 cm^{3}.

Experiment 5
- Experiment 4 was repeated using 8 cm^{3} of dilute hydrochloric acid instead of 11 cm^{3}.

The volume of gas collected was read from the scale on the inverted measuring cylinder each time. The readings were: Experiment 1, 99 cm^{3}; Experiment 2, 83 cm^{3}; Experiment 3, 71 cm^{3}; Experiment 4, 61 cm^{3}; Experiment 5, 44 cm^{3}.

Table 1 is for the results. Fig. 1 is a blank grid for the graph.
experiment | volume of dilute hydrochloric acid / cm^{3} | volume of gas collected / cm^{3}
1 |  | 
2 |  | 
3 |  | 
4 |  | 
5 |  | 
[figure] blank graph grid for the student to plot on
(a) [3] Use the information in the description of the experiments and the measuring cylinder readings to complete Table 1.
(b) [4] On the grid in Fig. 1, label the x-axis volume of dilute hydrochloric acid / cm^{3} and the y-axis volume of gas collected / cm^{3}. Write a suitable scale on each axis and plot the results from Experiments 1 to 5. Draw a straight line of best fit.
(c)(i) [2] From your graph, deduce the volume of gas that would be collected if 9 cm^{3} of dilute hydrochloric acid was used.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The volume of gas made per cm^{3} of dilute hydrochloric acid can be calculated using the equation shown.

volume of gas per cm^{3} of acid = volume of gas collected in cm^{3} / volume of acid in cm^{3}

Use this equation and your answer to (c)(i) to calculate the volume of gas made per cm^{3} of dilute hydrochloric acid.
(d) [0] The bung was removed and then replaced immediately after the sodium carbonate was added to the boiling tube.
(d)(i) [1] Explain why the bung must be replaced immediately after the sodium carbonate is added to the boiling tube.
(d)(ii) [2] Explain how the apparatus could be altered so that the bung does not have to be removed. You may draw a diagram to explain your answer.
(e) [1] State one advantage of using a burette rather than a measuring cylinder to measure the volume of the dilute hydrochloric acid.
(f) [2] In Experiments 1 to 5, the sodium carbonate was in excess.

Sketch on the grid the graph you would expect if all of the experiments were repeated using dilute hydrochloric acid of half the concentration.

Label your line F.
-- mark scheme --
(a) [3] all volumes of dilute hydrochloric acid correct (18, 15, 13, 11, 8) | all volumes of gas recorded correctly (99, 83, 71, 61, 44) | (4 correct volumes of gas scores 1 of these 2 marks) second mark for gas volumes: all five correct
(b) [4] suitable scale on the y-axis (uses over half the grid, sensible divisions) | all 5 points plotted correctly (4 correct scores 1 of the 2 plotting marks) - first plotting mark | all 5 points plotted correctly - second plotting mark (all five correct to half a small square) | line drawn is a straight line of best fit
(c)(i) [2] correct reading from the candidate's line at 9 cm^3 of acid: about 50 cm^3 (accept 48 to 51 cm^3) | working shown on the graph: vertical line from 9 cm^3 on the x-axis up to the line of best fit, then a horizontal line across to the y-axis
(c)(ii) [1] answer to (c)(i) divided by 9, e.g. 50 / 9 = 5.6 cm^3 (accept 5.3 to 5.7 for readings of 48 to 51; ecf from (c)(i))
(d) [0] 
(d)(i) [1] gas escapes before bung is replaced / so that gas does not escape
(d)(ii) [2] either: place one reagent in a small tube inside the boiling tube / flask | tip / shake tube to start reaction OR: use a divided flask / tip flask to start reaction
(e) [1] more accurate
(f) [2] straight line drawn below the plotted line, starting at the same point on the x-axis as the original line (ignore whether it passes exactly through the origin) and labelled F | gas volumes are half of those on the plotted line at each acid volume, e.g. about 25 cm^3 at 9 cm^3 of acid (gradient about half the original)
```
changed: mass of sodium carbonate 2.5 g -> 3.5 g; acid volumes 16, 14, 12, 10, 6 cm^{3} -> 18, 15, 13, 11, 8 cm^{3}; gas volumes 56, 49, 44, 37, 26 cm^{3} -> 99, 83, 71, 61, 44 cm^{3}; measuring cylinder 100 cm^{3} -> 250 cm^{3}; volume of acid in (c)(i) 7 cm^{3} -> 9 cm^{3}; gas reading diagrams replaced by readings given in words; answers 29 cm^{3} and about 4.1 -> 49.5 cm^{3} and 5.5 cm^{3}
notes: pictures: 1 redrawn, 2 described in words; check: the solver raised a concern: The 3.5 g of sodium carbonate would not be in excess in Experiment 1 (3.5 g is about 0.033 mol, needing about 0.066 mol HCl) unless the acid is quite dilute; the acid concentration is not given. Also...; check: skills or steps differ from the original (Gas volumes are given as numbers instead of being read from the measuring cylinder diagrams, so the reading skill in (a) is lost. The...); check: the mark scheme was corrected after review ((c)(i) 'about 49.5 cm3' is wrong. The line through (8,44) and (11,61) gives about 5.67 cm3 per cm3 of acid, so at 9 cm3...); check: the mark scheme was corrected after review ((c)(i) and (c)(ii): the data points (8, 44) and (11, 61) give about 8.5 cm3 at 9 cm3 of acid... check: the line through...)
**Variant 4: FAILED: the mark scheme is still wrong after 2 repairs: (f) is wrong in places: 'about 26-27 cm3 at 19 cm3 of acid' is half of 53 (26.5), which is fine. But 'about 10 cm3 at 7 cm3 of acid' is half of 20, fine. The...** (solver: uncertain, blind score 16/16)
**Rewritten**
```
A student investigated the volume of gas made when sodium carbonate reacts with dilute hydrochloric acid.

Five experiments were carried out using the same apparatus. The apparatus was a boiling tube closed with a bung. A rubber delivery tube led from the bung into a trough of water and ended under an inverted 150 cm^{3} measuring cylinder full of water, held by a clamp.

Experiment 1
- Using a measuring cylinder, 19 cm^{3} of dilute hydrochloric acid was poured into a boiling tube.
- The apparatus was set up as described.
- The bung was removed from the boiling tube.
- 3.8 g of sodium carbonate was added to the boiling tube and the bung was immediately replaced.
- When no more gas was being collected, the volume of gas in the measuring cylinder was measured.

Experiment 2
- Experiment 1 was repeated using 17 cm^{3} of dilute hydrochloric acid instead of 19 cm^{3}.

Experiment 3
- Experiment 2 was repeated using 13 cm^{3} of dilute hydrochloric acid instead of 17 cm^{3}.

Experiment 4
- Experiment 3 was repeated using 9 cm^{3} of dilute hydrochloric acid instead of 13 cm^{3}.

Experiment 5
- Experiment 4 was repeated using 7 cm^{3} of dilute hydrochloric acid instead of 9 cm^{3}.

The volume of gas collected was read from the scale on the inverted measuring cylinder each time. The readings were: Experiment 1, 53 cm^{3}; Experiment 2, 48 cm^{3}; Experiment 3, 36 cm^{3}; Experiment 4, 25 cm^{3}; Experiment 5, 20 cm^{3}.

Table 1 is for the results. Fig. 1 is a blank grid for the graph.
experiment | volume of dilute hydrochloric acid / cm^{3} | volume of gas collected / cm^{3}
1 |  | 
2 |  | 
3 |  | 
4 |  | 
5 |  | 
[figure] blank graph grid for the student to plot on
(a) [3] Use the information in the description of the experiments and the measuring cylinder readings to complete Table 1.
(b) [4] On the grid in Fig. 1, label the x-axis volume of dilute hydrochloric acid / cm^{3} and the y-axis volume of gas collected / cm^{3}. Write a suitable scale on each axis and plot the results from Experiments 1 to 5. Draw a straight line of best fit.
(c)(i) [2] From your graph, deduce the volume of gas that would be collected if 11 cm^{3} of dilute hydrochloric acid was used.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The volume of gas made per cm^{3} of dilute hydrochloric acid can be calculated using the equation shown.

volume of gas per cm^{3} of acid = volume of gas collected in cm^{3} / volume of acid in cm^{3}

Use this equation and your answer to (c)(i) to calculate the volume of gas made per cm^{3} of dilute hydrochloric acid.
(d) [0] The bung was removed and then replaced immediately after the sodium carbonate was added to the boiling tube.
(d)(i) [1] Explain why the bung must be replaced immediately after the sodium carbonate is added to the boiling tube.
(d)(ii) [2] Explain how the apparatus could be altered so that the bung does not have to be removed. You may draw a diagram to explain your answer.
(e) [1] State one advantage of using a burette rather than a measuring cylinder to measure the volume of the dilute hydrochloric acid.
(f) [2] In Experiments 1 to 5, the sodium carbonate was in excess.

Sketch on the grid the graph you would expect if all of the experiments were repeated using dilute hydrochloric acid of half the concentration.

Label your line F.
-- mark scheme --
(a) [3] all volumes of dilute hydrochloric acid correct (19, 17, 13, 9, 7) | all volumes of gas recorded correctly (53, 48, 36, 25, 20) | (4 correct volumes of gas scores 1 of these 2 marks) second mark for gas volumes: all five correct
(b) [4] suitable scale on the y-axis (uses over half the grid, sensible divisions) | all 5 points plotted correctly (4 correct scores 1 of the 2 plotting marks) - first plotting mark | all 5 points plotted correctly - second plotting mark (all five correct to half a small square) | line drawn is a straight line of best fit
(c)(i) [2] reading from the line at 11 cm3 of acid is about 31 cm3 (interpolating between (9, 25) and (13, 36) gives 30.5; best-fit line gives about 30.8); accept 29.5 to 32 cm3, ecf from the student's own line | working shown on graph, e.g. vertical line from 11 cm3 on the x-axis up to the line, then horizontal across to the y-axis
(c)(ii) [1] answer to (c)(i) divided by 11, e.g. 30.8 / 11 = 2.8 cm3 (30.5 / 11 = 2.8); ecf from (c)(i); unit cm3 per cm3 not required
(d) [0] 
(d)(i) [1] gas escapes before bung is replaced / so that gas does not escape
(d)(ii) [2] either: place one reagent in a small tube inside the boiling tube / flask | tip / shake tube to start reaction OR: use a divided flask / tip flask to start reaction
(e) [1] more accurate
(f) [2] line F is a straight line with a gradient about half that of the plotted line, e.g. about 26-27 cm3 at 19 cm3 of acid, about 15 cm3 at 11 cm3 of acid (half of about 30.5-31, accept 14.5 to 16 cm3) and about 10 cm3 at 7 cm3 of acid; it lies below the plotted line | line F starts at the same point as the plotted line at 0 cm3 of acid (the origin, 0 gas with 0 acid, accept the line's intercept if it is near 0) and is a straight line with no levelling off, i.e. acid is the limiting reactant throughout
```
changed: mass of sodium carbonate 2.5 g -> 3.8 g; acid volumes 16, 14, 12, 10, 6 cm^{3} -> 19, 17, 13, 9, 7 cm^{3}; gas volumes 56, 49, 44, 37, 26 cm^{3} -> 53, 48, 36, 25, 20 cm^{3}; measuring cylinder 100 cm^{3} -> 150 cm^{3}; volume of acid in (c)(i) 7 cm^{3} -> 11 cm^{3}; gas reading diagrams replaced by readings given in words; answers 29 cm^{3} and about 4.1 -> 30.8 cm^{3} and 2.8 cm^{3}
notes: pictures: 1 redrawn, 2 described in words; check: skills or steps differ from the original (Gas volumes are given as numbers instead of being read from diagrams, so the reading skill in (a) is lost. Axis labelling is now done by...); check: the mark scheme was corrected after review ((c)(i) 'about 30.8 cm3' does not match the data. Interpolating between (9,25) and (13,36) gives 25 + 0.5×2.75 = 30.4...); check: the mark scheme was corrected after review ((c)(i) says the line between (9, 25) and (13, 36) gives 30.5 at 11 cm3. The correct value is 25 + 11/2 = 30.5, which is...)

### numbers p6-12 (applicable: False, control right: None, 0 calls, $0.000)
**Original**
```
The mineral epsomite contains hydrated magnesium sulfate. When epsomite is heated strongly, it loses water and eventually becomes anhydrous magnesium sulfate.
(a) [6] Plan an investigation to find the percentage by mass of water in a sample of epsomite. Your plan should include how you would calculate the percentage by mass of water in epsomite. You have access to common laboratory apparatus.
-- mark scheme --
(a) [6] any 6 from: | weighed sample / stated mass (e.g. 5 g) / known mass of epsomite | in a crucible | heated (strongly using a Bunsen burner / spirit burner) | reweigh | heat again, reweigh, continue until mass stops changing | calculate mass of water lost by original mass – final mass | calculate percentage water by 100 × mass water / original mass
```
Not applicable: the original has no numbers to change

### numbers p6-14 (applicable: True, control right: True, 21 calls, $1.815)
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
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: In (c) the expected reading of 'about 11-12 cm3 (accept 10 to 12)' is unreliable. The data fall by roughly 0.9 cm3 per cm3 of water near 36 cm3, but the curve...** (solver: concern, blind score 15/17)
**Rewritten**
```
A student investigated the rate at which hydrogen gas was made when magnesium reacted with dilute sulfuric acid.

Five experiments were carried out using a conical flask closed with a bung. A rubber delivery tube led from the bung into a trough of water. A 150 cm^{3} measuring cylinder, held upside down by a clamp and filled with water, collected the gas over water.

Experiment 1
- Using a measuring cylinder, 15 cm^{3} of dilute sulfuric acid was poured into a conical flask.
- Using a different measuring cylinder, 36 cm^{3} of distilled water was poured into the conical flask.
- The apparatus was set up as described.
- The bung was removed from the conical flask.
- A coiled length of magnesium ribbon was added to the conical flask, the bung was replaced immediately and a timer started.
- The volume of gas collected in the inverted measuring cylinder after 45 seconds was measured.

Experiment 2: Experiment 1 was repeated using 24 cm^{3} of distilled water instead of 36 cm^{3}.
Experiment 3: Experiment 1 was repeated using 12 cm^{3} of distilled water instead of 36 cm^{3}.
Experiment 4: Experiment 1 was repeated using 6 cm^{3} of distilled water instead of 36 cm^{3}.
Experiment 5: Experiment 1 was repeated without adding any distilled water to the dilute sulfuric acid.

The volumes of gas read from the scales of the inverted measuring cylinders after 45 seconds were: Experiment 1, 13 cm^{3}; Experiment 2, 24 cm^{3}; Experiment 3, 43 cm^{3}; Experiment 4, 58 cm^{3}; Experiment 5, 84 cm^{3}.
experiment | volume of dilute sulfuric acid / cm^{3} | volume of distilled water / cm^{3} | volume of gas collected in 45 seconds / cm^{3}
1 |  |  | 
2 |  |  | 
3 |  |  | 
4 |  |  | 
5 |  |  | 
[figure] blank graph grid for the student to plot on
[figure] Conical flask with bung and delivery tube. A glass divider inside separates dilute sulfuric acid on one side from coiled magnesium on the other. Labels: glass d
(a) [4] Use the information in the description of the experiments to complete Table 1.
(b) [3] Plot the results from Experiments 1 to 5 on the grid in Fig. 1. Draw a smooth curve of best fit.
(c) [2] Extrapolate (extend) the line on your graph and deduce the volume of gas that would be collected in 45 seconds if 38 cm^{3} of distilled water was added to the dilute sulfuric acid.
(d) [0] The rate of reaction can be calculated using the equation shown.
rate of reaction = volume of gas collected / time taken to collect the gas
(d)(i) [2] Use this equation to calculate the rate of reaction in Experiment 3. Give the units for the rate you have calculated.
(d)(ii) [1] State which Experiment, 1, 2, 3, 4 or 5, had the highest rate of reaction.
(e) [0] The volume of the dilute sulfuric acid was measured using a measuring cylinder. A 15 cm^{3} pipette could have been used instead of a measuring cylinder.
(e)(i) [1] State one advantage of using a 15 cm^{3} pipette instead of a measuring cylinder.
(e)(ii) [1] State one disadvantage of using a 15 cm^{3} pipette instead of a measuring cylinder.
(f) [1] Name another item of apparatus, which can be used instead of an inverted measuring cylinder, to collect and measure the volume of gas made in the reaction.
(g) [2] Fig. 2 shows a modified conical flask that could be used in this investigation. A glass divider separates the dilute sulfuric acid from the magnesium.
Explain the advantage of using this type of conical flask instead of the type used in the investigation.
-- mark scheme --
(a) [4] all experiments have volume of sulfuric acid of 15 cm^{3} | all volumes of water correct (36, 24, 12, 6, 0) | all volumes given to the same precision / whole numbers | all volumes of gas collected correct (13, 24, 43, 58, 84); four volumes correct scores 1 mark only
(b) [3] all 5 points plotted correctly (accept within half a small square) | 4 points correct scores 1 if not all 5 (so 2 marks for all 5) | suitable smooth best-fit curve (not point to point, no thick or doubled lines)
(c) [2] extrapolation: curve extended smoothly beyond the 36 cm^{3} water point (Experiment 1, 13 cm^{3}) to 38 cm^{3} of distilled water, with the curve still decreasing | correct reading from the student's extrapolated curve at 38 cm^{3}: about 11-12 cm^{3} (accept 10 to 12 cm^{3}; ecf from student's curve)
(d) [0] 
(d)(i) [2] correct calculation: 43 / 45 = 0.956 (accept 0.96; accept 0.9556; ignore further correct rounding e.g. 0.9556; do not accept 0.95 or 0.955 as truncated) | units: cm^{3} / s (accept cm^{3} s^{-1}; accept cm^{3}/second)
(d)(ii) [1] 5 (Experiment 5, the most gas in the same time)
(e) [0] 
(e)(i) [1] more accurate / more precise volume measured
(e)(ii) [1] slower / takes more time (accept: can only measure one fixed volume)
(f) [1] (gas) syringe
(g) [2] the reaction can be started by tipping the flask / without removing the bung | so no gas escapes (while the bung is removed / replaced) / all the gas is collected
```
changed: acid volume 25 cm^{3} -> 15 cm^{3}; water volumes 30, 20, 10, 5, 0 -> 36, 24, 12, 6, 0 cm^{3}; time 30 s -> 45 s; gas volumes 10, 19, 38, 61, 95 -> 13, 24, 43, 58, 84 cm^{3}; cylinder 100 cm^{3} -> 150 cm^{3}; extrapolation 35 -> 38 cm^{3} of water; pipette 25 -> 15 cm^{3}; graph axes now x to 45 and y to 120; rate Exp 3 1.27 -> 0.96 cm^{3}/s
notes: pictures: 1 redrawn, 1 kept unchanged, 2 described in words; check: the solver raised a concern: The graph grid for Fig. 1 is not supplied, so plotting can only be given as coordinates, and the answer to (c) is an estimate read from the curve.; check: skills or steps differ from the original (Gas volumes are given in the text instead of being read from measuring cylinder diagrams, so the scale-reading skill in (a) is lost. The...); check: the mark scheme was corrected after review ((d)(i) 43 / 45 = 0.956 (0.9556), so the accepted 0.96 is fine, but 'accept 0.955' is not a proper rounding of 0.9556...); check: the mark scheme was corrected after review ((d)(i) 43 / 45 = 0.9555..., which rounds to 0.956 (or 0.96 to 2 s.f.). The note 'do not accept 0.955' is odd, since...)
**Variant 2: OK** (solver: uncertain, blind score 17/17)
**Rewritten**
```
A student investigated the rate at which hydrogen gas was made when magnesium reacted with dilute sulfuric acid.

Five experiments were carried out using a conical flask closed with a bung. A rubber delivery tube led from the bung into a trough of water. A 250 cm^{3} measuring cylinder, held upside down by a clamp and filled with water, collected the gas over water.

Experiment 1
- Using a measuring cylinder, 18 cm^{3} of dilute sulfuric acid was poured into a conical flask.
- Using a different measuring cylinder, 32 cm^{3} of distilled water was poured into the conical flask.
- The apparatus was set up as described.
- The bung was removed from the conical flask.
- A coiled length of magnesium ribbon was added to the conical flask, the bung was replaced immediately and a timer started.
- The volume of gas collected in the inverted measuring cylinder after 15 seconds was measured.

Experiment 2: Experiment 1 was repeated using 22 cm^{3} of distilled water instead of 32 cm^{3}.
Experiment 3: Experiment 1 was repeated using 14 cm^{3} of distilled water instead of 32 cm^{3}.
Experiment 4: Experiment 1 was repeated using 8 cm^{3} of distilled water instead of 32 cm^{3}.
Experiment 5: Experiment 1 was repeated without adding any distilled water to the dilute sulfuric acid.

The volumes of gas read from the scales of the inverted measuring cylinders after 15 seconds were: Experiment 1, 9 cm^{3}; Experiment 2, 16 cm^{3}; Experiment 3, 28 cm^{3}; Experiment 4, 38 cm^{3}; Experiment 5, 54 cm^{3}.
experiment | volume of dilute sulfuric acid / cm^{3} | volume of distilled water / cm^{3} | volume of gas collected in 15 seconds / cm^{3}
1 |  |  | 
2 |  |  | 
3 |  |  | 
4 |  |  | 
5 |  |  | 
[figure] blank graph grid for the student to plot on
[figure] Conical flask with bung and delivery tube. A glass divider inside separates dilute sulfuric acid on one side from coiled magnesium on the other. Labels: glass d
(a) [4] Use the information in the description of the experiments to complete Table 1.
(b) [3] Plot the results from Experiments 1 to 5 on the grid in Fig. 1. Draw a smooth curve of best fit.
(c) [2] Extrapolate (extend) the line on your graph and deduce the volume of gas that would be collected in 15 seconds if 42 cm^{3} of distilled water was added to the dilute sulfuric acid.
(d) [0] The rate of reaction can be calculated using the equation shown.
rate of reaction = volume of gas collected / time taken to collect the gas
(d)(i) [2] Use this equation to calculate the rate of reaction in Experiment 3. Give the units for the rate you have calculated.
(d)(ii) [1] State which Experiment, 1, 2, 3, 4 or 5, had the highest rate of reaction.
(e) [0] The volume of the dilute sulfuric acid was measured using a measuring cylinder. An 18 cm^{3} pipette could have been used instead of a measuring cylinder.
(e)(i) [1] State one advantage of using an 18 cm^{3} pipette instead of a measuring cylinder.
(e)(ii) [1] State one disadvantage of using an 18 cm^{3} pipette instead of a measuring cylinder.
(f) [1] Name another item of apparatus, which can be used instead of an inverted measuring cylinder, to collect and measure the volume of gas made in the reaction.
(g) [2] Fig. 2 shows a modified conical flask that could be used in this investigation. A glass divider separates the dilute sulfuric acid from the magnesium.
Explain the advantage of using this type of conical flask instead of the type used in the investigation.
-- mark scheme --
(a) [4] all experiments have volume of sulfuric acid of 18 cm^{3} | all volumes of water correct (32, 22, 14, 8, 0) | all volumes given to the same precision / whole numbers | all volumes of gas collected correct (9, 16, 28, 38, 54); four volumes correct scores 1 mark only
(b) [3] all 5 points plotted correctly (accept within half a small square) | 4 points correct scores 1 if not all 5 (so 2 marks for all 5) | suitable smooth best-fit curve (not point to point, no thick or doubled lines)
(c) [2] appropriate extrapolation of the curve to 42 cm^{3} of water | correct reading from extrapolation (about 3 cm^{3}; accept 2 to 4 cm^{3}, ecf from student's curve)
(d) [0] 
(d)(i) [2] correct calculation: 28 / 15 = 1.87 (accept 1.9 or 1.867) | units: cm^{3} / s (accept cm^{3}s^{-1})
(d)(ii) [1] 5 (Experiment 5, the most gas in the same time)
(e) [0] 
(e)(i) [1] more accurate / more precise volume measured
(e)(ii) [1] slower / takes more time (accept: can only measure one fixed volume)
(f) [1] (gas) syringe
(g) [2] the reaction can be started by tipping the flask / without removing the bung | so no gas escapes (while the bung is removed / replaced) / all the gas is collected
```
changed: acid volume 25 cm^{3} -> 18 cm^{3}; water volumes 30, 20, 10, 5, 0 -> 32, 22, 14, 8, 0 cm^{3}; time 30 s -> 15 s; gas volumes 10, 19, 38, 61, 95 -> 9, 16, 28, 38, 54 cm^{3}; cylinder 100 cm^{3} -> 250 cm^{3}; extrapolation 35 -> 42 cm^{3} of water; pipette 25 -> 18 cm^{3}; graph axes now x to 45 and y to 60; rate Exp 3 1.27 -> 1.87 cm^{3}/s
notes: pictures: 1 redrawn, 1 kept unchanged, 2 described in words; check: skills or steps differ from the original (Gas volumes are given in the text rather than read from cylinder diagrams, so the scale-reading skill in (a) is lost. The extrapolation...)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-q1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-q1.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-q2.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-q2.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-q3.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-q3.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-ms1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-2-ms1.png)
**Variant 3: FAILED: the mark scheme is still wrong after 2 repairs: (c) The justification is wrong: the curve's gradient between 24 and 32 cm3 of water is (33-24)/8 = about -1.1 per cm3, so the extrapolated value at 38 cm3...** (solver: agree, blind score 17/17)
**Rewritten**
```
A student investigated the rate at which hydrogen gas was made when magnesium reacted with dilute sulfuric acid.

Five experiments were carried out. In each experiment a conical flask was fitted with a bung and a rubber delivery tube. The delivery tube led into a trough of water. An inverted 150 cm^{3} measuring cylinder, held by a clamp and full of water, collected the gas over water.

Experiment 1
- Using a measuring cylinder, 15 cm^{3} of dilute sulfuric acid was poured into a conical flask.
- No distilled water was added to the dilute sulfuric acid.
- The apparatus was set up as described.
- The bung was removed from the conical flask.
- A coiled length of magnesium ribbon was added to the conical flask, the bung was replaced immediately and a timer started.
- The volume of gas collected in the inverted measuring cylinder after 24 seconds was measured.

Experiment 2
- Experiment 1 was repeated, but 8 cm^{3} of distilled water was added to the dilute sulfuric acid, using a different measuring cylinder.

Experiment 3
- Experiment 1 was repeated, but 12 cm^{3} of distilled water was added to the dilute sulfuric acid.

Experiment 4
- Experiment 1 was repeated, but 24 cm^{3} of distilled water was added to the dilute sulfuric acid.

Experiment 5
- Experiment 1 was repeated, but 32 cm^{3} of distilled water was added to the dilute sulfuric acid.

The readings on the inverted measuring cylinders showed that the volumes of gas collected after 24 seconds were 86 cm^{3} in Experiment 1, 62 cm^{3} in Experiment 2, 53 cm^{3} in Experiment 3, 33 cm^{3} in Experiment 4 and 24 cm^{3} in Experiment 5.
experiment | volume of dilute sulfuric acid / cm^{3} | volume of distilled water / cm^{3} | volume of gas collected in 24 seconds / cm^{3}
1 |  |  | 
2 |  |  | 
3 |  |  | 
4 |  |  | 
5 |  |  | 
[figure] blank graph grid for the student to plot on
[figure] Conical flask with bung and delivery tube. A glass divider inside separates dilute sulfuric acid on one side from coiled magnesium on the other. Labels: glass d
(a) [4] Use the information in the description of the experiments and the readings on the inverted measuring cylinders to complete Table 1.
(b) [3] Plot the results from Experiments 1 to 5 on the grid in Fig. 1. Draw a smooth curve of best fit.
(c) [2] Extrapolate (extend) the line on your graph and deduce the volume of gas that would be collected in 24 seconds if 38 cm^{3} of distilled water was added to the dilute sulfuric acid.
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
(a) [4] B1: volume of dilute sulfuric acid is 15 (cm^{3}) for all five experiments | B1: volumes of distilled water correct: 0, 8, 12, 24, 32 (cm^{3}) (accept 0 written as 0 or – only if consistent) | B1: volumes of gas collected correct for any four of the five: 86, 62, 53, 33, 24 (cm^{3}) | B1: volumes of gas collected correct for all five: 86, 62, 53, 33, 24 (cm^{3})
(b) [3] B1: axes/scale suitable and all five points plotted correctly (accept to half a small square) - four points correct scores 1 of the plotting marks | B1: all five points plotted correctly (accept to half a small square) | B1: smooth best-fit curve drawn, decreasing, not point to point, no thick or double lines
(c) [2] Curve extended smoothly beyond 32 cm^{3} of water to 38 cm^{3}, continuing the downward trend and flattening slightly (not a sharp change of direction) | Gas volume read correctly from the student's extended curve at 38 cm^{3} water, about 19 cm^{3} (accept 17 to 21 cm^{3}; the curve falls less steeply than -1.1 cm^{3} per cm^{3} of water, so the value must be below 24 cm^{3} but above about 17 cm^{3}; ecf from the student's curve)
(d) [0] 
(d)(i) [2] C1: 53 / 24 = 2.2 (accept 2.21 or 2.208) | B1: units cm^{3}/s (accept cm^{3} s^{-1})
(d)(ii) [1] B1: Experiment 1 (86 cm^{3} in the same time)
(e) [0] 
(e)(i) [1] B1: more accurate / more precise (accept smaller error in the volume)
(e)(ii) [1] B1: slower / takes more time (accept can only measure one fixed volume)
(f) [1] B1: (gas) syringe
(g) [2] B1: the reaction can be started by tipping the flask / do not have to remove the bung | B1: so no gas escapes (while the bung is being removed / replaced)
```
changed: volume of dilute sulfuric acid 25 cm^{3} -> 15 cm^{3}; time 30 s -> 24 s; volumes of distilled water 30, 20, 10, 5, 0 cm^{3} -> 0, 8, 12, 24, 32 cm^{3} (experiment order changed); gas volumes 10, 19, 38, 61, 95 cm^{3} -> 86, 62, 53, 33, 24 cm^{3}; extrapolation volume 35 cm^{3} -> 38 cm^{3}; inverted measuring cylinder size 100 cm^{3} -> 150 cm^{3} (now stated in the text); pipette 25 cm^{3} -> 15 cm^{3}; rate in Experiment 3 1.27 -> 2.2 cm^{3}/s; highest rate Experiment 5 -> Experiment 1; cylinder diagrams described in words as readings
notes: check: corrected after the checks found: the question has 12 distinct numbers but the original (with its picture) had 14: state every value the picture showed, with its new value; pictures: 1 redrawn, 1 kept unchanged, 2 described in words; check: skills or steps differ from the original (The gas volumes are given in the text, so reading the inverted cylinder diagrams is no longer tested. The question also loses the 'any 2...); check: the mark scheme was corrected after review ((d)(i) 53 / 24 = 2.208, so 2.2 is right, but the answer line also needs to accept 2.21, which it does. (c) 'about 18...); check: the mark scheme was corrected after review ((d)(i) 53 / 24 = 2.208, so 2.2 is correct; no fault. (c) the expected extrapolated value of 'about 15 cm3' is...)
**Variant 4: OK** (solver: concern, blind score 17/17)
**Rewritten**
```
A student investigated the rate at which hydrogen gas was made when magnesium reacted with dilute sulfuric acid.

Five experiments were carried out. In each experiment a conical flask was fitted with a bung and a rubber delivery tube. The delivery tube led into a trough of water. An inverted measuring cylinder, held by a clamp and full of water, collected the gas over water.

Experiment 1
- Using a measuring cylinder, 28 cm^{3} of dilute sulfuric acid was poured into a conical flask.
- Using a different measuring cylinder, 9 cm^{3} of distilled water was poured into the conical flask.
- The apparatus was set up as described.
- The bung was removed from the conical flask.
- A coiled length of magnesium ribbon was added to the conical flask, the bung was replaced immediately and a timer started.
- The volume of gas collected in the inverted measuring cylinder after 18 seconds was measured.

Experiment 2
- Experiment 1 was repeated without adding any distilled water to the dilute sulfuric acid.

Experiment 3
- Experiment 1 was repeated using 16 cm^{3} of distilled water instead of 9 cm^{3}.

Experiment 4
- Experiment 1 was repeated using 6 cm^{3} of distilled water instead of 9 cm^{3}.

Experiment 5
- Experiment 1 was repeated using 28 cm^{3} of distilled water instead of 9 cm^{3}.

The readings on the inverted measuring cylinders showed that the volumes of gas collected after 18 seconds were 59 cm^{3} in Experiment 1, 92 cm^{3} in Experiment 2, 41 cm^{3} in Experiment 3, 68 cm^{3} in Experiment 4 and 23 cm^{3} in Experiment 5.
experiment | volume of dilute sulfuric acid / cm^{3} | volume of distilled water / cm^{3} | volume of gas collected in 18 seconds / cm^{3}
1 |  |  | 
2 |  |  | 
3 |  |  | 
4 |  |  | 
5 |  |  | 
[figure] blank graph grid for the student to plot on
[figure] Conical flask with bung and delivery tube. A glass divider inside separates dilute sulfuric acid on one side from coiled magnesium on the other. Labels: glass d
(a) [4] Use the information in the description of the experiments and the readings on the inverted measuring cylinders to complete Table 1.
(b) [3] Plot the results from Experiments 1 to 5 on the grid in Fig. 1. Draw a smooth curve of best fit.
(c) [2] Extrapolate (extend) the line on your graph and deduce the volume of gas that would be collected in 18 seconds if 34 cm^{3} of distilled water was added to the dilute sulfuric acid.
(d) [0] The rate of reaction can be calculated using the equation shown.
rate of reaction = volume of gas collected / time taken to collect the gas
(d)(i) [2] Use this equation to calculate the rate of reaction in Experiment 3. Give the units for the rate you have calculated.
(d)(ii) [1] State which Experiment, 1, 2, 3, 4 or 5, had the highest rate of reaction.
(e) [0] The volume of the dilute sulfuric acid was measured using a measuring cylinder. A pipette that measures the same volume of acid could have been used instead of a measuring cylinder.
(e)(i) [1] State one advantage of using a pipette instead of a measuring cylinder.
(e)(ii) [1] State one disadvantage of using a pipette instead of a measuring cylinder.
(f) [1] Name another item of apparatus, which can be used instead of an inverted measuring cylinder, to collect and measure the volume of gas made in the reaction.
(g) [2] Fig. 2 shows a modified conical flask that could be used in this investigation. Explain the advantage of using this type of conical flask instead of the type used in the investigation.
-- mark scheme --
(a) [4] B1: all experiments have volume of dilute sulfuric acid of 28 cm^{3} | B1: all volumes of water correct (9, 0, 16, 6, 28) and all given to the same precision | B1: volumes of gas collected correct (59, 92, 41, 68, 23) - all five correct scores 2 marks | B1: four volumes of gas correct scores 1 mark (second mark of this pair)
(b) [3] B1: all 5 points plotted correctly (accept to half a small square) | B1: (second plotting mark) all 5 correct scores 2, 4 correct scores 1 | B1: suitable smooth best-fit curve (decreasing, not point to point, no thick or double lines)
(c) [2] extrapolation: curve extended smoothly (continuing to fall, becoming flatter) to 34 cm^{3} of distilled water | correct reading from the student's extrapolated curve at 34 cm^{3} water: about 15 cm^{3} (accept 13 to 17 cm^{3}; must be below 23 cm^{3}, the value at 28 cm^{3} water; ecf from the student's curve)
(d) [0] 
(d)(i) [2] C1: correct calculation using 41 / 18 = 2.3 (accept 2.28) | B1: units cm^{3}/s (accept cm^{3} s^{-1})
(d)(ii) [1] B1: Experiment 2 (92 cm^{3} in the same time)
(e) [0] 
(e)(i) [1] B1: more accurate / more precise (accept smaller error in the volume)
(e)(ii) [1] B1: slower / takes more time (accept can only measure one fixed volume)
(f) [1] B1: (gas) syringe
(g) [2] B1: the reaction can be started by tipping the flask / do not have to remove the bung | B1: so no gas escapes (while the bung is being removed / replaced)
```
changed: volume of dilute sulfuric acid 25 cm^{3} -> 28 cm^{3}; time 30 s -> 18 s; volumes of distilled water 30, 20, 10, 5, 0 cm^{3} -> 9, 0, 16, 6, 28 cm^{3} (experiment order changed); gas volumes 10, 19, 38, 61, 95 cm^{3} -> 59, 92, 41, 68, 23 cm^{3}; extrapolation volume 35 cm^{3} -> 34 cm^{3}; rate in Experiment 3 1.27 -> 2.3 cm^{3}/s; highest rate Experiment 5 -> Experiment 2; pipette 25 cm^{3} -> pipette of the new volume (text made generic); cylinder diagrams described in words as readings
notes: pictures: 1 redrawn, 1 kept unchanged, 2 described in words; check: the solver raised a concern: Table 1 and Fig. 1 are blank, but the information needed to complete them is given in the text. Acid volume is not stated explicitly, though it is 28 cm3 in each experiment.; check: skills or steps differ from the original (The gas volumes are stated in the text, so reading the cylinder diagrams is not tested. The experiments are in a non-monotonic order, so...); check: the mark scheme was corrected after review ((d)(i) 41 / 18 = 2.277..., which is 2.3 to 2 s.f., and 2.28 is a valid alternative, so this is correct. (c) The...)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-q1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-q1.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-q2.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-q2.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-q3.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-q3.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-ms1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-14-numbers-4-ms1.png)

### numbers p6-30 (applicable: True, control right: True, 19 calls, $1.850)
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
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: Part (d): 6.5 °C is wrong. Experiment 6 gives 13.0 °C, so halving gives 6.5 °C, which is correct, but the accepted range and part (c) are fine; however part...** (solver: agree, blind score 18/18)
**Rewritten**
```
A student investigated the temperature change when anhydrous lithium chloride dissolves in water.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 40 cm^{3} of distilled water was poured into a 250 cm^{3} beaker.
- The initial temperature of the water was measured using a thermometer.
- 0.8 g of anhydrous lithium chloride was added to the water in the beaker. At the same time a timer was started.
- The water and lithium chloride mixture was continually stirred using a thermometer.
- The temperature of the mixture was measured after 30 seconds.
- The beaker was rinsed with distilled water.

Experiment 2: Experiment 1 was repeated using 1.2 g of anhydrous lithium chloride instead of the 0.8 g of anhydrous lithium chloride.
Experiment 3: Experiment 1 was repeated using 1.8 g of anhydrous lithium chloride instead of the 0.8 g of anhydrous lithium chloride.
Experiment 4: Experiment 1 was repeated using 2.2 g of anhydrous lithium chloride instead of the 0.8 g of anhydrous lithium chloride.
Experiment 5: Experiment 1 was repeated using 2.8 g of anhydrous lithium chloride instead of the 0.8 g of anhydrous lithium chloride.
Experiment 6: Experiment 1 was repeated using 3.6 g of anhydrous lithium chloride instead of the 0.8 g of anhydrous lithium chloride.

The thermometer readings were as follows.
Initial temperature of the water: the thermometer reads 16.0 °C in every experiment.
Temperature after 30 seconds: Experiment 1 reads 19.0 °C; Experiment 2 reads 20.5 °C; Experiment 3 reads 23.0 °C; Experiment 4 reads 24.5 °C; Experiment 5 reads 26.5 °C; Experiment 6 reads 29.0 °C.
experiment | mass of anhydrous lithium chloride / g | initial temperature / °C | after 30 seconds temperature / °C | temperature change / °C
1 | 0.8 |  |  | 
2 | 1.2 |  |  | 
3 | 1.8 |  |  | 
4 | 2.2 |  |  | 
5 | 2.8 |  |  | 
6 | 3.6 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [5] Use the thermometer readings given to complete Table 1 and calculate the temperature changes.
(b) [5] Complete a suitable scale on the y-axis and plot the results from Experiments 1 to 6 on the grid.

Draw a straight line of best fit through your points. The straight line must pass through (0,0).
(c) [2] From your graph, deduce the temperature change when 2.6 g of anhydrous lithium chloride is dissolved in 40 cm^{3} of distilled water.

Show clearly on the grid how you worked out your answer.
(d) [2] Estimate the temperature change if Experiment 6 is repeated using 80 cm^{3} of water instead of 40 cm^{3} of water. Give a reason for your answer.
(e) [4] Suggest two changes that could be made to the apparatus to improve the accuracy of the results. For each change explain why it improves the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [5] all initial temperatures correct (16.0 in each experiment) | all final temperatures correct (19.0, 20.5, 23.0, 24.5, 26.5, 29.0) [first mark: at least four correct] | all final temperatures correct (second mark: all six correct) | all temperature changes calculated correctly (3.0, 4.5, 7.0, 8.5, 10.5, 13.0) | all temperature readings and calculated temperature changes shown to 1 dp
(b) [5] y-axis scale is linear and points extend over halfway up the scale | all points plotted correctly (first mark: at least five points correct) | all six points plotted correctly (second mark) | best fit straight line drawn | line extended to (0,0)
(c) [2] correct working shown on graph: vertical line from 2.6 g on the x-axis up to the line of best fit, then horizontal line across to the y-axis | correct reading from their working: 9.7 °C (accept 9.3 to 10.1 °C, or a value consistent with their own line of best fit; gradient about 3.7 °C/g)
(d) [2] 6.5 °C (accept 6.0 to 7.0) | halved / double the volume of water (to be heated)
(e) [4] change: use a polystyrene cup / insulation / lid | explanation: reduce / less heat lost | change: use a burette (for the water) | explanation: (more) accurate (than a measuring cylinder)
```
changed: volume of water 30 cm^{3} -> 40 cm^{3}; beaker 100 cm^{3} -> 250 cm^{3}; masses 1.0, 1.5, 2.0, 2.5, 3.0, 4.0 g -> 0.8, 1.2, 1.8, 2.2, 2.8, 3.6 g; initial temperature 21 °C -> 16.0 °C; final temperatures -> 19.0, 20.5, 23.0, 24.5, 26.5, 29.0 °C; temperature changes -> 3.0, 4.5, 7.0, 8.5, 10.5, 13.0 °C; part (c) mass 3.2 g -> 2.6 g, answer 9.6 °C; part (d) water 60 cm^{3} -> 80 cm^{3}, answer 6.5 °C; thermometer diagrams replaced by readings in words
notes: pictures: 1 redrawn, 1 described in words; check: skills or steps differ from the original (Thermometer diagrams are replaced by given numerical readings, so the skill of reading a thermometer scale (including the changing scales)...); check: the mark scheme was corrected after review ((c) 9.6 °C is inconsistent with the data. The data give a gradient of about 3.6 °C/g (13.0/3.6), so 2.6 g gives about...); check: the mark scheme was corrected after review (Part (c): the answer 9.4 °C does not match the data. The data fit a line of gradient about 3.7 °C/g, so 2.6 g should...)
**Variant 2: OK** (solver: agree, blind score 18/18)
**Rewritten**
```
A student investigated the temperature change when anhydrous lithium chloride dissolves in water.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 35 cm^{3} of distilled water was poured into a 250 cm^{3} beaker.
- The initial temperature of the water was measured using a thermometer.
- 0.7 g of anhydrous lithium chloride was added to the water in the beaker. At the same time a timer was started.
- The water and lithium chloride mixture was continually stirred using a thermometer.
- The temperature of the mixture was measured after 30 seconds.
- The beaker was rinsed with distilled water.

Experiment 2: Experiment 1 was repeated using 1.3 g of anhydrous lithium chloride instead of the 0.7 g of anhydrous lithium chloride.
Experiment 3: Experiment 1 was repeated using 1.7 g of anhydrous lithium chloride instead of the 0.7 g of anhydrous lithium chloride.
Experiment 4: Experiment 1 was repeated using 2.3 g of anhydrous lithium chloride instead of the 0.7 g of anhydrous lithium chloride.
Experiment 5: Experiment 1 was repeated using 3.1 g of anhydrous lithium chloride instead of the 0.7 g of anhydrous lithium chloride.
Experiment 6: Experiment 1 was repeated using 3.7 g of anhydrous lithium chloride instead of the 0.7 g of anhydrous lithium chloride.

The thermometer readings were as follows.
Initial temperature of the water: the thermometer reads 17.5 °C in every experiment.
Temperature after 30 seconds: Experiment 1 reads 20.5 °C; Experiment 2 reads 23.0 °C; Experiment 3 reads 25.0 °C; Experiment 4 reads 27.5 °C; Experiment 5 reads 31.0 °C; Experiment 6 reads 33.5 °C.
experiment | mass of anhydrous lithium chloride / g | initial temperature / °C | after 30 seconds temperature / °C | temperature change / °C
1 | 0.7 |  |  | 
2 | 1.3 |  |  | 
3 | 1.7 |  |  | 
4 | 2.3 |  |  | 
5 | 3.1 |  |  | 
6 | 3.7 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [5] Use the thermometer readings given to complete Table 1 and calculate the temperature changes.
(b) [5] Complete a suitable scale on the y-axis and plot the results from Experiments 1 to 6 on the grid.

Draw a straight line of best fit through your points. The straight line must pass through (0,0).
(c) [2] From your graph, deduce the temperature change when 2.8 g of anhydrous lithium chloride is dissolved in 35 cm^{3} of distilled water.

Show clearly on the grid how you worked out your answer.
(d) [2] Estimate the temperature change if Experiment 6 is repeated using 70 cm^{3} of water instead of 35 cm^{3} of water. Give a reason for your answer.
(e) [4] Suggest two changes that could be made to the apparatus to improve the accuracy of the results. For each change explain why it improves the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [5] all initial temperatures correct (17.5 in each experiment) | all final temperatures correct (20.5, 23.0, 25.0, 27.5, 31.0, 33.5) [first mark: at least four correct] | all final temperatures correct (second mark: all six correct) | all temperature changes calculated correctly (3.0, 5.5, 7.5, 10.0, 13.5, 16.0) | all temperature readings and calculated temperature changes shown to 1 dp
(b) [5] y-axis scale is linear and points extend over halfway up the scale | all points plotted correctly (first mark: at least five points correct) | all six points plotted correctly (second mark) | best fit straight line drawn | line extended to (0,0)
(c) [2] correct working shown on graph (vertical line from 2.8 g to the line, then across to the y-axis) | correct reading from their working shown on graph (12.1 °C, accept 11.7 to 12.5 or value consistent with their line)
(d) [2] 8.0 °C (accept 7.5 to 8.5) | halved / double the volume of water (to be heated)
(e) [4] change: use a polystyrene cup / insulation / lid | explanation: reduce / less heat lost | change: use a burette (for the water) | explanation: (more) accurate (than a measuring cylinder)
```
changed: volume of water 30 cm^{3} -> 35 cm^{3}; beaker 100 cm^{3} -> 250 cm^{3}; masses 1.0, 1.5, 2.0, 2.5, 3.0, 4.0 g -> 0.7, 1.3, 1.7, 2.3, 3.1, 3.7 g; initial temperature 21 °C -> 17.5 °C; final temperatures -> 20.5, 23.0, 25.0, 27.5, 31.0, 33.5 °C; temperature changes -> 3.0, 5.5, 7.5, 10.0, 13.5, 16.0 °C; part (c) mass 3.2 g -> 2.8 g, answer 12.1 °C; part (d) water 60 cm^{3} -> 70 cm^{3}, answer 8.0 °C; thermometer diagrams replaced by readings in words
notes: pictures: 1 redrawn, 1 described in words; check: skills or steps differ from the original (Thermometer diagrams are replaced by given numerical readings, so the thermometer-reading skill in (a) is lost. The answer line for (c) is...)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-q1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-q1.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-q2.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-q2.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-q3.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-q3.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-ms1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-2-ms1.png)
**Variant 3: FAILED: the mark scheme is still wrong after 2 repairs: (a) Experiment 3 change should be 32.5 - 24.0 = 8.5, which is correct, but Experiment 4 is 34.5 - 24.5 = 10.0 and Experiment 5 is 36.5 - 24.5 = 12.0, which are...** (solver: agree, blind score 18/18)
**Rewritten**
```
A student investigated the temperature change when anhydrous lithium chloride dissolves in water.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 45 cm^{3} of distilled water was poured into a 150 cm^{3} beaker.
- The initial temperature of the water was measured using a thermometer.
- 1.2 g of anhydrous lithium chloride was added to the water in the beaker. At the same time a timer was started.
- The water and lithium chloride mixture was continually stirred using a thermometer.
- The temperature of the mixture was measured after 30 seconds.
- The beaker was rinsed with distilled water.

Experiment 2: Experiment 1 was repeated using 1.8 g of anhydrous lithium chloride instead of the 1.2 g.
Experiment 3: Experiment 1 was repeated using 2.3 g of anhydrous lithium chloride instead of the 1.2 g.
Experiment 4: Experiment 1 was repeated using 2.8 g of anhydrous lithium chloride instead of the 1.2 g.
Experiment 5: Experiment 1 was repeated using 3.4 g of anhydrous lithium chloride instead of the 1.2 g.
Experiment 6: Experiment 1 was repeated using 4.5 g of anhydrous lithium chloride instead of the 1.2 g.

The thermometer readings were as follows. The initial temperature was 24.0 °C in Experiments 1, 2 and 3 and 24.5 °C in Experiments 4, 5 and 6. The temperatures after 30 seconds were 28.5 °C (Experiment 1), 30.5 °C (Experiment 2), 32.5 °C (Experiment 3), 34.5 °C (Experiment 4), 36.5 °C (Experiment 5) and 40.5 °C (Experiment 6).
experiment | mass of anhydrous lithium chloride / g | initial temperature / °C | temperature after 30 seconds / °C | temperature change / °C
1 | 1.2 |  |  | 
2 | 1.8 |  |  | 
3 | 2.3 |  |  | 
4 | 2.8 |  |  | 
5 | 3.4 |  |  | 
6 | 4.5 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [5] Use the thermometer readings given above to complete Table 1 and calculate the temperature changes.
(b) [5] Complete a suitable scale on the y-axis and plot the results from Experiments 1 to 6 on the grid in Fig. 1.

Draw a straight line of best fit through your points. The straight line must pass through (0,0).
(c) [2] From your graph, deduce the temperature change when 2.6 g of anhydrous lithium chloride is dissolved in 45 cm^{3} of distilled water.

Show clearly on the grid how you worked out your answer.
(d) [2] Estimate the temperature change if Experiment 6 is repeated using 90 cm^{3} of water instead of 45 cm^{3} of water. Give a reason for your answer.
(e) [4] Suggest two changes that could be made to the apparatus to improve the accuracy of the results. For each change explain why it improves the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [5] initial temperatures correct for at least 3 experiments (24.0, 24.0, 24.0, 24.5, 24.5, 24.5) | all six initial temperatures correct | all six final temperatures correct (28.5, 30.5, 32.5, 34.5, 36.5, 40.5) | all six temperature changes calculated correctly (4.5, 6.5, 8.5, 10.0, 12.0, 16.0) (accept ecf from their initial and final temperatures) | all temperature readings and calculated temperature changes shown to 1 dp
(b) [5] y-axis scale is linear and points extend over halfway up the scale | at least 4 points plotted correctly (to half a small square) | all 6 points plotted correctly | best fit straight line (even balance of points about the line) | line extended to (0,0)
(c) [2] correct working shown on graph (vertical line from 2.6 g up to the best fit line and horizontal line across to the y-axis) | correct reading from their working shown on graph: 9.1 °C (accept 8.8 to 9.4 °C)
(d) [2] 8 °C (accept 7.5 to 8.5) / halved | double the volume of water (to be heated) / same heat shared between twice the mass of water
(e) [4] change: use a polystyrene cup / insulation / lid | explanation: reduces / less heat lost to the surroundings | change: use a burette (for the water) | explanation: (more) accurate (than a measuring cylinder)
```
changed: volume of water 30 cm^{3} -> 45 cm^{3}; beaker 100 cm^{3} -> 150 cm^{3}; masses 1.0, 1.5, 2.0, 2.5, 3.0, 4.0 g -> 1.2, 1.8, 2.3, 2.8, 3.4, 4.5 g; initial temperatures -> 24.0, 24.0, 24.0, 24.5, 24.5, 24.5 °C; final temperatures -> 28.5, 30.5, 32.5, 34.5, 36.5, 40.5 °C; temperature changes -> 4.5, 6.5, 8.5, 10.0, 12.0, 16.0 °C; part (c) mass 3.2 g -> 2.6 g, answer 9.4 °C; part (d) water 60 cm^{3} -> 90 cm^{3}, answer 8 °C; thermometer diagram replaced by readings in the text; x-axis maximum 5 g
notes: pictures: 1 redrawn, 1 described in words; check: skills or steps differ from the original (Thermometer diagrams are replaced by given numerical readings, so the skill of reading thermometer scales (including changing scales) is...); check: the mark scheme was corrected after review (Part (c): the temperature changes are 4.5, 6.5, 8.5, 10.0, 12.0, 16.0, which give a gradient of about 3.5 °C/g, so 2.6...); check: the mark scheme was corrected after review (Part (d): halving the Experiment 6 temperature change of 16.0 °C gives 8 °C, which is correct. Part (c): the graph line...)
**Variant 4: OK** (solver: agree, blind score 18/18)
**Rewritten**
```
A student investigated the temperature change when anhydrous lithium chloride dissolves in water.

The student did six experiments.

Experiment 1
- Using a measuring cylinder, 36 cm^{3} of distilled water was poured into a 250 cm^{3} beaker.
- The initial temperature of the water was measured using a thermometer.
- 1.3 g of anhydrous lithium chloride was added to the water in the beaker. At the same time a timer was started.
- The water and lithium chloride mixture was continually stirred using a thermometer.
- The temperature of the mixture was measured after 30 seconds.
- The beaker was rinsed with distilled water.

Experiment 2: Experiment 1 was repeated using 1.9 g of anhydrous lithium chloride instead of the 1.3 g.
Experiment 3: Experiment 1 was repeated using 2.4 g of anhydrous lithium chloride instead of the 1.3 g.
Experiment 4: Experiment 1 was repeated using 2.9 g of anhydrous lithium chloride instead of the 1.3 g.
Experiment 5: Experiment 1 was repeated using 3.6 g of anhydrous lithium chloride instead of the 1.3 g.
Experiment 6: Experiment 1 was repeated using 4.6 g of anhydrous lithium chloride instead of the 1.3 g.

The thermometer readings were as follows. The initial temperature was 22.0 °C in Experiments 1, 2 and 3 and 22.5 °C in Experiments 4, 5 and 6. The temperatures after 30 seconds were 25.5 °C (Experiment 1), 27.5 °C (Experiment 2), 28.5 °C (Experiment 3), 30.5 °C (Experiment 4), 32.5 °C (Experiment 5) and 35.5 °C (Experiment 6).
experiment | mass of anhydrous lithium chloride / g | initial temperature / °C | temperature after 30 seconds / °C | temperature change / °C
1 | 1.3 |  |  | 
2 | 1.9 |  |  | 
3 | 2.4 |  |  | 
4 | 2.9 |  |  | 
5 | 3.6 |  |  | 
6 | 4.6 |  |  | 
[figure] blank graph grid for the student to plot on
(a) [5] Use the thermometer readings given above to complete Table 1 and calculate the temperature changes.
(b) [5] Complete a suitable scale on the y-axis and plot the results from Experiments 1 to 6 on the grid in Fig. 1.

Draw a straight line of best fit through your points. The straight line must pass through (0,0).
(c) [2] From your graph, deduce the temperature change when 2.7 g of anhydrous lithium chloride is dissolved in 36 cm^{3} of distilled water.

Show clearly on the grid how you worked out your answer.
(d) [2] Estimate the temperature change if Experiment 6 is repeated using 72 cm^{3} of water instead of 36 cm^{3} of water. Give a reason for your answer.
(e) [4] Suggest two changes that could be made to the apparatus to improve the accuracy of the results. For each change explain why it improves the accuracy of the results.

change 1
explanation 1
change 2
explanation 2
-- mark scheme --
(a) [5] all initial temperatures correct (22.0, 22.0, 22.0, 22.5, 22.5, 22.5) | all final temperatures correct (25.5, 27.5, 28.5, 30.5, 32.5, 35.5) [first mark: at least 3 correct] | all final temperatures correct [second mark: all six correct] | all temperature changes calculated correctly (3.5, 5.5, 6.5, 8.0, 10.0, 13.0) | all temperature readings and calculated temperature changes are shown to 1 dp
(b) [5] y-axis scale is linear and points extend over halfway up the scale | at least 4 points plotted correctly (to half a small square) | all 6 points plotted correctly | best fit straight line (even balance of points about the line) | line extended to (0,0)
(c) [2] correct working shown on graph (line from 2.7 g up to the best fit line and across to the y-axis) | correct reading from their working shown on graph: 7.6 °C (accept 7.4 to 7.8)
(d) [2] 6.5 °C (accept 6.0 to 7.0) / halved | double the volume of water (to be heated) / same heat shared between twice the mass of water
(e) [4] change: use a polystyrene cup / insulation / lid | explanation: reduces / less heat lost to the surroundings | change: use a burette (for the water) | explanation: (more) accurate (than a measuring cylinder)
```
changed: volume of water 30 cm^{3} -> 36 cm^{3}; beaker 100 cm^{3} -> 250 cm^{3}; masses 1.0, 1.5, 2.0, 2.5, 3.0, 4.0 g -> 1.3, 1.9, 2.4, 2.9, 3.6, 4.6 g; initial temperatures -> 22.0, 22.0, 22.0, 22.5, 22.5, 22.5 °C; final temperatures -> 25.5, 27.5, 28.5, 30.5, 32.5, 35.5 °C; temperature changes -> 3.5, 5.5, 6.5, 8.0, 10.0, 13.0 °C; part (c) mass 3.2 g -> 2.7 g, answer 7.6 °C; part (d) water 60 cm^{3} -> 72 cm^{3}, answer 6.5 °C; thermometer diagram replaced by readings in the text; x-axis maximum 5 g
notes: pictures: 1 redrawn, 1 described in words; check: skills or steps differ from the original (Thermometer diagrams are replaced by given numerical readings, so the skill of reading thermometer scales is removed from part (a). The...)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-q1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-q1.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-q2.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-q2.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-q3.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-q3.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-ms1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-30-numbers-4-ms1.png)

### numbers p6-32 (applicable: False, control right: None, 1 calls, $0.024)
**Original**
```
Fizzy drinks contain carbon dioxide gas dissolved in a liquid. The carbon dioxide gas can be removed from the fizzy drink by heating.
(a) [6] Plan an investigation to find the volume of carbon dioxide gas in 1 dm3 of a fizzy drink. Include in your answer how you will calculate the volume of carbon dioxide gas dissolved in 1 dm3 of a fizzy drink. You are provided with a small sample (less than 1 dm3) of the fizzy drink and common laboratory apparatus. (1 dm3 = 1000 cm3)
-- mark scheme --
(a) [6] 1 mark each for any 6 from: | known/specified volume of fizzy drink | warmed/heated | in a suitable container | gas collected in inverted measuring cylinder over water or in a (gas) syringe | until no more gas collected / all carbon dioxide given off / no more bubbles | volume of gas measured / recorded | volume of gas in 1 dm3 = volume collected × 1000 / volume used
```
Not applicable: The only number in this planning question is the fixed conversion 1 dm^{3} = 1000 cm^{3}, which cannot be changed without breaking the chemistry, and there are no measured inputs or data to vary.

### numbers p6-46 (applicable: True, control right: False, 15 calls, $1.765)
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
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (a) Experiment 5 mass: 75.3 - 56.1 = 19.2 is correct, but the (c)(ii) working says 'x 25' and should say 'x 25' = 1000/40.0, so the multiplier is 25, which is...** (solver: uncertain, blind score 19/19)
**Rewritten**
```
A student investigated how the solubility of sodium sulfate in water changes with temperature.

Eight experiments were done.

Experiment 1
- The mass of an empty evaporating basin was found.
- An excess of solid sodium sulfate was placed in a beaker.
- 150 cm^{3} of cold water was added to the beaker.
- The mixture in the beaker was stirred and heated until it had reached a temperature of 12 °C. Some of the sodium sulfate had dissolved to form a saturated solution.
- A 40.0 cm^{3} portion of the saturated solution was removed from the beaker and transferred to the evaporating basin.
- The evaporating basin was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.
- The mass of the evaporating basin and the solid sodium sulfate remaining was found.

Experiments 2 to 8
- Each experiment was a repeat of the one before it, but the mixture in the beaker was heated to a higher temperature than in the previous experiment.

The temperature reached in each experiment was read from a thermometer. The scale of each thermometer and the temperature shown by the top of its liquid column are:
Experiment 1: scale 10 °C to 20 °C, column at 12 °C.
Experiment 2: scale 15 °C to 25 °C, column at 20 °C.
Experiment 3: scale 20 °C to 30 °C, column at 27 °C.
Experiment 4: scale 25 °C to 35 °C, column at 31 °C.
Experiment 5: scale 30 °C to 40 °C, column at 35 °C.
Experiment 6: scale 40 °C to 50 °C, column at 43 °C.
Experiment 7: scale 55 °C to 65 °C, column at 58 °C.
Experiment 8: scale 70 °C to 80 °C, column at 77 °C.
These temperatures are recorded in Table 1.
experiment | temperature / °C | mass of empty evaporating basin / g | mass of evaporating basin and solid sodium sulfate remaining / g | mass of solid sodium sulfate remaining / g
1 | 12 | 55.3 | 61.4 | 
2 | 20 | 56.8 | 66.2 | 
3 | 27 | 54.7 | 69.5 | 
4 | 31 | 57.4 | 75.7 | 
5 | 35 | 56.1 | 75.3 | 
6 | 43 | 55.6 | 74.0 | 
7 | 58 | 57.9 | 75.5 | 
8 | 77 | 56.7 | 73.7 | 
[figure] blank graph grid for the student to plot on
(a) [4] Complete Table 1 by calculating the mass of solid sodium sulfate remaining in the evaporating basin in each experiment.
(b) [4] Plot the results from Experiments 1 to 8 on the grid in Fig. 1.

Draw two curves of best fit, one through the first four points and one through the second four points. Extend the two curves so that they cross.
(c)(i) [2] From your graph, deduce the mass of solid sodium sulfate that remains in the evaporating basin when the mixture in the beaker is heated to 51 °C.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The mass of solid sodium sulfate remaining in (c)(i) is the mass of sodium sulfate that will dissolve in 40.0 cm^{3} of solution at 51 °C.

Use your answer to (c)(i) to calculate the concentration, in g/dm^{3}, of saturated aqueous sodium sulfate at 51 °C.
(1 dm^{3} = 1000 cm^{3})
(d) [2] The student repeated the experiment and found 17.5 g of solid sodium sulfate remained in the evaporating basin.

Use your graph to deduce the two possible temperatures to which the mixture in the beaker may have been heated.

........ and ........
(e) [1] Name an item of apparatus that can be used to remove the 40.0 cm^{3} portion of saturated solution from the beaker.
(f)(i) [1] Suggest why it is important that an excess of sodium sulfate is added to the water in the beaker.
(f)(ii) [1] Suggest why the mixture in the beaker was stirred as it was heated.
(g) [2] The saturated solution was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.

Suggest a better way of ensuring that all of the water has been evaporated.
(h) [1] Use your graph in (b) to deduce what would be observed if a saturated solution of sodium sulfate at 78 °C is cooled to 45 °C.
-- mark scheme --
(a) [4] M1 masses for Experiments 1 and 2 correct (6.1, 9.4) | M2 masses for Experiments 3 and 4 correct (14.8, 18.3) | M3 masses for Experiments 5 and 6 correct (19.2, 18.4) | M4 masses for Experiments 7 and 8 correct (17.6, 17.0)
(b) [4] M1 6 or 7 points plotted correctly | M2 all 8 points plotted correctly | M3 two lines drawn, one for the first four points and one for the last four points | M4 lines extrapolated so that they cross
(c)(i) [2] M1 appropriate working from 51 °C on graph | M2 correct value from their line (expected is 17.8 to 18.2)
(c)(ii) [1] concentration = (answer to (c)(i)) x 25, e.g. 18.0 g x 1000/40.0 = 450 g/dm3 (ecf from (c)(i); the expected range 17.8 to 18.2 g gives 445 to 455 g/dm3); unit g/dm3
(d) [2] lower temperature read from the rising curve at 17.5 g, about 30 °C (accept 29 to 31 °C; interpolating (27, 14.8) and (31, 18.3) gives 30.1 °C) | higher temperature read from the falling curve at 17.5 g, about 61 °C (accept 59 to 63 °C; interpolating (58, 17.6) and (77, 17.0) gives 61.2 °C)
(e) [1] (volumetric / graduated) pipette
(f)(i) [1] to ensure a saturated solution is formed / so that it does not all dissolve
(f)(ii) [1] to speed up dissolving
(g) [2] M1 reheat and reweigh | M2 until mass stops changing
(h) [1] no crystals / no solid forms, because the solubility is higher at 45 °C than at 78 °C (about 18.2 g against 17.0 g per 40.0 cm3), so all the sodium sulfate stays dissolved / no change (ignore colour)
```
changed: water added 100 cm^{3} -> 150 cm^{3}; portion of solution 25.0 cm^{3} -> 40.0 cm^{3}, so the factor to g/dm^{3} is 25 instead of 40; temperatures 15, 22, 29, 32, 34, 46, 61, 84 °C -> 12, 20, 27, 31, 35, 43, 58, 77 °C; thermometer diagrams put into words: scale ranges and column readings for all eight experiments now stated in the text with new values; basin masses and final masses all changed; masses of solid now 6.1, 9.4, 14.8, 18.3, 19.2, 18.4, 17.6, 17.0 g; grid y-axis now 0 to 20 g to suit the larger masses; (c) temperature 55 °C -> 51 °C; answers re-derived from the line between 43 and 58 °C: 18.0 g and 450 g/dm^{3}; (d) 11.0 g -> 17.5 g; temperatures about 29 and 60 °C; (h) 80 °C to 50 °C -> 78 °C to 45 °C; (a) now asks only for the masses, with 4 mass marks; (b) mark scheme now has 4 separate mark points
notes: check: corrected after the checks found: part (b) is worth 4 marks but has 3 mark points: give one mark point per mark; pictures: 1 redrawn, 1 described in words; check: Thermometer readings are given in text rather than a diagram, so the reading skill is slightly reduced. The two-temperature answer in (d) and the 51 °C reading in (c)(i) need a curve consistent with...; check: the mark scheme was corrected after review ((c)(ii) says 'answer to (c)(i) × 25 (450 g/dm3 for 18.0 g)'. The portion is 40.0 cm3, so the multiplier should be...); check: the mark scheme was corrected after review ((c)(ii) the multiplier is wrong: 1000/40.0 = 25, so 18.0 g gives 450 g/dm3, which is correct. The (a) masses are...)
**Variant 2: OK** (solver: uncertain, blind score 18/19)
**Rewritten**
```
A student investigated how the solubility of sodium sulfate in water changes with temperature.

Eight experiments were done.

Experiment 1
- The mass of an empty evaporating basin was found.
- An excess of solid sodium sulfate was placed in a beaker.
- 120 cm^{3} of cold water was added to the beaker.
- The mixture in the beaker was stirred and heated until it had reached a temperature of 13 °C. Some of the sodium sulfate had dissolved to form a saturated solution.
- A 12.5 cm^{3} portion of the saturated solution was removed from the beaker and transferred to the evaporating basin.
- The evaporating basin was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.
- The mass of the evaporating basin and the solid sodium sulfate remaining was found.

Experiments 2 to 8
- Each experiment was a repeat of the one before it, but the mixture in the beaker was heated to a higher temperature than in the previous experiment.
- The temperature reached in each experiment was read from a thermometer. The thermometer for Experiment 1 had a scale from 8 °C to 18 °C. The thermometers for Experiments 2 to 8 had scales from 16 °C to 26 °C, 21 °C to 31 °C, 25 °C to 35 °C, 31 °C to 41 °C, 44 °C to 54 °C, 59 °C to 69 °C and 81 °C to 91 °C respectively. The liquid levels read from the thermometers are given as the temperatures in Table 1.
experiment | temperature / °C | mass of empty evaporating basin / g | mass of evaporating basin and solid sodium sulfate remaining / g | mass of solid sodium sulfate remaining / g
1 | 13 | 53.6 | 55.5 | 
2 | 21 | 57.2 | 60.3 | 
3 | 26 | 55.4 | 60.1 | 
4 | 30 | 56.8 | 62.5 | 
5 | 36 | 54.9 | 61.0 | 
6 | 49 | 58.3 | 64.1 | 
7 | 64 | 56.9 | 62.4 | 
8 | 86 | 55.2 | 60.4 | 
[figure] blank graph grid for the student to plot on
(a) [4] Complete Table 1 by calculating the mass of solid sodium sulfate remaining in the evaporating basin in each experiment.
(b) [4] Plot the results from Experiments 1 to 8 on the grid in Fig. 1.

Draw two curves of best fit, one through the first four points and one through the second four points. Extend the two curves so that they cross.
(c)(i) [2] From your graph, deduce the mass of solid sodium sulfate that remains in the evaporating basin when the mixture in the beaker is heated to 59 °C.

Show clearly on the grid how you worked out your answer.
(c)(ii) [1] The mass of solid sodium sulfate remaining in (c)(i) is the mass of sodium sulfate that will dissolve in 12.5 cm^{3} of solution at 59 °C.

Use your answer to (c)(i) to calculate the concentration, in g/dm^{3}, of saturated aqueous sodium sulfate at 59 °C.
(1 dm^{3} = 1000 cm^{3})
(d) [2] The student repeated the experiment and found 5.4 g of solid sodium sulfate remained in the evaporating basin.

Use your graph to deduce the two possible temperatures to which the mixture in the beaker may have been heated.

........ and ........
(e) [1] Name an item of apparatus that can be used to remove the 12.5 cm^{3} portion of saturated solution from the beaker.
(f)(i) [1] Suggest why it is important that an excess of sodium sulfate is added to the water in the beaker.
(f)(ii) [1] Suggest why the mixture in the beaker was stirred as it was heated.
(g) [2] The saturated solution was heated until no more steam could be seen and solid sodium sulfate remained in the evaporating basin.

Suggest a better way of ensuring that all of the water has been evaporated.
(h) [1] Use your graph in (b) to deduce what would be observed if a saturated solution of sodium sulfate at 82 °C is cooled to 47 °C.
-- mark scheme --
(a) [4] M1 masses for Experiments 1 and 2 correct (1.9, 3.1) | M2 masses for Experiments 3 and 4 correct (4.7, 5.7) | M3 masses for Experiments 5 and 6 correct (6.1, 5.8) | M4 masses for Experiments 7 and 8 correct (5.5, 5.2)
(b) [4] M1 6 or 7 points plotted correctly | M2 all 8 points plotted correctly | M3 two lines drawn, one for the first four points and one for the last four points | M4 lines extrapolated so that they cross
(c)(i) [2] M1 appropriate working from 59 °C on graph | M2 correct value from their line (expected is 5.5 to 5.7)
(c)(ii) [1] correct evaluation of answer to (c)(i) × 80 (448 g/dm^{3} for 5.6 g) ecf
(d) [2] M1 two temperatures from graph at 5.4 g (expected are around 29 and 71; accept 28 to 30 and 69 to 73) | M2 °C
(e) [1] (volumetric / graduated) pipette
(f)(i) [1] to ensure a saturated solution is formed / so that it does not all dissolve
(f)(ii) [1] to speed up dissolving
(g) [2] M1 reheat and reweigh | M2 until mass stops changing
(h) [1] no change / remains colourless (more dissolves at 47 °C so no solid forms)
```
changed: water added 100 cm^{3} -> 120 cm^{3}; portion of solution 25.0 cm^{3} -> 12.5 cm^{3}, so the factor to g/dm^{3} is 80 instead of 40; temperatures 15, 22, 29, 32, 34, 46, 61, 84 °C -> 13, 21, 26, 30, 36, 49, 64, 86 °C; basin masses and final masses all changed; masses of solid now 1.9, 3.1, 4.7, 5.7, 6.1, 5.8, 5.5, 5.2 g; grid y-axis now 0 to 7 g to suit the smaller masses; (c) temperature 55 °C -> 59 °C; answers 5.6 g and 448 g/dm^{3}; (d) 11.0 g -> 5.4 g; temperatures about 29 and 71 °C; (h) 80 °C to 50 °C -> 82 °C to 47 °C; thermometer diagrams left out: their scale ranges are now stated in the text with new values (8-18, 16-26, 21-31, 25-35, 31-41, 44-54, 59-69, 81-91 °C) and the readings are given in Table 1; (a) now asks only for the masses, with 4 mass marks; (b) mark scheme now has 4 mark points, one per mark
notes: check: corrected after the checks found: part (b) is worth 4 marks but has 3 mark points: give one mark point per mark; pictures: 1 redrawn, 1 described in words; check: Thermometer readings are given as text, not diagrams, so the reading skill is slightly reduced. Experiment 3 reads 26 °C, which is the same as the top of nothing odd.; check: the mark scheme was corrected after review ((a) Experiment 5 mass: 61.0 - 54.9 = 6.1 is correct, and all the other masses are correct. (c)(ii) says × 80, which is...)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-q1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-q1.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-q2.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-q2.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-q3.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-q3.png)
![alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-ms1.png](alternatives-chemistry-p6-trial-images/chemistry-p6-p6-46-numbers-2-ms1.png)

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

### numbers p6-82 (applicable: True, control right: True, 9 calls, $0.661)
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
**Variant 1: OK** (solver: agree, blind score 15/16)
**Rewritten**
```
A student investigates the reaction between dilute hydrochloric acid and aqueous sodium hydroxide.

The student does two experiments.

Experiment 1
- Fill a burette with aqueous sodium hydroxide and run some of the aqueous sodium hydroxide out of the burette so that the level is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 20 cm^{3} of dilute hydrochloric acid into a conical flask.
- Stand the conical flask on a white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Experiment 2
- Empty the conical flask and rinse it with distilled water.
- Refill the burette with aqueous sodium hydroxide.
- Record the initial burette reading.
- Use the measuring cylinder to pour 20 cm^{3} of dilute hydrochloric acid into the conical flask.
- Add 0.40 g of calcium carbonate powder to the conical flask and swirl the flask.
- Stand the conical flask on the white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Fig. 1 and Fig. 2 show the initial and final burette readings for Experiment 1. Fig. 3 and Fig. 4 show the initial and final burette readings for Experiment 2.
 | Experiment 1 | Experiment 2
final burette reading / cm^{3} |  | 
initial burette reading / cm^{3} |  | 
volume of aqueous sodium hydroxide added / cm^{3} |  | 
[figure] burette scale 0 to 3 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 0.8
[figure] burette scale 14 to 17 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 15.4
[figure] burette scale 1 to 4 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 2.3
[figure] burette scale 5 to 8 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 6.5
(a) [4] Use the burette diagrams in Fig. 1, Fig. 2, Fig. 3 and Fig. 4 to record the readings for Experiment 1 and Experiment 2 in Table 1 and complete Table 1.
(b) [1] State the colour change observed in the conical flask at the end-point in both experiments.
from ........................ to ........................
(c) [1] When 0.40 g of calcium carbonate is added to the conical flask in Experiment 2, a gas is produced.

Suggest the identity of the gas.
(d) [0] In Experiment 2, the conical flask is rinsed with water but the burette is not rinsed with water.
(d)(i) [1] State why there is no need to rinse the burette with water.
(d)(ii) [1] Explain why the conical flask is rinsed with water.
(d)(iii) [2] The conical flask is not dried after being rinsed with water.

State how drying the conical flask affects the volume of aqueous sodium hydroxide needed to reach the end-point. Explain your answer.
(e)(i) [2] Compare the volumes of aqueous sodium hydroxide needed to reach the end-point in Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why different volumes of aqueous sodium hydroxide are needed in Experiment 1 and Experiment 2.
(e)(iii) [2] Calculate the volume of aqueous sodium hydroxide needed to reach the end-point if Experiment 2 is repeated using 0.20 g of calcium carbonate instead of 0.40 g.
(f) [1] Describe how the reliability of the results obtained can be confirmed.
-- mark scheme --
(a) [4] M1 final and initial burette reading for Experiment 1 correct (15.4 and 0.8) | M2 final and initial burette reading for Experiment 2 correct (6.5 and 2.3) | M3 both volumes added correct (14.6 and 4.2) | M4 all volumes recorded to 1 dp or better
(b) [1] (from) red (to) orange
(c) [1] carbon dioxide / CO_{2}
(d) [0] 
(d)(i) [1] used with same solution / same concentration (of sodium hydroxide) / solution not changed
(d)(ii) [1] to remove residue / impurities (from Experiment 1)
(d)(iii) [2] M1 no change | M2 water does not change amount of acid / acid is measured with the measuring cylinder
(e)(i) [2] M1 more in Experiment 1 | M2 quantitative description of how much more (10.4 cm^{3} more) / 14.6 compared with 4.2 (accept ecf from Table 1)
(e)(ii) [1] the calcium carbonate reacts with / neutralises (some of) the acid (so there is less acid left)
(e)(iii) [2] M1 9.4 (volume of NaOH for Experiment 1 minus half of the volume of NaOH 'used up' by 0.40 g CaCO3: 14.6 - (10.4 ÷ 2) = 14.6 - 5.2) (accept ecf from Table 1) | M2 unit cm^{3}
(f) [1] repeat and compare (results)
```
changed: volume of hydrochloric acid 25 cm^{3} -> 20 cm^{3}; mass of calcium carbonate 0.50 g -> 0.40 g; repeat mass 0.25 g -> 0.20 g; Experiment 1 readings 0.6 and 19.2 -> 0.8 and 15.4; Experiment 2 readings 1.8 and 8.0 -> 2.3 and 6.5; answer to (e)(iii) 12.4 -> 9.4 cm^{3}
notes: check: the mark scheme was corrected after review ((a) M3 volumes and (e)(i) are correct (14.6, 4.2), but (e)(i) says '10.4 cm3 more', which is correct (14.6-4.2=10.4)....)
**Variant 2: OK** (solver: concern, blind score 15/16)
**Rewritten**
```
A student investigates the reaction between dilute hydrochloric acid and aqueous sodium hydroxide.

The student does two experiments.

Experiment 1
- Fill a burette with aqueous sodium hydroxide and run some of the aqueous sodium hydroxide out of the burette so that the level is on the burette scale.
- Record the initial burette reading.
- Use a measuring cylinder to pour 30 cm^{3} of dilute hydrochloric acid into a conical flask.
- Stand the conical flask on a white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Experiment 2
- Empty the conical flask and rinse it with distilled water.
- Refill the burette with aqueous sodium hydroxide.
- Record the initial burette reading.
- Use the measuring cylinder to pour 30 cm^{3} of dilute hydrochloric acid into the conical flask.
- Add 0.60 g of calcium carbonate powder to the conical flask and swirl the flask.
- Stand the conical flask on the white tile.
- Add five drops of methyl orange indicator to the conical flask.
- Slowly add aqueous sodium hydroxide from the burette to the conical flask, while swirling the flask, until the solution just changes colour.
- Record the final burette reading.

Fig. 1 and Fig. 2 show the initial and final burette readings for Experiment 1. Fig. 3 and Fig. 4 show the initial and final burette readings for Experiment 2.
 | Experiment 1 | Experiment 2
final burette reading / cm^{3} |  | 
initial burette reading / cm^{3} |  | 
volume of aqueous sodium hydroxide added / cm^{3} |  | 
[figure] burette scale 0 to 3 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 1.3
[figure] burette scale 22 to 25 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 23.7
[figure] burette scale 0 to 3 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 0.4
[figure] burette scale 9 to 12 cm^{3}, numbered every 1, 10 small divisions per numbered one, showing 10.8
(a) [4] Use the burette diagrams in Fig. 1, Fig. 2, Fig. 3 and Fig. 4 to record the readings for Experiment 1 and Experiment 2 in Table 1 and complete Table 1.
(b) [1] State the colour change observed in the conical flask at the end-point in both experiments.
from ........................ to ........................
(c) [1] When 0.60 g of calcium carbonate is added to the conical flask in Experiment 2, a gas is produced.

Suggest the identity of the gas.
(d) [0] In Experiment 2, the conical flask is rinsed with water but the burette is not rinsed with water.
(d)(i) [1] State why there is no need to rinse the burette with water.
(d)(ii) [1] Explain why the conical flask is rinsed with water.
(d)(iii) [2] The conical flask is not dried after being rinsed with water.

State how drying the conical flask affects the volume of aqueous sodium hydroxide needed to reach the end-point. Explain your answer.
(e)(i) [2] Compare the volumes of aqueous sodium hydroxide needed to reach the end-point in Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why different volumes of aqueous sodium hydroxide are needed in Experiment 1 and Experiment 2.
(e)(iii) [2] Calculate the volume of aqueous sodium hydroxide needed to reach the end-point if Experiment 2 is repeated using 0.30 g of calcium carbonate instead of 0.60 g.
(f) [1] Describe how the reliability of the results obtained can be confirmed.
-- mark scheme --
(a) [4] M1 final and initial burette reading for Experiment 1 correct (23.7 and 1.3) | M2 final and initial burette reading for Experiment 2 correct (10.8 and 0.4) | M3 both volumes added correct (22.4 and 10.4) | M4 all volumes recorded to 1 dp or better
(b) [1] (from) red (to) orange
(c) [1] carbon dioxide / CO_{2}
(d) [0] 
(d)(i) [1] used with same solution / same concentration (of sodium hydroxide) / solution not changed
(d)(ii) [1] to remove residue / impurities (from Experiment 1)
(d)(iii) [2] M1 no change | M2 water does not change amount of acid / acid is measured with the measuring cylinder
(e)(i) [2] M1 more (sodium hydroxide) needed in Experiment 1 than in Experiment 2 / less needed in Experiment 2 | M2 quantitative comparison: 12.0 cm^{3} more in Experiment 1 (22.4 compared with 10.4) (accept ecf from Table 1)
(e)(ii) [1] the calcium carbonate reacts with / neutralises (some of) the acid (so there is less acid left)
(e)(iii) [2] M1 16.4 (the 0.60 g of CaCO3 reduces the volume by 22.4 - 10.4 = 12.0, so 0.30 g reduces it by 6.0; 22.4 - 6.0) (accept ecf from Table 1) | M2 unit cm^{3}
(f) [1] repeat and compare (results)
```
changed: volume of hydrochloric acid 25 cm^{3} -> 30 cm^{3}; mass of calcium carbonate 0.50 g -> 0.60 g; repeat mass 0.25 g -> 0.30 g; Experiment 1 readings 0.6 and 19.2 -> 1.3 and 23.7; Experiment 2 readings 1.8 and 8.0 -> 0.4 and 10.8; answer to (e)(iii) 12.4 -> 16.4 cm^{3}
notes: check: the solver raised a concern: (d)(i) is slightly oddly worded in the question, but it is answerable: the burette is not rinsed with water because it is refilled with the same aqueous sodium hydroxide and water would dilute it. No...; check: the mark scheme was corrected after review ((e)(i) says '12.0 cm3 more' for 22.4 vs 10.4, which is correct (12.0). (e)(iii) says 16.4 (22.4 - 12.0/2): 22.4 - 6.0 =...)

### numbers p6-89 (applicable: True, control right: True, 6 calls, $0.176)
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
**Variant 1: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
A student carries out a titration to find the concentration of a sample of dilute hydrochloric acid.

The student:
- uses apparatus B, which delivers one fixed volume accurately, to measure 20.0 cm^{3} of aqueous potassium hydroxide and run it into apparatus A, the wide-bottomed vessel with a narrow neck that holds the reaction mixture
- adds a few drops of a suitable indicator to apparatus A
- uses a burette to add dilute hydrochloric acid to the aqueous potassium hydroxide and indicator mixture in apparatus A.
(a) [2] Name the items of apparatus A and B described above.
(b) [0] The student adds the indicator after the volume of the 20.0 cm^{3} of aqueous potassium hydroxide has been measured.
(b)(i) [1] Explain why the student adds an indicator to the aqueous potassium hydroxide.
(b)(ii) [1] Name a suitable indicator.
(c) [2] Describe how the student can determine the volume of dilute hydrochloric acid used in this titration.
(d) [1] The student observes the colour changes that occur as they add dilute hydrochloric acid from the burette.

State one other thing the student should do as they add the dilute hydrochloric acid to the aqueous potassium hydroxide.
-- mark scheme --
(a) [2] M1 A: (conical) flask | M2 B: volumetric pipette (accept pipette)
(b) [0] 
(b)(i) [1] B1 so that it can change colour at the end point (accept: to show when the alkali has been neutralised)
(b)(ii) [1] B1 methyl orange OR thymolphthalein
(c) [2] M1 take initial and final (burette) readings | M2 final reading minus initial reading
(d) [1] B1 swirl (A) OR swirl (the flask) OR mix (the contents of A)
```
changed: volume of aqueous potassium hydroxide 25.0 cm^{3} -> 20.0 cm^{3}; picture described in words: apparatus A and B described by function without naming them
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: The figure is replaced by a verbal description of A and B. The description of A (wide-bottomed vessel with a narrow neck) and B (delivers one fixed volume) is enough to identify a conical flask and a...
**Variant 2: OK** (solver: agree, blind score 7/7)
**Rewritten**
```
A student carries out a titration to find the concentration of a sample of dilute hydrochloric acid.

The student:
- uses apparatus B, which delivers one fixed volume accurately, to measure 10.0 cm^{3} of aqueous potassium hydroxide and run it into apparatus A, the wide-bottomed vessel with a narrow neck that holds the reaction mixture
- adds a few drops of a suitable indicator to apparatus A
- uses a burette to add dilute hydrochloric acid to the aqueous potassium hydroxide and indicator mixture in apparatus A.
(a) [2] Name the items of apparatus A and B described above.
(b) [0] The student adds the indicator after the volume of the 10.0 cm^{3} of aqueous potassium hydroxide has been measured.
(b)(i) [1] Explain why the student adds an indicator to the aqueous potassium hydroxide.
(b)(ii) [1] Name a suitable indicator.
(c) [2] Describe how the student can determine the volume of dilute hydrochloric acid used in this titration.
(d) [1] The student observes the colour changes that occur as they add dilute hydrochloric acid from the burette.

State one other thing the student should do as they add the dilute hydrochloric acid to the aqueous potassium hydroxide.
-- mark scheme --
(a) [2] M1 A: (conical) flask | M2 B: volumetric pipette (accept pipette)
(b) [0] 
(b)(i) [1] B1 so that it can change colour at the end point (accept: to show when the alkali has been neutralised)
(b)(ii) [1] B1 methyl orange OR thymolphthalein
(c) [2] M1 take initial and final (burette) readings | M2 final reading minus initial reading
(d) [1] B1 swirl (A) OR swirl (the flask) OR mix (the contents of A)
```
changed: volume of aqueous potassium hydroxide 25.0 cm^{3} -> 10.0 cm^{3}; picture described in words: apparatus A and B described by function without naming them
notes: check: a calculation part has no `working`, so its arithmetic was not re-run by code; the original's picture is left out and described in words; check: The figure is replaced by a verbal description of A and B. The volume is changed to 10.0 cm3, and this does not affect any answer. The mark scheme has a stray '(b) [0]' line, which is harmless.

### numbers p6-94 (applicable: True, control right: True, 14 calls, $1.313)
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
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (g) M1 '4.32 / 4.3' is correct (10.8 x 8/20 = 4.32), so there is no error there. The only fault is (a) M3: Experiment 3 should be 22.4 - 0.6 = 21.8, which is...** (solver: agree, blind score 14/15)
**Rewritten**
```
A student investigates the reaction between aqueous aluminium chloride and two aqueous solutions of sodium hydroxide, solution F and solution G. Solution F and solution G have different concentrations.

The student does three experiments. The burette is numbered every 1 cm^{3} and has a small division every 0.1 cm^{3}.

Experiment 1: A burette is rinsed with distilled water and then with aqueous aluminium chloride, and filled with aqueous aluminium chloride. A conical flask is rinsed with distilled water. The initial burette reading is 0.8 cm^{3} (the meniscus is between the 0 and 1 marks). A measuring cylinder is used to pour 20 cm^{3} of solution F into the conical flask. The flask is stood on a black or dark-coloured sheet of paper. Aqueous aluminium chloride is added slowly from the burette, with swirling, until the mixture just starts to become cloudy. The final burette reading is 11.6 cm^{3} (the meniscus is between the 11 and 12 marks).

Experiment 2: The burette is refilled with aqueous aluminium chloride. The initial burette reading is 4.6 cm^{3} (the meniscus is between the 4 and 5 marks). The conical flask is rinsed with distilled water. The measuring cylinder is rinsed with distilled water and then with solution G. The cylinder is used to pour 20 cm^{3} of solution G into the flask. The flask is stood on a black or dark-coloured sheet of paper. Aqueous aluminium chloride is added slowly, with swirling, until the mixture just starts to become cloudy. The final burette reading is 26.2 cm^{3} (the meniscus is between the 26 and 27 marks).

Experiment 3: The burette is refilled with aqueous aluminium chloride. The initial burette reading is 0.6 cm^{3} (the meniscus is between the 0 and 1 marks). The conical flask is rinsed with distilled water. The measuring cylinder is used to pour 20 cm^{3} of solution G into the flask without being rinsed first. 6 drops of thymolphthalein indicator are added. The flask is stood on a white tile. Aqueous aluminium chloride is added slowly, with swirling, until the thymolphthalein indicator changes colour. The final burette reading is 22.4 cm^{3} (the meniscus is between the 22 and 23 marks).
quantity / unit | Experiment 1 | Experiment 2 | Experiment 3
final burette reading / cm^{3} |  |  | 
initial burette reading / cm^{3} |  |  | 
volume of aqueous aluminium chloride added / cm^{3} |  |  | 
(a) [4] Use the burette readings given for Experiments 1, 2 and 3 to complete Table 1.
(b) [1] In Experiment 3, the aqueous sodium hydroxide in the conical flask is alkaline. At the end-point, the mixture in the flask is no longer alkaline.

State the colour change seen at the end-point in Experiment 3.
from ... to ...
(c) [1] State why the conical flask is swirled as solution F is added in Experiment 1.
(d) [1] Suggest why the conical flask is placed on black or dark-coloured paper in Experiments 1 and 2.
(e)(i) [1] Explain why the measuring cylinder is rinsed between Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why the measuring cylinder does not need rinsing between Experiment 2 and Experiment 3.
(f) [3] Compare the concentration of solution F used in Experiment 1 with the concentration of solution G used in Experiment 2.

Explain your answer.
(g) [2] Calculate the volume of aqueous aluminium chloride required when Experiment 1 is carried out with 8 cm^{3} of aqueous sodium hydroxide instead of 20 cm^{3}.
(h) [1] In all three experiments it is more accurate to measure the volume of the aqueous sodium hydroxide using a volumetric pipette instead of a measuring cylinder.

Explain why it is not possible to use a volumetric pipette to measure the volume of aqueous aluminium chloride in these experiments.
-- mark scheme --
(a) [4] M1 all three final readings recorded correctly (11.6, 26.2, 22.4) | M2 all three initial readings recorded correctly (0.8, 4.6, 0.6) | M3 all three volumes added correct (10.8, 21.6, 21.8) | M4 all volumes recorded to 1 d.p. or better
(b) [1] (from) blue (to) colourless
(c) [1] to mix (reactants)
(d) [1] (white) precipitate / cloudiness easier to see
(e)(i) [1] to clean / to remove solution F
(e)(ii) [1] same solution (of NaOH) used / used for solution G in both
(f) [3] M1 solution G is more concentrated | M2 as larger volume (of AlCl_{3}(aq)) required (in Experiment 2) | M3 quantitative relationship such as: twice as concentrated OR needed twice as much aluminium chloride
(g) [2] M1 4.32 / 4.3 | M2 cm^{3}
(h) [1] volume used is not fixed / volume needed is not the same in each experiment
```
changed: NaOH volume 25 cm^{3} -> 20 cm^{3}; indicator drops 5 -> 6; Exp 1 initial 1.3 -> 0.8, final 14.7 -> 11.6; Exp 2 initial 2.7 -> 4.6, final 29.5 -> 26.2; Exp 3 initial 0.4 -> 0.6, final 28.0 -> 22.4; part (g) volume 10 cm^{3} -> 8 cm^{3}; answer 5.4 -> 4.3 cm^{3}; burette scale marks (numbered every 1 cm^{3}, divisions of 0.1 cm^{3}) and the pair of marks each meniscus lies between are now stated in words in place of the burette diagrams
notes: check: corrected after the checks found: the question has 9 distinct numbers but the original (with its picture) had 15: state every value the picture showed, with its new value; the original's picture is left out and described in words; check: skills or steps differ from the original (Burette readings are given as text rather than read from diagrams, so the skill of reading a burette scale is no longer tested in (a). Part...); check: the mark scheme was corrected after review ((g) 10.8 x 8/20 = 4.32 cm3, so the answer is correct. (a) Experiment 3 volume 22.4 - 0.6 = 21.8, which is correct. No...); check: the mark scheme was corrected after review ((f) M3 says 'twice as concentrated', but the volumes are 21.6 vs 10.8 (exactly 2x) so this is fine; no fault there. (a)...)
**Variant 2: FAILED: the mark scheme is still wrong after 2 repairs: (a) Experiment 3 volume: 20.4 - 0.9 = 19.5, correct. Experiment 1: 11.4 - 1.8 = 9.6, correct. Experiment 2: 22.7 - 3.5 = 19.2, correct. (g) 9.6 x 16/40 = 3.84...** (solver: agree, blind score 15/15)
**Rewritten**
```
A student investigates the reaction between aqueous aluminium chloride and two aqueous solutions of sodium hydroxide, solution F and solution G. Solution F and solution G have different concentrations.

The burette scale is numbered every 1 cm^{3} and each numbered division is divided into 10 small divisions of 0.1 cm^{3}.

The student does three experiments.

Experiment 1: A burette is rinsed with distilled water and then with aqueous aluminium chloride, and filled with aqueous aluminium chloride. A conical flask is rinsed with distilled water. The initial burette reading is 1.8 cm^{3} (the meniscus is between the 1 and 2 marks). A measuring cylinder is used to pour 40 cm^{3} of solution F into the conical flask. The flask is stood on a black or dark-coloured sheet of paper. Aqueous aluminium chloride is added slowly from the burette, with swirling, until the mixture just starts to become cloudy. The final burette reading is 11.4 cm^{3} (the meniscus is between the 11 and 12 marks).

Experiment 2: The burette is refilled with aqueous aluminium chloride. The initial burette reading is 3.5 cm^{3} (the meniscus is between the 3 and 4 marks). The conical flask is rinsed with distilled water. The measuring cylinder is rinsed with distilled water and then with solution G. The cylinder is used to pour 40 cm^{3} of solution G into the flask. The flask is stood on a black or dark-coloured sheet of paper. Aqueous aluminium chloride is added slowly, with swirling, until the mixture just starts to become cloudy. The final burette reading is 22.7 cm^{3} (the meniscus is between the 22 and 23 marks).

Experiment 3: The burette is refilled with aqueous aluminium chloride. The initial burette reading is 0.9 cm^{3} (the meniscus is between the 0 and 1 marks). The conical flask is rinsed with distilled water. The measuring cylinder is used to pour 40 cm^{3} of solution G into the flask without being rinsed first. 8 drops of thymolphthalein indicator are added. The flask is stood on a white tile. Aqueous aluminium chloride is added slowly, with swirling, until the thymolphthalein indicator changes colour. The final burette reading is 20.4 cm^{3} (the meniscus is between the 20 and 21 marks).
quantity / unit | Experiment 1 | Experiment 2 | Experiment 3
final burette reading / cm^{3} |  |  | 
initial burette reading / cm^{3} |  |  | 
volume of aqueous aluminium chloride added / cm^{3} |  |  | 
(a) [4] Use the burette readings given for Experiments 1, 2 and 3 to complete Table 1.
(b) [1] In Experiment 3, the aqueous sodium hydroxide in the conical flask is alkaline. At the end-point, the mixture in the flask is no longer alkaline.

State the colour change seen at the end-point in Experiment 3.
from ... to ...
(c) [1] State why the conical flask is swirled as solution F is added in Experiment 1.
(d) [1] Suggest why the conical flask is placed on black or dark-coloured paper in Experiments 1 and 2.
(e)(i) [1] Explain why the measuring cylinder is rinsed between Experiment 1 and Experiment 2.
(e)(ii) [1] Explain why the measuring cylinder does not need rinsing between Experiment 2 and Experiment 3.
(f) [3] Compare the concentration of solution F used in Experiment 1 with the concentration of solution G used in Experiment 2.

Explain your answer.
(g) [2] Calculate the volume of aqueous aluminium chloride required when Experiment 1 is carried out with 16 cm^{3} of aqueous sodium hydroxide instead of 40 cm^{3}.
(h) [1] In all three experiments it is more accurate to measure the volume of the aqueous sodium hydroxide using a volumetric pipette instead of a measuring cylinder.

Explain why it is not possible to use a volumetric pipette to measure the volume of aqueous aluminium chloride in these experiments.
-- mark scheme --
(a) [4] final burette readings 11.4, 22.7 and 20.4 (cm3) all recorded correctly | initial burette readings 1.8, 3.5 and 0.9 (cm3) all recorded correctly | volumes of aqueous aluminium chloride added correct: 9.6 (Experiment 1), 19.2 (Experiment 2), 19.5 (Experiment 3) (allow ecf from the readings recorded) | all burette readings and volumes recorded to 1 d.p. (0.1 cm3), with no readings given as whole numbers
(b) [1] (from) blue (to) colourless
(c) [1] to mix (reactants)
(d) [1] (white) precipitate / cloudiness easier to see
(e)(i) [1] to clean / to remove solution F
(e)(ii) [1] same solution (of NaOH) used / used for solution G in both
(f) [3] M1 solution G is more concentrated | M2 as larger volume (of AlCl_{3}(aq)) required (in Experiment 2) | M3 quantitative relationship such as: twice as concentrated OR needed twice as much aluminium chloride
(g) [2] use of the volume from Experiment 1 in proportion to the volume of NaOH: 9.6 x 16/40 (or 9.6 / 40 x 16, or 9.6 x 0.4) | 3.84 cm3 (accept 3.8 cm3); the unit cm3 is required with the answer; ecf from the Experiment 1 volume in (a)
(h) [1] volume used is not fixed / volume needed is not the same in each experiment
```
changed: NaOH volume 25 cm^{3} -> 40 cm^{3}; indicator drops 5 -> 8; Exp 1 initial 1.3 -> 1.8, final 14.7 -> 11.4; Exp 2 initial 2.7 -> 3.5, final 29.5 -> 22.7; Exp 3 initial 0.4 -> 0.9, final 28.0 -> 20.4; part (g) volume 10 cm^{3} -> 16 cm^{3}; answer 5.4 -> 3.8 cm^{3}; burette scale marks either side of each meniscus now stated in words (1 and 2; 11 and 12; 3 and 4; 22 and 23; 0 and 1; 20 and 21) in place of the picture, plus scale divisions of 1 cm^{3} and 0.1 cm^{3}
notes: check: corrected after the checks found: the question has 9 distinct numbers but the original (with its picture) had 15: state every value the picture showed, with its new value; the original's picture is left out and described in words; check: skills or steps differ from the original (Burette readings are given as text rather than read from diagrams, so the burette-reading skill in (a) is lost. 40 cm3 is also more than a...); check: the mark scheme was corrected after review ((a) Experiment 1 volume 11.4 - 1.8 = 9.6, which is correct. Experiment 2 volume 22.7 - 3.5 = 19.2, which is correct....); check: the mark scheme was corrected after review ((a) Experiment 3 volume 20.4 - 0.9 = 19.5 is correct. (g) 9.6 x 16/40 = 3.84, correct. No error found.)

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

### numbers p6-122 (applicable: True, control right: False, 11 calls, $1.443)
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
**Variant 1: FAILED: the mark scheme is still wrong after 2 repairs: (c) The scheme gives 2.5 °C at 54 cm3. The line through the data (46 cm3 = 5.5, 38 = 8.5, 32 = 10.5, 26 = 13.0, 18 = 16.0) falls about 0.37 °C per cm3, so at...** (solver: uncertain, blind score 18/18)
**Rewritten**
```
A student investigates the temperature change when anhydrous lithium chloride dissolves in water.

The student does five experiments.

Experiment 1
- Use a measuring cylinder to pour 46 cm^{3} of distilled water into a beaker.
- Use a thermometer to measure the initial temperature of the water.
- Add a 3.0 g sample of anhydrous lithium chloride to the water in the beaker.
- Continually stir the mixture in the beaker using the thermometer.
- Measure the highest temperature reached by the mixture in the beaker.
- Empty the beaker and rinse the beaker with distilled water.

Experiment 2
- Repeat Experiment 1 using 38 cm^{3} of distilled water instead of 46 cm^{3}.

Experiment 3
- Repeat Experiment 1 using 32 cm^{3} of distilled water instead of 46 cm^{3}.

Experiment 4
- Repeat Experiment 1 using 26 cm^{3} of distilled water instead of 46 cm^{3}.

Experiment 5
- Repeat Experiment 1 using 18 cm^{3} of distilled water instead of 46 cm^{3}.

The thermometer diagrams in Fig. 1 to Fig. 5 show the highest temperature reached in Experiments 1 to 5. Fig. 6 is a grid for the graph.
experiment | mass of anhydrous lithium chloride / g | volume of distilled water / cm^{3} | initial temperature / °C | highest temperature reached / °C | temperature change / °C
1 | 3.0 | 46 | 19.0 |  | 
2 |  | 38 | 19.0 |  | 
3 |  | 32 | 19.0 |  | 
4 |  | 26 | 18.5 |  | 
5 |  | 18 | 18.5 |  | 
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 24.5
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 27.5
[figure] thermometer scale 25 to 35 °C, numbered every 1, 2 small divisions per numbered one, showing 29.5
[figure] thermometer scale 25 to 35 °C, numbered every 1, 2 small divisions per numbered one, showing 31.5
[figure] thermometer scale 30 to 40 °C, numbered every 1, 2 small divisions per numbered one, showing 34.5
[figure] blank graph grid for the student to plot on
(a) [4] Use the information in the description of the experiments and the thermometer diagrams in Fig. 1 to Fig. 5 to complete Table 1.
(b) [4] Complete a suitable scale on the y-axis and plot your results from Experiments 1 to 5 on Fig. 6.

Draw a line of best fit.
(c) [3] Extrapolate the line on your graph in Fig. 6 to deduce the temperature change when Experiment 1 is repeated with 54 cm^{3} of water instead of 46 cm^{3} of water.

Show clearly on Fig. 6 how you worked out your answer.

temperature change =
(d) [1] The energy, in J, given out when 3.0 g of anhydrous lithium chloride dissolves is calculated using the equation shown.

energy given out = temperature change × 4.2 × volume of water

Calculate the energy given out when 3.0 g of anhydrous lithium chloride dissolves in Experiment 5.
(e) [2] Estimate the temperature change when Experiment 1 is repeated using 6.0 g of anhydrous lithium chloride instead of 3.0 g.

Give a reason for your answer.

temperature change
reason
(f) [2] Explain why the results obtained would be more accurate if the beaker used in each experiment was replaced by a polystyrene cup.
(g)(i) [1] Explain why using a burette instead of a measuring cylinder is an improvement.
(g)(ii) [1] Explain why standing the beaker in a water-bath is not an improvement.
-- mark scheme --
(a) [4] all experiments have a mass of 3.0 g of lithium chloride | all temperatures and temperature changes recorded to 1 dp | all five highest temperatures recorded correctly (24.5, 27.5, 29.5, 31.5, 34.5) | all temperature changes calculated correctly (5.5, 8.5, 10.5, 13.0, 16.0)
(b) [4] y-axis scale is linear and points extend over halfway up the scale | all points plotted correctly (first mark: at least 4 points correct) | all points plotted correctly (second mark: all 5 points correct) | best fit line (straight, sloping down, ruled through or close to the points)
(c) [3] extrapolation drawn on the graph as a continuation of the best-fit line to at least 54 cm3 | construction line shown on the graph at 54 cm3 up to the line and across to the y-axis | temperature change read from the extrapolated line at 54 cm3 = 2.5 °C (accept 2.3 to 2.7) with unit °C
(d) [1] 1209.6 J (accept 1210 J; accept 1200 J; ecf from the temperature change in (a) for Experiment 5)
(e) [2] 11 °C (accept 10 to 12 °C; ecf 2 × the temperature change for Experiment 1 in (a)) | twice the mass of lithium chloride dissolves in the same volume of water so twice as much energy is released / double the amount of lithium chloride gives double the temperature change
(f) [2] polystyrene is a better insulator than glass / it is an insulator | less heat loss (to the surroundings)
(g)(i) [1] a burette measures volume more precisely / has smaller scale divisions than a measuring cylinder, so the volume of water is measured more accurately
(g)(ii) [1] the water-bath would gain or lose heat to or from the mixture (it is not insulated), so the measured temperature change would be too small / not the true value (accept: heat would be lost from the beaker to the water-bath)
```
changed: mass of lithium chloride 2.0 g -> 3.0 g (and 4.0 g -> 6.0 g in (e)); volumes of water 40, 30, 25, 20, 15 cm^{3} -> 46, 38, 32, 26, 18 cm^{3}; initial temperatures 22.5, 22.5, 22.5, 22.0, 22.0 °C -> 19.0, 19.0, 19.0, 18.5, 18.5 °C; thermometer readings -> 24.5, 27.5, 29.5, 31.5, 34.5 °C; temperature changes 5.5, 8.5, 10.5, 13.0, 16.0 °C; extrapolation volume 45 cm^{3} -> 54 cm^{3}; energy answer 851 J -> 1209.6 J; cylinder and beaker capacities removed from the text
notes: check: Thermometer scale for Fig. 5 (30 to 40) with a reading of 34.5 is fine. The temperature change trend is steeper than the original, so extrapolation to 54 cm3 gives a small value. The variant also...; check: the mark scheme was corrected after review ((a) Fig. 4 reads 31.5 with initial 18.5, so the change is 13.0, which is correct, but Fig. 5 scale 30 to 40 with...); check: the mark scheme was corrected after review ((e) '11 °C' is wrong: twice the Experiment 1 temperature change of 5.5 °C is 11 °C, which is correct, but the (c)...)
**Variant 2: OK** (solver: uncertain, blind score 17/18)
**Rewritten**
```
A student investigates the temperature change when anhydrous lithium chloride dissolves in water.

The student does five experiments.

Experiment 1
- Use a measuring cylinder to pour 52 cm^{3} of distilled water into a beaker.
- Use a thermometer to measure the initial temperature of the water.
- Add a 1.5 g sample of anhydrous lithium chloride to the water in the beaker.
- Continually stir the mixture in the beaker using the thermometer.
- Measure the highest temperature reached by the mixture in the beaker.
- Empty the beaker and rinse the beaker with distilled water.

Experiment 2
- Repeat Experiment 1 using 44 cm^{3} of distilled water instead of 52 cm^{3}.

Experiment 3
- Repeat Experiment 1 using 36 cm^{3} of distilled water instead of 52 cm^{3}.

Experiment 4
- Repeat Experiment 1 using 28 cm^{3} of distilled water instead of 52 cm^{3}.

Experiment 5
- Repeat Experiment 1 using 16 cm^{3} of distilled water instead of 52 cm^{3}.

The thermometer diagrams in Fig. 1 to Fig. 5 show the highest temperature reached in Experiments 1 to 5. Fig. 6 is a grid for the graph.
experiment | mass of anhydrous lithium chloride / g | volume of distilled water / cm^{3} | initial temperature / °C | highest temperature reached / °C | temperature change / °C
1 | 1.5 | 52 | 21.0 |  | 
2 |  | 44 | 21.0 |  | 
3 |  | 36 | 21.0 |  | 
4 |  | 28 | 21.5 |  | 
5 |  | 16 | 21.5 |  | 
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 24
[figure] thermometer scale 20 to 30 °C, numbered every 1, 2 small divisions per numbered one, showing 25
[figure] thermometer scale 25 to 35 °C, numbered every 1, 2 small divisions per numbered one, showing 26
[figure] thermometer scale 25 to 35 °C, numbered every 1, 2 small divisions per numbered one, showing 28
[figure] thermometer scale 25 to 35 °C, numbered every 1, 2 small divisions per numbered one, showing 29.5
[figure] blank graph grid for the student to plot on
(a) [4] Use the information in the description of the experiments and the thermometer diagrams in Fig. 1 to Fig. 5 to complete Table 1.
(b) [4] Complete a suitable scale on the y-axis and plot your results from Experiments 1 to 5 on Fig. 6.

Draw a line of best fit.
(c) [3] Extrapolate the line on your graph in Fig. 6 to deduce the temperature change when Experiment 1 is repeated with 60 cm^{3} of water instead of 52 cm^{3} of water.

Show clearly on Fig. 6 how you worked out your answer.

temperature change =
(d) [1] The energy, in J, given out when 1.5 g of anhydrous lithium chloride dissolves is calculated using the equation shown.

energy given out = temperature change × 4.2 × volume of water

Calculate the energy given out when 1.5 g of anhydrous lithium chloride dissolves in Experiment 5.
(e) [2] Estimate the temperature change when Experiment 1 is repeated using 3.0 g of anhydrous lithium chloride instead of 1.5 g.

Give a reason for your answer.

temperature change
reason
(f) [2] Explain why the results obtained would be more accurate if the beaker used in each experiment was replaced by a polystyrene cup.
(g)(i) [1] Explain why using a burette instead of a measuring cylinder is an improvement.
(g)(ii) [1] Explain why standing the beaker in a water-bath is not an improvement.
-- mark scheme --
(a) [4] all experiments have a mass of 1.5 g of lithium chloride | all temperatures and temperature changes recorded to 1 dp | all five highest temperatures recorded correctly (24.0, 25.0, 26.0, 28.0, 29.5) | all temperature changes calculated correctly (3.0, 4.0, 5.0, 6.5, 8.0)
(b) [4] y-axis scale is linear and points extend over halfway up the scale | all points plotted correctly (first mark: at least 4 points correct) | all points plotted correctly (second mark: all 5 points correct) | best fit line (straight, sloping down, ruled through or close to the points)
(c) [3] extrapolation: line of best fit extended as a straight line (not curved) to 60 cm3 on the x-axis | construction line drawn vertically from 60 cm3 on the x-axis to the extrapolated line, then horizontally to the y-axis | temperature change read correctly from their line at 60 cm3: about 1.8 (accept 1.6 to 2.0, or ecf from their own line) with unit °C
(d) [1] 537.6 OR 538 (J)
(e) [2] (temperature change approximately) doubled / 6 °C | twice as much lithium chloride dissolved / used (so twice as much energy given out)
(f) [2] polystyrene is a better insulator than glass / it is an insulator | less heat loss (to the surroundings)
(g)(i) [1] (burette more) accurate (than measuring cylinder)
(g)(ii) [1] water-bath would keep temperature constant
```
changed: mass of lithium chloride 2.0 g -> 1.5 g (and 4.0 g -> 3.0 g in (e)); volumes of water 40, 30, 25, 20, 15 cm^{3} -> 52, 44, 36, 28, 16 cm^{3}; initial temperatures 22.5, 22.5, 22.5, 22.0, 22.0 °C -> 21.0, 21.0, 21.0, 21.5, 21.5 °C; thermometer readings -> 24.0, 25.0, 26.0, 28.0, 29.5 °C; temperature changes 3.0, 4.0, 5.0, 6.5, 8.0 °C; extrapolation volume 45 cm^{3} -> 60 cm^{3}; energy answer 851 J -> 537.6 J; cylinder and beaker capacities removed from the text
notes: check: Fig. 5 reading 29.5 is on a 25 to 35 scale, so it is fine. The data are a bit less smooth than the original, but the skills are unchanged.; check: the mark scheme was corrected after review ((a) Initial for Exp 5 is 21.5 and Fig. 5 shows 29.5, giving 8.0, which is correct. Exp 4: 28.0 - 21.5 = 6.5, which is...)

### numbers p6-133 (applicable: True, control right: True, 13 calls, $1.041)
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
**Variant 1: FAILED: write the Table 1 heading 'value' as 'quantity / unit' (numbers only in the cells)** (solver: n/a)
**Rewritten**
```
Eggshells are made from a mixture of calcium carbonate and other insoluble substances.

Calcium carbonate reacts with dilute hydrochloric acid. The equation for the reaction is shown.

CaCO_{3}(s) + 2HCl(aq) → CaCl_{2}(aq) + H_{2}O(l) + CO_{2}(g)

The other substances in eggshells do not react with dilute hydrochloric acid.

A student finds the percentage by mass of calcium carbonate in an eggshell. The student grinds the eggshell into small pieces in a mortar with a pestle. The student then finds the mass of the small pieces of eggshell using a balance. The student then adds the small pieces of eggshell to excess dilute hydrochloric acid in a conical flask. The flask stands on a gauze on a tripod and is heated gently with a Bunsen burner. The student warms the mixture while stirring it with a glass rod.
quantity / unit | value
mass of small pieces of eggshell / g | 2.50
mass of dry residue after filtration / g | 0.40
(a)(i) [1] Describe what is seen when the calcium carbonate in the eggshell reacts with dilute hydrochloric acid.
(a)(ii) [2] Describe what the student should do to make sure the acid is in excess and all of the calcium carbonate has reacted.
(b) [0] After heating, the student filters the mixture to obtain the unreacted solid left from the eggshell.
(b)(i) [2] Draw a labelled diagram of the apparatus the student should use to filter the mixture.
(b)(ii) [2] After the filtration, the student washes the residue.

Identify the two substances removed from the residue by washing.

substance 1
substance 2
(b)(iii) [2] After washing the residue, the student dries the residue in an oven. The student then measures the mass of the dry residue.

The masses the student records are shown in Table 1.

Use the data in Table 1 to calculate the percentage by mass of calcium carbonate in the eggshell.
-- mark scheme --
(a)(i) [1] effervescence / fizzing / bubbles
(a)(ii) [2] M1 test with universal indicator OR add (more) acid | M2 turns red / orange OR no fizzing / bubbles / effervescence (when more acid is added)
(b) [0] 
(b)(i) [2] M1 diagram showing filter paper in a funnel (both funnel and paper must be visible) | M2 labels (funnel, filter paper, filtrate / conical flask / beaker)
(b)(ii) [2] M1 (dilute) hydrochloric acid | M2 calcium chloride
(b)(iii) [2] M1 2.50 – 0.40 = 2.10 | M2 (2.10 ÷ 2.50) × 100 = 84 (%)
```
changed: mass of eggshell pieces 2.00 g -> 2.50 g; mass of dry residue 0.11 g -> 0.40 g; answer 94.5% -> 84%; step numbers removed from the description; Table 1 heading row corrected to 'quantity / unit' with 'value' column
notes: the original's picture is left out and described in words
**Variant 2: OK** (solver: agree, blind score 9/9)
**Rewritten**
```
Eggshells are made from a mixture of calcium carbonate and other insoluble substances.

Calcium carbonate reacts with dilute hydrochloric acid. The equation for the reaction is shown.

CaCO_{3}(s) + 2HCl(aq) → CaCl_{2}(aq) + H_{2}O(l) + CO_{2}(g)

The other substances in eggshells do not react with dilute hydrochloric acid.

A student finds the percentage by mass of calcium carbonate in an eggshell. The student grinds the eggshell into small pieces in a mortar with a pestle. The student then finds the mass of the small pieces of eggshell using a balance. The student then adds the small pieces of eggshell to excess dilute hydrochloric acid in a conical flask. The flask stands on a gauze on a tripod and is heated gently with a Bunsen burner. The student warms the mixture while stirring it with a glass rod.
quantity / unit | mass / g
mass of small pieces of eggshell / g | 1.60
mass of dry residue after filtration / g | 0.28
(a)(i) [1] Describe what is seen when the calcium carbonate in the eggshell reacts with dilute hydrochloric acid.
(a)(ii) [2] Describe what the student should do to make sure the acid is in excess and all of the calcium carbonate has reacted.
(b) [0] After heating, the student filters the mixture to obtain the unreacted solid left from the eggshell.
(b)(i) [2] Draw a labelled diagram of the apparatus the student should use to filter the mixture.
(b)(ii) [2] After the filtration, the student washes the residue.

Identify the two substances removed from the residue by washing.

substance 1
substance 2
(b)(iii) [2] After washing the residue, the student dries the residue in an oven. The student then measures the mass of the dry residue.

The masses the student records are shown in Table 1.

Use the data in Table 1 to calculate the percentage by mass of calcium carbonate in the eggshell.
-- mark scheme --
(a)(i) [1] effervescence / fizzing / bubbles
(a)(ii) [2] M1 test with universal indicator OR add (more) acid | M2 turns red / orange OR no fizzing / bubbles / effervescence (when more acid is added)
(b) [0] 
(b)(i) [2] M1 diagram showing filter paper in a funnel (both funnel and paper must be visible) | M2 labels (funnel, filter paper, filtrate / conical flask / beaker)
(b)(ii) [2] M1 (dilute) hydrochloric acid | M2 calcium chloride
(b)(iii) [2] M1 1.60 – 0.28 = 1.32 | M2 (1.32 ÷ 1.60) × 100 = 82.5 (%)
```
changed: mass of eggshell pieces 2.00 g -> 1.60 g; mass of dry residue 0.11 g -> 0.28 g; answer 94.5% -> 82.5%; step numbers removed from the description; Table 1 column heading changed to 'mass / g'; first-row heading is 'quantity / unit'
notes: check: corrected after the checks found: write the Table 1 heading 'value' as 'quantity / unit' (numbers only in the cells); the original's picture is left out and described in words; check: examiner said: Sheet 2 mark scheme has a spurious '(b) [0]' entry with no content, which is harmless and was ignored. No other problems.; check: The Fig. 1.1 diagram is replaced by a prose description of the method, so the context is the same but no figure is needed. The table also gains a header row.
**Variant 3: OK** (solver: agree, blind score 8/9)
**Rewritten**
```
Eggshells are made from a mixture of calcium carbonate and other insoluble substances.

Calcium carbonate reacts with dilute hydrochloric acid. The equation for the reaction is shown.

CaCO_{3}(s) + 2HCl(aq) → CaCl_{2}(aq) + H_{2}O(l) + CO_{2}(g)

The other substances in eggshells do not react with dilute hydrochloric acid.

A student finds the percentage by mass of calcium carbonate in an eggshell.

The student first grinds the eggshell into small pieces using a mortar and pestle. The student then finds the mass of the small pieces of eggshell by placing them on a balance. The student then adds the small pieces of eggshell to excess dilute hydrochloric acid in a conical flask. The flask stands on a gauze on a tripod and is heated gently by a Bunsen burner. The student warms the mixture while stirring it with a glass rod.
quantity / unit | mass / g
small pieces of eggshell | 3.50
dry residue after filtration | 0.84
(a)(i) [1] Describe what is seen when the calcium carbonate in the eggshell reacts with dilute hydrochloric acid.
(a)(ii) [2] Describe what the student should do to make sure the acid is in excess and all of the calcium carbonate has reacted.
(b) [0] After heating with the acid, the student filters the mixture to obtain the unreacted solid left from the eggshell.
(b)(i) [2] Draw a labelled diagram of the apparatus the student should use to filter the mixture.
(b)(ii) [2] After the filtration, the student washes the residue.

Identify the two substances removed from the residue by washing.

substance 1
substance 2
(b)(iii) [2] After washing the residue, the student dries the residue in an oven. The student then measures the mass of the dry residue.

The masses the student records are shown in Table 1.

Use the data in Table 1 to calculate the percentage by mass of calcium carbonate in the eggshell.
-- mark scheme --
(a)(i) [1] effervescence / fizzing / bubbles
(a)(ii) [2] M1 test with universal indicator (or pH paper) AND M2 turns red / orange (acidic) OR | M1 add (more) acid AND M2 no more fizzing / bubbles / effervescence
(b) [0] 
(b)(i) [2] M1 diagram showing filter paper in a funnel (both funnel and paper must be visible) | M2 labels (e.g. funnel, filter paper, filtrate / conical flask / beaker)
(b)(ii) [2] M1 (dilute) hydrochloric acid | M2 calcium chloride
(b)(iii) [2] M1 3.50 – 0.84 = 2.66 | M2 (2.66 ÷ 3.50) × 100 = 76.0 (%)
```
changed: mass of small pieces of eggshell 2.00 g -> 3.50 g; mass of dry residue 0.11 g -> 0.84 g; answer 94.5% -> 76.0%; figure described in words; step numbers removed
notes: the original's picture is left out and described in words; check: Figure replaced by a text description of the method; the data values are changed and the arithmetic is no harder than the original.
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree, blind score 9/9)
**Rewritten**
```
Eggshells are made from a mixture of calcium carbonate and other insoluble substances.

Calcium carbonate reacts with dilute hydrochloric acid. The equation for the reaction is shown.

CaCO_{3}(s) + 2HCl(aq) → CaCl_{2}(aq) + H_{2}O(l) + CO_{2}(g)

The other substances in eggshells do not react with dilute hydrochloric acid.

A student finds the percentage by mass of calcium carbonate in an eggshell.

The student first grinds the eggshell into small pieces using a mortar and pestle. The student then finds the mass of the small pieces of eggshell by placing them on a balance. The student then adds the small pieces of eggshell to excess dilute hydrochloric acid in a conical flask. The flask stands on a gauze on a tripod and is heated gently by a Bunsen burner. The student warms the mixture while stirring it with a glass rod.
quantity / unit | mass / g
small pieces of eggshell | 4.00
dry residue after filtration | 1.40
(a)(i) [1] Describe what is seen when the calcium carbonate in the eggshell reacts with dilute hydrochloric acid.
(a)(ii) [2] Describe what the student should do to make sure the acid is in excess and all of the calcium carbonate has reacted.
(b) [0] After heating with the acid, the student filters the mixture to obtain the unreacted solid left from the eggshell.
(b)(i) [2] Draw a labelled diagram of the apparatus the student should use to filter the mixture.
(b)(ii) [2] After the filtration, the student washes the residue.

Identify the two substances removed from the residue by washing.

substance 1
substance 2
(b)(iii) [2] After washing the residue, the student dries the residue in an oven. The student then measures the mass of the dry residue.

The masses the student records are shown in Table 1.

Use the data in Table 1 to calculate the percentage by mass of calcium carbonate in the eggshell.
-- mark scheme --
(a)(i) [1] effervescence / fizzing / bubbles
(a)(ii) [2] M1 test with universal indicator (or pH paper) AND M2 turns red / orange (acidic) OR | M1 add (more) acid AND M2 no more fizzing / bubbles / effervescence
(b) [0] 
(b)(i) [2] M1 diagram showing filter paper in a funnel (both funnel and paper must be visible) | M2 labels (e.g. funnel, filter paper, filtrate / conical flask / beaker)
(b)(ii) [2] M1 (dilute) hydrochloric acid | M2 calcium chloride
(b)(iii) [2] M1 4.00 – 1.40 = 2.60 | M2 (2.60 ÷ 4.00) × 100 = 65.0 (%)
```
changed: mass of small pieces of eggshell 2.00 g -> 4.00 g; mass of dry residue 0.11 g -> 1.40 g; answer 94.5% -> 65.0%; figure described in words; step numbers removed
notes: the original's picture is left out and described in words; check: Figure replaced by a text description of the method; the data values are changed and the arithmetic is no harder than the original.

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
