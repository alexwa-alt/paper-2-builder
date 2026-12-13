# Structured questions: rewriting pilot (physics-p4, 28 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$3.31** (1,030,109 tokens in, 242,623 out, 243 calls) in 7.5 minutes.

## numbers

- Tried 28; the AI judged 22 applicable (not applicable: {'the original has no numbers to change': 3, 'Only part (c) may change, and it is a qualitative sketch with no numbers; the graph must s': 1, 'The depth and atmospheric pressure are given in the opening text, and the mark scheme for ': 1, 'Part (b)(i) must stay unchanged with its answer of 0.50 kg, but that answer depends on the': 1}).
- Variants written: 66; passed every check: **33**; blind solver agreed: 15; uncertain (it lost marks on the original): 18; questions where it did: 9.
- Questions with at least one good variant: 17 of 22. Variants corrected by a repair call after failing a check: 4.
- 237 calls (about US$0.118 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 8 x the opening text must stay as in the original (only the parts named may change)
  - 5 x part (b)(ii) must stay as in the original (wording changed): only parts (b)(iii) may be rewritten
  - 5 x part (c)(i): the working gives 1700, which no mark point shows: check the science and the arithmetic
  - 5 x part (c)(i): the working gives 40, which no mark point shows: check the science and the arithmetic
  - 3 x part (c)(ii): the working gives 0.25, which no mark point shows: check the science and the arithmetic
  - 1 x the text refers to Fig. 3, which is not given
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) says 25 cm, which is wrong. At 5.0 N one spring extends 12.5 cm 
  - 1 x part (b)(i): the working gives 1440, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(i): the working gives 720, which no mark point shows: check the science and the arithmetic
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(i) still shows the original working '32 × 10 × 2.5 / 800 J'. For thi
  - 1 x every calculated answer is the same as the original's: the values did not change
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iv) gives 2.1 A, but the ammeter reading is 1.2 A (only the 7.5 Ω br

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| P | numbers | 22 | 17 | 66 | 33 | 50% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 16 | 3 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 8 | 2 | the opening text must stay as in the original (only the parts named may change) |
| 5 | 1 | part (P) must stay as in the original (wording changed): only parts (P) may be rewritten |
| 1 | 1 | the text refers to Fig. N which is not given |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) says N cm, which is wrong. At N one spring extends N cm (k |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) still shows the original working '_'. For this variant it  |
| 1 | 1 | every calculated answer is the same as the original's: the values did not change |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) gives N A, but the ammeter reading is N A (only the N Ω br |
| 1 | 1 | duplicate of another variant |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P), '_' is wrong: a higher RN takes a larger share, so the |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N ×N ^N × N ×N ^N = N C, and N /N = N A, so '_' is fine, b |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): the scheme says E points right to left along the bot |

## Questions that never got a good variant (5): numbers p4-39, numbers p4-231, numbers p4-257, numbers p4-335, numbers p4-418

## Judged not applicable by the AI

- 3 x the original has no numbers to change
- 1 x Only part (P) may change, and it is a qualitative sketch with no numbers; the graph must stay as it is for the
- 1 x The depth and atmospheric pressure are given in the opening text, and the mark scheme for (P) (N × N ^N Pa) de
- 1 x Part (P) must stay unchanged with its answer of N kg, but that answer depends on the N cm^N and N kg/m^N given

