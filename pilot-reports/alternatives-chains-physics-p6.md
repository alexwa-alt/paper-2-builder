# Structured questions: rewriting pilot (physics-p6, 27 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$5.97** (1,565,439 tokens in, 446,951 out, 236 calls) in 13.6 minutes.

## numbers

- Tried 27; the AI judged 21 applicable (not applicable: {"The only number is the 50.0 cm pivot mark, which is the rule's centre of mass, so changing": 1, 'The kept Fig. 1 is printed unchanged and shows the mass at the 95.0 cm mark and the 50.0 c': 1, 'the original has no numbers to change': 2, 'The question depends on a printed ray-trace sheet with measured angles and pin positions; ': 1, 'Part (a)(i) asks the student to measure f on the unchanged printed Fig. 1, so f stays 3.1 ': 1}).
- Variants written: 69; passed every check: **25**; blind solver agreed: 7; uncertain (it lost marks on the original): 17; questions where it did: 9.
- Questions with at least one good variant: 13 of 21. Variants corrected by a repair call after failing a check: 9.
- 218 calls (about US$0.221 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 23 x the opening text must stay as in the original (only the parts named may change)
  - 5 x part (b) must stay as in the original (wording changed): only parts (b)(ii), (b)(iv), (d) may be rewritten
  - 4 x duplicate of another variant
  - 2 x part (b)(i): the working gives 42, which no mark point shows: check the science and the arithmetic
  - 2 x part (b)(i): the working gives 43, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(ii): the working gives 1.79, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(ii): the working gives 1.1, which no mark point shows: check the science and the arithmetic
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii): T = 1.42 s is wrong; 21.30 / 15 = 1.42 is correct, so this is f
  - 1 x part (b)(ii): the working gives 1.55, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(ii): the working gives 1.674, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(iii): the working gives 1.62, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(iii): the working gives 2.471, which no mark point shows: check the science and the arithmetic

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| P | numbers | 21 | 13 | 73 | 25 | 34% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 24 | 6 | the opening text must stay as in the original (only the parts named may change) |
| 15 | 3 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 10 | 1 | Fig. N shows a reading of N but the mark scheme of the part using it doesn't give that value |
| 5 | 1 | part (P) must stay as in the original (wording changed): only parts (P), (P), (P) may be rewritten |
| 4 | 2 | duplicate of another variant |
| 4 | 1 | part (P) must stay as in the original (wording changed): only parts (P), (P), (P), (P) may be rewritten |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): T = N s is wrong; N / N = N is correct, so this is fine.  |
| 1 | 1 | the text refers to Fig. N which is not given |

## Questions that never got a good variant (8): numbers p6-8, numbers p6-21, numbers p6-51, numbers p6-95, numbers p6-140, numbers p6-146, numbers p6-181, numbers p6-200

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x The only number is the N cm pivot mark, which is the rule's centre of mass, so changing it would break W = Px/
- 1 x The kept Fig. N is printed unchanged and shows the mass at the N cm mark and the N cm mark, but the task requi
- 1 x The question depends on a printed ray-trace sheet with measured angles and pin positions; with the figure left
- 1 x Part (P) asks the student to measure f on the unchanged printed Fig. N so f stays N cm and F stays N cm, which

