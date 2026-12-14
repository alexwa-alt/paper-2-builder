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

const calls = { catalog: [], build: [], aiSend: [], finish: [], vsend: [], versions: [], download: [], timings: [], review: [], plan: [], preview: [] };
const host = {
  subjects: () => [{ key: "physics", name: "Physics" }, { key: "chemistry", name: "Chemistry" }],
  catalog: async (k) => { calls.catalog.push(k); return { chapters: [{ num: "1", title: "Motion", count: 30 }, { num: "2", title: "Thermal", count: 20 }], variants: k === "physics", papers: { p2: true, p4: true, p6: k === "physics" } }; },
  supply: (k, ch) => ({ p2: 50, p4: 60, p6: 30, method: k === "physics" ? { count: 3, marks: [6, 7, 8] } : { count: 0, marks: [] } }),
  estimate: (k, sizes, mm) => ({ marks: sizes.p2 + sizes.p4 + sizes.p6 + mm, minutes: 45, papers: Object.values(sizes).filter((x) => x > 0).length + (mm && !sizes.p6 ? 1 : 0) }),
  build: async (spec) => { calls.build.push(spec); return { ok: true, message: "Built.", reserved: spec.unseen ? 2 : 0, method: spec.method ? { bank: "physics-p6", id: "m1" } : null }; },
  aiSend: async (spec, draft) => { calls.aiSend.push({ spec, draft }); return { ticket: "T", bank: "physics-p2", mixed: false, since: Date.now() }; },
  aiPoll: async () => (host.failAI ? { ok: false, error: "no good" } : { ok: true, order: ["a", "b"], swaps: ["x replaced by y: better"], concerns: [], cost: 0.06 }),
  preview: () => ({ lines: ["Paper 4: 3 questions, 40 marks"], minutes: 40 }),
  finish: async (spec) => { calls.finish.push(spec); return { message: "Done." }; },
  variantsSend: async (spec, o) => { calls.vsend.push(o); return { jobs: [{ bank: "physics-p2", ticket: "V" + calls.vsend.length }], sent: calls.vsend.length === 1 ? ["physics-p2:a"] : ["physics-p2:b"], have: 4, need: 3, usd: 0.05, since: Date.now() }; },
  variantsPoll: async () => ({ ok: true, errors: [], usd: 0.04, calls: 2 }),
  versions: (v) => calls.versions.push(v),
  openVersions: () => {},
  download: async (format, use, what) => { calls.download.push({ format, use, what }); return ""; },
  canKahoot: () => true,
  methodChoices: async () => [],
  setMethod: async () => true,
  reviewMount: async (el, o) => { calls.review.push(o); return { count: () => 1, destroy() { calls.review.push("destroyed"); } }; },
  replacements: async () => [],
  replaceQuestion: async () => true,
  finalPreviewMount: async (el, o) => { calls.preview.push(o); return { destroy() { calls.preview.push("destroyed"); } }; },
  planMount: async (el, o) => { calls.plan.push(o); return { destroy() { calls.plan.push("destroyed"); } }; },
  timings: { median: (k) => (k === "aibuild" ? 90000 : null), add: (k, ms) => calls.timings.push([k, ms]) },
};

const def = B.definition(host, { subject: "physics" }, { pollFirstMs: 10, pollMs: 10, variantFirstMs: 10, variantPollMs: 10 });
const m = W.createMachine(def);
eq(m.step().id, "subject", "starts at the subject");
eq(m.get("subject"), "physics", "last subject is remembered");
eq(def.steps.find((s) => s.id === "subject").starts, ["catalog"], "choosing the subject starts loading the questions");
eq(def.steps.find((s) => s.id === "topics").needs, ["catalog"], "the topics screen waits for them");

// Run the loading task as the engine would.
const mgr = T.createTaskManager(def.tasks, { getAnswers: () => m.answers });
let draftReserved = 2;                                           // how many reserved questions the quick draft chose
m.setTaskView({ result: (k) => (k === "draft" ? { ok: true, reserved: draftReserved } : null) });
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
eq(m.fields().map((f) => f.name), ["p2", "p4", "p6", "method", "note", undefined], "three spinners, the method tick box, the note for the AI, and the size note");
eq(def.steps.find((s) => s.id === "size").fields.find((f) => f.name === "note").required, false, "the note for the AI is optional");
m.set("note", "  Don't include P = I²R: students haven't used it yet.  ");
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
eq(m.step().id, "versions", "then the question about versions");
eq([m.get("versions"), m.get("alts"), m.get("shuffle"), m.get("numbers"), m.get("context")], ["no", 1, true, false, false], "defaults: one version, and (if more) shuffled");
eq(m.fields().map((f) => f.name), ["versions", undefined], "nothing else is asked when one version is enough");
m.set("versions", "yes");
eq(m.fields().map((f) => f.name), ["versions", "alts", "shuffle", "numbers", "context", undefined], "the ways to differ appear");
m.set("shuffle", false);
eq(m.next().ok, false, "at least one way to differ is needed");
m.set("numbers", true);
eq(m.next().ok, true, "new numbers on its own is fine");
eq(m.step().id, "options", "then the last choices, which start the work");
eq(def.steps.find((s) => s.id === "options").starts, ["draft", "aibuild", "variants"], "pressing Next here starts the draft, the AI build and the speculative rewrites");
eq([m.get("ai"), m.get("unseen")], [true, true], "AI help and unseen questions are on by default");
m.next();
eq(m.step().id, "cover", "a screen that is useful while the AI works");
m.set("title", "  End of unit  ");
eq(m.next().ok, true, "title screen");
eq(m.step().id, "sitting", "when will students sit it (a useful screen while the AI works)");
eq(m.get("sitting"), "ask", "by default the question waits for the download pop-up");
{ const sit = def.steps.find((x) => x.id === "sitting"), view = (r) => ({ result: (k) => (k === "draft" ? r : null) });
  eq(sit.skip({ unseen: true }, view({ ok: true, reserved: 0 })), true, "no reserved question in the draft: the sitting screen is not asked");
  eq(sit.skip({ unseen: true }, view(null)), true, "no draft yet: not asked");
  eq(sit.skip({ unseen: false }, view({ ok: true, reserved: 3 })), true, "not preferring unseen questions: not asked");
  eq(sit.skip({ unseen: true }, view({ ok: true, reserved: 1 })), false, "a reserved question is going to the AI: asked"); }
eq(m.fields().map((f) => f.name), ["sitting"], "no dates are asked unless students will sit it");
m.set("sitting", "yes");
eq(m.next().ok, false, "a date is needed");
m.set("sitDate", "2026-12-14"); m.set("releaseDate", "2026-12-10");
eq(m.next().ok, false, "release cannot be before the test");
m.set("releaseDate", "");
eq(m.next().ok, true, "a blank release date means the day of the test");
eq(m.step().id, "onfile", "then, while the AI works, the rewrites the bank already holds");
eq(def.steps.find((s) => s.id === "onfile").needs, ["draft"], "it needs the quick draft (to know which questions are in the test)");
const onfile = def.steps.find((s) => s.id === "onfile");
eq(onfile.skip(m.answers), false, "it is shown when AI rewrites were asked for");
const box0 = { textContent: "" };
const mountedReview = onfile.fields[0].render(box0, { answers: m.answers });
await new Promise((r) => setTimeout(r, 20));
eq(calls.review, [{ numbers: true, context: false, alts: 1 }], "the side-by-side review is drawn for the kind of rewrite asked for");
mountedReview.destroy();
eq(calls.review.at(-1), "destroyed", "and tidied up when the screen is left");
m.set("numbers", false); m.set("shuffle", true);
eq(onfile.skip(m.answers), true, "with shuffling only there are no rewrites to choose between");
m.set("numbers", true); m.set("shuffle", false);
m.next();
eq(m.step().id, "method", "then the method question to use");
eq(def.steps.find((s) => s.id === "method").needs, ["draft"], "it needs the draft (its own choice comes first)");
const methodStep = def.steps.find((s) => s.id === "method");
eq(methodStep.skip(m.answers), false, "shown when the test ends with a method question");
m.set("method", false);
eq(methodStep.skip(m.answers), true, "and skipped when it does not");
m.set("method", true);
const planStep = def.steps.find((s) => s.id === "plan");
eq(planStep.skip(m.answers), true, "the plan of the shuffle is skipped when the versions are not shuffled");
m.set("shuffle", true);
eq(planStep.skip(m.answers), false, "and shown when they are");
eq(planStep.needs, ["draft"], "it needs the draft");
const boxP = { textContent: "" };
const mountedPlan = planStep.fields[0].render(boxP, { answers: m.answers });
await new Promise((r) => setTimeout(r, 20));
eq(calls.plan, [{ alts: 1, shuffle: true, numbers: true, context: false, prefer: [] }], "the plan is drawn for the versions asked for");
mountedPlan.destroy();
m.set("shuffle", false);
m.next();
eq(m.step().id, "draft", "preview of the quick draft");
eq(def.steps.find((s) => s.id === "draft").needs, ["draft"], "it needs the draft");
m.next();
eq(m.step().id, "join", "the AI-improved paper");
eq(def.steps.find((s) => s.id === "join").needs, ["aibuild"], "this screen needs the AI result");
eq(typeof def.steps.find((s) => s.id === "join").gate.escape.run, "function", "and has the quick-draft way out");

// Run the two tasks as the engine would when the options screen is left.
const mgr3 = T.createTaskManager(def.tasks, { getAnswers: () => m.answers });
mgr3.start("draft"); mgr3.start("aibuild"); mgr3.start("variants");
await new Promise((r) => setTimeout(r, 300));
eq(mgr3.get("draft").status, "done", "the quick draft is built");
eq(calls.build.at(-1), { subject: "physics", chapters: ["2"], sizes: { p2: 10, p4: 40, p6: 10 }, method: true, unseen: true, note: "Don't include P = I²R: students haven't used it yet." }, "what the builder is asked for (the note trimmed)");
eq(calls.aiSend[0].spec.note, "Don't include P = I²R: students haven't used it yet.", "the AI job gets the teacher's note");
eq(calls.aiSend.length, 1, "the AI job is sent once");
eq(calls.aiSend[0].draft.method, { bank: "physics-p6", id: "m1" }, "with the draft, so the method question is kept out of it");
eq(mgr3.get("aibuild").status, "done", "the AI result arrives (polled)");
eq(mgr3.get("aibuild").usd, 0.06, "the real cost is recorded");
eq(mgr3.get("variants").status, "done", "the speculative rewrites finish");
eq(calls.vsend[0], { kind: "numbers", want: 1, exclude: [] }, "they were asked for as soon as the draft existed");
eq(mgr3.result("aibuild").order, ["a", "b"], "the result keeps what the finish needs");
eq(mgr3.get("topup").status, "done", "the rewrites for the AI's paper are asked for the moment the AI is done, not when the teacher reaches the next screen");
eq(calls.vsend.length, 2, "as one extra request");
eq(def.tasks.topup.startAfter, ["aibuild"], "(it follows the AI build)");
const ctx = { tasks: { result: (k) => mgr3.result(k), usable: (k) => mgr3.usable(k) } };
function ctx2() { return ctx; }
// The join screen draws into the page, so give Node a tiny stand-in DOM and read back all the text it wrote.
globalThis.document = { createElement: (tag) => ({ tag, kids: [], set textContent(v) { this.kids = v === "" ? [] : [String(v)]; }, setAttribute() {}, append(...k) { this.kids.push(...k); } }), createTextNode: (t) => String(t) };
const textOfNode = (n) => (typeof n === "string" ? n : n.kids.map(textOfNode).join(n.tag === "li" ? "" : " ")) + (typeof n !== "string" && ["p", "li"].includes(n.tag) ? "\n" : "");
const joinText = (c) => { const box = document.createElement("div"); const r = joinStep0.fields[0].render(box, c); r.update(); return textOfNode(box); };
const joinStep0 = def.steps.find((s) => s.id === "join");
const joinNote = joinText(ctx);
if (!/1 question swapped/.test(joinNote) || !/US\$0.06/.test(joinNote)) problems.push(`join screen should show the swaps and cost: ${joinNote}`);
const joinStep = def.steps.find((s) => s.id === "join");
const changedCtx = (changes, swaps) => ({ tasks: { result: () => ({ ok: true, swaps, concerns: [], changes }) } });
const differs = joinText(changedCtx({ added: ["physics-p4/p4-431", "physics-p4/p4-570"], dropped: ["physics-p4/p4-402", "physics-p4/p4-434"] }, []));
if (!/differs from the quick draft: 2 questions new \(p4-431, p4-570\), 2 questions dropped \(p4-402, p4-434\)/.test(differs) || /kept the questions/.test(differs)) problems.push(`the AI screen should say the paper differs even when the AI lists no swaps: ${differs}`);
const same = joinText(changedCtx({ added: [], dropped: [] }, []));
if (!/kept the questions in the quick draft/.test(same)) problems.push(`and say it kept them only when it really did: ${same}`);
mgr3.start("topup");                                   // the screen's own start changes nothing
await new Promise((r) => setTimeout(r, 300));
eq(calls.vsend.length, 2, "so no second request is sent when the teacher moves on");
eq(mgr3.get("topup").status, "done", "the top-up finishes");
eq(calls.vsend[1], { kind: "numbers", want: 1, exclude: ["physics-p2:a"] }, "it skips what the first job is already writing");
eq(calls.finish.at(-1).ai.order, ["a", "b"], "and first puts the AI's paper in the panel");
eq(mgr3.spent().usd, 0.14, "all the spending is counted");
m.next();
eq(m.step().id, "rewrites", "the rewrites screen comes before the summary");
eq(def.steps.find((s) => s.id === "rewrites").needs, ["variants", "topup"], "it waits for both jobs");
const rwBox = document.createElement("div"); def.steps.find((s) => s.id === "rewrites").fields[0].render(rwBox, ctx2()).update();
const rwNote = textOfNode(rwBox);
if (!/4 were already stored/.test(rwNote) || !/US\$0.08/.test(rwNote)) problems.push(`rewrites screen should show stored count and cost: ${rwNote}`);
m.next();
eq(m.step().id, "final", "the whole test is shown before the summary");
const finalStep = def.steps.find((x) => x.id === "final");
eq(finalStep.needs, ["draft"], "it needs the draft");
const nFinish = calls.finish.length, boxF = { textContent: "" };
const mountedFinal = finalStep.fields[0].render(boxF, { answers: m.answers, tasks: ctx.tasks });
await new Promise((r) => setTimeout(r, 20));
eq(calls.finish.length, nFinish + 1, "the chosen paper is put in the panel so it can be shown");
eq(calls.finish.at(-1).ai.order, ["a", "b"], "(the AI's paper, since that is the one chosen)");
eq(calls.preview.map((o) => ({ ...o, replace: typeof o.replace.candidates + "/" + typeof o.replace.apply })), [{ alts: 1, numbers: true, context: false, replace: "function/function" }], "the preview is drawn, with the rewrites that finished and a way to replace questions");
mountedFinal.destroy();
eq(calls.preview.at(-1), "destroyed", "and tidied up when the screen is left");
m.next();
eq(m.step().id, "confirm", "summary is last");
eq(def.finishLabel, "View export formats", "the last button says what comes next, and is what the summary screen tells you to press");
eq(def.done.back, true, "the finished screen has a Back button");
if (!def.steps.at(-1).help.includes(`“${def.finishLabel}”`)) problems.push(`the summary screen should name the button to press: ${def.steps.at(-1).help}`);
const rows = def.steps.at(-1).fields[0].rows(m.answers, ctx).map((r) => r.join(": "));
if (!rows.some((r) => /Paper 2: 10 questions, Paper 4: 40 marks, Paper 6: 10 marks, a method question to finish/.test(r))) problems.push(`summary should list the papers: ${rows}`);
if (!rows.some((r) => /chosen by: The AI/.test(r))) problems.push(`summary should say the AI chose: ${rows}`);
await def.onFinish(m.answers, ctx);
eq(calls.finish.at(-1).ai.order, ["a", "b"], "the AI's paper goes to the finish");
eq(calls.finish.at(-1).methodRef, { bank: "physics-p6", id: "m1" }, "with the method question to put back on the end");
eq([calls.finish.at(-1).title, calls.finish.at(-1).cover, calls.finish.at(-1).key], ["End of unit", true, true], "and the cover choices");
const finished = await def.onFinish(m.answers, ctx);
eq(finished.use, { sitting: "yes", sitDate: "2026-12-14", release: true, releaseDate: "" }, "the finish carries when students sit it, for the downloads");
eq(finished.kahoot, true, "and whether a Kahoot quiz is possible");
const box = { children: [], append(...x) { this.children.push(...x); } };
global.document = { createElement: () => ({ addEventListener(e, f) { this.click = f; }, setAttribute() {}, set textContent(v) { this.t = v; } }) };
def.done.render(box, finished, { close() {} });
const labels = box.children.filter((c) => c.t).map((c) => c.t);
eq(labels, ["The paper", "Download PDF with mark scheme", "Download PDF without mark scheme", "Download Word with mark scheme", "Download Word without mark scheme",
  "The mark scheme on its own", "Download mark scheme as PDF", "Download mark scheme as Word", "Make a Kahoot quiz…", "Review and download the extra versions"], "the last screen offers every download");
const wanted = [["Download PDF with mark scheme", "pdf", "with"], ["Download PDF without mark scheme", "pdf", "without"], ["Download Word with mark scheme", "word", "with"],
  ["Download Word without mark scheme", "word", "without"], ["Download mark scheme as PDF", "pdf", "marks"], ["Download mark scheme as Word", "word", "marks"]];
for (const [label, format, what] of wanted) {
  await box.children.find((c) => c.t === label).click();
  eq(calls.download.at(-1), { format, use: finished.use, what }, `${label}: asks for the ${what} version as ${format}, given the sitting answers`);
}
eq(calls.timings.some((t) => t[0] === "aibuild"), true, "the real wait of the AI build is recorded");
eq(def.tasks.aibuild.estimateMs, 90000, "and the progress bar uses the typical wait seen before");
eq(calls.versions.at(-1), { shuffle: false, numbers: true, context: false, alts: 1, methodAlts: [] }, "the versions view is set up, with the AI rewrites since they finished");
// The method question the teacher chose replaces the quick draft's, and the ones ticked for the extra versions are passed on.
const sig = JSON.stringify(["subject", "scope", "chapters", "p2", "p4", "p6", "method", "unseen", "ai", "note"].map((k) => m.get(k)));
m.set("methodFor", sig); m.set("methodPick", "physics-p6:m2"); m.set("methodAlts", ["physics-p6:m3"]);
await def.onFinish(m.answers, ctx);
eq(calls.finish.at(-1).methodRef, { bank: "physics-p6", id: "m2" }, "the method question chosen on its screen goes on the end");
eq(calls.versions.at(-1).methodAlts, ["physics-p6:m3"], "the stand-in method questions go to the versions view");
const keepChapters = m.get("chapters");
m.set("chapters", ["1"]);
await def.onFinish(m.answers, ctx);
eq(calls.finish.at(-1).methodRef, { bank: "physics-p6", id: "m1" }, "a choice made for other topics is ignored (the quick draft's own is used)");
eq(calls.versions.at(-1).methodAlts, [], "and so are its stand-ins");
m.set("chapters", keepChapters);
m.set("use", "draft");
await def.onFinish(m.answers, ctx);
eq(calls.finish.at(-1).ai, null, "choosing the quick draft leaves the AI's paper out");

// With the AI off, or only a method question, the AI task does nothing and the join screen is skipped.
const mOff = W.createMachine(def);
mOff.set("subject", "physics"); mOff.set("ai", false);
eq(def.steps.find((s) => s.id === "join").skip(mOff.answers), true, "no AI, no AI screen");
const mgr4 = T.createTaskManager(def.tasks, { getAnswers: () => mOff.answers });
const sent = calls.aiSend.length;
mgr4.start("draft"); mgr4.start("aibuild");
await new Promise((r) => setTimeout(r, 100));
eq(calls.aiSend.length, sent, "nothing is sent when the AI is off");
eq(mgr4.usable("aibuild"), true, "and the task counts as done");

// A failing AI job becomes a failed task (with a message), not a wrong paper.
host.failAI = true;
const mgr5 = T.createTaskManager(def.tasks, { getAnswers: () => m.answers });
mgr5.start("draft"); mgr5.start("aibuild");
await new Promise((r) => setTimeout(r, 300));
eq(mgr5.get("aibuild").status, "failed", "a failed AI job shows as failed");
if (!/could not build the paper: no good/.test(mgr5.get("aibuild").error)) problems.push(`failure message: ${mgr5.get("aibuild").error}`);
host.failAI = false;

// A subject with no Paper 6 gets no Paper 6 spinner or method question, and cannot ask for them.
const m2 = W.createMachine(def);
m2.set("subject", "chemistry");
const mgr2 = T.createTaskManager(def.tasks, { getAnswers: () => m2.answers });
mgr2.start("catalog"); await new Promise((r) => setTimeout(r, 50));
m2.next(); m2.next();
eq(m2.fields().map((f) => f.name), ["p2", "p4", "note", undefined], "chemistry has no Paper 6 here");
m2.set("p6", 20); m2.set("method", true);
m2.next(); m2.next(); m2.next(); m2.next(); m2.next();
await def.onFinish(m2.answers, { tasks: { result: () => null, usable: () => false } });
eq(calls.finish.at(-1).sizes, { p2: 0, p4: 40, p6: 0 }, "hidden papers are not built");
eq(calls.finish.at(-1).method, false, "no method question without Paper 6");

eq(B.noteOf({ note: "x".repeat(500) }).length, 400, "a note is cut at the AI job's limit of 400 characters");
eq(B.noteOf({}), "", "no note, no text");
{
  const off = W.createMachine(def);
  off.set("subject", "physics"); off.set("ai", false);
  eq(def.steps.find((s) => s.id === "size").fields.find((f) => f.name === "note").show(off.answers), false, "the note is hidden when the AI is off");
}
eq(B.methodMarksOf({ marks: [8, 6, 7] }), 7, "typical method marks is the middle one");
eq(B.methodMarksOf({ marks: [] }), 0, "none means 0");

eq(B.firstLookMs(null, 30000), 30000, "no history: the default first look");
eq(B.firstLookMs(43000, 30000), 34400, "history: 80% of the usual wait");
eq(B.firstLookMs(12000, 30000), 15000, "but never sooner than 15 s");
eq(B.firstLookMs(180000, 30000), 144000, "a long job is not polled early");

// Progress while rewrites are still being written is shown in the status strip.
{
  const reports = [];
  let n = 0;
  const h2 = { ...host, variantsPoll: async (handle) => { if (++n < 3) { handle.progress = `${n} of 5 questions written`; return null; } return { ok: true, errors: [], usd: 0.1, calls: 3 }; } };
  const d2 = B.definition(h2, { subject: "physics" }, { variantFirstMs: 5, variantPollMs: 5, pollFirstMs: 5, pollMs: 5 });
  const r = await d2.tasks.variants.wait({ jobs: [{ bank: "physics-p2", ticket: "V9", n: 5 }], have: 0, need: 5, since: Date.now() }, { aborted: false, report: (t) => reports.push(t) });
  eq(r.ok, true, "the rewrites finish");
  eq(reports, ["alternative questions: 1 of 5 questions written", "alternative questions: 2 of 5 questions written"], "progress is reported while waiting");
}

// Topics and subtopics: a unit is offered whole, with its subtopics under it.
{
  const opts = B.topicOptions([{ num: "2", title: "Thermal", count: 20, sections: [{ code: "2.1", title: "States", count: 9 }, { code: "2.2", title: "Heat", count: 11 }] },
                              { num: "3", title: "Waves", count: 5 }]);
  eq(opts.map((o) => o.value), ["2", "2.1", "2.2", "3"], "a unit, then its subtopics, then the next unit");
  eq(opts.map((o) => o.group), ["2 Thermal", "2 Thermal", "2 Thermal", "3 Waves"], "grouped by unit");
  eq(opts[0].label, "Whole unit: Thermal", "the whole unit is a choice of its own");
  const sup = B.topicOptions([{ num: "5", title: "Nuclear", count: 14, by: { p2: 8, p4: 6, p6: 0 }, sections: [{ code: "5.1", title: "Atom", count: 3, by: { p2: 3, p4: 0, p6: 0 } }] }]);
  eq(sup.map((o) => o.description), ["14 questions (Paper 2: 8, Paper 4: 6)", "3 questions (Paper 2 only)"], "each choice shows its total over all the papers, and where they are");
  eq(B.topicsText(["2", "2.1", "2.2"]), "1 whole unit and 2 subtopics", "what was chosen, in words");
  eq(B.topicsText(["2.1"]), "1 subtopic", "one subtopic");
  eq(B.topicsText(["2", "3"]), "2 whole units", "whole units only");
}
console.log(JSON.stringify({ problems }));
