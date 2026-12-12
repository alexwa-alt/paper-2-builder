# Structured questions: rewriting pilot (biology-p4, 50 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$4.43** (1,230,471 tokens in, 271,725 out, 289 calls) in 8.4 minutes.

## numbers

- Tried 15; the AI judged 13 applicable (not applicable: {'the original has no numbers to change': 1, 'The question depends on a paired bar chart (2010 and 2016 bars for seven countries), and t': 1}).
- Variants written: 29; passed every check: **26**; blind solver agreed: 14; uncertain (it lost marks on the original): 13; questions where it did: 5.
- Questions with at least one good variant: 13 of 13. Variants corrected by a repair call after failing a check: 7.
- 123 calls (about US$0.137 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii): 0.105 mm × 1000 = 105 µm, which is correct. The scheme's (b)(ii
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) says 5, but the people with albinism are persons 3, 5, 7, 8 and 
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) says 5, but the people with albinism are persons 3, 6, 7, 8 and 

## context

- Tried 30; the AI judged 11 applicable (not applicable: {'The question tests details of a named condition (marasmus) and its dietary treatment, so t': 1, 'The question tests named cell structures, red blood cells in three solutions and a phagocy': 1, 'The question tests the details of the human trachea, goblet cells, ciliated cells and the ': 1, 'The question depends on a fixed picture of human skin with labelled structures (L, O, J, K': 1, 'The question tests details of a named organ and disease (pancreas secretions, CFTR protein': 1, 'Fig. 1 is a notepad page whose printed notes name the organisms and feeding links (aquatic': 1, 'The question tests details of the human endocrine glands, the human menstrual cycle and hu': 1, "Parts (b)(i) and (b)(ii) depend on the student matching the shape of enzyme 1's active sit": 1, 'The question tests the structure of the human heart shown in an unchanged diagram, so the ': 1, 'The question tests the human heart and circulatory system, which the unchanged Fig. 1 show': 1, 'The question tests the labelled parts of the human male reproductive system shown in the u': 1, 'The question tests recall of a named process (the stages of sewage treatment) and of urea ': 1, 'The question is built around a printed diagram of a human tooth (enamel, pulp, gum, bone) ': 1, 'The question tests labelled human male reproductive anatomy and human fertilisation shown ': 1, 'The question tests the human digestive system, and the kept labelled diagram (Fig. 2) must': 1, 'The question tests the anatomy of a root cross-section shown in an unchanged picture (xyle': 1, 'The questions depend on fixed pictures (a matching diagram and a labelled human tooth sect': 1, 'The picture (human female reproductive system and human sperm cell) is printed unchanged a': 1, 'Parts (b)(i) and (b)(ii) depend on the student reading structures from the bacterial cell ': 1}).
- Variants written: 25; passed every check: **22**; blind solver agreed: 14; uncertain (it lost marks on the original): 9; questions where it did: 4.
- Questions with at least one good variant: 11 of 11. Variants corrected by a repair call after failing a check: 7.
- 114 calls (about US$0.063 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x the picture's values (-12) are missing from the text: state every value the picture showed in words
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(i) mark allocation is wrong: '3 marks for three or four labels corre

## both

- Tried 5; the AI judged 4 applicable (not applicable: {'the original has no numbers to change': 1}).
- Variants written: 8; passed every check: **8**; blind solver agreed: 4; uncertain (it lost marks on the original): 2; questions where it did: 1.
- Questions with at least one good variant: 4 of 4. Variants corrected by a repair call after failing a check: 1.
- 29 calls (about US$0.097 per question; with several workers the cost is split by calls).
- Why variants failed:

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | context | 3 | 3 | 6 | 6 | 100% |
| B | both | 1 | 1 | 2 | 2 | 100% |
| B | numbers | 6 | 6 | 12 | 12 | 100% |
| K | context | 4 | 4 | 9 | 8 | 89% |
| K | numbers | 2 | 2 | 4 | 4 | 100% |
| M | both | 3 | 3 | 6 | 6 | 100% |
| M | context | 1 | 1 | 2 | 2 | 100% |
| M | numbers | 1 | 1 | 2 | 2 | 100% |
| W | context | 3 | 3 | 8 | 6 | 75% |
| W | numbers | 4 | 4 | 11 | 8 | 73% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 2 | 1 | the mark scheme is still wrong after N repairs: (P) says N but the people with albinism are persons N and N wh |
| 2 | 1 | the picture's values (N ) are missing from the text: state every value the picture showed in words |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): N mm × N = N µm, which is correct. The scheme's (P) wordi |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) mark allocation is wrong: '_' should be N marks for three  |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x The question depends on a paired bar chart (N and N bars for seven countries), and the only figure kinds that 
- 1 x The question tests details of a named condition (P) and its dietary treatment, so the setting is the point, an
- 1 x The question tests named cell structures, red blood cells in three solutions and a phagocyte, and the unchange
- 1 x The question tests the details of the human trachea, goblet cells, ciliated cells and the human breathing syst
- 1 x The question depends on a fixed picture of human skin with labelled structures (L, O, J, K, M, N ) and tests h
- 1 x The question tests details of a named organ and disease (pancreas secretions, CFTR proteins, cystic fibrosis),
- 1 x Fig. N is a notepad page whose printed notes name the organisms and feeding links (aquatic plants, shrimps, mi
- 1 x The question tests details of the human endocrine glands, the human menstrual cycle and human contraception, a
- 1 x Parts (P) and (P) depend on the student matching the shape of enzyme N 's active site to one of eight substrat
- 1 x The question tests the structure of the human heart shown in an unchanged diagram, so the setting is the point
- 1 x The question tests the human heart and circulatory system, which the unchanged Fig. N shows, so the setting is
- 1 x The question tests the labelled parts of the human male reproductive system shown in the unchanged Fig. N so t
- 1 x The question tests recall of a named process (the stages of sewage treatment) and of urea production, so chang
- 1 x The question is built around a printed diagram of a human tooth (enamel, pulp, gum, bone) and tests the names 

