# Structured questions: rewriting pilot (physics-p6, 32 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$5.52** (1,345,448 tokens in, 361,740 out, 306 calls) in 11.9 minutes.

## numbers

- Tried 32; the AI judged 27 applicable (not applicable: {'Part (a) requires the student to draw the distance x on the apparatus diagram, so the ques': 1, 'Parts (a)(i) and (a)(ii) are read from the unchanged rectangle outline, so x = 7.0 cm and ': 1, 'The answers to (a), (b)(i) and (b)(ii) (h_o, h_I and N) are measured from the printed pict': 1, 'Part (a)(i) is read from the test-tube diagram, which is kept and printed unchanged, so it': 1, 'Part (a) needs the student to read the pivot position from the magnified scale in the pict': 1}).
- Variants written: 58; passed every check: **41**; blind solver agreed: 18; uncertain (it lost marks on the original): 19; questions where it did: 10.
- Questions with at least one good variant: 24 of 27. Variants corrected by a repair call after failing a check: 18.
- 295 calls (about US$0.172 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(i) F0 = 0.76 N and (c)(ii) W_R = 1.5 N are inconsistent with the tab
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(i) F0 = 0.90 N and (c)(ii) W_R = 1.8 N are wrong for this setup. The
  - 1 x the mark scheme is still wrong after 2 repairs: (c)(ii) T^2 = 0.507 s^2 is correct. (c)(iii) k = 0.395×0.500/0.507 = 0.3
  - 1 x the mark scheme is still wrong after 2 repairs: (d)(ii) W = 0.9-1.1 N (1.0 N) is wrong. The graph gives l = 1.0 + 7L, so
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(i) lists e = 15, 33, 46, 65, 79 mm, but with l0 = 42 mm the values s
  - 1 x the blind solver lost marks on calculation part (b)(iii) ((b)(iii): Triangle method is correct but G = 7.1 is outside 6.
  - 1 x the blind solver lost marks on calculation part (b)(iii) ((b)(iii): The points used are data points, not read from the l
  - 1 x the mark scheme is still wrong after 2 repairs: (c) θ_A = 60 °C is wrong for the question's data: (92 + 28)/2 = 60 is co
  - 1 x the mark scheme is still wrong after 2 repairs: (c) θA = (94 + 28)/2 = 61 °C is correct, but the scheme's (e)(ii) is inc
  - 1 x the mark scheme is still wrong after 2 repairs: (a) 'D must be greater than 4f = 48 cm' is fine but the range '50 to 150
  - 1 x the mark scheme is still wrong after 2 repairs: (a) The pointer is on the 2nd small division after 0.4 A, so the reading
  - 1 x the mark scheme is still wrong after 2 repairs: (e)(ii) says the correct answer is 0.058 Ω/cm, and the accepted range 0.

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| B | numbers | 6 | 6 | 12 | 12 | 100% |
| K | numbers | 5 | 5 | 10 | 9 | 90% |
| M | numbers | 12 | 10 | 28 | 15 | 54% |
| W | numbers | 4 | 3 | 8 | 5 | 62% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) FN = N and (P) W_R = N are inconsistent with the table. Th |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) FN = N and (P) W_R = N are wrong for this setup. The pivot |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) T^N = N s^N is correct. (P) k = N ×N /N = N is correct, bu |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) W = N (N ) is wrong. The graph gives l = N + N L, so at l  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) lists e = N mm, but with lN = N mm the values should be N  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Triangle method is correct but G = N is outside N –N |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): The points used are data points, not read from the l |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) θ_A = N °C is wrong for the question's data: (N + N )/N =  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) θA = (N + N )/N = N °C is correct, but the scheme's (P) is |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is fine but the range '_' is acceptable; however (P) s |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The pointer is on the N nd small division after N A, so th |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) says the correct answer is N Ω/cm, and the accepted range  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N cm: N /N = N so N is right, but the first value N /N = N |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) RN = N RN = N /N = N → N RN = N /N = N → N . The sum N + N |
| 1 | 1 | Fig. N : the voltmeter is across '_', which is not a labelled component in the circuit |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is fine, but the '_' claim '_' should be N − N = N whi |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) '_' is wrong: A falls N − N = N °C (P), but B falls N − N  |

## Questions that never got a good variant (3): numbers p6-37, numbers p6-252, numbers p6-299

## Judged not applicable by the AI

- 1 x Part (P) requires the student to draw the distance x on the apparatus diagram, so the question depends on draw
- 1 x Parts (P) and (P) are read from the unchanged rectangle outline, so x = N cm and y = N cm cannot change. They 
- 1 x The answers to (P), (P) and (P) (h_o, h_I and N ) are measured from the printed pictures, which cannot be chan
- 1 x Part (P) is read from the test-tube diagram, which is kept and printed unchanged, so its answer stays N cm. Th
- 1 x Part (P) needs the student to read the pivot position from the magnified scale in the picture, and part (P) ne

