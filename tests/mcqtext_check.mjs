// Checks site/mcqtext.js (option shuffling for Version B) in Node: the pure pieces, and PDF/Word builds that use it
// with a fake "drawing" function (the real one needs a browser canvas). Called by tests/test_shuffle.py.
import { createRequire } from "node:module";
import { makeWindow, sampleQuestions } from "./site_env.mjs";

const require = createRequire(import.meta.url);
const JSZip = require("jszip");
const problems = [];
const check = (ok, msg) => { if (!ok) problems.push(msg); };

const { window } = makeWindow({ files: ["paper.js", "word.js", "mcqtext.js"], docx: true });
const M = window.MCQText, P = window.PaperPDF;

// ---- markup
const runs = M.parseMarkup("H_{2}O and 10^{-3} m");
check(JSON.stringify(runs.map((r) => [r.t, r.m])) === JSON.stringify([["H", "n"], ["2", "sub"], ["O and 10", "n"], ["-3", "sup"], [" m", "n"]]),
  `parseMarkup gave ${JSON.stringify(runs)}`);
check(M.parseMarkup("plain").length === 1 && M.parseMarkup("").length === 0, "parseMarkup of plain/empty text");

// ---- line breaking (every character 1 wide; sub/superscripts count the same)
const measure = (t) => t.length;
const lines = M.wrapWords(M.parseMarkup("aaa bbb H_{2}O ccc"), measure, 8);
check(lines.length >= 2, "wrapWords did not break the line");
check(lines.every((l) => l.w <= 8), "a wrapped line is wider than allowed");
const joined = lines.map((l) => l.pieces.map((p) => p.t).join("")).join(" ");
check(joined.replace(/\s/g, "") === "aaabbbH2Occc", `wrapWords lost text: ${joined}`);
check(M.wrapWords(M.parseMarkup("H_{2}O"), measure, 3).length === 1, "H_{2}O must stay in one piece (one word)");
check(M.wrapWords([{ t: "averyveryverylongword", m: "n" }], measure, 5).length === 1, "an over-long word should still be placed");

// ---- stems with statements and lists
const paras = M.stemParagraphs("Intro.\n\n1 First statement\n2 Second\n- bullet\n\n");
check(JSON.stringify(paras) === JSON.stringify([{ label: "", text: "Intro." }, { blank: true }, { label: "1", text: "First statement" },
  { label: "2", text: "Second" }, { label: "\u2022", text: "bullet" }]), `stemParagraphs gave ${JSON.stringify(paras)}`);

// ---- picking the new order
const rng0 = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
const seen = new Set();
for (let t = 0; t < 2000; t++) {
  const right = t % 4, avoid = "ABCD"[(t >> 2) % 4];
  const { order, letter } = M.pickLetters(right, avoid, rng0);
  check([...order].sort().join("") === "0123", `order is not a permutation: ${order}`);
  check(letter !== avoid, `the new letter ${letter} equals the original ${avoid}`);
  check(order["ABCD".indexOf(letter)] === right, "the right answer is not at the letter it claims");
  seen.add(letter);
}
check(seen.size === 4, "every letter should be used");
check(M.pickLetters(0, undefined, rng0).order.length === 4, "no avoid letter should still work");

// ---- which questions can be re-typeset
const qs = sampleQuestions("mcq", 8);
const texts = Object.fromEntries(qs.slice(0, 5).map((q, i) => [q.id, { stem: `Stem ${i}`, options: ["w", "x", "y", "z"].map((o) => `${o}${i}`) }]));
check(M.usable(qs[0], texts) && !M.usable(qs[6], texts), "usable: text present / absent");
check(!M.usable({ ...qs[0], reserved: true }, texts) && !M.usable({ ...qs[0], generated: true }, texts), "reserved and AI-written questions must never be re-typeset");
check(!M.usable({ ...qs[0], answer: null }, texts) && !M.usable({ ...qs[0], pages: [qs[0].pages[0], qs[0].pages[0]] }, texts), "no answer / two pages");
check(!M.usable(qs[0], { [qs[0].id]: { stem: "s", options: ["a", "b", "c"] } }), "three options");

// ---- the hook on a real list: right answer follows the text, unsafe questions untouched
const drawn = [];
const draw = async (stem, options) => { drawn.push({ stem, options }); return { url: `images/t/retyped-${drawn.length}.png`, w_mm: 120, h_mm: 30 }; };
const hook = M.hook({ bank: texts }, () => "bank", { rng: rng0, draw });
const orig = qs.map((q) => q.answer);
const out = await hook.apply(qs, orig);
check(out.length === 8 && out.every((q, i) => q.id === qs[i].id), "apply changed the order or length");
check(out.slice(0, 5).every((q) => q.retyped) && out.slice(5).every((q) => !q.retyped && q.pages === qs[out.indexOf(q)].pages), "only questions with text are re-typeset");
out.slice(0, 5).forEach((q, i) => {
  const d = drawn[i], i0 = Number(d.stem.split(" ")[1]);
  const correctText = texts[q.id].options["ABCD".indexOf(qs[i].answer)];
  check(d.options["ABCD".indexOf(q.answer)] === correctText, `question ${i}: the new answer letter does not point at the right option`);
  check(q.answer !== orig[i], `question ${i}: the answer letter did not change`);
  check(q.pages[0].image.startsWith("images/t/retyped-"), "retyped question has no new picture");
});
const st = M.lastStats();
check(st.total === 8 && st.shuffled === 5, `stats ${JSON.stringify(st)}`);

// ---- the question shuffle counts matches only for questions whose letter stays
const same = sampleQuestions("mcq", 20).map((q) => ({ ...q, answer: "A" }));      // every answer A: matches unavoidable...
const allSafe = P.shuffleOrder(same, undefined, 50, () => true);
check(allSafe.length === 20 && allSafe.every((q, i) => q.id !== same[i].id), "shuffle with safe(): nothing may keep its place");

// ---- a PDF and a Word file using it
const base = { subject: "physics", subjectName: "Physics", code: "0625", minutes: 45, cover: true, key: true, title: "T", shuffle: true, kind: "mcq" };
{
  drawn.length = 0;
  const o = { ...base, returnDoc: true, retypeset: M.hook({ bank: texts }, () => "bank", { rng: rng0, draw }) };
  await P.build(qs, o);
  check(o.doc.getNumberOfPages() >= 5, "PDF with Version B options shuffled is too short");
  check(drawn.length === 5, `PDF: ${drawn.length} questions drawn, expected 5`);
}
{
  drawn.length = 0;
  const secs = [{ kind: "mcq", name: "MC", questions: qs }, { kind: "structured", name: "T", questions: sampleQuestions("structured", 2) }];
  const o = { ...base, mixed: true, returnDoc: true, retypeset: M.hook({ bank: texts }, () => "bank", { rng: rng0, draw }) };
  await P.buildMixed(secs, o);
  check(drawn.length === 5, `mixed PDF: ${drawn.length} drawn, expected 5`);
}
{
  drawn.length = 0;
  const buf = await window.PaperWord.build([{ kind: "mcq", name: "MC", questions: qs }],
    { ...base, returnBuffer: true, retypeset: M.hook({ bank: texts }, () => "bank", { rng: rng0, draw }) });
  const xml = await (await JSZip.loadAsync(buf)).file("word/document.xml").async("string");
  check(drawn.length === 5, `Word: ${drawn.length} drawn, expected 5`);
  check((xml.match(/<w:drawing>/g) || []).length === 16, "Word: both versions should have 8 pictures each");
}
// Without a hook nothing changes: order-only shuffle still works.
{
  const o = { ...base, returnDoc: true };
  await P.build(qs, o);
  check(o.doc.getNumberOfPages() >= 5, "order-only shuffle broke");
}

console.log(JSON.stringify({ problems }, null, 1));
process.exit(problems.length ? 1 : 0);
