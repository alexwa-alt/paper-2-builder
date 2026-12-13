# IGCSE past-paper question bank

Turns compiled PDFs of Cambridge IGCSE past-paper questions into a searchable website where you can filter questions and build exam-style practice papers. The site opens with a choice of subject:

| Subject | Code | Banks |
|---|---|---|
| Biology | 0610 | Paper 2 (multiple choice), Paper 4 (theory, Extended), Paper 6 (alternative to practical) |
| Chemistry | 0620 | Paper 2 is AI-only (no past papers): it fills up as teachers approve AI-written questions. Paper 4 and Paper 6 are set up and shown as "coming soon" until extracted |
| Physics | 0625 | Paper 2, Paper 4 (set up), Paper 6 |

Each bank is one compiled PDF. A bank only appears on the site once it has been extracted. Multiple-choice banks take their answers from the letter answer key at the back. Paper 4 and Paper 6 banks take their mark schemes from the back.

It works in three stages:

1. **Extract** (`scripts/extract.py`, plain Python). Splits a PDF into question images, reads each question's paper reference and section, and joins its answer or mark scheme. Exact duplicates in multiple-choice banks are merged. The script handles both real text and pages where headings are pictures of letters, which it reads with Tesseract OCR.
2. **Tag** (`scripts/tag.py`, Gemini free tier, runs hourly until done). For each subject it first reads the syllabus PDF into a fixed list of learning objectives, then adds:
   - learning objectives;
   - a difficulty rating;
   - a text transcription or summary for search;
   - a check that each question is filed in the right section;
   - question type (Paper 2 and Paper 4), or practical skills (Paper 6);
   - total marks (Paper 4 and Paper 6).

   **Once everything is tagged**, the hourly run writes a few draft questions with Gemini instead (`scripts/generator/auto.py`): for the bank holding the fewest AI questions, on whatever topic it needs most (the same choice as **Whatever the bank needs most** on the website). Drafts wait in the Draft bank for a teacher's approval as usual. Settings are under `gemini: auto_generate:` in `config.yaml` (questions per run, at most `max_runs_per_day` runs a day; `enabled: false` turns it off). These runs don't count towards the website's daily limit. They need the `SITE_PASSWORD` secret, which the staff tools already use.

   **To finish tagging in one go (paid):** run workflow **2b. Tag all remaining questions with Claude (paid)** by hand. It sends every untagged question to Claude's Message Batches API at once (half the normal API price), waits for the answers (usually under an hour), checks them with the same rules and commits the tags. It prints an estimated cost first and stops if that is above the `max_usd` box (default $40). It needs the `CLAUDE_API_KEY` secret (see [Generating questions](#generating-questions-teachers-only)) and only tags subjects whose syllabus the Gemini tagger has already read. Settings are under `claude_tagging:` in `config.yaml`. Once it has finished you can disable workflow 2. To see the estimate without spending anything: `python scripts/tag_claude.py submit --dry-run`. To check quality and the real cost first, fill in the **pilot** box (e.g. `5` sends 5 requests from each bank, about $1) and try **effort** `low`; the log ends with the actual tokens per question.
3. **Publish** (GitHub Pages). A static site for filtering questions and downloading a PDF practice paper with an optional cover page and answer key or mark schemes.
4. **Generate** (optional, teachers only). New Paper 2 multiple-choice questions written by AI, checked, approved by a teacher and then shown on the site beside the past-paper questions, marked "AI-written". See [Generating questions](#generating-questions-teachers-only).

## Adding a subject's PDFs

1. **Attach the PDFs to the release.** Go to **Releases**, click the pencil icon on your release, and attach each PDF under the name shown in this table. The names must match exactly. Then click **Update release**.

   | Bank | Paper 2 | Paper 4 | Paper 6 |
   |---|---|---|---|
   | Biology | `biology_p2.pdf` | `biology_p4.pdf` | `biology_p6.pdf` |
   | Chemistry | `chemistry_p2.pdf` | `chemistry_p4.pdf` | `chemistry_p6.pdf` |
   | Physics | `question_bank.pdf` | `physics_p4.pdf` | `p6_question_bank.pdf` |

2. **Add the subject's syllabus** to the `input` folder: `input/biology_syllabus.pdf` or `input/chemistry_syllabus.pdf`. Physics uses `input/syllabus.pdf`.
3. **Run the extraction.** In the *Actions* tab, choose **1. Extract questions**, click **Run workflow**, pick the bank and run it. The site updates automatically when it finishes, and the subject appears on the start screen.
4. **Check the review file** for that bank, e.g. `site/data/biology/p2/review.json`. It lists anything that looked wrong, such as:
   - questions with no answer or mark scheme;
   - reference lines that couldn't be read;
   - sections that disagreed with the contents page.
5. **Tagging picks the new bank up automatically** on its next hourly run.

**Sections and contents pages.** For Physics, each bank's contents page is written into `config.yaml`, so the extractor can check every question's section against its page range. For the other subjects, sections and chapter names are read from the page headings. That works without any setup, but adding a bank's contents page to `config.yaml` gives a cross-check and exact section names. Copy the format of the Physics banks: a `chapters` list, and a `sections` list with `start_page`, plus `answers_start_page`. If a contents page lists topics only, with no subtopics (like Biology Paper 4), enter each topic as one section whose code is the topic number, as Biology Paper 4 does. The site then shows each topic as a single checkbox.

**Topic numbering.** Older banks can number their topics differently from the current syllabus. For example, the Biology Paper 4 bank has no "Biological molecules" topic, so from Enzymes onwards its numbers are one behind. When tagging, each bank topic is matched to the syllabus topic with the same title, falling back to the topic number when no title matches.

**Image size.** Every question image is saved as 16-shade greyscale (about half to a third of the size of a full render, same look). Newly extracted and ingested questions already are. To convert images saved earlier, run workflow **1b. Compress question images** by hand: leave **dry run** ticked first to see the saving. It is safe to run again, and it leaves any image with real colour alone.

## Adding raw past papers (individual question papers and mark schemes)

The compiled PDFs above are sorted by topic. Cambridge's own papers are not: each is one paper in exam order, with its mark scheme in a separate file. These are added to a bank that already exists (so far Physics Paper 6) like this:

1. **Compile the papers into one file.** In Google Drive, run `scripts/apps_script/compile_papers.gs` as an Apps Script (instructions are at the top of the file). It collects every Paper 6 question paper and mark scheme in the Drive folder into one PDF, oldest first, with a divider page before each file that names it (e.g. `0625_s25_qp_61`). Both file-name styles are understood. Attach the result to the release as `0625_paper6_compiled_part1.pdf`.
   **Several subjects at once:** run `compileAll` instead (settings in `CONFIG_ALL`). It puts a labelled `SECTION` page before each subject and paper type and saves `all_papers_compiled_part1.pdf`, `part2`, ... (it stops itself before Apps Script's 6 minute limit, so press Run again until the log says ALL DONE). Put every part in one release. The ingest scripts take all the parts (`--pdf part1.pdf part2.pdf ...`) and pick out the papers that belong to the bank they are filling, by subject code and paper number. Paper 2 is multiple choice, so it uses `scripts/ingest_mcq.py` instead (same options). It ends with a **MISSING MARK SCHEMES** block listing any question paper whose mark scheme is not in the PDF (its questions would have no answer letter), and any banked question still without an answer. Add the mark scheme to the Drive folder, compile again and run it again: it fills in the answers of questions already in the bank without adding or changing anything else.
2. **Split it into questions.** Run `python scripts/ingest_papers.py --bank physics-p6 --pdf input/0625_paper6_compiled_part1.pdf` (add `--only 0625_s25` to try one session first, or `--dry-run` to report without writing). It finds each question by its printed number, crops the page images, finds the question's rows in the mark scheme table and adds the question to the bank. No AI is used. Questions already in the bank are skipped, so it is safe to run again. Every question's mark scheme total is checked against the total printed on the paper; anything that doesn't match, or has no mark scheme, is listed in `site/data/p6/ingest_review.json` and in the log.
3. **File each question under a topic.** New questions have no section, because raw papers are not sorted by topic. The hourly tagging run (`scripts/tag.py`) first asks Gemini to choose a section for each one from the bank's section list (`scripts/place.py`; `gemini: placement_per_request` in `config.yaml`), then tags it as normal. Progress is in `placements.json` next to the bank's `questions.json`: `placed` (with a confidence of high, medium or low), `unplaced` (the model said no section could hold it, so a teacher should look) or `failed`. The normal tagging check can still move a question if its section looks wrong. To do only this step, run `python scripts/tag.py --bank physics-p6 --place-only`. To do it with Claude instead (paid, half price through the Message Batches API), run workflow **2b** with **mode** set to `place` (use a small `max_usd` and check the estimate in the log first), then run 2b again with mode `tag`. The Claude tagging workflow only tags questions that already have a section, so let this step finish first.

## First-time setup

1. Create a GitHub repository with `main` as its default branch and upload every file in this folder, keeping the folder structure. The website's uploader skips folders whose names start with a dot, so create the files in `.github/workflows/` with **Add file > Create new file**, typing the full path as the file name.
2. Create a release (**Releases > Create a new release**, with a tag such as `source-pdf`), attach the PDFs as above, and publish it.
3. Add a free Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) as a repository secret called `GEMINI_API_KEY` (*Settings > Secrets and variables > Actions*).
4. In *Settings > Pages*, set *Source* to **GitHub Actions**.
5. In *Settings > Actions > General > Workflow permissions*, choose **Read and write permissions**.
6. Run **1. Extract questions** once for each bank you have.

## Using the site

- Choose a subject on the start screen. To switch later, click the subject's name at the top left. Within a subject, switch between Paper 2 and Paper 6 at the top right. Each bank has its own filters and its own paper.
- Filter by topic and section, learning objective, exam year and session and difficulty. Each paper also has its own filter:
  - Paper 2: question type and tier;
  - Paper 4: question type (recall, describe and explain, calculations, data, unfamiliar contexts);
  - Paper 6: practical skills.

  You can also search the question text.
- *Add random* adds that many random questions from the current results to your paper.
- **Your paper** is a five-step panel: **1 Set up** (title), **2 Add questions**, **3 Your questions**, **4 Print options** (cover page, answer key, references) and **5 Export**.
- **Make alternatives** (under **Preview paper**) opens a view for stopping answers being passed between classes who sit the same test on different days. Tick how the alternatives should differ, choose 1 to 3 alternatives, and download one PDF or Word file holding Version A (your test) plus Versions B, C and D, each with its own answer key (and, for theory and practical questions, its own mark schemes, since the question numbers differ). So far the only option is **Shuffle question order**: no two versions put the same question at the same number, answer letters are kept apart, and multiple-choice questions with a checked text version also get their A to D options shuffled. **Keep fixed** pins a question to its place and leaves it unchanged. The view shows exactly where every question goes before you download; **Reshuffle** gives a different set. **Staff only:** two more options, **AI numerical rewriting** and **AI context shifting** (Physics Paper 2 questions that have a checked text version). The AI (Claude, run by workflow "9. Make alternatives (staff)" with the repository's `CLAUDE_API_KEY` secret) writes new wordings; code checks the arithmetic, and a second AI solves each one blind to confirm the answer. Everything it writes is stored, encrypted, in a **variant bank** (`site/data/staff/alternatives/`), so a question is never paid for twice; the view shows how many variants the bank already holds and a cost estimate before anything is sent. You review each rewritten question next to the original and tick **Use this wording**: only accepted wording is printed, and used variants are recorded so later tests prefer fresh ones. Spending limits are in `config.yaml` under `alternatives:` (the daily limit is still to be confirmed by the department). Test runs against real questions: workflow "9a. Make alternatives pilot" writes reports to `pilot-reports/`. **Structured questions (Paper 4 theory):** the same two options also rewrite Physics Paper 4 questions that have no figure, a graph, scale or circuit that code can redraw, or another picture (about 550 of 671 so far): a picture that shows no numbers is cut out of the original page and printed unchanged, and a picture that shows numbers is left out and described in words with the new values: new numbers and/or a new context, with a new mark scheme. The rewritten question and its mark scheme are drawn as pictures by the job and stored encrypted; on the review screen you see them next to the original, and the accepted version's mark scheme is printed with that version of the test. `site/data/<bank>/alt_index.json` lists the eligible questions (ids and fingerprints only): regenerate it with `python scripts/alternatives_index.py` when `enriched.json` changes (a test fails if it is out of date). The plan for the rest of the structured banks is `PLAN-alternative-structured.md`; trial runs are workflow "9b. Structured alternatives pilot" and their reports are in `pilot-reports/`. Questions built on a table or graph get new data through the same two options (there is no separate data option); see `PLAN-alternative-tests.md`. Shuffling only reorders questions within their own section, so in a mixed test the Paper 2 questions stay together, the Paper 4 questions stay together, and so on. (This replaces the old "Add MCQ shuffled copy" tick box, which has been removed.)
- **Time.** There is no time setting: the time printed on the cover follows from the marks, at the official CAIE pace (`site/timing.js`, checked by `tests/test_timing.py`). Paper 2 is 40 questions in 45 minutes, Paper 4 is 80 marks in 1 hour 15 minutes and Paper 6 is 40 marks in 1 hour, so a full paper gets exactly the official time. Any other size gets the same pace, to the next 5 minutes.
- **Add questions** has three ways in: **Full paper**, **End-of-unit test** and **By hand**. Full paper has a **Paper** choice: **Paper 2**, **Paper 4**, **Paper 6** or **Balanced mix**; End-of-unit test sets the marks for each paper instead. Both builders replace your paper and *Undo* brings it back. Building a paper other than the one you are browsing switches the list to that paper (a paper's questions live with its bank).
- **Full paper** builds the official size from the whole syllabus. Your filters still apply to the paper you are browsing (so you can, for example, build a Paper 4 on topics 1 to 3 only).
  - Paper 2: 40 questions. Each topic gets a share in proportion to how often it comes up in the bank (so roughly as often as in real papers), with at least one question per topic, varied subtopics and the bank's usual mix of difficulty.
  - Paper 4: questions adding up to exactly 80 marks, each from a different topic where possible. Paper 6: questions adding up to exactly 40 marks, varying the topics and the practical skills. If the questions can't make the exact total, the closest is built and the message says so.
  - **Balanced mix**: about 80 marks as one mixed test. Section A is 10 one-mark multiple-choice questions, Section B is Paper 4 questions filling the middle, and Section C is one long Paper 6 question (one of the longest available) last. It draws on every topic and ignores the topic filters. The sizes are `MIX_MCQ` and `MIX_TOTAL` in `site/app.js`.

  Questions come out in syllabus order. The paper sizes come from `site/timing.js`; the choosing is in `chooseMCQ` and `chooseStructured` in `site/app.js`.
- **End-of-unit test** builds a balanced test from the topics you tick. Use the **Topics** list (the same tree as the filters on the left: tick a whole unit, or fold it out to tick some of its subtopics, in any mix of units), then set **Marks from each paper** with the three number steppers: Paper 2 in questions (one mark each), Papers 4 and 6 in marks. They step by 5, start at 0 (0 leaves the paper out) and you can type any number; each shows how much the ticked topics hold and turns red if you ask for more. Press **Build unit test**.
  - One paper above 0 gives a single-paper test (the list switches to that paper). Two or three give a mixed test with a section for each (Paper 2, then 4, then 6).
  - **Quick fill, balanced mix**: type a total and press **Fill** to spread it across the three steppers (about 30% multiple choice, 50% Paper 4, 20% Paper 6, in fives; `balancedSplit` in `site/timing.js`). It only fills the numbers, so you can change any of them before building.
  - The marks are shared between the ticked sections in proportion to how many questions each has, at least one each where there is room. Your ticks and marks carry over when you change paper (topics are matched by title across papers).
  - Balance: every section gets a share in proportion to how often it comes up, then as many different learning objectives as possible, a mix of question types (or practical skills), and about a quarter easier, half standard and a quarter harder questions, as far as the unit allows. Questions are in syllabus order, easier first within each section. Paper 4 and 6 tests hit the marks exactly when the ticked topics' questions can make that total, otherwise the closest.
  - **Make another version** builds another test with the same choices and no questions in common, for a resit or a parallel class (it says so if the topics are too small to avoid repeats). Download each version before making the next; *Undo* goes back one version.
  - Your topic, learning-objective and tier filters are ignored here; the others (years, sessions, question type, difficulty, search) still apply. A tier choice appears only when the ticked topics have both Core and Extended multiple-choice questions.
  - In staff mode, **Prefer questions students haven't seen** (on by default) uses staff-only questions first. If the ticked topics are short of questions, a link opens the question writer on their thinnest section.
  - **Mixed tests** (Full paper's *Balanced mix*, or an End-of-unit test with marks from more than one paper) put the papers in sections: A multiple choice (Paper 2), B theory (Paper 4), C practical (Paper 6), numbered straight through. Topics are matched across papers by title, because papers don't always number topics the same way (Biology Paper 4 is one topic behind from Enzymes onwards), falling back to the number when a paper uses an older name for the topic (Physics Paper 6 "General physics"). If a paper can't reach its marks on the ticked topics, the message says so.
  - A mixed test opens in *Your paper* with a blue **Mixed test** bar, grouped by section. While it is open, questions you add from any paper go into that paper's section, and the arrows reorder within a section. The PDF has one cover (marks per section and a marker's grid), a heading at the start of each section, then the answer key for Section A and the mark schemes for the other sections. **Back to this paper's own paper** returns to your usual paper; the mixed test is kept, and **Open your mixed test** (under *Add questions*) brings it back. One mixed test is kept per subject; building a new one replaces it (Undo brings the old one back).
  - The sizes and times are in `site/timing.js`; the choosing and the topic matching are in `site/unittest.js`, checked on every unit by `tests/test_unit_test.py`.
- **Paper 2:** compiled papers flow the questions down the page, with an optional cover page (with an answer grid) and an answer key.
- **Paper 4 and Paper 6:** every question starts on a new page and keeps its original page breaks. Mark schemes can be added at the end. The cover page time follows from the marks (see Time, above).
- **Download PDF** or **Download Word (.docx)** (under *Your paper*, and in the preview). The Word file is the same paper, with the same cover page, section headings, answer key and mark schemes, in a file a teacher can edit: change the title or instructions, delete or move questions, add writing space. The questions and mark schemes are still pictures (that is how past-paper questions are stored), so they can be moved or deleted but not retyped. Everything around them is real Word text. It works for Paper 2, 4, 6 and mixed tests, and uses the same options as the PDF (cover page, answer key or mark schemes, references). Page breaks follow Word's own layout, so they won't match the PDF exactly. The Word library (`docx`, from jsDelivr) is only loaded when you first press the Word button, so if a school network blocks it, only Word downloads stop working.
- **Kahoot quiz (.xlsx)** appears under *Your paper* for Paper 2 (and for Section A of a mixed test). It makes a spreadsheet in Kahoot's own import template (`site/kahoot-template.xlsx`, filled in place so Kahoot's layout is untouched) that you import in Kahoot. The button shows how many of your questions fit, e.g. "12 of 40 questions fit". Kahoot takes plain text only (question up to 120 characters, answers up to 75, at most 200 questions), so questions that need a diagram, graph or table, or are too long, are **left out, never shortened**; a dialog lists which and why, and lets you choose the time per question. Roughly 13% of Physics and 30% of Biology Paper 2 questions fit. The wording is the AI transcription used for searching, so read it through before using it in class. The rules are in `site/kahoot.js`, checked on the real banks by `tests/test_kahoot.py`.
- Papers are remembered in that browser until you clear them.
- Links include the bank, e.g. `…/#biology-p6`, so you can bookmark one.
- **Help icons.** The small round **?** beside filters, paper options and the staff tools explains that control: hover over it with a mouse, or tap it on a tablet or phone (tap again, press Escape or click elsewhere to close it). The wording lives in `site/index.html` (and the staff tools' form in `site/staff.js`), so it can be changed without touching the code. To add one, put `<span class="help" data-help="What it does.">Name</span>` after a label's text; a blank line inside `data-help` starts a new paragraph. `site/help.js` does the rest.

## Method questions

A **method question** is a Paper 6 question that asks the student to plan an experiment and write a method: one big question with no parts, 6 to 8 marks, with its page images and mark scheme. `scripts/alternatives/methods.py` holds the rule (the marks range is `method_questions:` in `config.yaml`) and `python scripts/method_questions.py` writes the ids to `site/data/<bank>/method.json` for each Paper 6 bank (Physics 55, Chemistry 35, Biology 7). Run it, and then `python scripts/alternatives_index.py`, whenever `enriched.json` changes; a test fails if the checked-in lists are out of date. **Make alternatives** uses the list for "Swap in a different method question" (no AI), and the AI rewriting job leaves these questions out. Earlier this was guessed from the skill tags, which missed real method questions and counted multi-part Biology ones.

## The wizard engine (for developers)

`site/wizard.js` draws full-screen, step-by-step helpers ("wizards") for staff tasks. A wizard is a plain definition (its steps, the fields on each step, which steps to skip, what to do at the end), and the engine supplies the screen, Back and Next, the progress bar, answer checking, keyboard and focus handling, and saved progress (in the browser, so a closed tab loses nothing). The definition format is documented at the top of the file. The step logic (`Wizard.createMachine`) has no page code and is tested in Node by `tests/wizard_check.mjs`; the page part is tested in a real browser by `tests/wizard_dom_check.mjs` (skipped when Playwright is not installed). The staff home screen (`site/hub.js`) lists the wizards; each is defined in its own `wz-*.js` file and added with `Hub.register()`.


### The "Build a test" wizard (`site/wz-build.js`)

The first card on the staff home. It asks for the subject, the topics, and a size for each paper (three number boxes:
Paper 2 questions, Paper 4 marks, Paper 6 marks, plus a tick box to end with a method question), then builds the
quick draft (the ordinary builder's paper, with no AI) at once, and (if you leave the AI help on) sends it to the AI job in
the background while you name the test and look over the draft. When the AI's result is ready you see what it swapped
and can take it or keep the quick draft. The paper ends up in the "Your paper" panel. More than one paper above zero
makes a mixed test. It can also ask for extra versions of the test (shuffled, or with AI-rewritten numbers or settings): the
rewrites are written in the background while you work, and at the end a button opens the Make alternatives view to review and
download them. The last screen also downloads the paper as PDF or Word. A method question that ends a section stays last in
every shuffled version.

The wizard remembers how long the AI jobs really took in this browser (`qbank.wizard.timings` in local storage) and uses it for
its progress bars (see `PLAN-build-test-wizard.md`).

### Background tasks in a wizard

A wizard definition can list slow jobs (for example an AI build that takes about three minutes) under `tasks`, and
connect them to screens: `starts: ["key"]` on a screen starts the job when the teacher presses Next, and
`needs: ["key"]` on a later screen makes it wait (a "gate" with a progress bar) until the result is ready. Screens
in between are ordinary useful questions, which is how the waiting time is hidden. A strip under the progress bar
shows each job and what has been spent. If the teacher goes Back and changes an answer a job was built from, the job
is marked "out of date" and redone when they move on. The task manager (`site/wiztasks.js`) is plain logic with no
page code, so it is tested in Node with fake jobs and a fake clock (`tests/wiztasks_check.mjs`); the on-screen part is
tested in `tests/wiztasks_dom_check.mjs`.

## Settings (`config.yaml`)

- `gemini.model`: the Gemini model used. Free-tier models change; see the [Gemini models page](https://ai.google.dev/gemini-api/docs/models).
- `gemini.max_requests_per_run` and `seconds_between_requests`: how much each hourly run tries to do. Runs stop cleanly if Gemini is busy or the quota runs out.
- `skills`: the practical skills Paper 6 questions can be tagged with, and their labels on the site.
- `theory_types`: the question types Paper 4 questions can be tagged with.
- `subjects.<subject>.banks.<bank>`: each bank's release file name, folders, questions per Gemini request and, optionally, its contents page.

## Running on your own computer

You need Python 3.10 or later, and [Tesseract](https://github.com/tesseract-ocr/tesseract) for PDFs that need OCR.

```bash
pip install -r requirements.txt
python scripts/extract.py --bank biology-p2 --pdf path/to/biology_p2.pdf
export GEMINI_API_KEY=your-key            # on Windows: set GEMINI_API_KEY=your-key
python scripts/tag.py --bank biology-p2 --max-requests 3
cd site && python -m http.server 8000     # preview at http://localhost:8000
```

## Generating questions (teachers only)

The site opens on a **landing screen** with two large buttons, **Students** and **Staff**. **Students** goes straight to the question bank (no password) and the device remembers the choice, so the screen is skipped next time; the **Home** button in the top bar brings it back. **Staff** opens the staff password box; cancelling it leaves you on the landing screen. Entering the right password takes staff to the **staff home screen**, "What do you want to do?" (`site/hub.js`): one card per task, each opening a step-by-step wizard, plus **Browse the Question Bank**, which is the main page (the staff tools are one click away on **Staff tools**). So far the **Review AI-written questions** wizard is built (`site/wz-review.js`: choose the paper, say whether you are splitting the drafts with colleagues, then Review mode opens with that share set); the others are shown as "Coming soon". **Home** in the top bar returns to the staff home screen, and a tick box on it, *Take me straight to the Question Bank next time*, skips it (a link to a particular bank, such as `#physics-p2`, skips it too). **Log out** returns to the landing screen. A device that remembered the staff password skips the landing screen and lands on the staff home screen. Once in staff mode, the **Staff tools** button in the top bar opens the password-protected tools. (Before the landing screen existed this was a small **Staff** button.)

Without the staff password the rest of the site works exactly as before: students never load any staff file. With it the page switches to *staff mode*: a Staff badge appears, the button becomes **Staff tools**, and the extra filters and the **Review** button described below appear. **Log out** leaves staff mode. A device can remember the password, so that staff mode returns when the page is reloaded. Only Paper 2 (multiple choice) can be generated so far.

Any subject's Paper 2 can be used once its past papers have been extracted (workflow **1. Extract questions**) and at least partly tagged (workflow **2. Tag questions**, hourly). It then appears in the dialog's **Question bank** list. **Chemistry has no past-paper bank**, so its Paper 2 is *AI-only*: it started empty and holds only questions teachers approve. Students see Chemistry as "coming soon" until the first one is approved. Its learning objectives were read straight from `input/chemistry_syllabus.pdf` by `scripts/syllabus_from_pdf.py` (no AI). To fill it, generate in batches. **Whatever the bank needs most** spreads questions across the syllabus by writing for the topics with the fewest questions first. Once a few questions on a topic are approved, the AI uses them as its examples of the house style. In Review mode you can tick several drafts and release, reserve or reject them together. Use this only after reading them. Another subject without past papers can be set up the same way: set `ai_only: true` for its bank in `config.yaml` and run `python scripts/syllabus_from_pdf.py <subject> --start-ai-bank p2`. While tagging is still running, the generator writes only about sections that already have some tagged questions, because those questions give the AI its examples of the house style.

**How it works**

1. A teacher chooses a bank, a number of questions and, if they like, a topic, learning objectives, tier and difficulty. The site starts the GitHub workflow **4. Generate questions (staff)**.
2. The AI (Gemini by default) writes the questions in batches of 8. Each draft goes through free code checks, then one AI review of the whole batch. A question that fails either is sent back for one repair, and dropped if it still fails. The code checks cover four distinct options, giveaways such as "all of the above", references to diagrams that can't be printed, and near-copies of existing questions. For calculations the code also redoes the arithmetic from the AI's working and checks it against the answer key.
3. Questions that pass wait in the **draft bank**, in `site/data/staff/drafts/` (one small file per bank and syllabus section, so that a save only rewrites the files it changes). The files are encrypted with the staff password. The repository is public, so this is what keeps unreleased questions private; on GitHub the files look like random characters.
4. Teachers review drafts in **Review mode**: press **Review** at the top of the page (or **Staff tools → Draft bank → Review on the main page**). The main page then shows only drafts waiting for a decision, and all the usual filters (topic, objectives, difficulty and so on) narrow them down. Extra filters show drafts you have already decided but not yet sent, and **My share** splits the drafts between colleagues so that two people don't review the same ones. For each draft a teacher chooses:
   - **Release**: students can see it;
   - **Reserve**: staff only, for building tests with unseen questions;
   - **Reject**: deleted, with a reason if they like;
   - **Edit** first, then release or reserve.

   Keyboard shortcuts: **r** release, **s** reserve, **x** reject, **e** edit, **u** undo, **j**/**k** or the arrow keys to move between drafts. Decisions collect in the **Decisions** panel at the side and are kept on that device until the teacher presses **Send decisions**. This starts workflow **5. Apply staff decisions**. It draws each question as an image in the same style as the past-paper images. Released questions go into the bank's public `generated.json`, and students then see them; when they tick "Show answers" they also see the explanation of why each option is right or wrong. Reserved questions and their images are encrypted into `site/data/staff/private/`. The page checks the published site afterwards and says which decisions were saved. If a colleague decided on the same draft first, their decision stands and the page says so.
5. In staff mode, reserved questions are hidden until you choose **Question pool → Reserved (staff only)** or **All** in the filters. They can then be added to papers and PDFs like any other question. **Staff tools → Approved questions** lists reserved, released and hidden questions. A reserved question can be released later, but a released question can't be made reserved again (students may already have seen it); it can only be hidden. A hidden question can be restored or removed for good. **Exporting a test that contains reserved questions** (PDF, Word or Kahoot) first asks *Are you going to use this test with students?* Answering **No** just downloads the file. Answering **Yes** asks for the date the test will be set, with a switch, **Release these questions to students automatically**, and the date to release them (it follows the test date until you change it, and can't be earlier). The dates are saved on each reserved question in the encrypted private store (`use_date`, `release_on`) by workflow **5**, and workflow **7. Release scheduled questions** runs every morning at 06:00 Bangkok time and releases the questions whose release date has arrived, exactly as **Release to students** does. A release date of today or earlier releases the questions within a few minutes. With the switch off, the questions stay reserved and can be released later in Staff tools. A later export never pushes back a release date that is already set. Run workflow 7 by hand (Actions → Run workflow) to release anything due straight away. Releasing can't be undone. Reasons given for rejecting or hiding a question are passed to the AI next time as things to avoid. Reserved questions count towards a bank's coverage and are used to stop the AI writing near-copies of them, but they are never sent to the AI as examples.

On the site, students can pick **AI-written** under *Exam year* to see only these questions, or Feb/Mar, May/Jun and Oct/Nov to leave them out.

**Keeping the cost (tokens) down.** Tokens are the units AI services charge by, roughly ¾ of a word each, counted both ways. The design keeps them low:

- several questions are written per call, and a whole batch is reviewed in one call;
- the AI gets only the target learning objectives and four short text versions of past-paper questions as style examples, never images or PDFs;
- the fixed instructions are identical at the start of every prompt, so they can be reused from the AI service's cache at a reduced price (automatic with Gemini; switched on for Claude when a run makes several calls);
- the free code checks run before the paid review;
- only questions that failed are sent back, with less "thinking", and a question is never retried more than once;
- there are hard limits per run and per day (`generator:` in `config.yaml`).

A batch of 8 uses roughly 12,000–15,000 tokens in total. That fits within Gemini's free tier, and costs a few US cents with Claude. Each run's token count and estimated cost are shown in the workflow's summary (Actions tab).

**One-time setup** (everything can be done in a browser, including on a phone)

1. **Gemini key.** The tagging workflow already uses the repository secret `GEMINI_API_KEY`; generation uses the same one. An optional second key, `GEMINI_API_KEY2`, is tried if the first runs out of quota.
2. **A GitHub token for the website.** GitHub → your picture → Settings → Developer settings → Personal access tokens → **Fine-grained tokens**. Generate a new token, or edit the one made for the IBDT exam builder, and give it:
   - Repository access: this repository (it can share a token with the IBDT repository).
   - Permissions: **Actions: Read and write**. Nothing else.

   With this token the website can start workflows 4 and 5 and follow their progress, but it can't change any files.
3. **Two repository secrets.** Repository → Settings → Secrets and variables → Actions → New repository secret:
   - `SITE_PASSWORD`: the staff password, at least 10 characters. It can be the same as the IBDT site's password.
   - `GEN_DISPATCH_TOKEN`: the token from step 2.
4. **Run the setup.** Actions → **0. Set up staff tools** → Run workflow. It writes `site/data/staff/lock.json`, which holds a password check and the token encrypted with the password, plus an empty encrypted draft bank. The site republishes itself a minute later.
5. Share the password only with teachers.

**Changing the password or renewing the token.**

- **New token** (when it expires): update `GEN_DISPATCH_TOKEN` and run workflow 0 again.
- **New password:**
  1. Add the old password as the secret `OLD_SITE_PASSWORD`, so the drafts and reserved questions can be re-encrypted.
  2. Change `SITE_PASSWORD`.
  3. Run workflow 0 again.
  4. You can then delete `OLD_SITE_PASSWORD`.

**Using Claude instead of Gemini (optional).**

1. Add your Claude API key as the repository secret `CLAUDE_API_KEY` (Settings → Secrets and variables → Actions).
2. `allow_claude_from_site: true` under `generator:` in `config.yaml` (already on) lets staff choose Claude on the website. Set it to `false` to allow Claude only from the Actions tab.

Optional: Claude runs use the GitHub environment `claude` (Settings → Environments). Tick *Required reviewers* there if you want every Claude run to wait for your approval.

Teachers can then choose **Claude** in the Generate form. Prices and models are under `generator: claude:`.

**Paper 6 (Physics).** Choose *Physics Paper 6* in Generate. Each question is one practical investigation with parts (a), (b)(i) … worth 5–12 marks, a Table 1 of readings, and graphs or blank grids. The AI only writes the numbers for a graph; code draws it (`scripts/generator/figures.py`), so graphs are always exact. Free code checks run first: each part's marks must equal its mark points, calculations must match the mark scheme, table headings must be "quantity / unit", and graph points must lie on the stated line. Then a second AI reviews it. You can tick practical skills to include. In the Draft bank you see the parts, mark points and a preview of each graph. *Edit* changes the opening text, each part's question and its mark points (one line = one mark). On approval the question and its mark scheme are drawn as pages like the past-paper ones, so they appear in the browser and in printed papers. The rules the AI follows are in `scripts/generator/prompts/p6_writer_rules.md`. Only the banks listed under `generator: structured: banks:` in `config.yaml` are offered. Batches are 2 questions; Claude costs roughly 5–10 US cents per question.

**Paper 4 (Physics).** *Physics Paper 4* works the same way. Each question is a theory question on one context, with parts worth 5–11 marks in total. It mixes recall, explanation, calculations (mark points for the method and for the answer with its unit), data from Table 1 or a graph, and unfamiliar contexts. You can tick question types to include. Diagrams can't be printed yet, so set-ups are described in words, and drawing parts (ray or circuit diagrams) get a blank space. The rules are in `scripts/generator/prompts/p4_writer_rules.md`.

**Circuits and instrument scales.** Paper 4 and 6 questions can include circuit diagrams and instruments showing a reading: ruler, thermometer, measuring cylinder, burette, gas syringe, ammeter, voltmeter or newton meter. The AI writes only a short description (the components in order, or the scale and the reading). Code draws the figure with IGCSE symbols (`scripts/generator/circuits.py`, `figures.py`), so figures always match the question. Free checks refuse unknown components, and readings that are off the scale or between marks a student couldn't read. They also check that the mark scheme gives the reading shown. The Draft bank shows the real drawing before you approve. Ray diagrams, magnetic field lines and apparatus pictures still can't be drawn.

**Chemistry Papers 4 and 6.** There are no chemistry past papers for these banks, so they hold only AI-written questions that teachers approve (`ai_only: true` in `config.yaml`). The AI follows chemistry rules of its own (`scripts/generator/prompts/chemistry_p4_*` and `chemistry_p6_*`): equations, moles and Periodic Table masses for Paper 4; titrations, rates, temperature changes, chromatography and the syllabus tests for ions and gases for Paper 6. Paper 6 questions can show a burette or gas syringe reading. With no past papers to copy the spread of topics from, Paper 6 sections follow the weights in `ai_sections` (mostly practical topics such as identifying ions, rates and titrations).

**Biology Papers 4 and 6.** The AI follows biology rules of its own (`scripts/generator/prompts/biology_p4_*` and `biology_p6_*`): genetics, data descriptions and explanations for Paper 4; enzymes, food tests, osmosis, photosynthesis, variables and planning for Paper 6. Real Biology questions are bigger, so they are 6–15 marks (Paper 4) and 8–18 marks (Paper 6) (`ai_marks` in `config.yaml`). Paper 6 questions never ask for a drawing of a specimen, because no photograph can be printed (`ai_skills` leaves out drawings). These past-paper banks number their topics their own way (Paper 4 files questions under "19" where the syllabus has 19.1 to 19.4; Paper 6 has "1.1 Diffusion" for syllabus 3.1). With `own_sections: true`, AI questions are asked for and written by syllabus section, and on release each one is filed under the bank's matching topic, worked out from how the past papers were tagged (`scripts/generator/context.py`).

**Filling a whole bank.** Actions → **6. Fill a bank (staff)** → Run workflow. Choose the bank (or **all**, to fill every bank AI can write for, one after another, sharing one spending cap), the number of questions to aim for (drafts plus released and reserved questions), a spending cap in US dollars and the AI. It writes 48 questions per round and saves after each one. It stops when the bank reaches the target or the cap is reached. A GitHub job can run for at most 6 hours, so it stops after about 5 and starts itself again until it is finished. The site republishes about every 30 minutes, so teachers can start approving while it runs. Fill runs don't count towards the daily run limit. Every job that changes the draft bank saves on top of the newest version (`scripts/generator/sync.py`), so a fill and teachers' decisions never overwrite each other.

**Running by hand.** Actions → **4. Generate questions (staff)** → Run workflow. Leave *request* blank and choose the bank, number of questions and so on. To try the generator on your own computer without touching the draft bank, run:

```
python scripts/generator/generate.py --bank physics-p2 --count 4 --dry-run --out gen-test
```

This writes the questions and their images to `gen-test/`. It needs `GEMINI_API_KEY` set in your terminal.

## Building or checking a paper with AI (teachers only)

**On the website (staff mode only):** staff see a fourth tab, **AI build**, beside Full paper, Unit test and By hand (the four tabs sit in a 2×2 grid; students keep the original three). On that tab choose **Chosen topics** (the default; the same topic and marks boxes as Unit test) or **Full paper**, pick the paper, optionally type a note for the AI, then press **Build with AI**. The usual builder makes a paper straight away; it and a larger shortlist are sent to the AI, and a few minutes later (a progress bar shows an estimate) the AI's paper replaces it (**Undo** goes back to the usual one). If the AI fails or breaks the rules twice, the usual paper stays and a message says why. **Improve my current paper with AI** does the same for a paper you already have, including one made by hand. Under **Your questions**, **Check my paper with AI** reads the paper you have and reports give-aways, overlaps and ordering problems. The **AI notes** panel lists the concerns, swaps, a reason for each question and any questions the AI could only read as a summary. **Mixed papers work too** (Balanced mix, or Chosen topics with marks from more than one paper): the AI chooses each paper's questions in turn, telling it what the earlier papers already contain, then reviews the whole test once, so a Paper 2 question that gives away a Paper 4 answer (or repeats it) is caught. Each paper keeps its own marks and section limits, and **Check my paper with AI** works on an open mixed test as well. A job that is still running survives a reload or **Log out**: it is picked up again on the next login. The website side is in `site/aibuild.js` (what is sent, how the result is read; checked by `tests/test_aibuild_site.py`) and the **AI paper builder** section of `site/app.js`. The existing auto-build buttons are unchanged and stay available to students.

The conventional builder never reads the questions, so a paper can contain one question that gives away another's answer, or two that test the same idea. This feature has the AI read them. Staff only, like Generate and Review.

1. The website builds a conventional paper as now and also sends a **shortlist** (about 2.5 times as many questions as the paper needs, still shared across the syllabus sections) as an encrypted request. This starts workflow **8. Build or check a paper with AI (staff)**.
2. The AI chooses and orders the final questions from the shortlist (`scripts/aibuild/choose.py`; for a mixed paper one call per paper, `build.choose_parts`, over a pool whose ids are written `<bank>/<id>`: `fulltext.load_mixed_pool`). **Code, not the AI, guarantees the rules**: every id must be a shortlisted question, no repeats, the number of questions or marks must be right and every syllabus section must have its share (`check.py`). If the AI's choice breaks a rule twice, the conventional paper is kept and the teacher is told.
3. A free scan (`check.py`) finds earlier answers that reappear in later questions, then the AI reviews the whole paper for give-aways, overlaps and flow (`build.py`). A flagged question is replaced by **code** from the unused shortlist (same section, rules still met, no new answer reappearing). It reviews again, at most twice in all.
4. The result (the order, a short reason for each question, any problems left, any swaps made, what is known only from a summary) is saved **encrypted** in `site/data/staff/builds/<ticket>.enc`. The workflow log shows counts and cost only, never question text.

**Check my paper** runs only the review on a paper built by hand and changes nothing.

- **The clash list** (`scripts/aibuild/clashes.py`): the AI used to find give-aways and overlaps afresh every time and forget them. Now every pair it reports is remembered in `site/data/staff/clashes.enc`, **encrypted** like the build results (this repository is public, and a record holds the ids of reserved questions). A record says which two questions, whether it is a give-away or an overlap, a short explanation, and a **status**:
  - **suggested**: the AI reported it. It is shown, and changes nothing. If separate runs report the same pair `ai_build: clash_confirm_after` times (3; 0 means the AI never confirms alone) it becomes *confirmed*.
  - **confirmed** (a teacher pressed **Real clash**): code keeps the two questions out of one paper. The AI is told in its instructions, a choice that contains both is refused (and, as for any broken rule, repaired once and then the usual paper is kept), and no swap may bring them together. **Check my paper** lists confirmed pairs found in the paper for free, marked "Known clash".
  - **dismissed** (a teacher pressed **Fine**): the AI is told the pair is fine, and any report of it is dropped by code.

  A pair is remembered by the kind and the two questions' ids, written `<paper>/<id>` so it also applies in a mixed test. If either question's text or answer is later edited, the record is **stale** and ignored until the AI reports the pair again (it then starts over as a suggestion). In the **AI notes** panel each give-away or overlap has **Real clash**, **Fine**, **Forget** and **Undo** links. They queue up, and **Save to the clash list** sends them all in one job (workflow 8 again, request kind `clashes`: no AI call, not counted in the daily limit). They reach the list in a minute or two. Only pairs of two questions are kept: ordering ("Order") problems depend on the whole paper. `ai_build: clash_max_pairs` caps the list (oldest suggestions go first).
- **What the AI reads** (`scripts/aibuild/fulltext.py`): for each question its full text, and its answer (multiple choice) or mark scheme (Paper 4 and 6). Paper 4 and 6 past papers come from `enriched.json` in each bank's data folder (workflow **2c**); AI-written structured questions store the same shape as `text_version` when released; Paper 2 uses the transcription in `tags.json`. A question known only from a short summary is flagged in the result.
- **Reserved (staff-only) questions are used** and their text is sent to the AI (`ai_build: allow_reserved` in `config.yaml`). They are still never used as writing examples.
- **Cost:** roughly 4 to 10 US cents per build (the AI call is made at normal, not batch, prices because a teacher is waiting). Limits are under `ai_build:` in `config.yaml` (calls per run, builds per day).
- **Running it by hand** (prints the result, which contains question wording, so use it only on your own computer): `python scripts/aibuild/run.py --bank physics-p4 --mode check --ids p4-1,p4-2,p4-3 --show`. Needs `CLAUDE_API_KEY` and `SITE_PASSWORD`.
- Tests: `tests/test_aibuild.py`, `tests/test_aibuild_run.py`, `tests/test_aibuild_site.py`, `tests/test_clashes.py`, `tests/test_textversion.py`.

## Things to know

- **Re-running an extraction** rebuilds that bank's images and question list but keeps its tags.
- **Public repository, public site.** The repository, the question images, the release PDFs and the site are publicly reachable. The exceptions are the encrypted staff files: the draft bank and the reserved and hidden questions.
- **Hidden questions stay in the history.** Hiding a released question encrypts it and removes its public image, but Git keeps every earlier version of the repository, so anyone determined could still find the old public copy. Treat a released question as seen by students. Reserved questions were never public, so they don't have this problem.
- **Older hidden questions** (hidden before the private store existed) are moved into encrypted storage automatically by the next run of workflow 5, or straight away by running workflow 0 again.
- **Several teachers at once** (see `PLAN-concurrency.md`). Each **Send decisions** starts its own run of workflow 5. Runs that finish at the same time save on top of each other's work (`scripts/generator/sync.py`), retrying for a few minutes if needed. Images are drawn once, before the first try, so retries are quick. The page says **Saved** as soon as the job has finished. Each job leaves an encrypted *receipt*, and when the site shows it, the page reports any decisions a colleague had made first. A decision that couldn't be applied (a broken edit, for example) goes back into the list with a note. In Review mode the page checks the site every minute, so colleagues' decisions drop out of the list. The Decisions panel says how long ago the site was updated and how many colleagues have saved recently. The **Review drafts** button shows how many of your decisions are not sent yet, and the browser warns before you close the page with unsent decisions. Several tabs share the same decisions, and only one of them asks GitHub about jobs.
- **Publishing keeps up.** A publish that has started always finishes, and only the newest waiting one is kept, so the site updates about once a minute however many people are saving. A temporary GitHub Pages error is retried twice. Every 30 minutes a quick check publishes again if the site is older than `main`. The published `version.json` says which commit the site was built from.
- **Workflow 0 refuses to run while staff jobs are queued or running** (tick *force* to override). It also stops without changing anything if another job saved while it ran: run it again.
- **Gemini free tier.** Google may use free-tier requests to improve its models.
- **Scheduled workflows** in public repositories are paused by GitHub after 60 days without any repository activity.

## Folder layout

```
config.yaml                     settings, subjects, banks and contents pages
input/                          syllabus PDFs (bank PDFs live on the release)
scripts/common.py, extract.py, tag.py, tag_claude.py
scripts/staff_setup.py          sets up the staff tools from the secrets (run by workflow 0)
scripts/generator/              AI question writing (generate.py), checks, drawing, applying decisions
scripts/aibuild/                AI paper builder: text records, checks, the AI calls, the workflow's entry point (run.py)
tests/                          tests for the generator and the Word builder (run automatically on every push)
                                (the Word test needs `npm ci --prefix tests` once; it installs docx and jsPDF)
site/                           the website (published to GitHub Pages)
  paper.js, word.js             build the PDF and the Word file (the cover-page wording is shared)
  kahoot.js, kahoot-template.xlsx   the Kahoot quiz file (which questions fit, and Kahoot's own template)
  data/manifest.json            which subjects and banks exist (generated)
  data/, images/                Physics Paper 2 (data/syllabus.json = Physics objectives)
  data/p6/, images/p6/          Physics Paper 6 (Physics Paper 4 goes in data/physics/p4/)
  data/biology/...              Biology objectives, p2/, p4/ and p6/ (images/biology/...)
  data/chemistry/...            Chemistry, the same way
  data/staff/lock.json          password check and encrypted token for the staff tools
  data/staff/drafts/            ENCRYPTED draft bank of AI questions waiting for a teacher
  data/staff/private/           ENCRYPTED reserved (staff-only) and hidden questions and their images
  data/staff/builds/            ENCRYPTED results of AI paper builds and checks (kept for 3 days)
  data/staff/clashes.enc        ENCRYPTED list of question pairs that clash, remembered between AI builds (clashes.py)
  .../generated.json            approved AI questions for a bank (images in <bank images>/gen/)
  staff.js, vault.js            the password-protected staff tools
.github/workflows/
  setup-staff.yml               0. Set up staff tools (run by hand after setting the secrets)
  extract.yml                   1. Extract questions (run by hand, choose the bank)
  tag.yml                       2. Tag questions with Gemini (hourly)
  tag-claude.yml                2b. Tag all remaining questions with Claude (paid, run by hand)
  pages.yml                     3. Publish site (automatic)
  generate.yml                  4. Generate questions (staff; started from the website)
  review.yml                    5. Apply staff decisions (started from the website)
  release-due.yml               7. Release scheduled questions (every morning)
  build-paper.yml               8. Build or check a paper with AI (staff; started from the website)
  tests.yml                     Tests
```
