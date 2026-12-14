/* Builds an editable Word (.docx) version of the paper, in the browser.
   The same paper as the PDF (cover page, questions, answer key, mark schemes), except that the questions and mark
   schemes are still pictures; everything around them (cover, headings, answer grids, answer key) is real Word text.
   It uses the docx library (https://github.com/dolanmiu/docx), loaded from a CDN the first time Word is used, so a
   blocked network only stops Word downloads and nothing else on the page.
   Shared with the PDF builder in paper.js: image loading, picture sizing, the cover-page wording. */
window.PaperWord = (() => {
  "use strict";

  const DOCX_URL = "https://cdn.jsdelivr.net/npm/docx@8.5.0/build/index.umd.js";
  const FONT = "Arial";

  const mm = (v) => Math.round((v * 1440) / 25.4);        // millimetres to twips (Word's unit, 1/1440 inch)
  const px = (v) => Math.max(1, Math.round((v / 25.4) * 96)); // millimetres to pixels (96 per inch), for pictures

  function loadDocx() {
    if (window.docx) return Promise.resolve(window.docx);
    return new Promise((resolve, reject) => {
      const s = document.createElement("script");
      s.src = DOCX_URL;
      s.onload = () => (window.docx ? resolve(window.docx) : reject(new Error("the Word library didn't start")));
      s.onerror = () => reject(new Error("the Word library didn't load - check your connection"));
      document.head.appendChild(s);
    });
  }

  /* sections: [{kind: "mcq" | "structured", name, questions}] in paper order, as for PaperPDF.buildMixed.
     opts: title, minutes, cover, key, refs, subject, subjectName, code, paperName, mixed (several sections).
     opts.returnBuffer (tests): resolve with the file's bytes and do not download. */
  async function build(sections, opts) {
    const D = await loadDocx();
    const P = window.PaperPDF;
    const L = P.limits;
    const contentW = mm(L.PW - L.ML - L.MR);
    const mixed = !!opts.mixed;

    // ---- the paper: numbering, letters, marks
    let n = 1;
    const laid = sections.filter((s) => s.questions.length).map((s, i) => {
      const start = n;
      n += s.questions.length;
      return { ...s, letter: P.letters(i), start, marks: P.sectionMarks(s) };
    });
    if (!laid.length) throw new Error("the paper has no questions");
    const all = laid.flatMap((s) => s.questions);
    const mcqSecs = laid.filter((s) => s.kind === "mcq");
    const structSecs = laid.filter((s) => s.kind !== "mcq");
    const msQs = structSecs.flatMap((s) => s.questions);
    const wantKey = !!opts.key || !!opts.markOnly;

    // ---- shuffled copies: Version B (and C, D) have each multiple-choice section's questions in a new order. With
    // opts.shuffleStructured the other sections are shuffled too, and then each version needs its own mark schemes.
    const count = P.versionCount(opts);
    const shuffle = count > 1;
    if (shuffle && !P.canShuffle(laid, opts.shuffleStructured, opts.keepOrder)) throw new Error("a shuffled copy needs a section with at least two questions that can be shuffled");
    const versions = shuffle
      ? (await P.makeVersions(laid, count, opts)).map((secs, i) => ({ name: P.versionName(i), laid: secs }))
      : [{ name: "", laid }];
    const msPerVersion = shuffle && !!opts.shuffleStructured;
    versions.forEach((v) => {
      v.all = v.laid.flatMap((s) => s.questions);
      v.mcqSecs = v.laid.filter((s) => s.kind === "mcq");
      v.title = v.name ? `${opts.title} (${v.name})` : opts.title;
    });

    // ---- pictures
    const urls = new Set();
    if (!opts.markOnly) versions.forEach((v) => v.all.forEach((q) => P.pagesOf(q).forEach((p) => urls.add(p.image))));
    if (wantKey) versions.forEach((v) => v.all.forEach((q) => (q.ms || []).forEach((p) => urls.add(p.image))));
    const images = await P.loadImages(urls);

    // ---- small building blocks
    const run = (text, o = {}) => new D.TextRun({ text, font: FONT, ...o });
    const para = (children, o = {}) => new D.Paragraph({ children: [].concat(children), ...o });
    const text = (t, o = {}, po = {}) => para(run(t, o), po);
    const picture = (img, w, h, alt) => new D.ImageRun({
      data: images.get(img.image),
      transformation: { width: px(w), height: px(h) },
      altText: { name: alt, title: alt, description: alt },
    });
    const pad = { top: 45, bottom: 45, left: 100, right: 100 };       // cell padding, twips
    const noBorder = { style: D.BorderStyle.NONE, size: 0, color: "FFFFFF" };
    const noBorders = { top: noBorder, bottom: noBorder, left: noBorder, right: noBorder, insideHorizontal: noBorder, insideVertical: noBorder };
    const line = { style: D.BorderStyle.SINGLE, size: 6, color: "000000" };
    const thin = { style: D.BorderStyle.SINGLE, size: 4, color: "000000" };
    const boxBorders = { top: thin, bottom: thin, left: thin, right: thin };
    const cell = (children, o = {}) => new D.TableCell({ children: [].concat(children), ...o });
    const table = (rows, widths, o = {}) => new D.Table({
      rows, columnWidths: widths, layout: D.TableLayoutType.FIXED,
      width: { size: widths.reduce((a, b) => a + b, 0), type: D.WidthType.DXA }, ...o,
    });
    const bullets = (items) => items.map((t) => para(run(t, { size: 21 }), {
      numbering: { reference: "bullets", level: 0 }, spacing: { after: 60 },
    }));
    const heading = (t, o = {}) => text(t, { bold: true, size: 22 }, { spacing: { before: 200, after: 100 }, keepNext: true, ...o });
    const refText = (q) => P.refOf(q);

    // ---- cover page
    function cover({ laid, all, mcqSecs, title }) {
      const kind = laid[0].kind;
      const total = mixed && laid.every((s) => s.marks) ? laid.reduce((a, s) => a + s.marks, 0) : null;
      const words = P.coverBlocks(opts, mixed
        ? { mixed: true, n: all.length, total, secs: laid.map((s) => ({ letter: s.letter, kind: s.kind, marks: s.marks })) }
        : { n: all.length, secs: [{ kind, marks: laid[0].marks }] });
      const out = [];
      out.push(para([
        run(`Cambridge IGCSE ${opts.subjectName || "Physics"} ${opts.code || "0625"}`, { size: 22 }),
        run("\t", { size: 22 }),
        run(opts.paperName || (mixed ? "Mixed test" : kind === "mcq" ? "Multiple choice" : "Alternative to practical"), { size: 22 }),
      ], { tabStops: [{ type: D.TabStopType.RIGHT, position: contentW }], border: { bottom: line }, spacing: { before: 400, after: 300 } }));
      out.push(text(title, { bold: true, size: 40 }, { spacing: { before: 400, after: 400 } }));

      const labelW = mm(16), halfW = Math.floor((contentW - mm(16) * 2) / 2);
      const nameBox = (extra = {}) => cell(para(run(" ")), { borders: boxBorders, margins: { top: mm(2), bottom: mm(2), left: 80, right: 80 }, ...extra });
      const label = (t) => cell(text(t, { bold: true, size: 20 }, { spacing: { before: 100 } }), { borders: noBorders });
      const boxW = contentW - labelW;
      out.push(table([
        new D.TableRow({ children: [label("Name"), nameBox({ columnSpan: 3 })] }),
        new D.TableRow({ children: [label("Class"), nameBox(), label("Date"), nameBox()] }),
      ], [labelW, halfW, labelW, boxW - halfW - labelW], { borders: noBorders }));
      out.push(text(P.timeAllowed(opts), { bold: true, size: 24 }, { spacing: { before: 400, after: 200 } }));

      out.push(heading("Instructions"), ...bullets(words.instructions));
      out.push(heading("Information"), ...bullets(words.information));

      // For the marker.
      const rowOf = (a, b, bold) => new D.TableRow({ children: [
        cell(text(a, { bold, size: 19 }, { alignment: D.AlignmentType.CENTER }), { borders: boxBorders }),
        cell(text(b, { bold, size: 19 }, { alignment: D.AlignmentType.RIGHT }), { borders: boxBorders }),
      ] });
      const markerRows = [];
      if (mixed) {
        markerRows.push(rowOf("Section", "Marks", true), ...laid.map((s) => rowOf(s.letter, s.marks ? `/ ${s.marks}` : "", false)),
          rowOf("Total", total ? `/ ${total}` : "", true));
      } else if (kind !== "mcq" && laid[0].marks) {
        markerRows.push(rowOf("Question", "Marks", true),
          ...all.map((q, i) => rowOf(String(i + 1), `/ ${q.tag.marks}`, false)), rowOf("Total", `/ ${laid[0].marks}`, true));
      }
      if (markerRows.length) {
        out.push(heading("For the marker"), table(markerRows, [mm(28), mm(28)], { margins: pad }));
      }

      // Answer grid for the multiple-choice section.
      const s = mcqSecs[0];
      if (s && (!mixed || opts.answerGrid !== false)) {
        out.push(heading(mixed ? `Section ${s.letter} answers` : "Your answers", { spacing: { before: 360, after: 100 }, keepNext: true }));
        const cols = 10, w = Math.floor(contentW / cols);
        const rows = [];
        for (let r = 0; r * cols < s.questions.length; r++) {
          const idx = Array.from({ length: cols }, (_, c) => r * cols + c);
          rows.push(new D.TableRow({ cantSplit: true, children: idx.map((i) => cell(
            i < s.questions.length ? text(String(s.start + i), { bold: true, size: 18 }, { alignment: D.AlignmentType.CENTER }) : para([]),
            { borders: i < s.questions.length ? boxBorders : noBorders, shading: i < s.questions.length ? { type: D.ShadingType.CLEAR, fill: "EBEBEB", color: "auto" } : undefined })) }));
          rows.push(new D.TableRow({ cantSplit: true, height: { value: mm(9), rule: D.HeightRule.ATLEAST },
            children: idx.map((i) => cell(para([]), { borders: i < s.questions.length ? boxBorders : noBorders })) }));
        }
        out.push(table(rows, Array(cols).fill(w), { margins: pad }));
      }
      return out;
    }

    // ---- questions
    function sectionHead(s, si) {
      const last = s.start + s.questions.length - 1;
      const which = last > s.start ? `questions ${s.start} to ${last}` : `question ${s.start}`;
      return [
        para([run(`Section ${s.letter}: ${s.name}`, { bold: true, size: 26 }),
              ...(s.marks ? [run("\t", { size: 26 }), run(`${s.marks} mark${s.marks === 1 ? "" : "s"}`, { bold: true, size: 20 })] : [])],
          { tabStops: [{ type: D.TabStopType.RIGHT, position: contentW }], spacing: { after: 60 }, keepNext: true, pageBreakBefore: si > 0 }),
        text(s.kind === "mcq" ? `Answer ${which}. For each question choose one answer, A, B, C or D.` : `Answer ${which} in the spaces provided.`,
          { size: 19 }, { border: { bottom: line }, spacing: { after: 240 }, keepNext: true }),
      ];
    }

    function mcqQuestions(s) {
      const numW = mm(L.NUMW), picW = contentW - numW;
      const rows = s.questions.map((q, i) => {
        const img = P.pagesOf(q)[0];
        const { w, h } = P.fit(img, L.MAX_W, 200);
        const num = s.start + i;
        return new D.TableRow({ cantSplit: true, children: [
          cell(text(String(num), { bold: true, size: 22 }), { borders: noBorders, margins: { bottom: mm(7) } }),
          cell([
            ...(opts.refs ? [text(refText(q), { size: 15, color: "787878" }, { spacing: { after: 20 } })] : []),
            para(picture(img, w, h, `Question ${num}`), { spacing: { after: 0 } }),
          ], { borders: noBorders, margins: { bottom: mm(7) } }),
        ] });
      });
      return [table(rows, [numW, picW], { borders: noBorders })];
    }

    function structuredQuestions(s) {
      const out = [];
      s.questions.forEach((q, i) => {
        const num = s.start + i;
        P.pagesOf(q).forEach((img, k) => {
          const headRoom = (mixed && i === 0 && k === 0 ? 16 : 0) + 12;
          const { w, h } = P.fit(img, L.MAX_W, L.PH - L.MT - L.MB - headRoom);
          // Each question starts on a new page, as in the PDF; the first starts the section (or sits under its heading).
          if (k === 0) {
            out.push(para([run(String(num), { bold: true, size: 22 }),
              ...(opts.refs ? [run(`    ${refText(q)}`, { size: 15, color: "787878" })] : [])],
              { pageBreakBefore: i > 0, keepNext: true, spacing: { after: 60 } }));
          }
          out.push(para(picture(img, w, h, `Question ${num}, page ${k + 1}`), {
            indent: { left: mm(L.NUMW) }, spacing: { after: 0 }, pageBreakBefore: k > 0,
          }));
        });
      });
      return out;
    }

    // ---- answer key and mark schemes
    function answerKey(s, name) {
      const rows = Math.ceil(s.questions.length / 2);
      const h = (t) => cell(text(t, { bold: true, size: 19 }), { borders: { bottom: thin, top: noBorder, left: noBorder, right: noBorder } });
      const gap = () => cell(para([]), { borders: noBorders });
      const body = (q, num, bold) => [
        cell(text(String(num), { bold: true, size: 19 }), { borders: noBorders }),
        cell(text(q.answer || "?", { bold: true, size: 19 }), { borders: noBorders }),
        cell(text(refText(q), { size: 17, color: "787878" }), { borders: noBorders }),
      ];
      const trs = [new D.TableRow({ children: [h("Q"), h("Answer"), h("Source"), gap(), h("Q"), h("Answer"), h("Source")] })];
      for (let r = 0; r < rows; r++) {
        const left = s.questions[r], right = s.questions[r + rows];
        trs.push(new D.TableRow({ cantSplit: true, children: [
          ...body(left, s.start + r), gap(),
          ...(right ? body(right, s.start + r + rows) : [cell(para([])), cell(para([])), cell(para([]))]),
        ] }));
      }
      const w = [mm(11), mm(18), mm(50), mm(8), mm(11), mm(18), mm(50)];
      return [
        text(["Answer key", [name, mixed ? `Section ${s.letter}` : ""].filter(Boolean).join(", ")].filter(Boolean).join(": "),
          { bold: true, size: 32 }, { spacing: { after: 80 } }),
        text(opts.title, { size: 20 }, { spacing: { after: 240 } }),
        table(trs, w, { borders: noBorders, margins: pad }),
      ];
    }

    function markSchemes(secs = structSecs, name = "") {
      const out = [
        text(name ? `Mark schemes: ${name}` : "Mark schemes", { bold: true, size: 32 }, { spacing: { after: 80 } }),
        text(name ? `${opts.title} (${name})` : opts.title, { size: 20 }, { spacing: { after: 200 } }),
      ];
      secs.forEach((s) => s.questions.forEach((q, i) => {
        const n = s.start + i;
        out.push(para([run(`Question ${n}`, { bold: true, size: 22 }), run(`    ${refText(q)}`, { size: 18, color: "6E6E6E" })],
          { keepNext: true, spacing: { before: 280, after: 80 } }));
        const imgs = q.ms || [];
        if (!imgs.length) {
          out.push(text(q.ms_status === "not_applicable" ? "No mark scheme is published for this question." : "No mark scheme was found for this question.",
            { italics: true, size: 20 }));
        }
        imgs.forEach((img) => {
          const { w, h } = P.fit(img, L.PW - L.ML - L.MR, L.PH - L.MT - L.MB - 12);
          out.push(para(picture(img, w, h, `Mark scheme for question ${n}`), { spacing: { after: 60 } }));
        });
      }));
      return out;
    }

    // ---- put the document together
    const page = {
      size: { width: mm(L.PW), height: mm(L.PH) },
      margin: { top: mm(L.MT), bottom: mm(L.MB), left: mm(L.ML), right: mm(L.MR), footer: mm(9) },
    };
    const footer = (tag) => new D.Footer({ children: [para([
      ...(tag ? [run(tag, { size: 18 }), run("\t", { size: 18 })] : []),
      new D.TextRun({ children: [D.PageNumber.CURRENT], font: FONT, size: 18 }),
    ], { alignment: tag ? D.AlignmentType.LEFT : D.AlignmentType.CENTER,
         tabStops: tag ? [{ type: D.TabStopType.CENTER, position: Math.round(contentW / 2) }] : [] })] });
    const docSection = (children, noFooter, tag) => ({
      properties: { page },
      footers: { default: noFooter ? new D.Footer({ children: [para([])] }) : footer(tag) },
      children,
    });

    const docSections = [];
    // opts.markOnly: just the answer key / mark schemes, with no cover or question pages.
    if (!opts.markOnly) versions.forEach((v) => {
      if (opts.cover) docSections.push(docSection(cover(v), true));
      const qChildren = [];
      v.laid.forEach((s, si) => {
        if (mixed) qChildren.push(...sectionHead(s, si));     // each section after the first starts a new page
        qChildren.push(...(s.kind === "mcq" ? mcqQuestions(s) : structuredQuestions(s)));
      });
      docSections.push(docSection(qChildren, false, v.name));
    });
    if (wantKey) {
      versions.forEach((v) => v.mcqSecs.forEach((s) => docSections.push(docSection(answerKey(s, v.name)))));
      if (msQs.length && msPerVersion) {
        versions.forEach((v) => docSections.push(docSection(markSchemes(v.laid.filter((s) => s.kind !== "mcq"), v.name))));
      } else if (msQs.length) docSections.push(docSection(markSchemes()));
    }

    if (!docSections.length) throw new Error("there is no mark scheme to download for this paper");
    const doc = new D.Document({
      creator: "IGCSE question bank",
      title: opts.title,
      styles: { default: { document: { run: { font: FONT, size: 21 } } } },
      numbering: { config: [{ reference: "bullets", levels: [{
        level: 0, format: D.LevelFormat.BULLET, text: "•", alignment: D.AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 360, hanging: 260 } } },
      }] }] },
      sections: docSections,
    });

    if (opts.returnBuffer) return D.Packer.toBuffer(doc);
    const blob = await D.Packer.toBlob(doc);
    save(blob, opts);
  }

  function save(blob, opts) {
    const slug = (opts.title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "paper") + (opts.fileTag ? `-${opts.fileTag}` : "");
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `${slug}.docx`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 10000);
  }

  return { build };
})();
