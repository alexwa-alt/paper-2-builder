/* Option shuffling for the shuffled copy ("Version B") of a Paper 2 paper.

   A question is normally a picture of the exam page, so its options can't be moved. For some questions the bank also
   holds a checked text version (mcq_text.json beside questions.json; see scripts/mcq_transcribe.py: two independent AI
   readings had to agree, and the question needs no diagram). For those, Version B is re-typeset from the text with the
   four options in a new order, and the answer key follows. Every other question keeps its picture and option order.

   Pieces (the first three are pure, so tests/mcqtext_check.mjs can run them in Node):
     parseMarkup(text)           "H_{2}O" -> runs of normal / subscript / superscript text
     wrapWords(runs, measure, w) line breaking
     pickLetters(...)            which letter the right answer moves to, and the new option order
     retypeset(questions, ...)   the hook paper.js and word.js call to make Version B; draws with a canvas (browser only) */
window.MCQText = (() => {
  "use strict";

  const LETTERS = "ABCD";
  const DPI = 300;
  const PX_PER_MM = DPI / 25.4;
  const FONT = "Arial, Helvetica, sans-serif";
  const SIZE_PT = 10.5, LINE = 1.32, SCRIPT = 0.68;           // font size, line height, sub/superscript size
  const WIDTH_MM = 150, INDENT_MM = 9, GAP_STEM_MM = 3.2, GAP_OPT_MM = 2.1, PAD_MM = 1;

  // ---------------------------------------------------------------- the text of each bank
  const cache = new Map();
  /* The bank's checked texts {id: {stem, options}}; {} if the bank has none (or the file isn't there). */
  async function load(bank) {
    if (!cache.has(bank.key)) {
      cache.set(bank.key, fetch(`${bank.data}/mcq_text.json`, { cache: "no-cache" })
        .then((r) => (r.ok ? r.json() : {})).catch(() => ({})));
    }
    return cache.get(bank.key);
  }

  /* Can this question be re-typeset with its options shuffled? Reserved and AI-written questions never are: the
     first must stay hidden until released, the second have no past-paper text to check against. */
  function usable(q, texts) {
    const rec = texts && texts[q.id];
    return !!(rec && rec.options && rec.options.length === 4 && rec.stem && !q.reserved && !q.generated &&
              /^[ABCD]$/.test(q.answer || "") && (!q.pages || q.pages.length === 1));
  }

  // ---------------------------------------------------------------- markup
  /* "H_{2}O and 10^{-3}" -> [{t: "H", m: "n"}, {t: "2", m: "sub"}, {t: "O and 10", m: "n"}, {t: "-3", m: "sup"}] */
  function parseMarkup(text) {
    const runs = [];
    const re = /([_^])\{([^}]*)\}/g;
    let last = 0, m;
    while ((m = re.exec(text))) {
      if (m.index > last) runs.push({ t: text.slice(last, m.index), m: "n" });
      runs.push({ t: m[2], m: m[1] === "_" ? "sub" : "sup" });
      last = re.lastIndex;
    }
    if (last < text.length) runs.push({ t: text.slice(last), m: "n" });
    return runs;
  }

  /* Split runs into words (a word may span runs: H_{2}O), then break into lines no wider than maxW.
     measure(text, mode) gives a piece's width. Returns lines, each a list of {t, m, x} pieces, plus each line's width. */
  function wrapWords(runs, measure, maxW) {
    const words = [];
    let cur = [];
    const flush = () => { if (cur.length) { words.push(cur); cur = []; } };
    runs.forEach((r) => {
      r.t.split(/(\s+)/).forEach((part) => {
        if (!part) return;
        if (/^\s+$/.test(part)) flush();
        else cur.push({ t: part, m: r.m });
      });
    });
    flush();
    const space = measure(" ", "n");
    const lines = [];
    let line = [], x = 0;
    words.forEach((w) => {
      const ww = w.reduce((a, p) => a + measure(p.t, p.m), 0);
      if (line.length && x + space + ww > maxW) { lines.push({ pieces: line, w: x }); line = []; x = 0; }
      if (line.length) x += space;
      w.forEach((p) => { line.push({ ...p, x }); x += measure(p.t, p.m); });
    });
    if (line.length) lines.push({ pieces: line, w: x });
    return lines;
  }

  /* The stem as paragraphs, one per line of the text: {text, label} where label is "1" for a numbered statement, or a
     bullet for "- item"; label is "" for ordinary text, and a blank line becomes {blank: true}. */
  function stemParagraphs(stem) {
    const out = [];
    String(stem).split("\n").forEach((line) => {
      const t = line.trim();
      if (!t) { if (out.length && !out[out.length - 1].blank) out.push({ blank: true }); return; }
      const m = t.match(/^(?:(\d{1,2})[.)]?|[-\u2022*])\s+(.+)$/);
      out.push(m ? { label: m[1] || "\u2022", text: m[2] } : { label: "", text: t });
    });
    if (out.length && out[out.length - 1].blank) out.pop();
    return out;
  }

  // ---------------------------------------------------------------- choosing the new order
  const defaultRng = () => Math.random();

  /* Where the right answer goes and in what order the options are printed.
     right: index 0-3 of the correct option in the original; avoid: the letter(s) the EARLIER versions have at this number
     (the new letter is never one of them, so ABDCAAD-style strings stay useless); returns {order, letter}:
     order[i] = which original option is printed as the i-th, letter = "ABCD"[where the right one landed]. */
  function pickLetters(right, avoid, rng = defaultRng) {
    const choices = [0, 1, 2, 3].filter((i) => !(avoid || "").includes(LETTERS[i]));
    if (!choices.length) choices.push(0, 1, 2, 3);        // every letter is taken (cannot happen with up to 4 versions)
    const target = choices[Math.floor(rng() * choices.length)];
    const others = [0, 1, 2, 3].filter((i) => i !== right);
    for (let i = others.length - 1; i > 0; i--) {
      const j = Math.floor(rng() * (i + 1));
      [others[i], others[j]] = [others[j], others[i]];
    }
    const order = [];
    for (let pos = 0; pos < 4; pos++) order.push(pos === target ? right : others.shift());
    return { order, letter: LETTERS[target] };
  }

  // ---------------------------------------------------------------- drawing (browser only)
  function typeset(stem, options) {
    const canvas = document.createElement("canvas");
    const ctx = canvas.getContext("2d");
    const px = (SIZE_PT * DPI) / 72;
    const fontOf = (mode, bold) => `${bold ? "bold " : ""}${mode === "n" ? px : px * SCRIPT}px ${FONT}`;
    // a real minus sign for negative numbers and superscripts (10^-3), but a hyphen stays a hyphen (well-known)
    const fix = (t, mode) => (mode === "sup" ? t.replace(/-/g, "\u2212") : t.replace(/(^|[\s(=])-(?=\d)/g, "$1\u2212"));
    const measure = (t, mode) => { ctx.font = fontOf(mode, false); return ctx.measureText(fix(t, mode)).width; };
    const fullW = WIDTH_MM * PX_PER_MM, indent = INDENT_MM * PX_PER_MM;
    const lineH = px * LINE;

    const listIndent = 6 * PX_PER_MM;
    const blocks = [];
    stemParagraphs(stem).forEach((p) => {
      if (p.blank) { blocks.push({ lines: [], x: 0, gap: 1.6 }); return; }
      const x = p.label ? listIndent : 0;
      blocks.push({ lines: wrapWords(parseMarkup(p.text), measure, fullW - x), x, label: p.label, gap: 0.9 });
    });
    blocks[blocks.length - 1].gap = GAP_STEM_MM;
    options.forEach((o, i) => blocks.push({ lines: wrapWords(parseMarkup(o), measure, fullW - indent), x: indent,
      label: LETTERS[i], bold: true, gap: GAP_OPT_MM }));

    const pad = PAD_MM * PX_PER_MM;
    let h = pad;
    blocks.forEach((b) => { b.y = h; h += b.lines.length * lineH + b.gap * PX_PER_MM; });
    h += pad - GAP_OPT_MM * PX_PER_MM;
    canvas.width = Math.ceil(fullW + 2 * pad);
    canvas.height = Math.ceil(h);
    ctx.fillStyle = "#fff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#000";
    ctx.textBaseline = "alphabetic";
    blocks.forEach((b) => {
      if (b.label) { ctx.font = fontOf("n", !!b.bold); ctx.fillText(b.label, pad + (b.bold ? 0 : 1.2 * PX_PER_MM), b.y + px); }
      b.lines.forEach((ln, li) => {
        const base = b.y + li * lineH + px;
        ln.pieces.forEach((p) => {
          ctx.font = fontOf(p.m, false);
          const dy = p.m === "sub" ? px * 0.2 : p.m === "sup" ? -px * 0.38 : 0;
          ctx.fillText(fix(p.t, p.m), pad + b.x + p.x, base + dy);
        });
      });
    });
    return new Promise((resolve, reject) => canvas.toBlob((blob) => {
      if (!blob) return reject(new Error("could not draw a question"));
      resolve({ url: URL.createObjectURL(blob), w_mm: canvas.width / PX_PER_MM, h_mm: canvas.height / PX_PER_MM });
    }, "image/png"));
  }

  // ---------------------------------------------------------------- the hook for Version B
  let stats = { total: 0, shuffled: 0 };
  const lastStats = () => ({ ...stats });

  /* Build the hook used as opts.retypeset: {safe(q), apply(questions, originalAnswers)}.
     texts: {bankKey: {id: {stem, options}}}; bankOf(q) says which bank a question is from (mixed tests have several);
     draw: how to make the picture (typeset; tests pass a fake). */
  function hook(texts, bankOf, { rng = defaultRng, draw = typeset, keepOptions = false } = {}) {
    // q.textRec: the wording of an AI variant (set by PaperPDF.makeVersions); it replaces the question's own text.
    const textOf = (q) => q.textRec || (texts[bankOf(q)] || {})[q.id];
    const safe = (q) => (q.textRec ? /^[ABCD]$/.test(q.answer || "") && q.textRec.options.length === 4 : usable(q, texts[bankOf(q)]));
    async function apply(questions, originalAnswers) {
      const out = [];
      for (let i = 0; i < questions.length; i++) {
        const q = questions[i];
        stats.total++;
        // keepOptions: only AI variants are redrawn, with their options in the order the AI wrote them.
        if (!safe(q) || (keepOptions && !q.textRec)) { out.push(q); continue; }
        const rec = textOf(q);
        const { order, letter } = keepOptions ? { order: [0, 1, 2, 3], letter: q.answer } : pickLetters("ABCD".indexOf(q.answer), originalAnswers[i], rng);
        const img = await draw(rec.stem, order.map((k) => rec.options[k]));
        stats.shuffled++;
        out.push({ ...q, answer: letter, retyped: true, pages: [{ image: img.url, w_mm: img.w_mm, h_mm: img.h_mm }] });
      }
      return out;
    }
    stats = { total: 0, shuffled: 0 };
    return { safe, apply };
  }

  return { load, usable, parseMarkup, wrapWords, stemParagraphs, pickLetters, typeset, hook, lastStats };
})();
