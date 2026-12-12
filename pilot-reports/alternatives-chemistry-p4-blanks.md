# Structured questions: rewriting pilot (chemistry-p4, 13 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.96** (359,842 tokens in, 141,048 out, 103 calls) in 3.9 minutes.

## numbers

- Tried 8; the AI judged 8 applicable (not applicable: none).
- Variants written: 22; passed every check: **16**; blind solver agreed: 9; uncertain (it lost marks on the original): 5; questions where it did: 3.
- Questions with at least one good variant: 8 of 8.
- 56 calls (about US$0.133 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x every calculated answer is the same as the original's: the values did not change
  - 2 x part (b)(iii) asks for a plot: give it a figure of kind 'grid' and its number
  - 2 x part (d)(i) uses Fig. 1, which is not given

## context

- Tried 5; the AI judged 5 applicable (not applicable: none).
- Variants written: 16; passed every check: **10**; blind solver agreed: 6; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 5 of 5.
- 47 calls (about US$0.179 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x the picture's values (25) are missing from the text: state every value the picture showed in words
  - 2 x part (b)(iii) asks for a plot: give it a figure of kind 'grid' and its number
  - 1 x the wording is too close to the original: change the setting more
  - 1 x the blind solver lost marks on calculation part (c)(iv)

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | context | 1 | 1 | 4 | 2 | 50% |
| A | numbers | 5 | 5 | 14 | 10 | 71% |
| B | context | 1 | 1 | 4 | 2 | 50% |
| B | numbers | 1 | 1 | 4 | 2 | 50% |
| K | context | 1 | 1 | 2 | 2 | 100% |
| K | numbers | 1 | 1 | 2 | 2 | 100% |
| W | context | 2 | 2 | 6 | 4 | 67% |
| W | numbers | 1 | 1 | 2 | 2 | 100% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 4 | 1 | part (P) asks for a plot: give it a figure of kind '_' and its number |
| 2 | 1 | every calculated answer is the same as the original's: the values did not change |
| 2 | 1 | part (P) uses Fig. N which is not given |
| 2 | 1 | the picture's values (P) are missing from the text: state every value the picture showed in words |
| 1 | 1 | the wording is too close to the original: change the setting more |
| 1 | 1 | the blind solver lost marks on calculation part (P) |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI


