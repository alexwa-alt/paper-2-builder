# Plan: Word and Kahoot downloads for a built paper

Status: proposal, nothing built yet. Same style as the other `PLAN-*.md` files. Before starting, check it against
whatever has changed on `main`.

## Scope

Two new downloads, next to the existing PDF:

1. **Word (.docx)** for every paper type (Paper 2, 4, 6 and mixed tests).
2. **Kahoot spreadsheet** for Paper 2 (multiple choice) only, ready to import into Kahoot with no editing.

Out of scope for now: Moodle, PowerPoint, image ZIPs, Google Docs and any other format.

## What the code has to work with

Today the only output is a PDF, built in the browser with jsPDF (`site/paper.js`: `build` and `buildMixed`). It works
because each question is stored as a **picture** (a PNG of the original past-paper page); the builder places pictures
on A4 pages.

- That is fine for Word: pictures can go into a `.docx` just as they go into the PDF.
- It is not enough for Kahoot, which needs **text**. Paper 2 questions have it in `tags.json` (an AI transcription of
  the stem and options A to D, plus the answer letter), and AI-written questions have their exact text in
  `scripts/generator/`. Paper 4 and 6 have only a summary, which is why Kahoot is Paper 2 only.

## Part 1: Word (.docx), all paper types

**What the teacher gets:** the same paper as the PDF (cover page, questions in order, answer key or mark schemes,
mixed-test section headings), but in a file they can edit: change the title, add instructions, delete or move
questions, leave extra writing space.

**What stays a picture:** the questions themselves and the mark schemes. They are images, so the teacher can move or
delete them but not retype the wording. Everything around them (cover page, headings, answer grid, answer key
letters for Paper 2) is real, editable Word text.

**Approach**
- Use the [docx](https://github.com/dolanmiu/docx) JavaScript library (builds `.docx` files in the browser, no
  server needed). Load it from a CDN (a public file host) in `site/index.html`, the way jsPDF is loaded now.
- Reuse the existing layout decisions from `paper.js` rather than redoing them: the cover page content (including the
  mixed-test cover with its marks grid), the "Section A: ..." headings, the answer key and mark-scheme ordering. To
  avoid duplicating that logic, first pull it into a small **paper model**: a plain description of the paper (title,
  time, sections, questions with images, answers, mark-scheme images) that holds no drawing code. The PDF builder
  keeps its own layout and is left alone; only Word reads the model at first.
- Images: size each picture from the `w_mm` / `h_mm` the data already stores, so they match the PDF scale. Paper 4
  and 6 keep "every question starts on a new page" with a page break before each one.
- All the existing options carry over: cover page, answer key / mark schemes, source references.
- File name follows the PDF's (`save()` already builds a slug from the title).

**Known trade-offs**
- Files get large: 40 or more PNGs can reach tens of megabytes. If a Word file goes over about 20 MB, recompress the
  pictures to JPEG in the browser (a canvas can do this) for Word only.
- Page breaks will not match the PDF exactly, because Word lays pages out itself.
- Tested by opening in real Word and in Google Docs, not only by checking the file is valid.

## Part 2: Kahoot spreadsheet, Paper 2 only

### What Kahoot actually accepts

Kahoot imports questions from an **Excel `.xlsx` file in its own template**, not from CSV, and a home-made layout "will
likely not upload properly" (see sources below). So a bare CSV cannot be passed straight in. The plan is therefore to
produce the **.xlsx file** and treat it as "the CSV that goes straight to Kahoot".

Template rules found (these must be re-checked against the template Kahoot offers today, because the published
numbers disagree with each other):

| Field | Rule |
|---|---|
| Question | text only; limit stated as 95 characters in the template, 120 on the creation page |
| Answers 1 to 4 | text only; about 60 characters each; at least one correct answer and at most four answers |
| Correct answer | the number (1 to 4) of the right answer |
| Time limit | one of Kahoot's fixed values (5, 10, 20, 30, 60, 90, 120, 240 seconds); anything else becomes 20 |
| Question types | standard multiple choice only |
| Images | **not supported** by the import |
| File | under 1 MB |

### What this means for IGCSE questions

Many Paper 2 questions will not fit as they are:

- **Diagram, graph and circuit questions** need the picture, which Kahoot's import cannot carry. These cannot be
  exported as they stand.
- **Long stems or options** (calculations, data tables, "which row shows...") will exceed the character limits.

**Decision: skip, never cut.** Truncating a physics question makes it wrong or unanswerable, so a question that does
not fit is left out of the file, not shortened. The download then shows a short report before saving:

> 31 of 40 questions exported. Left out: 4 need a diagram (Q3, 8, 19, 22); 5 are too long for Kahoot (Q6, 11, ...).
> [Download anyway] [Cancel]

The question numbers match the paper, so the teacher can swap those questions for others and download again.

### Approach
- Read the stem, options and answer from the question's transcription (`tag.text`, `answer`). For AI-written
  questions use their original structured text (stem, table, options) instead of the transcription.
- A **fit check** runs per question: parses into one stem plus options A to D, has an answer letter, is within the
  limits, and the transcription does not contain a `[diagram ...]` or `[graph ...]` or similar note. A question
  failing any of these is skipped and counted in the report.
- Time limit: one box in the download dialog (default 30 seconds, a valid Kahoot value).
- Build the `.xlsx` in the browser with [SheetJS](https://sheetjs.com/) (a library that writes Excel files), copying
  the **exact sheet layout of Kahoot's current official template** (header rows, column order). A copy of that
  template should be saved in the repo as a reference file and used by the test.
- Mixed tests: only Section A is exported, and the dialog says so.
- Text is cleaned for display: `^` superscripts from the transcription become Unicode superscripts where possible
  (m/s² instead of m/s^2), since Kahoot has no formatting.
- Label the dialog: "Wording was typed by AI from the exam picture; check it before using in class." The
  transcriptions were written for searching, so a spot-check matters.

### If a plain CSV is still wanted
The same rows can be offered as a `.csv` for pasting into other tools. It costs almost nothing once the rows exist,
but Kahoot will not take it. Left out unless you ask.

## The download button

Replace the single **Download PDF** button (`#download` in `site/index.html`, handler near line 940 of
`site/app.js`) with a split button: **Download PDF** stays the main click and a small arrow opens a menu with
**Word (.docx)** and, for Paper 2 only, **Kahoot spreadsheet (.xlsx)**. The Kahoot option opens the short report
dialog above. Cover-page and key options are ignored for Kahoot, with a tooltip saying so.

## Phases

| Phase | What | Effort | Risk |
|---|---|---|---|
| 1 | Download menu, paper model, Word for Paper 2 | medium | low |
| 2 | Word for Paper 4, 6 and mixed tests, large-file handling | medium | low |
| 3 | Kahoot: fit check, report dialog, `.xlsx` from the official layout | medium | medium (text quality, limits) |

## Things to decide

1. **Copyright.** Past papers are Cambridge material. Editable Word files and Kahoot quizzes make copying easier than
   a PDF. Should exports carry a "for school use only" line (cover and footer of the Word file)?
2. **How many Paper 2 questions can go to Kahoot?** Unknown until the fit check is run on the real data. A quick
   script over `site/data/tags.json` before building would say what share of the bank fits. This tells us whether
   Kahoot is worth the effort or needs a "needs a diagram" workaround.
3. **CSV as well as `.xlsx`?** See above.
4. **Offline or CDN.** The libraries load from a CDN like jsPDF. If the school network blocks it, they would need to
   be copied into `site/`.

## Testing

- Node tests (the existing `tests/*.mjs` pattern) that build a Word file and a Kahoot file from a small fixed sample
  paper. For Word: unzip it and check the number of images and headings. For Kahoot: read the `.xlsx` back and check
  columns, correct-answer numbers and that skipped questions are absent.
- Manual: open the Word file in Word and Google Docs; import the Kahoot file into a real Kahoot account.
- Add both to `.github/workflows/tests.yml`; update `README.md` ("Using the site").

## Terms

- **Paper model**: a plain description of the paper (what is in it and in what order), separate from how it is drawn.
- **CDN**: a public service that hosts popular code libraries so a page can load them from a web address.
- **`.xlsx`**: the Excel spreadsheet file format. Unlike CSV, it holds a defined layout (sheets, columns).
- **Transcription**: the AI-typed text version of a question picture, stored in `tags.json`.

## Sources for the Kahoot rules

- [How to import questions from a spreadsheet to your kahoot (Kahoot help)](https://support.kahoot.com/hc/articles/115002812547)
- [Import kahoot from spreadsheet (Kahoot blog)](https://kahoot.com/blog/2018/08/23/import-kahoot-from-spreadsheet/)
- [Kahoot spreadsheet format (Formswrite)](https://formswrite.com/formats/kahoot-spreadsheet)
