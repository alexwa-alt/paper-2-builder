# Make alternatives, phase 2 pilot (biology-p2, 27 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.14** (75,400 tokens in, 11,143 out, 44 calls) in 1.8 minutes.

## numbers

- Questions tried: 12; the AI judged 10 applicable (not applicable: {'Answer is a biological fact (zygote is diploid); no calculation, and chromosome ': 1, 'Answer relies on biological reasoning (diploid zygote), not a calculation from g': 1}).
- Variants written (excluding spares): 31; passed every check: **18**; solver agreed: 18; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 10 of 10.
- Cost: US$0.120 (about US$0.010 per question).
- Reasons variants failed:
  - 4 x the correct option moved to another letter
  - 3 x the correct answer is (almost) the same number as the original's
  - 3 x duplicate of another variant
  - 2 x no quantity changed by at least 10%
  - 1 x solver: The question text omits the actual question line ('What is the actual length of the insect?'), though 
  - 1 x solver: The options A-D are listed twice (duplicated), but the content is identical and only one option is cor

## context

- Questions tried: 15; the AI judged 1 applicable (not applicable: {'Tests recall of DNA complementary base pairing; any new context would still be D': 1, 'Tests recall of the named process of transpiration and its structures; changing ': 1, 'Tests recall of a specific biological fact (lactic acid removal in the liver by ': 1, 'Tests recall of a specific biology concept (clones are genetically identical, so': 1, 'Tests recall of the named example sickle cell anaemia and its link to malaria re': 1, 'Tests recall of the specific effect of deforestation on atmospheric carbon dioxi': 1, 'Tests recall of a specific organ (small intestine) for absorption; changing the ': 1, 'Tests recall of a specific named process in a named organism (yeast); changing t': 1, 'Tests recall of named plant structures in the water pathway; changing the contex': 1, 'Tests recall of a named structure (alveoli) and which life characteristic it rep': 1, 'Tests pure recall of which blood component produces antibodies; changing context': 1, 'Tests recall of a named substance (lignin in xylem walls); changing the context ': 1, 'Tests recall of the natural selection explanation for the named giraffe example;': 1, 'Tests pure recall of what a gene codes for; changing the context would not chang': 1}).
- Variants written (excluding spares): 2; passed every check: **2**; solver agreed: 2; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 1 of 1.
- Cost: US$0.023 (about US$0.002 per question).
- Reasons variants failed:

## Every question

### numbers q136 (applicable: True, control right: True, $0.032)
**Original**
```
The diameter of an egg cell from a frog is 2.5 mm.

The diameter of an egg cell from a human is 120 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×2
B  ×21
C  ×48
D  ×300
answer B
```
**Variant 1: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The diameter of an egg cell from a frog is 3.0 mm.

The diameter of an egg cell from a human is 150 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×2
B  ×20
C  ×50
D  ×300
answer B
expression: f*1000/h   f: 2.5 -> 3 mm, h: 120 -> 150 μm
```
**Variant 2: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The diameter of an egg cell from a frog is 1.8 mm.

The diameter of an egg cell from a human is 90 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×2
B  ×20
C  ×50
D  ×200
answer B
expression: f*1000/h   f: 2.5 -> 1.8 mm, h: 120 -> 90 μm
```
**Variant 3: OK** (solver: agree)
```
The diameter of an egg cell from a frog is 3.6 mm.

The diameter of an egg cell from a human is 240 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×1.5
B  ×15
C  ×67
D  ×864
answer B
expression: 1000*f/h   f: 2.5 -> 3.6 mm, h: 120 -> 240 μm
```
**Variant 4: OK** (solver: agree)
```
The diameter of an egg cell from a frog is 1.2 mm.

The diameter of an egg cell from a human is 150 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×0.8
B  ×8
C  ×125
D  ×180
answer B
expression: 1000*f/h   f: 2.5 -> 1.2 mm, h: 120 -> 150 μm
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
The diameter of an egg cell from a frog is 1.4 mm.

The diameter of an egg cell from a human is 200 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×0.7
B  ×7
C  ×143
D  ×280
answer B
expression: 1000*f/h   f: 2.5 -> 1.4 mm, h: 120 -> 200 μm
```

### numbers q151 (applicable: True, control right: True, $0.006)
**Original**
```
The length of a specimen in a photograph is 45 mm. Its actual length is 25 mm.

What is the magnification of the photograph?
A  ×0.6
B  ×1.6
C  ×1.8
D  ×1125
answer C
```
**Variant 1: OK** (solver: agree)
```
The length of a specimen in a photograph is 60 mm. Its actual length is 20 mm.

What is the magnification of the photograph?
A  ×0.33
B  ×2.0
C  ×3.0
D  ×1200
answer C
expression: p/a   p: 45 -> 60 mm, a: 25 -> 20 mm
```
**Variant 2: OK** (solver: agree)
```
The length of a specimen in a photograph is 72 mm. Its actual length is 18 mm.

What is the magnification of the photograph?
A  ×0.25
B  ×3.0
C  ×4.0
D  ×1296
answer C
expression: p/a   p: 45 -> 72 mm, a: 25 -> 18 mm
```

### numbers q227 (applicable: True, control right: True, $0.008)
**Original**
```
In a length of DNA, 20% of the bases were T.

What is the percentage of base G in this length of DNA?
A  10%
B  20%
C  30%
D  80%
answer C
```
**Variant 1: FAILED: the correct option moved to another letter** (solver: n/a)
```
In a length of DNA, 15% of the bases were T.

What is the percentage of base G in this length of DNA?
A  15%
B  35%
C  30%
D  85%
answer B
expression: 50-T   T: 20 -> 15 %
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
In a length of DNA, 15% of the bases were T.

What is the percentage of base G in this length of DNA?
A  15%
B  25%
C  35%
D  85%
answer C
expression: 50-T   T: 20 -> 15 %
```
**Variant 3: FAILED: the correct option moved to another letter** (solver: n/a)
```
In a length of DNA, 28% of the bases were T.

What is the percentage of base G in this length of DNA?
A  22%
B  28%
C  44%
D  72%
answer A
expression: 50-T   T: 20 -> 28 %
```
**Variant 4: OK** (solver: agree)
```
In a length of DNA, 32% of the bases were T.

What is the percentage of base G in this length of DNA?
A  16%
B  32%
C  18%
D  68%
answer C
expression: 50-T   T: 20 -> 32 %
```

### numbers q1060 (applicable: True, control right: True, $0.006)
**Original**
```
Pangolins are mammals. One species of pangolin has 40 chromosomes per body cell. How many chromosomes will a sperm cell from this species of pangolin have?
A  10
B  20
C  40
D  50
answer B
```
**Variant 1: OK** (solver: agree)
```
Pangolins are mammals. One species of pangolin has 36 chromosomes per body cell. How many chromosomes will a sperm cell from this species of pangolin have?
A  9
B  18
C  36
D  46
answer B
expression: n/2   n: 40 -> 36 
```
**Variant 2: OK** (solver: agree)
```
Pangolins are mammals. One species of pangolin has 48 chromosomes per body cell. How many chromosomes will a sperm cell from this species of pangolin have?
A  12
B  24
C  48
D  58
answer B
expression: n/2   n: 40 -> 48 
```

### numbers q1078 (applicable: False, control right: None, $0.001)
**Original**
```
The diploid number in Ovis aries (sheep) is 54.

How many chromosomes will there be in a zygote of this species?
A  0
B  27
C  54
D  108
answer C
```
Not applicable: Answer is a biological fact (zygote is diploid); no calculation, and chromosome numbers are not changeable inputs.

### numbers q1110 (applicable: True, control right: True, $0.005)
**Original**
```
Before meiosis takes place, a cell has 24 chromosomes.

How many chromosomes will be found in each of the cells that are produced by meiosis?
A  6
B  12
C  24
D  48
answer B
```
**Variant 1: OK** (solver: agree)
```
Before meiosis takes place, a cell has 36 chromosomes.

How many chromosomes will be found in each of the cells that are produced by meiosis?
A  9
B  18
C  36
D  72
answer B
expression: n/2   n: 24 -> 36 
```
**Variant 2: OK** (solver: agree)
```
Before meiosis takes place, a cell has 14 chromosomes.

How many chromosomes will be found in each of the cells that are produced by meiosis?
A  3.5
B  7
C  14
D  28
answer B
expression: n/2   n: 24 -> 14 
```

### numbers q1123 (applicable: True, control right: True, $0.008)
**Original**
```
The diploid number for mice is 40 chromosomes.

How many chromosomes will be in a mouse cell formed by meiosis?
A  10
B  20
C  40
D  80
answer B
```
**Variant 1: FAILED: no quantity changed by at least 10%** (solver: n/a)
```
The diploid number for rats is 42 chromosomes.

How many chromosomes will be in a rat cell formed by meiosis?
A  10
B  21
C  42
D  84
answer B
expression: d/2   d: 40 -> 42 chromosomes
```
**Variant 2: OK** (solver: agree)
```
The diploid number for rabbits is 44 chromosomes.

How many chromosomes will be in a rabbit cell formed by meiosis?
A  11
B  22
C  44
D  88
answer B
expression: d/2   d: 40 -> 44 chromosomes
```
**Variant 3: FAILED: no quantity changed by at least 10%; duplicate of another variant** (solver: n/a)
```
The diploid number for rats is 42 chromosomes.

How many chromosomes will be in a rat cell formed by meiosis?
A  10
B  21
C  42
D  84
answer B
expression: d/2   d: 40 -> 42 chromosomes
```
**Variant 4: FAILED: duplicate of another variant** (solver: n/a)
```
The diploid number for rabbits is 44 chromosomes.

How many chromosomes will be in a rabbit cell formed by meiosis?
A  11
B  22
C  44
D  88
answer B
expression: d/2   d: 40 -> 44 chromosomes
```

### numbers q1125 (applicable: True, control right: True, $0.005)
**Original**
```
Cell X contains 16 chromosomes. It divides by meiosis.

How many chromosomes do each of the new cells contain?
A  4
B  8
C  16
D  32
answer B
```
**Variant 1: OK** (solver: agree)
```
Cell X contains 20 chromosomes. It divides by meiosis.

How many chromosomes do each of the new cells contain?
A  5
B  10
C  20
D  40
answer B
expression: n/2   n: 16 -> 20 
```
**Variant 2: OK** (solver: agree)
```
Cell X contains 24 chromosomes. It divides by meiosis.

How many chromosomes do each of the new cells contain?
A  6
B  12
C  24
D  48
answer B
expression: n/2   n: 16 -> 24 
```

### numbers q1179 (applicable: False, control right: None, $0.001)
**Original**
```
An alligator has 32 chromosomes in each of the cells of its nose.

How many chromosomes will an alligator zygote contain?
A  16
B  32
C  46
D  64
answer B
```
Not applicable: Answer relies on biological reasoning (diploid zygote), not a calculation from given values; options are not computed from changeable inputs.

### numbers q2341 (applicable: True, control right: True, $0.013)
**Original**
```
It is estimated that 90% of the energy which flows through living organisms in a food chain is lost between one trophic level and the next.

The producers in a food chain contain 1000 units of energy.

How many units will reach the quaternary consumers in the food chain?
A  0.1 units
B  1 unit
C  10 units
D  100 units
answer A
```
**Variant 1: OK** (solver: agree)
```
It is estimated that 80% of the energy which flows through living organisms in a food chain is lost between one trophic level and the next.

The producers in a food chain contain 5000 units of energy.

How many units will reach the quaternary consumers in the food chain?
A  8 units
B  40 units
C  200 units
D  1000 units
answer A
expression: E*(1-p/100)**4   p: 90 -> 80 %, E: 1000 -> 5000 units
```
**Variant 2: OK** (solver: agree)
```
It is estimated that 75% of the energy which flows through living organisms in a food chain is lost between one trophic level and the next.

The producers in a food chain contain 6400 units of energy.

How many units will reach the quaternary consumers in the food chain?
A  25 units
B  100 units
C  400 units
D  1600 units
answer A
expression: E*(1-p/100)**4   p: 90 -> 75 %, E: 1000 -> 6400 units
```

### numbers q3469 (applicable: True, control right: True, $0.012)
**Original**
```
The length of an insect in a diagram is 150 mm.

The magnification of the diagram is ×20.

What is the actual length of the insect?
A  0.13 mm
B  3.0 mm
C  7.5 mm
D  130 mm
answer C
```
**Variant 1: FAILED: the correct option moved to another letter** (solver: n/a)
```
The length of an insect in a diagram is 180 mm.

The magnification of the diagram is ×30.

What is the actual length of the insect?
A  0.17 mm
B  6.0 mm
C  150 mm
D  5400 mm
answer B
expression: L/M   L: 150 -> 180 mm, M: 20 -> 30 
```
**Variant 2: FAILED: the correct option moved to another letter** (solver: n/a)
```
The length of an insect in a diagram is 120 mm.

The magnification of the diagram is ×8.
A  0.07 mm
B  15 mm
C  96 mm
D  960 mm
answer B
expression: L/M   L: 150 -> 120 mm, M: 20 -> 8 
```
**Variant 3: OK** (solver: agree)
```
The length of an insect in a diagram is 120 mm.

The magnification of the diagram is ×15.

What is the actual length of the insect?
A  0.13 mm
B  1800 mm
C  8.0 mm
D  105 mm
answer C
expression: L/M   L: 150 -> 120 mm, M: 20 -> 15 times
```
**Variant 4: FAILED: solver: The question text omits the actual question line ('What is the actual length of the insect?'), though the intended meaning is clear.** (solver: problem)
```
The length of an insect in a diagram is 180 mm.

The magnification of the diagram is ×30.
A  0.17 mm
B  5400 mm
C  6.0 mm
D  150 mm
answer C
expression: L/M   L: 150 -> 180 mm, M: 20 -> 30 times
```
**Variant 5: OK** (solver: agree)
```
The length of an insect in a diagram is 96 mm.

The magnification of the diagram is ×12.

What is the actual length of the insect?
A  0.13 mm
B  1152 mm
C  8.0 mm
D  84 mm
answer C
expression: L/M   L: 150 -> 96 mm, M: 20 -> 12 times
```

### numbers q3543 (applicable: True, control right: True, $0.023)
**Original**
```
In ideal conditions, one species of bacterium can grow and divide every 15 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 90 minutes?
A  16
B  32
C  63
D  127
answer C
```
**Variant 1: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
In ideal conditions, one species of bacterium can grow and divide every 20 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 120 minutes?
A  32
B  64
C  63
D  127
A  32
B  64
C  63
D  127
answer C
expression: 2**(t/d)-1   d: 15 -> 20 minutes, t: 90 -> 120 minutes
notes: the wording changed a lot, not just the numbers
```
**Variant 2: FAILED: solver: The options A-D are listed twice (duplicated), but the content is identical and only one option is correct.** (solver: problem)
```
In ideal conditions, one species of bacterium can grow and divide every 30 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 150 minutes?
A  10
B  32
C  31
D  63
A  10
B  32
C  31
D  63
answer C
expression: 2**(t/d)-1   d: 15 -> 30 minutes, t: 90 -> 150 minutes
notes: the wording changed a lot, not just the numbers
```
**Variant 3: OK** (solver: agree)
```
In ideal conditions, one species of bacterium can grow and divide every 20 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 160 minutes?
A  64
B  128
C  255
D  511
answer C
expression: 2**(t/i)-1   t: 90 -> 160 minutes, i: 15 -> 20 minutes
```
**Variant 4: OK** (solver: agree)
```
In ideal conditions, one species of bacterium can grow and divide every 12 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 108 minutes?
A  128
B  256
C  511
D  1023
answer C
expression: 2**(t/i)-1   t: 90 -> 108 minutes, i: 15 -> 12 minutes
```
**Variant 5: FAILED: not needed (enough variants already)** (solver: agree)
```
In ideal conditions, one species of bacterium can grow and divide every 25 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 250 minutes?
A  256
B  512
C  1023
D  2047
answer C
expression: 2**(t/i)-1   t: 90 -> 250 minutes, i: 15 -> 25 minutes
```

### context q151 (applicable: True, control right: True, $0.009)
**Original**
```
The length of a specimen in a photograph is 45 mm. Its actual length is 25 mm.

What is the magnification of the photograph?
A  ×0.6
B  ×1.6
C  ×1.8
D  ×1125
answer C
```
**Variant 1: OK** (solver: agree, Student's notebook drawing of a leaf)
```
A drawing of a leaf in a student's notebook is 45 mm long. The real leaf is 25 mm long.

What is the magnification of the drawing?
A  ×0.6
B  ×1.6
C  ×1.8
D  ×1125
answer C
```
**Variant 2: OK** (solver: agree, Museum model of an insect)
```
A model of an insect in a museum display is 45 mm long. The real insect is 25 mm long.

What is the magnification of the model?
A  ×0.6
B  ×1.6
C  ×1.8
D  ×1125
answer C
notes: check: A 45 mm model in a museum display is unusually small; real insect 25 mm.
```

### context q241 (applicable: False, control right: None, $0.001)
**Original**
```
The bases on one of the strands of a DNA molecule have the sequence shown.

A-A-T-C-T-G

What is the corresponding sequence of bases on the other strand?
A  A-A-T-C-T-G
B  C-C-G-A-G-T
C  G-G-C-T-C-A
D  T-T-A-G-A-C
answer D
```
Not applicable: Tests recall of DNA complementary base pairing; any new context would still be DNA, so the question cannot be changed without altering what is tested.

### context q531 (applicable: False, control right: None, $0.001)
**Original**
```
Which process occurs during transpiration?
A  evaporation of water from the xylem
B  loss of water by osmosis from the guard cells
C  movement of water vapour through the spongy mesophyll by active transport
D  movement of water vapour through the stomata by diffusion
answer D
```
Not applicable: Tests recall of the named process of transpiration and its structures; changing the context would change what is tested.

### context q745 (applicable: False, control right: None, $0.001)
**Original**
```
Lactic acid builds up in the muscles during vigorous exercise.

During recovery, how is this lactic acid removed?
A  aerobic respiration of lactic acid in the liver
B  anaerobic respiration of lactic acid in the muscles
C  excretion of lactic acid by the lungs
D  removal of lactic acid by the alimentary canal
answer A
```
Not applicable: Tests recall of a specific biological fact (lactic acid removal in the liver by aerobic respiration); changing context would change what is tested.

### context q956 (applicable: False, control right: None, $0.001)
**Original**
```
Asexual reproduction can be used to produce crops.

Why might a disease be likely to spread throughout the whole crop?
A  crop plants are genetically different
B  crop plants are genetically identical
C  many offspring are produced
D  offspring are produced quickly
answer B
```
Not applicable: Tests recall of a specific biology concept (clones are genetically identical, so share susceptibility); a new context would not alter what is tested but is recall-based.

### context q1138 (applicable: False, control right: None, $0.001)
**Original**
```
Sickle cell anaemia is a genetic disorder which results in severe illness in homozygous individuals. In some human populations, being heterozygous can be beneficial.

What could be the reason for this?
A  Heterozygous individuals are not affected by the disorder.
B  Heterozygous individuals are more resistant to malaria.
C  The disorder is caused by a dominant allele.
D  The disorder is sex-linked.
answer B
```
Not applicable: Tests recall of the named example sickle cell anaemia and its link to malaria resistance; changing the context would change what is tested.

### context q1351 (applicable: False, control right: None, $0.001)
**Original**
```
Deforestation results in an increase in the concentration of carbon dioxide in the atmosphere.

What is the correct explanation?
A  There is less decay.
B  There is less photosynthesis.
C  There is less respiration.
D  There is less transpiration.
answer B
```
Not applicable: Tests recall of the specific effect of deforestation on atmospheric carbon dioxide; changing the context would change what is tested.

### context q1537 (applicable: False, control right: None, $0.001)
**Original**
```
In humans, where does most of the absorption of digested food take place?
A  colon
B  kidney
C  liver
D  small intestine
answer D
```
Not applicable: Tests recall of a specific organ (small intestine) for absorption; changing the context would change what is tested.

### context q1917 (applicable: False, control right: None, $0.001)
**Original**
```
What is the word equation for anaerobic respiration in yeast?
A  glucose → alcohol
B  glucose → alcohol + carbon dioxide
C  glucose → lactic acid
D  glucose → lactic acid + carbon dioxide
answer B
```
Not applicable: Tests recall of a specific named process in a named organism (yeast); changing the context would change what is tested.

### context q2321 (applicable: False, control right: None, $0.001)
**Original**
```
Parts of a plant are listed.

1 mesophyll cells
2 root cortex cells
3 root hair cells
4 xylem vessels

What is the pathway taken by water in the plant?
A  1 → 4 → 2 → 3
B  1 → 2 → 3 → 4
C  3 → 1 → 4 → 2
D  3 → 2 → 4 → 1
answer D
```
Not applicable: Tests recall of named plant structures in the water pathway; changing the context would change what is tested.

### context q2585 (applicable: False, control right: None, $0.001)
**Original**
```
Which characteristic of living organisms is represented by gas exchange in the alveoli?
A  excretion
B  growth
C  nutrition
D  reproduction
answer A
```
Not applicable: Tests recall of a named structure (alveoli) and which life characteristic it represents; changing the context would change what is tested.

### context q2803 (applicable: False, control right: None, $0.001)
**Original**
```
Which component of blood produces antibodies?
A  plasma
B  platelets
C  red blood cells
D  white blood cells
answer D
```
Not applicable: Tests pure recall of which blood component produces antibodies; changing context would change what is tested.

### context q2999 (applicable: False, control right: None, $0.001)
**Original**
```
Which substance strengthens the walls of xylem vessels?
A  glycerol
B  glycogen
C  lignin
D  starch
answer C
```
Not applicable: Tests recall of a named substance (lignin in xylem walls); changing the context would change what is tested.

### context q3218 (applicable: False, control right: None, $0.001)
**Original**
```
Giraffes are mammals that have long necks. This enables them to eat leaves from tall trees. One theory to explain how giraffes developed long necks is natural selection.

Which statement is part of the explanation for the development of long necks in giraffes by natural selection?
A  Giraffes with longer necks were better adapted to the environment than giraffes with shorter necks.
B  Humans selected giraffes with the longest necks and bred them together.
C  There was no competition for food.
D  There were no trees in the environment.
answer A
```
Not applicable: Tests recall of the natural selection explanation for the named giraffe example; changing the organism would change what is tested.

### context q3454 (applicable: False, control right: None, $0.001)
**Original**
```
What does a gene code for?
A  an amino acid
B  a carbohydrate
C  a fat
D  a protein
answer D
```
Not applicable: Tests pure recall of what a gene codes for; changing the context would not change anything or would alter what is tested.
