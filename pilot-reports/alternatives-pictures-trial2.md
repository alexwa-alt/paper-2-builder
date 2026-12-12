# Structured questions: rewriting pilot (physics-p4, 16 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.15** (272,370 tokens in, 86,606 out, 98 calls) in 2.8 minutes.

## numbers

- Tried 16; the AI judged 13 applicable (not applicable: {'The question has no numbers or data in its text; the object, image and ray positions all e': 1, 'the picture of Fig. 2 could not be cut out of the page': 1, 'Part (a) asks the student to draw the field pattern on the printed sphere diagram, and tha': 1}).
- Variants written: 38; passed every check: **22**; blind solver agreed: 10; uncertain (it lost marks on the original): 10; questions where it did: 6.
- Questions with at least one good variant: 11 of 13.
- 97 calls (about US$0.072 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x the blind solver lost marks on calculation part (a)(ii)1.
  - 5 x most of the original's numbers are still there (0): change the inputs
  - 2 x the text contains '...': write everything out in full
  - 2 x part (b) is worth 2 marks but has 1 mark points: give one mark point per mark
  - 2 x duplicate of another variant
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Gave 4.5 × 10^3 m, not 1.5λ = 1.35 × 10^4 m.)
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Gave 8.0 × 10^3 m, not 1.5λ = 2.4 × 10^4 m.)

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| K | numbers | 10 | 8 | 30 | 16 | 53% |
| W | numbers | 3 | 3 | 8 | 6 | 75% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 5 | 1 | the blind solver lost marks on calculation part (P). |
| 5 | 1 | most of the original's numbers are still there (P): change the inputs |
| 2 | 1 | the text contains '_': write everything out in full |
| 2 | 1 | part (P) is worth N marks but has N mark points: give one mark point per mark |
| 2 | 1 | the blind solver lost marks on calculation part (P) ((P): Gave N × N ^N m, not N λ = N × N ^N m.) |
| 2 | 1 | duplicate of another variant |

## Questions that never got a good variant (2): numbers p4-213, numbers p4-285

## Judged not applicable by the AI

- 1 x The question has no numbers or data in its text; the object, image and ray positions all exist only in the unc
- 1 x the picture of Fig. N could not be cut out of the page
- 1 x Part (P) asks the student to draw the field pattern on the printed sphere diagram, and that diagram cannot be 

