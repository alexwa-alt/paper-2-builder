# Structured questions: rewriting pilot (physics-p4, 26 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$2.11** (523,031 tokens in, 145,293 out, 185 calls) in 4.8 minutes.

## numbers

- Tried 16; the AI judged 14 applicable (not applicable: {'The question depends entirely on a printed, full-size ray diagram: the focal length in (c)': 1, 'the picture of Fig. 2 could not be cut out of the page': 1}).
- Variants written: 43; passed every check: **21**; blind solver agreed: 13; uncertain (it lost marks on the original): 8; questions where it did: 6.
- Questions with at least one good variant: 11 of 14.
- 108 calls (about US$0.084 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x the text refers to Fig. 4, which is not given
  - 3 x most of the original's numbers are still there (0): change the inputs
  - 2 x the text contains '...': write everything out in full
  - 2 x the blind solver lost marks on calculation part (a)(ii)1.
  - 2 x the text refers to Fig. 5, which is not given
  - 2 x the text refers to Fig. 6, which is not given
  - 2 x the text refers to Fig. 11, which is not given
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Assumed 0.5λ; did not use 1.5λ or reach 1.35 × 10^4 m.
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Gave 0.5λ or 1λ; scheme requires 1.5λ = 2.4 × 10^4 m.)
  - 1 x the blind solver lost marks on calculation part (b)(ii) ((b)(ii): Used 0.5λ = 3.2 × 10^3 m; scheme requires 1.5λ = 9.6 ×
  - 1 x the mark scheme is still wrong after 2 repairs: Part (b): 8 days / 2.0 days = 4 half-lives is right, but the scheme says

## context

- Tried 6; the AI judged 5 applicable (not applicable: {'Parts (a)(i) and (a)(ii) require the student to draw rays on the supplied scale diagram an': 1}).
- Variants written: 14; passed every check: **10**; blind solver agreed: 7; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 5 of 5.
- 43 calls (about US$0.089 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 2 x the text refers to Fig. 5, which is not given
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(ii) The β-decay of He-6 (2 protons, 4 neutrons) gives 3 protons and 
  - 1 x the blind solver scored 6/9, well below the original's 9/9

## both

- Tried 4; the AI judged 3 applicable (not applicable: {"The unchanged picture is labelled 'sulfur' and shows molten liquid in a beaker, so the set": 1}).
- Variants written: 6; passed every check: **6**; blind solver agreed: 2; uncertain (it lost marks on the original): 4; questions where it did: 2.
- Questions with at least one good variant: 3 of 3.
- 19 calls (about US$0.059 per question; with several workers the cost is split by calls).
- Why variants failed:

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| K | both | 1 | 1 | 2 | 2 | 100% |
| K | context | 1 | 1 | 4 | 2 | 50% |
| K | numbers | 10 | 7 | 33 | 13 | 39% |
| W | both | 2 | 2 | 4 | 4 | 100% |
| W | context | 4 | 4 | 10 | 8 | 80% |
| W | numbers | 4 | 4 | 10 | 8 | 80% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 13 | 6 | the text refers to Fig. N which is not given |
| 3 | 1 | most of the original's numbers are still there (P): change the inputs |
| 2 | 1 | the text contains '_': write everything out in full |
| 2 | 1 | the blind solver lost marks on calculation part (P). |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Assumed N λ; did not use N λ or reach N × N ^N m.) |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Gave N λ or N λ; scheme requires N λ = N × N ^N m.) |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Used N λ = N × N ^N m; scheme requires N λ = N × N ^ |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): N days / N days = N half-lives is right, but the sch |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The β-decay of HeN (N protons, N neutrons) gives N protons |
| 1 | 1 | the blind solver scored N /N well below the original's N /N |

## Questions that never got a good variant (3): numbers p4-213, numbers p4-257, numbers p4-285

## Judged not applicable by the AI

- 1 x The question depends entirely on a printed, full-size ray diagram: the focal length in (P) is measured from th
- 1 x the picture of Fig. N could not be cut out of the page
- 1 x Parts (P) and (P) require the student to draw rays on the supplied scale diagram and measure the image distanc
- 1 x The unchanged picture is labelled '_' and shows molten liquid in a beaker, so the setting cannot be substantia

