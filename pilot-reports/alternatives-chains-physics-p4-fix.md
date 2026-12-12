# Structured questions: rewriting pilot (physics-p4, 33 questions, effort medium)

- Model claude-sonnet-5-5; real cost **US$3.62** (1,088,724 tokens in, 262,627 out, 292 calls) in 10.4 minutes.

## numbers

- Tried 33; the AI judged 25 applicable (not applicable: {'the original has no numbers to change': 3, 'Part (c) is a qualitative sketch with no numerical values to change, and the figure it use': 1, 'Part (b)(i) must stay exactly as in the original, with its answer of 0.50 kg, but that ans': 1, 'The kept circuit figure (Fig. 1) is printed unchanged and shows a 30 ohm and a 20 ohm resi': 1, 'The transformer circuit diagram (coils with a core) cannot be drawn with the available fig': 1, 'The required values 198 and 79 are in the (b) introduction, but (b)(i) must keep its origi': 1}).
- Variants written: 68; passed every check: **40**; blind solver agreed: 14; uncertain (it lost marks on the original): 31; questions where it did: 15.
- Questions with at least one good variant: 21 of 25. Variants corrected by a repair call after failing a check: 14.
- 291 calls (about US$0.110 per question; with several workers the cost is split by calls).
- Why variants failed:
  - 5 x part (b)(ii) must stay as in the original (wording changed): only parts (b)(iii) may be rewritten
  - 5 x part (c)(i): the working gives 1700, which no mark point shows: check the science and the arithmetic
  - 3 x part (a) must stay as in the original (wording changed): only parts (a)(i), (a)(ii) may be rewritten
  - 2 x the mark scheme is still wrong after 2 repairs: (b)(i) still shows the original working '32 × 10 × 2.5 / 800 J'. For thi
  - 1 x every calculated answer is the same as the original's: the values did not change
  - 1 x part (b)(i): the working gives 600, which no mark point shows: check the science and the arithmetic
  - 1 x part (b)(i): the working gives 1120, which no mark point shows: check the science and the arithmetic
  - 1 x the mark scheme is still wrong after 2 repairs: (b) 9.9 × 1.7 × 10^3 = 16830 kg, which is 1.7 × 10^4 kg to 2 s.f. (fine)
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iv) gives the ammeter reading as 2.1 A. The current in the 6.0 Ω res
  - 1 x the mark scheme is still wrong after 2 repairs: (b)(iv) says the ammeter reads 2.1 A, but it should be 1.5 A. The 3.0 Ω 
  - 1 x the blind solver lost marks on calculation part (b)(iii) ((b)(iii): Student gave 3.6 A, not 0 A; the diode in this branc
  - 1 x the mark scheme is still wrong after 2 repairs: In (b)(ii): Q = 2.5 × 10^17 × 1.6 × 10^-19 = 0.040 C is correct, but I =

## Pass rate by class and kind (A = no figure, B = redrawable figure)

| class | kind | questions | with a good variant | variants | passed | pass rate |
|---|---|---|---|---|---|---|
| P | numbers | 25 | 21 | 68 | 40 | 59% |

## Failure reasons (particulars removed), most frequent first

| times | questions | reason |
|---|---|---|
| 7 | 2 | part (P): the working gives N which no mark point shows: check the science and the arithmetic |
| 5 | 1 | part (P) must stay as in the original (wording changed): only parts (P) may be rewritten |
| 3 | 1 | part (P) must stay as in the original (wording changed): only parts (P), (P) may be rewritten |
| 2 | 1 | the mark scheme is still wrong after N repairs: (P) still shows the original working '_'. For this variant it  |
| 1 | 1 | every calculated answer is the same as the original's: the values did not change |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) N × N × N ^N = N kg, which is N × N ^N kg to N s.f. (P), b |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) gives the ammeter reading as N A. The current in the N Ω r |
| 1 | 1 | the mark scheme is still wrong after N repairs: (P) says the ammeter reads N A, but it should be N A. The N Ω  |
| 1 | 1 | the blind solver lost marks on calculation part (P) ((P): Student gave N A, not N A; the diode in this branch  |
| 1 | 1 | the mark scheme is still wrong after N repairs: In (P): Q = N × N ^N × N × N ^N = N C is correct, but I = N /  |
| 1 | 1 | the mark scheme is still wrong after N repairs: Data are inconsistent with the scheme. With background N corre |
| 1 | 1 | the mark scheme is still wrong after N repairs: The data do not support background = N : corrected values are  |
| 1 | 1 | the blind solver scored N /N well below the original's N /N |
| 1 | 1 | keep Table N to at most N data rows |
| 1 | 1 | the mark scheme is still wrong after N repairs: Part (P) says to accept a background of N to N counts/s and to |

## Questions that never got a good variant (4): numbers p4-121, numbers p4-257, numbers p4-335, numbers p4-542

## Judged not applicable by the AI

- 3 x the original has no numbers to change
- 1 x Part (P) is a qualitative sketch with no numerical values to change, and the figure it uses must stay identica
- 1 x Part (P) must stay exactly as in the original, with its answer of N kg, but that answer comes from the N cm^N 
- 1 x The kept circuit figure (Fig. N ) is printed unchanged and shows a N ohm and a N ohm resistor, so changing tho
- 1 x The transformer circuit diagram (coils with a core) cannot be drawn with the available figure kinds (graph, gr
- 1 x The required values N and N are in the (P) introduction, but (P) must keep its original mark scheme (N protons

