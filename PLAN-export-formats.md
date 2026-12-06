# Plan: more download formats for a built paper

Status: proposal, nothing built yet. Same style as the other `PLAN-*.md` files. Before starting, check it against
whatever has changed on `main`.

## Why this is harder than it looks

Today the site has one output: a **PDF** made in the browser with jsPDF (`site/paper.js`, `build` and `buildMixed`).
That works because every question is stored as a **picture** (PNG) of the original past-paper page. The PDF builder
just lays pictures on A4 pages.

Pictures are fine for PDF but a poor starting point for editable formats. A Word file or a Moodle quiz needs real
**text**. What we have:

| Content | Real text available? |
|---|---|
| Paper 2 (multiple choice) past-paper questions | Yes, roughly. `tags.json` has a Gemini transcription of the stem and options A to D, plus the answer letter. Diagrams are only described in `[square brackets]`. |
| AI-written Paper 2 questions | Yes, exactly. `scripts/generator/` holds the stem, table and options as data before `render.py` draws the picture. |
| Paper 4 and Paper 6 past-paper questions | **No.** `tags.json` has only a 60 to 120 word *summary*, not the question. Mark schemes are pictures too. |

So the formats split into two groups, and the plan is built around that.

## The formats, grouped

### Group A: pictures in a different wrapper (works for every question, every bank)

These reuse the images and the existing layout code, so they are cheap and safe.

1. **Word (.docx)**. Each question picture is placed in a document the teacher can reorder, add notes around, or
   type extra instructions into. The question itself is still a picture (not editable text), but the cover page,
   headings, spacing and answer space are all editable. This is probably what most teachers mean by "Word version".
   - Library: [docx](https://github.com/dolanmiu/docx) (a JavaScript library that builds `.docx` files in the
     browser), loaded from a CDN (a public file host) the same way jsPDF is loaded in `site/index.html`.
2. **PowerPoint (.pptx)**, one question per slide, for projecting in class or a lesson starter. Library:
   [PptxGenJS](https://gitbrent.github.io/PptxGenJS/). Optional answer slide after each question.
3. **PNG / ZIP of images**, one picture per question (and mark scheme), so questions can be dropped into Google Slides,
   Moodle pages or a worksheet. Library: [JSZip](https://stuk.github.io/jszip/). Almost free: the images are already
   loaded by `loadImages` in `paper.js`.

### Group B: real, editable text (needs the transcriptions)

4. **Moodle XML** quiz file, for Paper 2 only. This is the most useful one for your Moodle work.
   - *Moodle XML* is Moodle's own import format for question banks (Question bank > Import > Moodle XML format). It
     can carry the stem, four options, which one is correct, marks, a category and an image.
   - Each question becomes a `<question type="multichoice">`. Diagrams go in as embedded base64 images or as a
     picture of the whole question when the text mentions a diagram.
   - Alternative: **GIFT** (a simpler text format that Moodle also imports). It is easier to write by hand but cannot
     embed images cleanly, so Moodle XML is recommended.
5. **Plain text / Markdown / CSV** of a Paper 2 paper (question, A to D, answer) for pasting into other tools such as
   Google Forms, Kahoot or Quizizz. Trivial once the text is gathered for Moodle XML.
6. **Editable Word with real text** for Paper 2 (stem and options typed out, not pictures). Same data as 4 and 5.

### Not recommended

- Converting Paper 4 and 6 pictures to text. That needs OCR (software that reads text from pictures) or an AI pass,
  it would be unreliable on diagrams, graphs and tables, and past-paper wording should stay verbatim. Keep these as
  pictures (group A).
- **SCORM / H5P** packages. Heavy to build and Moodle XML covers the same need for multiple choice.
- **Google Docs** direct export. Needs Google sign-in and an API key, which clashes with the static site. A `.docx`
  opens in Google Docs anyway.

## Design

### 1. A small shared "paper model"

Right now `build` and `buildMixed` compute the layout and draw straight into jsPDF. Add one function that returns a
plain description of the paper, with no drawing in it:

```js
PaperModel.from(questions, opts) -> {
  title, minutes, subjectName, code,
  sections: [{ letter, name, kind, questions: [{ n, id, images, ms, answer, text, options, refs }] }],
  totalMarks
}
```

Every exporter reads this model. The PDF builder keeps its own layout code unchanged at first and is moved onto the
model later, only if that is worth it. This avoids a risky rewrite of the working PDF code. Mixed tests already have
this shape (`mixedPlan`), so most of it is moving code, not writing new code.

### 2. One new file per format family

- `site/export.js`: the dispatcher plus the image-based exporters (docx, pptx, zip).
- `site/export-text.js`: Moodle XML, CSV and Markdown (text only).

Both load after `paper.js` in `site/index.html`. The existing `tests/*.mjs` pattern (Node scripts that load the site
code) can test them without a browser.

### 3. The user interface

Replace the single **Download PDF** button (`#download` in `index.html`, handler near line 940 of `site/app.js`) with
a split button: **Download PDF** stays the main click, with a small arrow that opens a menu:

- PDF (current)
- Word (.docx)
- PowerPoint (.pptx)
- Images (.zip)
- Moodle quiz (.xml), shown only for Paper 2 and mixed tests that have a Section A
- Plain text / CSV, shown only for Paper 2

Existing options carry over: cover page, answer key / mark schemes, show source references. Each option is switched
off for formats where it makes no sense (e.g. no cover page in Moodle XML), with a short tooltip saying why.

Paper 4 and Paper 6 papers simply never show the text formats. If a mixed test is open, the text formats export
Section A only and say so.

### 4. Text quality gate (for group B)

The transcriptions were written by AI for searching, not for printing, so before they are used as exam text:

- Add a **text check** at export: skip any question whose transcription does not parse into one stem plus options A to
  D, or whose answer is missing. List them in a dialog ("3 questions have no usable text; their pictures are
  included instead").
- For Moodle XML, a question the check rejects is exported as an **image-only question**: the whole question picture
  as the question text, with plain A / B / C / D answer choices. Nothing is silently dropped.
- Tag each exported text question with `source: transcription` or `source: written`, so teachers know which were
  AI-transcribed. Show a one-line warning that transcriptions should be spot-checked.
- AI-written questions use their original structured data (stem, table, options), never the transcription.

## Phases

| Phase | What | Effort | Risk |
|---|---|---|---|
| 1 | Paper model + **Images (.zip)** + download menu UI | small | low |
| 2 | **Word (.docx)** for all banks, with cover page, key and mark schemes | medium | low |
| 3 | **Moodle XML** for Paper 2 + text check + preview of what will be skipped | medium | medium (text quality) |
| 4 | **PowerPoint**, CSV / Markdown | small | low |
| 5 | Optional: Paper 4 and 6 as real text, only if a clean source exists | large | high; probably never |

Phase 1 first because it builds the menu and model that every later format needs, and is hard to get wrong. Phase 3 is
the one that matters most for Moodle, so it could be brought forward if that is the priority.

## Things to decide

1. **Is the Moodle quiz the main goal?** If yes, do phase 3 right after phase 1.
2. **Copyright.** Past papers are Cambridge material. The site is public and already serves the images, but a
   downloadable editable file makes copying easier. Worth a deliberate decision, and possibly a "for school use only"
   line added to the cover and footer of every exported format.
3. **Moodle version.** Check the school's Moodle version, because the XML import options differ slightly and the file
   should be tested by importing into your real site (or a copy) before releasing it.
4. **Image size in Word and PowerPoint.** Files with 40 or more PNGs can be large. The PNGs could be recompressed to
   JPEG in the browser (a canvas does this) if files get over about 20 MB.
5. **Offline or CDN.** The libraries load from a CDN just like jsPDF. If the school network blocks it, the files would
   need to be copied into `site/` instead.

## Testing

- Node tests that build each file from a fixed small sample paper and check it opens and has the right number of
  questions (unzip the `.docx`, `.pptx` and `.zip` and count items; validate the Moodle XML against its structure).
- A real **import into Moodle** by a person for the XML (the only dependable test).
- Add to `.github/workflows/tests.yml` so it runs on every change like the other tests.
- Update `README.md` ("Using the site") and the file list at the bottom.

## Terms used, in case any are new

- **Static site**: web pages that are just files (no server-side code). It is why everything runs in the visitor's browser.
- **CDN**: a public service that hosts popular code libraries so a page can load them from a web address.
- **Moodle XML / GIFT**: file formats Moodle can import to create quiz questions in bulk.
- **OCR**: software that reads the text out of a picture.
- **Transcription**: the AI-typed text version of a question picture, held in `tags.json`.
