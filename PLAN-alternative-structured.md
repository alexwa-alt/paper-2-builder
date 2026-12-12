# Plan: Make Alternatives for structured questions (Paper 4 theory and Paper 6 practical)

Phase 2 (done) rewrites **multiple-choice** questions. This plan extends the same feature to **structured** questions: the
written, multi-part questions in the Paper 4 and Paper 6 banks of Physics, Chemistry and Biology. Same rules as before:
internal assessment only, staff only, Claude as the AI, every rewrite is checked and then signed off by a teacher, everything
the AI writes is cached so it is never paid for twice.

## Why this is harder than multiple choice

| | Multiple choice (done) | Structured (this plan) |
|---|---|---|
| What is rewritten | one stem and four options | a context, several parts (a)(i), (a)(ii)..., tables and figures |
| Answer | one letter | a **mark scheme** with several marking points per part, method and error-carried-forward marks |
| Checking | recompute one number, blind-solve once | every calculation part, the **mark scheme itself**, and the marks adding up |
| Pictures | none | figures hold the numbers (a forcemeter reading, a graph, a circuit). If the numbers change, the picture must be **redrawn** |
| Shown to students as | typeset picture | typeset pages **plus** a typeset mark scheme per version |

Two things from the multiple-choice work carry over unchanged: **the version builder already prints a separate mark scheme for
each version** when structured questions move (`msPerVersion` in `site/paper.js` and `site/word.js`), and the **variant bank**
(encrypted cache) already exists. So the new work is: writing and checking a structured variant, drawing it, and reviewing it.

## What the repository already gives us

- **`enriched.json` for every structured bank** (workflow 2c) holds all 2,444 questions as text: context, tables, figure
  descriptions, parts with their marks, and the mark scheme points. We do not have to read pictures first. (This was Phase 3's
  expensive step in the first plan; it is already done.)
- **A renderer** (`scripts/generator/render.py`): `structured_pages` and `mark_scheme_pages` already turn text into page images in
  the house style. This is how approved AI-written questions are shown today.
- **Figure drawers** that never use an AI picture (`figures.py`): graphs with a grid, scale readings (rulers, measuring cylinders,
  thermometers, forcemeters) and circuit diagrams (`circuits.py`).
- **A schema for structured questions** (`GenStructured`, `Part`, `Figure` in `scripts/generator/schema.py`) with checks
  (`checks.py`).
- **The safe arithmetic evaluator** from `scripts/alternatives/verify.py`, and `Vault.imageURL`, which already decrypts staff-only
  images in the browser.

## How much can be covered (audit, `pilot-reports/structured-audit.md`)

Sorted by key words in each figure's description, so the B/C split is an estimate that the pilot must confirm.

| Bank | Questions | A: no figure | B: redrawable | C: shuffle only | with a calculation (A+B) |
|---|---|---|---|---|---|
| Physics Paper 4 | 671 | 159 | 101 | 411 | 194 |
| Physics Paper 6 | 367 | 32 | 49 | 286 | 35 |
| Biology Paper 4 | 644 | 57 | 77 | 510 | 39 |
| Biology Paper 6 | 135 | 7 | 3 | 125 | 8 |
| Chemistry Paper 4 | 487 | 181 | 19 | 287 | 71 |
| Chemistry Paper 6 | 140 | 67 | 8 | 65 | 12 |
| **All** | **2,444** | **503** | **257** | **1,684** | **359** |

So about **760 questions (31%)** can be rewritten and about **1,680 (69%)** can only be shuffled. Most questions have a figure, and most of
those figures are photographs, drawings or apparatus. This is lower than my first guess, so Paper 6 (mostly apparatus and readings from
real equipment) gains much less than hoped; Physics Paper 4 gains most.

Most questions have a figure, so **figures decide coverage**, not text. I would sort every question into three kinds:

- **A. Text and tables only** (503 questions). Everything can be rewritten and redrawn with the page renderer. First target.
- **B. Figures the code can redraw**: graphs, scale readings, circuits, simple labelled charts. The AI gives the figure as numbers
  (a "figure spec"), our code draws it. 
- **C. Figures we cannot redraw** (apparatus photos, organism drawings, complex diagrams). These stay as they are. They can still be
  **shuffled**, and shown as "cannot be rewritten" in the list. We never let an AI draw a picture.

Rule for context shifting: if a figure stays, the new context must still be true of it. So a question with an un-redrawable
figure is only offered **numbers-only if the figure shows no values**, otherwise it is kept as original.

## The rewrite: what the AI produces

For each question the AI returns one structured object, not free text:

- **context**, **tables** and **figure specs** (new values, same layout);
- **parts**, in the same labels and order as the original, each with the **same marks**;
- a **mark scheme** per part in the repository's marking style (C1, M1, A1, "OR", ecf), with the worked answer, **plus the
  calculation as an expression** for each numeric part, like the multiple-choice `expression` field, so code can re-run it;
- a `changed` list (what moved: "mass 0.44 kg to 0.62 kg") for the review screen.

Kinds as in Phase 2: **numbers**, **context** and **both**. "Data regeneration" is part of **numbers** here: the values in a table or graph are inputs too, and the answers are re-derived.
Parts that are recall or explanation ("explain what is meant by mass") are copied unchanged in a numbers-only variant. A
question where nothing would change is reported "not applicable" and remembered (already built).

## The checks (this is the heart of it)

A wrong mark scheme is the worst failure, because a teacher may trust it. Four independent layers, all before a teacher sees it:

1. **Structure by code.** Same part labels and order; each part's marks equal the original's; mark points add to the part marks;
   total unchanged; no placeholder text; no leftover old value in the text unless it is legitimately reused; figure spec valid
   (`figures.problems`); every number in a mark scheme that is not derived is present in the question.
2. **Arithmetic by code.** Each numeric part's expression is run with the new values and must match the mark scheme answer within
   rounding; **error-carried-forward chains** are re-run (answer of (b)(i) feeds (b)(ii)); significant figures follow the original.
3. **Blind solve and mark.** One AI call answers the variant like a strong student, never seeing the scheme; a second call **marks
   that answer against the new mark scheme** and must award full marks. The **original question is the control** (solved and marked
   against the original scheme): if the control does not score full marks, the check is "uncertain", as in Phase 2.
4. **Equivalence audit.** One call compares original and variant part by part: same skill, same command word, same difficulty, no
   extra step, no hint given away. Anything unequal is flagged as a note on the review screen (not a silent pass).

A variant that fails layers 1 or 2 is thrown away and retried once with the reason, as now. Layers 3 and 4 become badges.
**Nothing is printed until a teacher accepts it**; for structured questions the review screen shows the rendered pages and mark
scheme next to the original's.

## Drawing and storing it

Structured variants are pictures in the browser (pages and a mark scheme), unlike multiple choice, which the browser typesets itself.
Options:

- **A. Render in the job (recommended).** The job uses the existing `render.py` and figure drawers to make PNGs, encrypts them, and
  stores them in the bank folder. The browser just fetches them with `Vault.imageURL`. No new typesetter in JavaScript.
- B. Render in the browser. Needs the figure drawers and mark scheme layout ported to JavaScript: large, and two renderers to keep
  in step. Not recommended.

Repository size is the catch: each variant is about 2 to 4 page images and 1 mark scheme image. To keep the repository from growing
without limit:

- store the **specification (text and numbers)** permanently (small), and the **images** as a cache;
- images of **unreviewed** variants are kept for a few days then deleted (the same way results are pruned now) and re-rendered from
  the spec on demand; **approved** variants keep theirs;
- greyscale, 150 dpi, run through the existing image compressor.

Git history keeps deleted files, so I would measure growth in the pilot and set a ceiling in `config.yaml`.

## Putting a variant into the test

- The version builder's `variantFor(q, v, section)` hook already exists. For a structured question it supplies `pages` (the images)
  and `ms` (mark scheme images) instead of text. The existing per-version mark scheme printing then works as it does for shuffled
  structured questions.
- Word export: images are inserted the same way as the shuffled structured questions today.
- Version A is always the original scanned pages. A variant is typeset in the house style, so it will look slightly different from a
  scan. For multiple choice we accepted this; the review screen should say so, and the same applies here.

## The screen

Same view and the same two AI tick boxes (plus **AI data regeneration**, which becomes real here). Changes:

- The list of questions says what will happen to each: "Moves; numbers and mark scheme rewritten", "Moves only (figure cannot be
  redrawn)", "Kept fixed".
- The cost estimate counts structured variants separately (they cost much more).
- The review card shows original pages and rewritten pages side by side, the changes list, the four check badges, and the new mark
  scheme under the question. One **Use this wording** tick per variant, as now; **Write new variants for this question** as now.

## Cost (to be measured, not promised)

A structured variant is several times the size of a multiple-choice one, and needs an extra marking call. My expectation is roughly
**US$0.10 to 0.30 per accepted variant**, so a six-question test with two alternatives would cost a few dollars **the first time**
and nothing when its variants are reused. A pilot will give real numbers (as the multiple-choice pilots did: estimated first,
measured second). **Pre-writing variants for whole banks is not recommended**: 2,444 questions at three variants each would be
hundreds of dollars for questions that may never be set. Write on demand, per test, and let the bank fill up through use. The
daily and per-run caps already in `config.yaml` apply, and I would add a separate, lower cap for structured work.

## Built so far (code, not yet wired to the website or a workflow)

`scripts/alternatives/structured_*.py`: the variant shape (reusing the generator's `Part` and `Figure`), the prompts, the code checks
(`structured_verify.py`: marks, labels, arithmetic of every `working`, "did the numbers change", powers and subscripts printable), the
pipeline with blind solve-and-mark and the equivalence audit (`structured_generate.py`), and drawing a variant as pages plus a mark scheme
with the generator's renderer. 20 unit tests use a fake AI. Still to do: workflow/job wiring, the image bank, the review screen, a pilot.

## Pilot results so far (Physics Paper 4, questions with no figure; reports in `pilot-reports/`)

Three real runs, about US$2 in total of the US$15. Run 3 (20 questions, US$1.00, about US$0.05 per question including the checks):

| Kind | Questions | AI says applicable | Variants written | Passed every check |
|---|---|---|---|---|
| Numbers | 10 | 9 | 22 | 18 |
| Context | 5 | 2 | 7 | 4 |
| Numbers and context | 5 | 4 | 13 | 6 |

Every applicable numbers question got at least one good variant. Most conceptual and recall questions are rightly judged "not
applicable" for context shifting. The first runs failed almost entirely on my own checks (zero-mark introduction parts, deeper part
labels, a number reader that mis-read tiny values and "A1 120 000"); those are fixed. Remaining failures are real: the AI dropping an
introductory part (now listed explicitly in the prompt), a blank part text, a context too close to the original, and the blind
solver losing marks on a calculation part, which is the check doing its job. Real cost is about a third of my US$0.10 to 0.30
estimate.

## Phases

1. **Audit and pilot design (no or tiny spend).** *Audit done* (`scripts/alternatives/structured_audit.py`, `pilot-reports/structured-audit.md`): all 2,444 questions classified A/B/C from `enriched.json` by code. Write the
   structured schema, prompts and the four checks with unit tests (fake AI, like Phase 2). Settle storage and image size on a few
   hand-made examples.
2. **Physics Paper 4, kind A (text and tables).** Numbers and context. Render in the job, review screen with images, export to PDF
   and Word with per-version mark schemes. Pilot on about 15 questions (a few dollars). Gate: teachers read the pilot output and
   tell us whether the mark schemes are trustworthy.
3. **Data regeneration for tables.** New values in results tables with answers re-derived. Physics and Biology Paper 4/6 data
   questions.
4. **Paper 6 and figures (kind B).** Scale readings first (figures.draw_scale), then graphs and plotting tasks, then circuits. This
   is where most Physics Paper 6 questions become available. Equivalence audit tuned here (the same skill with different readings).
5. **Chemistry and Biology.** Much less calculation, so mostly context shifting and data change. New prompts for the subject, more
   weight on the equivalence audit (a changed context in biology can change the science). Teacher sign-off is stricter.
6. **Mixed tests and polish.** Variants inside mixed multiple-choice plus structured tests; bulk approve/retire; "used in which
   test" report across both kinds.

Each phase ships on its own. Because every phase writes into the same variant bank, nothing is thrown away between phases.

## Risks

- **A mark scheme that is wrong but plausible.** The main risk. Mitigated by the four layers and mandatory teacher acceptance; I would
  also show the "blind solver agreed" badge prominently and never auto-accept.
- **Difficulty drift** (an easier or harder variant is unfair between classes). The equivalence audit and a teacher check; numbers
  chosen to keep the same level of arithmetic. Marks are never changed.
- **Figure and text disagree.** Figures are drawn from the same spec the text uses, and the checks compare them.
- **Unusual layouts** (long tables, fold-out figures, answer lines) fail to render nicely. Those questions fall back to "cannot be
  rewritten". Expect a share to stay original and say so honestly in the list.
- **Cost and repository growth.** Per-test on-demand generation, caps, image pruning, a measured ceiling.
- **Exam-board style.** Marking points must use the board's phrasing. The existing mark scheme text in `enriched.json` is given to the
  AI as style examples.

## Decisions agreed

1. **Order:** Physics Paper 4, then Physics Paper 6, then Chemistry, then Biology.
2. **Budget:** up to US$15 for the structured pilot and testing (the multiple-choice work used about US$0.8 of its US$10). Daily cap still to
   be set by the department.
3. **Sign-off:** one teacher's accept tick is enough for now; revisit later (a second person, or an "approved by" name in the bank).
4. **Look:** rewritten questions are typeset rather than scanned, as the multiple-choice ones already are; revisit if teachers object.
5. **Figures that cannot be redrawn (class C):** stay in the list as "shuffle only" and are never rewritten.

## Original decision list (answered above)

1. **Subject order.** I suggest Physics Paper 4, then Physics Paper 6, then Chemistry, then Biology (most calculation first). Agree?
2. **Budget** for the structured pilot (I suggest up to US$15) and the daily cap for this kind of work.
3. **Who signs off mark schemes?** The accept tick is per teacher; do you want a second person, or an "approved by" name recorded in
   the bank, for structured variants?
4. Are you happy that rewritten questions look **typeset** rather than scanned (as the multiple-choice ones already do)?
5. For questions that cannot be redrawn: is "keep original, shuffle only" acceptable, or should those be hidden from the list?

## Parked ideas (revisit later)

*(The first idea below, options 1 and 2, was built: see `scripts/alternatives/pictures.py` — the original picture is kept when it shows no numbers, and put into words when it does. Option 2, drawing templates, is still parked.)*

- **Questions with a labelled sketch (class C, figure kind "other").** Example: 0625_s21_qp_42 Q3 (`p4-103`, water falling 15 m over a cliff). The
  numbers could change, but the printed label on the picture would then be wrong, so these questions are only shuffled today. Option 1: let the
  AI replace a simple sketch whose only data are labelled values with a sentence ("a cliff 22 m high…"), then measure how many extra questions
  that unlocks and how many variants pass the checks. Option 2: redraw simple sketches by code from a few templates (a height, a ramp, a trolley
  on a slope). Start with option 1.
