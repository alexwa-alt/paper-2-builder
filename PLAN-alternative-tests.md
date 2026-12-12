# Plan: "Make Alternatives" (resisting informal cheating between class sittings)

## Goal

Classes sit the same test on different days, so students can pass information on. After a teacher has built a test
in the normal way, a **Make Alternatives** button (under **Preview paper**) opens a view that produces up to 3
alternative versions that are equally hard, cover the same syllabus points and carry the same marks, but cannot be
beaten by "what did you get for question 4?".

## Decisions so far

- **Start with Phase 1** (shuffle only, no AI), then add the AI options after a trial with two colleagues.
- **Internal assessment only.** Alternatives are never published on the site.
- **AI engine: Claude** (the site's existing Claude job setup and `CLAUDE_API_KEY` secret).
- **Daily cost cap: to be confirmed.** Build the cap in as a setting in `config.yaml`; the value is still to decide.
- **Regenerate data for graph and table questions is in scope** as its own option (see below).
- **Alternatives are cached for reuse** so nothing is paid for twice (see "Caching" below).

## What the existing code tells us (these drive the design)

1. **It is a static website** (GitHub Pages, plain JavaScript in `site/`), not a Moodle plugin. The output is a PDF or
   Word file, which can be uploaded to Moodle as normal. Nothing here needs a server of our own.
2. **Questions are pictures** cropped from past-paper PDFs (`images/1.png`), not text. Only a subset of Paper 2
   (multiple choice) questions also have a checked text version (`mcq_text.json`). So an AI cannot "edit" a question:
   it has to *read the picture, write a new question as text, and we must typeset it*. `site/mcqtext.js` already
   typesets text into the exam look for Version B, so this is partly done for multiple choice only.
3. **AI runs in GitHub Actions, staff only.** The site is public, so the browser sends an *encrypted* request
   (`Staff.sendJob`) to a workflow, the workflow calls the AI with the secret key, and saves an *encrypted* result
   that the page polls for and decrypts with the staff password (this is how workflow 8, `build-paper.yml`, works).
   Each job takes about a minute or more and costs money. The Make Alternatives view must be built around this
   "send, wait, review" pattern, not instant results.
4. **A "shuffled copy" already exists** (`paper.js`: `shuffleOrder`, `makeVersionB`) as the checkbox *Add MCQ shuffled
   copy*, and **"Check my paper with AI"** already finds questions that give away or depend on other questions.
   Make Alternatives should reuse both and eventually absorb the old checkbox.
5. **A mark scheme must change when a question changes.** Rewriting numbers means a new answer (Paper 2) or new
   mark-scheme lines (Paper 4/6). The old answer images would be wrong, so the AI must write these too.

## What each option can do, by question type

| Question type | Shuffle order | Numerical rewrite | Context shift |
|---|---|---|---|
| MCQ with checked text (no diagram) | Yes; options shuffle too (exists) | Yes, as text | Yes, as text |
| MCQ, picture only | Order only (options are locked in the picture) | Phase 3 (AI reads picture first) | Phase 3 |
| Structured (Paper 4/6), text only | Order within a section | Yes, new mark scheme written | Yes |
| Table of data (text-only), no drawing | Yes (order) | Yes, as text | Yes | 
| Graph, or any question with a diagram | Order only | **Not in v1.** Numbers are drawn into the picture | **Not in v1** (picture would no longer match) |

The view must say plainly, per question, what happened ("rewritten", "kept as original: contains a diagram") so
teachers are never surprised. Diagram questions are the biggest gap; Phase 4 addresses them.

## The screen (what the teacher sees)

Make Alternatives opens a full-page view (same pattern as `#preview`), top to bottom:

1. **Options** (checkboxes, each with a `?` help bubble like the rest of the site)
   - Shuffle question order
   - AI numerical rewriting
   - AI context shifting
   - AI data regeneration (questions built on a table or graph get a new, similar data set, and the answer is
     re-worked from it)
   - Later, as the ideas below are built: swap which quantity is unknown; new distractors.
2. **How many alternatives** (number spinner, min 1, max 3). Versions are labelled B, C, D; the original is A.
3. **Which questions** (a list with one row per question, each showing what will be possible, from the table
   above, and a tick to exclude a question, for example one that must stay identical for an exam board reason).
4. **Cost and time estimate** before anything is sent (e.g. "about 18 AI calls, roughly $0.60, 3 to 5 minutes"),
   and a **Make alternatives** button.
5. **Review** (after the job returns): each rewritten question side by side with the original, the new answer or
   mark scheme underneath, and **Accept / Edit / Regenerate / Keep original**. Nothing is exported until every
   rewritten question is accepted. (A teacher must check physics the AI wrote; this is not optional.)
6. **Export**: one PDF or Word file per version (or one combined file), each with its own answer key, plus a small
   "changes summary" sheet for the teacher listing what differs between versions.

Staff mode only (same as all AI features), because it uses the AI key.

## Architecture

```
browser (Make Alternatives view)          GitHub Actions                      browser
  options + paper  --Staff.sendJob-->  workflow 9 (or kind:"alternatives"   <--polls, decrypts-- review UI
  (encrypted request)                   in build-paper.yml)                    then export
                                         scripts/alternatives/*.py
                                         -> AI (Claude) -> checks -> encrypted result
```

New files (names follow the existing layout):

| File | Role |
|---|---|
| `site/alternatives.js` | The view: options, estimate, sending the job, polling, review screen, export hand-off |
| `site/alternatives.css` rules in `styles.css` | Layout |
| `site/typeset.js` (generalised from `mcqtext.js`) | Draw a text question (stem, parts (a)(i), tables of text, marks, answer lines) in the exam look. Needed because rewritten questions have no picture |
| `site/chartdraw.js` | Draw an exam-style graph from data (Phase 4) |
| `scripts/alternatives/datagen.py` | Run the AI's data-generating function and compute answers from the data |
| `scripts/alternatives/cache.py` | Cache keys, reading/writing the encrypted variant bank, picking unused variants, usage history |
| `scripts/alternatives/run.py` | Reads the request, loops over questions and versions, calls AI, runs checks, writes the encrypted result |
| `scripts/alternatives/prompts.py` | The AI instructions (numerical, context) and the JSON answer shape |
| `scripts/alternatives/verify.py` | The checks below |
| `.github/workflows/alternatives.yml` | Same secrets and "no question text in the log" rules as workflows 4 and 8 |
| `tests/alternatives_*.py/.mjs` | Pure-function tests (shuffle rules, number checks, typesetting) like the existing `tests/` |

The AI is asked for **structured JSON per question**, not prose:
`{id, version, stem, parts[], options[] (MCQ), answer, mark_scheme[], marks, changed: [{what, old, new}],
check_python}`. The `changed` list powers the side-by-side review and the changes summary.

### Shuffle (no AI needed)
Reuse `shuffleOrder` and the MCQ option shuffle. Rules to add: respect question groups that must stay together,
use "Check my paper with AI" results to avoid moving a question away from the one it depends on, and make sure
each version differs from the others by more than a trivial swap (a minimum number of questions in a different
position). Shuffle on its own is weak against a determined student, so it is also what is applied *on top of*
the AI options, not instead of them.

### Numerical rewriting
1. Only questions whose text we have (or that the AI can read from the picture in Phase 3) and that contain a
   calculation are sent. A cheap first pass (AI or rules) classifies "has a calculation: yes/no".
2. The AI returns new values *and* a small Python function `answer(values)` that computes the answer.
3. **Checks before the teacher ever sees it** (`verify.py`):
   - Run the function; it must match the AI's stated answer and the mark scheme's final line.
   - A **second, independent AI call solves the new question blind** (not shown the first answer) and must agree.
   - Values are physically sensible (e.g. no speed above the speed of light, no negative mass), have the same
     number of significant figures, and use "nice" numbers where the original did (so it stays hand-solvable).
   - Marks, command word (calculate/state/explain) and difficulty band are unchanged.
   - The new answer differs from the original by a clear margin (so a remembered final answer is useless),
     and differs between versions B, C and D.
4. Any question that fails twice is returned as **kept as original** with the reason shown.

### Context shifting
Same pipeline. The AI keeps the physics and the mark scheme logic identical and changes the scenario (snooker
balls on a frictionless table become steel balls on ice). Extra checks: the new context must not change which
equations or assumptions apply (friction appears or disappears; "frictionless" must stay true), uses vocabulary
suitable for the age group, avoids culturally narrow references (this is an international school), and the
blind-solve check above confirms the same method gets the same marks. For explain-type questions the mark scheme
is rewritten and flagged "needs close checking".

### Data regeneration (tables and graphs)
Typical targets: Paper 6 practical questions and Paper 4 data-handling questions ("plot the graph", "find the
gradient", "which reading is anomalous", "state the relationship").
1. The AI describes the **relationship** the original data shows (directly proportional, linear with a positive
   intercept, inverse square, exponential decay, with one anomalous point, and so on) and proposes new constants.
2. A **Python function written by the AI generates the new data** from those constants. We run it ourselves, so the
   numbers come from code, not from the AI typing them. Noise is seeded, so a version can be reproduced exactly.
3. The answer is **computed from the data**, not typed by the AI: gradient by least squares, value read off the
   line, the anomalous point's position, the percentage uncertainty, and so on.
4. Checks: the same relationship still holds (fit the data and compare the form), the same number of readings,
   the same units and decimal places, similar scatter (so it is not suddenly easier to draw a line of best fit),
   the anomaly (if any) is still clearly an anomaly, the final answer differs from the original, and a blind
   second-AI solve agrees with the computed answer.
5. **Drawing:** a table of numbers is typeset as text (Phase 3). A graph question shows a drawn graph, so the site
   needs a small chart drawer (axes, ticks, points, optional line of best fit, in the exam style, black and white).
   Where the question asks students to draw their own graph, only the data table needs to change (easy). Where the
   graph is given and students read from it, the new graph is drawn by the site (Phase 4).

### Equivalence audit (AI, one call per version)
After all versions exist, one AI pass compares them: same syllabus points, same total marks, similar difficulty,
and no question that accidentally became easier or harder. It reports a table the teacher sees on the review screen.

### Caching (never pay for the same work twice)

**Cache per question, not per test.** The same question appears in many tests, so the unit of storage is one
*variant of one question*. Building a new test from questions that already have variants costs nothing.

What is stored, each as its own cache entry so later steps can reuse earlier ones:

| Entry | Why it is worth keeping | Lifetime |
|---|---|---|
| Picture-to-text reading of a question (Phase 3) | Slowest and most expensive step; depends only on the question | Permanent |
| "Has a calculation / has a table / has a diagram" classification | Same | Permanent |
| Numerical variant (new values, answer, mark scheme, check function, verification result) | The main product | Until retired |
| Context-shift variant | Same | Until retired |
| Data-regeneration variant (constants, seed, generating function, computed answer) | Reproducible exactly from the seed | Until retired |
| Combined variants (numbers *and* context) | Built from the two entries above, not regenerated | Until retired |

Shuffle is not cached (it is free and instant); the shuffle seed is saved with the test so the same versions can
be printed again.

**Cache key:** question id + a fingerprint of the question's content (so an edited or re-extracted question
automatically misses) + option type + the **prompt/model version** in `scripts/alternatives/prompts.py` (so
improving the prompts or switching model does not silently reuse older, weaker variants; old entries stay
available but are marked "older"). Verification results are stored with the variant, so a cached variant is
never re-checked.

**Only teacher-accepted variants count as "ready".** A variant the AI wrote and the checks passed is stored as
*unreviewed*; once a teacher accepts it on the review screen it becomes *approved* and is reused without further
review. A teacher can **retire** a variant (wrong, or unhappy with it), and that is never offered again.
**Regenerate** deliberately skips the cache.

**Variant pool, not one-off variants.** The AI is asked for several variants per question when asked at all
(for example 3 to 6), because cost per extra variant is small compared with a second call later. Each version
draws a *different* variant from the pool, and only the shortfall is generated.

**Caching must not defeat the purpose.** A cached variant is only useful if students have not seen it. So each
variant records where and when it was used (**test name, class group, date**). The picker prefers variants never
used before, then least recently used, and the review screen warns when it has had to reuse one ("this variant was
used with Year 10 on 3 March"). Teachers can mark a variant as "seen by students" in bulk after a sitting.
Within a single test, versions B, C and D never share a variant.

**Where it lives.** The site has no server, so the cache is **encrypted files in the repository**
(`site/data/staff/alternatives/`, one file per bank, same encryption and same save-on-top-of-each-other method
as the existing staff data in `scripts/generator/sync.py`), read by the page after the staff password is
entered. Reasons not to store variants in the browser alone: different teachers and devices would each pay again.
The log never shows question text (the repository is public).

**What the screen shows.** The cost estimate splits **"12 variants ready from the cache, 6 to generate"**, and an
option **"Only use what is already cached"** makes a run completely free (it fills what it can and reports the
rest as "no cached variant"). A small **Variant bank** page lists variants per question with status (unreviewed,
approved, retired, times used), so teachers can approve or retire in bulk.

### Privacy and cost
Results are saved encrypted (the repository is public) and the log shows counts and cost only. Cost is shown
before sending; a daily cap in `config.yaml` (like the existing `max_runs_per_day`) prevents runaway spend.

## Phases

1. **Foundation (shuffle only).** Button and view, options, spinner, per-question availability list, shuffle
   versions A to D with answer keys, export. No AI, so no cost, and it lets us settle the screen and export early.
   Absorb the old "MCQ shuffled copy" checkbox.
2. **Text questions with AI.** New workflow and scripts, **with the variant cache from the start** (building
   it later would mean paying again for everything made before); numerical rewriting and context shifting for questions
   that already have text (checked MCQ text first); verification checks; review screen; generalised typesetter.
3. **Picture-only questions and data tables.** The AI reads the picture (vision) into text with two independent readings that must
   agree, as `scripts/mcq_transcribe.py` already does for Paper 2; then the Phase 2 pipeline. Extends coverage to
   Paper 4 and Paper 6 text-only questions. **Data regeneration for table questions** (no drawn graph) lands here,
   because it needs the picture-reading step and the generalised typesetter.
4. **Graphs and diagrams.** The chart drawer, so **data regeneration also covers questions with a given graph**;
   re-draw simple diagrams from a description (the circuit code in `scripts/generator/circuits.py` is a start);
   keep a question as "original" if it cannot be drawn.
5. **Extras from the ideas list** (below), chosen after teachers have used 1 to 3.

Each phase ships on its own and is useful on its own. A pilot on one real unit test with two colleagues (as the
repo's other features have done) should come before Phase 3.

## Risks and open questions

- **Cache growth and staleness.** Variants accumulate; the Variant bank page and "retire" keep it tidy. A prompt
  or model upgrade marks old variants "older" rather than deleting them.
- **Reuse versus exposure.** The more a variant is reused, the more students may have seen it. The usage history
  and the warning on reuse manage this, but teachers must record which classes have sat a test.
- **AI physics errors.** Mitigated by the checks and mandatory teacher review, but the review screen has to make
  checking fast or teachers will skip it. This is the main thing to test with real users.
- **Equal difficulty is a judgement.** "Same marks" is easy to check; "same difficulty" is not. Expect to tune.
- **Past-paper copyright and exam-board rules.** The bank is Cambridge past-paper material. Alternatives derived
  from it are for internal school assessment only (agreed); do not publish them on the site, and keep results
  encrypted and out of the public repository's readable files.
- **Moodle.** The site cannot write into Moodle. Files are uploaded by hand, or later the Moodle quiz import
  formats (GIFT/XML) could be added to `PLAN-export-formats.md`.
- **Still to decide:** the daily cost cap.
- **Data questions are the hardest to keep equal in difficulty** (scatter, anomalies, line-of-best-fit judgement),
  so expect Phase 3/4 data regeneration to need a real-class pilot.

## Suggested extra AI features (for discussion, ranked by value for effort)

1. **Swap the unknown** ("given v, find p" becomes "given p, find v"): same physics, different working and answer.
2. **New wrong answers for MCQ**: rewrite the three distractors around the same misconceptions so "it was C" and
   "it was the one about doubling" stop transferring.
4. **Leak test (red team)**: give an AI a student's "recollection" of version A (the answer, a rough description) and
   ask it to answer the same question in version B. If the hint helps a lot, the variant is too similar and is redone.
5. **Similarity score between versions**, shown on the review screen so teachers see how different they really are.
6. **Per-student versions**: instead of 3 fixed versions, each question has several variants and each student gets a
   random mix, with an answer-key grid. Best protection, more marking work.
7. **Copy detection afterwards**: a wrong answer that matches *another version's* correct answer points to sharing.
   Needs teachers to enter or upload student answers.
8. **Unit and representation changes** (km/h to m/s, table to graph, words to equation) as an optional checkbox.
9. **Worked solutions per version**, written and checked by the same pipeline, for marking and feedback.
10. **Search-resistance**: since these are public past papers, rewriting also stops a student finding the question
    and mark scheme online. Worth stating to teachers as a benefit.
