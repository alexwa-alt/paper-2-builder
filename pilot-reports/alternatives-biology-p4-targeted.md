# Structured questions: rewriting pilot (biology-p4, 10 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.81** (393,534 tokens in, 119,851 out, 102 calls) in 4.3 minutes.

## numbers

- Tried 7; the AI judged 7 applicable (not applicable: none).
- Variants written: 15; passed every check: **14**; blind solver agreed: 6; uncertain (it lost marks on the original): 8; questions where it did: 4.
- Questions with at least one good variant: 7 of 7. Variants corrected by a repair call after failing a check: 6.
- 67 calls (about US$0.170 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the blind solver lost marks on calculation part (c)(i) ((c)(i): Method correct, but 212.5 is not rounded to 2 s.f. as 21

## context

- Tried 3; the AI judged 3 applicable (not applicable: none).
- Variants written: 7; passed every check: **6**; blind solver agreed: 0; uncertain (it lost marks on the original): 7; questions where it did: 3.
- Questions with at least one good variant: 3 of 3. Variants corrected by a repair call after failing a check: 4.
- 35 calls (about US$0.207 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: The scheme says 'allow 1.6 s gap at 5.1 to 6.7 s as the transition, igno

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | context | 1 | 1 | 2 | 2 | 100% |
| A | numbers | 1 | 1 | 2 | 2 | 100% |
| K | numbers | 1 | 1 | 2 | 2 | 100% |
| M | context | 1 | 1 | 3 | 2 | 67% |
| M | numbers | 1 | 1 | 2 | 2 | 100% |
| W | context | 1 | 1 | 2 | 2 | 100% |
| W | numbers | 4 | 4 | 9 | 8 | 89% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Method correct, but N is not rounded to N s.f. as N  |
| 1 | 1 | the mark scheme is still wrong after N repairs: The scheme says '_', which is contradictory. Also the '_' peak |

## Questions that never got a good variant (0): none

## Judged not applicable by the AI


