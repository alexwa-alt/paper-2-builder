# Make alternatives, phase 2 pilot (biology-p2, 12 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.23** (95,510 tokens in, 18,554 out, 47 calls) in 2.9 minutes.

## numbers

- Questions tried: 12; the AI judged 10 applicable (not applicable: {'Chromosome number is biological fact; the question is conceptual, with no input ': 1, 'Answer relies on biological reasoning (diploid zygote) not arithmetic on given n': 1}).
- Variants written (excluding spares): 26; passed every check: **19**; solver agreed: 19; solver-uncertain (it got the original wrong): 0; questions where the solver got the original wrong: 0.
- Questions with at least one good variant: 10 of 10.
- Cost: US$0.228 (about US$0.019 per question).
- Reasons variants failed:
  - 4 x duplicate of another variant
  - 2 x solver: Options A-D are printed twice, but this does not change the answer.
  - 1 x the correct answer is (almost) the same number as the original's

## Every question

### numbers q136 (applicable: True, control right: True, $0.044)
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
**Variant 1: OK** (solver: agree)
```
The diameter of an egg cell from a frog is 2.0 mm.

The diameter of an egg cell from a human is 80 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×2.5
B  ×25
C  ×40
D  ×160
answer B
expression: f*1000/h   f: 2.5 -> 2 mm, h: 120 -> 80 μm
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: OK** (solver: agree)
```
The diameter of an egg cell from a frog is 3.5 mm.

The diameter of an egg cell from a human is 140 μm.

Which value shows approximately how many times larger an egg cell from a frog is than an egg cell from a human?
A  ×2.5
B  ×25
C  ×40
D  ×490
answer B
expression: f*1000/h   f: 2.5 -> 3.5 mm, h: 120 -> 140 μm
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```

### numbers q151 (applicable: True, control right: True, $0.032)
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
The length of a specimen in a photograph is 72 mm. Its actual length is 30 mm.

What is the magnification of the photograph?
A  ×0.4
B  ×2.1
C  ×2.4
D  ×2160
answer C
expression: p/a   p: 45 -> 72 mm, a: 25 -> 30 mm
notes: check: corrected after the checks found: the expression gives 4 for the new values, but the correct option shows 45
```
**Variant 2: FAILED: duplicate of another variant** (solver: n/a)
```
The length of a specimen in a photograph is 72 mm. Its actual length is 30 mm.

What is the magnification of the photograph?
A  ×0.4
B  ×2.0
C  ×2.4
D  ×2160
answer C
expression: p/a   p: 45 -> 72 mm, a: 25 -> 30 mm
notes: check: corrected after the checks found: the expression gives 2.5 for the new values, but the correct option shows 36
```
**Variant 3: OK** (solver: agree)
```
The length of a specimen in a photograph is 78 mm. Its actual length is 30 mm.

What is the magnification of the photograph?
A  ×0.4
B  ×2.1
C  ×2.6
D  ×2340
answer C
expression: p/a   p: 45 -> 78 mm, a: 25 -> 30 mm
notes: check: corrected after the checks found: the expression gives 4 for the new values, but the correct option shows 54
```

### numbers q227 (applicable: True, control right: True, $0.023)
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
**Variant 1: OK** (solver: agree)
```
In a length of DNA, 16% of the bases were T.

What is the percentage of base G in this length of DNA?
A  8%
B  16%
C  34%
D  84%
answer C
expression: 50-T   T: 20 -> 16 %
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 2: OK** (solver: agree)
```
In a length of DNA, 15% of the bases were T.

What is the percentage of base G in this length of DNA?
A  15%
B  20%
C  35%
D  85%
answer C
expression: (100-2*T)/2   T: 20 -> 15 %
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
In a length of DNA, 16% of the bases were T.

What is the percentage of base G in this length of DNA?
A  8%
B  16%
C  34%
D  84%
answer C
expression: 50-T   T: 20 -> 16 %
notes: check: corrected after the checks found: the correct option moved to another letter
```

### numbers q1060 (applicable: True, control right: True, $0.010)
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
Pangolins are mammals. One species of pangolin has 32 chromosomes per body cell. How many chromosomes will a sperm cell from this species of pangolin have?
A  8
B  16
C  32
D  42
answer B
expression: n/2   n: 40 -> 32 
notes: check: corrected after the checks found: no quantity changed by at least 10%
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
Not applicable: Chromosome number is biological fact; the question is conceptual, with no input values to change by calculation.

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
Before meiosis takes place, a cell has 16 chromosomes.

How many chromosomes will be found in each of the cells that are produced by meiosis?
A  4
B  8
C  16
D  32
answer B
expression: n/2   n: 24 -> 16 
```
**Variant 2: OK** (solver: agree)
```
Before meiosis takes place, a cell has 40 chromosomes.

How many chromosomes will be found in each of the cells that are produced by meiosis?
A  10
B  20
C  40
D  80
answer B
expression: n/2   n: 24 -> 40 
```

### numbers q1123 (applicable: True, control right: True, $0.013)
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
**Variant 1: OK** (solver: agree)
```
The diploid number for chimpanzees is 48 chromosomes.

How many chromosomes will be in a chimpanzee cell formed by meiosis?
A  12
B  24
C  48
D  96
answer B
expression: d/2   d: 40 -> 48 chromosomes
notes: check: corrected after the checks found: no quantity changed by at least 10%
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
Cell X contains 24 chromosomes. It divides by meiosis.

How many chromosomes do each of the new cells contain?
A  6
B  12
C  24
D  48
answer B
expression: n/2   n: 16 -> 24 chromosomes
```
**Variant 2: OK** (solver: agree)
```
Cell X contains 40 chromosomes. It divides by meiosis.

How many chromosomes do each of the new cells contain?
A  10
B  20
C  40
D  80
answer B
expression: n/2   n: 16 -> 40 chromosomes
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
Not applicable: Answer relies on biological reasoning (diploid zygote) not arithmetic on given numbers; options are not computed from changeable inputs.

### numbers q2341 (applicable: True, control right: True, $0.014)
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

### numbers q3469 (applicable: True, control right: True, $0.042)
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
**Variant 1: FAILED: the correct answer is (almost) the same number as the original's** (solver: n/a)
```
The length of an insect in a diagram is 180 mm.

The magnification of the diagram is ×25.

What is the actual length of the insect?
A  0.14 mm
B  4.5 mm
C  7.2 mm
D  155 mm
answer C
expression: L/M   L: 150 -> 180 mm, M: 20 -> 25 
```
**Variant 2: OK** (solver: agree)
```
The length of an insect in a diagram is 168 mm.

The magnification of the diagram is ×24.

What is the actual length of the insect?
A  0.14 mm
B  4.0 mm
C  7.0 mm
D  144 mm
answer C
expression: L/M   L: 150 -> 168 mm, M: 20 -> 24 
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 3: OK** (solver: agree)
```
The length of an insect in a diagram is 180 mm.

The magnification of the diagram is ×30.

What is the actual length of the insect?
A  0.17 mm
B  5.4 mm
C  6.0 mm
D  150 mm
answer C
expression: L/M   L: 150 -> 180 mm, M: 20 -> 30 
notes: check: corrected after the checks found: the correct option moved to another letter
```
**Variant 4: FAILED: not needed (enough variants already)** (solver: agree)
```
The length of an insect in a diagram is 180 mm.

The magnification of the diagram is ×15.

What is the actual length of the insect?
A  0.083 mm
B  2.7 mm
C  12 mm
D  165 mm
answer C
expression: L/M   L: 150 -> 180 mm, M: 20 -> 15 
notes: check: corrected after the checks found: the correct option moved to another letter
```

### numbers q3543 (applicable: True, control right: True, $0.037)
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
**Variant 1: FAILED: solver: Options A-D are printed twice, but this does not change the answer.** (solver: problem)
```
In ideal conditions, one species of bacterium can grow and divide every 20 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 160 minutes?
A  64
B  128
C  255
D  511
A  64
B  128
C  255
D  511
answer C
expression: 2**(t/d)-1   d: 15 -> 20 minutes, t: 90 -> 160 minutes
notes: the wording changed a lot, not just the numbers; the wording changed a lot, not just the numbers; check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 2: FAILED: solver: Options A-D are printed twice, but this does not change the answer.** (solver: problem)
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
**Variant 3: FAILED: duplicate of another variant** (solver: n/a)
```
In ideal conditions, one species of bacterium can grow and divide every 20 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 160 minutes?
A  64
B  128
C  255
D  511
answer C
expression: 2**(t/d)-1   t: 90 -> 160 minutes, d: 15 -> 20 minutes
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
**Variant 4: OK** (solver: agree)
```
In ideal conditions, one species of bacterium can grow and divide every 10 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 80 minutes?
A  16
B  128
C  255
D  511
answer C
expression: 2**(t/d)-1   t: 90 -> 80 minutes, d: 15 -> 10 minutes
```
**Variant 5: FAILED: duplicate of another variant** (solver: n/a)
```
In ideal conditions, one species of bacterium can grow and divide every 20 minutes.

If one bacterium starts to grow and divide, what would be the increase in the number of bacteria after 160 minutes?
A  64
B  128
C  255
D  511
answer C
expression: 2**(t/d)-1   t: 90 -> 160 minutes, d: 15 -> 20 minutes
notes: check: corrected after the checks found: the correct answer is (almost) the same number as the original's
```
