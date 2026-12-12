# Structured questions: rewriting pilot (physics-p4, 55 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$5.00** (1,243,081 tokens in, 345,962 out, 459 calls) in 10.6 minutes.

## numbers

- Tried 35; the AI judged 30 applicable (not applicable: {'the original has no numbers to change': 3, 'Part (b)(i) asks the student to draw the continued ray on the curved optical fibre picture': 1, 'Parts (a)(i), (a)(ii) and (a)(iii) need the student to mark crosses and draw an arrow on t': 1}).
- Variants written: 73; passed every check: **58**; blind solver agreed: 32; uncertain (it lost marks on the original): 28; questions where it did: 12.
- Questions with at least one good variant: 29 of 30. Variants corrected by a repair call after failing a check: 0.
- 296 calls (about US$0.094 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x the original has no numbers to change
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii) The expected acceleration is wrong. The data are v = 0.024t^2, s
  - 1 x the mark scheme is still wrong after 2 repairs: (a) 0.30 × 9.8 × 8.0 = 23.52 J, so the answer 24 J is fine, but 'accept 
  - 1 x the mark scheme is still wrong after 2 repairs: (a)(i) The line starts at (12 s, 80 m), which is wrong. The train accele
  - 1 x the mark scheme is still wrong after 2 repairs: Accepted alternative '43 000 J, 4.3 × 10^4 J or 43 kJ' is fine at 2 s.f.
  - 1 x the mark scheme is still wrong after 2 repairs: The worked answer in (b)(ii) is wrong: 0.52 × 4200 × 21 = 45 864 J, whic
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(i) 39 000 / (0.50 × 18.0) = 4333 J/(kg °C), so '4 300' is only a rou
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iv) 1/120 + 1/50 = 0.02833, so RT = 35.29 ohm and 35.3 ohm is correc
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iii)2: if 13 A is used from (b)(i), the ecf total should be 13 + 6.5
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iii)2: the accepted range 'from 8 A up to but not including 12 A' an
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(ii) scheme assigns the third blank 'relay coil' but the original ans

## context

- Tried 15; the AI judged 11 applicable (not applicable: {'The picture is a fixed ray diagram of a lens and an object O, and the answers depend on it': 1, 'The question is about a named device, the electric bell, and its kept diagram (Fig. 2) is ': 1, 'Fig. 1 is fixed and shows a motorcyclist on a motorcycle on a bending track, so the settin': 1, 'the picture of Fig. 2 could not be cut out of the page': 1}).
- Variants written: 27; passed every check: **22**; blind solver agreed: 15; uncertain (it lost marks on the original): 7; questions where it did: 3.
- Questions with at least one good variant: 11 of 11. Variants corrected by a repair call after failing a check: 4.
- 117 calls (about US$0.087 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 1 x the mark scheme is still wrong after 2 repairs: The (a) scheme is mis-structured. It lists 'B1' for the fuel plus 'B1' f
  - 1 x the mark scheme is still wrong after 2 repairs: In (a) the mark scheme gives 'B1' for each description point but lists t
  - 1 x the picture's values (-6) are missing from the text: state every value the picture showed in words
  - 1 x the mark scheme is still wrong after 2 repairs: (c) The 'accept 3.4 to 3.5 J, e.g. 3.41 J if 0.77 J used' is inconsisten
  - 1 x the mark scheme is still wrong after 2 repairs: Part (c): the final change is 5.12 - 1.12 = 4.00 J, which is correct, so

## both

- Tried 5; the AI judged 5 applicable (not applicable: none).
- Variants written: 10; passed every check: **10**; blind solver agreed: 7; uncertain (it lost marks on the original): 2; questions where it did: 1.
- Questions with at least one good variant: 5 of 5. Variants corrected by a repair call after failing a check: 2.
- 36 calls (about US$0.080 per question; with several workers the cost is split by calls).
- Why variants failed:

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| A | both | 2 | 2 | 4 | 4 | 100% |
| A | context | 4 | 4 | 10 | 8 | 80% |
| A | numbers | 5 | 5 | 11 | 10 | 91% |
| B | both | 1 | 1 | 2 | 2 | 100% |
| B | context | 1 | 1 | 2 | 2 | 100% |
| B | numbers | 7 | 7 | 18 | 14 | 78% |
| K | both | 1 | 1 | 2 | 2 | 100% |
| K | context | 3 | 3 | 8 | 6 | 75% |
| K | numbers | 9 | 9 | 20 | 18 | 90% |
| M | numbers | 2 | 1 | 8 | 2 | 25% |
| W | both | 1 | 1 | 2 | 2 | 100% |
| W | context | 3 | 3 | 7 | 6 | 86% |
| W | numbers | 7 | 7 | 16 | 14 | 88% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 5 | 1 | the original has no numbers to change |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The expected acceleration is wrong. The data are v = N t^N |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N × N × N = N J, so the answer N J is fine, but '_' is fin |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The line starts at (N s, N m), which is wrong. The train a |
| 1 | 1 | the mark scheme is still wrong after N repairs: Accepted alternative '_' is fine at N s.f. but the '_' note is |
| 1 | 1 | the mark scheme is still wrong after N repairs: The worked answer in (P) is wrong: N × N × N = N J, which is N |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N / (N × N ) = N J/(kg °C), so '_' is only a rounded value |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N /N + N /N = N so RT = N ohm and N ohm is correct. All ot |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): if N A is used from (P), the ecf total should be N + N +  |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P): the accepted range '_' and the examples N A, N A, N A are |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) scheme assigns the third blank '_' but the original answer |
| 1 | 1 | the mark scheme is still wrong after N repairs: The (P) scheme is mis-structured. It lists '_' for the fuel pl |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P) the mark scheme gives '_' for each description point bu |
| 1 | 1 | the picture's values (N ) are missing from the text: state every value the picture showed in words |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) The '_' is inconsistent: N - (N + N ) = N J, which is fine |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P): the final change is N - N = N J, which is correct, s |

## Questions that never got a good variant (1): numbers p4-34

## Judged not applicable by the AI

- 3 x the original has no numbers to change
- 1 x Part (P) asks the student to draw the continued ray on the curved optical fibre picture, so the question depen
- 1 x Parts (P), (P) and (P) need the student to mark crosses and draw an arrow on the wave diagram, and that diagra
- 1 x The picture is a fixed ray diagram of a lens and an object O, and the answers depend on its unseen geometry (o
- 1 x The question is about a named device, the electric bell, and its kept diagram (Fig. N ) is printed unchanged, 
- 1 x Fig. N is fixed and shows a motorcyclist on a motorcycle on a bending track, so the setting cannot be changed 
- 1 x the picture of Fig. N could not be cut out of the page

