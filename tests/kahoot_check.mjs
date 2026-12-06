// Runs site/kahoot.js on the real Paper 2 banks and checks the rows it would export.
// Called by tests/test_kahoot.py; prints a JSON summary, exits 1 with a list of problems if any check fails.
import { createRequire } from "node:module";
import { readFileSync, existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const K = require(join(SITE, "kahoot.js"));
const problems = [];
const check = (ok, msg) => { if (!ok) problems.push(msg); };

// ---- small known cases
const q = (text, answer = "B") => ({ id: "x", answer, tag: { text } });
const ok = (text, answer) => K.check(q(text, answer));
let r = ok("Which two elements make up most of the Sun?\nA carbon and oxygen\nB hydrogen and helium\nC helium and carbon\nD hydrogen and oxygen");
check(r.ok && r.row.correct === 2 && r.row.answers[1] === "hydrogen and helium", "simple question not parsed");
r = ok("Which is a vector? A speed B mass C force D time", "C");
check(r.ok && r.row.correct === 3 && r.row.question === "Which is a vector?", "options on one line not parsed");
r = ok("What are the units of acceleration?\nA m/s^2\nB m s^-1\nC N\nD J");
check(r.ok && r.row.answers[0] === "m/s²" && r.row.answers[1] === "m s⁻¹", `superscripts: ${JSON.stringify(r.row)}`);
check(K.superscripts("x^(2) and 3^a") === "x² and 3^a", "superscripts outside digits should be left as typed");
check(ok("Radon ^219 _86 Rn decays. Which?\nA a\nB b\nC c\nD d").reason === "notation Kahoot can't show", "nuclide markup not rejected");
check(!ok("Q?\nA a\nB b\nC c\nD d", "E").ok && ok("Q?\nA a\nB b\nC c\nD d", null).reason === "no answer", "missing answer not rejected");
check(ok("The diagram shows a circuit. [Diagram of a circuit] Which? A a B b C c D d").reason === "needs its picture", "picture note not rejected");
check(ok("What is [H+] in acid?\nA a\nB b\nC c\nD d").ok, "a short bracket like [H+] is not a picture note");
check(ok("Which row? [table] A a B b C c D d").reason === "needs its picture", "[table] note not rejected");
check(ok("Which?\nmass | pressure\nA a\nB b\nC c\nD d").reason === "has a table", "bare | table not rejected");
check(ok("Which?\n| | x |\n|---|---|\n| A | y |\nA a\nB b\nC c\nD d").reason === "has a table", "table not rejected");
check(ok("x".repeat(121) + "?\nA a\nB b\nC c\nD d").reason === "question too long", "long question not rejected");
check(ok("Short?\nA a\nB b\nC c\nD " + "y".repeat(76)).reason === "an answer is too long", "long answer not rejected");
check(ok("x".repeat(120) + "\nA " + "y".repeat(75) + "\nB b\nC c\nD d").ok, "limits are inclusive (120 and 75 fit)");
check(!K.check({ id: "n", answer: "A", tag: null }).ok, "question with no tag should be rejected");
let threw = false; try { K.plan([], { time: 25 }); } catch { threw = true; }
check(threw, "an invalid time limit should be refused");
const p = K.plan([{ q: q("Q?\nA a\nB b\nC c\nD d"), n: 3 }, { q: q("no options here"), n: 4 }], { time: 20 });
check(p.rows.length === 1 && p.rows[0].n === 3 && p.rows[0].time === 20 && p.skipped[0].n === 4, "plan() keeps paper numbers and the time limit");

// ---- the real banks
const BANKS = [["physics-p2", "data"], ["biology-p2", "data/biology/p2"]];
const summary = [];
let physicsRows = [];
for (const [name, dir] of BANKS) {
  const qf = join(SITE, dir, "questions.json"), tf = join(SITE, dir, "tags.json");
  if (!existsSync(qf) || !existsSync(tf)) continue;
  const qd = JSON.parse(readFileSync(qf, "utf8")), tags = JSON.parse(readFileSync(tf, "utf8"));
  const qs = (qd.questions || qd).map((x) => ({ ...x, tag: tags[x.id] || null }));
  const out = K.plan(qs);
  const fits = qs.filter((x) => K.check(x).ok).length;            // before the 200-question cap
  summary.push({ bank: name, questions: qs.length, fit: fits, in_one_file: out.rows.length, left_out: K.summarise(out.skipped).map((s) => `${s.reason}: ${s.count}`) });
  for (const row of out.rows) {
    const id = row.id;
    check(row.question.length <= K.LIMITS.question, `${id}: question over ${K.LIMITS.question} characters`);
    check(row.answers.length === 4 && row.answers.every((a) => a && a.length <= K.LIMITS.answer), `${id}: answers missing or too long`);
    check(row.correct >= 1 && row.correct <= 4, `${id}: correct answer number ${row.correct}`);
    check(!/[\n|\[\]^_]/.test(row.question + row.answers.join("")), `${id}: leftover line break, table bar or [note]: ${row.question}`);
    check(new Set(row.answers).size >= 3, `${id}: answers look the same: ${row.answers.join(" / ")}`);
  }
  check(out.rows.length + out.skipped.length === qs.length, `${name}: rows and left-out questions don't add up`);
  check(out.rows.length <= K.MAX_QUESTIONS, `${name}: more than ${K.MAX_QUESTIONS} rows`);
  // Guard against the parser quietly breaking: roughly 13% (physics) and 30% (biology) of questions fit.
  const min = name === "physics-p2" ? 150 : 400;
  check(fits >= min, `${name}: only ${fits} questions fit, expected at least ${min}`);
  if (name === "physics-p2") physicsRows = out.rows;
}
check(summary.length > 0, "no question banks were found");

// ---- the .xlsx file: written into Kahoot's template; tests/test_kahoot.py reads it back with openpyxl
const JSZip = require("jszip");
const template = readFileSync(join(SITE, "kahoot-template.xlsx"));
const sample = physicsRows.slice(0, 12);
sample[0] = { ...sample[0], question: 'Is 5 < 6 & "quoted" <b>bold</b>?', answers: ["a & b", "<c>", "d \" e", "f 'g'"], correct: 2, time: 20 };
if (process.env.KAHOOT_OUT) {
  const { writeFileSync } = await import("node:fs");
  writeFileSync(process.env.KAHOOT_OUT, await K.writeXlsx(sample, template, JSZip));
  writeFileSync(process.env.KAHOOT_OUT + ".json", JSON.stringify(sample));
}
let refused = false;
try { await K.writeXlsx([], template, JSZip); } catch { refused = true; }
check(refused, "an empty file should be refused");
try { await K.writeXlsx(Array(201).fill(sample[1]), template, JSZip); check(false, "201 rows should be refused"); } catch { /* expected */ }
console.log(JSON.stringify({ summary, problems }, null, 1));
process.exit(problems.length ? 1 : 0);
