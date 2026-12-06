# Plan: auto-build an end-of-unit test

Status: phase 1 implemented (see README, "Using the site"). Phase 2 (mixed tests) not started. Builds on the **Auto-build a full paper** button (`AUTO_FORMATS`, `chooseMCQ`,
`chooseStructured` near the end of `site/app.js`). Before starting, check this plan against whatever has changed on
`main`.

## What it does

A teacher picks **one unit** and a **test length**, presses **Build unit test**, and gets a balanced test drawn only
from that unit, in the same paper list as now, so it can be reordered, edited, previewed and downloaded as a PDF with
a cover page and answer key or mark schemes. Pressing again gives a different test; **Undo** restores the last paper.

## Decisions (all recommendations agreed)

1. **What is a unit?** **One syllabus topic** (e.g. Physics 4 "Electricity and magnetism"), with the option to untick
   some of its sections when a school unit covers only part of a topic (e.g. Physics 1.1–1.4). Units that span two
   topics are out of scope for the first version.
2. **One paper type or mixed?**
   - **First version: one bank at a time** (an MCQ unit test, or a theory unit test, or a practical unit test). This
     reuses the existing paper list and PDF builder unchanged.
   - Later (phase 2): a **mixed test**, Section A multiple choice + Section B structured (+ optional practical), which
     needs a paper that holds questions from more than one bank and a PDF builder that can print both styles.
3. **Test lengths.** **Lesson-sized presets** rather than full-paper sizes:

   | Bank | 30 min | 45 min | 60 min |
   |---|---|---|---|
   | Paper 2 (MCQ) | 25 questions | 35 questions | 45 questions |
   | Paper 4 (theory) | 30 marks | 45 marks | 60 marks |
   | Paper 6 (practical) | 20 marks | 30 marks | 40 marks |

   Plus a "custom" box for a number of questions or marks.
4. **Tier.** **Core / Extended / Both** choice for MCQ unit tests (using the existing tier data); Paper 4 and 6
   banks are Extended only. As built: the past-paper MCQ banks are all Extended (Paper 2 only), so the choice
   appears only for units that have both kinds, e.g. once Core AI questions are released.

## How "balanced" is decided

Within the chosen unit, in this order of priority:

1. **Every section gets a share.** Questions (MCQ) or marks (structured) are shared between the unit's sections in
   proportion to how often each section comes up in past papers, with at least one question per section where there
   is room. This is the same largest-remainder sharing `chooseMCQ` already uses for topics, one level down.
2. **Learning objectives.** Prefer questions whose objectives are not yet covered, so the test touches as many
   different objectives in the unit as possible (tags already hold `subpoints`).
3. **Question types / skills.** A mix of types: for MCQ, calculation, graph or diagram, practical and conceptual; for
   Paper 4, recall, describe and explain, calculations, data and unfamiliar contexts; for Paper 6, a mix of skills.
   No type more than about half the test unless the unit has nothing else.
4. **Difficulty.** Aim for roughly a quarter easier, half standard, a quarter harder (as far as the unit allows),
   and **order the test easier → harder** within each section, unlike a full paper, which stays in syllabus order.
   (Ordering choice: easier first overall, or syllabus order with easier first in each section; recommend the
   latter.)
5. **Exact length.** MCQ: exact number of questions. Structured: exact marks if possible, otherwise the closest,
   and say so (as the current button does).
6. **No near-repeats.** Questions already grouped as repeats are already excluded; additionally avoid two questions
   with the same objective *and* same type when there is an alternative.

## Making it fair and reusable

- **Staff-only (reserved) questions.** In staff mode, a **"Prefer questions students haven't seen"** tick box
  (on by default) fills the test from reserved AI-written questions first, then past-paper questions. Students can
  find past-paper questions (and mark schemes) online and on the public site; reserved questions they cannot.
- **Version B.** A **"Make another version"** button builds a second test on the same unit with the same balance but
  no questions in common (as far as the bank allows), for a resit or a parallel class. As built: the site keeps one
  paper per bank, so each version replaces the last (titled "…, version B"); download each before making the next,
  and Undo goes back a version.
- **Year range.** The existing year filter still applies, e.g. to keep the most recent series back for mocks.

## When the unit has too few questions

Some combinations are thin today: Biology Paper 4 topics 2 and 4 (1 question each), Biology Paper 6 topic 5
(1 question), Physics Space (16 MCQs, 19 theory questions). Behaviour:

- Before building, show the unit's capacity next to the length choice ("Unit 14: 129 MCQs, about 360 theory
  marks"), and grey out lengths the unit can't fill.
- If it still can't fill the test, build the largest balanced test possible and say what was short ("only 12 marks
  of theory questions on topic 2").
- In staff mode, offer a link to **Generate questions** for that unit (the generator can already target a section).

## Interface

In the *Your paper* panel, a second, collapsible block under **Auto-build a full paper**:

- **Unit** (drop-down of the bank's topics, with question counts) and optional section ticks.
- **Length** (30 / 45 / 60 min / custom), **Tier** (MCQ only), staff-only tick box (staff mode only).
- **Build unit test**, then **Make another version** once a test exists.
- The paper title is filled in as "Unit test: 4 Electricity and magnetism" and the cover-page time set from the length.

Choosing a unit does **not** change the main filters, so the list on the left stays as it was; the other filters
(years, sessions, question pool) still apply, as with Auto-build.

## Behind the scenes

- `site/unittest.js` (as built): the choosing, as pure functions so it runs in Node too. Structured tests finish
  with a small knapsack calculation, so they reach the closest total the unit's questions can make.
- `site/app.js`: the `UNIT_LENGTHS` table (section 3 above) and the interface code. No change to data files, scripts or workflows.
- `site/index.html` / `styles.css`: the new block.
- `site/paper.js`: no change for phase 1 (the title and time already come from the paper panel).
- Phase 2 (mixed tests) would need: papers holding `{bank, id}` pairs, a sectioned cover page and a PDF builder that
  prints an MCQ section followed by structured questions, with a combined answer key and mark scheme.

## Tests and docs

- A small JavaScript test (Node, no browser) that runs `chooseUnitTest` on the real bank files for every
  unit × length and checks: only that unit's sections, exact length where capacity allows, every section present
  where there is room, no repeats, and Version B disjoint from A.
- A browser check of the interface on one bank per subject.
- README: a short "End-of-unit tests" paragraph under "Using the site".

## Order

1. Confirm the decisions above.
2. Selection logic and its test (phase 1, single bank).
3. Interface, title and time; capacity display and short-unit messages.
4. Staff-only preference and Version B.
5. README; publish.
6. Phase 2 (mixed tests), only if wanted after using phase 1.
