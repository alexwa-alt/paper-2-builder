# Parametric templates: biology-p4, 27 questions (batch, half price)

- Real cost **US$0.52** (240,982 tokens in, 83,695 out, 0 answers) in 6.1 minutes.
- Templates valid: **7 of 27** (26%). Variants made by code from them: **42** (6 each).
- Cost per valid template US$0.074; per variant US$0.0124; per question tried US$0.019.
- Whole-question AI rewriting for comparison: about US$0.05 to 0.10 per passing variant at 66 to 90% pass rate (Physics P4 A-class).

## Outcome per question

| outcome | questions |
|---|---|
| template rejected | 9 |
| could not make variants | 7 |
| valid | 7 |
| not applicable | 2 |
| solver disagrees | 1 |
| not solved (no answer) | 1 |

## Why not valid

- 6 x could not make variants: constraints too tight
- 5 x template rejected: with the original's values Table 1 does not give the original's numbers
- 1 x could not make variants: Unsafe: only arithmetic is allowed in the constraint 'a3 < a1 + 0.5 or a3 < 9'
- 1 x template rejected: part (a): with the original's values the text has the numbers [], the original had [1.0, 2.
- 1 x template rejected: part (b)(iv): with the original's values the working gives -87.67, which the original's mar
- 1 x template rejected: part (b)(i): with the original's values the working gives -3.913, which the original's mark
- 1 x template rejected: part (b): with the original's values the text has the numbers [1.0, 18.0, 270.0], the origi
- 1 x not applicable: The question has no numerical input values that can be varied. The answer (probability 0.5, ge
- 1 x not applicable: The question is a biology pedigree and genetic-diagram question with no numerical input values
- 1 x solver disagrees on (b)
- 1 x not solved (no answer)

## Template problems found by the checks (first attempt of the questions that failed)

- 5 x with the original's values Table 1 does not give the original's numbers
- 1 x part (a): with the original's values the text has the numbers [], the original had [1.0, 2.0]
- 1 x with the original's values the opening text has the numbers [1000.0, 1990.0, 2000.0, 2005.0], the original had []: every number of
- 1 x part (b)(iv): with the original's values the working gives -87.67, which the original's mark scheme does not show
- 1 x part (b)(i): with the original's values the working gives -3.913, which the original's mark scheme does not show
- 1 x part (b): with the original's values the text has the numbers [1.0, 18.0, 270.0], the original had [0.0, 0.0, 1.0, 18.0, 270.0]
