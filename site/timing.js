/* Paper length and time: the one place that turns questions or marks into minutes, and minutes back into a size.

   Pure functions with no page code, so tests/timing_check.mjs can run them in Node. app.js and the cover pages
   use these instead of working the ratios out themselves, so the length chosen, the size of the test built and
   the time printed on the cover can never disagree.

   The ratios are the real exam's:
   - Paper 2 (multiple choice): 40 questions in 45 minutes.
   - Structured papers: bank.minutes_per_mark from config.yaml (Paper 4 = 1.0, Paper 6 = 1.5); 1.5 if a bank has none. */
(function (root) {
  "use strict";

  const LENGTHS = [30, 45, 60];                  // the lengths offered, in minutes
  const MCQ_PER_QUESTION = 45 / 40;              // minutes per multiple-choice question
  const DEFAULT_PER_MARK = 1.5;                  // minutes per mark when a structured bank doesn't say
  const UNKNOWN_MARKS_PER_QUESTION = 10;         // a guess, for structured questions that haven't been tagged with marks
  // Mixed tests: how the time is shared between the kinds of paper ticked (normalised to the ones ticked).
  const MIXED_SHARE = { mcq: 0.3, theory: 0.5, practical: 0.3 };

  const isMCQ = (bank) => bank.kind === "mcq";
  // "mcq", "theory" or "practical".
  const focusOf = (bank) => (isMCQ(bank) ? "mcq" : bank.focus === "theory" ? "theory" : "practical");
  // Minutes for one question (multiple choice) or one mark (structured).
  const perUnit = (bank) => (isMCQ(bank) ? MCQ_PER_QUESTION : bank.minutes_per_mark || DEFAULT_PER_MARK);
  const round5 = (m) => Math.max(5, Math.ceil(m / 5) * 5);

  // Unrounded minutes for `count` questions of this bank. `marks` is their total (null if some are untagged).
  function rawMinutes(bank, count, marks) {
    if (isMCQ(bank)) return count * MCQ_PER_QUESTION;
    return (marks || count * UNKNOWN_MARKS_PER_QUESTION) * perUnit(bank);
  }
  // The time to print for a paper: the exam's time for these questions, to the next 5 minutes.
  const minutesFor = (bank, count, marks) => round5(rawMinutes(bank, count, marks));
  // Mixed test: sections is [{bank, count, marks}]; the sections' times are added before rounding.
  const minutesForSections = (sections) => round5(sections.reduce((a, s) => a + rawMinutes(s.bank, s.count, s.marks), 0));

  // How many questions (multiple choice) or marks (structured) fit in `minutes`, to the nearest 5.
  const sizeFor = (bank, minutes) => Math.max(5, Math.round(minutes / perUnit(bank) / 5) * 5);
  // Mixed test: the size of each section for `minutes` in all. banks is the papers ticked; returns {bankKey: size}.
  function mixedSizes(banks, minutes) {
    const share = banks.reduce((a, b) => a + MIXED_SHARE[focusOf(b)], 0) || 1;
    const out = {};
    banks.forEach((b) => { out[b.key] = sizeFor(b, (minutes * MIXED_SHARE[focusOf(b)]) / share); });
    return out;
  }

  // Words for a time: 45 -> "45 minutes", 60 -> "1 hour", 75 -> "1 hour 15 minutes".
  function words(minutes) {
    const h = Math.floor(minutes / 60), m = minutes % 60;
    const hour = h ? `${h} hour${h === 1 ? "" : "s"}` : "";
    const min = m || !h ? `${m} minute${m === 1 ? "" : "s"}` : "";
    return [hour, min].filter(Boolean).join(" ");
  }

  const api = { LENGTHS, MIXED_SHARE, focusOf, perUnit, round5, rawMinutes, minutesFor, minutesForSections,
                sizeFor, mixedSizes, words };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.Timing = api;
})(typeof window !== "undefined" ? window : globalThis);
