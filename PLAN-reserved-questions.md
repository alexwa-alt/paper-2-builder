# Plan: staff-only ("reserved") AI questions

Status: agreed, not started (waiting for other work to finish). Before starting, update the branch from the latest
`main` and check this plan against whatever has changed.

## Decisions

1. Reserved questions can later be released to students (one-way: reserved → student pool, never back).
2. In staff mode, reserved questions stay hidden until a teacher picks them in the "Question pool" filter.
3. Hidden questions are moved out of the public files into encrypted storage, the existing ones included.
4. The site is not embedded in Moodle in an iframe, so that case needs no special testing.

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

## 4. Staff tools

**Draft bank:** each draft gets **Release to students**, **Reserve for staff** and **Reject…**. Edit then lets the
teacher release or reserve. Approve all becomes Release all or Reserve all. The tray counts each kind.

**Approved questions** (was "Released"), one list per bank in three sections:
- **Student pool** (live): *Hide from students…* moves the question into encrypted storage and deletes the public
  copy and image.
- **Reserved**: *Release to students…* (with a warning that it can't be undone) or *Remove…*.
- **Hidden**: *Show to students again* or *Delete…*. A hidden question can't be reserved, because it has already
  been public.

## 5. Behind the scenes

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
- No new workflows or secrets.

## 6. Tests and docs

- `test_review_apply.py`: every new action, and moving the existing hidden questions.
- Encrypted files can't be read without the password; a password change keeps them readable.
- Image encryption matches between Python and the browser (`vault_interop.mjs`).
- Browser check (Playwright):
  - a student sees no change and fetches nothing from `staff/private`;
  - staff mode shows the badge, Lock and the pool filter;
  - a PDF with reserved questions prints correctly.
- README: the "Generating questions" section, "Things to know" and the folder layout.

## Order

1. Python storage and actions, moving hidden questions, password-change re-encryption, with tests.
2. Staff tools: three-way approval and the Approved questions sections.
3. Staff mode on the main site: badge, Lock, the pool filter, decrypted images and PDFs.
4. Generator changes and the README.
