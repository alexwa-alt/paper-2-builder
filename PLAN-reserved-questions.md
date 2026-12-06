# Plan: staff-only ("reserved") AI questions and Review mode

Status: implemented (see README, "Generating questions").
`main` and check this plan against whatever has changed.

## Decisions

1. Reserved questions can later be released to students (one-way: reserved → student pool, never back).
2. In staff mode, reserved questions stay hidden until a teacher picks them in the "Question pool" filter.
3. Hidden questions are moved out of the public files into encrypted storage, the existing ones included.
4. The site is not embedded in Moodle in an iframe, so that case needs no special testing.
5. Drafts are reviewed on the main page in a **Review mode**, using the existing filters, instead of one long list
   in the Staff dialog (there are about 1,500 drafts).
6. Up to about 15 staff may review at the same time, so saving must never lose or overwrite a decision (section 7).

## Why encryption, not just a tag

The repository and site are public. A tag in the public `generated.json` would hide a question on the site but
leave it readable in the file, in its picture and in Git history. Reserved and hidden questions are therefore
stored encrypted with the staff password, the same way as the draft bank (`drafts.enc`), using the existing
`vault.js` / `vault.py` code. A question that has ever been public stays in Git history, which is why release is
one-way, and why encrypting the existing hidden questions stops new copies but can't remove old ones.

## 1. Storage

| What | Where | Public? |
|---|---|---|
| Released (live) questions, no change | `<bank>/generated.json` + `images/.../gen/<id>.png` | Yes |
| Reserved and hidden questions | `site/data/staff/private/<bank>.enc`, each with `status: "reserved"` or `"hidden"` | Encrypted |
| Their images | `site/data/staff/private/img/<id>.png.enc` (one per question, so only the needed ones load) | Encrypted |

## 2. Password and staff mode

- Rename the top-bar button "Generate questions" to **Staff**. Students see no change and no password prompt.
- Unlocking turns on staff mode for the whole site: a **Staff mode** badge and a **Lock** button in the top bar.
- "Remember on this device" stays, with a warning not to tick it on shared or student computers.
- `app.js` reloads the current bank when staff mode is switched on or off, adding or removing reserved questions.
- Students never download the encrypted files.

## 3. Filter

A **Question pool** group, shown only in staff mode:
- ◉ Student pool only (default)
- ○ Student pool + reserved
- ○ Reserved only

Reserved questions show a red **Staff only** badge and also count as AI-written. Hidden questions never appear on
the main site, only in Staff tools.

Paper building: reserved images are decrypted in the browser into temporary in-memory addresses (blob URLs), so
`paper.js` prints them like any other image. If staff mode is locked, reserved questions drop out of saved papers.

## 4. Review mode (main page)

A **Review mode** switch appears in the top bar in staff mode only. When it is on:

- **The list shows only drafts waiting for review** (decrypted from `drafts.enc` once, about 1.2 MB). Released,
  reserved and past-paper questions are not shown. A coloured bar across the top makes the mode obvious.
- **Cards show the draft as text**, because drafts have no picture until they are approved: the stem, any data table,
  options A–D with the right answer marked, the explanation, and the working the code checked. Under each card:
  **Release** · **Reserve** · **Reject…** · **Edit**. Edit opens inside the card, then the teacher releases or
  reserves the edited version.
- **Filters**, reusing the existing ones:

  | Filter | In Review mode |
  |---|---|
  | Search, Topic, Learning objective, Tier, Difficulty, Question type | Work as now, using the draft's own fields |
  | Exam year / sessions | Replaced by **Date written** (from–to) and **Written by** (Gemini / Claude) |
  | Question pool | Hidden |
  | New: **Decision** | Undecided (default) / Decided, not yet sent / All |

  Sort: Book order, Newest first, Oldest first. Results come a page at a time, as now.
- **The "Your paper" panel becomes a Decisions panel:** counts to release, reserve and reject, **Send decisions**,
  and **Release / Reserve / Reject all N matching** the current filters, each with a confirmation that names the
  number.
- **Keyboard shortcuts** on the selected card: R release, S reserve, X reject, E edit, U undo. After each decision
  the next card is selected and scrolled into view. Arrow keys, or J and K, move between cards.
- Decisions are kept in the browser until sent, as now, so a reload or turning Review mode off loses nothing.
  Sent drafts disappear at once and the list refreshes when the site republishes. If two teachers decide the same
  draft, the second decision is skipped, as now.
- Leaving Review mode returns the page to normal, with the filters as they were before.

## 5. Staff tools (dialog)

- **Generate**: no change.
- **Draft bank** tab: replaced by a summary (drafts waiting per bank, decisions not yet sent) and a
  **Review on the main page** button that turns on Review mode.
- **Approved questions** (was "Released"), one list per bank in three sections:
  - **Student pool** (live): *Hide from students…* moves the question into encrypted storage and deletes the public
    copy and image.
  - **Reserved**: *Release to students…* (with a warning that it can't be undone) or *Remove…*.
  - **Hidden**: *Show to students again* or *Delete…*. A hidden question can't be reserved, because it has already
    been public.

## 6. Behind the scenes

- `store.py`: `load_private` / `save_private` for the encrypted per-bank files and images.
- `review_apply.py`:
  - `reserve`: draw, encrypt, save as reserved.
  - `release_reserved`: decrypt, add to public `generated.json` and images, delete the encrypted copy.
  - `remove_reserved`, `delete_hidden`: delete (reasons go to the AI as things to avoid).
  - `hide`: move from public to encrypted, deleting the public image.
  - `restore`: move from encrypted back to public.
- **Moving existing hidden questions:** any `status: "hidden"` entry left in a public `generated.json` is moved into
  encrypted storage automatically by workflow 0 and on every run of workflow 5. This can safely run again and again.
- `staff_setup.py` (password change): re-encrypt the private files and images as well as the drafts. This is
  essential, or a password change would lock everyone out of reserved questions.
- Generator (`generate.py`, `context.py`, `fill.py`):
  - counts reserved questions when judging which topics need more, and when Fill checks its target;
  - includes reserved and hidden questions in the free, code-only near-duplicate check;
  - never sends reserved questions to Gemini or Claude, as examples or as "don't copy" stems.
- **Sending many decisions at once.** GitHub limits what the site can send when it starts a workflow to about
  65,000 characters, and each decision now takes about 100, so today's "Approve all" on 1,500 drafts would fail.
  Requests change to a compact grouped form (`{bank, action, ids: [...]}`, with edits and reasons listed only where
  given), are compressed before encryption, and are split across several runs of workflow 5 if still too big. The
  runs already queue safely (`sync.py`). The site follows all of them before it reports that it's done.
- No new workflows or secrets.

## 7. Many staff reviewing at once

Already safe: every job that changes the draft bank saves with `sync.py` (fetch the newest version, apply, push,
start again if someone saved first), so decisions never overwrite each other. Problems found, and the fixes:

1. **Lost decisions.** All data-writing workflows share the concurrency group `data-writes`. GitHub keeps one
   running and only one waiting job per group, and cancels any older waiting one, so with several teachers sending
   at once some decision jobs are cancelled while the site has already marked them sent.
   - Workflow 5 leaves the `data-writes` group and relies on `sync.py`, with more retries and random back-off.
   - After the site republishes, the browser checks that every sent draft has left the draft bank. Any that
     haven't go back to the Decisions panel as unsent, with a message. Nothing is dropped silently.
2. **Repository growth.** Each save rewrites the whole 1.2 MB encrypted draft bank, and encrypted files can't be
   stored as differences, so 15 staff saving often would add hundreds of MB a day (the repository is already
   about 600 MB).
   - Split the draft bank into small encrypted files, one per bank and section
     (`site/data/staff/drafts/<bank>/<section>.enc`), plus a small one for notes and run logs. A save rewrites only
     the files it changes.
   - Workflow 0 and the first run after the update move the existing `drafts.enc` into the new layout.
   - Generate, Fill, Apply decisions, the password change and the browser all read and write the new layout.
3. **Following the wrong job.** Each browser follows "the newest" decisions run, so it can report another
   teacher's run as its own.
   - Each send carries a random reference number in a second, plain workflow input that holds no question data.
     The workflow shows it in its run name (`run-name:`), and the browser follows only the run with its own number.
4. **Shared GitHub token limit** (5,000 requests an hour for everyone).
   - Check progress every 30 seconds, not 10, and pause while the tab is in the background.
   - Use one request per check where possible, and back off if GitHub reports the limit is near.
5. **Two teachers deciding the same draft.** The first decision wins, as now.
   - The browser tells the second teacher how many of their decisions had already been made by a colleague.
   - Optional **My share** setting in Review mode: "reviewer 3 of 15" shows only the drafts assigned to that number
     (worked out from the draft's id, so no shared list is needed). It combines with all the other filters.
     Dividing work by topic with the filters also works.

## 8. Tests and docs

- `test_review_apply.py`: every new action, moving the existing hidden questions, and the grouped and split
  request format.
- `sync.py`: many jobs saving at once all end up applied. Moving `drafts.enc` into the split layout keeps every
  draft, note and run, and a second run changes nothing.
- Encrypted files can't be read without the password; a password change keeps them readable.
- Image encryption matches between Python and the browser (`vault_interop.mjs`).
- Browser check (Playwright):
  - a student sees no change and fetches nothing from `staff/private`;
  - staff mode shows the badge, Lock and the pool filter;
  - Review mode: filters narrow the drafts, keyboard shortcuts work, "all matching" decides only the filtered
    drafts, and a large batch of decisions is split and fully applied;
  - a PDF with reserved questions prints correctly.
- README: the "Generating questions" section, "Things to know" and the folder layout.

## Order

1. Python: split draft-bank storage and the move from `drafts.enc`, private storage and actions, moving hidden
   questions, password-change re-encryption, the compact and split request format, workflow 5 leaving the shared
   queue and its reference number. All with tests.
2. Staff mode on the main site: badge, Lock, the pool filter, decrypted images and PDFs.
3. Review mode on the main page: draft cards, adapted filters, Decisions panel, bulk actions, shortcuts, My share,
   and checking that sent decisions were applied.
4. Staff tools dialog: the Draft bank summary, the Approved questions sections, and slower progress checks.
5. Generator changes and the README.

## 9. Release on export (added later)

Exporting (PDF, Word or Kahoot) a test that contains reserved questions asks whether it is for students and when:

- **No**: nothing is recorded. **Yes**: the date of use is required, and a switch (on by default) releases the
  questions automatically on a release date that starts as the date of use and can't be earlier than it.
- The dates are sent at once, encrypted, as `schedule` decisions to workflow 5 (`Staff.schedule`), which stores
  `use_date` and `release_on` on the reserved question. A release date that has already arrived releases it
  immediately. An existing earlier date is never pushed back by a later export.
- New workflow **7. Release scheduled questions** (`release-due.yml`, 06:00 Bangkok daily, `review_apply.py
  --release-due`) releases every reserved question whose `release_on` has arrived, using the same code as
  *Release to students*, and the site republishes afterwards. It saves with `sync.py`, so it can't overwrite decisions.
- If the dates can't be sent (for example the GitHub token has expired) the dialog says so and offers *Try again* or
  *Download anyway*; nothing is released unless the dates were saved.
- A **Staff only** badge's tooltip shows the planned use and release dates.
- Tests: `test_review_apply.py` (schedule, never-delay, immediate release, bad input, daily release, the command).
