/* Kahoot export: decides which Paper 2 questions can go into a Kahoot quiz, and what each row says.

   Pure functions with no page code, so tests/kahoot_check.mjs can run them on the real bank files in Node.
   Kahoot's spreadsheet import takes plain text only: no pictures, no tables, a short question (95 characters
   in Kahoot's own template) and short answers (60 characters). A question that does not fit is LEFT OUT, never
   shortened, because a cut-down physics question is wrong or unanswerable.

   The wording comes from each question's transcription (tag.text, typed by AI from the picture) and its answer
   letter (q.answer). Writing the .xlsx file itself is not in here (it depends on Kahoot's template). */
(function (root) {
  "use strict";

  const LIMITS = { question: 95, answer: 60 };
  const TIME_LIMITS = [5, 10, 20, 30, 60, 90, 120, 240];       // seconds, the only values Kahoot accepts
  const DEFAULT_TIME = 30;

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
    return { rows, skipped };
  }

  // "4 need their picture (Q3, Q8, Q19, Q22); 5 have an answer that is too long (...)", one entry per reason.
  function summarise(skipped) {
    const by = new Map();
    skipped.forEach((s) => by.set(s.reason, [...(by.get(s.reason) || []), s.n]));
    return [...by].map(([reason, ns]) => ({ reason, count: ns.length, numbers: ns }));
  }

  const api = { LIMITS, TIME_LIMITS, DEFAULT_TIME, check, plan, summarise, parse, clean, superscripts };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.PaperKahoot = api;
})(typeof window !== "undefined" ? window : globalThis);
