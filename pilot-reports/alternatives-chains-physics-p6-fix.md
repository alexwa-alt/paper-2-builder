# Structured questions: rewriting pilot (physics-p6, 25 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$5.55** (1,455,273 tokens in, 395,542 out, 269 calls) in 12.1 minutes.

## numbers

- Tried 25; the AI judged 21 applicable (not applicable: {'the original has no numbers to change': 2, 'The question depends on a printed ray-trace sheet that the student measures and draws on, ': 1, 'The kept Fig. 1 is printed unchanged and fixes the measured f = 3.1 cm and F = 15.5 cm for': 1}).
- Variants written: 66; passed every check: **31**; blind solver agreed: 7; uncertain (it lost marks on the original): 30; questions where it did: 12.
- Questions with at least one good variant: 16 of 21. Variants corrected by a repair call after failing a check: 13.
- 252 calls (about US$0.222 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x part (b) must stay as in the original (wording changed): only parts (b)(ii), (b)(iv), (d) may be rewritten
  - 2 x part (b)(i): the working gives 60, which no mark point shows: check the science and the arithmetic
  - 2 x part (b)(i): the working gives 36, which no mark point shows: check the science and the arithmetic
  - 2 x part (a) must stay as in the original (wording changed): only parts (b)(ii), (b)(iv), (d) may be rewritten
  - 2 x duplicate of another variant
  - 1 x the question has 6 distinct numbers but the original (with its picture) had 8: state every value the picture showed, wit
  - 1 x part (b)(ii): the working gives 1.68, which no mark point shows: check the science and the arithmetic
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(i) 42.60 s is correct, but check (b)(ii): 42.60/30 = 1.42 s is corre
  - 1 x part (b)(iii): the working gives 1.643, which no mark point shows: check the science and the arithmetic
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iv) T^2 = 1.98 is correct, but (c)(ii) is wrong: g = 28/2.78 = 10.07
  - 1 x part (b)(iii): the working gives 1.552, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(i): the working gives 70, which no mark point shows: check the science and the arithmetic

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| P | numbers | 21 | 16 | 68 | 31 | 46% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 17 | 3 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 13 | 2 | Fig. N shows a reading of N but the mark scheme of the part using it doesn't give that value |
| 7 | 1 | part (P) must stay as in the original (wording changed): only parts (P), (P), (P) may be rewritten |
| 4 | 1 | part (P) must stay as in the original (wording changed): only parts (P), (P), (P), (P) may be rewritten |
| 2 | 1 | part (P) must be worth N marks like the original, not N |
| 2 | 2 | duplicate of another variant |
| 1 | 1 | the question has N distinct numbers but the original (with its picture) had N : state every value the picture  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N s is correct, but check (P): N /N = N s is correct. In ( |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) T^N = N is correct, but (P) is wrong: g = N /N = N which r |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) T^N = N is fine, but (P) g = N is wrong for the variant's  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) D = (N +N )/N = N is correct. (P) V = N x N ^N x N = N x N |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) time column: the table already has N in the first row and  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The range N to N °C is carried over from the original and  |
| 1 | 1 | the question is worth N marks in total; make it N to N |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): the scheme says PN must be at least N cm from PN and less |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): N cm is outside N but ecf from G = N gives N so the  |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P) says f = N cm (accept N - N cm) with G about N - N .  |

## Questions that never got a good variant (5): numbers p6-21, numbers p6-95, numbers p6-134, numbers p6-140, numbers p6-146

## Judged not applicable by the AI

- 2 x the original has no numbers to change
- 1 x The question depends on a printed ray-trace sheet that the student measures and draws on, and none of the allo
- 1 x The kept Fig. N is printed unchanged and fixes the measured f = N cm and F = N cm for the same lens, so FN and

