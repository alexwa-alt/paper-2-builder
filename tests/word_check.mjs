// Builds Word files with site/word.js from small sample papers and checks what is inside them.
// Called by tests/test_word.py; prints a JSON summary, exits 1 with a list of problems if any check fails.
import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { makeWindow, sampleQuestions } from "./site_env.mjs";

const require = createRequire(import.meta.url);
const JSZip = require("jszip");
const OUT = process.env.WORD_OUT;                                   // optional folder to keep the files in
const problems = [];
const check = (ok, msg) => { if (!ok) problems.push(msg); };

const { window } = makeWindow({ files: ["paper.js", "word.js"], docx: true });
const base = { subject: "physics", subjectName: "Physics", code: "0625", minutes: 45, returnBuffer: true };
const mcq = (n) => ({ kind: "mcq", name: "Multiple choice", questions: sampleQuestions("mcq", n) });
const theory = (n) => ({ kind: "structured", name: "Theory", questions: sampleQuestions("structured", n) });

async function inspect(label, sections, opts, want) {
  const buf = await window.PaperWord.build(sections, { ...base, title: `Test ${label}`, ...opts });
  if (OUT) { mkdirSync(OUT, { recursive: true }); writeFileSync(join(OUT, `${label}.docx`), buf); }
  const zip = await JSZip.loadAsync(buf);
  const xml = await zip.file("word/document.xml").async("string");
  const media = Object.keys(zip.files).filter((f) => f.startsWith("word/media/"));
  const drawings = (xml.match(/<w:drawing>/g) || []).length;
  const plain = xml.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
  check(drawings === want.drawings, `${label}: ${drawings} pictures in the document, expected ${want.drawings}`);
  check(want.drawings === 0 || media.length > 0, `${label}: no picture files in the .docx`);
  for (const t of want.has || []) check(plain.includes(t), `${label}: text "${t}" is missing`);
  for (const t of want.lacks || []) check(!plain.includes(t), `${label}: text "${t}" should not be there`);
  check((xml.match(/<w:sectPr/g) || []).length === want.sections, `${label}: ${(xml.match(/<w:sectPr/g) || []).length} Word sections, expected ${want.sections}`);
  return { label, bytes: buf.length, drawings, sections: want.sections };
}

const summary = [];
// Paper 2, with everything.
summary.push(await inspect("mcq-full", [mcq(12)], { cover: true, key: true, refs: true }, {
  drawings: 12, sections: 3,
  has: ["Instructions", "Information", "Time allowed: 45 minutes", "Your answers", "Answer key", "0625_w22_qp_22 Q1", "For each question there are four possible answers"],
  lacks: ["Mark schemes", "For the marker"],
}));
// Paper 2, bare: just the questions.
summary.push(await inspect("mcq-bare", [mcq(5)], { cover: false, key: false, refs: false }, {
  drawings: 5, sections: 1, lacks: ["Instructions", "Answer key", "0625_w22_qp_22"],
}));
// Paper 4: pictures for every page of every question, plus mark schemes.
summary.push(await inspect("p4-full", [theory(4)], { cover: true, key: true, refs: false, paperName: "Theory (Extended)" }, {
  drawings: 6 + 4, sections: 3,
  has: ["Mark schemes", "Question 1", "Question 4", "For the marker", "The total mark for this paper is", "Theory (Extended)"],
  lacks: ["Answer key"],
}));
// Mixed: Section A multiple choice then Section B theory, one answer key and one set of mark schemes.
summary.push(await inspect("mixed", [mcq(8), theory(3)], { mixed: true, cover: true, key: true, refs: false, paperName: "Mixed test" }, {
  drawings: 8 + 4 + 3, sections: 4,
  has: ["Section A: Multiple choice", "Section B: Theory", "Answer questions 1 to 8", "Answer key: Section A", "Mark schemes", "Question 9",
        "Section A answers", "The total mark for this test is", "Take the weight of 1.0 kg"],
  lacks: [],
}));
// Shuffled copy: everything twice (pictures, cover, answer key), mark schemes once.
summary.push(await inspect("mcq-shuffled", [mcq(12)], { cover: true, key: true, shuffle: true }, {
  drawings: 24, sections: 6,
  has: ["Test mcq-shuffled (Version A)", "Test mcq-shuffled (Version B)", "Answer key: Version A", "Answer key: Version B"],
}));
summary.push(await inspect("mixed-shuffled", [mcq(8), theory(3)], { mixed: true, cover: true, key: true, shuffle: true, paperName: "Mixed test" }, {
  drawings: (8 + 4) * 2 + 3, sections: 7,       // mark schemes (3 pictures) once
  has: ["(Version A)", "(Version B)", "Answer key: Version A, Section A", "Answer key: Version B, Section A", "Mark schemes"],
}));
// Mark scheme only: no cover, no question pictures, just the key and the mark schemes.
summary.push(await inspect("mcq-marks-only", [mcq(6)], { cover: true, key: false, markOnly: true }, {
  drawings: 0, sections: 1, has: ["Answer key"], lacks: ["Instructions", "Your answers"],
}));
summary.push(await inspect("mixed-marks-only", [mcq(8), theory(3)], { mixed: true, cover: true, markOnly: true, paperName: "Mixed test" }, {
  drawings: 3, sections: 2, has: ["Answer key: Section A", "Mark schemes", "Question 9"], lacks: ["Instructions", "Section B: Theory", "Take the weight of 1.0 kg"],
}));
// A shuffled copy of a single question is refused, not silently skipped.
{
  let refused = false;
  try { await window.PaperWord.build([mcq(1)], { ...base, title: "x", shuffle: true }); } catch { refused = true; }
  check(refused, "a shuffled copy of one question should be refused");
}
// Biology has no gravity line.
summary.push(await inspect("bio", [mcq(3)], { cover: true, key: false, subject: "biology", subjectName: "Biology", code: "0610" }, {
  drawings: 3, sections: 2, has: ["Cambridge IGCSE Biology 0610"], lacks: ["Take the weight of 1.0 kg"],
}));

console.log(JSON.stringify({ summary, problems }, null, 1));
process.exit(problems.length ? 1 : 0);
