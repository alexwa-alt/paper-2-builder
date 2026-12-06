# Plan: many staff reviewing at the same time

Status: Phases 1–3 implemented; 6 dropped and 7 changed to a reminder (see Decisions). The live rehearsal results are at the end.

Decisions (answers to the plan's questions):
1. Sending stays manual, with a reminder when decisions are left unsent.
2. No new way of sharing out the work: teachers will review different units, so duplicate effort is not a worry.
3. Use: a surge in a meeting, then occasional reviewing through the week. Phase 1 matters most.
4. The live rehearsal on a throwaway branch is approved.

Goal: about 15 teachers can review drafts at the same time (for example in a department meeting) without
losing decisions, without the site falling behind, and without two people reviewing the same draft.

## How saving works now

1. A teacher presses **Send decisions**. The browser encrypts them and starts one run of workflow
   **5. Apply staff decisions** on GitHub.
2. That run fetches the newest copy of the repository, applies the decisions, commits and pushes. If another run
   pushed first, it starts again from the newest copy, up to 30 times, waiting a few random seconds between tries
   (`scripts/generator/sync.py`).
3. Every push to `main` starts **3. Publish site**, which takes about a minute.
4. The teacher's page watches the run, then reads the published site until it shows the result. If the result
   hasn't appeared after 20 minutes, the decisions go back into the teacher's list.

## What I measured

| Fact | Value | Why it matters |
| --- | --- | --- |
| One site publish | 55–70 seconds | How often the site can update |
| Publish queue setting | `cancel-in-progress: true` | A new push stops the publish that is running |
| Publish failures | 4 of the last 10 runs ("Deployment failed, try again later") | A temporary GitHub error that is never retried |
| GitHub API requests per watching page | about 2 a minute, only while a job runs | All staff share one token, limited to 5,000 an hour |
| One save after the split | about 2.5 KB meta + 3.5 KB per section changed + 34 KB per released image | The repository grows slowly now |
| Old single draft file in history | 106 MB (84 versions of 1.2 MB) | That growth has stopped |
| Images drawn | inside the retry loop | Every retry draws all the images again |

## Problems, most serious first

Example session: 15 teachers each send every 5 minutes, so about 3 saves a minute.

1. **The site could stop updating for the whole session.** Each push cancels the publish that is running. With a
   push every 20 seconds and a publish taking a minute, almost every publish is cancelled before it finishes.
   Teachers would then see "the site hasn't shown your decisions" after 20 minutes. Their decisions *were* saved,
   but they go back into the list, so teachers send them again and colleagues' work keeps reappearing.
2. **A failed publish is never retried.** If the last save of the day hits the temporary error, the site stays
   out of date until somebody pushes again.
3. **Retries get slower under load.** A run that has to retry also redraws every image, perhaps 10–20 seconds
   for a bulk release. The longer each try takes, the more likely the next collision, so a busy session could
   reach the 30-try limit and fail.
4. **Two teachers review the same drafts.** Nobody's decisions show for anyone else until they have sent, been
   saved and been published (2–3 minutes after the fixes, much longer now). **My share** helps only if everyone
   chooses it with the same numbers.
5. **Decisions that are never sent.** Decisions stay in that browser until **Send** is pressed. A teacher who
   switches computer or forgets to send loses them, and the longer they wait, the more of them clash with
   colleagues'.
6. **The hourly tagging job can lose an hour's work.** Workflows 1, 2 and 2b push once with no retry. If a
   review run pushes at the same moment, the job fails.
7. **Running workflow 0 during a session** changes the encryption key. Runs already queued then can't read their
   decisions (they go back to the teacher's list), and every teacher has to type the password again.
8. **Several tabs.** Each open tab watches the same job, multiplying the GitHub requests. With 15 teachers this is
   still under the limit, but there's little spare if people open several tabs.

Not a problem: GitHub allows 20 jobs at once on the free plan, and review runs last 1–2 minutes, so about
5 run at once. Repository growth is about 10 MB for the whole draft bank plus the released images, which have to
be public anyway.

## Changes

### Phase 1: needed before a session with many teachers

1. **The site always publishes.** In `pages.yml`, set `cancel-in-progress: false`. GitHub then lets the running
   publish finish and keeps only the newest one waiting, so the site updates about once a minute, always with
   the latest data. Retry the deploy step up to three times after a temporary error. Also check every 15 minutes
   whether the site is behind `main`, and publish if it is (a safety net).
2. **Draw images once.** Draw the images before the retry loop and keep them by draft id. Each try then only
   decrypts, moves entries and pushes, which takes a few seconds, so collisions become rare.
3. **Trust a finished job.** A run that succeeded has pushed, so it records a *receipt* in the encrypted
   `meta.enc` (ticket number, decisions applied, decisions skipped because a colleague decided first).
   - When the job succeeds, the page shows "Saved" at once and marks the decisions as sent.
   - The page then uses the published receipt only to report clashes with colleagues.
   - Decisions go back to a teacher's list only if the job itself failed, never just because publishing is slow.
4. **Retry pushes everywhere.** Workflows 1, 2 and 2b use the same `sync.publish` retry, or a short
   pull-and-push loop.
5. **Protect workflow 0.** It stops with a clear message if any Generate, Review or Fill run is queued or
   running, unless a `force` box is ticked.

### Phase 2: fewer clashes and less wasted effort

6. ~~Sharing out the work~~: not needed (teachers take different units). **My share** stays as it is.
7. **Reminder about unsent decisions** (instead of automatic sending): the Review button and the Decisions panel
   show how many decisions are waiting to be sent and for how long. The browser warns before the page is closed
   with unsent decisions.
8. **One tab watches.** Open tabs agree on one of them to follow the jobs, through the browser's shared
   storage. The others just show the result.
9. **Activity line in the staff tools**, for example: "Site updated 1 minute ago · 2 saves waiting to
   publish · 3 colleagues' saves in the last 10 minutes". This tells people a delay is normal.

### Phase 3: test before relying on it

10. **Automated test.** 15 simulated review jobs push to a local copy of the repository at the same time. The
    test checks that every decision is applied exactly once, that a clash keeps the first decision, and that the
    number of retries stays low.
11. **Live rehearsal** on a throwaway branch: start 15 real review runs within a minute, using test decisions
    and a test password, then delete the branch. This measures real timings without touching the live site.
    It costs nothing on a public repository.

## What this doesn't do

- **Instant visibility of colleagues' decisions.** The site is static, with no server that could push updates,
  so a decision takes 1–3 minutes to show for others. Sharing out the work (6) is what prevents duplicate effort.
- **"Claiming" drafts as you open them.** That would need every click to be saved through GitHub, which is too
  slow and would use up the shared request limit.

## Rehearsal results (6 December 2026)

15 real runs of workflow 5 were started within 19 seconds on a throwaway branch, using test drafts and a test
password. Each released 3 questions, reserved 1 and rejected 2, and all 15 also released the same question, to
force a clash.

- **All 15 succeeded.** The last finished 1 minute 38 seconds after the first was started; each run took 32–86 seconds.
- **Retries:** 0–4 per run (5 runs needed none), well under the limit of 30.
- **Images were drawn once per run**, before the first save attempt, never again on retries.
- **The data was exactly right:** 46 released questions with images, 15 reserved with encrypted images,
  the 10 undecided drafts untouched, and 15 receipts. One run got the shared question; the other 14 recorded it
  as "decided by a colleague".
- **Publishing (the old settings, still on `main` during the rehearsal):** 13 of the 14 publishes started by
  the runs were cancelled by the next one, and only the last finished after the saves stopped. That last one then
  failed with a temporary GitHub error ("No artifacts named github-pages were found"), which the new deploy retry
  covers. This is problem 1
  above, seen for real. The new `pages.yml` lets every started publish finish.

The throwaway branch `rehearsal/concurrency-1796524916` has to be deleted on GitHub by hand (this session isn't
allowed to delete branches).
