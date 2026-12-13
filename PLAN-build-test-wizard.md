# Plan: the "Build a test" wizard, with the AI waits hidden

Status: proposed, nothing built yet. Decisions below are agreed; the few questions at the end still need an answer.

## Decisions so far

1. **Speculative variants: yes.** Variants start on the quick draft before the AI has chosen the final paper.
2. **No spending cap** on background AI jobs. (The wizard still shows the estimated cost before anything starts, and a
   "spent so far" line.)
3. **AI build is on by default**, with the cost shown.
4. **Pre-filling the variant bank:** costed below; the go/no-go is still open.
5. **Mixed tests are in the first version.** Question 5 earlier asked whether to start with one paper at a time. The
   three-spinner size screen (below) builds a mixed test whenever more than one spinner is above zero, so that
   simplification no longer applies.
6. **The finished paper stays in the existing "Your paper" panel**, so staff can still tweak it by hand.
7. **Size screen:** three number spinners (Paper 2, Paper 4, Paper 6) and an "End with a relevant method question"
   tick box, replacing the old choice of paper type and size. Details below.
8. **Pre-fill nothing.** No up-front spending on the variant bank (option D). The wizard's speculative start fills the
   bank with what teachers actually use.
9. **Method question marks go on top of** the Paper 6 spinner. With the box unticked, method questions can still appear
   as ordinary Paper 6 questions, as today.
10. **Stricter method-question rule** (one part, 6 to 8 marks, with page images and a mark scheme), used by both the
    wizard and Make alternatives. *Done (step 0): see below.*

## Two terms used throughout

- **Quick draft**: the paper the site's existing builder makes with ordinary code and no AI ("Build full paper" or
  "Build unit test" today). It balances the questions across the syllabus sections and learning objectives, appears
  instantly, costs nothing, and never reads the question wording, so it can include two questions where one gives away
  the other. (In the code and the README this is the "conventional builder".)
- **AI-improved paper**: what the AI build produces. It takes the quick draft plus a bigger shortlist of questions,
  chooses and orders the final questions, and checks for give-aways and overlaps. It replaces the quick draft, which
  stays available as the fallback ("Undo").

The quick draft matters to the plan for three reasons: it exists straight away, so there is always something to look at
while the AI works; it is the paper that speculative work (variants) starts on; and it is the safety net if an AI job
fails or is slow.

## The idea in one paragraph

Today a teacher has to know about the tabs (Full paper / Unit test / By hand / AI build), the filters, the paper panel,
"Check my paper with AI" and "Make alternatives", and in what order to use them. The wizard asks one question per screen
and does the rest. The AI features are slow (minutes, not seconds), so the wizard is ordered so that **slow work starts
as early as possible and the teacher spends the waiting time on screens that are useful anyway**. The aim: the teacher
rarely sees a "please wait" screen.

## What this technique is called

There is no single official name, but the standard terms are:

- **Latency hiding** (or **latency masking**): doing useful work while a slow operation is in progress, so the delay is
  not felt. This is the umbrella term, and the one I'd use.
- **Prefetching / speculative execution**: starting work *before you are sure it will be needed* ("the teacher will
  probably want variants, so start writing them now"). If the guess is wrong the work is thrown away, so you only do
  it when the guess is usually right or cheap to lose.
- **Pipelining / overlapping**: running stage 2 while stage 1 is still going (here: the teacher fills in the cover
  page while the AI chooses the questions).
- **Critical path ordering**: working out which chain of dependent steps takes longest, and asking the question that
  *starts* that chain first. This is the principle behind your "ask about variants early" instinct, and it is the best
  description of what we are doing.
- **Perceived performance**: the part of the design that is about how long it *feels*, not how long it is (honest
  progress bars, something to look at).

So: *latency hiding, achieved by critical-path ordering, speculative starts and overlapping*.

## What the code tells us (facts the plan rests on)

### The AI features and what each needs before it can start

| AI feature (today) | Needs to know first | Typical time | Cost | Notes |
|---|---|---|---|---|
| **AI build**: chooses and orders the final questions from a shortlist, reviews for give-aways (workflow 8) | Paper kind, topics, size, difficulty, whether reserved questions are allowed, any pinned questions | Job about 1.5 minutes, plus about 1.5 minutes for the site to republish, plus polling delay: **about 3 minutes** | 4 to 10 US cents | One at a time on the page (`aiBusy`). Cap: 30 a day. The quick draft exists instantly and is kept if the AI fails. |
| **Check my paper with AI**: give-aways, overlaps, order (workflow 8) | The **final** list of questions | About 3 minutes | A few cents | Already done inside AI build; only needed again after the teacher changes the paper by hand. |
| **Variants: new numbers / new context** (workflow 9) | The **final** list of questions, and for each its text fingerprint | Job 40 seconds to 3 minutes, plus publish: **about 2.5 to 5 minutes** (longer for Paper 4/6) | About US$0.006 per Paper 2 variant, US$0.07 per structured variant; 3 variants written per question and kind when any are missing | **Stored forever in the variant bank**, so a question rewritten once is free next time. Only questions with a checked text version can be rewritten, which the site can tell instantly. |
| **Review the rewritten questions** (human, not AI) | Variants to look at | Minutes of the teacher's time | Free | Required before printing. Stored variants can be reviewed **immediately**. |
| **Known-clash check** (code, not AI) | The final list | Instant | Free | Uses the saved clash list. |
| **Generate new questions** (workflow 4) | Bank, topic, count | Minutes | Cents | A separate task. The Build wizard only *suggests* it when a topic is thin ("only 3 unseen questions left on Forces") and hands over to that wizard. |
| *AI data regeneration* (new table or graph data) | n/a | n/a | n/a | Planned in `PLAN-alternative-tests.md`, **not built yet**. The wizard leaves a slot for it. |

### Measured timings (from this repository's Actions history, successful runs only)

| Job | Runs | Fastest | Median | Slowest |
|---|---|---|---|---|
| 8. Build or check a paper with AI | 4 | 66 s | 86 s | 92 s |
| 9. Make alternatives | 5 | 41 s | 101 s | 166 s |
| 3. Publish site (every result has to wait for this) | 40 | 10 s | 83 s | 262 s |

The samples for 8 and 9 are small, so treat them as indicative. The finding that matters: **the site's publish step is
about as long as the AI job itself**, because results are written into the repository and read back from the published
site. Waits are therefore about 3 minutes per job, not 1.5.

### Two facts that make the plan possible

1. **Workflows 8 and 9 have no shared queue** (deliberately: "no concurrency group"). An AI build and a variants job can
   run **at the same time**. The page already starts one variants job per bank in parallel.
2. **The variant bank is a cache.** For many questions the variants are already stored, so "writing variants" is often
   instant and free. The best way to hide a wait is not to have one.

### One fact that makes it hard

Variants belong to *specific questions*, but the **final** questions are not known until the AI build has finished. So
the obvious order (build, then variants) puts two 3-minute jobs in a row. The plan below breaks that chain.

## Principles for ordering the screens

1. **Ask the long-lead questions first.** "Do you want multiple versions of this test?" (and how should they differ) is asked
   on screen 2, before the teacher has picked a topic.
2. **A job may start only when all its inputs are fixed.** Every question that changes the AI's input comes *before* the
   start. Questions that do not change it (title, cover page, dates) come *after*, while it runs.
3. **Start in the background and keep going.** Starting a job never blocks the screen.
4. **Fill the wait with screens that are useful anyway**, never with decoration.
5. **Block as late as possible, and honestly.** Only a screen that truly needs a result waits for it, with a progress
   bar based on the real timings above, what is happening, and a way out ("use the quick draft instead").
6. **Never trap or lose work.** Every job can fail or take 25 minutes. The quick draft and shuffle-only
   versions are always the fallback, and job tickets survive a closed tab (the site already does this).
7. **Say what it costs before spending it**, and keep a "spent so far" line.

## The proposed flow

Three phases. "Jobs" are the background AI work.

### Phase A: Decide (fast, no waiting)

| # | Screen | Notes |
|---|---|---|
| 1 | **Which subject?** | Skipped if a subject is already chosen. |
| 2 | **Do you want multiple versions of this test?** No / yes (2, 3 or 4 versions). Wording is deliberately about versions, not classes: it also covers one class with a spare paper for absent students. If yes, how should they differ: shuffle (free, usually enough for a spare), new numbers (AI), new context (AI) | **The early question.** Sets `wantVariants`. Shows, instantly, what share of the bank *can* be rewritten and how much is already stored. |
| 3 | **What has been taught?** Topic tree, or the whole syllabus | Reuses the unit-test picker. Asked before the sizes so the spinners can show how much is available. |
| 4 | **What should be in the test?** Three spinners and the method-question tick box (see "The size screen") | Replaces the old paper-type and size choices. The time and total update live. |
| 5 | **Difficulty, and may unseen (reserved) questions be used?** Anything you must include or avoid (optional) | Pinned and excluded questions change the AI's input, so they come before the start. |
| 6 | **How much help from the AI?** "Let the AI choose and check the final questions" (on by default, about 3 minutes in the background, about 5 cents per paper). Shows the cost estimate. | **The start button.** Pressing Next here builds the quick draft instantly and starts the jobs. |

### What starts at the end of screen 6 (all in the background)

| Lane | What runs |
|---|---|
| **Code (instant)** | The quick draft is built. The variant bank is read to see which of its questions already have stored variants. |
| **Job 1: AI build** | Chooses and orders the final questions (about 3 minutes). For a mixed test the existing code makes one AI call per paper, inside the same job. The method question is passed in as fixed. |
| **Job 2: variants, speculative** | If the teacher wants new numbers or context: starts writing variants for the quick draft's questions that have none stored. It does not wait for Job 1. For a mixed test the page already starts one job per paper bank, all at once. Anything the AI later swaps in is a small top-up (Job 3). The method question is not rewritten; it is swapped (see above). |

### Phase B: Useful work while the jobs run (2 to 4 screens)

Each of these depends only on earlier answers, never on which questions end up in the paper. A **background strip** stays
at the top of every screen: *"AI is choosing questions… about 2 minutes left · Variants: 14 of 36 ready"*.

| # | Screen | Why it is a good filler |
|---|---|---|
| 7 | **Title and cover page**: title, class or year group, date, instructions, answer key and mark scheme options | Needed anyway. The exam time is already known from screen 4. |
| 8 | **Unseen questions**, only if allowed on screen 4: when the test is, and when the questions are released to students | Needed anyway at export. Today it is a pop-up at the last moment. |
| 9 | **Look over the stored rewrites** (only if variants were wanted and some are stored): approve or retire them, riskiest first | **The best filler**: it is required work, and it is available instantly from the cache. |
| 10 | **Preview the quick draft**: section balance, marks and time. "The AI is improving this in the background." | Gives the teacher something real to look at. |

On a typical run this phase takes 2 to 4 minutes of the teacher's own time, about as long as Job 1.

### Phase C: Join up (waits only if a result is not ready)

| # | Screen | Notes |
|---|---|---|
| 11 | **The AI-improved paper**: what changed from the quick draft and why, one line per swap, plus any give-aways or overlaps it found. Accept, or go back to the quick draft (existing "Undo"). | If Job 1 is not finished, this screen is the **gate**: a progress bar with an honest estimate and "Use the quick draft instead". |
| 12 | **Top up the variants**: for the final questions, anything missing (usually only the swaps) goes to Job 3. While it runs, show **the shuffle plan** (where every question lands in each version): instant, free. | Often skipped entirely because everything is in the bank. |
| 13 | **Review the new rewrites**: approve or retire each, as they arrive | Progressive: stored ones are already done in screen 9. |
| 14 | **Check and export**: an optional extra give-away check only if the teacher changed the AI's paper by hand; then PDF, Word, Kahoot, or "all versions" in one file | The paper is also left in the **Your paper** panel so it can be edited by hand afterwards. |

### The timeline (typical run, new numbers wanted, some variants cached)

```
Teacher  | 1  2  3  4  5  6 | 7   8   9    10 |  11 12  13   14
Code     |                  | quick draft ready, bank checked
Job 1    |                  | [===== AI build ~3 min =====]
Job 2    |                  | [======= variants (missing only) ~3-4 min ======]
Job 3    |                  |                              [top-up ~3 min, only if needed]
Waiting  |                  |                                    short or none
```

Today's order (build, then variants, then review) is about **3 + 3 to 5 minutes of looking at a progress bar**. With this
order the target is **about 0 to 2 minutes**, and none at all when the variants are already in the bank. These are
estimates from the timings above; they should be measured once a first version exists.

## The size screen: three spinners

```
 What should be in the test?

 Paper 2  multiple choice      [  0 ]  questions (1 mark each)
 Paper 4  theory               [ 40 ]  marks
 Paper 6  practical            [  0 ]  marks
          [ ] End with a relevant method question   (+7 marks)

 Total 40 marks · about 40 minutes · one paper
 Available on your topics: 112 Paper 2 questions, 88 Paper 4 marks, 40 Paper 6 marks
```

- **Defaults: Paper 2 = 0, Paper 4 = 40 marks, Paper 6 = 0**, the tick box off.
- Paper 2 questions are 1 mark each, so questions and marks are the same number. The label says so.
- **One spinner above zero** gives a single-paper test. **Two or more** give the existing mixed test: Section A
  multiple choice, then B theory, then C practical, numbered straight through, with one cover and one answer key.
- The time uses the existing paper-time rules (`timing.js`: 40 questions in 45 minutes, Paper 4 at 1 minute a mark,
  Paper 6 at 1.5 minutes a mark), added up across sections before rounding, so it matches the cover page.
- The screen needs at least one spinner above zero, or the tick box ticked.
- The existing builder aims for the exact number but sometimes cannot reach it (structured questions come in lumps of
  marks), so the screen says what it will probably get ("closest possible: 39 marks") and the quick draft reports the
  result. When the topics have too little supply the screen says so before the teacher moves on.
- This uses the existing mixed-test builder, which already takes a size for each paper. The "Quick fill" balanced-mix
  button stays on the question bank page; the wizard does not need it.

## The method question

**What it is.** A Paper 6 question that asks the student to plan an experiment and write a method: one big question
with no parts, usually 6 or 7 marks.

**How to find them.** I searched the Paper 6 banks. The reliable test is not the words "Plan an experiment" (that
catches most Physics ones but misses the Chemistry "Describe how to make a pure, dry sample..." ones) but the
structure: **one part only, 6 to 8 marks, with its page images and mark scheme present.** That test uses each
question's saved text version.

| Bank | Method questions found | Spread | Of which AI can rewrite |
|---|---|---|---|
| Physics Paper 6 | **55** (all 7 marks) | 9 of 13 sections, 1 to 16 each | 6 |
| Chemistry Paper 6 | **35** (all 6 marks) | 12 of 17 sections, 1 to 11 each | 7 |
| Biology Paper 6 | **7** (all 6 marks) | 5 of 22 sections, 1 to 3 each | 0 |

(Two more Physics single-part questions are left out because their page images or mark scheme are missing.)

**The site already has a version of this idea**, in Make alternatives ("Swap in a different method question"), which
uses the skills tags: *tagged planning, and not tagged readings, graphs or calculations*. Compared with the
single-part test it misses about 8 real Physics method questions and 7 Chemistry ones (tagged with an extra skill, like drawings or
calculations) and, in Biology, wrongly counts 7 multi-part questions of up to 22 marks. I suggest switching both places to the stricter
single-part test so the wizard and Make alternatives agree. This needs a small script that writes a list of method-question ids for each bank
(the browser does not load the text versions, so it cannot see the parts count itself).

**How the wizard uses it**

- **Meaning of the tick box (my assumption):** the method question is **added on top of** the Paper 6 spinner. So
  Paper 6 = 0 with the box ticked gives a Paper 6 section that is just the method question (6 or 7 marks), and
  Paper 6 = 20 with the box ticked gives 20 marks of ordinary questions plus the method question at the end. The screen
  shows the extra marks beside the box.
- **Which one:** the quick draft picks one by code, in this order of preference: same section as a ticked topic, then
  same chapter, then any in the subject. Past-paper questions only unless unseen questions are allowed. It is never one
  already in the test. When it has to fall back to a different topic the screen says so ("no method question on
  Forces; this is the closest").
- **Where it goes:** last question of Paper 6, which is also the last question of the test. It is **fixed in place** so
  neither the AI nor the shuffle can move it.
- **AI's part:** the AI build is given a few candidate method questions and picks the most relevant one to the final
  paper. It cannot move it from the end.
- **When ticked**, method questions are removed from the ordinary Paper 6 pool so there is exactly one. **When not
  ticked**, nothing changes: they stay in the pool as they are today.
- **Versions:** each alternative version can use a different method question from the pool (the Make alternatives
  stand-in swap, no AI), since AI rewriting works for only a few of them and the skill being tested is the same.
- **Thin banks:** Biology has only 7, so a "relevant" one is often impossible. Chemistry and Physics are better. When
  nothing matches the topics, a later improvement could offer to have the AI write one (the question writer would need
  a single-part "plan an investigation" mode, which does not exist yet).

## Beyond sequencing: ways to remove the wait, not just hide it

These are separate pieces of work, in rough order of value:

1. **Fill the variant bank ahead of time.** A one-off or scheduled job writes variants for every eligible question. Then
   most tests need no job at all. It costs money up front (estimate in the next section) but turns minutes into zero.
   This is the same idea as the existing "6. Fill a bank" workflow.
2. **Skip the publish wait.** About half of each wait is the site republishing. If the job's result could be fetched
   straight from GitHub (for example as a workflow *artifact*, which the existing token may be allowed to read) it would
   not need the republish. I have not checked that this works from a browser, so it needs a small experiment first.
3. **Return variants in smaller batches** (for example one job per topic) so the first rewrites arrive sooner and the
   teacher can start reviewing them.

## Pre-filling the variant bank: cost estimate

**Method.** Questions that can be rewritten: Paper 2 questions with a checked text version, and structured questions
listed in each bank's `alt_index.json`. The cost per question comes from this repository's own pilot reports (real
Claude spending, including the blind solver, repairs and questions judged unsuitable, which are remembered so they are
never paid for twice). The pilots covered **new numbers only**.

| Bank | Questions that can be rewritten | Measured cost per question | Estimate |
|---|---|---|---|
| Physics Paper 2 | 520 | about $0.016 (not measured separately; between the other two) | $8 |
| Biology Paper 2 | 1,384 | $0.019 (12 questions) | $26 |
| Chemistry Paper 2 | 1,201 | $0.013 (42 questions) | $16 |
| **Paper 2 total** | **3,105** | | **about $50** |
| Physics Paper 4 | 639 | about $0.09 (80 to 90 question trials) | $58 |
| Biology Paper 4 | 488 | $0.128 (22 questions) | $62 |
| Chemistry Paper 4 | 421 | $0.113 (22 questions) | $48 |
| **Paper 4 total** | **1,548** | | **about $170** |
| Physics Paper 6 | 205 | about $0.22 (25 to 32 question trials) | $45 |
| Biology Paper 6 | 42 | $0.218 (35 questions) | $9 |
| Chemistry Paper 6 | 88 | about $0.22 (not measured; same as the others) | $19 |
| **Paper 6 total** | **335** | | **about $75** |
| **Everything** | **4,988** | | **about $295** (plausibly $200 to $400) |

**Read these as upper bounds.** They assume nothing is stored yet, but earlier pilot runs have already stored many
variants (the repository has a series of "Store ... variants" commits), so the real remaining cost is lower. The bank
is encrypted, so I cannot count what is stored from here; the repository has a script for free bank counts
(`scripts/alternatives_bank_counts.py`) that would turn this into an exact figure. The pilots are small samples (12 to 90
questions), which is why the range is wide.

**Not included.** The "new context" kind was not measured at scale. In the small pilots most science questions were
judged unsuitable for it and the cost per question was tiny (about $0.002), so it probably adds little, but that is a
guess.

**Time.** The pilots took about 0.15 to 0.25 minutes a question for Paper 2 and 0.15 to 0.5 for structured questions, so
the whole set is roughly 15 to 25 hours of running time if banks run one after another, and much less if they run at
the same time. A job would need the same "restart itself every few hours" approach as "6. Fill a bank".

**Options**

| Option | Cost | What it buys |
|---|---|---|
| A. Paper 2 only | about $50 | The most-used and cheapest paper. Under 2 cents a question. |
| B. Paper 2 and Paper 6 | about $125 | Adds the practical papers. |
| C. Everything | about $295 | No test ever waits for variants. |
| D. Nothing up front | $0 | The wizard's speculative start fills the bank with what teachers actually use, paying only for that. |

**My recommendation:** A first, then watch how often a test still needs a variants job. Paper 4 and 6 are the expensive
ones and are the least likely to be rewritten (a lot of them depend on figures), so they are better left to option D
until the data shows a need.

## What the wizard engine needs added

The engine built so far handles screens, answers and saved progress. For this wizard it needs:

- **A background task manager**: start a task with a key and the answers it depends on, report progress, survive a
  closed tab (the site already stores tickets for AI build; this generalises that), and cancel.
- **Gates**: a screen can say it *needs* a task. The Next button waits only if the task is not done, showing its
  progress and the way out.
- **Staleness**: each task remembers a fingerprint of the answers it used. If the teacher goes **Back** and changes one
  (say, the topics), the engine marks the task stale and warns: "this will restart the AI's work (about 5 cents)".
  Without this a stale result could silently overwrite the paper.
- **A status strip** showing all running tasks on every screen, and **"spent so far"**.
- **Fake jobs for testing**: so the whole flow, including slow, failed and stale jobs, can be tested in seconds without
  spending a cent (the same stand-in approach the Review wizard tests use).

## What it connects to in the existing code

The wizard should *drive* the existing functions, not copy them: the quick-draft builder (`buildPaper`, `buildSingle`), AI
build (`aiSubmit`, `aiWait`, `aiFinish`), the variant bank (`AltAI.estimate`, `AltAI.runBanks`, `Review`), shuffling and
the alternatives plan (`alternatives.js`), and export (`PaperPDF`, `PaperWord`, Kahoot). Most of these are inside
`app.js`, whose paper state is shared, so a small number of them need to be exposed to the wizard through the same
"host" object the Review wizard uses.

## Risks

- **Wasted spending.** A speculative job can turn out unneeded (the teacher goes Back, or the AI swaps many questions).
  Mitigations: the variant bank keeps everything for future tests, so most spend is not lost; the staleness rule stops
  repeats; the cost is shown before the start.
- **Daily caps.** AI build is capped at 30 a day across all staff. Restarts use up that allowance, so a restart should
  always be an informed choice.
- **GitHub limits.** All staff share one token (5,000 requests an hour). More background tasks mean more polling. The
  existing "only one open tab asks GitHub" rule should extend to the new tasks.
- **Complexity.** Three jobs, caching and staleness are easy to get subtly wrong. That is why the fake-job test harness
  comes first.
- **Mixed tests** (Section A multiple choice plus structured sections) are the hardest case for the shortlist, the
  method question and the variant bank, and they are now in the first version. The existing code already builds,
  AI-builds and shuffles mixed tests and runs variants one bank at a time in parallel, so the wizard drives it rather
  than rebuilding it, but it needs the most testing.
- **The method question is last, but the AI and shuffle both reorder questions.** The method question must be passed to
  both as fixed, or it will end up in the middle of the test.
- **Thin supply.** Some topics will have too few questions, and Biology has only 7 method questions. The screens must
  say so plainly and offer a way on, not fail.

## Suggested order of work

0. **Data first:** a small script that writes the method-question list for each Paper 6 bank, and switching Make
   alternatives to it. (Tiny, free, and improves the existing feature on its own.)
1. **Engine: background tasks, gates, staleness, status strip**, with fake jobs and tests.
2. **Wizard shell with Phase A, the three-spinner size screen, the method question and the quick draft (no AI)**: the
   wizard works end to end with no AI at all, so it is useful immediately.
3. **Add AI build** (screens 6, 11) using the engine's tasks.
4. **Add variants** (screens 2, 9, 12, 13) with the speculative start.
5. **Export and polish** (screens 7, 8, 14), then measure real waits and tune.
6. Separately, as value allows: **pre-filling the variant bank** and the **publish-wait experiment**.

## Open questions

None at the moment. Questions 1 to 4 of the previous round are answered in "Decisions so far".

## Progress

- **Step 0, method-question data: done.** `scripts/method_questions.py` writes `site/data/<bank>/method.json`
  (Physics 55, Chemistry 35, Biology 7). Make alternatives now uses it instead of the skills-tag guess. Because the AI
  jobs leave method questions out, the list of questions the AI may rewrite (`alt_index.json`) changed a little for
  Paper 6: Physics 205 to 202, Chemistry 88 to 83, Biology 42 to 46 (the multi-part Biology "plan an investigation"
  questions, wrongly treated as method questions before, can now be rewritten). Variants already stored for the few
  questions that are now swapped instead are simply not offered. The pre-fill estimate above is unchanged to within
  about 1%.
- **Step 1, the engine's background-task layer: done.** `site/wiztasks.js` is the task manager (start, finish, fail,
  time out, go out of date when the answers it was built from change, resume after a reload, running cost) and
  `site/wizard.js` now shows it: a status strip with a bar per job and a "spent so far" line, a gate on any screen
  that `needs` a job (with an optional escape such as "Use the quick draft instead"), and jobs that carry on when the
  wizard is closed. Tested with fake jobs in Node (fake clock) and in a real browser.
- **Step 2, the wizard shell and quick draft (no AI): done.** `site/wz-build.js` is the "Build a test" card:
  subject, topics (this screen waits for the subject's questions to load, which starts when the subject is chosen, so it
  uses the new background-task layer), the three spinners with the method-question tick box (live total, time and
  supply), a few last choices (prefer unseen questions, title) and a summary. Pressing the last button fills in the
  ordinary builder's controls and builds the quick draft into "Your paper"; the method question is then added on the end
  (from the chosen topics if one is free, else from any topic). Not yet in: the "multiple versions?" question, AI build,
  variants (steps 3 and 4).
- **Step 3, the AI build: done.** The "last choices" screen now starts the work: it builds the quick draft at once and
  sends it to the AI job (workflow 8, the same request the AI tab sends; the method question is kept out of it and put
  back on the end afterwards). While it runs there are two useful screens (title and cover page; a look at the quick
  draft). The next screen needs the AI's result: it waits with a progress bar, opens by itself when the result is
  published, shows what was swapped, any concerns and the real cost, and offers "Use the quick draft instead". The AI
  is on by default, and is skipped for a method-question-only test. Also fixed: the "spent so far" line said "about"
  even when every task was free. Undo in the panel goes back to the quick draft.
- **Step 4, variants: done.** After the size screen the wizard asks "Do you want multiple versions of this test?"
  (no by default; if yes: how many extra versions, shuffle on by default, and for staff the AI options new numbers and
  new context, with a rough upper cost). Pressing Next on the last-choices screen now also starts the **speculative
  rewrites**: the variant bank is read, and one AI job per paper asks only for questions it does not hold, while the AI
  build is still choosing. When the teacher picks the AI paper or the quick draft on the join screen, that paper is put
  in the panel and a **top-up** asks for any question the speculative job did not cover. A "Rewritten questions" screen
  waits for both (with "Carry on with shuffling only"), then the summary. Review and download are not rebuilt: the
  wizard sets up the existing Make alternatives view (shuffle, numbers, context, how many) and offers a button that
  opens it, where the stored rewrites are read free and approved one by one. Not done: a wizard-side review screen
  (screens 9 and 13 in the flow above), the nightly pre-fill (decided against).
- **Step 5, export and polish: done (measuring the real waits needs a real run, see below).**
  - New screen "Will students sit this test?" (while the AI works): if the test uses staff-only questions, the sitting
    date and release date are asked here, and used by the wizard's own downloads, so the pop-up at download time is not
    shown a second time. "I will decide when I download" keeps the old pop-up.
  - The last screen offers Download as PDF, Download as Word, a Kahoot quiz (Paper 2) and Review and download the extra
    versions.
  - A method question that ends a structured section now **stays last in every shuffled version** (it can still be
    swapped for another method question), in the Make alternatives view, PDF and Word. This closes the risk listed above.
  - The wizard records how long the AI jobs really took in this browser (`localStorage["qbank.wizard.timings"]`, last 10
    of each: aibuild, variants, topup) and uses their median for the progress bars from the second run on. The join
    screen says how long the AI took.
  - **Still to do by a person:** one real run of each kind against GitHub (a single paper, a mixed test, and one with
    new numbers) to read the real waits; I cannot run those from here (no access to the staff password or the jobs).
    Then compare the figures in `qbank.wizard.timings` with the 3-minute estimate above and tune.