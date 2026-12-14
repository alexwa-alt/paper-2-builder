/* Builds an exam-style A4 PDF from the chosen questions (runs in the browser).
   Paper 2 (mcq): questions flow down the page, answer key at the end.
   Paper 4 and 6 (structured): each question starts on a new page and keeps its
   original page breaks; mark schemes can be added at the end.
   Mixed tests (buildMixed): Section A multiple choice, then structured sections, numbered
   continuously, with one cover, then the answer key and mark schemes. */
window.PaperPDF = (() => {
  "use strict";

  const PW = 210, PH = 297;           // A4 in mm
  const ML = 18, MR = 18, MT = 18, MB = 22;
  const NUMW = 13;                    // column for the question number
  const GAP = 9;                      // space between Paper 2 questions
  const REF_H = 3.5;                  // extra space when printing references
  const MAX_W = PW - ML - MR - NUMW;
  const KEY_ROW = 6.5, KEY_TOP = 42;
  const MS_TOP = 32, MS_HEAD = 7, MS_GAP = 8;
  const SEC_HEAD = 15;                // space for a section heading at the top of a section's first page

  // ------------------------------------------------------------ helpers
  function pagesOf(q) { return q.pages || [{ image: q.image, w_mm: q.w_mm, h_mm: q.h_mm }]; }

  function totalMarks(questions, kind) {
    if (kind === "mcq") return questions.length;
    if (!questions.length || questions.some((q) => !q.tag?.marks)) return null;
    return questions.reduce((a, q) => a + q.tag.marks, 0);
  }

  function fit(p, maxW = MAX_W, maxH = PH - MT - MB) {
    let w = p.w_mm, h = p.h_mm;
    if (w > maxW) { h *= maxW / w; w = maxW; }
    if (h > maxH) { w *= maxH / h; h = maxH; }
    return { w, h };
  }

  // ------------------------------------------------------------ shuffled copy ("Version B")
  /* A copy of the multiple-choice questions in a different order, so a student who has memorised the answer string
     of one paper ("ABDCAAD") cannot use it on the other. It tries many random orders and keeps the best: first no
     question may stay in its own position, then as few positions as possible may keep the same answer letter as the
     original. Questions without a recorded answer are ignored when comparing letters. rng is for tests.
     safe(q): true for a question whose options will be shuffled too (see mcqtext.js); its answer letter will be
     changed to a different one, so it can't match and isn't counted. */
  function shuffleOrder(questions, rng = Math.random, tries = 2000, safe = () => false, earlier = [questions]) {
    const n = questions.length;
    if (n < 2) return questions.slice();
    let best = null, bestScore = Infinity;
    for (let t = 0; t < tries && bestScore > 0; t++) {
      const order = questions.map((_, i) => i);
      for (let i = n - 1; i > 0; i--) {
        const j = Math.floor(rng() * (i + 1));
        [order[i], order[j]] = [order[j], order[i]];
      }
      // `earlier`: the orders already used by other versions (the original included). A question may not sit at the
      // same number as in any of them (heavy penalty); an answer letter matching at the same number costs a little.
      let score = 0;
      order.forEach((from, pos) => {
        earlier.forEach((e) => {
          if (e[pos].id === questions[from].id) score += 1000;
          else if (!safe(questions[from]) && questions[from].answer && questions[from].answer === e[pos].answer) score += 1;
        });
      });
      if (score < bestScore) { best = order; bestScore = score; }
    }
    return best.map((i) => questions[i]);
  }

  // The test's sections with every multiple-choice section shuffled; other sections are copied as they are.
  const shuffleSections = (sections, rng) =>
    sections.map((s) => (s.kind === "mcq" ? { ...s, questions: shuffleOrder(s.questions, rng) } : s));

  // ------------------------------------------------------------ several versions (A, B, C, D)
  const MAX_VERSIONS = 4;                                          // the original plus up to 3 alternatives
  const versionName = (i) => `Version ${String.fromCharCode(65 + i)}`;
  // How many versions an export makes: opts.versions (2-4), or 2 for the older "shuffled copy" tick box, else 1.
  const versionCount = (opts) => Math.max(1, Math.min(MAX_VERSIONS, Math.floor(opts.versions || (opts.shuffle ? 2 : 1))));

  /* A small seeded random-number generator (mulberry32). With the same seed it gives the same shuffles, so the
     versions shown on screen are exactly the ones printed, and a test can be printed again later. */
  function seededRng(seed) {
    let a = (seed >>> 0) || 1;
    return () => {
      a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  /* The test as `count` versions: the sections as built, then count-1 shuffles. Returns an array of section lists
     (index 0 is the original). Each version puts every question at a number no other version uses, and keeps
     answer letters apart where it can. Multiple-choice sections are always shuffled; the others only when
     opts.shuffleStructured is set (their mark schemes then have to be printed once per version, because the
     question numbers differ). If opts.retypeset is given (mcqtext.js), multiple-choice questions with a checked
     text version also have their A-D options shuffled, avoiding the letters used by every earlier version. */
  const isMethodQ = (q) => !!(q && q.method === true && q.tag && q.tag.marks);
  const keepsLast = (s) => s.kind !== "mcq" && s.questions.length > 1 && isMethodQ(s.questions[s.questions.length - 1]);
  async function makeVersions(sections, count, opts = {}) {
    const rt = opts.retypeset;
    const all = [sections];
    for (let v = 1; v < count; v++) {
      const out = [];
      for (let si = 0; si < sections.length; si++) {
        const s = sections[si];
        const mcq = s.kind === "mcq";
        if (!mcq && !opts.shuffleStructured) { out.push(s); continue; }
        // Questions the teacher fixed ("bank:id" in opts.pinned) stay at their number, unchanged, in every version;
        // the rest are shuffled among the other numbers.
        // A "write a method" question that ends a section stays last in every version (it may still be swapped for another
        // method question or rewritten, but it does not move): that is how end-of-unit tests are laid out.
        const tail = keepsLast(s) ? s.questions.length - 1 : -1;
        const idx = s.questions.map((q, i) => i).filter((i) => i !== tail && !(opts.pinned && opts.pinned.has(`${s.bank || ""}:${s.questions[i].id}`)));
        const variants = !!opts.variantFor || !!opts.swapFor;
        if (idx.length < 2 && !variants) { out.push(s); continue; }
        const pick = (qs) => idx.map((i) => qs[i]);
        const earlier = all.map((secs) => pick(secs[si].questions));
        let sub = opts.keepOrder || idx.length < 2 ? pick(s.questions) : shuffleOrder(pick(s.questions), opts.random, 2000, mcq && rt ? rt.safe : undefined, earlier);
        // An AI variant (opts.variantFor(question, version, section) -> {id, kind, stem, options, answer} or null) replaces the
        // question's wording; the typesetter then draws it. opts.keepOrder leaves every question at its number.
        // A structured variant arrives as drawn pages: {id, kind, pages: [{image, w_mm, h_mm}], ms: [...]} (images may be .enc paths).
        const adapt = (q) => {
          // A real question from the same bank swapped in (opts.swapFor(question, version, section) -> question or null),
          // e.g. another "write a method" practical question; q.swap.from is the id of the question it replaced.
          const sw = opts.swapFor ? opts.swapFor(q, v, s) : null;
          if (sw) return { ...sw, swap: { from: q.id } };
          if (!opts.variantFor) return q;
          const w = opts.variantFor(q, v, s);
          if (!w) return q;
          const tag = { id: w.id, kind: w.kind };
          if (w.pages) return { ...q, pages: w.pages, ms: w.ms || [], ms_status: "ok", variant: tag };
          if (!rt) throw new Error("AI variants of multiple-choice questions need the text typesetter (opts.retypeset)");
          return { ...q, answer: w.answer, textRec: { stem: w.stem, options: w.options }, variant: tag };
        };
        if (variants) sub = sub.map(adapt);
        if (mcq && rt) sub = await rt.apply(sub, sub.map((_, k) => earlier.map((e) => e[k].answer || "").join("")));
        const qs = s.questions.slice();
        idx.forEach((i, k) => { qs[i] = sub[k]; });
        if (tail >= 0 && variants) qs[tail] = adapt(s.questions[tail]);
        out.push({ ...s, questions: qs });
      }
      all.push(out);
    }
    return all;
  }

  // Version B only (the older "shuffled copy" option).
  async function makeVersionB(sections, opts) { return (await makeVersions(sections, 2, opts))[1]; }

  // keepOrder (only AI variants differ, nothing moves): any test will do.
  const canShuffle = (sections, structuredToo = false, keepOrder = false) =>
    keepOrder || sections.some((s) => (s.kind === "mcq" || structuredToo) && s.questions.length > 1);

  // ------------------------------------------------------------ layout
  // startN: number of the first question; head: space kept at the top of the first page (section heading).
  function layoutMCQ(questions, withRefs, startN = 1, head = 0) {
    const pages = [];
    let page = [], y = MT + head;
    questions.forEach((q, i) => {
      const { w, h } = fit(pagesOf(q)[0]);
      const need = h + (withRefs ? REF_H : 0);
      if (page.length && y + need > PH - MB) {
        pages.push(page);
        page = [];
        y = MT;
      }
      page.push({ q, n: startN + i, first: true, img: pagesOf(q)[0],
                  x: ML + NUMW, y: y + (withRefs ? REF_H : 0), w, h });
      y += need + GAP;
    });
    if (page.length) pages.push(page);
    return pages;
  }

  function layoutStructured(questions, withRefs, startN = 1, head = 0) {
    const pages = [];
    questions.forEach((q, i) => {
      pagesOf(q).forEach((img, k) => {
        const top = MT + (withRefs ? REF_H : 0) + (pages.length === 0 ? head : 0);
        const { w, h } = fit(img, MAX_W, PH - top - MB);
        pages.push([{ q, n: startN + i, first: k === 0, img, x: ML + NUMW, y: top, w, h }]);
      });
    });
    return pages;
  }

  function layout(questions, kind, withRefs, startN = 1, head = 0) {
    return kind === "mcq" ? layoutMCQ(questions, withRefs, startN, head)
      : layoutStructured(questions, withRefs, startN, head);
  }

  function keyLayout(n) {
    const rows = Math.floor((PH - MB - KEY_TOP) / KEY_ROW);
    return { rows, perPage: rows * 2, pages: Math.ceil(n / (rows * 2)) };
  }

  /* Mark schemes flow one after another; each image stays whole. */
  function msLayout(questions, startN = 1) {
    const pages = [];
    let page = [], y = MS_TOP;
    const newPage = () => { pages.push(page); page = []; y = MT; };
    questions.forEach((q, i) => {
      const imgs = q.ms || [];
      const firstH = imgs.length ? fit(imgs[0], PW - ML - MR).h : 6;
      if (page.length && y + MS_HEAD + firstH > PH - MB) newPage();
      page.push({ kind: "head", q, n: startN + i, y });
      y += MS_HEAD;
      if (!imgs.length) {
        page.push({ kind: "none", q, y });
        y += 6;
      }
      imgs.forEach((img) => {
        const { w, h } = fit(img, PW - ML - MR, PH - MT - MB);
        if (y + h > PH - MB) newPage();
        page.push({ kind: "img", img, x: ML, y, w, h });
        y += h + 3;
      });
      y += MS_GAP;
    });
    if (page.length) pages.push(page);
    return pages;
  }

  function estimatePages(questions, kind) {
    return layout(questions, kind, false).length;
  }

  // ------------------------------------------------------------ drawing
  async function toDataURL(url) {
    // Reserved questions' images are encrypted: the staff vault decrypts them into blob: URLs first.
    if (url.endsWith(".enc") && window.Vault) url = await window.Vault.imageURL(url);
    return fetch(url).then((r) => {
      if (!r.ok) throw new Error(`could not load ${url}`);
      return r.blob();
    }).then((blob) => new Promise((resolve, reject) => {
      const fr = new FileReader();
      fr.onload = () => resolve(fr.result);
      fr.onerror = () => reject(new Error(`could not read ${url}`));
      fr.readAsDataURL(blob);
    }));
  }

  function refOf(q) { return q.generated ? "AI-written" : `${q.refs[0].paper} Q${q.refs[0].q}`; }

  function footer(doc, label, turnOver, tag) {
    doc.setFont("helvetica", "normal");
    doc.setFontSize(9);
    doc.setTextColor(0);
    doc.text(label, PW / 2, PH - 10, { align: "center" });
    if (tag) doc.text(tag, ML, PH - 10);
    if (turnOver) {
      doc.setFont("helvetica", "bold");
      doc.text("[Turn over", PW - MR, PH - 10, { align: "right" });
    }
  }

  /* The wording on the cover page, shared by the PDF and the Word file so they cannot drift apart.
     p = { mixed, n: number of questions, total: marks of a mixed test (or null),
           secs: [{ letter, kind: "mcq" | "structured", marks }] }.  A single paper has one entry in secs. */
  function coverBlocks(opts, p) {
    const physics = (opts.subject || "physics") === "physics";
    const gravity = physics ? ["Take the weight of 1.0 kg to be 9.8 N (acceleration of free fall = 9.8 m/s²)."] : [];
    const n = p.n;
    if (!p.mixed) {
      const s = p.secs[0];
      const count = `There ${n === 1 ? "is one question" : `are ${n} questions`} on this paper. Answer all questions.`;
      if (s.kind === "mcq") {
        return {
          instructions: [
            count,
            "For each question there are four possible answers, A, B, C and D. Choose the one you consider correct and write its letter clearly next to the question number.",
            "Use a black or dark blue pen. You may use a calculator.",
            ...gravity,
          ],
          information: [
            `Each correct answer scores one mark. The total mark for this paper is ${n}.`,
            "Any rough working should be done on this paper.",
          ],
        };
      }
      return {
        instructions: [
          count,
          "Write your answers in the spaces provided on the question paper.",
          "Use a black or dark blue pen. You may use an HB pencil for any diagrams or graphs.",
          "You may use a calculator. You should show all your working and use appropriate units.",
        ],
        information: [
          ...(s.marks ? [`The total mark for this paper is ${s.marks}.`] : []),
          "The number of marks for each question or part question is shown in brackets [ ].",
        ],
      };
    }
    const secs = p.secs;
    const mcq = secs.filter((s) => s.kind === "mcq");
    const structured = secs.filter((s) => s.kind !== "mcq");
    const names = (list) => list.map((s) => s.letter).join(list.length === 2 ? " and " : ", ");
    return {
      instructions: [
        `There ${n === 1 ? "is one question" : `are ${n} questions`} in ${secs.length} section${secs.length === 1 ? "" : "s"}. Answer all questions.`,
        ...mcq.map((s) => `Section ${s.letter}: for each question there are four possible answers, A, B, C and D. ` +
          "Choose the one you consider correct and write its letter clearly next to the question number."),
        ...(structured.length ? [`Section${structured.length === 1 ? "" : "s"} ${names(structured)}: write your answers in the spaces provided. ` +
          "Show all your working and use appropriate units."] : []),
        "Use a black or dark blue pen. You may use an HB pencil for any diagrams or graphs. You may use a calculator.",
        ...gravity,
      ],
      information: [
        ...(p.total ? [`The total mark for this test is ${p.total}: ` +
          secs.map((s) => `Section ${s.letter} ${s.marks}`).join(", ") + "."] : []),
        ...(mcq.length ? ["Each correct multiple-choice answer scores one mark."] : []),
        ...(structured.length ? ["The number of marks for each question or part question is shown in brackets [ ]."] : []),
      ],
    };
  }

  // The time line on the cover, for the PDF and the Word file alike.
  const timeAllowed = (opts) => `Time allowed: ${opts.minutes} minutes`;

  function drawCover(doc, opts, questions, totalPages, tag) {
    const n = questions.length;
    const mcq = opts.kind === "mcq";
    const marks = totalMarks(questions, opts.kind);
    let y = 32;
    doc.setTextColor(0);
    doc.setFont("helvetica", "normal");
    doc.setFontSize(11);
    doc.text(`Cambridge IGCSE ${opts.subjectName || "Physics"} ${opts.code || "0625"}`, ML, y);
    doc.text(opts.paperName || (mcq ? "Multiple choice" : "Alternative to practical"), PW - MR, y, { align: "right" });
    y += 4;
    doc.setLineWidth(0.6);
    doc.line(ML, y, PW - MR, y);

    y += 16;
    doc.setFont("helvetica", "bold");
    doc.setFontSize(20);
    const titleLines = doc.splitTextToSize(opts.title, PW - ML - MR);
    doc.text(titleLines, ML, y);
    y += titleLines.length * 8 + 10;

    doc.setFontSize(10);
    doc.setLineWidth(0.3);
    const box = (label, lx, bx, by, bw) => {
      doc.setFont("helvetica", "bold");
      doc.text(label, lx, by + 6);
      doc.rect(bx, by, bw, 9);
    };
    box("Name", ML, ML + 16, y, PW - MR - ML - 16);
    box("Class", ML, ML + 16, y + 14, 60);
    box("Date", ML + 84, ML + 96, y + 14, PW - MR - ML - 96);
    y += 38;

    doc.setFont("helvetica", "bold");
    doc.setFontSize(12);
    doc.text(timeAllowed(opts), ML, y);
    y += 14;

    const block = (heading, items) => {
      doc.setFont("helvetica", "bold");
      doc.setFontSize(11);
      doc.text(heading, ML, y);
      y += 6.5;
      doc.setFont("helvetica", "normal");
      doc.setFontSize(10.5);
      items.forEach((t) => {
        const lines = doc.splitTextToSize(t, PW - ML - MR - 6);
        doc.text("•", ML + 1, y);
        doc.text(lines, ML + 6, y);
        y += lines.length * 5 + 2;
      });
      y += 6;
    };
    const words = coverBlocks(opts, { n, secs: [{ kind: opts.kind, marks }] });
    block("Instructions", words.instructions);
    block("Information", words.information);

    if (mcq) {
      const cols = 10, cellW = (PW - ML - MR) / cols, cellH = 9;
      const rows = Math.ceil(n / cols);
      if (y + rows * cellH * 2 + 12 < PH - MB) {
        doc.setFont("helvetica", "bold");
        doc.setFontSize(11);
        doc.text("Your answers", ML, y);
        y += 4;
        doc.setFontSize(9);
        for (let i = 0; i < n; i++) {
          const cx = ML + (i % cols) * cellW, cy = y + Math.floor(i / cols) * cellH * 2;
          doc.setFillColor(235, 235, 235);
          doc.rect(cx, cy, cellW, cellH * 0.8, "FD");
          doc.setFont("helvetica", "bold");
          doc.text(String(i + 1), cx + cellW / 2, cy + cellH * 0.55, { align: "center" });
          doc.rect(cx, cy + cellH * 0.8, cellW, cellH * 1.2);
        }
      }
    } else if (marks) {
      // marking grid: one row per question
      doc.setFont("helvetica", "bold");
      doc.setFontSize(11);
      doc.text("For the marker", ML, y);
      y += 4;
      doc.setFontSize(9.5);
      const cw = 22, ch = 7;
      const cells = [["Question", "Marks"], ...questions.map((q, i) => [String(i + 1), `/ ${q.tag.marks}`]), ["Total", `/ ${marks}`]];
      if (y + ch * 2 < PH - MB) {
        cells.forEach(([a, b], i) => {
          const cx = ML + i * cw;
          if (cx + cw > PW - MR) return;
          doc.setFont("helvetica", i === 0 ? "bold" : "normal");
          doc.rect(cx, y, cw, ch);
          doc.rect(cx, y + ch, cw, ch * 1.4);
          doc.text(a, cx + cw / 2, y + 4.8, { align: "center" });
          doc.text(b, cx + cw - 1.5, y + ch * 2.2, { align: "right" });
        });
      }
    }

    doc.setFont("helvetica", "normal");
    doc.setFontSize(9);
    doc.text(`This document has ${totalPages} page${totalPages === 1 ? "" : "s"}.`, ML, PH - 14);
    footer(doc, "", true, tag);
  }

  function drawKey(doc, opts, questions, startPage, startN = 1, heading = "Answer key") {
    const { rows, perPage } = keyLayout(questions.length);
    const colW = (PW - ML - MR - 10) / 2;
    for (let p = 0; p * perPage < questions.length; p++) {
      doc.addPage();
      doc.setTextColor(0);
      doc.setFont("helvetica", "bold");
      doc.setFontSize(16);
      doc.text(heading, ML, 26);
      doc.setFont("helvetica", "normal");
      doc.setFontSize(10);
      doc.text(opts.title, ML, 33);
      for (let c = 0; c < 2; c++) {
        const x = ML + c * (colW + 10);
        const chunk = questions.slice(p * perPage + c * rows, p * perPage + (c + 1) * rows);
        if (!chunk.length) continue;
        doc.setFont("helvetica", "bold");
        doc.setFontSize(9.5);
        doc.text("Q", x, KEY_TOP - 2);
        doc.text("Answer", x + 12, KEY_TOP - 2);
        doc.text("Source", x + 30, KEY_TOP - 2);
        doc.setLineWidth(0.3);
        doc.line(x, KEY_TOP, x + colW, KEY_TOP);
        chunk.forEach((q, i) => {
          const n = startN + p * perPage + c * rows + i;
          const y = KEY_TOP + (i + 1) * KEY_ROW - 1.8;
          doc.setFont("helvetica", "bold");
          doc.text(String(n), x, y);
          doc.text(q.answer || "?", x + 16, y);
          doc.setFont("helvetica", "normal");
          doc.text(refOf(q), x + 30, y);
          doc.setDrawColor(220);
          doc.line(x, y + 1.8, x + colW, y + 1.8);
          doc.setDrawColor(0);
        });
      }
      footer(doc, String(startPage + p), false);
    }
  }

  function drawMarkSchemes(doc, opts, pages, images, startPage, heading = "Mark schemes") {
    pages.forEach((page, pi) => {
      doc.addPage();
      doc.setTextColor(0);
      if (pi === 0) {
        doc.setFont("helvetica", "bold");
        doc.setFontSize(16);
        doc.text(heading, ML, 22);
        doc.setFont("helvetica", "normal");
        doc.setFontSize(10);
        doc.text(opts.title, ML, 28);
      }
      page.forEach((it) => {
        if (it.kind === "head") {
          doc.setFont("helvetica", "bold");
          doc.setFontSize(11);
          doc.text(`Question ${it.n}`, ML, it.y + 4.5);
          doc.setFont("helvetica", "normal");
          doc.setFontSize(9);
          doc.setTextColor(110);
          doc.text(refOf(it.q), ML + 24, it.y + 4.5);
          doc.setTextColor(0);
        } else if (it.kind === "none") {
          doc.setFont("helvetica", "italic");
          doc.setFontSize(10);
          doc.text(it.q.ms_status === "not_applicable"
            ? "No mark scheme is published for this question."
            : "No mark scheme was found for this question.", ML, it.y + 4);
        } else {
          doc.addImage(images.get(it.img.image), "PNG", it.x, it.y, it.w, it.h, it.img.image, "FAST");
        }
      });
      footer(doc, String(startPage + pi), false);
    });
  }

  // ------------------------------------------------------------ build
  // A mark-scheme-only file starts from jsPDF's blank first page, which is dropped once the key pages are drawn.
  function finishMarkOnly(doc, opts) {
    if (!opts.markOnly) return;
    if (doc.getNumberOfPages() < 2) throw new Error("there is no mark scheme to download for this paper");
    doc.deletePage(1);
  }

  async function build(questions, opts) {
    if (!window.jspdf) throw new Error("the PDF library didn't load - check your connection");
    const { jsPDF } = window.jspdf;
    if (opts.markOnly) opts.key = true;
    const mcq = opts.kind === "mcq";
    const count = versionCount(opts);
    const shuffle = count > 1 && (mcq || !!opts.shuffleStructured);
    if (shuffle && questions.length < 2 && !opts.keepOrder) throw new Error("a shuffled copy needs at least two questions");
    // Version A is the paper as built; the others (if asked for) have the same questions in other orders.
    const versions = shuffle
      ? (await makeVersions([{ kind: opts.kind, bank: opts.bank, questions }], count, opts)).map((secs, i) => ({ name: versionName(i), qs: secs[0].questions }))
      : [{ name: "", qs: questions }];
    versions.forEach((v) => { v.pages = layout(v.qs, opts.kind, opts.refs); });
    // Mark schemes are numbered by question, so shuffled structured papers need one set per version.
    const msPerVersion = shuffle && !mcq;
    if (msPerVersion) versions.forEach((v) => { v.msPages = opts.key ? msLayout(v.qs) : []; });
    const msPages = !mcq && opts.key && !msPerVersion ? msLayout(questions) : [];
    const msTotal = msPerVersion ? versions.reduce((a, v) => a + v.msPages.length, 0) : msPages.length;
    const keyPages = mcq && opts.key ? keyLayout(questions.length).pages * versions.length : 0;
    const total = versions.reduce((a, v) => a + (opts.cover ? 1 : 0) + v.pages.length, 0) + keyPages + msTotal;

    const urls = new Set();
    if (!opts.markOnly) versions.forEach((v) => v.qs.forEach((q) => pagesOf(q).forEach((p) => urls.add(p.image))));
    if (msTotal) versions.forEach((v) => v.qs.forEach((q) => (q.ms || []).forEach((p) => urls.add(p.image))));   // a variant has its own mark scheme
    const images = await loadImages(urls);

    const doc = new jsPDF({ unit: "mm", format: "a4", compress: true });
    opts.doc = doc;
    doc.setProperties({ title: opts.title, creator: "IGCSE question bank" });
    let first = true;
    let pageNo = 1;
    // opts.markOnly: just the answer key / mark schemes, with no cover or question pages.
    (opts.markOnly ? [] : versions).forEach((v, vi) => {
      const vOpts = v.name ? { ...opts, title: `${opts.title} (${v.name})` } : opts;
      if (opts.cover) {
        if (!first) doc.addPage();
        drawCover(doc, vOpts, v.qs, total, v.name);
        first = false;
        pageNo++;
      }
      v.pages.forEach((page, pi) => {
        if (!first) doc.addPage();
        first = false;
        drawItems(doc, opts, page, images);
        footer(doc, String(pageNo), pi < v.pages.length - 1 || vi < versions.length - 1, v.name);
        pageNo++;
      });
    });
    if (keyPages) {
      versions.forEach((v) => {
        drawKey(doc, opts, v.qs, pageNo, 1, v.name ? `Answer key: ${v.name}` : "Answer key");
        pageNo += keyLayout(v.qs.length).pages;
      });
    }
    if (msPerVersion) {
      versions.forEach((v) => {
        if (!v.msPages.length) return;
        drawMarkSchemes(doc, opts, v.msPages, images, pageNo, `Mark schemes: ${v.name}`);
        pageNo += v.msPages.length;
      });
    } else if (msPages.length) drawMarkSchemes(doc, opts, msPages, images, pageNo);
    finishMarkOnly(doc, opts);
    save(doc, opts);
  }

  function drawItems(doc, opts, page, images) {
    page.forEach((it) => {
      doc.setTextColor(0);
      if (it.first) {
        doc.setFont("helvetica", "bold");
        doc.setFontSize(11);
        doc.text(String(it.n), ML, it.y + 4);
        if (opts.refs) {
          doc.setFont("helvetica", "normal");
          doc.setFontSize(7.5);
          doc.setTextColor(120);
          doc.text(refOf(it.q), it.x, it.y - 1.2);
          doc.setTextColor(0);
        }
      }
      doc.addImage(images.get(it.img.image), "PNG", it.x, it.y, it.w, it.h, it.img.image, "FAST");
    });
  }

  function save(doc, opts) {
    const slug = (opts.title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "paper") + (opts.fileTag ? `-${opts.fileTag}` : "");
    if (opts.returnDoc) return;                     // tests: leave the document in opts.doc
    doc.save(`${slug}.pdf`);
  }

  async function loadImages(urls) {
    const list = [...urls];
    const data = await Promise.all(list.map(toDataURL));
    return new Map(list.map((u, i) => [u, data[i]]));
  }

  // ------------------------------------------------------------ mixed tests
  // sections: [{kind: "mcq" | "structured", name: "Multiple choice", questions}] in paper order (multiple choice
  // first). Questions are numbered 1, 2, 3… straight through.
  const sectionMarks = (s) => totalMarks(s.questions, s.kind);
  const letters = (n) => String.fromCharCode(65 + n);

  function mixedPlan(sections, opts) {
    let n = 1;
    const laid = sections.filter((s) => s.questions.length).map((s, i) => {
      const start = n;
      n += s.questions.length;
      return { ...s, letter: letters(i), start, pages: layout(s.questions, s.kind, opts.refs, start, SEC_HEAD) };
    });
    const mcq = laid.filter((s) => s.kind === "mcq");
    const structured = laid.filter((s) => s.kind !== "mcq");
    const msQs = structured.flatMap((s) => s.questions);
    const msPages = opts.key && msQs.length ? msLayout(msQs, structured[0].start) : [];
    const keyPages = opts.key ? mcq.reduce((a, s) => a + keyLayout(s.questions.length).pages, 0) : 0;
    const qPages = laid.reduce((a, s) => a + s.pages.length, 0);
    return { laid, mcq, msQs, msPages, keyPages, qPages, total: (opts.cover ? 1 : 0) + qPages + keyPages + msPages.length };
  }

  function estimateMixedPages(sections) {
    return mixedPlan(sections, { refs: false, key: false, cover: false }).qPages;
  }

  function drawSectionHead(doc, s) {
    const marks = sectionMarks(s);
    doc.setTextColor(0);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(13);
    doc.text(`Section ${s.letter}: ${s.name}`, ML, MT + 4);
    if (marks) {
      doc.setFontSize(10);
      doc.text(`${marks} mark${marks === 1 ? "" : "s"}`, PW - MR, MT + 4, { align: "right" });
    }
    doc.setFont("helvetica", "normal");
    doc.setFontSize(9.5);
    const last = s.start + s.questions.length - 1;
    const which = last > s.start ? `questions ${s.start} to ${last}` : `question ${s.start}`;
    doc.text(s.kind === "mcq"
      ? `Answer ${which}. For each question choose one answer, A, B, C or D.`
      : `Answer ${which} in the spaces provided.`, ML, MT + 9.5);
    doc.setLineWidth(0.3);
    doc.line(ML, MT + 11.5, PW - MR, MT + 11.5);
  }

  function drawMixedCover(doc, opts, plan, tag) {
    const all = plan.laid.flatMap((s) => s.questions);
    const n = all.length;
    const marks = plan.laid.map(sectionMarks);
    const total = marks.every((m) => m) ? marks.reduce((a, m) => a + m, 0) : null;
    let y = 32;
    doc.setTextColor(0);
    doc.setFont("helvetica", "normal");
    doc.setFontSize(11);
    doc.text(`Cambridge IGCSE ${opts.subjectName || "Physics"} ${opts.code || "0625"}`, ML, y);
    doc.text(opts.paperName || "Mixed test", PW - MR, y, { align: "right" });
    y += 4;
    doc.setLineWidth(0.6);
    doc.line(ML, y, PW - MR, y);

    y += 16;
    doc.setFont("helvetica", "bold");
    doc.setFontSize(20);
    const titleLines = doc.splitTextToSize(opts.title, PW - ML - MR);
    doc.text(titleLines, ML, y);
    y += titleLines.length * 8 + 10;

    doc.setFontSize(10);
    doc.setLineWidth(0.3);
    const box = (label, lx, bx, by, bw) => {
      doc.setFont("helvetica", "bold");
      doc.text(label, lx, by + 6);
      doc.rect(bx, by, bw, 9);
    };
    box("Name", ML, ML + 16, y, PW - MR - ML - 16);
    box("Class", ML, ML + 16, y + 14, 60);
    box("Date", ML + 84, ML + 96, y + 14, PW - MR - ML - 96);
    y += 38;

    doc.setFont("helvetica", "bold");
    doc.setFontSize(12);
    doc.text(timeAllowed(opts), ML, y);
    y += 14;

    const block = (heading, items) => {
      doc.setFont("helvetica", "bold");
      doc.setFontSize(11);
      doc.text(heading, ML, y);
      y += 6.5;
      doc.setFont("helvetica", "normal");
      doc.setFontSize(10.5);
      items.forEach((t) => {
        const lines = doc.splitTextToSize(t, PW - ML - MR - 6);
        doc.text("•", ML + 1, y);
        doc.text(lines, ML + 6, y);
        y += lines.length * 5 + 2;
      });
      y += 6;
    };
    const secs = plan.laid;
    const words = coverBlocks(opts, { mixed: true, n, total, secs: secs.map((s, i) => ({ letter: s.letter, kind: s.kind, marks: marks[i] })) });
    block("Instructions", words.instructions);
    block("Information", words.information);

    // For the marker: one cell per section and the total.
    const cw = 30, ch = 7;
    const cells = [["Section", "Marks"], ...secs.map((s, i) => [s.letter, marks[i] ? `/ ${marks[i]}` : ""]),
                   ["Total", total ? `/ ${total}` : ""]];
    if (y + 10 + ch * 2.4 < PH - MB) {
      doc.setFont("helvetica", "bold");
      doc.setFontSize(11);
      doc.text("For the marker", ML, y);
      y += 4;
      doc.setFontSize(9.5);
      cells.forEach(([a, b], i) => {
        const cx = ML + i * cw;
        doc.setFont("helvetica", i === 0 ? "bold" : "normal");
        doc.rect(cx, y, cw, ch);
        doc.rect(cx, y + ch, cw, ch * 1.4);
        doc.text(a, cx + cw / 2, y + 4.8, { align: "center" });
        doc.text(b, cx + cw - 1.5, y + ch * 2.2, { align: "right" });
      });
      y += ch * 2.4 + 10;
    }

    // Answer grid for the multiple-choice section, if it fits.
    const s = plan.mcq[0];
    if (s && opts.answerGrid) {
      const cols = 10, cellW = (PW - ML - MR) / cols, cellH = 9;
      const rows = Math.ceil(s.questions.length / cols);
      if (y + rows * cellH * 2 + 6 < PH - MB) {
        doc.setFont("helvetica", "bold");
        doc.setFontSize(11);
        doc.text(`Section ${s.letter} answers`, ML, y);
        doc.setFont("helvetica", "normal");
        doc.setFontSize(9);
        doc.text("(you may write your letters here instead)", ML + 38, y);
        y += 4;
        doc.setFontSize(9);
        s.questions.forEach((q, i) => {
          const cx = ML + (i % cols) * cellW, cy = y + Math.floor(i / cols) * cellH * 2;
          doc.setFillColor(235, 235, 235);
          doc.rect(cx, cy, cellW, cellH * 0.8, "FD");
          doc.setFont("helvetica", "bold");
          doc.text(String(s.start + i), cx + cellW / 2, cy + cellH * 0.55, { align: "center" });
          doc.rect(cx, cy + cellH * 0.8, cellW, cellH * 1.2);
        });
      }
    }

    doc.setFont("helvetica", "normal");
    doc.setFontSize(9);
    doc.text(`This document has ${plan.total} page${plan.total === 1 ? "" : "s"}.`, ML, PH - 14);
    footer(doc, "", true, tag);
  }

  async function buildMixed(sections, opts) {
    if (!window.jspdf) throw new Error("the PDF library didn't load - check your connection");
    const { jsPDF } = window.jspdf;
    if (opts.markOnly) opts.key = true;
    const count = versionCount(opts);
    const shuffle = count > 1;
    if (shuffle && !canShuffle(sections, opts.shuffleStructured, opts.keepOrder)) throw new Error("a shuffled copy needs a section with at least two questions that can be shuffled");
    // Version A is the test as built; the others (if asked for) shuffle each multiple-choice section.
    const versions = shuffle
      ? (await makeVersions(sections, count, opts)).map((secs, i) => ({ name: versionName(i), plan: mixedPlan(secs, opts) }))
      : [{ name: "", plan: mixedPlan(sections, opts) }];
    const plan = versions[0].plan;
    if (!plan.laid.length) throw new Error("the test has no questions");
    // Mark schemes are the same for every version (so printed once) unless structured questions were shuffled too.
    const msPerVersion = shuffle && !!opts.shuffleStructured && plan.msPages.length > 0;
    const msTotal = msPerVersion ? versions.reduce((a, v) => a + v.plan.msPages.length, 0) : plan.msPages.length;
    const total = versions.reduce((a, v) => a + (opts.cover ? 1 : 0) + v.plan.qPages + v.plan.keyPages, 0) + msTotal;
    const urls = new Set();
    if (!opts.markOnly) versions.forEach((v) => v.plan.laid.forEach((s) => s.questions.forEach((q) => pagesOf(q).forEach((p) => urls.add(p.image)))));
    if (plan.msPages.length) versions.forEach((v) => v.plan.msQs.forEach((q) => (q.ms || []).forEach((p) => urls.add(p.image))));
    const images = await loadImages(urls);

    const doc = new jsPDF({ unit: "mm", format: "a4", compress: true });
    opts.doc = doc;
    doc.setProperties({ title: opts.title, creator: "IGCSE question bank" });
    let first = true;
    let pageNo = 1;
    (opts.markOnly ? [] : versions).forEach((v, vi) => {
      const vOpts = v.name ? { ...opts, title: `${opts.title} (${v.name})` } : opts;
      if (opts.cover) {
        if (!first) doc.addPage();
        drawMixedCover(doc, { answerGrid: true, ...vOpts }, { ...v.plan, total }, v.name);
        first = false;
        pageNo++;
      }
      v.plan.laid.forEach((s, si) => {
        s.pages.forEach((page, pi) => {
          if (!first) doc.addPage();
          first = false;
          if (pi === 0) drawSectionHead(doc, s);
          drawItems(doc, opts, page, images);
          const lastPage = si === v.plan.laid.length - 1 && pi === s.pages.length - 1 && vi === versions.length - 1;
          footer(doc, String(pageNo), !lastPage, v.name);
          pageNo++;
        });
      });
    });
    versions.forEach((v) => {
      v.plan.mcq.forEach((s) => {
        if (!v.plan.keyPages) return;
        const where = v.plan.laid.length > 1 ? `Section ${s.letter}` : "";
        const heading = ["Answer key", [v.name, where].filter(Boolean).join(", ")].filter(Boolean).join(": ");
        drawKey(doc, opts, s.questions, pageNo, s.start, heading);
        pageNo += keyLayout(s.questions.length).pages;
      });
    });
    if (msPerVersion) {
      versions.forEach((v) => {
        drawMarkSchemes(doc, opts, v.plan.msPages, images, pageNo, `Mark schemes: ${v.name}`);
        pageNo += v.plan.msPages.length;
      });
    } else if (plan.msPages.length) drawMarkSchemes(doc, opts, plan.msPages, images, pageNo);
    finishMarkOnly(doc, opts);
    save(doc, opts);
  }

  return { build, buildMixed, estimatePages, estimateMixedPages, timeAllowed, totalMarks,
           // also used by the Word export (site/word.js)
           pagesOf, fit, refOf, loadImages, coverBlocks, sectionMarks, letters, shuffleOrder, shuffleSections, makeVersionB, makeVersions, versionCount, versionName, seededRng, MAX_VERSIONS, canShuffle,
           limits: { PW, PH, ML, MR, MT, MB, NUMW, MAX_W } };
})();
