# Pilot comparison: pilot-low vs pilot-medium

29 questions read at both settings.

| | pilot-low | pilot-medium |
|---|---|---|
| tokens in per question | 5,148 | 5,148 |
| tokens out per question | 1,204 | 1,282 |
| cost per question (batch price) | $0.0112 | $0.0116 |
| answers with check warnings | 3 of 29 | 4 of 29 |

- Same part labels: 24 of 29; same marks per part: 25 of 29.
- Average text similarity: question 81.6%, mark scheme 98.5% (100% = identical).

## Questions where the two differ most (read these first)

### chemistry-p4 p4-292  (question 45% alike, mark scheme 100% alike)

**pilot-low** (1,015 tokens out; warnings: none)

```
A homologous series is a family of organic compounds whose members have similar chemical properties.
(a) Give two characteristics that are the same for all members of a homologous series.
1
2
(b) In terms of structure, state how one member of a homologous series differs from the next member of that homologous series.
(c)(i) A, B and C are organic compounds.
A has the molecular formula C12H24.
B has the name tetradecane.
C has three carbon atoms and is in the homologous series with the general formula CnH2n+1COOH.
Name the homologous series each organic compound belongs to.
A
B
C
(c)(ii) Name C and draw its displayed formula.
name
displayed formula
(d)(i) Amino acids are a homologous series where each member has the general structure shown in Fig. 6.1.
The R side chain contains carbon and hydrogen atoms only.
An amino acid has a relative molecular mass of 103.
Deduce the formula of the R side chain in this amino acid.
Show your working.
(d)(ii) State the name given to the natural polyamides formed from amino acid monomers.
Fig. 6.1: displayed structure of the general amino acid. A central carbon atom is bonded to H below it and to R above it. To its left it is bonded to N, which carries two H atoms. To its right it is bonded to a carboxyl carbon, which has a double bond to O and a single bond to O-H.
--- mark scheme ---
(a) M1 (same) general formula (1) | M2 (contain the same) functional group (1)
(b) -CH2- unit
(c)(i) M1 alkenes (1) | M2 alkanes (1) | M3 carboxylic acids (1)
(c)(ii) M1 propanoic acid (1) | M2 displayed formula of propanoic acid (1)
(d)(i) M1 working to give the mass of atoms shown in Fig 6.1: 103 – 14 – (2 × 12) – (2 × 16) – (4 × 1) (= 29) | M2 'R' = C2H5
(d)(ii) proteins
```

**pilot-medium** (1,103 tokens out; warnings: none)

```
A homologous series is a family of organic compounds whose members have similar chemical properties.
(a) Give two characteristics that are the same for all members of a homologous series. 1 ... 2 ...
(b) In terms of structure, state how one member of a homologous series differs from the next member of that homologous series.
(c)(i) A, B and C are organic compounds. A has the molecular formula C12H24. B has the name tetradecane. C has three carbon atoms and is in the homologous series with the general formula CnH2n+1COOH. Name the homologous series each organic compound belongs to. A ... B ... C ...
(c)(ii) Name C and draw its displayed formula. name ... displayed formula
(d)(i) Amino acids are a homologous series where each member has the general structure shown in Fig. 6.1. The R side chain contains carbon and hydrogen atoms only. An amino acid has a relative molecular mass of 103. Deduce the formula of the R side chain in this amino acid. Show your working.
(d)(ii) State the name given to the natural polyamides formed from amino acid monomers.
Displayed general structure of an amino acid: a central carbon atom bonded to H (below), to R (above), to N on the left and to C on the right. N is bonded to two H atoms (one upper left, one lower left). The right-hand C is double bonded to O (upper right) and single bonded to O, which is bonded to H (lower right, O-H).
--- mark scheme ---
(a) M1 (same) general formula (1) | M2 (contain the same) functional group (1)
(b) -CH2- unit
(c)(i) M1 alkenes (1) | M2 alkanes (1) | M3 carboxylic acids (1)
(c)(ii) M1 propanoic acid (1) | M2 displayed formula of propanoic acid (1)
(d)(i) M1 working to give the mass of atoms shown in Fig 6.1: 103 – 14 – (2 × 12) – (2 × 16) – (4 × 1) (= 29) | M2 'R' = C2H5
(d)(ii) proteins
```

### biology-p4 p4-1  (question 60% alike, mark scheme 95% alike)

**pilot-low** (1,311 tokens out; warnings: none)

```
All living organisms are placed into groups according to their features.
Myriapods are one of the main groups of arthropods.
(a) State two features of myriapods that can be used to distinguish them from other arthropods.
(b) State the names of two of the other groups of arthropods in Fig. 1.1.
(c) Myriapods can be classified into four classes, 1, 2, 3 and 4.
Fig. 1.2 is a dichotomous key that can be used to distinguish the four classes of myriapods.
Complete Table 1.1 by using the key in Fig. 1.2 to classify the six myriapods in Fig. 1.3 into the four classes.
(d)(i) Fig. 1.4 is a photograph of the myriapod, Apheloria virginiensis.
State the genus name and kingdom name for the myriapod shown in Fig. 1.4.
(d)(ii) A. virginiensis releases the poison cyanide when it is attacked by predators.
Cyanide stops enzymes in the mitochondria from functioning.

Suggest why cells die if the mitochondria do not function.
class letter(s) of species from Fig. 1.3 in each class 1  2  3  4 
Classification diagram: box 'arthropods' at top with four arrows down to boxes 'group 1 myriapods', 'group 2', 'group 3', 'group 4'.
Dichotomous key for myriapods. Myriapods splits into 'no eyes' and 'eyes present'. No eyes splits into 'hairs on most body segments' -> class 1 and 'no hairs on body segments' -> class 2. Eyes present splits into 'one leg on each side of each body segment' -> class 3 and 'two legs on each side of each body segment' -> class 4.
Drawings of six myriapods, labelled species J, K, L, M, N, O, not to scale. J is a short broad segmented body with legs and long structures at the rear; K is a curved body with many segments and legs; L is a small segmented body with long antennae; M is a long body with many legs and antennae; N is a long cylindrical, curved body with many segments and many small legs; O is a small body with very long legs and antennae.
Photograph of the myriapod Apheloria virginiensis, a segmented millipede on soil and leaf litter, with a scale line marked 5 cm along its length.
--- mark scheme ---
(a) many (body) segments | head and, body (segments) / AW | many legs / many pairs of legs | elongated bodies
(b) crustaceans | arachnids | insects
(c) Class 1: J; Class 2: L; Class 3: M; Class 4: K, N, O | 4 rows correct = 3 | 2 or 3 rows correct = 2 | 1 row correct = 1
(d)(i) (genus) Apheloria | (kingdom) animal
(d)(ii) no (aerobic) respiration ; ora | cannot release energy ; ora
```

**pilot-medium** (1,538 tokens out; warnings: none)

```
All living organisms are placed into groups according to their features.
Myriapods are one of the main groups of arthropods.
(a) State two features of myriapods that can be used to distinguish them from other arthropods.
1
2
(b) State the names of two of the other groups of arthropods in Fig. 1.1.
1
2
(c) Myriapods can be classified into four classes, 1, 2, 3 and 4.
Fig. 1.2 is a dichotomous key that can be used to distinguish the four classes of myriapods.
Complete Table 1.1 by using the key in Fig. 1.2 to classify the six myriapods in Fig. 1.3 into the four classes.
(d)(i) Fig. 1.4 is a photograph of the myriapod, Apheloria virginiensis.
State the genus name and kingdom name for the myriapod shown in Fig. 1.4.
genus
kingdom
(d)(ii) A. virginiensis releases the poison cyanide when it is attacked by predators.
Cyanide stops enzymes in the mitochondria from functioning.

Suggest why cells die if the mitochondria do not function.
class letter(s) of species from Fig. 1.3 in each class 1  2  3  4 
Classification diagram: a box 'arthropods' at the top with four arrows pointing down to four boxes: 'group 1 myriapods', 'group 2', 'group 3', 'group 4'.
Dichotomous key flow chart starting with 'myriapods'. It splits into 'no eyes' and 'eyes present'. 'no eyes' splits into 'hairs on most body segments' leading to class 1, and 'no hairs on body segments' leading to class 2. 'eyes present' splits into 'one leg on each side of each body segment' leading to class 3, and 'two legs on each side of each body segment' leading to class 4.
Six line drawings of myriapods, labelled species J, K, L, M, N, O, not to scale. J is a short wide body with distinct segments, hairs and legs at the sides, and two long projections at the rear. K is a curved, long, many-segmented body with an antenna and a head with an eye. L is a segmented body with long antennae and a tapered tail. M is a long centipede-like body with one pair of legs per segment, long antennae and long rear legs. N is a long, cylindrical, curved millipede with many fine legs and a head with antennae. O is a small body with very long, thin legs and antennae spreading out.
Photograph of the myriapod Apheloria virginiensis on soil and leaf litter, with a scale line labelled 5 cm along the length of the body.
--- mark scheme ---
(a) many (body) segments ; | head and, body (segments) / AW ; | many legs / many pairs of legs; | elongated bodies ;
(b) crustaceans ; | arachnids ; | insects ;
(c) class 1: J; class 2: L; class 3: M; class 4: K, N, O | 4 rows correct = 3 | 2 or 3 rows correct = 2 | 1 row correct = 1
(d)(i) (genus) Apheloria ; | (kingdom) animal ;
(d)(ii) no (aerobic) respiration ; ora | cannot release energy ; ora
```

### chemistry-p6 p6-113  (question 62% alike, mark scheme 100% alike)

**pilot-low** (1,044 tokens out; warnings: none)

```
Inks contain different coloured substances called dyes.
A student used chromatography to investigate the coloured dyes contained in six different inks.

The student drew a baseline on a sheet of chromatography paper.
The student then placed a spot of each ink on the chromatography paper and set up the apparatus as shown in Fig. 1.1.

The student made two errors.
(a) Identify the two errors the student made.
1
2
(b) State the name of the equipment used to draw a baseline on chromatography paper.
(c)(i) The student corrects the errors and then carries out the chromatography.

The chromatogram in Fig. 1.2 shows the student's results.

Identify an ink which could contain only one coloured dye.
(c)(ii) Deduce which ink could be mixed with the blue ink to make the black ink.
(c)(iii) Deduce the colour of one dye that is contained in all three of the orange, green and black inks.
Beaker/tank with a lid containing chromatography paper hanging vertically. Baseline drawn near the bottom of the paper, with six spots labelled left to right: yellow ink, orange ink, green ink, blue ink, purple ink, black ink. Spots are above the baseline label area (on/near the baseline). Water is at the bottom of the container, below the bottom edge of the paper (the paper does not reach the water). Labels: lid, chromatography paper, baseline, water.
Chromatogram with baseline at the bottom and six ink columns labelled yellow, orange, green, blue, purple, black. Spots: yellow ink has 1 spot at the top height; orange has 3 spots (top, middle, bottom); green has 2 spots (top and bottom); blue has 1 spot at the bottom; purple has 2 spots (middle and bottom); black has 4 spots (top, middle, middle lower, bottom) - black appears to have spots at top, second, and bottom heights. Exact heights approximate.
--- mark scheme ---
(a) M1 ink spots should be on baseline | M2 water should reach the paper / water should be between bottom of paper and ink spots
(b) pencil / graphite
(c)(i) yellow OR blue
(c)(ii) orange
(c)(iii) yellow
```

**pilot-medium** (1,118 tokens out; warnings: none)

```
Inks contain different coloured substances called dyes.
A student used chromatography to investigate the coloured dyes contained in six different inks.

The student drew a baseline on a sheet of chromatography paper.
The student then placed a spot of each ink on the chromatography paper and set up the apparatus as shown in Fig. 1.1.

The student made two errors.
(a) Identify the two errors the student made.
1
2
(b) State the name of the equipment used to draw a baseline on chromatography paper.
(c) The student corrects the errors and then carries out the chromatography.

The chromatogram in Fig. 1.2 shows the student's results.
(c)(i) Identify an ink which could contain only one coloured dye.
(c)(ii) Deduce which ink could be mixed with the blue ink to make the black ink.
(c)(iii) Deduce the colour of one dye that is contained in all three of the orange, green and black inks.
Diagram of a container with a lid holding a sheet of chromatography paper. Labels: lid, chromatography paper, baseline, water. A baseline is drawn near the bottom of the paper with six spots above the ink names: yellow ink, orange ink, green ink, blue ink, purple ink, black ink. The spots are drawn above the baseline, and the water level in the bottom of the container is below the bottom edge of the paper, not touching it.
Chromatogram with baseline at the bottom and the labels yellow ink, orange ink, green ink, blue ink, purple ink, black ink. Spots by column, from the top: yellow ink has 1 spot at the top; orange ink has 3 spots (top, middle, and bottom); green ink has 2 spots (top and bottom); blue ink has 1 spot (bottom); purple ink has 2 spots (middle and bottom); black ink has 4 spots (top, upper-middle, middle, bottom). Reading from the picture: yellow = top spot only; orange = top, second, bottom; green = top and bottom; blue = bottom only; purple = middle (third) and bottom; black = top, second, third, bottom. Exact heights are approximate.
--- mark scheme ---
(a) M1 ink spots should be on baseline | M2 water should reach the paper / water should be between bottom of paper and ink spots
(b) pencil / graphite
(c)(i) yellow OR blue
(c)(ii) orange
(c)(iii) yellow
```

### physics-p4 p4-403  (question 63% alike, mark scheme 97% alike)

**pilot-low** (863 tokens out; warnings: none)

```
Fig. 9.1 shows a circuit with a 3-position switch.

The moving part of the switch is always connected to point Y around which it pivots. The other end of the moving part, labelled X, can be connected to one of the points A, B or C.
(a)(i) The resistance of the motor is 2.0 Ω and the resistance of the resistor is 3.0 Ω.

Determine the current in the motor when the switch is connected to: point A
(a)(ii) point B
(a)(iii) point C.
(b) Two resistors of resistance 2.0 Ω and 3.0 Ω are connected in parallel.

Calculate the combined resistance of the resistors in this arrangement.
Circuit diagram: a 12 V supply at the top. From the left side of the supply a wire goes down to a junction. From the junction one branch goes through a resistor (rectangle) at the top, then down the right side of the resistor to point C. Another branch from the junction goes down to point B. Point A is a free contact below and to the left of the switch, connected to nothing. The switch pivots at Y, with the moving arm X able to touch A, B or C (curved double arrow shown). Y is connected through a motor (circle with M) to the right side of the supply.
--- mark scheme ---
(a)(i) 0 (A)
(a)(ii) (I = 12 / 2 =) 6.0 A | (I =) V / R in any form
(a)(iii) (I = 12 / 5 =) 2.4 A | (Rs = R1 + R2 = 2 + 3 =) 5 (Ω)
(b) (Rp = 6 / 5 =) 1.2 Ω | 1/Rp = 1/R1 + 1/R2 OR (Rp =) R1R2/(R1 + R2) | 1/Rp = 1/2 + 1/3 OR (Rp =) 2 × 3/(2 + 3)
```

**pilot-medium** (965 tokens out; warnings: none)

```
Fig. 9.1 shows a circuit with a 3-position switch.

The moving part of the switch is always connected to point Y around which it pivots. The other end of the moving part, labelled X, can be connected to one of the points A, B or C.
(a) The resistance of the motor is 2.0 Ω and the resistance of the resistor is 3.0 Ω.

Determine the current in the motor when the switch is connected to:
(a)(i) point A
(a)(ii) point B
(a)(iii) point C.
(b) Two resistors of resistance 2.0 Ω and 3.0 Ω are connected in parallel.

Calculate the combined resistance of the resistors in this arrangement.
Circuit diagram. A 12 V supply (gap with two open terminals) at the top. The left wire goes down to a junction dot; from the junction a resistor runs along the top to the right, and then down to point C (a dot). Also from the junction a wire goes down to point B (a dot). Point A is a dot lower left with no connection. The switch arm is pivoted at Y (right end) and its other end X can swing (double-headed arrow) between A, B and C. From Y a wire goes down to a motor (circle with M) and then right and up to the right side of the 12 V supply.
--- mark scheme ---
(a)(i) 0 (A)
(a)(ii) (I = 12/2 =) 6.0 A | (I =) V/R in any form
(a)(iii) (I = 12/5 =) 2.4 A | (Rs = R1 + R2 = 2 + 3 =) 5 (Ω)
(b) (Rp = 6/5 =) 1.2 Ω | 1/Rp = 1/R1 + 1/R2 OR (Rp =) R1R2/(R1 + R2) | 1/Rp = 1/2 + 1/3 OR (Rp =) 2 × 3/(2 + 3)
```

### chemistry-p4 p4-1  (question 69% alike, mark scheme 100% alike)

**pilot-low** (723 tokens out; warnings: none)

```
The diagram shows part of the Periodic Table.

Answer the following questions using only the symbols of the elements in the diagram.
Each symbol may be used once, more than once or not at all.

Give the symbol of the element that:
(a) is extracted from bauxite
(b) forms 21% of clean, dry air
(c) forms an oxide which contributes to acid rain
(d) forms an aqueous ion that gives a red-brown precipitate on addition of aqueous sodium hydroxide
(e) has an atom with a complete outer electron shell.
Part of the Periodic Table with group numbers I, II at the left and III, IV, V, VI, VII, VIII across the top right. A single box for the first-period element sits above the middle of the table, and a box above Group VIII at the right. Labelled elements: row 2: C, N, O, F (groups IV to VII). Row 3: Mg (group II), Al (group III), Cl (group VII), Ar (group VIII). Row 4: K, Ca, Cr, Fe, Cu, Zn (transition elements), Br (group VII). Row 5: I (group VII). Row 6: Pt (transition elements). Other boxes are blank.
--- mark scheme ---
(a) Al
(b) O
(c) N
(d) Fe
(e) Ar
```

**pilot-medium** (815 tokens out; warnings: none)

```
The diagram shows part of the Periodic Table.

Answer the following questions using only the symbols of the elements in the diagram.
Each symbol may be used once, more than once or not at all.

Give the symbol of the element that:
(a) is extracted from bauxite
(b) forms 21% of clean, dry air
(c) forms an oxide which contributes to acid rain
(d) forms an aqueous ion that gives a red-brown precipitate on addition of aqueous sodium hydroxide
(e) has an atom with a complete outer electron shell.
Part of the Periodic Table drawn as a grid with group headings I, II (left) and III, IV, V, VI, VII, VIII (right). A single box above the grid sits at roughly the position of hydrogen, with the right-hand top box at the group VIII position. Period 2 shows C, N, O, F under groups IV to VII. Period 3 shows Mg (group II), Al (group III), Cl (group VII), Ar (group VIII). Period 4 shows K, Ca, Cr, Fe, Cu, Zn, Br (group VII). Period 5 shows I (group VII). Period 6 shows Pt. All other boxes are empty.
--- mark scheme ---
(a) Al
(b) O
(c) N
(d) Fe
(e) Ar
```

### physics-p4 p4-537  (question 70% alike, mark scheme 100% alike)

**pilot-low** (856 tokens out; warnings: none)

```

(a)(i) State the type of radioactive emission that causes the proton number of a nuclide to increase by 1,
(a)(ii) the nucleon number of a nuclide to decrease by 4,
(a)(iii) no change in the proton number and no change in the nucleon number of a nuclide.
(b)(i) The isotope radon-220 is radioactive and it decays by α-particle emission. Fig. 11.1 shows a beam of α-particles entering the electric field between two charged plates. On Fig. 11.1, sketch the path that the beam of α-particles follows in the electric field.
(b)(ii) The half-life of radon-220 is 56 s. A sample of this isotope contains 7.2 × 10^6 atoms. Predict the number of α-particles that the radon-220 in the sample emits in the next 168 s.
Two horizontal charged plates. The top plate is marked with + signs (10 of them) and the bottom plate with - signs (10 of them). Both plates are labelled 'charged plate'. The region between them is labelled 'electric field'. A beam of α-particles is shown as a horizontal arrow entering from the left, midway between the plates, pointing right.
--- mark scheme ---
(a)(i) β(-particles)
(a)(ii) α(-particles)
(a)(iii) γ(-rays)
(b)(i) downward curve
(b)(ii) 3 (half-lives identified) OR 168 ÷ 56 | 1 ÷ 8 OR 9.0 × 10^5 (Rn) atoms remain | (7.2 × 10^6 – 9.0 × 10^5 =) 6.3 × 10^6 (α-particles emitted)
```

**pilot-medium** (1,031 tokens out; warnings: none)

```

(a)(i) State the type of radioactive emission that causes the proton number of a nuclide to increase by 1,
(a)(ii) State the type of radioactive emission that causes the nucleon number of a nuclide to decrease by 4,
(a)(iii) State the type of radioactive emission that causes no change in the proton number and no change in the nucleon number of a nuclide.
(b)(i) The isotope radon-220 is radioactive and it decays by α-particle emission. Fig. 11.1 shows a beam of α-particles entering the electric field between two charged plates. On Fig. 11.1, sketch the path that the beam of α-particles follows in the electric field.
(b)(ii) The half-life of radon-220 is 56 s. A sample of this isotope contains 7.2 × 10^6 atoms. Predict the number of α-particles that the radon-220 in the sample emits in the next 168 s.
Diagram of two horizontal parallel charged plates. The top plate is labelled 'charged plate' and has + signs along it (10 plus signs). The bottom plate is labelled 'charged plate' and has - signs along it (10 minus signs). The region between the plates is labelled 'electric field'. A horizontal arrow labelled 'beam of α-particles' enters from the left, midway between the plates, pointing right toward the gap.
--- mark scheme ---
(a)(i) β(-particles)
(a)(ii) α(-particles)
(a)(iii) γ(-rays)
(b)(i) downward curve
(b)(ii) 3 (half-lives identified) OR 168 ÷ 56 | 1 ÷ 8 OR 9.0 × 10^5 (Rn) atoms remain | (7.2 × 10^6 − 9.0 × 10^5 =) 6.3 × 10^6 (α-particles emitted)
```
