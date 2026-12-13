# Plan: the "Build a test" wizard, with the AI waits hidden

Status: proposed, nothing built yet. Written for discussion; the questions at the end need an answer before building.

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

1. **Ask the long-lead questions first.** "Will several classes sit this, and how should the versions differ?" is asked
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
| 1 | **What are you setting?** Subject and paper: Paper 2, 4, 6 (first version: one paper at a time) | Shows the official size and time straight away. |
| 2 | **Will more than one class sit it?** No / yes (2, 3 or 4 versions). If yes, how should they differ: shuffle (free), new numbers (AI), new context (AI) | **The early question.** Sets `wantVariants`. Shows, instantly, what share of this paper's questions *can* be rewritten and how many already have stored rewrites. |
| 3 | **What has been taught?** Topic tree, or the whole syllabus | Reuses the unit-test picker. |
| 4 | **How big and how hard?** Number of questions or marks (the time updates live), difficulty, whether unseen (reserved) questions may be used | |
| 5 | **Anything you must include or avoid?** (optional, can be skipped) | Pinned and excluded questions change the AI's input, so they must come before the start. |
| 6 | **How much help from the AI?** "Let the AI choose and check the final questions" (on by default, about 3 minutes in the background, about 5 cents). Shows the cost estimate. | **The start button.** Pressing Next here builds the quick draft instantly and starts the jobs. |

### What starts at the end of screen 6 (all in the background)

| Lane | What runs |
|---|---|
| **Code (instant)** | The quick draft is built. The variant bank is read to see which of its questions already have stored variants. |
| **Job 1: AI build** | Chooses and orders the final questions (about 3 minutes). |
| **Job 2: variants, speculative** | If the teacher wants new numbers or context: starts writing variants for the quick draft's questions that have none stored. It does not wait for Job 1. Anything the AI later swaps in is a small top-up (Job 3). |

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

## Beyond sequencing: ways to remove the wait, not just hide it

These are separate pieces of work, in rough order of value:

1. **Fill the variant bank ahead of time.** A one-off or scheduled job writes variants for every eligible question. Then
   most tests need no job at all. It costs money up front (see the question below) but turns minutes into zero. This is
   the same idea as the existing "6. Fill a bank" workflow.
2. **Skip the publish wait.** About half of each wait is the site republishing. If the job's result could be fetched
   straight from GitHub (for example as a workflow *artifact*, which the existing token may be allowed to read) it would
   not need the republish. I have not checked that this works from a browser, so it needs a small experiment first.
3. **Return variants in smaller batches** (for example one job per topic) so the first rewrites arrive sooner and the
   teacher can start reviewing them.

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
- **Mixed tests** (Section A multiple choice plus structured sections) are the hardest case for the shortlist and the
  variant bank. The first version handles one paper at a time.

## Suggested order of work

1. **Engine: background tasks, gates, staleness, status strip**, with fake jobs and tests.
2. **Wizard shell with Phase A and the quick draft (no AI)**: the wizard works end to end with no AI at all, so it is
   useful immediately.
3. **Add AI build** (screens 6, 11) using the engine's tasks.
4. **Add variants** (screens 2, 9, 12, 13) with the speculative start.
5. **Export and polish** (screens 7, 8, 14), then measure real waits and tune.
6. Separately, as value allows: **pre-filling the variant bank** and the **publish-wait experiment**.

## Questions that need an answer before building

1. **Speculative variants.** Is it acceptable to start writing variants for the quick draft *before* the AI has chosen
   the final one? It is faster, and costs a little extra when the AI swaps questions (those variants are kept for future
   tests). The alternative is to wait for the AI first: cheaper, but a full extra 3 minutes.
2. **A spending limit.** `config.yaml` currently sets none for variants. Do you want a daily cap before staff can start
   background jobs automatically?
3. **AI build on or off by default?** Recommended on, with the cost shown.
4. **Pre-filling the variant bank.** Worth a one-off job for the whole of Paper 2 (and what budget)?
5. **First version scope.** One paper at a time (2, 4 or 6), leaving mixed tests for later: agreed?
6. **After the wizard.** Should the finished paper stay in the existing "Your paper" panel so staff can still tweak it by
   hand? (Recommended.)
