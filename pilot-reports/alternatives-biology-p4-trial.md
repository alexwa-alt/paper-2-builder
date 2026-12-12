# Structured questions: rewriting pilot (biology-p4, 55 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$5.64** (1,457,785 tokens in, 364,102 out, 369 calls) in 12.3 minutes.

## numbers

- Tried 15; the AI judged 12 applicable (not applicable: {'the picture of Fig. 2 could not be cut out of the page': 1, 'the original has no numbers to change': 1, 'The question depends on a bar chart (Fig. 1) with categorical countries on the x-axis, and': 1}).
- Variants written: 33; passed every check: **20**; blind solver agreed: 4; uncertain (it lost marks on the original): 15; questions where it did: 7.
- Questions with at least one good variant: 10 of 12. Variants corrected by a repair call after failing a check: 4.
- 113 calls (about US$0.124 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 10 x the original has no numbers to change
  - 4 x the question has 7 distinct numbers but the original (with its picture) had 9: state every value the picture showed, wit
  - 2 x part (b)(i): the working '5.4/150*250; 60-(5.4/150*250)' is not a plain arithmetic expression
  - 1 x write the Table 1 heading '1990' as 'quantity / unit' (numbers only in the cells)
  - 1 x the question has 6 distinct numbers but the original (with its picture) had 9: state every value the picture showed, wit
  - 1 x the mark scheme is still wrong after 2 repairs: (b) The calculation is wrong: (13.6 - 4.2) / 4.2 x 100 = 9.4/4.2 x 100 =

## context

- Tried 35; the AI judged 18 applicable (not applicable: {'The question tests the details of the human alimentary canal and relies on a labelled diag': 1, 'The question is about the organism in the unchanged picture (H. pylori, a curved rod with ': 1, 'The question tests the named parts and functions of the human gas exchange system and the ': 1, 'The question tests the named human circulatory vessels shown in a fixed picture, and the p': 1, 'The picture is a fixed labelled diagram of an insect-pollinated flower, and the whole ques': 1, 'The question tests insulin, the pancreas and protein synthesis, and the unchanged Fig. 1 l': 1, 'Fig. 1 shows labelled Galápagos finch heads, and part (a) asks for the genus read from tho': 1, 'The question tests the human menstrual cycle hormones and human fertility treatments, and ': 1, 'The question only tests labelled parts of the human alimentary canal in an unchanged diagr': 1, 'The question tests human embryo development and birth, and Fig. 1 shows human stages, so t': 1, 'The picture is a fixed list of eight statement boxes about respiration (yeast, alcohol, re': 1, 'The unchanged picture shows wrinkled and smooth pea seeds, and part (b) refers to it direc': 1, 'The question tests recall about named diseases (HIV, AIDS and specific STIs and their caus': 1, 'The question tests blood components and their functions, and the printed pictures (a match': 1, 'The question tests details specific to human reproduction (egg cell, fertilisation, zygote': 1, 'The setting is the cladogram of named organisms (sharks, bony fish, apes, rodents, crocodi': 1, 'the picture of Fig. 2 could not be cut out of the page': 1}).
- Variants written: 41; passed every check: **36**; blind solver agreed: 22; uncertain (it lost marks on the original): 16; questions where it did: 7.
- Questions with at least one good variant: 18 of 18. Variants corrected by a repair call after failing a check: 8.
- 182 calls (about US$0.086 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) 'accept an increase of 0.3 mmol per dm^3, from 4.45 to 4.75' is 
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) and (c) text: group B is said to fall 'from 4.6 to 3.8 mmol per 
  - 1 x the mark scheme is still wrong after 2 repairs: In (c) the accepted data quote for C, '680 to 690 (30 to 45 h)', is corr
  - 1 x write the Table 1 heading 'zone' as 'quantity / unit' (numbers only in the cells)
  - 1 x write the Table 1 heading 'location' as 'quantity / unit' (numbers only in the cells)

## both

- Tried 5; the AI judged 4 applicable (not applicable: {'Parts (a)(i), (a)(ii) and (c)(i) depend on the student studying the pictures (aphid featur': 1}).
- Variants written: 13; passed every check: **6**; blind solver agreed: 3; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 3 of 4. Variants corrected by a repair call after failing a check: 7.
- 47 calls (about US$0.155 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x the original has no numbers to change
  - 3 x the question has 7 distinct numbers but the original (with its picture) had 9: state every value the picture showed, wit
  - 2 x part (d)(ii): the working 'dog: 126 / 90.0 = 1.40; hamster: 1.13 / 0.80 = 1.4125 (1.41)' is not a plain arithmetic expre
  - 2 x part (d)(ii): the working 'sheep: 792 ÷ 240 = 3.3 g salt per day per g kidney; rat: 5.94 ÷ 1.8 = 3.3 g salt per day per 
  - 2 x the question has 6 distinct numbers but the original (with its picture) had 9: state every value the picture showed, wit

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 2 | 2 | 4 | 4 | 100% |
| A | context | 3 | 3 | 6 | 6 | 100% |
| A | numbers | 2 | 2 | 5 | 4 | 80% |
| B | context | 2 | 2 | 6 | 4 | 67% |
| K | both | 1 | 1 | 4 | 2 | 50% |
| K | context | 5 | 5 | 10 | 10 | 100% |
| K | numbers | 3 | 3 | 6 | 6 | 100% |
| M | context | 2 | 2 | 5 | 4 | 80% |
| M | numbers | 3 | 2 | 9 | 4 | 44% |
| W | both | 1 | 0 | 5 | 0 | 0% |
| W | context | 6 | 6 | 14 | 12 | 86% |
| W | numbers | 4 | 3 | 13 | 6 | 46% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 15 | 2 | the original has no numbers to change |
| 10 | 1 | the question has N distinct numbers but the original (with its picture) had N : state every value the picture  |
| 6 | 2 | part (P): the working '_' is not a plain arithmetic expression |
| 3 | 3 | write the Table N heading '_' as '_' (numbers only in the cells) |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The calculation is wrong: (N - N ) / N x N = N /N x N = N  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is correct. The scheme says the fall is 'steeply at fi |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) and (P) text: group B is said to fall '_', which matches g |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P) the accepted data quote for C, '_', is correct, but the |

## Questions that never got a good variant (3): numbers p4-48, numbers p4-414, both p4-414

## Judged not applicable by the AI

- 2 x the picture of Fig. N could not be cut out of the page
- 1 x the original has no numbers to change
- 1 x The question depends on a bar chart (Fig. N ) with categorical countries on the x-axis, and the available figu
- 1 x The question tests the details of the human alimentary canal and relies on a labelled diagram to identify orga
- 1 x The question is about the organism in the unchanged picture (H. pylori, a curved rod with flagella), and part 
- 1 x The question tests the named parts and functions of the human gas exchange system and the human breathing resp
- 1 x The question tests the named human circulatory vessels shown in a fixed picture, and the picture must stay unc
- 1 x The picture is a fixed labelled diagram of an insect-pollinated flower, and the whole question tests the struc
- 1 x The question tests insulin, the pancreas and protein synthesis, and the unchanged Fig. N labels insulin in a p
- 1 x Fig. N shows labelled Galápagos finch heads, and part (P) asks for the genus read from those labels, so the or
- 1 x The question tests the human menstrual cycle hormones and human fertility treatments, and the kept Fig. N show
- 1 x The question only tests labelled parts of the human alimentary canal in an unchanged diagram, so the setting i
- 1 x The question tests human embryo development and birth, and Fig. N shows human stages, so the setting cannot ch
- 1 x The picture is a fixed list of eight statement boxes about respiration (yeast, alcohol, reaction times) that i
- 1 x The unchanged picture shows wrinkled and smooth pea seeds, and part (P) refers to it directly, so the setting 

