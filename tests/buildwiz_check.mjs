// Checks the "Build a test" wizard definition (site/wz-build.js) with the step machine and the task manager, in Node,
// using a stand-in host. Called by tests/test_buildwiz.py. Prints {"problems": [...]}.
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const W = require(join(SITE, "wizard.js"));
const T = require(join(SITE, "wiztasks.js"));
const B = require(join(SITE, "wz-build.js"));
const problems = [];
const eq = (got, want, what) => { const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) problems.push(`${what}: got ${a}, expected ${b}`); };

const calls = { catalog: [], build: [] };
const host = {
  subjects: () => [{ key: "physics", name: "Physics" }, { key: "chemistry", name: "Chemistry" }],
  catalog: async (k) => { calls.catalog.push(k); return { chapters: [{ num: "1", title: "Motion", count: 30 }, { num: "2", title: "Thermal", count: 20 }], papers: { p2: true, p4: true, p6: k === "physics" } }; },
  supply: (k, ch) => ({ p2: 50, p4: 60, p6: 30, method: k === "physics" ? { count: 3, marks: [6, 7, 8] } : { count: 0, marks: [] } }),
  estimate: (k, sizes, mm) => ({ marks: sizes.p2 + sizes.p4 + sizes.p6 + mm, minutes: 45, papers: Object.values(sizes).filter((x) => x > 0).length + (mm && !sizes.p6 ? 1 : 0) }),
  build: async (spec) => { calls.build.push(spec); return { ok: true, message: "Built." }; },
};

const def = B.definition(host, { subject: "physics" });
const m = W.createMachine(def);
eq(m.step().id, "subject", "starts at the subject");
eq(m.get("subject"), "physics", "last subject is remembered");
eq(def.steps.find((s) => s.id === "subject").starts, ["catalog"], "choosing the subject starts loading the questions");
eq(def.steps.find((s) => s.id === "topics").needs, ["catalog"], "the topics screen waits for them");

// Run the loading task as the engine would.
const mgr = T.createTaskManager(def.tasks, { getAnswers: () => m.answers });
mgr.start("catalog");
await new Promise((r) => setTimeout(r, 50));
eq(mgr.get("catalog").status, "done", "the questions load");
eq(calls.catalog, ["physics"], "the catalog was asked for physics");

m.next();
eq(m.step().id, "topics", "then topics");
eq(m.get("scope"), "all", "whole syllabus by default");
eq(m.fields().map((f) => f.name), ["scope"], "the topic list is hidden for the whole syllabus");
m.set("scope", "some");
eq(m.fields().map((f) => f.name), ["scope", "chapters"], "topic list appears");
eq(m.next().ok, false, "some topics needs at least one");
m.set("chapters", ["2"]);
eq(m.next().ok, true, "one topic is enough");

eq(m.step().id, "size", "then the size screen");
eq([m.get("p2"), m.get("p4"), m.get("p6"), m.get("method")], [0, 40, 0, undefined], "defaults: Paper 2 = 0, Paper 4 = 40 marks, Paper 6 = 0, method off");
eq(m.fields().map((f) => f.name), ["p2", "p4", "p6", "method", undefined], "three spinners, the method tick box, and the note");
const note = def.steps.find((s) => s.id === "size").fields.at(-1).text(m.answers);
if (!/40 marks/.test(note) || !/60 marks of Paper 4/.test(note)) problems.push(`size note should show the total and what is available, got: ${note}`);
m.set("p4", 0);
eq(m.next().ok, false, "everything at 0 is refused");
m.set("method", true);
eq(m.next().ok, true, "a method question alone is a test");
m.back();
m.set("method", false); m.set("p4", 80);
const note2 = def.steps.find((s) => s.id === "size").fields.at(-1).text(m.answers);
if (!/only 60 marks/.test(note2)) problems.push(`size note should warn when the topics are short, got: ${note2}`);
m.set("p4", 40); m.set("p2", 10); m.set("p6", 10); m.set("method", true);
const note3 = def.steps.find((s) => s.id === "size").fields.at(-1).text(m.answers);
if (!/10 questions of Paper 2|50 questions of Paper 2/.test(note3)) problems.push(`note should describe availability, got: ${note3}`);
eq(m.next().ok, true, "mixed sizes are fine");
eq(m.step().id, "options", "then the last choices");
eq(m.get("unseen"), true, "unseen questions preferred by default");
m.set("title", "  End of unit  ");
m.next();
eq(m.isLast(), true, "the summary is last");
const rows = def.steps.at(-1).fields[0].rows(m.answers).map((r) => r.join(": "));
if (!rows.some((r) => /Paper 2: 10 questions, Paper 4: 40 marks, Paper 6: 10 marks, a method question to finish/.test(r))) problems.push(`summary should list the papers: ${rows}`);
await def.onFinish(m.answers);
eq(calls.build.at(-1), { subject: "physics", chapters: ["2"], sizes: { p2: 10, p4: 40, p6: 10 }, method: true, unseen: true, title: "End of unit" }, "what the builder is asked for");

// A subject with no Paper 6 gets no Paper 6 spinner or method question, and cannot ask for them.
const m2 = W.createMachine(def);
m2.set("subject", "chemistry");
host.catalog("chemistry").then((c) => { /* the task would store this */ });
const mgr2 = T.createTaskManager(def.tasks, { getAnswers: () => m2.answers });
mgr2.start("catalog"); await new Promise((r) => setTimeout(r, 50));
m2.next(); m2.next();
eq(m2.fields().map((f) => f.name), ["p2", "p4", undefined], "chemistry has no Paper 6 here");
m2.set("p6", 20); m2.set("method", true);
await def.onFinish(m2.answers);
eq(calls.build.at(-1).sizes, { p2: 0, p4: 40, p6: 0 }, "hidden papers are not built");
eq(calls.build.at(-1).method, false, "no method question without Paper 6");

eq(B.methodMarksOf({ marks: [8, 6, 7] }), 7, "typical method marks is the middle one");
eq(B.methodMarksOf({ marks: [] }), 0, "none means 0");
console.log(JSON.stringify({ problems }));
