# Structured questions: rewriting pilot (biology-p4, 22 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$2.81** (678,334 tokens in, 186,581 out, 167 calls) in 6.4 minutes.

## numbers

- Tried 22; the AI judged 18 applicable (not applicable: {'Fig. 1 needs two separately labelled lines (A and B) on one graph, and the available graph': 1, 'Parts (a)(i) to (a)(iii) depend on a graph showing two hormone curves (Y and Z) with a ske': 1, 'The question depends on a bar chart with named categories (countries A to F), and the avai': 1, 'Fig. 1 is a bar chart of population against calendar year. The only drawable graph is a po': 1}).
- Variants written: 36; passed every check: **36**; blind solver agreed: 23; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 18 of 18. Variants corrected by a repair call after failing a check: 9.
- 167 calls (about US$0.128 per question; with several workers the cost is split by calls).
- Why variants failed:

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | numbers | 6 | 6 | 12 | 12 | 100% |
| B | numbers | 12 | 12 | 24 | 24 | 100% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 1 x Fig. N needs two separately labelled lines (A and B) on one graph, and the available graph figure can only dra
- 1 x Parts (P) to (P) depend on a graph showing two hormone curves (Y and Z) with a sketch added by the student, an
- 1 x The question depends on a bar chart with named categories (countries A to F), and the available figure kinds (
- 1 x Fig. N is a bar chart of population against calendar year. The only drawable graph is a point plot with axes s

## Every question

### numbers p4-7 (applicable: True, control right: True, 8 calls, $0.655)
**Original**
```
concentration of sucrose solution / mol dm-3 | mass of potato cube before immersion / g | mass of potato cube after immersion / g | percentage change in mass
0.00 | 1.32 | 1.50 | 13.64
0.20 | 1.34 | 1.49 | 11.19
0.40 | 1.30 | 1.34 | 3.08
0.60 | 1.33 | 1.29 | -3.01
0.80 | 1.22 | 1.12 | -8.20
1.00 | 1.28 | 1.11 | 
(a) [0] A student investigated osmosis in potato plant cells.

He immersed cubes of potato tissue in water and different concentrations of sucrose solution for 30 minutes.

The masses of the potato cubes were measured before and after immersion.

The percentage changes in mass were calculated.

Table 2.1 shows the results.
(a)(i) [3] Using the information in Table 2.1, calculate the percentage change in mass at 1.00 mol dm-3.

Give your answer to two decimal places.

Space for working.
(a)(ii) [5] Using the information in Table 2.1, explain the difference in the results between the 0.6 mol dm-3 and the 0.8 mol dm-3 sucrose solutions.

Use the term water potential in your answer.
(a)(iii) [2] Describe the expected appearance of a cell from a potato cube that has been immersed in distilled water for 30 minutes.
(b) [3] Describe how the process of active transport differs from the process of osmosis.
(c) [1] State the type of plant cells that use active transport to absorb mineral ions from the environment.
(d) [2] Explain the effect of a lack of magnesium ions on the colour of plant leaves.
-- mark scheme --
(a)(i) [3] -13.28 (%) ;;; | MP1 for correct selection of data from Table 2.1 = 1.11 - 1.28 or (-)0.17 | MP2 correct calculation (-0.17 or 1.11 - 1.28 / 1.28) x 100 or -13.28125 | MP3 answer rounded correctly to two decimal places with a minus sign
(a)(ii) [5] any five from: | potato (cube) in 0.8 (mol dm-3 solution) loses greater (percentage) mass / ora ; | movement of water out / loss of water, is cause of mass loss ; | water moves from an area of high water potential to an area of low water potential / AW ; | water potential of 0.8 (mol dm-3 solution) is lower than the water potential of the 0.6 (mol dm-3 solution) ; | greater / steeper, water potential gradient in 0.8 (mol dm-3) than in 0.6 (mm dm-3) ; | (relatively) more water leaves the potato (cube) in 0.8 (mol dm-3 solution) ;
(a)(iii) [2] any two from: | (cell is) swollen / large(r) / big(ger) / wide(r) / AW ; | (cell is) turgid ; | vacuole is, swollen / large(r) / big(ger) / wide(r) / AW ; | cell wall bulges / AW ; | cell membrane / cytoplasm / cell contents, presses on cell wall / AW ;
(b) [3] any three from: | uses energy (from respiration / mitochondria) ; | (transport / movement is) against a concentration gradient / AW ; | involves movement of, sugars / ions / substance(s) other than water / AW ; | involves protein carriers ;
(c) [1] root hair (cells) ;
(d) [2] (leaves are) yellow / (leaves show) chlorosis ; | magnesium required for making chlorophyll ;
```
**Variant 1: OK** (solver: concern, blind score 16/16)
**Rewritten**
```
concentration of sucrose solution / mol dm^{-3} | mass of potato cube before immersion / g | mass of potato cube after immersion / g | percentage change / mass
0.00 | 1.14 | 1.35 | 18.42
0.10 | 1.13 | 1.27 | 12.39
0.20 | 0.90 | 0.93 | 3.33
0.30 | 1.05 | 1.01 | -3.81
0.40 | 1.04 | 0.95 | -8.65
0.50 | 1.18 | 1.00 | 
(a) [0] A student investigated osmosis in potato plant cells. He immersed cubes of potato tissue in water and different concentrations of sucrose solution for 20 minutes. The masses of the potato cubes were measured before and after immersion. The percentage changes in mass were calculated. Table 1 shows the results.
(a)(i) [3] Using the information in Table 1, calculate the percentage change in mass at 0.50 mol dm^{-3}. Give your answer to two decimal places.
(a)(ii) [5] Using the information in Table 1, explain the difference in the results between the 0.3 mol dm^{-3} and the 0.4 mol dm^{-3} sucrose solutions. Use the term water potential in your answer.
(a)(iii) [2] Describe the expected appearance of a cell from a potato cube that has been immersed in distilled water for 20 minutes.
(b) [3] Describe how the process of active transport differs from the process of osmosis.
(c) [1] State the type of plant cells that use active transport to absorb mineral ions from the environment.
(d) [2] Explain the effect of a lack of magnesium ions on the colour of plant leaves.
-- mark scheme --
(a) [0] 
(a)(i) [3] MP1 correct selection of data from Table 1 = 1.00 - 1.18 or (-)0.18 | MP2 correct calculation (-0.18 / 1.18) x 100 or -15.254 | MP3 answer rounded correctly to two decimal places with a minus sign = -15.25 (%)
(a)(ii) [5] any five from: potato (cube) in 0.4 (mol dm^{-3} solution) loses greater (percentage) mass / ora | movement of water out / loss of water, is cause of mass loss; water moves from an area of high water potential to an area of low water potential / AW | water potential of 0.4 (mol dm^{-3} solution) is lower than the water potential of the 0.3 (mol dm^{-3}) solution | greater / steeper, water potential gradient in 0.4 (mol dm^{-3}) than in 0.3 (mol dm^{-3}) | (relatively) more water leaves the potato (cube) in 0.4 (mol dm^{-3} solution)
(a)(iii) [2] any two from: (cell is) swollen / large(r) / big(ger) / wide(r) / AW; (cell is) turgid; vacuole is, swollen / large(r) / big(ger) / wide(r) / AW | cell wall bulges / AW; cell membrane / cytoplasm / cell contents, presses on cell wall / AW
(b) [3] any three from: uses energy (from respiration / mitochondria) | (transport / movement is) against a concentration gradient / AW | involves movement of, sugars / ions / substance(s) other than water / AW; involves protein carriers
(c) [1] root hair (cells)
(d) [2] (leaves are) yellow / (leaves show) chlorosis | magnesium required for making chlorophyll
```
changed: immersion time 30 min -> 20 min; sucrose concentrations 0.00, 0.20, 0.40, 0.60, 0.80, 1.00 -> 0.00, 0.10, 0.20, 0.30, 0.40, 0.50 mol dm^{-3}; all masses before and after immersion changed; percentage changes recalculated (18.42, 12.39, 3.33, -3.81, -8.65); (a)(i) answer -13.28 -> -15.25 at 0.50 mol dm^{-3}; (a)(ii) comparison 0.6 and 0.8 -> 0.3 and 0.4 mol dm^{-3}
notes: check: the solver raised a concern: Percentage change values in Table 1 are calculated relative to the initial mass; the 0.20 mol dm^-3 row (0.90 to 0.93 g) gives 3.33%, consistent. No significant problem.
![alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-1-q1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-1-q1.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-1-q2.png](alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-1-q2.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-1-ms1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 16/16)
**Rewritten**
```
concentration of sucrose solution / mol dm^{-3} | mass of potato cube before immersion / g | mass of potato cube after immersion / g | percentage change / mass
0.00 | 1.16 | 1.39 | 19.83
0.25 | 1.25 | 1.37 | 9.60
0.50 | 1.15 | 1.17 | 1.74
0.75 | 1.38 | 1.33 | -3.62
1.00 | 1.19 | 1.07 | -10.08
1.25 | 1.36 | 1.14 | 
(a) [0] A student investigated osmosis in potato plant cells. He immersed cubes of potato tissue in water and different concentrations of sucrose solution for 40 minutes. The masses of the potato cubes were measured before and after immersion. The percentage changes in mass were calculated. Table 1 shows the results.
(a)(i) [3] Using the information in Table 1, calculate the percentage change in mass at 1.25 mol dm^{-3}. Give your answer to two decimal places.
(a)(ii) [5] Using the information in Table 1, explain the difference in the results between the 0.75 mol dm^{-3} and the 1.00 mol dm^{-3} sucrose solutions. Use the term water potential in your answer.
(a)(iii) [2] Describe the expected appearance of a cell from a potato cube that has been immersed in distilled water for 40 minutes.
(b) [3] Describe how the process of active transport differs from the process of osmosis.
(c) [1] State the type of plant cells that use active transport to absorb mineral ions from the environment.
(d) [2] Explain the effect of a lack of magnesium ions on the colour of plant leaves.
-- mark scheme --
(a) [0] 
(a)(i) [3] MP1 correct change in mass from Table 1 (after minus before) = 1.14 - 1.36 or (-)0.22 (g) | MP2 correct calculation of percentage change = (-0.22 / 1.36) x 100 or -16.176 (%) (ecf from MP1) | MP3 answer correctly rounded to two decimal places, with a minus sign = -16.18 (%) (accept -16.2 only if unrounded value shown; do not accept +16.18)
(a)(ii) [5] any five from: potato (cube) in 1.00 (mol dm^{-3} solution) loses greater (percentage) mass / ora | movement of water out / loss of water, is cause of mass loss; water moves from an area of high water potential to an area of low water potential / AW | water potential of 1.00 (mol dm^{-3} solution) is lower than the water potential of the 0.75 (mol dm^{-3}) solution | greater / steeper, water potential gradient in 1.00 (mol dm^{-3}) than in 0.75 (mol dm^{-3}) | (relatively) more water leaves the potato (cube) in 1.00 (mol dm^{-3} solution)
(a)(iii) [2] any two from: (cell is) swollen / large(r) / big(ger) / wide(r) / AW; (cell is) turgid; vacuole is, swollen / large(r) / big(ger) / wide(r) / AW | cell wall bulges / AW; cell membrane / cytoplasm / cell contents, presses on cell wall / AW
(b) [3] any three from: uses energy (from respiration / mitochondria) | (transport / movement is) against a concentration gradient / AW | involves movement of, sugars / ions / substance(s) other than water / AW; involves protein carriers
(c) [1] root hair (cells)
(d) [2] (leaves are) yellow / (leaves show) chlorosis | magnesium required for making chlorophyll
```
changed: immersion time 30 min -> 40 min; sucrose concentrations changed to 0.00, 0.25, 0.50, 0.75, 1.00, 1.25 mol dm^{-3}; all masses before and after immersion changed; percentage changes recalculated (19.83, 9.60, 1.74, -3.62, -10.08); (a)(i) answer -13.28 -> -16.18 at 1.25 mol dm^{-3}; (a)(ii) comparison 0.6 and 0.8 -> 0.75 and 1.00 mol dm^{-3}
notes: check: The mark scheme's MP1 selects data from the table incorrectly (the question's table shows 1.36 g before and 1.14 g after immersion, but the scheme writes '1.14 - 1.36', which is the wrong way round...; check: the mark scheme was corrected after review (MP1 '1.14 - 1.36' is the wrong order for the change in mass (after minus before); it should be 1.14 - 1.36 only if 1.14...)
![alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-2-q1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-2-q1.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-2-q2.png](alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-2-q2.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-2-ms1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-7-numbers-2-ms1.png)

### numbers p4-49 (applicable: True, control right: True, 13 calls, $0.960)
**Original**
```
A group of students investigated the effect of exercise on their heart rates.

They measured their heart rates:
• before exercise
• immediately after running 1 km
• one minute after running 1 km

Before doing the investigation they wrote a hypothesis.
[figure] Bar chart. y-axis: average heart rate recovery / beats per minute, 0 to 30 in steps of 5. x-axis: time / months, with groups at 0, 3 and 6. Key: white bar = gro
(a)(i) [2] Write a hypothesis for this investigation.
(a)(ii) [2] The students measured their pulse as an indicator of heart rate.

Describe how the students could measure their pulse.
(b) [2] In another investigation, a doctor tested some of her patients to determine the effect of exercise on coronary heart disease.

Coronary heart disease is caused by a blockage in the coronary artery.

Describe the effect on the heart of a blockage in the coronary artery.
(c) [6] The doctor divided her coronary heart disease patients randomly into two equal groups.

Each group was given different instructions:
• group A – patients were given a daily exercise plan
• group B – patients were told to make their own exercise plan.

The doctor measured the heart rate (HR) of each patient immediately after doing exercise and again one minute later.

She calculated their heart rate recovery using this formula:

heart rate recovery = HR immediately after exercise – HR one minute after exercise.

She then calculated the average heart rate recovery for each of the two groups of patients.

The doctor repeated these measurements after three months and after six months.

The results are shown in Fig. 2.1.

Describe and explain the effect of exercise on the average heart rate recovery of the coronary heart disease patients in group A and group B.

Use data from Fig. 2.1 to support your answer.
(d) [1] Exercise may reduce the risk of coronary heart disease.

State one other possible way of reducing the risk of developing coronary heart disease.
-- mark scheme --
(a)(i) [2] 1 exercise will increase heart rate (from resting rate) ; | 2 after exercise heart rate will, remain high / start decreasing ; | OR | 3 there is no effect of exercise on heart rate ; | is the null hypothesis ; | Partial marks: A before exercise heart rate will be lower
(a)(ii) [2] 1 fingers on, wrist / neck / artery ; | 2 number beats over a period of time / bpm ; | 3 use a heart rate monitor / AW ; | 4 contact of sensor with skin ;
(b) [2] 1 lack of, blood supply / oxygen / glucose to heart, wall / muscle / tissues / cells ; | 2 less / no, (aerobic) respiration / described ; | 3 (heart) tissue / cells, die ; | 4 heart (muscle) cannot contract ; | Partial marks: A more anaerobic
(c) [6] description | 1 no difference between groups at 0 months ; | 2 HRR in A increases and B increases and then decreases ; | 3 (at) 3 months, little difference between groups / group B higher ; | 4 (at) 6 months / at end, group A higher HRR (than group B) ; | 5 comparative data quote with units ; | explanation | 6 (regular) exercise improves, HRR / fitness ; | 7 exercise, strengthens heart muscle / increases, stroke volume / cardiac output ; | 8 idea that anaerobic respiration / oxygen debt reduces HRR ; ora | 9 given plan has better long term effect / without given plan better short term effect ; | 10 patients may stick to given plan better (than their plan) ; ora | 11 without a given plan patients probably started with a higher intensity plan ; ora | 12 given plan may be better designed (to improve HRR long term) ; ora | Partial marks: A fitness or HR for HRR throughout | A both groups increase HRR overall
(d) [1] 1 reduced, salt / (saturated) fats / cholesterol ; | 2 stop smoking ; | 3 reduce stress ; | 4 AVP ; e.g. / medication qualified / control diabetes / reduced alcohol / reduce blood pressure
```
**Variant 1: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
A group of students investigated the effect of exercise on their heart rates.

They measured their heart rates:
• before exercise
• immediately after running 1 km
• one minute after running 1 km

Before doing the investigation they wrote a hypothesis.

A doctor also tested some of her patients to determine the effect of exercise on coronary heart disease. Coronary heart disease is caused by a blockage in the coronary artery.

The doctor divided her coronary heart disease patients randomly into two equal groups. Each group was given different instructions:
• group A – patients were given a daily exercise plan
• group B – patients were told to make their own exercise plan.

The doctor measured the heart rate (HR) of each patient immediately after doing exercise and again one minute later. She calculated their heart rate recovery using this formula:

heart rate recovery = HR immediately after exercise – HR one minute after exercise.

She then calculated the average heart rate recovery for each of the two groups of patients. The doctor repeated these measurements after three months and after six months. The results are shown in Fig. 1 and Table 1. Fig. 1 shows the average heart rate recovery of both groups at each time. The values for each group are given in Table 1.
time / months | group A average heart rate recovery / beats per minute | group B average heart rate recovery / beats per minute
0 | 14 | 14
3 | 19 | 23
6 | 32 | 17
[figure] graph, x: time / months (0 to 8), y: average heart rate recovery / beats per minute (0 to 35), crosses at (0, 14); (3, 19); (6, 32); (3, 23); (6, 17), line: non
(a)(i) [2] Write a hypothesis for this investigation.
(a)(ii) [2] The students measured their pulse as an indicator of heart rate. Describe how the students could measure their pulse.
(b) [2] Describe the effect on the heart of a blockage in the coronary artery.
(c) [6] Describe and explain the effect of exercise on the average heart rate recovery of the coronary heart disease patients in group A and group B. Use data from Fig. 1 and Table 1 to support your answer.
(d) [1] Exercise may reduce the risk of coronary heart disease. State one other possible way of reducing the risk of developing coronary heart disease.
-- mark scheme --
(a)(i) [2] exercise will increase heart rate (from resting rate) ; | after exercise heart rate will remain high / start decreasing ; OR there is no effect of exercise on heart rate ; (is the null hypothesis ;) Partial marks: A before exercise heart rate will be lower
(a)(ii) [2] fingers on wrist / neck / artery ; | count number of beats over a period of time / bpm ; OR use a heart rate monitor / AW ; contact of sensor with skin ;
(b) [2] lack of blood supply / oxygen / glucose to heart wall / muscle / tissues / cells ; | less / no (aerobic) respiration / described ; OR heart tissue / cells die ; OR heart (muscle) cannot contract ; Partial marks: A more anaerobic
(c) [6] at 0 months no difference between groups / both groups have the same average HRR of 14 beats per minute ; | group A HRR increases throughout / continuously (14 to 19 to 32 beats per minute) ; | group B HRR increases then decreases (14 to 23 at 3 months, then falls to 17 at 6 months) ; | at 3 months B is higher than A (B = 23, A = 19, difference 4 beats per minute) but at 6 months A is higher than B (A = 32, B = 17, difference 15 beats per minute) ; | comparative data quote with units, e.g. A increases by 18 beats per minute (14 to 32) over 6 months; B increases by 3 beats per minute overall (14 to 17) / B rises by 9 then falls by 6 beats per minute ; | explanation (any one): (regular) exercise improves HRR / fitness OR exercise strengthens heart muscle / increases stroke volume / cardiac output OR given plan has better long term effect / own plan better short term effect OR patients may stick to the given plan better OR patients with no given plan probably started at a higher intensity OR given plan may be better designed ; (ignore anaerobic respiration / oxygen debt reasons unless linked to HRR)
(d) [1] reduced salt / (saturated) fats / cholesterol ; OR stop smoking ; OR reduce stress ; OR AVP e.g. medication qualified / control diabetes / reduced alcohol / reduce blood pressure
```
changed: Fig. 1 group A: 18, 22, 29 -> 14, 19, 32; Fig. 1 group B: 18, 24, 21 -> 14, 23, 17 (B at 0 months equal to A, as in the original); Group B pattern kept: rise then fall; Fig. 1 now has 5 plotted points (the shared 0-month point plus two per group at 3 and 6 months); values for each group are also given in Table 1 so groups can be told apart; Part (c) now refers to Fig. 1 and Table 1
notes: check: corrected after the checks found: Fig. 1 is a graph: give at least 4 points; check: skills or steps differ from the original (The bar chart with fitness-level brackets is replaced by a crosses graph plus a data table, so values no longer need to be read from a...); check: the mark scheme was corrected after review ((c) 'A increases by 18 beats per minute' is wrong: Table 1 gives A rising from 14 to 32, which is 18, so this is fine...); check: the mark scheme was corrected after review ((c) 'A increases by 18 beats per minute' is wrong: group A goes from 14 to 32, which is an increase of 18. This is...)
![alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-1-q1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-1-q1.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-1-q2.png](alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-1-q2.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-1-ms1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-1-ms1.png)
**Variant 2: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
A group of students investigated the effect of exercise on their heart rates.

They measured their heart rates:
• before exercise
• immediately after running 1 km
• one minute after running 1 km

Before doing the investigation they wrote a hypothesis.

A doctor also tested some of her patients to determine the effect of exercise on coronary heart disease. Coronary heart disease is caused by a blockage in the coronary artery.

The doctor divided her coronary heart disease patients randomly into two equal groups. Each group was given different instructions:
• group A – patients were given a daily exercise plan
• group B – patients were told to make their own exercise plan.

The doctor measured the heart rate (HR) of each patient immediately after doing exercise and again one minute later. She calculated their heart rates recovery using this formula:

heart rate recovery = HR immediately after exercise – HR one minute after exercise.

She then calculated the average heart rate recovery for each of the two groups of patients. The doctor repeated these measurements after three months and after six months. The results are shown in Table 1. Fig. 1 shows the same results plotted as crosses, with two crosses at each time, one for each group.
time / months | average heart rate recovery of group A / beats per minute | average heart rate recovery of group B / beats per minute
0 | 22 | 22
3 | 27 | 30
6 | 34 | 25
[figure] graph, x: time / months (0 to 8), y: average heart rate recovery / beats per minute (0 to 35), crosses at (0, 22); (0, 22); (3, 27); (3, 30); (6, 34); (6, 25), 
(a)(i) [2] Write a hypothesis for this investigation.
(a)(ii) [2] The students measured their pulse as an indicator of heart rate. Describe how the students could measure their pulse.
(b) [2] Describe the effect on the heart of a blockage in the coronary artery.
(c) [6] Describe and explain the effect of exercise on the average heart rate recovery of the coronary heart disease patients in group A and group B. Use data from Table 1 and Fig. 1 to support your answer.
(d) [1] Exercise may reduce the risk of coronary heart disease. State one other possible way of reducing the risk of developing coronary heart disease.
-- mark scheme --
(a)(i) [2] exercise will increase heart rate (from resting rate) ; | after exercise heart rate will remain high / start decreasing ; OR there is no effect of exercise on heart rate ; (is the null hypothesis ;) Partial marks: A before exercise heart rate will be lower
(a)(ii) [2] fingers on wrist / neck / artery ; | count number of beats over a period of time / bpm ; OR use a heart rate monitor / AW ; contact of sensor with skin ;
(b) [2] lack of blood supply / oxygen / glucose to heart wall / muscle / tissues / cells ; | less / no (aerobic) respiration / described ; OR heart tissue / cells die ; OR heart (muscle) cannot contract ; Partial marks: A more anaerobic
(c) [6] at 0 months there is no difference between the groups / both groups have an average HRR of 22 beats per minute ; | HRR in group A increases throughout (22 to 27 to 34 beats per minute) ; group B increases then decreases (22 to 30 to 25 beats per minute) ; | at 3 months little difference between the groups / group B slightly higher than group A (B = 30, A = 27 beats per minute, difference 3) ; | at 6 months / at the end, group A has a higher HRR than group B (A = 34, B = 25 beats per minute, difference 9) ; | comparative data quote with units, e.g. A increases by 12 beats per minute (22 to 34) over 6 months / B increases by 8 beats per minute by 3 months then falls by 5 beats per minute by 6 months ; | (explanation, any one) (regular) exercise improves HRR / fitness OR strengthens heart muscle / increases stroke volume / cardiac output OR given plan has better long term effect / own plan better short term effect OR patients may stick to given plan better OR patients without a plan may have started with a higher intensity OR given plan may be better designed ; Partial marks: A fitness or HR for HRR throughout
(d) [1] reduced salt / (saturated) fats / cholesterol ; OR stop smoking ; OR reduce stress ; OR AVP e.g. medication qualified / control diabetes / reduced alcohol / reduce blood pressure
```
changed: Fig. 1 group A: 18, 22, 29 -> 22, 27, 34; Fig. 1 group B: 18, 24, 21 -> 22, 30, 25; Group B pattern kept: rise then fall; Results now also given in Table 1, and Fig. 1 plots both groups as 6 crosses so that the graph has at least 4 points
notes: check: corrected after the checks found: Fig. 1 is a graph: give at least 4 points; check: skills or steps differ from the original (The bar chart with fitness-level brackets is replaced by a table plus a crosses graph, so students no longer have to read values from a...); check: the mark scheme was corrected after review ((c) 'A increases by 12 beats per minute' is correct for 22 to 34, so no error. No actual fault.)
![alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-2-q1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-2-q1.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-2-q2.png](alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-2-q2.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-2-ms1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-49-numbers-2-ms1.png)

### numbers p4-63 (applicable: True, control right: True, 6 calls, $0.422)
**Original**
```
[figure] Bar chart of the number of cases of polio by year. The x-axis is year, labelled 1950, 1952, 1954, 1956, 1958, 1960, 1962, 1964, 1966, 1968, 1970. The y-axis is 
(a) [0] Polio is a viral disease that can cause nerve damage in humans. In one area, polio vaccination began in 1957. Fig. 6.1 shows the number of cases of polio in this area between 1950 and 1970.
(a)(i) [3] Calculate the percentage change in the number of cases of polio between 1950 and 1952 in Fig. 6.1. Give your answer to two significant figures. Space for working.
(a)(ii) [5] Explain how vaccination causes the results shown between 1958 and 1970 in Fig. 6.1.
(a)(iii) [2] Explain why the polio vaccine does not protect you from other diseases.
(b) [3] Blood clotting helps to prevent some infections. Outline how a blood clot is formed and how it can prevent infections.
(c) [1] State the name of the component of blood responsible for transporting blood cells.
-- mark scheme --
(a)(i) [3] - 64 (%) / 64 (%) decrease ;;; | MP1 selection of values from the graph | MP2 correct calculation to any number of sig figs and negative value indicated | MP3 correct rounding to two significant figures | ecf from previous MP if evidenced
(a)(ii) [5] any five from: | 1 (vaccination confers) active immunity ; | 2 (vaccine contains) weakened / inactivated / dead / AW, virus / pathogen ; | 3 (vaccine) stimulates (primary) immune response ; | 4 lymphocytes produce antibodies ; | 5 antibodies, destroy / agglutinate / immobilise / kill, virus / pathogen ; | 6 antibodies, mark / attached to, virus / pathogen, so phagocytes destroy them ; | 7 production of memory cells ; | 8 long-term immunity / AW ; | 9 herd immunity / protecting unvaccinated people ; | 10 person to person transmission interrupted / prevents the spread of polio through the population / AW ; | 11 AVP ; | MP2 A vaccine contains antigen(s) | MP11 e.g. antibodies, are specific / complementary, to antigen; antibodies bind to virus
(a)(iii) [2] any two from: | ref. to specificity (in context of antigen or antibody) ; | antibodies (produced in response to the polio vaccine) have a complementary shape only to polio antigens ; | antibodies bind only to polio virus ; | idea that memory cells (produced by polio vaccine) are not activated by other pathogens ; | AVP ;
(b) [3] total of three from: | (blood clot / scab) prevents entry of pathogens / pathogens trapped in mesh / (blood clot / scab) is a barrier to pathogens ; | max two from: | conversion of fibrinogen to fibrin ; | conversion of soluble (protein) to, insoluble / fibrous (protein) ; | forms, network of fibres / mesh ; | ref to role of platelets ; | formation of a scab ;
(c) [1] plasma ;
```
**Variant 1: OK** (solver: concern, blind score 14/14)
**Rewritten**
```
[figure] graph, x: time / years after 1960 (0 to 22), y: number of cases of polio (0 to 600), crosses at (1, 260); (3, 95); (5, 120); (7, 560); (9, 340); (11, 180); (13,
(a) [0] Polio is a viral disease that can cause nerve damage in humans. In one area, polio vaccination began in 1968. Fig. 1 shows the number of cases of polio in this area in each year between 1961 and 1981. The horizontal axis shows the number of years after 1960, so 1 is the year 1961 and 21 is the year 1981.
(a)(i) [3] Calculate the percentage change in the number of cases of polio between 1961 and 1963 in Fig. 1. Give your answer to two significant figures.
(a)(ii) [5] Explain how vaccination causes the results shown between 1969 and 1981 in Fig. 1.
(a)(iii) [2] Explain why the polio vaccine does not protect you from other diseases.
(b) [3] Blood clotting helps to prevent some infections. Outline how a blood clot is formed and how it can prevent infections.
(c) [1] State the name of the component of blood responsible for transporting blood cells.
-- mark scheme --
(a) [0] 
(a)(i) [3] MP1 selection of values from the graph: 260 (1961) and 95 (1963) | MP2 correct calculation (95 - 260) / 260 x 100 = -63.46 (to any number of significant figures) and negative value / decrease indicated | MP3 correct rounding to two significant figures: -63 (%) / 63 (%) decrease; ecf from previous MP if evidenced
(a)(ii) [5] any five from: 1 (vaccination confers) active immunity | 2 (vaccine contains) weakened / inactivated / dead / AW, virus / pathogen; accept vaccine contains antigen(s) | 3 (vaccine) stimulates (primary) immune response; 4 lymphocytes produce antibodies; 5 antibodies, destroy / agglutinate / immobilise / kill, virus / pathogen | 6 antibodies, mark / attached to, virus / pathogen, so phagocytes destroy them; 7 production of memory cells; 8 long-term immunity / AW | 9 herd immunity / protecting unvaccinated people; 10 person to person transmission interrupted / prevents the spread of polio through the population / AW; 11 AVP e.g. antibodies are specific / complementary to antigen
(a)(iii) [2] any two from: ref. to specificity (in context of antigen or antibody); antibodies (produced in response to the polio vaccine) have a complementary shape only to polio antigens / antibodies bind only to polio virus | idea that memory cells (produced by polio vaccine) are not activated by other pathogens; AVP
(b) [3] (blood clot / scab) prevents entry of pathogens / pathogens trapped in mesh / (blood clot / scab) is a barrier to pathogens | conversion of fibrinogen to fibrin / soluble (protein) to insoluble / fibrous (protein) | forms network of fibres / mesh; ref to role of platelets; formation of a scab (max two from this list)
(c) [1] plasma
```
changed: years shifted: chart now 1961 to 1981 (x-axis shown as years after 1960); vaccination start year 1957 -> 1968; percentage change years 1950 and 1952 -> 1961 and 1963; explanation period 1958 to 1970 -> 1969 to 1981; case numbers: 1961 220 -> 260, 1963 80 -> 95, peak 500 -> 560, then 340, 180, 180, 12, 5, 2, 0; answer to (a)(i): -64% -> -63%; bar chart shown as plotted crosses because only graph figures can be drawn
notes: check: the solver raised a concern: Fig. 1 data gives 12 cases in 1975, so cases do not reach 0 until 1981; the question also asks for a 1969-1981 explanation, though the graph shows a peak of 340 in 1969 (a rise before 1968...; check: Graph changed from a bar chart to a scatter of crosses, and the years are given as years after 1960. The 1957 vaccination date becomes 1968, so the polio peak at 7 (1967) still falls before...
![alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-1-q1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-1-q1.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-1-q2.png](alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-1-q2.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-1-ms1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-1-ms1.png)
**Variant 2: OK** (solver: concern, blind score 14/14)
**Rewritten**
```
[figure] graph, x: time / years after 1965 (0 to 24), y: number of cases of polio (0 to 600), crosses at (2, 340); (4, 130); (6, 90); (8, 480); (10, 290); (12, 150); (14
(a) [0] Polio is a viral disease that can cause nerve damage in humans. In one area, polio vaccination began in 1974. Fig. 1 shows the number of cases of polio in this area in each year between 1967 and 1987. The horizontal axis shows the number of years after 1965, so 2 is the year 1967 and 22 is the year 1987.
(a)(i) [3] Calculate the percentage change in the number of cases of polio between 1967 and 1969 in Fig. 1. Give your answer to two significant figures.
(a)(ii) [5] Explain how vaccination causes the results shown between 1975 and 1987 in Fig. 1.
(a)(iii) [2] Explain why the polio vaccine does not protect you from other diseases.
(b) [3] Blood clotting helps to prevent some infections. Outline how a blood clot is formed and how it can prevent infections.
(c) [1] State the name of the component of blood responsible for transporting blood cells.
-- mark scheme --
(a) [0] 
(a)(i) [3] MP1 selection of values from the graph: 340 (1967) and 130 (1969) | MP2 correct calculation (130 - 340) / 340 x 100 = -61.76 (to any number of significant figures) and negative value / decrease indicated | MP3 correct rounding to two significant figures: -62 (%) / 62 (%) decrease; ecf from previous MP if evidenced
(a)(ii) [5] any five from: 1 (vaccination confers) active immunity | 2 (vaccine contains) weakened / inactivated / dead / AW, virus / pathogen; accept vaccine contains antigen(s) | 3 (vaccine) stimulates (primary) immune response; 4 lymphocytes produce antibodies; 5 antibodies, destroy / agglutinate / immobilise / kill, virus / pathogen | 6 antibodies, mark / attached to, virus / pathogen, so phagocytes destroy them; 7 production of memory cells; 8 long-term immunity / AW | 9 herd immunity / protecting unvaccinated people; 10 person to person transmission interrupted / prevents the spread of polio through the population / AW; 11 AVP e.g. antibodies are specific / complementary to antigen
(a)(iii) [2] any two from: ref. to specificity (in context of antigen or antibody); antibodies (produced in response to the polio vaccine) have a complementary shape only to polio antigens / antibodies bind only to polio virus | idea that memory cells (produced by polio vaccine) are not activated by other pathogens; AVP
(b) [3] (blood clot / scab) prevents entry of pathogens / pathogens trapped in mesh / (blood clot / scab) is a barrier to pathogens | conversion of fibrinogen to fibrin / soluble (protein) to insoluble / fibrous (protein) | forms network of fibres / mesh; ref to role of platelets; formation of a scab (max two from this list)
(c) [1] plasma
```
changed: years shifted: chart now 1967 to 1987 (x-axis shown as years after 1965); vaccination start year 1957 -> 1974; percentage change years 1950 and 1952 -> 1967 and 1969; explanation period 1958 to 1970 -> 1975 to 1987; case numbers: 1967 220 -> 340, 1969 80 -> 130, peak 500 -> 480, then 290, 150, 150, 8, 4, 1, 0; answer to (a)(i): -64% -> -62%; bar chart shown as plotted crosses because only graph figures can be drawn
notes: check: the solver raised a concern: Fig. 1 has no line and points are crosses; the question is otherwise consistent. Part (a)(i) asks for 'percentage change' with 1967 as the baseline (assumed). Also the data show a rise to 480 cases...; check: Graph is a scatter of crosses with years after 1965, and vaccination starts in 1974. The peak (8, i.e. 1973) comes just before vaccination, as in the original. Values 340 and 130 are easy to read...
![alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-2-q1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-2-q1.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-2-q2.png](alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-2-q2.png)
![alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-2-ms1.png](alternatives-biology-p4-rerun-images/biology-p4-p4-63-numbers-2-ms1.png)

### numbers p4-71 (applicable: True, control right: True, 6 calls, $0.452)
**Original**
```
year | total number of children admitted to the hospital
1984 | 1386
1986 | 1604
1988 | 1955
1990 | 2054
1992 | 1726
1994 | 1143
1996 | 1422
1998 | 1419
2000 | 1580
2002 | 1161
(a) [4] Describe the similarities and differences between marasmus and kwashiorkor.
(b) [0] Researchers at a hospital recorded the total number of children admitted to the hospital between 1984 and 2002.

A common reason for children being admitted to this hospital was severe diarrhoea.

Table 4.1 shows this information.
(b)(i) [3] Calculate the percentage decrease in the total number of children admitted to the hospital between 1998 and 2002.

Give your answer to the nearest whole number.

Space for working.
(b)(ii) [2] Health workers in the communities near the hospital were trained in the prevention and treatment of diarrhoea. This affected the total number of children being admitted to the hospital.

Suggest the year in which the training took place.

Give a reason for your answer.
(b)(iii) [3] The health workers provided advice to the community on ways of preventing the spread of the pathogens that cause diarrhoea.

Suggest the advice that was given to the community.
-- mark scheme --
(a) [4] similarities, max 3 from: | both caused by protein (energy) deficiency | both types of malnutrition / deficiency disease / caused by lack of a balanced diet | primarily affects children | diarrhoea | low body mass / weight loss | poor growth | irritability / tiredness | wastage of muscles | dry skin / brittle nails | brittle hair / change of hair colour | fatty liver | anaemia | AVP | differences: | kwashiorkor has water retention / oedema / swelling of body parts / pot belly | people suffering marasmus also deficient in, carbohydrates / fats / calories / energy | AVP
(b)(i) [3] 18 (%) | MP1 selection of correct data i.e. 1419 and 1161 | MP2 correct calculation | MP3 correct rounding to whole number
(b)(ii) [2] any year between 1990 and 1994 or from 2000 onwards | the number of children admitted to hospital decreases (after this year)
(b)(iii) [3] 1 (described) hygienic food prep methods | 2 washing hands / hand sanitisers | 3 (description of use of) clean equipment | 4 use of clean / boiled water / filtered water / pure water | 5 (described examples of) disposal of waste correctly / idea of where defaecation occurs / defaecation in a toilet | 6 monitor or identify infective individuals | 7 isolate infected individuals | 8 AVP
```
**Variant 1: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Table 1 shows the total number of children admitted to a hospital in different years.
year | total number of children admitted to the hospital
1984 | 1707
1986 | 2348
1988 | 2599
1990 | 2814
1992 | 2487
1994 | 1818
1996 | 2034
1998 | 1708
2000 | 1860
2002 | 1332
(a) [4] Describe the similarities and differences between marasmus and kwashiorkor.
(b) [0] Researchers at a hospital recorded the total number of children admitted to the hospital between 1984 and 2002. A common reason for children being admitted to this hospital was severe diarrhoea. Table 1 shows this information.
(b)(i) [3] Calculate the percentage decrease in the total number of children admitted to the hospital between 1998 and 2002. Give your answer to the nearest whole number.
(b)(ii) [2] Health workers in the communities near the hospital were trained in the prevention and treatment of diarrhoea. This affected the total number of children being admitted to the hospital. Suggest the year in which the training took place. Give a reason for your answer.
(b)(iii) [3] The health workers provided advice to the community on ways of preventing the spread of the pathogens that cause diarrhoea. Suggest the advice that was given to the community.
-- mark scheme --
(a) [4] Similarities, max 3 from: both caused by protein (energy) deficiency / both types of malnutrition / deficiency disease / caused by lack of a balanced diet / primarily affects children / diarrhoea / low body mass / weight loss / poor growth / irritability / tiredness / wastage of muscles / dry skin / brittle nails / brittle hair / change of hair colour / fatty liver / anaemia / AVP | Similarities (second creditable similarity from the list above) | Similarities (third creditable similarity from the list above) | Differences: kwashiorkor has water retention / oedema / swelling of body parts / pot belly OR people suffering marasmus also deficient in carbohydrates / fats / calories / energy / AVP
(b) [0] 
(b)(i) [3] MP1 selection of correct data i.e. 1708 and 1332 | MP2 correct calculation: (1708 - 1332) / 1708 x 100 = 22.01 | MP3 correct rounding to whole number: 22 (%)
(b)(ii) [2] any year between 1990 and 1994 or from 2000 onwards | the number of children admitted to hospital decreases (after this year)
(b)(iii) [3] max 3 from: (described) hygienic food preparation methods / washing hands / hand sanitisers | (description of use of) clean equipment / use of clean, boiled, filtered or pure water | (described examples of) disposal of waste correctly / idea of where defaecation occurs / defaecation in a toilet / monitor or identify infective individuals / isolate infected individuals / AVP
```
changed: 1984: 1386 -> 1707; 1986: 1604 -> 2348; 1988: 1955 -> 2599; 1990: 2054 -> 2814; 1992: 1726 -> 2487; 1994: 1143 -> 1818; 1996: 1422 -> 2034; 1998: 1419 -> 1708; 2000: 1580 -> 1860; 2002: 1161 -> 1332; answer to (b)(i): 18% -> 22%
**Variant 2: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Table 1 shows the total number of children admitted to a hospital in different years.
year | total number of children admitted to the hospital
1984 | 1124
1986 | 1979
1988 | 2308
1990 | 2649
1992 | 2053
1994 | 1339
1996 | 1802
1998 | 1975
2000 | 2110
2002 | 1381
(a) [4] Describe the similarities and differences between marasmus and kwashiorkor.
(b) [0] Researchers at a hospital recorded the total number of children admitted to the hospital between 1984 and 2002. A common reason for children being admitted to this hospital was severe diarrhoea. Table 1 shows this information.
(b)(i) [3] Calculate the percentage decrease in the total number of children admitted to the hospital between 1998 and 2002. Give your answer to the nearest whole number.
(b)(ii) [2] Health workers in the communities near the hospital were trained in the prevention and treatment of diarrhoea. This affected the total number of children being admitted to the hospital. Suggest the year in which the training took place. Give a reason for your answer.
(b)(iii) [3] The health workers provided advice to the community on ways of preventing the spread of the pathogens that cause diarrhoea. Suggest the advice that was given to the community.
-- mark scheme --
(a) [4] Similarities, max 3 from: both caused by protein (energy) deficiency / both types of malnutrition / deficiency disease / caused by lack of a balanced diet / primarily affects children / diarrhoea / low body mass / weight loss / poor growth / irritability / tiredness / wastage of muscles / dry skin / brittle nails / brittle hair / change of hair colour / fatty liver / anaemia / AVP | Similarities (second creditable similarity from the list above) | Similarities (third creditable similarity from the list above) | Differences: kwashiorkor has water retention / oedema / swelling of body parts / pot belly OR people suffering marasmus also deficient in carbohydrates / fats / calories / energy / AVP
(b) [0] 
(b)(i) [3] MP1 selection of correct data i.e. 1975 and 1381 | MP2 correct calculation: (1975 - 1381) / 1975 x 100 = 30.08 | MP3 correct rounding to whole number: 30 (%)
(b)(ii) [2] any year between 1990 and 1994 or from 2000 onwards | the number of children admitted to hospital decreases (after this year)
(b)(iii) [3] max 3 from: (described) hygienic food preparation methods / washing hands / hand sanitisers | (description of use of) clean equipment / use of clean, boiled, filtered or pure water | (described examples of) disposal of waste correctly / idea of where defaecation occurs / defaecation in a toilet / monitor or identify infective individuals / isolate infected individuals / AVP
```
changed: 1984: 1386 -> 1124; 1986: 1604 -> 1979; 1988: 1955 -> 2308; 1990: 2054 -> 2649; 1992: 1726 -> 2053; 1994: 1143 -> 1339; 1996: 1422 -> 1802; 1998: 1419 -> 1975; 2000: 1580 -> 2110; 2002: 1161 -> 1381; answer to (b)(i): 18% -> 30%

### numbers p4-130 (applicable: False, control right: None, 1 calls, $0.155)
**Original**
```
Insulin is a hormone that regulates the concentration of glucose in the blood.
[figure] Line graph. x-axis: time / minutes, 0 to 240 with labels every 30 minutes (0, 30, 60, 90, 120, 150, 180, 210, 240). y-axis: blood glucose concentration / mg per
(a) [3] Define the term hormone.
(b) [0] Two people, A and B, visited a doctor to discuss their similar symptoms. The doctor thought that their blood glucose concentrations were not very well controlled. A glucose tolerance test was carried out on both people.

A and B did not eat or drink anything other than water for eight hours before the test. They then drank a glucose solution. Blood samples were taken at 30 minute intervals. The samples were tested for glucose concentration.

The results are shown in Fig. 4.1.
(b)(i) [1] Use Fig. 4.1 to state the blood glucose concentrations of A and B at 180 minutes.

A ... mg per 100 cm3
B ... mg per 100 cm3
(b)(ii) [2] Calculate the percentage increase in the blood glucose concentration in person A between 60 and 90 minutes.

Give your answer to the nearest whole number.

Show your working.

................ %
(b)(iii) [2] Describe how the response of person A differs from the response of person B in Fig. 4.1.
(b)(iv) [4] Explain the results of the glucose tolerance test shown by person B.
(b)(v) [3] The doctor thought that person A had Type 1 diabetes.

Describe three symptoms of Type 1 diabetes.
-- mark scheme --
(a) [3] chemical substance produced by a (endocrine) gland ; | carried by the blood ; | alters the activity of specific target organs / AW ;
(b)(i) [1] (A) 210 (mg 100 per cm3) and (B) 88 (mg 100 per cm3) ;
(b)(ii) [2] 136 (%) ;;
(b)(iii) [2] increases / decreases, more steeply / faster ; | increases to / has, a higher concentration ; | reaches a peak / decreases, (much) later ; | does not return to, starting concentration / original value / normal / AW ; | any comparative use of figures with correct units ;
(b)(iv) [4] increase in glucose concentration detected (by pancreas) ; | insulin is, secreted / released (into the blood) ; | role of the pancreas in, detection / secretion of hormones ; | insulin, stimulates / AW, liver / muscle ; | increase, uptake / respiration, of glucose ; | glucose is converted to glycogen ; | activation / AW, of enzymes (in liver cells) ; | (blood) glucose concentration, decreases / maintained ; | ref. to homeostasis / negative feedback ;
(b)(v) [3] tiredness / lethargy / fatigue / described ; | breathlessness ; | dizziness / fainting / light-headedness / coma ; | frequent urination / AW ; | sticky / sweet, urine ; | urinary tract infection / UTI ; | recurrent thrush ; | thirsty (all the time) / drinking lots of water ; | dry mouth ; | weight loss ; | hunger / eating a lot of food ; | sweet-smelling breath ; | change(s) in behaviour ; e.g. irritability / confusion / mood swings | nausea / vomiting ; | blurred vision / blindness ; | cuts / grazes / wounds, that do not heal ; | AVP ;
```
Not applicable: Fig. 1 needs two separately labelled lines (A and B) on one graph, and the available graph figure can only draw a single set of points, so the question cannot be redrawn faithfully.

### numbers p4-155 (applicable: True, control right: True, 12 calls, $0.745)
**Original**
```
Glycogen is a storage carbohydrate in animals. Glycogen is made from glucose.
[figure] Line graph. x-axis: time since fertilisation / days, 0 to 90 (labelled every 10). y-axis: glycogen concentration / µmol per g, 0 to 700 (labelled every 100). Cu
(a)(i) [2] Cells that convert glucose to glycogen contain many mitochondria.

Suggest why these cells contain many mitochondria.
(a)(ii) [1] State the type of biological molecule that catalyses reactions such as the conversion of glycogen to glucose.
(b) [3] A fetus needs glucose to make glycogen.

Describe how a fetus obtains glucose.
(c) [0] Fig. 4.1 shows the concentration of glycogen in the fetus of a domestic cat during pregnancy and immediately after birth.
(c)(i) [3] Hormones stimulate changes in the concentration of glycogen in the fetus.

Define the term hormone.
(c)(ii) [2] Calculate the percentage increase in the glycogen concentration in the fetus between day 10 and birth in Fig. 4.1.

Give your answer to the nearest whole number.

Show your working.
(c)(iii) [6] Describe the changes in glycogen concentration shown in Fig. 4.1 and explain how hormones in the fetus cause these changes.

Use data from Fig. 4.1 to support your answer.
(d) [3] After birth, cats produce milk to feed their offspring.

Human babies can be breast-fed or bottle-fed with formula milk.

Outline three disadvantages of breast-feeding.
-- mark scheme --
(a)(i) [2] conversion / process, needs energy ; | aerobic respiration occurs (in mitochondria) ; | (aerobic) respiration releases energy ;
(a)(ii) [1] enzyme ;
(b) [3] from the mother ; | glucose (in mother / fetus) carried in blood ; | (glucose) diffuses / moves from high concentration to low concentration ; | across the placenta ; | (through) umbilical cord ; | AVP ;
(c)(i) [3] chemical substance produced by a (endocrine) gland ; | carried by the blood ; | alters the activity of specific target organs / AW ;
(c)(ii) [2] 182 (%) ;;
(c)(iii) [6] max four from mp1 to 6: | 1 no glycogen (measured) until day 10 / at first (measurable) / AW, glycogen concentration is 200–220 µmol per g ; | 2 small / no, change / decrease, in glycogen until day 20–26 ; | 3 glycogen increases from day 20 - 26, until birth / day 62–64 ; | 4 610–630 µmol per g at, peak / AW / birth ; | 5 steep decrease in glycogen, after birth / after day 62–64 / to 330–350 µmol per g / to day 69–71 ; | 6 glycogen starts to increase (slowly), after day 70–73 / 7–10 days after birth ; | 7 insulin is linked to increase in glycogen ; | 8 glucagon is linked to decrease in glycogen ; | 9 idea of changes in glycogen is linked to control of (blood) glucose concentration ; | 10 homeostasis / negative feedback (in context of Fig. 4.1 / blood glucose) ; | 11 AVP ; | units must be stated at least once | A 420 µmol per g increase at birth (from start)
(d) [3] not all mothers can produce enough milk ; | some drugs can pass through into milk ; | transfer of named pathogens in correct context ; | painful nipples ; | time consuming ; | only mother can produce milk / fathers can't express milk ; | infant not, suckling / has difficulties, so not enough intake / AW ; | tiring ; | AVP ;
```
**Variant 1: OK** (solver: agree, blind score 20/20)
**Rewritten**
```
Glycogen is a storage carbohydrate in animals. Glycogen is made from glucose.
[figure] graph, x: time since fertilisation / days (0 to 90), y: glycogen concentration / µmol per g (0 to 700), crosses at (10, 150); (20, 140); (30, 190); (40, 280); (
(a)(i) [2] Cells that convert glucose to glycogen contain many mitochondria.

Suggest why these cells contain many mitochondria.
(a)(ii) [1] State the type of biological molecule that catalyses reactions such as the conversion of glycogen to glucose.
(b) [3] A fetus needs glucose to make glycogen.

Describe how a fetus obtains glucose.
(c) [0] Fig. 1 shows the concentration of glycogen in the fetus of a domestic cat during pregnancy and immediately after birth. Birth occurs at day 63.
(c)(i) [3] Hormones stimulate changes in the concentration of glycogen in the fetus.

Define the term hormone.
(c)(ii) [2] Calculate the percentage increase in the glycogen concentration in the fetus between day 10 and birth in Fig. 1.

Give your answer to the nearest whole number.

Show your working.
(c)(iii) [6] Describe the changes in glycogen concentration shown in Fig. 1 and explain how hormones in the fetus cause these changes.

Use data from Fig. 1 to support your answer.
(d) [3] After birth, cats produce milk to feed their offspring.

Human babies can be breast-fed or bottle-fed with formula milk.

Outline three disadvantages of breast-feeding.
-- mark scheme --
(a)(i) [2] conversion / process, needs energy ; | aerobic respiration occurs (in mitochondria) / (aerobic) respiration releases energy ;
(a)(ii) [1] enzyme ;
(b) [3] from the mother ; | glucose carried in blood ; | (glucose) diffuses / moves from high concentration to low concentration / across the placenta / (through) umbilical cord ; (AVP)
(c) [0] 
(c)(i) [3] chemical substance produced by a (endocrine) gland ; | carried by the blood ; | alters the activity of specific target organs / AW ;
(c)(ii) [2] (480 - 150) / 150 × 100 ; (C1 method) | 220 (%) ; (A1)
(c)(iii) [6] max four from mp1 to 6: 1 glycogen concentration is 140–150 µmol per g at the start / day 10; 2 small decrease in glycogen until day 20 ; | 3 glycogen increases from day 20 until birth / day 62–64; 4 peak of 470–490 µmol per g at birth ; | 5 steep decrease in glycogen after birth / to 250–270 µmol per g by day 70; 6 glycogen starts to increase slowly after day 70 ; | 7 insulin is linked to increase in glycogen; 8 glucagon is linked to decrease in glycogen ; | 9 idea of changes in glycogen linked to control of (blood) glucose concentration; 10 homeostasis / negative feedback ; | (units must be stated at least once; accept 330 µmol per g increase from start to birth)
(d) [3] not all mothers can produce enough milk; some drugs can pass through into milk ; | transfer of named pathogens in correct context ; | painful nipples / time consuming / tiring / only mother can produce milk ; (any three different points from these; AVP)
```
changed: glycogen at day 10: 220 -> 150 µmol per g; glycogen at birth: about 620 -> 480 µmol per g; glycogen at day 70: about 340 -> 260 µmol per g; answer to (c)(ii): 182% -> 220%
notes: check: Only the graph values change (start 150, peak 480). The (c)(iii) mark scheme drops the original's mark point on no measurable glycogen before day 10, but this has no effect on difficulty.; check: the mark scheme was corrected after review ((c)(ii) gives 220 (%) but (480 - 150)/150 × 100 = 220 is wrong: 330/150 = 2.2, so 220% is actually correct. The real...)
**Variant 2: OK** (solver: agree, blind score 20/20)
**Rewritten**
```
Glycogen is a storage carbohydrate in animals. Glycogen is made from glucose.
[figure] graph, x: time since fertilisation / days (0 to 90), y: glycogen concentration / µmol per g (0 to 800), crosses at (10, 300); (20, 280); (30, 340); (40, 450); (
(a)(i) [2] Cells that convert glucose to glycogen contain many mitochondria.

Suggest why these cells contain many mitochondria.
(a)(ii) [1] State the type of biological molecule that catalyses reactions such as the conversion of glycogen to glucose.
(b) [3] A fetus needs glucose to make glycogen.

Describe how a fetus obtains glucose.
(c) [0] Fig. 1 shows the concentration of glycogen in the fetus of a domestic cat during pregnancy and immediately after birth. Birth occurs at day 63.
(c)(i) [3] Hormones stimulate changes in the concentration of glycogen in the fetus.

Define the term hormone.
(c)(ii) [2] Calculate the percentage increase in the glycogen concentration in the fetus between day 10 and birth in Fig. 1.

Give your answer to the nearest whole number.

Show your working.
(c)(iii) [6] Describe the changes in glycogen concentration shown in Fig. 1 and explain how hormones in the fetus cause these changes.

Use data from Fig. 1 to support your answer.
(d) [3] After birth, cats produce milk to feed their offspring.

Human babies can be breast-fed or bottle-fed with formula milk.

Outline three disadvantages of breast-feeding.
-- mark scheme --
(a)(i) [2] conversion / process, needs energy ; | aerobic respiration occurs (in mitochondria) / (aerobic) respiration releases energy ;
(a)(ii) [1] enzyme ;
(b) [3] from the mother ; | glucose carried in blood ; | (glucose) diffuses / moves from high concentration to low concentration / across the placenta / (through) umbilical cord ; (AVP)
(c) [0] 
(c)(i) [3] chemical substance produced by a (endocrine) gland ; | carried by the blood ; | alters the activity of specific target organs / AW ;
(c)(ii) [2] (690 - 300) / 300 × 100 ; (C1 method) | 130 (%) ; (A1)
(c)(iii) [6] max four from mp1 to 6: 1 glycogen concentration is 290–310 µmol per g at the start / day 10; 2 small decrease in glycogen until day 20 ; | 3 glycogen increases from day 20 until birth / day 62–64; 4 peak of 680–700 µmol per g at birth ; | 5 steep decrease in glycogen after birth / to 420–440 µmol per g by day 70; 6 glycogen starts to increase slowly after day 70 ; | 7 insulin is linked to increase in glycogen; 8 glucagon is linked to decrease in glycogen ; | 9 idea of changes in glycogen linked to control of (blood) glucose concentration; 10 homeostasis / negative feedback ; | (units must be stated at least once; accept 390 µmol per g increase from start to birth)
(d) [3] not all mothers can produce enough milk; some drugs can pass through into milk ; | transfer of named pathogens in correct context ; | painful nipples / time consuming / tiring / only mother can produce milk ; (any three different points from these; AVP)
```
changed: glycogen at day 10: 220 -> 300 µmol per g; glycogen at birth (day 63): about 620 -> 690 µmol per g (y-axis maximum raised from 700 to 800); glycogen at day 60: about 610 -> 670 µmol per g; glycogen at day 70: about 340 -> 430 µmol per g; answer to (c)(ii): 182% -> 130% (exact result, no rounding issue); (a)(ii) answer format changed to a dotted line
notes: check: corrected after the checks found: the blind solver lost marks on calculation part (c)(ii) ((c)(ii): Correct method but the mark scheme's final answer of 127% is wrong; (680-300)/300 = 126.67%...; check: examiner said: Sheet 2 (c)(ii): the scheme's answer of 130% is correct, (690-300)/300 = 130. Sheet 2 (b) scheme is garbled, with mark points merged into one line and a stray (c) [0] entry, but it can still be...; check: The graph values change (start 300, peak 690) and the y-axis scale is extended to 800. The skills and steps are the same.; check: the mark scheme was corrected after review ((c)(ii) gives 130 (%) but (690 - 300)/300 × 100 = 130 is correct, so no error. No fault found.)

### numbers p4-157 (applicable: False, control right: None, 1 calls, $0.073)
**Original**
```
[figure] Line graph. Y axis: concentration of hormone (no scale). X axis: day of menstrual cycle, marked 0, 7, 14, 21, 28. Key: Y dotted line, Z dashed line. Z (dashed) 
(a) [0] Fig. 1.1 shows the changes in the concentration of two hormones involved in the menstrual cycle.
(a)(i) [2] State the names of the hormones Y and Z in Fig. 1.1.
(a)(ii) [2] On Fig. 1.1, sketch a line to show the levels of progesterone through the 28-day menstrual cycle.
(a)(iii) [1] State the day in the 28-day menstrual cycle when the egg is most likely to be released from a follicle.
(a)(iv) [1] State the main site of progesterone production during pregnancy.
(b) [4] Egg cells are contained in follicles in the ovary.

At the start of the menstrual cycle, a follicle has an average diameter of 29 µm.

Just before an egg is released from the follicle, the follicle has an average diameter of 22 mm.

Calculate the percentage increase in the average diameter of the follicle from the start of the menstrual cycle, until just before an egg is released.

Step 1 Convert the average starting diameter of a follicle to millimetres (mm).

Step 2 Calculate the percentage increase.

Step 3 Give your answer to three significant figures.
(c) [3] Once an egg cell has been released from a follicle it can be fertilised by a sperm cell.

State three adaptive features of a sperm cell.
-- mark scheme --
(a)(i) [2] Y is FSH ; | Z is LH ;
(a)(ii) [2] line drawn: low until day 14 ; | increasing until day 21, then a decrease ;
(a)(iii) [1] 14 ;
(a)(iv) [1] placenta ;
(b) [4] Step 1: 0.029 (mm) ; | Step 2: 75762 ;; | Step 3: 75800 (%) ; | MP1 for correct Step 1 conversion | MP2 22 - 0.029 = 21.971mm in Step 2 | MP3 (21.971 ÷0.029) x 100 = 75762 in Step 2 | MP4 correct rounding to three significant figures | ecf from previous step
(c) [3] any three from: | flagellum ; | (many) mitochondria ; | acrosome (containing enzymes) ; | haploid (nucleus) / AW ;
```
Not applicable: Parts (a)(i) to (a)(iii) depend on a graph showing two hormone curves (Y and Z) with a sketch added by the student, and the available figure kinds cannot draw two separate curves on one set of axes. T

### numbers p4-230 (applicable: True, control right: True, 8 calls, $0.396)
**Original**
```
Cells in the lining of the stomach secrete gastric juice, which contains hydrochloric acid and pepsin.
[figure] Line graph with crosses joined by straight lines. x-axis: time / minutes, 0 to 140 in steps of 10. y-axis: average number of bacteria attached to epithelial cel
(a)(i) [2] State two roles of hydrochloric acid in the stomach.
(a)(ii) [2] Describe the function of pepsin.
(b) [2] Define the term assimilation.
(c) [2] There are stem cells in the epithelial tissue that forms the lining of the stomach.

Explain why these stem cells are necessary.
(d) [2] The epithelial cells of the small intestine have many microvilli.

State the role of the microvilli.
(e) [3] Lactobacillus is a type of bacterium. A study was carried out to investigate the ability of Lactobacillus to attach to the epithelial cells that form the lining of the small intestine.

Researchers added Lactobacillus bacteria to epithelial cells that had been grown in Petri dishes.

Every 15 minutes, the researchers estimated the average number of bacteria that were attached to the epithelial cells in the Petri dishes.

The results are shown in Fig. 3.1.

Calculate the percentage increase in the average number of bacteria attached to epithelial cells from 45 minutes to 75 minutes.

average number of bacteria at 45 minutes ..................

average number of bacteria at 75 minutes ..................

Give your answer to the nearest whole number.

Space for working.
-- mark scheme --
(a)(i) [2] provides, suitable / optimum, pH for (correct named) enzyme action ; | activates, enzyme / pepsin ; | kills / AW, bacteria / viruses / pathogens / microbes ; | AVP ;
(a)(ii) [2] (catalyses) breaks down / (chemically) digests, of protein ; | to amino acids ;
(b) [2] movement of digested food molecules into cells ; | food molecules become part of cells ;
(c) [2] (stem cells) divide by mitosis ; | form (named) specialised cells (in stomach) ; | to replace cells (in the lining of stomach) ; | idea that cells are worn away from the surface of the stomach ; | for repair of any damage to tissues ;
(d) [2] increase / large, (surface) area ; | for absorption (of named substances) / described; | AVP ;
(e) [3] 54(%) ;;; | one mark for correct readings (78 minutes and 120 minutes) | one mark for correct calculation | one mark for whole number correctly rounded
```
**Variant 1: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
Cells in the lining of the stomach secrete gastric juice, which contains hydrochloric acid and pepsin.
[figure] graph, x: time / minutes (0 to 150), y: average number of bacteria attached to epithelial cells (0 to 140), crosses at (0, 0); (18, 24); (36, 54); (54, 80); (72
(a)(i) [2] State two roles of hydrochloric acid in the stomach.
(a)(ii) [2] Describe the function of pepsin.
(b) [2] Define the term assimilation.
(c) [2] There are stem cells in the epithelial tissue that forms the lining of the stomach.

Explain why these stem cells are necessary.
(d) [2] The epithelial cells of the small intestine have many microvilli.

State the role of the microvilli.
(e) [3] Lactobacillus is a type of bacterium. A study was carried out to investigate the ability of Lactobacillus to attach to the epithelial cells that form the lining of the small intestine.

Researchers added Lactobacillus bacteria to epithelial cells that had been grown in Petri dishes.

Every 18 minutes, the researchers estimated the average number of bacteria that were attached to the epithelial cells in the Petri dishes.

The results are shown in Fig. 1.

Calculate the percentage increase in the average number of bacteria attached to epithelial cells from 36 minutes to 90 minutes.

average number of bacteria at 36 minutes ..................

average number of bacteria at 90 minutes ..................

Give your answer to the nearest whole number.

Space for working.
-- mark scheme --
(a)(i) [2] provides, suitable / optimum, pH for (correct named) enzyme action ; / activates, enzyme / pepsin | kills / AW, bacteria / viruses / pathogens / microbes ; / AVP
(a)(ii) [2] (catalyses) breaks down / (chemically) digests, protein | to amino acids
(b) [2] movement of digested food molecules into cells | food molecules become part of cells
(c) [2] (stem cells) divide by mitosis ; / form (named) specialised cells (in stomach) | to replace cells (in the lining of stomach) ; / idea that cells are worn away from the surface of the stomach ; / for repair of any damage to tissues
(d) [2] increase / large, (surface) area | for absorption (of named substances) / described ; / AVP
(e) [3] B1: correct readings from graph: 54 (bacteria) at 36 minutes and 124 (bacteria) at 90 minutes | C1: correct calculation of percentage increase: (124 - 54) / 54 x 100 = 70 / 54 x 100 = 129.6(3); ecf from wrong readings | A1: 130 (%) correctly rounded to the nearest whole number; ecf from wrong readings; correct answer of 130 scores 3 marks
```
changed: time interval 15 minutes -> 18 minutes; start time for calculation 45 minutes -> 36 minutes; end time for calculation 75 minutes -> 90 minutes; all graph points changed (readings now 54 and 124 bacteria); answer 54% -> 130%
notes: check: Fig. 1 description says 'line: none' (crosses not joined), unlike the original's joined line; also the original says Fig. 3.1 in the text and the variant says Fig. 1 (fine).; check: the mark scheme was corrected after review ((e) (124 - 54) / 54 x 100 = 129.6 is wrong: 70/54 x 100 = 129.63, which is correct to 130, so this is fine; however the...)
**Variant 2: OK** (solver: agree, blind score 13/13)
**Rewritten**
```
Cells in the lining of the stomach secrete gastric juice, which contains hydrochloric acid and pepsin.
[figure] graph, x: time / minutes (0 to 150), y: average number of bacteria attached to epithelial cells (0 to 140), crosses at (0, 0); (20, 18); (40, 46); (60, 74); (80
(a)(i) [2] State two roles of hydrochloric acid in the stomach.
(a)(ii) [2] Describe the function of pepsin.
(b) [2] Define the term assimilation.
(c) [2] There are stem cells in the epithelial tissue that forms the lining of the stomach.

Explain why these stem cells are necessary.
(d) [2] The epithelial cells of the small intestine have many microvilli.

State the role of the microvilli.
(e) [3] Lactobacillus is a type of bacterium. A study was carried out to investigate the ability of Lactobacillus to attach to the epithelial cells that form the lining of the small intestine.

Researchers added Lactobacillus bacteria to epithelial cells that had been grown in Petri dishes.

Every 20 minutes, the researchers estimated the average number of bacteria that were attached to the epithelial cells in the Petri dishes.

The results are shown in Fig. 1.

Calculate the percentage increase in the average number of bacteria attached to epithelial cells from 40 minutes to 100 minutes.

average number of bacteria at 40 minutes ..................

average number of bacteria at 100 minutes ..................

Give your answer to the nearest whole number.

Space for working.
-- mark scheme --
(a)(i) [2] provides, suitable / optimum, pH for (correct named) enzyme action ; / activates, enzyme / pepsin | kills / AW, bacteria / viruses / pathogens / microbes ; / AVP
(a)(ii) [2] (catalyses) breaks down / (chemically) digests, protein | to amino acids
(b) [2] movement of digested food molecules into cells | food molecules become part of cells
(c) [2] (stem cells) divide by mitosis ; / form (named) specialised cells (in stomach) | to replace cells (in the lining of stomach) ; / idea that cells are worn away from the surface of the stomach ; / for repair of any damage to tissues
(d) [2] increase / large, (surface) area | for absorption (of named substances) / described ; / AVP
(e) [3] B1: correct readings (46 at 40 minutes and 116 at 100 minutes) | C1: correct calculation (116 - 46) / 46 x 100 = 152.2 | A1: 152 (%) correctly rounded to a whole number; ecf from wrong readings
```
changed: time interval 15 minutes -> 20 minutes; start time for calculation 45 minutes -> 40 minutes; end time for calculation 75 minutes -> 100 minutes; all graph points changed (readings now 46 and 116 bacteria); answer 54% -> 152%
notes: check: Crosses are not joined by a line, unlike the original; the answer is 152.2 so the numbers are less tidy but the same method applies.

### numbers p4-238 (applicable: True, control right: True, 8 calls, $0.530)
**Original**
```
Glasshouses are designed to maximise crop plant yield.
type of lamp | electrical energy used by the lamp / J per s | light intensity output / arbitrary units | notes
sodium | 1041 | 1767 | releases lots of heat; best when used in addition to sunlight
LED | 423 | 378 | releases very little heat; can be used as an alternative to sunlight
metal halide | 651 | 817 | releases some heat; can be used as an alternative to sunlight
fluorescent | 394 | 374 | releases some heat; best when used in addition to sunlight
(a)(i) [3] Explain why carbon dioxide enrichment is used in many glasshouses to increase crop plant yield.
(a)(ii) [1] Suggest how the carbon dioxide concentration in a glasshouse can be enriched.
(a)(iii) [2] Outline how carbon dioxide in a glasshouse moves into leaves.
(b) [0] Additional lighting is often installed in glasshouses in countries with temperate climates.

Table 5.1 summarises some of the factors that are considered by plant growers when choosing the type of lamps to install in a glasshouse.
(b)(i) [2] Calculate the percentage increase in the energy used by the metal halide lamp compared to the energy used by the fluorescent lamp.

Give your answer to two significant figures.

Space for working.
(b)(ii) [1] State which type of lamp has the highest light intensity output per unit of electrical energy used.
(b)(iii) [3] Some types of lamp release a lot of heat.

Explain the possible effects of excessive heat on the plants in a glasshouse.
-- mark scheme --
(a)(i) [3] carbon dioxide is needed for photosynthesis ; | (atmospheric) carbon dioxide concentration is a limiting factor / AW ; | glucose is, a product of photosynthesis / needed for growth ;
(a)(ii) [1] (named fossil fuel) burners / carbon dioxide gas cylinders / AVP ;
(a)(iii) [2] diffusion / high concentration to low concentration ; | through stomata / ref. to guard cells ;
(b)(i) [2] 65(%) ;; | MP1 correct calculation e.g. (651 – 394) ÷ 394 = 65.228 to any number of significant figures | MP2 correct rounding to two significant figures | ecf MP2 from incorrect MP1
(b)(ii) [1] sodium ;
(b)(iii) [3] any three from: | enzymes are involved (in, photosynthesis / respiration) ; | (too much heat) can, denature enzyme / change shape of active site ; | correct ref. to, transpiration / described / water vapour loss ; | (more likely to) wilt ; | decrease in yield / death ; | AVP ;
```
**Variant 1: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Glasshouses are designed to maximise crop plant yield.
type of lamp | electrical energy used by the lamp / J per s | light intensity output / arbitrary units | notes
sodium | 1507 | 2489 | releases lots of heat; best when used in addition to sunlight
LED | 206 | 239 | releases very little heat; can be used as an alternative to sunlight
metal halide | 370 | 480 | releases some heat; can be used as an alternative to sunlight
fluorescent | 170 | 160 | releases some heat; best when used in addition to sunlight
(a)(i) [3] Explain why carbon dioxide enrichment is used in many glasshouses to increase crop plant yield.
(a)(ii) [1] Suggest how the carbon dioxide concentration in a glasshouse can be enriched.
(a)(iii) [2] Outline how carbon dioxide in a glasshouse moves into leaves.
(b) [0] Additional lighting is often installed in glasshouses in countries with temperate climates.

Table 1 summarises some of the factors that are considered by plant growers when choosing the type of lamps to install in a glasshouse.
(b)(i) [2] Calculate the percentage increase in the energy used by the metal halide lamp compared to the energy used by the fluorescent lamp.

Give your answer to two significant figures.

Space for working.
(b)(ii) [1] State which type of lamp has the highest light intensity output per unit of electrical energy used.
(b)(iii) [3] Some types of lamp release a lot of heat.

Explain the possible effects of excessive heat on the plants in a glasshouse.
-- mark scheme --
(a)(i) [3] carbon dioxide is needed for photosynthesis ; | (atmospheric) carbon dioxide concentration is a limiting factor / AW ; | glucose is, a product of photosynthesis / needed for growth ;
(a)(ii) [1] (named fossil fuel) burners / carbon dioxide gas cylinders / AVP ;
(a)(iii) [2] diffusion / high concentration to low concentration ; | through stomata / ref. to guard cells ;
(b) [0] 
(b)(i) [2] MP1 correct calculation e.g. (370 – 170) ÷ 170 = 117.647 to any number of significant figures ; | MP2 correct rounding to two significant figures = 120 (%) ; ecf MP2 from incorrect MP1
(b)(ii) [1] sodium ;
(b)(iii) [3] enzymes are involved (in, photosynthesis / respiration) ; (too much heat) can, denature enzyme / change shape of active site ; | correct ref. to, transpiration / water vapour loss ; (more likely to) wilt ; | decrease in yield / death ; AVP ;
```
changed: sodium energy 1041 -> 1507 J per s; sodium intensity 1767 -> 2489; LED energy 423 -> 206 J per s; LED intensity 378 -> 239; metal halide energy 651 -> 370 J per s; metal halide intensity 817 -> 480 (suggested 1007 would have made metal halide the highest ratio); fluorescent energy 394 -> 170 J per s; fluorescent intensity 374 -> 160 (keeps sodium as the highest intensity per energy); (b)(i) answer 65% -> 120% (117.6 before rounding); (b)(ii) answer remains sodium (2489/1507 = 1.65 is highest)
notes: check: Mark scheme for (b)(iii) loses 'any three from' wording and has a stray empty (b) [0] entry; otherwise same structure.
**Variant 2: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Glasshouses are designed to maximise crop plant yield.
type of lamp | electrical energy used by the lamp / J per s | light intensity output / arbitrary units | notes
sodium | 1230 | 2150 | releases lots of heat; best when used in addition to sunlight
LED | 499 | 294 | releases very little heat; can be used as an alternative to sunlight
metal halide | 854 | 1133 | releases some heat; can be used as an alternative to sunlight
fluorescent | 563 | 532 | releases some heat; best when used in addition to sunlight
(a)(i) [3] Explain why carbon dioxide enrichment is used in many glasshouses to increase crop plant yield.
(a)(ii) [1] Suggest how the carbon dioxide concentration in a glasshouse can be enriched.
(a)(iii) [2] Outline how carbon dioxide in a glasshouse moves into leaves.
(b) [0] Additional lighting is often installed in glasshouses in countries with temperate climates.

Table 1 summarises some of the factors that are considered by plant growers when choosing the type of lamps to install in a glasshouse.
(b)(i) [2] Calculate the percentage increase in the energy used by the metal halide lamp compared to the energy used by the fluorescent lamp.

Give your answer to two significant figures.

Space for working.
(b)(ii) [1] State which type of lamp has the highest light intensity output per unit of electrical energy used.
(b)(iii) [3] Some types of lamp release a lot of heat.

Explain the possible effects of excessive heat on the plants in a glasshouse.
-- mark scheme --
(a)(i) [3] carbon dioxide is needed for photosynthesis ; | (atmospheric) carbon dioxide concentration is a limiting factor / AW ; | glucose is, a product of photosynthesis / needed for growth ;
(a)(ii) [1] (named fossil fuel) burners / carbon dioxide gas cylinders / AVP ;
(a)(iii) [2] diffusion / high concentration to low concentration ; | through stomata / ref. to guard cells ;
(b) [0] 
(b)(i) [2] correct calculation of the percentage increase, e.g. (854 – 563) ÷ 563 × 100 = 51.69 (%) (51.687 to any number of significant figures) ; | correct rounding to two significant figures = 52 (%) ; ecf from an incorrect first step
(b)(ii) [1] sodium ;
(b)(iii) [3] enzymes are involved (in, photosynthesis / respiration) ; (too much heat) can, denature enzyme / change shape of active site ; | correct ref. to, transpiration / water vapour loss ; (more likely to) wilt ; | decrease in yield / death ; AVP ;
```
changed: sodium energy 1041 -> 1230 J per s; sodium intensity 1767 -> 2150; LED energy 423 -> 499 J per s; LED intensity 378 -> 294; metal halide energy 651 -> 854 J per s; metal halide intensity 817 -> 1133; fluorescent energy 394 -> 563 J per s; fluorescent intensity 374 -> 532; (b)(i) answer 65% -> 52% (51.7 before rounding); (b)(ii) answer remains sodium (2150/1230 = 1.75 is highest; suggested sodium values would have made sodium use less energy than the LED)
notes: check: Mark scheme for (b)(iii) loses 'any three from' wording and has a stray empty (b) [0] entry; otherwise same structure.; check: the mark scheme was corrected after review ((b)(ii) says 'sodium', but per unit energy: sodium 2150/1230 = 1.75, metal halide 1133/854 = 1.33, LED 294/499 = 0.59...)

### numbers p4-243 (applicable: True, control right: False, 6 calls, $0.268)
**Original**
```
country | hectares of forest per 1000 hectares of land |  | 
 | 1990 | 2000 | 2005
Cameroon | 25 | 22 | 21
Tanzania | 41 | 37 | 35
Nigeria | 17 | 13 | 11
Zambia | 49 | 45 | 43
Zimbabwe | 22 | 19 | 18
(a) [2] Water is one requirement for photosynthesis.

State two other requirements needed by plants to carry out photosynthesis.
1
2
(b) [2] Table 4.1 shows the number of hectares of forested area in some countries in Africa in the years 1990, 2000 and 2005.

Calculate the percentage loss of forested area in Nigeria between 2000 and 2005.

Show your working and give your answer to the nearest whole number.
%
(c) [0] Some forested areas are cleared to provide land to grow crop plants. Deforestation reduces the local rainfall and the concentration of water vapour in the air.
(c)(i) [3] Describe and explain how a reduced concentration of water vapour in the air would increase the movement of water through crop plants.
(c)(ii) [3] Describe how water moves from the soil into the roots of crop plants.
(d) [4] Describe the consequences of deforestation on the animals that live in forests.
-- mark scheme --
(a) [2] carbon dioxide ; | light energy ; | chlorophyll ;
(b) [2] (2 ÷ 13) × 100 ; | 15(%) ;
(c)(i) [3] increased rate of transpiration ; | greater concentration of water vapour inside the leaf than outside ; | more water vapour diffuses out of the leaf ; | through stomata ; | more water is drawn up through xylem / transpiration pull ;
(c)(ii) [3] by osmosis ; | the soil has a higher water potential than the root cells ; | water moves from an area of higher water potential to lower water potential ; (A down a water potential gradient) | across a partially permeable membrane ; | ref to root hair cell ;
(d) [4] 1 loss of habitat ; | 2 population decrease / migration ; | 3 extinction / endangerment, of species ; | 4 loss of biodiversity ; | 5 less food ; | 6 disruption of, food chains / food webs ;
```
**Variant 1: OK** (solver: uncertain, blind score 14/14)
**Rewritten**
```
Table 1 shows the number of hectares of forested area per 1000 hectares of land in some countries in Africa in the years 1990, 2000 and 2005.
country | 1990 | 2000 | 2005
Cameroon | 37 | 30 | 17
Tanzania | 51 | 16 | 46
Nigeria | 14 | 19 | 6
Zambia | 39 | 64 | 27
Zimbabwe | 22 | 13 | 13
(a) [2] Water is one requirement for photosynthesis.

State two other requirements needed by plants to carry out photosynthesis.
1
2
(b) [2] Table 1 shows the number of hectares of forested area per 1000 hectares of land in some countries in Africa in the years 1990, 2000 and 2005.

Calculate the percentage loss of forested area in Nigeria between 2000 and 2005.

Show your working and give your answer to the nearest whole number.
(c) [0] Some forested areas are cleared to provide land to grow crop plants. Deforestation reduces the local rainfall and the concentration of water vapour in the air.
(c)(i) [3] Describe and explain how a reduced concentration of water vapour in the air would increase the movement of water through crop plants.
(c)(ii) [3] Describe how water moves from the soil into the roots of crop plants.
(d) [4] Describe the consequences of deforestation on the animals that live in forests.
-- mark scheme --
(a) [2] carbon dioxide ; | light energy / chlorophyll ; (any two different requirements from carbon dioxide, light energy, chlorophyll, one mark each; the first mark point is for any one and the second for any other)
(b) [2] (13 ÷ 19) × 100 ; | 68(%) ; (68.4 rounded)
(c) [0] 
(c)(i) [3] increased rate of transpiration ; | greater concentration of water vapour inside the leaf than outside / steeper concentration gradient ; more water vapour diffuses out of the leaf through stomata ; | more water is drawn up through xylem / transpiration pull ;
(c)(ii) [3] by osmosis ; | soil has a higher water potential than the root cells / water moves from higher water potential to lower water potential (accept down a water potential gradient) ; | across a partially permeable membrane / through root hair cells ;
(d) [4] loss of habitat ; | population decrease / migration ; | extinction / endangerment of species ; | loss of biodiversity / less food / disruption of food chains or food webs ; (any four different points, one mark each)
```
changed: Table 1 values changed (all 15 entries); year headings kept; Nigeria 2000: 13 -> 19; 2005: 11 -> 6; Percentage loss recalculated: 15% -> 68% (13/19 x 100)
notes: check: Nigeria values changed to 19 (2000) and 6 (2005), so the loss is a bigger percentage. The table also has odd non-monotonic data for other countries (e.g. Tanzania 51, 16, 46), which is unrealistic...
**Variant 2: OK** (solver: uncertain, blind score 14/14)
**Rewritten**
```
Table 1 shows the number of hectares of forested area per 1000 hectares of land in some countries in Africa in the years 1990, 2000 and 2005.
country | 1990 | 2000 | 2005
Cameroon | 16 | 25 | 25
Tanzania | 23 | 48 | 28
Nigeria | 9 | 20 | 9
Zambia | 63 | 71 | 56
Zimbabwe | 27 | 27 | 13
(a) [2] Water is one requirement for photosynthesis.

State two other requirements needed by plants to carry out photosynthesis.
1
2
(b) [2] Table 1 shows the number of hectares of forested area per 1000 hectares of land in some countries in Africa in the years 1990, 2000 and 2005.

Calculate the percentage loss of forested area in Nigeria between 2000 and 2005.

Show your working and give your answer to the nearest whole number.
(c) [0] Some forested areas are cleared to provide land to grow crop plants. Deforestation reduces the local rainfall and the concentration of water vapour in the air.
(c)(i) [3] Describe and explain how a reduced concentration of water vapour in the air would increase the movement of water through crop plants.
(c)(ii) [3] Describe how water moves from the soil into the roots of crop plants.
(d) [4] Describe the consequences of deforestation on the animals that live in forests.
-- mark scheme --
(a) [2] carbon dioxide ; | light energy / chlorophyll ; (any two different requirements from carbon dioxide, light energy, chlorophyll, one mark each; the first mark point is for any one and the second for any other)
(b) [2] (11 ÷ 20) × 100 ; | 55(%) ;
(c) [0] 
(c)(i) [3] increased rate of transpiration ; | greater concentration of water vapour inside the leaf than outside / steeper concentration gradient ; more water vapour diffuses out of the leaf through stomata ; | more water is drawn up through xylem / transpiration pull ;
(c)(ii) [3] by osmosis ; | soil has a higher water potential than the root cells / water moves from higher water potential to lower water potential (accept down a water potential gradient) ; | across a partially permeable membrane / through root hair cells ;
(d) [4] loss of habitat ; | population decrease / migration ; | extinction / endangerment of species ; | loss of biodiversity / less food / disruption of food chains or food webs ; (any four different points, one mark each)
```
changed: Table 1 values changed (all 15 entries); year headings kept; Nigeria 2000: 13 -> 20; 2005: 11 -> 9; Percentage loss recalculated: 15% -> 55% (11/20 x 100)
notes: check: Nigeria 2000 = 20 and 2005 = 9 give a loss of 11 hectares. The percentage calculation is the same type as the original, with similar difficulty.

### numbers p4-264 (applicable: True, control right: True, 9 calls, $0.496)
**Original**
```
mass of one seed / g | percentage oil content | percentage protein content
1.96 | 71 | 11
[figure] Line graph. x-axis: year, from 1650 to 2050 (labelled 1650, 1750, 1850, 1950, 2050). y-axis: percentage of land covered by forest, from 10 to 30 (labelled every
(a) [0] Fig. 6.1 shows the percentage of land covered by forest in a country from 1660 until 2000.
(a)(i) [1] Using the information in Fig. 6.1, state which 10-year period had the highest increase in the percentage of land covered by forest.
(a)(ii) [3] Outline how human activities could cause the change in the percentage of land covered by forest from 1660 to 1800 shown in Fig. 6.1.
(b) [0] It is estimated that 40% of plant species are at risk of extinction.

Seed banks can store seeds from many species for a long time.

Table 6.1 shows some information about one plant species that is stored in a seed bank.
(b)(i) [1] Using the data shown in Table 6.1, calculate the mass of protein in one seed.
(b)(ii) [2] Suggest why many plants can easily be conserved using seed banks.
(b)(iii) [5] Describe why conservation projects such as seed banks are important.
-- mark scheme --
(a)(i) [1] 1950s | A 1950 to 1959 / 1960
(a)(ii) [3] any three from: | pollution | climate change | land for housing / crop plantation / livestock / agriculture (two marks possible) | logging for, firewood / paper / timber / charcoal / fuel | for mining / extracting raw materials | AVP (e.g. forest fires)
(b)(i) [1] 0.2156 (g) | A 0.21 / 0.22 / 0.216
(b)(ii) [2] any two from: | seeds are, small / AW | seeds are easy to collect / AW | some plants produce many seeds | seeds can, be dormant / have low metabolism / AW | seeds do not need (much) maintenance / AW
(b)(iii) [5] any five from: | maintaining / increasing biodiversity | reduce (plant) extinction | preventing loss of animal species that depend on plant species | (moral) responsibility to save other species | protect / maintain, (vulnerable / AW) ecosystems | by supporting recycling of nutrients | by supporting flow of energy in, food chains / food webs | possible fuels | possible genes | possible drug sources | possible crop plants / selective breeding | allows for future research | AVP (two marks possible) e.g. prevent flooding / protect livelihood / ecotourism / named conservation project and advantage
```
**Variant 1: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Fig. 1 shows the percentage of land covered by forest in a country from 1700 until 2010.
mass of one seed / g | percentage oil content | percentage protein content
2.40 | 48 | 15
[figure] graph, x: year (0 to 2050), y: percentage of land covered by forest / % (0 to 30), crosses at (1700, 25); (1730, 21); (1780, 17.5); (1820, 14); (1850, 13.5); (1
(a) [0] Fig. 1 shows the percentage of land covered by forest in a country from 1700 until 2010.
(a)(i) [1] Using the information in Fig. 1, state which 10-year period had the highest increase in the percentage of land covered by forest.
(a)(ii) [3] Outline how human activities could cause the change in the percentage of land covered by forest from 1700 to 1820 shown in Fig. 1.
(b) [0] It is estimated that 58% of plant species are at risk of extinction. Seed banks can store seeds from many species for a long time. Table 1 shows some information about one plant species that is stored in a seed bank.
(b)(i) [1] Using the data shown in Table 1, calculate the mass of protein in one seed.
(b)(ii) [2] Suggest why many plants can easily be conserved using seed banks.
(b)(iii) [5] Describe why conservation projects such as seed banks are important.
-- mark scheme --
(a) [0] 
(a)(i) [1] 1980s / A 1980 to 1989 / 1980 to 1990
(a)(ii) [3] any three from: pollution / climate change / land for housing / crop plantation | livestock / agriculture (two marks possible); logging for firewood / paper / timber / charcoal / fuel | for mining / extracting raw materials / AVP (e.g. forest fires)
(b) [0] 
(b)(i) [1] 0.36 (g)
(b)(ii) [2] any two from: seeds are small / AW; seeds are easy to collect / AW; some plants produce many seeds | seeds can be dormant / have low metabolism / AW; seeds do not need (much) maintenance / AW
(b)(iii) [5] any five from: maintaining / increasing biodiversity | reduce (plant) extinction | preventing loss of animal species that depend on plant species | (moral) responsibility to save other species; protect / maintain (vulnerable) ecosystems; supporting recycling of nutrients / flow of energy in food chains / food webs | possible fuels / genes / drug sources / crop plants; selective breeding; allows for future research; AVP (two marks possible) e.g. prevent flooding / protect livelihood / ecotourism / named conservation project and advantage
```
changed: seed mass 1.96 g -> 2.40 g; oil content 71% -> 48% (93% would exceed 100% with protein); protein content 11% -> 15%; graph start year 1660 -> 1700; graph end year 2000 -> 2010; end of decline 1800 -> 1820; species at risk 40% -> 58%; steepest increase 1950s -> 1980s; protein mass 0.2156 g -> 0.36 g
notes: check: Variant 1's data show the largest 10-year rise between 1980 and 1990, which is a clear single answer. The original had a steep jump around 1955-1960.; check: the mark scheme was corrected after review ((b)(i) 2.40 × 15/100 = 0.36 g, which is correct. In (a)(i), the 1980s answer is correct because the rise from 23.5 to...)
**Variant 2: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Fig. 1 shows the percentage of land covered by forest in a country from 1680 until 2020.
mass of one seed / g | percentage oil content | percentage protein content
3.20 | 50 | 5
[figure] graph, x: year (0 to 2050), y: percentage of land covered by forest / % (0 to 30), crosses at (1680, 23); (1710, 20); (1750, 17); (1790, 14); (1830, 13); (1870,
(a) [0] Fig. 1 shows the percentage of land covered by forest in a country from 1680 until 2020.
(a)(i) [1] Using the information in Fig. 1, state which 10-year period had the highest increase in the percentage of land covered by forest.
(a)(ii) [3] Outline how human activities could cause the change in the percentage of land covered by forest from 1680 to 1790 shown in Fig. 1.
(b) [0] It is estimated that 55% of plant species are at risk of extinction. Seed banks can store seeds from many species for a long time. Table 1 shows some information about one plant species that is stored in a seed bank.
(b)(i) [1] Using the data shown in Table 1, calculate the mass of protein in one seed.
(b)(ii) [2] Suggest why many plants can easily be conserved using seed banks.
(b)(iii) [5] Describe why conservation projects such as seed banks are important.
-- mark scheme --
(a) [0] 
(a)(i) [1] 1970s / A 1970 to 1979 / 1970 to 1980
(a)(ii) [3] any three from: pollution / climate change / land for housing / crop plantation | livestock / agriculture (two marks possible); logging for firewood / paper / timber / charcoal / fuel | for mining / extracting raw materials / AVP (e.g. forest fires)
(b) [0] 
(b)(i) [1] 0.16 (g) (3.20 × 5/100 = 0.16; accept 0.160)
(b)(ii) [2] any two from: seeds are small / AW; seeds are easy to collect / AW; some plants produce many seeds | seeds can be dormant / have low metabolism / AW; seeds do not need (much) maintenance / AW
(b)(iii) [5] any five from: maintaining / increasing biodiversity | reduce (plant) extinction | preventing loss of animal species that depend on plant species | (moral) responsibility to save other species; protect / maintain (vulnerable) ecosystems; supporting recycling of nutrients / flow of energy in food chains / food webs | possible fuels / genes / drug sources / crop plants; selective breeding; allows for future research; AVP (two marks possible) e.g. prevent flooding / protect livelihood / ecotourism / named conservation project and advantage
```
changed: seed mass 1.96 g -> 3.20 g; oil content 71% -> 50%; protein content 11% -> 5%; graph start year 1660 -> 1680; graph end year 2000 -> 2020; end of decline 1800 -> 1790; species at risk 40% -> 55%; steepest increase 1950s -> 1970s; protein mass 0.2156 g -> 0.16 g
notes: check: The steepest rise in Variant 2 is between 1970 and 1980 (21.5 to 25.5), so the answer is clear. Part (b)(i) uses a protein percentage of 5, which gives an easier calculation, but it is the same...; check: the mark scheme was corrected after review ((b)(i) 3.20 × 5/100 = 0.16 g, which is correct. No error found.)

### numbers p4-289 (applicable: True, control right: True, 11 calls, $0.602)
**Original**
```
[figure] Line graph. x-axis: time / hours, 0 to 50 (labelled every 5 hours). y-axis: number of bacteria / million cells per cm3, 0 to 11. The line starts at about 0.9 at
(a) [2] State two cell structures found in both animal and bacterial cells.
(b) [3] State why bacteria are useful in biotechnology.
(c) [0] Genetically modified bacteria were grown in a fermenter. The number of bacteria was measured, and the data are shown in Fig. 5.1.
(c)(i) [1] On Fig. 5.1, draw an X to identify the lag phase.
(c)(ii) [1] On Fig. 5.1, draw a Y to show where the birth rate is equal to the death rate.
(c)(iii) [1] Calculate how long it takes for the number of bacteria to reduce by half after the bacteria have been in the fermenter for 24 hours.
(c)(iv) [3] Describe and explain the change in bacterial population size from 24 hours to 50 hours shown in Fig. 5.1.
(c)(v) [3] The fermenter is kept at the optimum temperature for the bacteria.

Explain why this is important for enzyme function.
(c)(vi) [1] State why the bacteria are grown in a liquid that contains amino acids.
-- mark scheme --
(a) [2] any two from: cell membrane; cytoplasm; ribosomes; DNA;
(b) [3] any three from: | 1 rapid reproduction rate / AW; | 2 reproduce asexually / offspring are genetically identical; | 3 small / do not need much space; | 4 simple requirements to, grow / keep / AW; | 5 ability to make complex molecules; | 6 few / no, ethical concerns; | 7 presence of plasmids; | 8 same, genetic code / type of DNA / AW, as other organisms; | 9 AVP; | Guidance: e.g. great, variety / diversity, of bacteria that are (or could be) useful in biotechnology / haploid
(c)(i) [1] X placed in lag phase; (between 0-8 hours)
(c)(ii) [1] Y placed in stationary phase; (between 18-24 hours)
(c)(iii) [1] 12 (hours);
(c)(iv) [3] any three from: | 1 death phase OR death rate above birth rate OR (bacterial population) is decreasing; | 2 limited / lack, of (named) resources / nutrients / space; | 3 increased competition (for resources / nutrients / space); | 4 build-up / high concentration, of (named) waste / toxins; | 5 build-up of pressure / increase in temperature (above optimum); | 6 appropriate use / description, of data;
(c)(v) [3] any three from: | 1 sufficient kinetic energy (at optimum temperature); | 2 for many collisions between enzyme and substrate / many enzyme-substrate complexes form; | 3 to maximise, rate of reaction / enzyme activity (at optimum temperature); | 4 to prevent, enzymes / active site, from denaturing (at higher temperatures); | 5 so that the active site does not change shape (at optimum temperature); | 6 active site fits / is complementary to, substrate / reactants (at optimum temperature);
(c)(vi) [1] any one from: (amino acids are used) to make, proteins / enzymes / nucleic acids / AW; quicker / efficient, absorption; amino acids are, soluble / dissolved;
```
**Variant 1: OK** (solver: agree, blind score 15/15)
**Rewritten**
```
[figure] graph, x: time / hours (0 to 70), y: number of bacteria / million cells per cm^{3} (0 to 11), crosses at (0, 0.9); (2, 1); (3, 1.3); (4, 3); (5, 6.5); (6, 9); (
(a) [2] State two cell structures found in both animal and bacterial cells.
(b) [3] State why bacteria are useful in biotechnology.
(c) [0] Genetically modified bacteria were grown in a fermenter. The number of bacteria was measured, and the data are shown in Fig. 1.
(c)(i) [1] On Fig. 1, draw an X to identify the lag phase.
(c)(ii) [1] On Fig. 1, draw a Y to show where the birth rate is equal to the death rate.
(c)(iii) [1] Calculate how long it takes for the number of bacteria to reduce by half after the bacteria have been in the fermenter for 11 hours.
(c)(iv) [3] Describe and explain the change in bacterial population size from 11 hours to 65 hours shown in Fig. 1.
(c)(v) [3] The fermenter is kept at the optimum temperature for the bacteria.

Explain why this is important for enzyme function.
(c)(vi) [1] State why the bacteria are grown in a liquid that contains amino acids.
-- mark scheme --
(a) [2] B1 any one from: cell membrane; cytoplasm; ribosomes; DNA | B1 a second, different structure from the same list
(b) [3] B1 any one from: rapid reproduction rate / AW; reproduce asexually / offspring genetically identical; small / do not need much space | B1 a second, different point from: simple requirements to grow / keep / AW; ability to make complex molecules; few / no ethical concerns | B1 a third, different point from: presence of plasmids; same genetic code / type of DNA / AW, as other organisms; AVP e.g. great variety / diversity of useful bacteria
(c) [0] 
(c)(i) [1] B1 X placed in lag phase (between 0 and 3 hours)
(c)(ii) [1] B1 Y placed in stationary phase (between 8 and 11 hours)
(c)(iii) [1] B1 20 (hours): population at 11 hours = 10 million cells per cm^3, half = 5 million, reached at 31 hours, so 31 - 11 = 20 hours
(c)(iv) [3] B1 death phase OR death rate above birth rate OR (bacterial population) is decreasing | B1 any one explanation from: limited / lack of (named) resources / nutrients / space; increased competition; build-up / high concentration of (named) waste / toxins; build-up of pressure / increase in temperature (above optimum) | B1 appropriate use / description of data e.g. falls from 10 to 0.1 million cells per cm^{3} / halves by 31 hours
(c)(v) [3] B1 any one from: sufficient kinetic energy; many collisions between enzyme and substrate / many enzyme-substrate complexes form | B1 to maximise rate of reaction / enzyme activity | B1 any one from: to prevent enzymes / active site denaturing (at higher temperatures); active site does not change shape; active site fits / is complementary to substrate
(c)(vi) [1] B1 any one from: (amino acids are used) to make proteins / enzymes / nucleic acids / AW; quicker / efficient absorption; amino acids are soluble / dissolved
```
changed: time at end of stationary phase 24 hours -> 11 hours; end of observation period 50 hours -> 65 hours; graph redrawn: lag phase to 3 hours, stationary phase 8 to 11 hours, population halves at 31 hours, x axis to 70 hours; answer to (c)(iii) 12 hours -> 20 hours
notes: check: Figure is compressed over 0-70 hours with a shorter lag phase, but all parts test the same skills. The graph description is a list of points rather than a stated stationary phase; the plateau runs...; check: the mark scheme was corrected after review ((c)(iii) '20 (hours)' is wrong. At 11 hours the population is 10, so half is 5, reached at 31 hours, so the answer...); check: the mark scheme was corrected after review ((c)(iii) The scheme says 5 million is reached at 31 hours, so 31 - 11 = 20 hours. This matches the data points (31, 5)...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no actual error: the plateau at 10 million runs from 8 to 11 hours so Y is correctly placed there, half of 10 million is...)
**Variant 2: OK** (solver: agree, blind score 15/15)
**Rewritten**
```
[figure] graph, x: time / hours (0 to 60), y: number of bacteria / million cells per cm^{3} (0 to 11), crosses at (0, 0.9); (6, 1); (8, 1.3); (10, 3); (12, 6.5); (14, 9)
(a) [2] State two cell structures found in both animal and bacterial cells.
(b) [3] State why bacteria are useful in biotechnology.
(c) [0] Genetically modified bacteria were grown in a fermenter. The number of bacteria was measured, and the data are shown in Fig. 1.
(c)(i) [1] On Fig. 1, draw an X to identify the lag phase.
(c)(ii) [1] On Fig. 1, draw a Y to show where the birth rate is equal to the death rate.
(c)(iii) [1] Calculate how long it takes for the number of bacteria to reduce by half after the bacteria have been in the fermenter for 38 hours.
(c)(iv) [3] Describe and explain the change in bacterial population size from 38 hours to 59 hours shown in Fig. 1.
(c)(v) [3] The fermenter is kept at the optimum temperature for the bacteria.

Explain why this is important for enzyme function.
(c)(vi) [1] State why the bacteria are grown in a liquid that contains amino acids.
-- mark scheme --
(a) [2] B1 any one from: cell membrane; cytoplasm; ribosomes; DNA | B1 a second, different structure from the same list
(b) [3] B1 any one from: rapid reproduction rate / AW; reproduce asexually / offspring genetically identical; small / do not need much space | B1 a second, different point from: simple requirements to grow / keep / AW; ability to make complex molecules; few / no ethical concerns | B1 a third, different point from: presence of plasmids; same genetic code / type of DNA / AW, as other organisms; AVP e.g. great variety / diversity of useful bacteria
(c) [0] 
(c)(i) [1] B1 X placed in lag phase (between 0 and 8 hours)
(c)(ii) [1] B1 Y placed in stationary phase (between 18 and 38 hours)
(c)(iii) [1] B1 8 (hours)
(c)(iv) [3] B1 death phase OR death rate above birth rate OR (bacterial population) is decreasing | B1 any one explanation from: limited / lack of (named) resources / nutrients / space; increased competition; build-up / high concentration of (named) waste / toxins; build-up of pressure / increase in temperature (above optimum) | B1 appropriate use / description of data e.g. falls from 10 to 0.2 million cells per cm^{3} / halves by 46 hours
(c)(v) [3] B1 any one from: sufficient kinetic energy; many collisions between enzyme and substrate / many enzyme-substrate complexes form | B1 to maximise rate of reaction / enzyme activity | B1 any one from: to prevent enzymes / active site denaturing (at higher temperatures); active site does not change shape; active site fits / is complementary to substrate
(c)(vi) [1] B1 any one from: (amino acids are used) to make proteins / enzymes / nucleic acids / AW; quicker / efficient absorption; amino acids are soluble / dissolved
```
changed: time at end of stationary phase 24 hours -> 38 hours; end of observation period 50 hours -> 59 hours; graph redrawn: stationary phase 18 to 38 hours, population halves at 46 hours, x axis to 60 hours; answer to (c)(iii) 12 hours -> 8 hours
notes: check: Same structure as the original with rescaled times; the stationary phase is longer (18-38 hours).

### numbers p4-309 (applicable: True, control right: True, 8 calls, $0.542)
**Original**
```
Fig. 3.1 shows the estimated growth of the global human population between the 1860s and 2010s.

It also shows the estimated number of people that were affected by famines between these dates.
[figure] Combined bar chart and line graph. X-axis: time / decade, from 1860s to 2010s (1860s, 1870s, 1880s, 1890s, 1900s, 1910s, 1920s, 1930s, 1940s, 1950s, 1960s, 1970
(a)(i) [1] State the final size of the estimated global human population shown in the 2010s in Fig. 3.1.
(a)(ii) [2] Using the information in Fig. 3.1, calculate the percentage of the estimated global human population that was affected by famine during the 1860s.

Give your answer to one significant figure.
(b) [0] An increase in the size of the human population can cause famine.
(b)(i) [3] Describe other factors that could have caused famines since the 1970s.
(b)(ii) [4] Chemical fertilisers have helped farmers to increase food production.

Discuss the negative impact on the natural environment of using chemicals, other than fertilisers, in modern farming methods.
(b)(iii) [1] Crops are often grown as monocultures.

State what is meant by a monoculture.
(b)(iv) [1] Scientists are developing crop plants that can produce antigens so that people gain immunity to different diseases such as hepatitis B.

State the process which can be used to develop crop plants that can produce proteins from other species.
-- mark scheme --
(a)(i) [1] 7.6 billion / 7 600 000 000 / 7.6 x 10^9 ;
(a)(ii) [2] 0.3(%) ;; | MP1 correct calculation | MP2 correct rounding to 0.3(%) | ecf if wrong values used in the calculation
(b)(i) [3] any three from: | (named crop) disease ; | war ; | drought / AW ; | flooding / AW ; | unequal distribution of food / AW ; | (widespread) poverty ; | AVP ; (e.g. plagues of crop pests)
(b)(ii) [4] any four from: | 1 one named chemical (other than fertilisers) used in farming ; (examples: herbicides / 2,4 D / weedkillers / pesticides / insecticides / antibiotics / plant growth regulators / (animal) hormones) | pesticides / insecticides / herbicides: | 2 kill / harm, non-target species (in natural environment) ; | 3 example of specific impact from harm of non-target species ; (e.g. loss of pollination (by bees)) | 4 loss of biodiversity / disrupt food chains ; | 5 bioaccumulation / bioconcentration / biomagnification ; (A descriptions) | 6 ref to resistant organisms or super, bugs / weeds ; | 7 pollute / destroy / AW, non-target / named, area / habitat ; | 8 (antibiotics cause) antibiotic-resistance ; | 9 AVP ; (e.g. changes / increases, the pH of soil)
(b)(iii) [1] a single crop in production / AW ;
(b)(iv) [1] genetic, engineering / modification ;
```
**Variant 1: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Table 1 shows the estimated growth of the global human population between the 1880s and 2000s. It also shows the estimated number of people that were affected by famines in each of these decades. 1 billion = 1 000 000 000.
decade | estimated number of people affected by famines / million | estimated global human population / billion
1880s | 2.9 | 1.5
1900s | 5.3 | 1.7
1920s | 16.0 | 2.0
1940s | 18.5 | 2.5
1960s | 16.5 | 3.3
1980s | 1.3 | 4.8
2000s | 2.8 | 6.9
(a)(i) [1] State the final size of the estimated global human population shown in the 2000s in Table 1.
(a)(ii) [2] Using the information in Table 1, calculate the percentage of the estimated global human population that was affected by famine during the 1880s.

Give your answer to one significant figure.
(b) [0] An increase in the size of the human population can cause famine.
(b)(i) [3] Describe other factors that could have caused famines since the 1980s.
(b)(ii) [4] Chemical fertilisers have helped farmers to increase food production.

Discuss the negative impact on the natural environment of using chemicals, other than fertilisers, in modern farming methods.
(b)(iii) [1] Crops are often grown as monocultures.

State what is meant by a monoculture.
(b)(iv) [1] Scientists are developing crop plants that can produce antigens so that people gain immunity to different diseases such as hepatitis B.

State the process which can be used to develop crop plants that can produce proteins from other species.
-- mark scheme --
(a)(i) [1] 6.9 billion / 6 900 000 000 / 6.9 x 10^{9} ;
(a)(ii) [2] correct calculation: 2.9 million / 1.5 billion x 100 (= 2.9 / 1500 x 100) = 0.193(3) (%) ; ecf if wrong values from Table 1 are used | correct rounding to 1 significant figure = 0.2(%) ; (ecf for correct rounding of their answer to 1 s.f.)
(b) [0] 
(b)(i) [3] any three from: (named crop) disease ; | war; drought / AW; flooding / AW; unequal distribution of food / AW ; | (widespread) poverty; AVP ; (e.g. plagues of crop pests)
(b)(ii) [4] any four from: 1 one named chemical (other than fertilisers) used in farming ; (examples: herbicides / weedkillers / pesticides / insecticides / antibiotics / plant growth regulators / (animal) hormones) | 2 kill / harm, non-target species (in natural environment); 3 example of specific impact from harm of non-target species ; (e.g. loss of pollination by bees) | 4 loss of biodiversity / disrupt food chains; 5 bioaccumulation / bioconcentration / biomagnification ; (A descriptions) | 6 ref to resistant organisms or super bugs / weeds; 7 pollute / destroy / AW, non-target / named, area / habitat; 8 (antibiotics cause) antibiotic-resistance ; 9 AVP ; (e.g. changes / increases the pH of soil)
(b)(iii) [1] a single crop in production / AW ;
(b)(iv) [1] genetic engineering / modification ;
```
changed: time span 1860s-2010s -> 1880s-2000s (only decades 1880s, 1900s, 1920s, 1940s, 1960s, 1980s, 2000s given in Table 1); bar chart and line graph replaced by Table 1 (cannot be drawn as one figure); final population 7.6 billion -> 6.9 billion; first decade famine figure 4 million -> 2.9 million; population 1.4 billion -> 1.5 billion; percentage answer 0.3% -> 0.2%; 'since the 1970s' -> 'since the 1980s'
notes: check: The graph is replaced by a table, so the values are read from a table instead of a chart. This makes (a)(i) and (a)(ii) slightly easier because no scale reading is needed.; check: the mark scheme was corrected after review ((a)(ii) 2.9 million / 1.5 billion x 100 = 0.193 is correct, but the rounding to 1 s.f. should be 0.2(%), which is what...)
**Variant 2: OK** (solver: agree, blind score 12/12)
**Rewritten**
```
Table 1 shows the estimated growth of the global human population between the 1900s and 1990s. It also shows the estimated number of people that were affected by famines in each of these decades. 1 billion = 1 000 000 000.
decade | estimated number of people affected by famines / million | estimated global human population / billion
1900s | 6.8 | 1.6
1920s | 14.0 | 1.9
1940s | 17.2 | 2.4
1960s | 15.1 | 3.1
1980s | 2.2 | 5.0
1990s | 1.9 | 6.1
(a)(i) [1] State the final size of the estimated global human population shown in the 1990s in Table 1.
(a)(ii) [2] Using the information in Table 1, calculate the percentage of the estimated global human population that was affected by famine during the 1900s.

Give your answer to one significant figure.
(b) [0] An increase in the size of the human population can cause famine.
(b)(i) [3] Describe other factors that could have caused famines since the 1960s.
(b)(ii) [4] Chemical fertilisers have helped farmers to increase food production.

Discuss the negative impact on the natural environment of using chemicals, other than fertilisers, in modern farming methods.
(b)(iii) [1] Crops are often grown as monocultures.

State what is meant by a monoculture.
(b)(iv) [1] Scientists are developing crop plants that can produce antigens so that people gain immunity to different diseases such as hepatitis B.

State the process which can be used to develop crop plants that can produce proteins from other species.
-- mark scheme --
(a)(i) [1] 6.1 billion / 6 100 000 000 / 6.1 x 10^{9} ;
(a)(ii) [2] MP1 correct calculation (6.8 million / 1.6 billion x 100 = 0.425) ; | MP2 correct rounding to 0.4(%) ; ecf if wrong values used in the calculation
(b) [0] 
(b)(i) [3] any three from: (named crop) disease ; | war; drought / AW; flooding / AW; unequal distribution of food / AW ; | (widespread) poverty; AVP ; (e.g. plagues of crop pests)
(b)(ii) [4] any four from: 1 one named chemical (other than fertilisers) used in farming ; (examples: herbicides / weedkillers / pesticides / insecticides / antibiotics / plant growth regulators / (animal) hormones) | 2 kill / harm, non-target species (in natural environment); 3 example of specific impact from harm of non-target species ; (e.g. loss of pollination by bees) | 4 loss of biodiversity / disrupt food chains; 5 bioaccumulation / bioconcentration / biomagnification ; (A descriptions) | 6 ref to resistant organisms or super bugs / weeds; 7 pollute / destroy / AW, non-target / named, area / habitat; 8 (antibiotics cause) antibiotic-resistance ; 9 AVP ; (e.g. changes / increases the pH of soil)
(b)(iii) [1] a single crop in production / AW ;
(b)(iv) [1] genetic engineering / modification ;
```
changed: time span 1860s-2010s -> 1900s-1990s (only decades 1900s, 1920s, 1940s, 1960s, 1980s, 1990s given in Table 1); bar chart and line graph replaced by Table 1 (cannot be drawn as one figure); final population 7.6 billion -> 6.1 billion; first decade famine figure 4 million -> 6.8 million; population 1.4 billion -> 1.6 billion; percentage answer 0.3% -> 0.4%; 'since the 1970s' -> 'since the 1960s'
notes: check: The graph is replaced by a table, so the values are read from a table instead of a chart, which makes (a)(i) and (a)(ii) slightly easier. The 1900s figures give 0.425, which is a rounding-sensitive...

### numbers p4-344 (applicable: True, control right: True, 11 calls, $0.835)
**Original**
```
[figure] Line graph, Fig. 6.1. x-axis: time / minutes, 0 to 50 in steps of 5. y-axis: pulse rate / per minute, 0 to 180 in steps of 20. Brackets above: before exercise (
(a) [0] The activity of the heart can be monitored by measuring the pulse rate.

Two students measured their pulse rates before, during and after exercise.

The results are shown in Fig. 6.1.
(a)(i) [4] Describe the changes in the pulse rates shown in Fig. 6.1 for student A and student B.
(a)(ii) [3] Calculate the percentage change in the pulse rate between 0 and 15 minutes for student A.

Give your answer to the nearest whole number.

Space for working.
(a)(iii) [2] State two other methods that can be used to monitor the activity of the heart.
(b) [2] Exercise levels, environmental temperature and changes in water intake can affect the volume and concentration of urine produced.

Complete the sentences by circling the correct words in bold.

The first sentence has been done for you.

More exercise causes the volume of urine to increase / decrease / stay the same and the concentration of urine to increase / decrease / stay the same.

A greater intake of water causes the volume of urine to increase / decrease / stay the same and the concentration of urine to increase / decrease / stay the same.

A higher environmental temperature causes the volume of urine to increase / decrease / stay the same and the concentration of urine to increase / decrease / stay the same.
-- mark scheme --
(a)(i) [4] 1 pulse rates for both students increase, during exercise / at 10-15 minutes / for 5 minutes ; | 2 pulse rate for both students plateau, during exercise / at 15-25 minutes / for 10 minutes / until 25 minutes ; | 3 pulse rate for both students decreases, after exercise / at 25-40 minutes / for 15 minutes / until 40 minutes ; | 4 both students took the same amount of time to recover from exercise / get back to the same pulse rate as before exercise / AW ; | 5 pulse rate for student B increases more than student A / AW ; | 6 comparative data quote / manipulation, with units ;
(a)(ii) [3] 94(%) ;;; | MP1 correct readings from graph of 64 and 124 | MP2 correct calculation, i.e. 93.75(%) ecf wrong graph readings. | MP3 correct rounding to whole number ecf MP2
(a)(iii) [2] any two from: ECG ; listening to the closing of the valves ; AVP ;
(b) [2] (second sentence) 'increase' circled and then 'decrease' circled ; | (third sentence) 'decrease' circled and then 'increase' circled ;
```
**Variant 1: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
[figure] graph, x: time / minutes (0 to 50), y: pulse rate / per minute (0 to 180), crosses at (0, 70); (5, 70); (10, 70); (15, 116); (20, 116); (23, 116); (25, 116); (3
[figure] graph, x: time / minutes (0 to 50), y: pulse rate / per minute (0 to 180), crosses at (0, 84); (5, 84); (10, 84); (15, 150); (20, 150); (23, 150); (25, 150); (3
(a) [0] The activity of the heart can be monitored by measuring the pulse rate.

Two students measured their pulse rates before exercise (0 to 10 minutes), during exercise (10 to 25 minutes) and after exercise (25 to 50 minutes).

The results for student A are shown in Fig. 1 and the results for student B are shown in Fig. 2.
(a)(i) [4] Describe the changes in the pulse rates shown in Fig. 1 for student A and in Fig. 2 for student B.
(a)(ii) [3] Calculate the percentage change in the pulse rate between 0 and 23 minutes for student A.

Give your answer to the nearest whole number.
(a)(iii) [2] State two other methods that can be used to monitor the activity of the heart.
(b) [2] Exercise levels, environmental temperature and changes in water intake can affect the volume and concentration of urine produced.

Complete the sentences by circling the correct words in bold.

The first sentence has been done for you.

More exercise causes the volume of urine to **increase / decrease / stay the same** and the concentration of urine to **increase / decrease / stay the same**.

A greater intake of water causes the volume of urine to **increase / decrease / stay the same** and the concentration of urine to **increase / decrease / stay the same**.

A higher environmental temperature causes the volume of urine to **increase / decrease / stay the same** and the concentration of urine to **increase / decrease / stay the same**.
-- mark scheme --
(a) [0] 
(a)(i) [4] 1 pulse rates for both students increase, during exercise / at 10-15 minutes / for 5 minutes ; | 2 pulse rates for both students stay constant (plateau), during exercise / at 15-25 minutes / for 10 minutes / until 25 minutes ; | 3 pulse rates for both students decrease, after exercise / at 25-40 minutes / for 15 minutes / until 40 minutes, back to the rate before exercise (70 for A, 84 for B) ; | any one from: both students took the same amount of time to recover / AW ; pulse rate for student B increases more than student A (B rises by 66, A rises by 46) / AW ; comparative data quote or manipulation, with units (e.g. B has a higher pulse rate than A throughout, 150 and 116 per minute at 20 minutes) ;
(a)(ii) [3] MP1 correct readings from graph of 70 and 116 ; | MP2 correct calculation, i.e. 65.7(%) (46/70 x 100) ecf wrong graph readings ; | MP3 correct rounding to whole number, i.e. 66(%) ecf MP2 ;
(a)(iii) [2] any one valid method, e.g. ECG / electrocardiogram ; | a different valid method, e.g. listening to heart sounds (valves closing) with a stethoscope / AVP e.g. echocardiogram / ultrasound scan ;
(b) [2] second sentence (greater water intake): volume 'increase' AND concentration 'decrease' both circled ; | third sentence (higher environmental temperature): volume 'decrease' AND concentration 'increase' both circled ;
```
changed: time used in the percentage change calculation 15 minutes -> 23 minutes; student A resting pulse rate 64 -> 70 per minute; student A exercise pulse rate 124 -> 116 per minute; student A recovery values 90, 69 -> 94, 78 per minute; student B resting pulse rate 80 -> 84 per minute; student B exercise pulse rate 160 -> 150 per minute; student B recovery values 120, 100 -> 120, 100 per minute (30 and 35 minutes kept; check: 100 and 120 unchanged); one graph for two students replaced by Fig. 1 (A) and Fig. 2 (B) so it can be drawn; answer 94% -> 66%
notes: check: the solver raised a concern: In part (b) the first sentence is said to be done for you, but no example answer is shown, so the sentence about exercise has to be assumed.; check: Graph is split into two separate figures rather than one with a key. The calculation uses 0 to 23 minutes, which is still on the plateau, so the skill is the same. The ecf wording is kept.; check: the mark scheme was corrected after review ((a)(ii) The worked answer is wrong: (116-70)/70 x 100 = 65.7%, which rounds to 66%. The scheme states this correctly...); check: the mark scheme was corrected after review (In (a)(i), the quoted rises 'B rises by 66, A rises by 46' are correct (150-84=66, 116-70=46). In (a)(ii), 46/70 x 100...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm ((a)(ii) is correct, since (116-70)/70 x 100 = 65.7, which rounds to 66, and the (a)(i) rises of 46 and 66 are also right. In (a)(iii) the...)
**Variant 2: OK** (solver: concern, blind score 11/11)
**Rewritten**
```
[figure] graph, x: time / minutes (0 to 50), y: pulse rate / per minute (0 to 180), crosses at (0, 60); (5, 60); (10, 60); (11, 70); (15, 110); (20, 110); (25, 110); (30
[figure] graph, x: time / minutes (0 to 50), y: pulse rate / per minute (0 to 180), crosses at (0, 76); (5, 76); (10, 76); (11, 91); (15, 151); (20, 151); (25, 151); (30
(a) [0] The activity of the heart can be monitored by measuring the pulse rate.

Two students measured their pulse rates before exercise (0 to 10 minutes), during exercise (10 to 25 minutes) and after exercise (25 to 50 minutes).

The results for student A are shown in Fig. 1 and the results for student B are shown in Fig. 2.
(a)(i) [4] Describe the changes in the pulse rates shown in Fig. 1 for student A and in Fig. 2 for student B.
(a)(ii) [3] Calculate the percentage change in the pulse rate between 0 and 11 minutes for student A.

Give your answer to the nearest whole number.
(a)(iii) [2] State two other methods that can be used to monitor the activity of the heart.
(b) [2] Exercise levels, environmental temperature and changes in water intake can affect the volume and concentration of urine produced.

Complete the sentences by circling the correct words in bold.

The first sentence has been done for you.

More exercise causes the volume of urine to **increase / decrease / stay the same** and the concentration of urine to **increase / decrease / stay the same**.

A greater intake of water causes the volume of urine to **increase / decrease / stay the same** and the concentration of urine to **increase / decrease / stay the same**.

A higher environmental temperature causes the volume of urine to **increase / decrease / stay the same** and the concentration of urine to **increase / decrease / stay the same**.
-- mark scheme --
(a) [0] 
(a)(i) [4] 1 pulse rates for both students increase, during exercise / at 10-15 minutes / for 5 minutes ; | 2 pulse rates for both students stay constant (plateau), during exercise / at 15-25 minutes / for 10 minutes / until 25 minutes ; | 3 pulse rates for both students decrease, after exercise / at 25-40 minutes / for 15 minutes / until 40 minutes, back to the rate before exercise (60 for A, 76 for B) ; | any one from: both students took the same amount of time to recover / AW ; pulse rate for student B increases more than student A (B rises by 75, A rises by 50) / AW ; comparative data quote or manipulation, with units (e.g. B has a higher pulse rate than A throughout, 151 and 110 per minute at 20 minutes) ;
(a)(ii) [3] MP1 correct readings from graph of 60 and 70 ; | MP2 correct calculation, i.e. 16.7(%) (10/60 x 100) ecf wrong graph readings ; | MP3 correct rounding to whole number, i.e. 17(%) ecf MP2 ;
(a)(iii) [2] any two from: ECG / electrocardiogram ; | listening to the closing of the valves / heart sounds with a stethoscope ; (second mark) AVP e.g. echocardiogram / ultrasound scan ;
(b) [2] (second sentence) 'increase' circled and then 'decrease' circled ; | (third sentence) 'decrease' circled and then 'increase' circled ;
```
changed: time used in the percentage change calculation 15 minutes -> 11 minutes (during the rise in pulse rate); student A resting pulse rate 64 -> 60 per minute; student A exercise pulse rate 124 -> 110 per minute; student A recovery values 90, 69 -> 88, 70 per minute; student B resting pulse rate 80 -> 76 per minute; student B exercise pulse rate 160 -> 151 per minute; student B recovery values 120, 100 -> 118, 98 per minute; one graph for two students replaced by Fig. 1 (A) and Fig. 2 (B) so it can be drawn; answer 94% -> 17%
notes: check: the solver raised a concern: In part (b) the first sentence is said to be done for you, but no answer is shown, and three sentences are given while the marks and wording are unclear.; check: skills or steps differ from the original (The (a)(ii) calculation uses 0 to 11 minutes, which needs a reading from a point on the steep rise, and the numbers are smaller (60 to 70)....)

### numbers p4-419 (applicable: True, control right: True, 11 calls, $0.536)
**Original**
```
[figure] Bar chart of the estimated number of leatherback turtles (y-axis, 0 to 1600 in steps of 200) against year (x-axis: 1988, 1990, 1992, 1994, 1996, 1998, 2000, 200
(a) [0] The population of leatherback turtles in one part of the Pacific Ocean was monitored over several years.

The population numbers were estimated and the results are shown in Fig. 3.1.
(a)(i) [1] State the year with the lowest estimated number of leatherback turtles shown in Fig. 3.1.
(a)(ii) [2] Using the information in Fig. 3.1, calculate the percentage decrease in the number of turtles between 1988 and 1994.

Space for working.
(b) [2] One reason for the decrease in population numbers of leatherback turtles is pollution by discarded rubbish such as plastics.

State two ways in which the amount of plastic pollution can be reduced.
1
2
(c) [3] Suggest other factors, apart from pollution, that can lead to a decrease in the population of leatherback turtles.
(d) [2] Plastic is a non-sustainable resource that is made from fossil fuels.

Complete the sentence to define a sustainable resource.

A sustainable resource is one which is ........ as rapidly as it is removed from the environment so that it does not ........ .
-- mark scheme --
(a)(i) [1] 2004
(a)(ii) [2] 60 (%) | MP1 evidence of correct number from graph 1500 and 600 or 900 | MP2 correct value calculated | ecf for MP2 from wrong MP1
(b) [2] any two from: | recycling (used plastics) | (named example of) reuse of (existing plastics) | AVP e.g. reducing the amount of plastics manufactured / avoid single use plastics / use alternatives e.g. paper straws
(c) [3] any three from: | habitat destruction | (increase in) predation / AW | (increase in) hunting (by humans) / poaching | introduction of a new (competitive) species | disease | climate change / global warming / enhanced greenhouse effect | tourism | lack of food | less reproduction / infertility | AVP e.g. raiding or disturbing nest sites / entanglement in fishing gear
(d) [2] produced / replaced | run out
```
**Variant 1: OK** (solver: agree, blind score 10/10)
**Rewritten**
```
[figure] graph, x: time / years after 1980 (0 to 20), y: estimated number of turtles (0 to 1200), crosses at (0, 1000); (2, 640); (4, 800); (6, 300); (8, 120); (10, 90);
(a) [0] The population of leatherback turtles in one part of the Pacific Ocean was monitored over several years. The population numbers were estimated and the results are shown in Fig. 1. The horizontal axis shows the time in years after 1980, so 0 is the year 1980 and 6 is the year 1986.
(a)(i) [1] State the year with the lowest estimated number of leatherback turtles shown in Fig. 1.
(a)(ii) [2] Using the information in Fig. 1, calculate the percentage decrease in the number of turtles between 1980 and 1986.
(b) [2] One reason for the decrease in population numbers of leatherback turtles is pollution by discarded rubbish such as plastics.

State two ways in which the amount of plastic pollution can be reduced.
(c) [3] Suggest other factors, apart from pollution, that can lead to a decrease in the population of leatherback turtles.
(d) [2] Plastic is a non-sustainable resource that is made from fossil fuels.

Complete the sentence to define a sustainable resource.

A sustainable resource is one which is ........ as rapidly as it is removed from the environment so that it does not ........ .
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: 1996 (accept 16 years after 1980)
(a)(ii) [2] MP1: evidence of correct numbers from graph, 1000 and 300 or 700 | MP2: correct value calculated, 70 (%); ecf for MP2 from wrong MP1
(b) [2] any two from: recycling (used plastics); (named example of) reuse of (existing plastics); AVP e.g. reducing the amount of plastics manufactured; avoid single use plastics; use alternatives e.g. paper straws | second point from the list above
(c) [3] any three from: habitat destruction; (increase in) predation / AW; (increase in) hunting (by humans); poaching; introduction of a new (competitive) species; disease; climate change / global warming / enhanced greenhouse effect; tourism; lack of food; less reproduction / infertility; AVP e.g. raiding or disturbing nest sites; entanglement in fishing gear | second point from the list above | third point from the list above
(d) [2] B1: produced / replaced | B1: run out
```
changed: first year 1988 -> 1980 (axis shown as years after 1980); second year 1994 -> 1986; number of turtles in first year 1500 -> 1000; number of turtles in second year 600 -> 300; all other bar values changed; lowest year 2004 -> 1996; percentage decrease 60% -> 70%; chart shown as plotted points because a bar chart cannot be drawn
notes: check: The bar chart is now a scatter graph with the x-axis as years after 1980, so students must convert 16 to 1996; the original read years straight off the axis. The mark scheme has a stray empty '(a)...
**Variant 2: OK** (solver: agree, blind score 9/10)
**Rewritten**
```
[figure] graph, x: time / years after 1990 (0 to 20), y: estimated number of turtles (0 to 1600), crosses at (0, 1400); (2, 900); (4, 1100); (6, 700); (8, 200); (10, 150
(a) [0] The population of leatherback turtles in one part of the Pacific Ocean was monitored over several years. The population numbers were estimated and the results are shown in Fig. 1. The horizontal axis shows the time in years after 1990, so 0 is the year 1990 and 6 is the year 1996.
(a)(i) [1] State the year with the lowest estimated number of leatherback turtles shown in Fig. 1.
(a)(ii) [2] Using the information in Fig. 1, calculate the percentage decrease in the number of turtles between 1990 and 1996.
(b) [2] One reason for the decrease in population numbers of leatherback turtles is pollution by discarded rubbish such as plastics.

State two ways in which the amount of plastic pollution can be reduced.
(c) [3] Suggest other factors, apart from pollution, that can lead to a decrease in the population of leatherback turtles.
(d) [2] Plastic is a non-sustainable resource that is made from fossil fuels.

Complete the sentence to define a sustainable resource.

A sustainable resource is one which is ........ as rapidly as it is removed from the environment so that it does not ........ .
-- mark scheme --
(a) [0] 
(a)(i) [1] B1: 2006 (accept 16 years after 1990)
(a)(ii) [2] correct readings from graph: 1400 (in 1990) and 700 (in 1996), or correct decrease of 700 (1400 - 700); | correct value calculated: 50 (%); ecf for MP2 from wrong reading(s) in MP1
(b) [2] any two from: recycling (used plastics); (named example of) reuse of (existing plastics); AVP e.g. reducing the amount of plastics manufactured; avoid single use plastics; use alternatives e.g. paper straws | second point from the list above
(c) [3] any three from: habitat destruction; (increase in) predation / AW; (increase in) hunting (by humans); poaching; introduction of a new (competitive) species; disease; climate change / global warming / enhanced greenhouse effect; tourism; lack of food; less reproduction / infertility; AVP e.g. raiding or disturbing nest sites; entanglement in fishing gear | second point from the list above | third point from the list above
(d) [2] B1: produced / replaced | B1: run out
```
changed: first year 1988 -> 1990 (axis shown as years after 1990); second year 1994 -> 1996; number of turtles in first year 1500 -> 1400; number of turtles in second year 600 -> 700; all other bar values changed; lowest year 2004 -> 2006; percentage decrease 60% -> 50%; chart shown as plotted points because a bar chart cannot be drawn
notes: check: The bar chart is now a scatter graph with the x-axis as years after 1990, so students must convert 16 to 2006. The mark scheme has a stray empty '(a) [0]' entry.; check: the mark scheme was corrected after review ((a)(ii) MP1 'evidence of correct numbers from graph, 1400 and 700 or 700' should read '1400 and 700 or 700' being the...); check: the mark scheme was corrected after review ((a)(i) accepts '16 years after 1990' but the answer should be 2006, which is the same thing, so that is fine; however...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The lowest plotted value is 60 at x = 16, which is 2006, and the decrease from 1400 (1990) to 700 (1996) is 700/1400 × 100 = 50%, so both...)

### numbers p4-469 (applicable: False, control right: None, 1 calls, $0.019)
**Original**
```
[figure] Bar chart on a grid. Y-axis: number of antibiotic doses given per 1000 people per day, scale 0 to 50 with labels at 0, 10, 20, 30, 40, 50. X-axis: country, with
(a) [3] Antibiotics are a type of drug.

The box on the left contains the beginning of a sentence.

The boxes on the right show some sentence endings.

Draw lines to link the phrase 'Antibiotic drugs' on the left to three boxes on the right to make three correct sentences.

Left box: Antibiotic drugs
Right boxes: affect chemical reactions in the body. / are less effective against organisms that show resistance. / are used to cure coronary heart disease. / are the main cause of rickets. / kill bacteria. / kill viruses.
(b) [0] Fig. 5.1 shows the number of antibiotic doses given per 1000 people per day in six different countries.
(b)(i) [2] Calculate the difference in the number of antibiotic doses given per 1000 people per day between country A and country F in Fig. 5.1.

number of antibiotic doses given per 1000 people per day in country A ... doses

number of antibiotic doses given per 1000 people per day in country F ... doses

difference ... doses
(b)(ii) [1] Using the information in Fig. 5.1, state the two countries that gave the same number of antibiotic doses per 1000 people per day.

... and ...
-- mark scheme --
(a) [3] Antibiotic drugs linked to: affect chemical reactions in the body. | Antibiotic drugs linked to: are less effective against organisms that show resistance. | Antibiotic drugs linked to: kill bacteria. | R each additional line
(b)(i) [2] country A = 42 (doses) and country F = 22 (doses) ; | difference = 20 (doses) ; | ecf from incorrect values
(b)(ii) [1] D and E ; (either order)
```
Not applicable: The question depends on a bar chart with named categories (countries A to F), and the available figure kinds (graph with crosses, blank grid, circuit, scale) cannot draw a bar chart.

### numbers p4-474 (applicable: True, control right: True, 12 calls, $0.760)
**Original**
```
Water moves into and out of cells by osmosis.
concentration of sucrose solution /mol per dm3 | starting mass of potato cylinder /g | final mass of potato cylinder /g | difference in mass /g | percentage change in mass
0.0 | 2.31 | 2.53 | 0.22 | 9.52
0.2 | 2.35 | 2.49 | 0.14 | 5.96
0.4 | 2.28 | 2.34 | 0.06 | 2.63
0.6 | 2.30 | 2.21 | -0.09 | 
0.8 | 2.34 | 2.19 | -0.15 | -6.41
(a) [2] State two plant cell structures that water moves through to reach the cytoplasm.
1
2
(b) [0] Potato plant tissue was used to investigate osmosis.

Potato cylinders were placed into different sucrose solutions for 30 minutes.

The masses of the potato cylinders were measured before and after being placed into the solutions.

The difference in mass was calculated for each potato cylinder.

Table 2.1 shows the results of the investigation.
(b)(i) [3] Using the information in Table 2.1, calculate the percentage change in mass for the potato cylinder in the 0.6 mol per dm3 sucrose solution.

Give your answer to two decimal places.

Space for working.

%
(b)(ii) [1] Describe the expected appearance of the potato cylinder that was placed in the 0.8 mol per dm3 sucrose solution for 30 minutes.
(b)(iii) [2] Using the results in Table 2.1, describe how the concentration of sucrose solution affects the percentage change in mass of the potato cylinders.
-- mark scheme --
(a) [2] cell wall ; | cell membrane ; | either order
(b)(i) [3] (-)3.91(%) ;;; | MP1 correct selection of numbers (0.09 and 2.30) | MP2 correct answer unrounded (-)3.913 | MP3 answer given to two decimal places | ecf from the previous step
(b)(ii) [1] smaller / shorter / shrunken / AW ;
(b)(iii) [2] any two from: | as the concentration (of sucrose solution) increases the percentage change in mass decreases / the lower the concentration, the more percentage change in mass ; | 0.0-0.4 mol per dm3 the percentage change in mass is positive ; | 0.6-0.8 mol per dm3 the percentage change in mass is negative ; | data quote ;
```
**Variant 1: OK** (solver: concern, blind score 8/8)
**Rewritten**
```
Water moves into and out of cells by osmosis.
concentration of sucrose solution / mol per dm^{3} | starting mass of potato cylinder / g | final mass of potato cylinder / g | difference in mass / g | percentage change in mass / %
0.0 | 3.16 | 3.42 | 0.26 | 8.23
0.1 | 3.21 | 3.33 | 0.12 | 3.74
0.2 | 3.72 | 3.80 | 0.08 | 2.15
0.3 | 1.81 | 1.73 | -0.08 | 
1.1 | 3.90 | 3.62 | -0.28 | -7.18
(a) [2] State two plant cell structures that water moves through to reach the cytoplasm.
1
2
(b) [0] Potato plant tissue was used to investigate osmosis. Potato cylinders were placed into different sucrose solutions for 20 minutes. The masses of the potato cylinders were measured before and after being placed into the solutions. The difference in mass was calculated for each potato cylinder. Table 1 shows the results of the investigation.
(b)(i) [3] Using the information in Table 1, calculate the percentage change in mass for the potato cylinder in the 0.3 mol per dm^{3} sucrose solution. Give your answer to two decimal places. Space for working.
(b)(ii) [1] Describe the expected appearance of the potato cylinder that was placed in the 1.1 mol per dm^{3} sucrose solution for 20 minutes.
(b)(iii) [2] Using the results in Table 1, describe how the concentration of sucrose solution affects the percentage change in mass of the potato cylinders.
-- mark scheme --
(a) [2] cell wall ; | cell membrane ; (either order)
(b) [0] 
(b)(i) [3] correct values selected from Table 1: difference in mass -0.08 (g) and starting mass 1.81 (g), i.e. -0.08 / 1.81 (ignore sign at this stage) | correct calculation, unrounded: (-0.08 / 1.81) x 100 = -4.4199 (accept -4.42 shown as working; ecf from the values selected in MP1) | answer given to two decimal places with the negative sign: -4.42 (%) (accept 4.42 only if a decrease is clearly stated)
(b)(ii) [1] smaller / shorter / shrunken / AW ;
(b)(iii) [2] any two from: as the concentration (of sucrose solution) increases the percentage change in mass decreases / the lower the concentration, the more percentage change in mass ; | 0.0-0.2 mol per dm^{3} the percentage change in mass is positive / 0.3-1.1 mol per dm^{3} the percentage change in mass is negative / data quote ; (second mark from any other point in this list)
```
changed: time 30 min -> 20 min; concentrations 0.2, 0.4, 0.6, 0.8 -> 0.1, 0.2, 0.3, 1.1 mol per dm^{3}; all starting and final masses changed; differences in mass and percentage changes recalculated; (b)(i) solution 0.6 -> 0.3 mol per dm^{3}; answer 3.91 -> -4.42 (mark scheme now states -4.42 and -4.420 explicitly); (b)(ii) solution 0.8 -> 1.1 mol per dm^{3}
notes: check: corrected after the checks found: part (b)(i): the working gives -4.42, which no mark point shows: check the science and the arithmetic; check: the solver raised a concern: The starting masses vary between cylinders, and the 0.2 row seems inconsistent: 0.08/3.72 x 100 = 2.15 is fine, but the 0.0 row gives 0.26/3.16 x 100 = 8.23, fine; however the 0.1 row gives 0.12/3.21...; check: Table data are internally inconsistent: the 0.1 row has 3.33-3.21 = 0.12 but the percentage 3.74 is correct; the 0.2 row final mass 3.80 minus 3.72 = 0.08 is fine. The 0.3 row is consistent. The 1.1...; check: the mark scheme was corrected after review ((b)(i) MP2/answer: 0.08/1.81 x 100 = 4.4199, so unrounded value should be -4.420 and answer -4.42, which is correct; no...); check: the mark scheme was corrected after review ((b)(i) The scheme says -4.42 is required, but -0.08/1.81 x 100 = -4.4199, which rounds to -4.42, so that is fine. The...)
**Variant 2: OK** (solver: concern, blind score 8/8)
**Rewritten**
```
Water moves into and out of cells by osmosis.
concentration of sucrose solution / mol per dm^{3} | starting mass of potato cylinder / g | final mass of potato cylinder / g | difference in mass / g | percentage change in mass / %
0.0 | 2.82 | 3.00 | 0.18 | 6.38
0.3 | 3.28 | 3.40 | 0.12 | 3.66
0.6 | 3.46 | 3.50 | 0.04 | 1.16
0.9 | 3.34 | 3.21 | -0.13 | 
1.2 | 2.69 | 2.46 | -0.23 | -8.55
(a) [2] State two plant cell structures that water moves through to reach the cytoplasm.
1
2
(b) [0] Potato plant tissue was used to investigate osmosis. Potato cylinders were placed into different sucrose solutions for 24 minutes. The masses of the potato cylinders were measured before and after being placed into the solutions. The difference in mass was calculated for each potato cylinder. Table 1 shows the results of the investigation.
(b)(i) [3] Using the information in Table 1, calculate the percentage change in mass for the potato cylinder in the 0.9 mol per dm^{3} sucrose solution. Give your answer to two decimal places. Space for working.
(b)(ii) [1] Describe the expected appearance of the potato cylinder that was placed in the 1.2 mol per dm^{3} sucrose solution for 24 minutes.
(b)(iii) [2] Using the results in Table 1, describe how the concentration of sucrose solution affects the percentage change in mass of the potato cylinders.
-- mark scheme --
(a) [2] cell wall ; | cell membrane ; (either order)
(b) [0] 
(b)(i) [3] MP1 correct selection of numbers (0.13 and 3.34) | MP2 correct answer unrounded -3.892 (ecf from the previous step) | MP3 answer given to two decimal places: -3.89 (%)
(b)(ii) [1] smaller / shorter / shrunken / AW ;
(b)(iii) [2] any two from: as the concentration (of sucrose solution) increases the percentage change in mass decreases / the lower the concentration, the more percentage change in mass ; | 0.0-0.6 mol per dm^{3} the percentage change in mass is positive / 0.9-1.2 mol per dm^{3} the percentage change in mass is negative / data quote ; (second mark from any other point in this list)
```
changed: time 30 min -> 24 min; concentrations 0.2, 0.4, 0.6, 0.8 -> 0.3, 0.6, 0.9, 1.2 mol per dm^{3}; all starting and final masses changed; differences in mass and percentage changes recalculated; (b)(i) solution 0.6 -> 0.9 mol per dm^{3}; answer 3.91 -> -3.89 (mark points now state -3.892 and -3.89 explicitly); (b)(ii) solution 0.8 -> 1.2 mol per dm^{3}
notes: check: corrected after the checks found: part (b)(i): the working gives -3.892, which no mark point shows: check the science and the arithmetic; check: the solver raised a concern: Minor: the 'differences' in mass are given as 24 minutes (likely 24 hours), and the 0.3 row's percentage (3.66%) is consistent but 0.6 row's 1.16% is fine; no major issue affecting answers.

### numbers p4-535 (applicable: True, control right: True, 8 calls, $0.610)
**Original**
```
(a) Chlamydia is a sexually transmitted infection (STI) that is caused by a bacterium.

Fig. 2.1 shows the number of chlamydia cases in a country in 2018.
[figure] Bar chart. y-axis: cases per 100 000 people, 0 to 4000 in steps of 500. x-axis: age group/years with categories 20-24, 25-29, 30-34, 35-39, 40-44, 45-49, 50-54,
(a)(i) [3] Calculate the percentage decrease in the number of chlamydia cases between the age groups 20–24 and 25–29.

Give your answer to two significant figures.

Space for working.
(a)(ii) [4] Describe how the spread of STIs, such as chlamydia, can be controlled.
(b) [0] Chlamydia can damage the reproductive system.
(b)(i) [1] State the name of the part of the female reproductive system that produces oestrogen.
(b)(ii) [3] Describe the role of oestrogen at puberty.
(c) [6] Complete the sentences about drug resistance and genetic variation by writing a suitable word or phrase in the spaces provided.

Bacteria can be killed by drugs called ........ . The development of strains of bacteria that are resistant to these drugs is an example of ........ selection.

Resistant strains of bacteria have gene mutations that enable them to survive drug treatment. Gene mutations are caused by random changes in the ........ of bases in DNA and result in the formation of new ........ in the bacteria. Mutation rates can be increased by ........ radiation and some chemicals.

In animals and plants, another source of genetic variation is a type of nuclear division called ........ .
-- mark scheme --
(a)(i) [3] (–)59(%) ; | MP1 correct readings from graph (3900 and 1600) | MP2 correct calculation and answer to any number of significant figures | MP3 correct rounding to two significant figures | ecf from previous step
(a)(ii) [4] any four from: | abstain from sexual contact ; | condoms / femidom ; | testing / screening ; | contact tracing ; | education (about, risks / how it is transmitted / prevention) ; | use of antibiotics ; | no sharing of needles ; | using screened blood for transfusions ; | vaccination ; | AVP ;
(b)(i) [1] ovary ;
(b)(ii) [3] any three from: | secondary sexual characteristics ; | start of, the menstrual cycle / AW ; | hips widen ; | growth of breasts ; | growth of, pubic / body, hair ; | AVP ;
(c) [6] antibiotics ; | natural ; | sequence ; | alleles ; | ionising ; | meiosis ;
```
**Variant 1: OK** (solver: agree, blind score 17/17)
**Rewritten**
```
Chlamydia is a sexually transmitted infection (STI) that is caused by a bacterium. Table 1 shows the number of chlamydia cases in a country in 2015.
age group / years | cases of chlamydia / per 100 000 people
15-19 | 2800
30-34 | 1100
35-39 | 520
40-44 | 300
45-49 | 180
50-54 | 90
(a)(i) [3] Calculate the percentage decrease in the number of chlamydia cases between the age groups 15-19 and 30-34. Give your answer to two significant figures.
(a)(ii) [4] Describe how the spread of STIs, such as chlamydia, can be controlled.
(b) [0] Chlamydia can damage the reproductive system.
(b)(i) [1] State the name of the part of the female reproductive system that produces oestrogen.
(b)(ii) [3] Describe the role of oestrogen at puberty.
(c) [6] Complete the sentences about drug resistance and genetic variation by writing a suitable word or phrase in the spaces provided.

Bacteria can be killed by drugs called ........ . The development of strains of bacteria that are resistant to these drugs is an example of ........ selection.

Resistant strains of bacteria have gene mutations that enable them to survive drug treatment. Gene mutations are caused by random changes in the ........ of bases in DNA and result in the formation of new ........ in the bacteria. Mutation rates can be increased by ........ radiation and some chemicals.

In animals and plants, another source of genetic variation is a type of nuclear division called ........ .
-- mark scheme --
(a)(i) [3] MP1 correct readings from Table 1 (2800 and 1100) | MP2 correct calculation (2800 - 1100) / 2800 x 100 = 60.7(142) % to any number of significant figures | MP3 correct rounding to two significant figures = (-)61 (%); ecf from previous step
(a)(ii) [4] abstain from sexual contact; condoms / femidom; testing / screening; contact tracing | education (about risks / how it is transmitted / prevention) | use of antibiotics; no sharing of needles; using screened blood for transfusions | vaccination; AVP (any four from the list)
(b) [0] 
(b)(i) [1] ovary
(b)(ii) [3] secondary sexual characteristics; start of the menstrual cycle / AW | hips widen; growth of breasts; growth of pubic / body hair | AVP (any three from the list)
(c) [6] antibiotics | natural | sequence | alleles | ionising | meiosis
```
changed: year 2018 -> 2015; bar chart replaced by Table 1 (a bar chart cannot be drawn); Table 1 heading written as 'cases of chlamydia / per 100 000 people' in 'quantity / unit' form; age groups compared 20-24 and 25-29 -> 15-19 and 30-34; cases 3900 -> 2800 and 1600 -> 1100; answer 59% -> 61%
notes: check: corrected after the checks found: write the Table 1 heading 'cases per 100 000 people' as 'quantity / unit' (numbers only in the cells); check: skills or steps differ from the original (The original needs values read from a bar chart (about 3900 and 1600), but this variant gives them in a table, so the graph-reading step is...)
**Variant 2: OK** (solver: agree, blind score 17/17)
**Rewritten**
```
Chlamydia is a sexually transmitted infection (STI) that is caused by a bacterium. Table 1 shows the number of chlamydia cases in a country in 2012.
age group / years | number of cases / per 100 000 people
15-19 | 3400
30-34 | 1500
35-39 | 900
40-44 | 410
45-49 | 230
50-54 | 120
(a)(i) [3] Calculate the percentage decrease in the number of chlamydia cases between the age groups 15-19 and 35-39. Give your answer to two significant figures.
(a)(ii) [4] Describe how the spread of STIs, such as chlamydia, can be controlled.
(b) [0] Chlamydia can damage the reproductive system.
(b)(i) [1] State the name of the part of the female reproductive system that produces oestrogen.
(b)(ii) [3] Describe the role of oestrogen at puberty.
(c) [6] Complete the sentences about drug resistance and genetic variation by writing a suitable word or phrase in the spaces provided.

Bacteria can be killed by drugs called ........ . The development of strains of bacteria that are resistant to these drugs is an example of ........ selection.

Resistant strains of bacteria have gene mutations that enable them to survive drug treatment. Gene mutations are caused by random changes in the ........ of bases in DNA and result in the formation of new ........ in the bacteria. Mutation rates can be increased by ........ radiation and some chemicals.

In animals and plants, another source of genetic variation is a type of nuclear division called ........ .
-- mark scheme --
(a)(i) [3] MP1 correct readings from Table 1 (3400 and 900) | MP2 correct calculation (3400 - 900) / 3400 x 100 = 73.5(294) % to any number of significant figures | MP3 correct rounding to two significant figures = (-)74 (%); ecf from previous step
(a)(ii) [4] abstain from sexual contact; condoms / femidom; testing / screening; contact tracing | education (about risks / how it is transmitted / prevention) | use of antibiotics; no sharing of needles; using screened blood for transfusions | vaccination; AVP (any four from the list)
(b) [0] 
(b)(i) [1] ovary
(b)(ii) [3] secondary sexual characteristics; start of the menstrual cycle / AW | hips widen; growth of breasts; growth of pubic / body hair | AVP (any three from the list)
(c) [6] antibiotics | natural | sequence | alleles | ionising | meiosis
```
changed: year 2018 -> 2012; bar chart replaced by Table 1 (a bar chart cannot be drawn); Table 1 second heading rewritten in 'quantity / unit' form; age groups compared 20-24 and 25-29 -> 15-19 and 35-39; cases 3900 -> 3400 and 1600 -> 900; answer 59% -> 74%
notes: check: corrected after the checks found: write the Table 1 heading 'cases per 100 000 people' as 'quantity / unit' (numbers only in the cells); check: skills or steps differ from the original (The data is in a table rather than read from a bar chart, which removes the graph-reading step and makes the question easier. The table's...)

### numbers p4-557 (applicable: True, control right: True, 14 calls, $0.746)
**Original**
```
6 (a) Barley is a crop plant.

Fig. 6.1 shows the yield of barley per unit area of crops grown between 1945 and 2020.
[figure] Line graph on a grid. x-axis: year, labelled 1940, 1960, 1980, 2000, 2020. y-axis: yield of barley / tonnes per unit area, labelled 0, 2, 4, 6, 8. Smooth curve 
(a)(i) [2] Selective breeding of barley plants has increased the yield of barley.

Identify the period, A, B or C, when the largest increase in yield occurred.

Explain how you made your choice.
(a)(ii) [2] Using the information in Fig. 6.1, calculate the yield of barley in the year 2000 in kilograms per unit area.

One tonne = 1000 kg.

Space for working.
(a)(iii) [2] The list contains statements that describe selective breeding of barley plants to increase yield.

A Humans select barley plants with a high yield.
B New barley plants are grown.
C Offspring with a high yield are selected and bred together.
D Pollination and fertilisation occurs.
E Seeds form.
F The process is repeated over many generations.

Arrange the statements in the correct order to describe the process of selective breeding in barley plants.

Two have been done for you. (Boxes: A, blank, blank, B, blank, blank)
(a)(iv) [3] State three other ways that humans can increase the yield of barley.
(b) [0] Barley can be grown as a monoculture.
(b)(i) [1] Describe what is meant by the term monoculture.
(b)(ii) [2] State one advantage and one disadvantage of growing crops as monocultures.
-- mark scheme --
(a)(i) [2] B ; | steepest (part of) curve ; | marks are independent
(a)(ii) [2] 6400 (kg) ;; | MP1: 6.4 (tonnes per unit area) (seen) | MP2: value from graph x 1000 | ecf from previous step
(a)(iii) [2] D in first gap and F at the end ; | E in second gap and C after B ;
(a)(iv) [3] any three from: | use (named) fertilisers ; | use (named), insecticides / pesticides ; | use (named) herbicides ; | use GM seeds ; | use, irrigation / drainage ; | deter animals that eat barley ; | AVP ;; | e.g. crop rotation / plant seeds in drills / cover seeds with soil / plant at optimal spacing (for barley) / plant as a monoculture
(b)(i) [1] idea of only one type of plant grown / single crop grown / AW ;
(b)(ii) [2] max 1 from advantages: | 1 allows large area of land to be used efficiently ; | 2 increases (overall) yield ; | 3 allows machinery to be used ; | 4 allows farmers to specialise ; | 5 AVP ; e.g. cheaper / costs less | max 1 from disadvantages: | 1 increases insect pests ; | 2 increases risk of disease ; | 3 risks total crop failure ; | 4 reduces biodiversity / AW ; e.g. extinction / loss of habitats / reduces food for pollinators | 5 depletes soil nutrients ; | 6 AVP ; e.g. ref to pollution
```
**Variant 1: OK** (solver: concern, blind score 12/12)
**Rewritten**
```
Barley is a crop plant. Fig. 1 shows the yield of barley per unit area of crops grown between 1950 and 2015. The x-axis shows the number of years after 1950. Three periods are used: A is 1950 to 1965, B is 1965 to 1985 and C is 1985 to 2015.
position in order | 1 | 2 | 3 | 4 | 5 | 6
statement | A |  |  | B |  | 
[figure] graph, x: years after 1950 / years (0 to 70), y: yield of barley / tonnes per unit area (0 to 8), crosses at (0, 1.3); (10, 1.9); (15, 2.3); (20, 3.2); (25, 4.1
(a)(i) [2] Selective breeding of barley plants has increased the yield of barley. Identify the period, A, B or C, when the largest increase in yield occurred. Explain how you made your choice.
(a)(ii) [2] Using the information in Fig. 1, calculate the yield of barley in the year 1990 in grams per unit area. One tonne = 1 000 000 g.
(a)(iii) [2] The list contains statements that describe selective breeding of barley plants to increase yield. A Humans select barley plants with a high yield. B New barley plants are grown. C Offspring with a high yield are selected and bred together. D Pollination and fertilisation occurs. E Seeds form. F The process is repeated over many generations. Arrange the statements in the correct order to describe the process of selective breeding in barley plants. Two have been done for you. Complete Table 1 by writing the letters of the missing statements in the empty boxes.
(a)(iv) [3] State three other ways that humans can increase the yield of barley.
(b) [0] Barley can be grown as a monoculture.
(b)(i) [1] Describe what is meant by the term monoculture.
(b)(ii) [2] State one advantage and one disadvantage of growing crops as monocultures.
-- mark scheme --
(a)(i) [2] B ; | steepest (part of) curve / largest rise in yield, about 2.9 tonnes per unit area (5.2 - 2.3 between 15 and 35 years after 1950) ; (marks are independent)
(a)(ii) [2] 5.5 (tonnes per unit area) read from the graph at 40 years after 1950 (= 1990) ; | 5 500 000 (g per unit area) ; (value read from graph x 1 000 000, ecf from previous step)
(a)(iii) [2] D in position 2 and E in position 3 (order A, D, E, B ) | C in position 5 and F in position 6 (order  B, C, F) ; (full correct sequence: A D E B C F)
(a)(iv) [3] any three from: use (named) fertilisers ; use (named) insecticides / pesticides ; use (named) herbicides ; | use GM seeds ; use irrigation / drainage ; deter animals that eat barley ; | AVP ; e.g. crop rotation / plant seeds in drills / cover seeds with soil / plant at optimal spacing / plant as a monoculture
(b) [0] 
(b)(i) [1] idea of only one type of plant grown / single crop grown / AW ;
(b)(ii) [2] max 1 advantage: allows large area of land to be used efficiently ; increases (overall) yield ; allows machinery to be used ; allows farmers to specialise ; AVP e.g. cheaper / costs less ; | max 1 disadvantage: increases insect pests ; increases risk of disease ; risks total crop failure ; reduces biodiversity / AW e.g. loss of habitats / reduces food for pollinators ; depletes soil nutrients ; AVP e.g. ref to pollution ;
```
changed: time span 1945 to 2020 -> 1950 to 2015; year used in calculation 2000 -> 1990; yield read from graph 6.4 -> 5.5 tonnes per unit area; answer 6400 kg -> 5 500 000 g; conversion 1000 kg per tonne replaced by asking for grams (1 000 000 g per tonne) so that 1000 no longer appears; graph points re-derived and A, B, C defined by year ranges because labels cannot be drawn; x-axis shown as years after 1950; repair: added Table 1 with empty cells for part (a)(iii) so the table answer can be completed, and reworded (a)(iii) to refer to Table 1
notes: check: corrected after the checks found: part (a)(iii) asks the student to complete Table 1, but the table has no empty cells; check: the solver raised a concern: Fig. 1 has no data point at 1990 (40 years after 1950 is 1990, and the curve gives 5.5, so it is fine), but the Table 1 statement in position 1 is given as A while the period labels A, B and C in the...; check: skills or steps differ from the original (Part (a)(ii) changes the unit from kg to g (factor 1 000 000) and the year 1990 has no plotted point, so the value must be read at 40 years...); check: the mark scheme was corrected after review ((a)(i) 'largest rise in yield (about 2.9 tonnes)' is wrong: B is 1965 to 1985, i.e. 15 to 35 years, and the yield rises...); check: the mark scheme was corrected after review ((a)(ii) says 'read at 40 years after 1950', but 1990 is 40 years after 1950, so the reading of 5.5 is correct. In...); check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (The reviewer found no actual error: B (15 to 35 years) has the largest rise (5.2 - 2.3 = 2.9 against about 1.0 in A and 1.1 in C), 1990 is...)
**Variant 2: OK** (solver: concern, blind score 12/12)
**Rewritten**
```
Barley is a crop plant. Fig. 1 shows the yield of barley per unit area of crops grown between 1955 and 2010. The x-axis shows the number of years after 1955. Three periods are used: A is 1955 to 1965, B is 1965 to 1985 and C is 1985 to 2010.
box 1 | box 2 | box 3 | box 4 | box 5 | box 6
A |  |  | B |  | 
[figure] graph, x: years after 1955 / years (0 to 60), y: yield of barley / tonnes per unit area (0 to 8), crosses at (0, 1.1); (10, 1.6); (15, 2.2); (20, 3); (25, 3.9);
(a)(i) [2] Selective breeding of barley plants has increased the yield of barley. Identify the period, A, B or C, when the largest increase in yield occurred. Explain how you made your choice.
(a)(ii) [2] Using the information in Fig. 1, calculate the yield of barley in the year 1985 in grams per unit area. One tonne = 1 000 000 g.
(a)(iii) [2] The list contains statements that describe selective breeding of barley plants to increase yield. A Humans select barley plants with a high yield. B New barley plants are grown. C Offspring with a high yield are selected and bred together. D Pollination and fertilisation occurs. E Seeds form. F The process is repeated over many generations. Arrange the statements in the correct order to describe the process of selective breeding in barley plants. Two have been done for you. Complete Table 1 by writing one letter in each empty box.
(a)(iv) [3] State three other ways that humans can increase the yield of barley.
(b) [0] Barley can be grown as a monoculture.
(b)(i) [1] Describe what is meant by the term monoculture.
(b)(ii) [2] State one advantage and one disadvantage of growing crops as monocultures.
-- mark scheme --
(a)(i) [2] B ; | steepest (part of) curve / largest rise in yield (about 3.1 tonnes) ; (marks are independent)
(a)(ii) [2] 4.7 (tonnes per unit area) read from the graph at 30 years after 1955 (1985) ; | 4 700 000 (g per unit area) (value from graph x 1 000 000; ecf from an incorrect reading) ;
(a)(iii) [2] D in box 2 and E in box 3 (both correct for the mark) ; | C in box 5 and F in box 6 (both correct for the mark) ;
(a)(iv) [3] any three from: use (named) fertilisers ; use (named) insecticides / pesticides ; use (named) herbicides ; | use GM seeds ; use irrigation / drainage ; deter animals that eat barley ; | AVP ; e.g. crop rotation / plant seeds in drills / cover seeds with soil / plant at optimal spacing / plant as a monoculture
(b) [0] 
(b)(i) [1] idea of only one type of plant grown / single crop grown / AW ;
(b)(ii) [2] max 1 advantage: allows large area of land to be used efficiently ; increases (overall) yield ; allows machinery to be used ; allows farmers to specialise ; AVP e.g. cheaper / costs less ; | max 1 disadvantage: increases insect pests ; increases risk of disease ; risks total crop failure ; reduces biodiversity / AW e.g. loss of habitats / reduces food for pollinators ; depletes soil nutrients ; AVP e.g. ref to pollution ;
```
changed: time span 1945 to 2020 -> 1955 to 2010; year used in calculation 2000 -> 1985; yield read from graph 6.4 -> 4.7 tonnes per unit area; answer 6400 kg -> 4 700 000 g; conversion 1000 kg per tonne replaced by asking for grams (1 000 000 g per tonne) so that 1000 no longer appears; graph points re-derived and A, B, C defined by year ranges because labels cannot be drawn; x-axis shown as years after 1955; repair: (a)(iii) now has Table 1 with the six boxes, A and B filled in and four empty cells for the student to complete
notes: check: corrected after the checks found: part (a)(iii) asks the student to complete Table 1, but the table has no empty cells; check: the solver raised a concern: Table 1 shows A in box 1 and B in box 4. The list's own letter A is the start, but statement D (pollination) then E, B..., so the table is inferred; also the graph has no point at x=30 given in the...; check: skills or steps differ from the original (Part (a)(ii) changes the unit from kg to g and the year 1985 is read as 30 years after 1955, so the student must offset the axis and...); check: the mark scheme was corrected after review ((a)(ii) 1985 is 30 years after 1955, which is correct, and the value at 30 is 4.7, so 4 700 000 g is correct. (a)(i)...)

### numbers p4-594 (applicable: True, control right: True, 6 calls, $0.472)
**Original**
```
Scientists developed genetically modified (GM) maize.

Fig. 3.1 shows the mass of GM maize grown in one country from 2000 to 2015.
[figure] Bar chart. x-axis: year, 2000 to 2015, one bar per year. y-axis: mass of GM maize / million tonnes, scale 0 to 350 with labels at 0, 50, 100, 150, 200, 250, 300
(a) [3] Calculate the percentage increase in the mass of GM maize grown between 2000 and 2015.

Give your answer to two significant figures.

Space for working.
(b) [0] To develop GM maize, a gene for producing a natural insecticide was taken from a bacterium and transferred into maize plant cells.
(b)(i) [1] Genes are found at specific positions on a biological molecule.

State the name of this biological molecule.
(b)(ii) [2] Scientists who develop GM crop plants breed them for many generations before allowing farmers to grow the crop plants.

Suggest why scientists breed the GM crop plants for many generations.
(b)(iii) [6] Human proteins can also be made using bacteria that have been genetically modified.

Describe how a gene can be transferred from one organism to another using genetic modification.
(c) [0] Some people are worried that GM crops could pollinate wild plants.
(c)(i) [1] Suggest how pollination between GM crops and wild plants could be prevented.
(c)(ii) [2] State two advantages of GM crops other than insect resistance.
1
2
-- mark scheme --
(a) [3] 310 (%) ;;; | MP1 correct readings from graph (80 and 325±2) | MP2 correct calculation to any number of significant figures e.g. 306.25% | MP3 correct rounding to two significant figures from their calculation | ecf from previous step
(b)(i) [1] DNA ;
(b)(ii) [2] any two from: | 1 to check (that the GM crops) inherit / have / express, gene / allele (to produce insect resistance) ; | 2 to check (that the GM crops) have the same / a high enough yield / good (described) quality product / AW ; | 3 to check (that the GM crops) can grow in, intended / different environments / AW ; | 4 to check the gene / allele / GM / crop / plant, does not cause any unexpected / unwanted, effects / AW ; | 5 idea of building up a large quantity of, seed / plants / crops (to sell to farmers) ; | MP1 A all offspring show the gene in the phenotype
(b)(iii) [6] any six from: | 1 section of DNA / gene / allele, is isolated / cut / AW (from one organism's chromosome / DNA) ; | 2 restriction enzymes used (to cut / isolate, gene / DNA / plasmid) ; | 3 bacterial plasmid DNA and section of (one organism's) DNA / gene, cut with the same (restriction) enzyme ; | 4 sticky ends formed (when restriction enzymes are used) ; | 5 (sticky) ends / base pairs (of bacterial plasmid DNA and other organism DNA) are complementary ; | 6 section of (one organism's) DNA / gene / allele, is inserted into (bacterial) plasmid (DNA) ; | 7 (DNA) ligase used (to insert, gene / DNA, into plasmid) ; | 8 recombinant, plasmid / DNA, is formed (when, gene / DNA, and plasmid are joined) ; | 9 (recombinant / plasmid, DNA) inserted into, bacteria / another cell / organism ; | 10 AVP; multiplication / reproduction / division / growth, of (GM) bacteria OR use of a fermenter for (GM) (for multiplication of bacteria) OR protein from (one organism's) gene / allele, made / expressed, in (GM) bacteria
(c)(i) [1] any one from: | 1 isolate / separate, (GM) crops and wild plants ; | 2 grow (GM) crops in glasshouses ; | 3 cover flowers (of GM crop) ; | 4 remove, stamens / anthers / pollen (of GM crop) ; | 5 plant another species around the (GM) crop ; | MP4 A use sterile GM crops
(c)(ii) [2] any two from: | 1,2 confer resistance to, herbicides / pesticides / disease / salinity / cold / hot / drought / wind (e.g. thicker stems) / heavy metals ;; | 3 provide additional, nutrients / AW (to humans) ; | 4 improved, yield / shelf life (of product) / flavour / quantity / appearance / AW ; | 5 reduced pollution OR less / no, use of, fertiliser / pesticides ; | MP4 A improved taste / grow faster
```
**Variant 1: OK** (solver: agree, blind score 15/15)
**Rewritten**
```
Scientists developed genetically modified (GM) maize.

Fig. 1 shows the mass of GM maize grown in one country from 1998 to 2013. On the x-axis, 0 represents the year 1998 and 15 represents the year 2013.
[figure] graph, x: time since 1998 / years (0 to 15), y: mass of GM maize / million tonnes (0 to 350), crosses at (0, 60); (1, 72); (2, 95); (3, 118); (4, 140); (5, 165)
(a) [3] Calculate the percentage increase in the mass of GM maize grown between 1998 and 2013.

Give your answer to two significant figures.

Space for working.
(b) [0] To develop GM maize, a gene for producing a natural insecticide was taken from a bacterium and transferred into maize plant cells.
(b)(i) [1] Genes are found at specific positions on a biological molecule.

State the name of this biological molecule.
(b)(ii) [2] Scientists who develop GM crop plants breed them for many generations before allowing farmers to grow the crop plants.

Suggest why scientists breed the GM crop plants for many generations.
(b)(iii) [6] Human proteins can also be made using bacteria that have been genetically modified.

Describe how a gene can be transferred from one organism to another using genetic modification.
(c) [0] Some people are worried that GM crops could pollinate wild plants.
(c)(i) [1] Suggest how pollination between GM crops and wild plants could be prevented.
(c)(ii) [2] State two advantages of GM crops other than insect resistance.
1
2
-- mark scheme --
(a) [3] MP1 correct readings from graph (60 and 290 ±2) | MP2 correct calculation to any number of significant figures, e.g. 383.3 (%) ; ecf from previous step | MP3 correct rounding to two significant figures from their calculation = 380 (%) ; ecf from previous step
(b) [0] 
(b)(i) [1] DNA ;
(b)(ii) [2] any two from: 1 to check (that the GM crops) inherit / have / express, gene / allele (to produce insect resistance) ; 2 to check the GM crops have the same / a high enough yield / good quality product / AW ; 3 to check the GM crops can grow in intended / different environments / AW ; 4 to check the gene / GM crop does not cause any unexpected / unwanted effects / AW ; 5 idea of building up a large quantity of seed / plants / crops (to sell to farmers) ; A all offspring show the gene in the phenotype (first mark point) | second mark from the list above, different from the first ;
(b)(iii) [6] any six from: 1 section of DNA / gene / allele is isolated / cut / AW (from one organism's chromosome / DNA) ; | 2 restriction enzymes used (to cut / isolate gene / DNA / plasmid) ; | 3 bacterial plasmid DNA and the gene / DNA cut with the same (restriction) enzyme ; | 4 sticky ends formed (when restriction enzymes are used) ; | 5 (sticky) ends / base pairs of plasmid and other DNA are complementary ; | 6 gene inserted into (bacterial) plasmid ; 7 (DNA) ligase used to join gene and plasmid ; 8 recombinant plasmid / DNA is formed ; 9 recombinant plasmid inserted into bacteria / another cell / organism ; 10 AVP e.g. multiplication of GM bacteria / use of a fermenter / protein made / expressed in GM bacteria (any one of these gains the sixth mark if not already awarded) ;
(c) [0] 
(c)(i) [1] any one from: 1 isolate / separate (GM) crops and wild plants ; 2 grow (GM) crops in glasshouses ; 3 cover flowers (of GM crop) ; 4 remove stamens / anthers / pollen (of GM crop) ; 5 plant another species around the (GM) crop ; A use sterile GM crops
(c)(ii) [2] any two from: 1,2 confer resistance to herbicides / pesticides / disease / salinity / cold / hot / drought / wind / heavy metals ; | 3 provide additional nutrients / AW (to humans) ; 4 improved yield / shelf life / flavour / quantity / appearance / AW ; 5 reduced pollution OR less / no use of fertiliser / pesticides ; A improved taste / grow faster (second mark from this list or the first mark point)
```
changed: start year 2000 -> 1998; end year 2015 -> 2013 (suggested values 1226 and 3183 are unrealistic as years); mass in first year 80 -> 60 million tonnes; mass in last year 325 -> 290 million tonnes; all intermediate graph values changed; answer 310% -> 380%
**Variant 2: OK** (solver: agree, blind score 15/15)
**Rewritten**
```
Scientists developed genetically modified (GM) maize.

Fig. 1 shows the mass of GM maize grown in one country from 2003 to 2018. On the x-axis, 0 represents the year 2003 and 15 represents the year 2018.
[figure] graph, x: time since 2003 / years (0 to 15), y: mass of GM maize / million tonnes (0 to 300), crosses at (0, 95); (1, 100); (2, 108); (3, 120); (4, 134); (5, 15
(a) [3] Calculate the percentage increase in the mass of GM maize grown between 2003 and 2018.

Give your answer to two significant figures.

Space for working.
(b) [0] To develop GM maize, a gene for producing a natural insecticide was taken from a bacterium and transferred into maize plant cells.
(b)(i) [1] Genes are found at specific positions on a biological molecule.

State the name of this biological molecule.
(b)(ii) [2] Scientists who develop GM crop plants breed them for many generations before allowing farmers to grow the crop plants.

Suggest why scientists breed the GM crop plants for many generations.
(b)(iii) [6] Human proteins can also be made using bacteria that have been genetically modified.

Describe how a gene can be transferred from one organism to another using genetic modification.
(c) [0] Some people are worried that GM crops could pollinate wild plants.
(c)(i) [1] Suggest how pollination between GM crops and wild plants could be prevented.
(c)(ii) [2] State two advantages of GM crops other than insect resistance.
1
2
-- mark scheme --
(a) [3] MP1 correct readings from graph (95 and 240 ±2) | MP2 correct calculation to any number of significant figures, e.g. 152.6 (%) ; ecf from previous step | MP3 correct rounding to two significant figures from their calculation = 150 (%) ; ecf from previous step
(b) [0] 
(b)(i) [1] DNA ;
(b)(ii) [2] any two from: 1 to check (that the GM crops) inherit / have / express, gene / allele (to produce insect resistance) ; 2 to check the GM crops have the same / a high enough yield / good quality product / AW ; 3 to check the GM crops can grow in intended / different environments / AW ; 4 to check the gene / GM crop does not cause any unexpected / unwanted effects / AW ; 5 idea of building up a large quantity of seed / plants / crops (to sell to farmers) ; A all offspring show the gene in the phenotype (first mark point) | second mark from the list above, different from the first ;
(b)(iii) [6] any six from: 1 section of DNA / gene / allele is isolated / cut / AW (from one organism's chromosome / DNA) ; | 2 restriction enzymes used (to cut / isolate gene / DNA / plasmid) ; | 3 bacterial plasmid DNA and the gene / DNA cut with the same (restriction) enzyme ; | 4 sticky ends formed (when restriction enzymes are used) ; | 5 (sticky) ends / base pairs of plasmid and other DNA are complementary ; | 6 gene inserted into (bacterial) plasmid ; 7 (DNA) ligase used to join gene and plasmid ; 8 recombinant plasmid / DNA is formed ; 9 recombinant plasmid inserted into bacteria / another cell / organism ; 10 AVP e.g. multiplication of GM bacteria / use of a fermenter / protein made / expressed in GM bacteria (any one of these gains the sixth mark if not already awarded) ;
(c) [0] 
(c)(i) [1] any one from: 1 isolate / separate (GM) crops and wild plants ; 2 grow (GM) crops in glasshouses ; 3 cover flowers (of GM crop) ; 4 remove stamens / anthers / pollen (of GM crop) ; 5 plant another species around the (GM) crop ; A use sterile GM crops
(c)(ii) [2] any two from: 1,2 confer resistance to herbicides / pesticides / disease / salinity / cold / hot / drought / wind / heavy metals ; | 3 provide additional nutrients / AW (to humans) ; 4 improved yield / shelf life / flavour / quantity / appearance / AW ; 5 reduced pollution OR less / no use of fertiliser / pesticides ; A improved taste / grow faster (second mark from this list or the first mark point)
```
changed: start year 2000 -> 2003; end year 2015 -> 2018 (suggested values 1336 and 1127 are unrealistic as years); mass in first year 80 -> 95 million tonnes; mass in last year 325 -> 240 million tonnes; all intermediate graph values changed; y-axis maximum 350 -> 300; answer 310% -> 150%

### numbers p4-609 (applicable: False, control right: None, 1 calls, $0.042)
**Original**
```
species | numbers of each species in the samples: river A | numbers of each species in the samples: river B
freshwater shrimp | 97 | 1
bloodworm | 15 | 27
sludge worm | 2 | 74
[figure] Bar chart of the population of red king crabs in an area of ocean, 1995 to 2010. x-axis: year (1995 to 2010). y-axis: population of red king crabs / thousand, s
(a) [0] Aquatic ecosystems can be polluted by excess fertiliser.

Fertiliser contains nitrate ions.
(a)(i) [1] State one substance that plants make, using nitrate ions.
(a)(ii) [3] Describe the effects of excess fertiliser on aquatic ecosystems.
(b) [0] Students investigated the populations of three species in two rivers, A and B.

River B was contaminated with untreated sewage.

The students took samples from the rivers, and counted the numbers of each species in each sample.

Table 6.1 shows the results.
(b)(i) [3] Describe the differences in the populations of the species in river A and in river B in Table 6.1.
(b)(ii) [1] Suggest which species in Table 6.1 is the least tolerant of pollution.
(c) [0] Fig. 6.1 shows the population of red king crabs in an area of ocean between 1995 and 2010.
(c)(i) [3] Complete the sentences to describe the data shown in Fig. 6.1.

Overall the population size increased and then decreased.

In 1998, the population size of red king crabs was ............ .

The largest population size of red king crabs was in the year ............ .

The population size in 1995 was the same as the population size in the year ............ .
(c)(ii) [3] Using the data in Fig. 6.1, calculate the percentage increase in the red king crab population between 1995 and 1999.

Give your answer to the nearest whole number.
-- mark scheme --
(a)(i) [1] (for making) amino acids / protein / AVP ; | e.g. enzymes
(a)(ii) [3] any three from: | (named aquatic) algae / plants, grow faster ; | (aquatic) animals / organisms / aquatic life, die ; | lack of oxygen in water ; | decrease of biodiversity ; | AVP ; e.g. bacteria or decomposers use up oxygen
(b)(i) [3] any three from: | more freshwater shrimps in river A ; ora | more bloodworms in river B ; ora | more sludge worms in river B / very few sludge worms in river A ; | more organisms in river A ; ora | more worms in river B ; ora | difference in bloodworm populations is smaller (than the other species) ; | the highest population anywhere is shrimps in river A ; | data quote ;
(b)(ii) [1] (freshwater) shrimp ;
(c)(i) [3] 24 000 ; | 2000 ; | 2004 ;
(c)(ii) [3] 333 (%) ; | MP1 correct values selected from the graph | MP2 correct calculation to any number of decimal places e.g. (40 000 / 12 000) x 100 = 333.3 recurring | MP3 correct rounding to a whole number | ecf from previous step
```
Not applicable: Fig. 1 is a bar chart of population against calendar year. The only drawable graph is a point plot with axes starting at 0, so years such as 1995 to 2010 cannot be shown faithfully as bars, and the su

### numbers p4-640 (applicable: True, control right: False, 6 calls, $0.264)
**Original**
```
Chickens are birds that are bred by farmers to produce eggs and meat. Modern farmed chickens are very different from the red junglefowl that is their wild ancestor.

Table 2.1 describes some of the characteristics of red junglefowl and farmed chickens.
type of bird | mean body mass/g | mean number of eggs per year | mean mass of pectoral muscle/g | mean age at maturity/days
red junglefowl | 775 | 12 | 91 | 142
chicken | 4090 | 160 | 437 | 59
(a)(i) [3] Using Table 2.1, calculate the percentage change in the mean body mass from the red junglefowl to the chicken.

Give your answer to three significant figures.

Space for working.
(a)(ii) [2] Suggest reasons why farmers have selectively bred chickens to reach maturity faster than red junglefowl.
(a)(iii) [3] Describe how a farmer could breed chickens with a larger body mass.
(b) [6] Chicken faeces can be used as a fertiliser.

Chicken faeces spread on agricultural land near lakes can act as a pollutant, and cause the destruction of the freshwater habitat.

Explain how the use of chicken faeces near freshwater lakes can lead to habitat destruction.
(c) [3] Chicken waste contains a substance that is similar to urea.

Explain how urea is made in humans.
-- mark scheme --
(a)(i) [3] 428 (%) ;;; | MP1 correct selection of data i.e. 4090 and 775 OR 3315 and 775 | MP2 correct calculation to any number of significant figures e.g. ((4090 - 775) ÷ 775) × 100 = 427.742 | MP3 correct rounding to three significant figures; ecf from previous MP
(a)(ii) [2] any two from: | 1 (chickens) can produce eggs, sooner / at an earlier age / younger / AW ; ora | 2 chicken reach, saleable size / have (more) meat, sooner / at an earlier age / younger / AW ; ora | 3 (chickens) can produce, chickens / chicks / offspring, sooner / at an earlier age / younger / AW ; ora | 4 increased / AW, profit ; ora | 5 AVP ; e.g. to meet (high) demand for human consumption
(a)(iii) [3] 1 breed / cross, chickens with the large(st) body mass together ; | 2 select offspring with the large(st) body mass to breed together ; | 3 (this process is) repeated for (many) generations ; | 4 AVP ; e.g. ref. to artificial insemination
(b) [6] any six from: | 1 run-off / washed into freshwater / AW ; | 2 chicken manure contains (increased availability of), nitrate / (mineral) ions ; | 3 eutrophication ; | 4 increased / rapid, growth of, producers / AW ; | 5 increased decomposition of dead, producers / AW ; | 6 increased aerobic respiration by (decomposers) ; | 7 (increased respiration causes a) reduction in (dissolved) oxygen (in water) ; | 8 death / migration / AW, of, (named aquatic) organisms requiring (dissolved) oxygen ; | 9 AVP ;; e.g. (algal bloom / AW) results in other (named) limiting factors of photosynthesis / spread of diseases from faeces in water
(c) [3] any three from: | deamination ; | of excess amino acids ; | (deamination) in the liver ; | the removal of the nitrogen-containing part (of the amino acid) ;
```
**Variant 1: OK** (solver: uncertain, blind score 17/17)
**Rewritten**
```
Chickens are birds that are bred by farmers to produce eggs and meat. Modern farmed chickens are very different from the red junglefowl that is their wild ancestor.

Table 1 describes some of the characteristics of red junglefowl and farmed chickens.
type of bird | mean body mass / g | mean number of eggs per year | mean mass of pectoral muscle / g | mean age at maturity / days
red junglefowl | 1223 | 8 | 110 | 79
chicken | 5448 | 106 | 554 | 31
(a)(i) [3] Using Table 1, calculate the percentage change in the mean body mass from the red junglefowl to the chicken.

Give your answer to three significant figures.
(a)(ii) [2] Suggest reasons why farmers have selectively bred chickens to reach maturity faster than red junglefowl.
(a)(iii) [3] Describe how a farmer could breed chickens with a larger body mass.
(b) [6] Chicken faeces can be used as a fertiliser.

Chicken faeces spread on agricultural land near lakes can act as a pollutant, and cause the destruction of the freshwater habitat.

Explain how the use of chicken faeces near freshwater lakes can lead to habitat destruction.
(c) [3] Chicken waste contains a substance that is similar to urea.

Explain how urea is made in humans.
-- mark scheme --
(a)(i) [3] MP1 correct selection of data i.e. 5448 and 1223 OR 4225 and 1223 | MP2 correct calculation to any number of significant figures e.g. ((5448 - 1223) ÷ 1223) × 100 = 345.46 | MP3 correct rounding to three significant figures: 345 (%); ecf from previous MP
(a)(ii) [2] any two from: (chickens) can produce eggs, sooner / at an earlier age / younger / AW ; ora; chicken reach saleable size / have (more) meat, sooner / at an earlier age / younger / AW ; ora; (chickens) can produce chicks / offspring sooner / at an earlier age / AW ; ora | increased / AW profit ; ora (max 2 marks from the list; AVP e.g. to meet (high) demand for human consumption)
(a)(iii) [3] breed / cross chickens with the large(st) body mass together ; | select offspring with the large(st) body mass to breed together ; | (this process is) repeated for (many) generations ; (AVP e.g. ref. to artificial insemination)
(b) [6] run-off / washed into freshwater / AW ; | chicken manure contains (increased availability of) nitrate / (mineral) ions ; | eutrophication ; | increased / rapid growth of producers / AW ; | increased decomposition of dead producers / AW ; | increased aerobic respiration by (decomposers) ; (reduction in dissolved oxygen ; death / migration of named aquatic organisms requiring oxygen ; AVP e.g. algal bloom blocks light / spread of diseases from faeces: any six points from the whole list)
(c) [3] deamination ; | of excess amino acids ; | (deamination) in the liver ; OR the removal of the nitrogen-containing part (of the amino acid) ;
```
changed: red junglefowl mean body mass 775 g -> 1223 g; chicken mean body mass 4090 g -> 5448 g; junglefowl eggs per year 12 -> 8; chicken eggs per year 160 -> 106; junglefowl pectoral muscle 91 g -> 110 g; chicken pectoral muscle 437 g -> 554 g; junglefowl age at maturity 142 -> 79 days; chicken age at maturity 59 -> 31 days; answer to (a)(i) 428 % -> 345 %
**Variant 2: OK** (solver: uncertain, blind score 15/17)
**Rewritten**
```
Chickens are birds that are bred by farmers to produce eggs and meat. Modern farmed chickens are very different from the red junglefowl that is their wild ancestor.

Table 1 describes some of the characteristics of red junglefowl and farmed chickens.
type of bird | mean body mass / g | mean number of eggs per year | mean mass of pectoral muscle / g | mean age at maturity / days
red junglefowl | 612 | 7 | 72 | 63
chicken | 2168 | 116 | 523 | 73
(a)(i) [3] Using Table 1, calculate the percentage change in the mean body mass from the red junglefowl to the chicken.

Give your answer to three significant figures.
(a)(ii) [2] Suggest reasons why farmers have selectively bred chickens to reach maturity faster than red junglefowl.
(a)(iii) [3] Describe how a farmer could breed chickens with a larger body mass.
(b) [6] Chicken faeces can be used as a fertiliser.

Chicken faeces spread on agricultural land near lakes can act as a pollutant, and cause the destruction of the freshwater habitat.

Explain how the use of chicken faeces near freshwater lakes can lead to habitat destruction.
(c) [3] Chicken waste contains a substance that is similar to urea.

Explain how urea is made in humans.
-- mark scheme --
(a)(i) [3] MP1 correct selection of data i.e. 2168 and 612 OR 1556 and 612 | MP2 correct calculation to any number of significant figures e.g. ((2168 - 612) ÷ 612) × 100 = 254.25 | MP3 correct rounding to three significant figures: 254 (%); ecf from previous MP
(a)(ii) [2] any two from: (chickens) can produce eggs, sooner / at an earlier age / younger / AW ; ora; chicken reach saleable size / have (more) meat, sooner / at an earlier age / younger / AW ; ora; (chickens) can produce chicks / offspring sooner / at an earlier age / AW ; ora | increased / AW profit ; ora (max 2 marks from the list; AVP e.g. to meet (high) demand for human consumption)
(a)(iii) [3] breed / cross chickens with the large(st) body mass together ; | select offspring with the large(st) body mass to breed together ; | (this process is) repeated for (many) generations ; (AVP e.g. ref. to artificial insemination)
(b) [6] run-off / washed into freshwater / AW ; | chicken manure contains (increased availability of) nitrate / (mineral) ions ; | eutrophication ; | increased / rapid growth of producers / AW ; | increased decomposition of dead producers / AW ; | increased aerobic respiration by (decomposers) ; (reduction in dissolved oxygen ; death / migration of named aquatic organisms requiring oxygen ; AVP e.g. algal bloom blocks light / spread of diseases from faeces: any six points from the whole list)
(c) [3] deamination ; | of excess amino acids ; | (deamination) in the liver ; OR the removal of the nitrogen-containing part (of the amino acid) ;
```
changed: red junglefowl mean body mass 775 g -> 612 g; chicken mean body mass 4090 g -> 2168 g; junglefowl eggs per year 12 -> 7; chicken eggs per year 160 -> 116; junglefowl pectoral muscle 91 g -> 72 g; chicken pectoral muscle 437 g -> 523 g; junglefowl age at maturity 142 -> 63 days; chicken age at maturity 59 -> 73 days; answer to (a)(i) 428 % -> 254 %
notes: check: skills or steps differ from the original (In the table the chicken's mean age at maturity (73 days) is higher than the red junglefowl's (63 days), which contradicts part (a)(ii)...)
