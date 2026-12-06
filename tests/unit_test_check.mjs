// Runs site/unittest.js on the real question banks for every unit and test length, and checks the results.
// Called by tests/test_unit_test.py; prints a JSON summary, exits 1 with a list of problems if any check fails.
import { createRequire } from "node:module";
import { readFileSync, existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const UnitTest = require(join(SITE, "unittest.js"));

// Target sizes tried for each kind of paper: questions for Paper 2, marks for Papers 4 and 6, up to the official size.
const SIZES = { mcq: [10, 25, 40], theory: [30, 60, 80], practical: [20, 30, 40] };

// A small seeded random-number generator, so a failure can be repeated.
function seeded(seed) {
  return () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 2 ** 32; };
}

// The same preparation app.js does in loadBank (minus AI questions and staff mode).
function loadBank(bank) {
  const qfile = join(SITE, bank.data, "questions.json");
  if (!existsSync(qfile)) return null;
  const qdata = JSON.parse(readFileSync(qfile, "utf8"));
  const tfile = join(SITE, bank.data, "tags.json");
  const tags = existsSync(tfile) ? JSON.parse(readFileSync(tfile, "utf8")) : {};
  const qs = [];
  for (const q of qdata.questions || []) {
    const t = tags[q.id];
    const tag = t && t.status === "done" ? t : null;
    if (tag?.repeat_of) continue;
    q.tag = tag;
    q.effSection = tag && tag.section_ok === false && tag.suggested_section ? tag.suggested_section : q.section;
    q.kinds = tag ? (tag.skills || tag.types || [tag.type]) : [];
    qs.push(q);
  }
  return { qs, sections: qdata.sections || [] };
}

// The largest total of marks at most `target` that some set of the questions can make (subset sum).
function bestTotal(qs, target) {
  let can = new Set([0]);
  for (const q of qs) {
    const m = q.tag?.marks || 0;
    if (!m) continue;
    for (const s of [...can]) if (s + m <= target) can.add(s + m);
  }
  return Math.max(...can);
}

const topicOf = (q) => String(q.effSection || q.section || q.chapter || "?").split(".")[0];
const manifest = JSON.parse(readFileSync(join(SITE, "data", "manifest.json"), "utf8"));
const problems = [], summary = [];
let seed = 1;

for (const subject of manifest.subjects) {
  for (const bank of subject.banks) {
    const data = loadBank(bank);
    if (!data || !data.qs.length) continue;
    const kind = bank.kind === "mcq" ? "mcq" : "structured";
    const lengths = SIZES[bank.kind === "mcq" ? "mcq" : bank.focus === "theory" ? "theory" : "practical"];
    const order = data.sections.map((s) => s.code);
    const units = [...new Set(data.qs.map(topicOf))];
    let exact = 0, builds = 0;
    for (const unit of units) {
      const pool = data.qs.filter((q) => topicOf(q) === unit);
      const cap = UnitTest.capacity(pool, kind);
      for (const size of lengths) {
        const where = `${bank.key} unit ${unit} size ${size}`;
        const rand = seeded(seed++);
        const a = UnitTest.build(pool, { kind, size, sectionOrder: order, rand });
        builds++;
        const ids = new Set(a.ids);
        if (ids.size !== a.ids.length) problems.push(`${where}: a question appears twice`);
        if (a.ids.some((id) => topicOf(pool.find((q) => q.id === id) || {}) !== unit)) {
          problems.push(`${where}: a question from another unit`);
        }
        if (kind === "mcq") {
          if (a.count !== Math.min(size, pool.length)) problems.push(`${where}: ${a.count} questions`);
          const secs = new Set(pool.map((q) => q.effSection));
          if (secs.size <= size && a.sections !== secs.size) {
            problems.push(`${where}: covers ${a.sections} of ${secs.size} sections`);
          }
          if (a.count === size) exact++;
        } else {
          const best = bestTotal(pool, size);
          const shortest = Math.min(...pool.filter((q) => q.tag?.marks).map((q) => q.tag.marks));
          if (a.marks > size && !(a.over && a.marks === shortest)) problems.push(`${where}: ${a.marks} marks is over ${size}`);
          if (!a.over && a.marks < best - 1) problems.push(`${where}: only ${a.marks} marks, ${best} possible`);
          if (a.marks === best) exact++;
        }
        // Syllabus order of sections.
        const pos = a.ids.map((id) => {
          const i = order.indexOf(pool.find((q) => q.id === id).effSection);
          return i < 0 ? 1e6 : i;
        });
        if (pos.some((p, i) => i && p < pos[i - 1])) problems.push(`${where}: not in syllabus order`);
        // Version B: no questions in common when the unit has room for two tests.
        const b = UnitTest.build(pool, { kind, size, sectionOrder: order, avoid: ids, rand });
        // A structured test may reuse a question only if the rest of the unit can't get as close to the marks.
        if (b.reused) {
          const rest = pool.filter((q) => !ids.has(q.id));
          const restBest = kind === "mcq" ? Math.min(size, rest.length) : bestTotal(rest, size);
          if (restBest >= b.marks) problems.push(`${where}: version B repeats ${b.reused} questions needlessly`);
        }
      }
    }
    summary.push({ bank: bank.key, units: units.length, builds, exact });
  }
}

// Mixed tests: matching each unit of a subject's first paper to its topic in the other papers.
const matches = [];
for (const subject of manifest.subjects) {
  const banks = subject.banks.map((b) => ({ b, data: loadBank(b), chapters: existsSync(join(SITE, b.data, "questions.json"))
    ? JSON.parse(readFileSync(join(SITE, b.data, "questions.json"), "utf8")).chapters || [] : [] }))
    .filter((x) => x.data && x.data.qs.length);
  if (banks.length < 2) continue;
  const [ref, ...others] = banks;
  for (const ch of ref.chapters) {
    for (const o of others) {
      const num = UnitTest.matchTopic(ref.chapters, ch.num, o.chapters);
      if (num == null) continue;
      const theirs = o.chapters.find((c) => String(c.num) === num);
      const sameTitle = UnitTest.normTitle(theirs.title) === UnitTest.normTitle(ch.title);
      // A match by number must not be a topic that has a different title in the first paper too.
      if (!sameTitle && ref.chapters.some((c) => UnitTest.normTitle(c.title) === UnitTest.normTitle(theirs.title))) {
        problems.push(`${o.b.key}: topic ${num} "${theirs.title}" matched to ${ref.b.key} topic ${ch.num} "${ch.title}"`);
      }
      matches.push(`${subject.key} ${ch.num}→${o.b.key.split("-")[1]} ${num}${sameTitle ? "" : " (by number)"}`);
    }
  }
}
// Known pairs from the real banks: Biology Paper 4 is one topic behind from Enzymes onwards.
const expect = { "biology 14": { p4: "13", p6: "10" }, "biology 5": { p4: "4", p6: "3" }, "physics 1": { p6: "1" } };
for (const [k, want] of Object.entries(expect)) {
  for (const [paper, num] of Object.entries(want)) {
    const hit = matches.find((m) => m.startsWith(`${k}→${paper} `));
    if (hit && hit.split(" ")[2] !== num) problems.push(`expected ${k} to match ${paper} topic ${num}, got ${hit}`);
  }
}
summary.push({ topicMatches: matches.length });

console.log(JSON.stringify({ summary, problems }, null, 1));
process.exit(problems.length ? 1 : 0);
