# Structured questions: rewriting pilot (physics-p4, 16 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$1.40** (343,621 tokens in, 99,359 out, 127 calls) in 3.9 minutes.

## numbers

- Tried 16; the AI judged 13 applicable (not applicable: {'The question depends on measuring a drawn picture (Fig. 7.1) that must stay unchanged, and': 1, 'the picture of Fig. 2 could not be cut out of the page': 1, 'Part (a) requires the student to draw the electric field pattern on a picture of a charged': 1}).
- Variants written: 36; passed every check: **24**; blind solver agreed: 19; uncertain (it lost marks on the original): 6; questions where it did: 3.
- Questions with at least one good variant: 12 of 13.
- 126 calls (about US$0.087 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x the blind solver lost marks on calculation part (a)(ii)1.
  - 2 x the text contains '...': write everything out in full
  - 2 x every calculated answer is the same as the original's: the values did not change
  - 1 x the mark scheme is still wrong after 2 repairs: The final A1 line is garbled: '40 / 9.8 = 56 / (1.4 × 9.8) = 4.08 (kg)' 
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(iii): 705600/120 = 5880 W, which rounds to 5900 W, so that part is f
  - 1 x the mark scheme is still wrong after 2 repairs: In (a)(iii), "accept 12700 W OR 12667 W OR 12.7 kW if 3.8 x 10^{6} J is 

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| K | numbers | 10 | 9 | 25 | 18 | 72% |
| W | numbers | 3 | 3 | 11 | 6 | 55% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 5 | 1 | the blind solver lost marks on calculation part (P). |
| 2 | 1 | the text contains '_': write everything out in full |
| 2 | 1 | every calculated answer is the same as the original's: the values did not change |
| 1 | 1 | the mark scheme is still wrong after N repairs: The final AN line is garbled: '_' is wrong, since N /(N ×N ) = |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): N /N = N W, which rounds to N W, so that part is fine. Th |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), "accept N W OR N W OR N kW if N x N ^{N } J is used" i |

## Questions that never got a good variant (1): numbers p4-213

## Judged not applicable by the AI

- 1 x The question depends on measuring a drawn picture (Fig. N .N ) that must stay unchanged, and the text has no n
- 1 x the picture of Fig. N could not be cut out of the page
- 1 x Part (P) requires the student to draw the electric field pattern on a picture of a charged sphere, which canno

