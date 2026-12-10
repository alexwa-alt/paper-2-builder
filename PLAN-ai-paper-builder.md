# Plan: AI-assisted paper builder ("Build with AI")

Status: proposal, not started. Builds on the conventional builders (`chooseMCQ`, `chooseStructured` in `site/app.js`;
the unit-test chooser in `site/unittest.js`; see `PLAN-unit-test.md`) and on the staff-job pattern used by Generate and
Review (`site/staff.js` seals a request, a GitHub workflow runs, the result comes back as an encrypted file). Before
starting, check this plan against whatever has changed on `main`.

## The problem

The conventional builder picks questions by syllabus section, difficulty, marks and question type. It never reads them,
so a paper can contain:

1. **Give-aways**: Q1's wording or data reveals Q2's answer (or a later question's context states what an earlier
   question asks the student to work out).
2. **Overlap**: two questions test the same idea in nearly the same way (Q3 and Q4).
3. **Poor flow**: the same context used twice, hard questions bunched together, or a paper that feels unbalanced even
   though its marks and sections are right.

## What it does

A teacher builds a paper as now (Full paper or End-of-unit test) but ticks **Build with AI**. The conventional code makes
a *shortlist*; the AI reads the shortlist, chooses and orders the final questions, and explains any concern. Code then
checks the AI's answer. The teacher sees the paper plus an **AI notes** panel (why each question is there, any pairs
the AI thinks are close, anything it could not fix) and can still reorder, swap or edit as usual.

A second button, **Check my paper with AI**, runs only the checking half on a paper the teacher built by hand. It costs
less and is a good first version to ship.

## Design principle: the AI chooses among options, code guarantees the rules

The AI never invents a paper. Code decides what is *allowed*; the AI decides what is *best* inside that.

| Code (certain) | AI (judgement) |
|---|---|
| Which questions are eligible (filters, tier, pool: released / reserved) | Which of the shortlist to use |
| Marks total exactly right; question count; one-mark MCQs | Order, and why |
| Every section gets its share (quotas, as in `PLAN-unit-test.md`) | Give-aways and overlaps between questions |
| IDs are real and from the shortlist; no duplicates | Whether the paper reads as balanced |
| Free leak check (below) | Explaining concerns in plain English |

If the AI's answer fails the checks twice, fall back to the conventional paper and say so. A teacher always gets a paper.

## What the AI can read today (the data gap)

| Bank | What exists | Gap to close first |
|---|---|---|
| Paper 2, past papers (imported) | `tag.text`: transcription of stem and options (about 360 characters median), answer letter | Diagrams, graphs and tables only in the image. A question that says "the graph shows" tells the AI nothing. |
| Paper 2, AI-written | Stem and options in `tag.text`, `explanation`, answer | `draw_entry` in `review_apply.py` leaves the question's `table` out of `tag.text`, so table values are missing. Easy fix. |
| Paper 4 / 6, past papers (imported) | After workflow **2c** (running now): full wording, tables, figure descriptions, mark scheme text, concepts | None once 2c finishes. Check the `unusable` count. |
| Paper 4 / 6, AI-written | `tag.text` capped at 900 characters (a summary plus context). Mark points only in the encrypted draft and in the mark scheme image | Store the full parts, tables and mark points in the released entry (as 2c does for imported ones). |

**Phase 0 closes these gaps** (see Phases). Without it the AI is guessing for exactly the questions where give-aways are
most likely: the ones with data and diagrams.

## How a build works

1. **Shortlist (browser, code).** Reuse the existing chooser but ask for about 2.5 times as many questions as needed,
   still sharing them across sections in proportion (so the AI cannot drift away from syllabus coverage). Add the
   teacher's filters. A small free pre-screen can drop obvious near-duplicates (same learning objectives and almost the
   same text).
2. **Request.** The browser seals `{bank, shortlist ids, target (questions or marks), section quotas, tier, teacher's
   optional note}` with the staff password (`Vault.seal`) and starts a new workflow, **8. Build a paper with AI (staff)**.
   Sealed because the shortlist may include reserved (staff-only) questions.
3. **Select (runner, one AI call).** The workflow loads each shortlisted question's text, answer or mark scheme, tags and
   difficulty, and sends them in a fixed prompt (see Prompt). The AI replies with a structured answer: ordered question
   IDs, a one-line reason per question, and a list of concerns (pair, kind, explanation).
4. **Verify (runner, code then a second, lighter AI call).**
   - Code checks: IDs valid and unique; marks or count exact; every section meets its quota; tier respected.
   - **Free leak check:** for each question, take its mark scheme answers (numbers, names, key terms) and look for them
     in the text of *later* questions' stems and data. Flag any hit. This catches the commonest give-away with no AI.
   - A second AI call reads only the final paper and lists remaining give-aways or overlaps. If it finds a real one,
     swap the offending question for the best unused shortlist question of the same section and difficulty, then verify
     again. At most two rounds.
5. **Result.** Written as an encrypted file (`site/data/staff/builds/<ticket>.json`, like a decision receipt). The page
   polls the published site, shows the paper in the normal list and fills the AI notes panel.
6. **Fallback.** If the AI is unavailable, over its cap, or fails the checks twice, the conventional paper is used with a
   clear message.

Expected wait: the Generate workflow's pattern plus a publish, so a few minutes. I have not measured this; time one real
build before promising anything to teachers. A truly instant answer needs a small server (for example a Cloudflare
Worker) holding the API key, which the static site deliberately does not have. Not recommended for version 1.

## Prompt (outline)

Fixed instructions first (cacheable), then the question texts.

- Define **give-away**: any information in question A (wording, data, labels, a figure description, a mark scheme
  answer if it appeared on the paper) that lets a student answer question B without the knowledge B tests. Order matters:
  only an earlier question revealing a later one is a problem for the student; the reverse is harmless unless the
  papers are shuffled.
- Define **overlap**: same learning objective *and* same skill *and* similar demand. Two questions on one objective that
  test different skills are fine and often wanted.
- Ordering rules: easier first within a section (as the conventional builder does), vary question types, avoid reusing
  one context, keep Paper 6 skills spread.
- State what is *not* a problem: a shared context that is clearly intended as a series.
- Output schema: `order: [id]`, `reasons: {id: text}`, `concerns: [{ids, kind: giveaway|overlap|flow, explanation}]`,
  `unfixed: [text]`.
- Give each question as: id, section, marks, difficulty, type, full text, answer or mark points. Never images in
  version 1 (see Decisions).

## Cost (estimate; measure on the first builds)

Claude Sonnet 5.5 at the repository's ordinary (non-batch) prices: $2 per million tokens in, $10 out (`generator:
claude:` in `config.yaml`); the instructions can be cached.

| Build | Shortlist | Tokens in (select + verify) | Tokens out | Cost |
|---|---|---|---|---|
| Paper 2, 40 questions | about 100 questions, about 150 tokens each | about 25k | about 3k | about $0.08 |
| Paper 4, 80 marks | about 25 questions, about 1,200 tokens each | about 45k | about 4k | about $0.13 |
| Paper 6, 40 marks | about 12 questions, about 1,500 tokens each | about 30k | about 3k | about $0.09 |
| Check my paper (no shortlist) | the paper itself | about 10 to 20k | about 1k | about $0.03 to 0.05 |

So roughly **5 to 20 US cents per build**, one to two orders of magnitude less than the one-off 2c job. Add a daily cap
(`ai_build: max_per_day`) and a per-run call limit, as the generator has. A Gemini free-tier option is possible but
should be tried on the same test set (below) before being offered.

## Decisions to confirm (recommendation first)

1. **Engine.** Claude Sonnet 5.5 (consistent reading of long mixed text, cheap enough). Gemini free tier as an option
   only if it passes the evaluation.
2. **Scope of version 1.** Paper 4 and Paper 6 first (richest text after 2c, and where give-aways cost the most), then
   Paper 2 once its diagram gap is closed. "Check my paper" for all banks from the start.
3. **Reserved (staff-only) questions.** Their text would be sent to the AI. They are never used as writing examples
   today. Recommend allowing it (the point of reserving is hiding them from *students*) but showing this clearly in
   the dialog and the README. Needs your confirmation.
4. **Paper 2 diagram questions.** Recommend a one-off 2c-style pass over only the Paper 2 questions whose text refers to
   a figure, graph or table (a cheap code filter finds them), about $5 to 10, rather than sending images at build time.
5. **Teacher's note.** Allow a free-text instruction ("avoid circuits, I taught them last week"). Recommend yes; it
   passes through a short list of forbidden overrides (cannot change marks total or sections).
6. **Mixed tests.** Leave for phase 4: Section A, B and C each get their own shortlist and selection, then one final
   cross-section check, since a Paper 4 question can give away a Paper 2 answer.

## Phases

0. **Data readiness.** Finish 2c and review its `unusable` and warning counts. Add `table` to AI Paper 2 `tag.text`.
   Store full structured text on release for AI Paper 4/6 questions. Add a figure-reference filter and (decision 4) a
   small Paper 2 diagram pass. Add a `full_text(question)` helper in Python that returns one clean text block for any
   question in any bank, whichever file holds it, so the rest of the code never cares where text came from.
1. **Checker first (offline, testable).** `scripts/aibuild/` with `check.py` (code checks and the free leak check) and
   `select.py` (prompt, call, parse). Fake-engine tests like `tests/test_generate.py`. A command line:
   `python scripts/aibuild/run.py --bank physics-p4 --paper-ids ...` printing concerns. No site changes yet. This is the
   moment to see whether the AI really finds what teachers would.
2. **Evaluation (before building the site part).** Make a small answer key: 20 papers built by the current builder, with
   a teacher marking every real give-away and overlap they can find. Measure: how many the AI finds, how many false
   alarms, and the same for the free leak check alone. Decide the engine and the prompt from this, not from guesses.
3. **Site and workflow.** Workflow `build-paper.yml`, the shortlist and request in `site/app.js`, result polling in
   `site/staff.js` (reuse the ticket and receipt code), the AI notes panel, **Check my paper**, the README section.
   Cap, fallback, and a visible "AI-built, please read it" label.
4. **Later.** Swap-one-question button (ask for a replacement for a chosen question), mixed tests, "avoid questions
   students have already used", learning from teachers' accept and reject choices.

## Risks

- **False reassurance.** "No problems found" is not proof. Wording in the UI: "AI found no give-aways", never "none
  exist". The evaluation gives the real miss rate to put in the README.
- **Invented or wrong IDs, or marks that do not add up.** Handled by the code checks and the fallback.
- **Figures.** A give-away carried only by a diagram is invisible until Phase 0 is done for that bank.
- **Over-correcting.** Series questions that legitimately share a context should not be split; the prompt says so and
  the evaluation should include such papers.
- **Cost run-away.** Per-day cap and a call cap per run; show the estimated cost in the logs.
- **Latency.** Minutes, not seconds, with a static site. Say so in the button's help text.
- **Public data.** The 2c text versions of past papers are published on the site with the page images (as the images
  already are). Reserved question text only ever travels sealed and stays in encrypted files.

## Success measures

- On the answer key: finds at least 80% of the real give-aways and overlaps a teacher found, with no more than one false
  alarm per paper (targets to be agreed once the first measurements are in).
- Every AI-built paper meets marks, count and section quotas exactly (this is a code guarantee, so 100%).
- Typical build under 5 minutes and under 25 US cents.
- Teachers keep the AI's paper without swaps more often than the conventional paper (track accept and swap counts).
