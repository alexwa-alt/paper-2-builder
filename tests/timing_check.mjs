// Checks site/timing.js: the exam ratios, and that length -> size -> time agree. Called by tests/test_timing.py.
// Prints a JSON list of problems (empty when all is well).
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const T = require(join(SITE, "timing.js"));
const problems = [];
const eq = (got, want, what) => { if (got !== want) problems.push(`${what}: got ${got}, expected ${want}`); };

const mcq = { key: "p2", kind: "mcq", focus: null, minutes_per_mark: null };
const p4 = { key: "p4", kind: "structured", focus: "theory", minutes_per_mark: 1.0 };
const p6 = { key: "p6", kind: "structured", focus: "practical", minutes_per_mark: 1.5 };
const bare = { key: "x", kind: "structured", focus: null, minutes_per_mark: null };

// The real papers.
eq(T.minutesFor(mcq, 40), 45, "40 MCQ questions");
eq(T.minutesFor(p4, 0, 80), 80, "Paper 4, 80 marks");
eq(T.minutesFor(p6, 0, 40), 60, "Paper 6, 40 marks");
eq(T.minutesFor(bare, 0, 40), 60, "structured bank with no ratio falls back to 1.5");
eq(T.minutesFor(p4, 3, null), 30, "untagged questions are guessed at 10 marks each");
eq(T.minutesFor(mcq, 1), 5, "never less than 5 minutes");

// Mixed: sections are added before rounding (45 min + 30 min), not rounded one by one.
eq(T.minutesForSections([{ bank: mcq, count: 20 }, { bank: p4, count: 0, marks: 20 }]), 45, "mixed total");

// Words.
eq(T.words(45), "45 minutes", "words 45");
eq(T.words(60), "1 hour", "words 60");
eq(T.words(80), "1 hour 20 minutes", "words 80");

// Round trip: the size that fits a length takes about that long (within one 5-minute step).
for (const bank of [mcq, p4, p6]) {
  for (const m of T.LENGTHS) {
    const size = T.sizeFor(bank, m);
    const back = bank.kind === "mcq" ? T.minutesFor(bank, size) : T.minutesFor(bank, 0, size);
    if (Math.abs(back - m) > 10) problems.push(`${bank.key}: ${m} min -> size ${size} -> ${back} min`);
  }
}
eq(T.sizeFor(p4, 45), 45, "Paper 4, 45 min is 45 marks");
eq(T.sizeFor(p6, 60), 40, "Paper 6, 60 min is 40 marks");

// Mixed sizes: every ticked paper gets a size; the shares add up to roughly the time asked for.
const sizes = T.mixedSizes([mcq, p4], 60);
const total = T.minutesForSections([{ bank: mcq, count: sizes.p2 }, { bank: p4, count: 0, marks: sizes.p4 }]);
if (Math.abs(total - 60) > 10) problems.push(`mixed 60 min came to ${total}`);
eq(Object.keys(T.mixedSizes([], 60)).length, 0, "no papers ticked");

console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
