# Structured questions: rewriting pilot (physics-p6, 3 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$0.62** (154,544 tokens in, 41,846 out, 27 calls) in 3.1 minutes.

## numbers

- Tried 3; the AI judged 2 applicable (not applicable: {'Part (a)(i) needs both initial temperatures read from a figure showing two thermometers (b': 1}).
- Variants written: 6; passed every check: **3**; blind solver agreed: 2; uncertain (it lost marks on the original): 2; questions where it did: 1.
- Questions with at least one good variant: 2 of 2. Variants corrected by a repair call after failing a check: 3.
- 25 calls (about US$0.208 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(iv): R = 0.14 Ω/cm is inconsistent with G ≈ 1.9. The data (0.39 V at
  - 1 x part (c)(ii): the working gives 2.5, which no mark point shows: check the science and the arithmetic
  - 1 x part (c)(ii): the working gives 1.4, which no mark point shows: check the science and the arithmetic

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| P | numbers | 2 | 2 | 6 | 3 | 50% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 2 | 1 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): R = N Ω/cm is inconsistent with G ≈ N . The data (N V at  |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI

- 1 x Part (P) needs both initial temperatures read from a figure showing two thermometers (beakers A and B), but a 

