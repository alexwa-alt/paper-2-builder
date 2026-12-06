/* Kahoot export: decides which Paper 2 questions can go into a Kahoot quiz, and what each row says.

   Pure functions with no page code, so tests/kahoot_check.mjs can run them on the real bank files in Node.
   Kahoot's spreadsheet import takes plain text only: no pictures, no tables, a question of at most 120 characters
   and answers of at most 75 (the limits printed in Kahoot's own template, site/kahoot-template.xlsx), and at most
   200 questions. A question that does not fit is LEFT OUT, never shortened, because a cut-down physics question
   is wrong or unanswerable.

   The wording comes from each question's transcription (tag.text, typed by AI from the picture) and its answer
   letter (q.answer). writeXlsx() puts the rows into a copy of Kahoot's template by editing its sheet in place, so
   its layout, dropdowns and styling are kept exactly. */
(function (root) {
  "use strict";

  const LIMITS = { question: 120, answer: 75 };
  const TIME_LIMITS = [5, 10, 15, 20, 30, 45, 60, 90, 120, 180, 240];   // seconds: the template's dropdown
  const DEFAULT_TIME = 30;
  const MAX_QUESTIONS = 200;                                   // rows in the template
  const FIRST_ROW = 9;                                         // header is row 8; the example question is row 9
  const TEMPLATE_URL = "kahoot-template.xlsx";
  const JSZIP_URL = "https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js";

  // The transcriptions describe anything visual in [square brackets] ("[Diagram of a circuit]", "[table]"), so any
  // such note means the question needs its picture. Short chemistry-style brackets such as [H+] are not notes.
  const NOTE = /\[([^\]]*)\]/g;
  const hasNote = (t) => [...t.matchAll(NOTE)].some((m) => /\s/.test(m[1]) || m[1].length > 8 || /^(table|diagram|graph|figure|drawing|photo)/i.test(m[1]));

  const SUPER = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹",
                  "-": "⁻", "−": "⁻", "+": "⁺" };

  // m/s^2 -> m/s², 10^-3 -> 10⁻³, x^(2) -> x². Anything that can't be written as superscripts is left as typed.
  function superscripts(t) {
    const sup = (s) => (s.split("").every((c) => SUPER[c]) ? s.split("").map((c) => SUPER[c]).join("") : null);
    return t.replace(/\^\(([^)]*)\)|\^([-−+]?\d+)/g, (m, a, b) => sup(a ?? b) ?? m);
  }

  // Tidy for Kahoot: one line, single spaces, superscripts.
  const clean = (t) => superscripts(t.replace(/\s+/g, " ").trim());

  // Split "stem ... A xx B yy C zz D ww" (options on their own lines or all on one line) into a stem and 4 options.
  function parse(text) {
    const flat = text.replace(/\s+/g, " ").trim();
    const m = flat.match(/(?:^|\s)A[\s.):]+(.+?)\s+B[\s.):]+(.+?)\s+C[\s.):]+(.+?)\s+D[\s.):]+(.+)$/);
    if (!m) return null;
    return { stem: flat.slice(0, m.index).trim(), options: m.slice(1, 5).map((o) => o.trim()) };
  }

  /* One question: {ok: true, row: {question, answers: [4 texts], correct: 1-4}} or {ok: false, reason}.
     tag is the question's tag (q.tag); text is read from tag.text. */
  function check(q, limits = LIMITS) {
    const text = q.tag && q.tag.text;
    if (!text) return { ok: false, reason: "no text yet" };
    if (!/^[ABCD]$/.test(q.answer || "")) return { ok: false, reason: "no answer" };
    if (/\|/.test(text)) return { ok: false, reason: "has a table" };
    if (hasNote(text)) return { ok: false, reason: "needs its picture" };
    const p = parse(text);
    if (!p || !p.stem || p.options.some((o) => !o)) return { ok: false, reason: "wording not clear" };
    const question = clean(p.stem), answers = p.options.map(clean);
    if (/[\^_]/.test(question + answers.join(""))) return { ok: false, reason: "notation Kahoot can't show" };   // e.g. nuclide symbols
    if (question.length > limits.question) return { ok: false, reason: "question too long" };
    if (answers.some((a) => a.length > limits.answer)) return { ok: false, reason: "an answer is too long" };
    return { ok: true, row: { question, answers, correct: "ABCD".indexOf(q.answer) + 1 } };
  }

  /* A paper's questions (in paper order): the rows to export and the ones left out.
     questions: [{q, n}] (n = number in the paper) or plain questions (numbered 1, 2, ...). */
  function plan(questions, { time = DEFAULT_TIME, limits = LIMITS } = {}) {
    if (!TIME_LIMITS.includes(time)) throw new Error(`Kahoot does not accept a ${time} second time limit`);
    const rows = [], skipped = [];
    questions.forEach((item, i) => {
      const q = item && item.q ? item.q : item, n = item && item.q ? item.n : i + 1;
      const r = check(q, limits);
      if (r.ok) rows.push({ ...r.row, time, n, id: q.id });
      else skipped.push({ n, id: q.id, reason: r.reason });
    });
    // Only 200 questions fit in the template; the rest wait for another file.
    const over = rows.splice(MAX_QUESTIONS).map((r) => ({ n: r.n, id: r.id, reason: "more than 200 questions" }));
    return { rows, skipped: skipped.concat(over) };
  }

  // "4 need their picture (Q3, Q8, Q19, Q22); 5 have an answer that is too long (...)", one entry per reason.
  function summarise(skipped) {
    const by = new Map();
    skipped.forEach((s) => by.set(s.reason, [...(by.get(s.reason) || []), s.n]));
    return [...by].map(([reason, ns]) => ({ reason, count: ns.length, numbers: ns }));
  }

  // ---- the .xlsx file
  const xmlText = (t) => String(t).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, "")
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  // Set one cell of the sheet's XML, keeping the cell's style (s="..."). number: true writes a number, else text.
  function setCell(xml, ref, value, number) {
    const re = new RegExp(`<c r="${ref}"([^>]*?)(?:/>|>[\\s\\S]*?</c>)`);
    const m = xml.match(re);
    if (!m) throw new Error(`Kahoot template: cell ${ref} not found`);
    const style = (m[1].match(/\ss="(\d+)"/) || [])[1];
    const s = style ? ` s="${style}"` : "";
    const cell = number ? `<c r="${ref}"${s}><v>${value}</v></c>`
      : `<c r="${ref}"${s} t="inlineStr"><is><t xml:space="preserve">${xmlText(value)}</t></is></c>`;
    return xml.replace(re, () => cell);
  }

  /* rows: from plan(). template: the template file's bytes. JSZip: the JSZip library. Returns the new file's
     bytes. Question 1 overwrites the template's example question. */
  async function writeXlsx(rows, template, JSZip) {
    if (!rows.length) throw new Error("there are no questions to put in the file");
    if (rows.length > MAX_QUESTIONS) throw new Error(`Kahoot takes at most ${MAX_QUESTIONS} questions in one file`);
    const zip = await JSZip.loadAsync(template);
    const path = "xl/worksheets/sheet1.xml";
    let xml = await zip.file(path).async("string");
    const head = xml.match(/<row r="8"[\s\S]*?<\/row>/);
    if (!head || !/Question/.test(await zip.file("xl/sharedStrings.xml").async("string"))) {
      throw new Error("Kahoot template: not the layout this page expects (header on row 8)");
    }
    rows.forEach((r, i) => {
      const n = FIRST_ROW + i;
      xml = setCell(xml, `B${n}`, r.question);
      r.answers.forEach((a, k) => { xml = setCell(xml, `${"CDEF"[k]}${n}`, a); });
      xml = setCell(xml, `G${n}`, r.time, true);
      xml = setCell(xml, `H${n}`, String(r.correct));
    });
    zip.file(path, xml);
    return zip.generateAsync({ type: "uint8array", compression: "DEFLATE" });
  }

  // ---- browser only: load JSZip and the template, build the file and download it
  function loadJSZip() {
    if (root.JSZip) return Promise.resolve(root.JSZip);
    return new Promise((resolve, reject) => {
      const s = root.document.createElement("script");
      s.src = JSZIP_URL;
      s.onload = () => (root.JSZip ? resolve(root.JSZip) : reject(new Error("the zip library didn't start")));
      s.onerror = () => reject(new Error("the zip library didn't load - check your connection"));
      root.document.head.appendChild(s);
    });
  }

  async function download(rows, title) {
    const [JSZip, res] = await Promise.all([loadJSZip(), fetch(TEMPLATE_URL)]);
    if (!res.ok) throw new Error("could not load the Kahoot template");
    const bytes = await writeXlsx(rows, await res.arrayBuffer(), JSZip);
    const blob = new Blob([bytes], { type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" });
    const slug = (title || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "quiz";
    const a = root.document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `${slug}-kahoot.xlsx`;
    root.document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 10000);
  }

  const api = { LIMITS, TIME_LIMITS, DEFAULT_TIME, MAX_QUESTIONS, check, plan, summarise, parse, clean, superscripts,
                writeXlsx, download };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.PaperKahoot = api;
})(typeof window !== "undefined" ? window : globalThis);
