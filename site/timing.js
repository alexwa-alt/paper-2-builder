/* Paper time: the one place that turns questions or marks into minutes.

   Pure functions with no page code, so tests/timing_check.mjs can run them in Node. app.js and the cover pages
   use these instead of working the ratios out themselves, so the marks of a paper and the time printed on its
   cover can never disagree. The time is never typed in: it follows from the questions.

   The ratios are the official CAIE papers' (Physics, Chemistry and Biology alike):
   - Paper 2 (multiple choice): 40 questions in 45 minutes.
   - Paper 4 (theory, Extended):  80 marks in 1 hour 15 minutes.
   - Paper 6 (alternative to practical): 40 marks in 1 hour.
   A paper of the official size therefore gets exactly the official time; a shorter or longer one gets the same
   pace, to the next 5 minutes. */
(function (root) {
  "use strict";

  const OFFICIAL = {
    mcq: { size: 40, minutes: 45 },          // questions
    theory: { size: 80, minutes: 75 },       // marks
    practical: { size: 40, minutes: 60 },    // marks
  };
  const UNKNOWN_MARKS_PER_QUESTION = 10;     // a guess, for structured questions that haven't been tagged with marks

  const isMCQ = (bank) => bank.kind === "mcq";
  // "mcq", "theory" or "practical".
  const focusOf = (bank) => (isMCQ(bank) ? "mcq" : bank.focus === "theory" ? "theory" : "practical");
  const officialOf = (bank) => OFFICIAL[focusOf(bank)];
  // Minutes for one question (multiple choice) or one mark (structured), at the official pace.
  const perUnit = (bank) => { const o = officialOf(bank); return o.minutes / o.size; };
  const round5 = (m) => Math.max(5, Math.ceil(m / 5) * 5);

  // Unrounded minutes for `count` questions of this bank. `marks` is their total (null if some are untagged).
  const rawMinutes = (bank, count, marks) =>
    (isMCQ(bank) ? count : marks || count * UNKNOWN_MARKS_PER_QUESTION) * perUnit(bank);
  // The time to print for a paper, to the next 5 minutes.
  const minutesFor = (bank, count, marks) => round5(rawMinutes(bank, count, marks));
  // Mixed test: sections is [{bank, count, marks}]; the sections' times are added before rounding.
  const minutesForSections = (sections) => round5(sections.reduce((a, s) => a + rawMinutes(s.bank, s.count, s.marks), 0));

  // The quick "balanced mix" split of a total between the papers: about 30% multiple choice (questions, one mark
  // each), 50% Paper 4 and 20% Paper 6, each to a multiple of 5 and at least 5; Paper 4 takes the remainder, so the
  // three add up to the total rounded to the nearest 5 (at least 15).
  const BALANCED_SHARE = { p2: 0.3, p6: 0.2 };
  function balancedSplit(total) {
    const t = Math.max(15, Math.round(total / 5) * 5);
    const part = (share) => Math.max(5, Math.round((t * share) / 5) * 5);
    const p2 = part(BALANCED_SHARE.p2), p6 = part(BALANCED_SHARE.p6);
    return { p2, p4: Math.max(5, t - p2 - p6), p6 };
  }

  // Words for a time: 45 -> "45 minutes", 60 -> "1 hour", 75 -> "1 hour 15 minutes".
  function words(minutes) {
    const h = Math.floor(minutes / 60), m = minutes % 60;
    const hour = h ? `${h} hour${h === 1 ? "" : "s"}` : "";
    const min = m || !h ? `${m} minute${m === 1 ? "" : "s"}` : "";
    return [hour, min].filter(Boolean).join(" ");
  }

  const api = { OFFICIAL, focusOf, officialOf, perUnit, round5, rawMinutes, minutesFor, minutesForSections, balancedSplit, words };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.Timing = api;
})(typeof window !== "undefined" ? window : globalThis);
