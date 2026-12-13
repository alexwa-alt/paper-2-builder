// Checks the pure part of site/wizard.js (the step machine): answers, defaults, forward/back, skipping, checking
// and saved progress. Called by tests/test_wizard.py. Prints a JSON list of problems (empty when all is well).
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const W = require(join(dirname(fileURLToPath(import.meta.url)), "..", "site", "wizard.js"));
const problems = [];
const eq = (got, want, what) => { const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) problems.push(`${what}: got ${a}, expected ${b}`); };
const throws = (fn, what) => { try { fn(); problems.push(`${what}: did not throw`); } catch { /* expected */ } };

const opts = [{ value: "p2", label: "Paper 2" }, { value: "p4", label: "Paper 4" }];
const def = {
  id: "demo", version: 1, title: "Demo",
  steps: [
    { id: "kind", title: "Kind", fields: [{ type: "choice", name: "kind", label: "Kind", options: opts }] },
    { id: "size", title: "Size", fields: [
      { type: "number", name: "count", label: "Questions", min: 5, max: 40, integer: true, default: 20 },
      { type: "text", name: "title", label: "Title", maxLength: 10, required: false },
      { type: "note", text: (a) => `You chose ${a.kind}` },
    ] },
    { id: "versions", title: "Versions", skip: (a) => a.kind === "p2" && !a.several,
      fields: [{ type: "toggle", name: "agree", label: "I agree", mustBeTrue: true }] },
    { id: "topics", title: "Topics", fields: [{ type: "multi", name: "topics", label: "Topics", min: 1, max: 2,
      options: [{ value: "a", label: "A" }, { value: "b", label: "B" }, { value: "c", label: "C" }] }],
      validate: (a) => (a.topics && a.topics.includes("c") && !a.kind ? "no" : null) },
    { id: "extra", title: "Extra", show: 1, fields: [{ type: "text", name: "n", label: "N", show: (a) => a.title === "x" }], validate: (a) => (a.fail ? [{ name: null, message: "custom failure" }] : []) },
  ],
};

// Definition mistakes are caught loudly.
throws(() => W.createMachine({}), "empty definition");
throws(() => W.createMachine({ id: "x", steps: [] }), "no steps");
throws(() => W.createMachine({ id: "x", steps: [{ id: "a", title: "A" }, { id: "a", title: "B" }] }), "duplicate step ids");
throws(() => W.createMachine({ id: "x", steps: [{ id: "a", title: "A", fields: [{ type: "choice" }] }] }), "field without a name");
throws(() => W.createMachine({ id: "x", steps: [{ id: "a", title: "A" }] }).set("__proto__", 1), "unsafe answer name");

// Start state and defaults.
let m = W.createMachine(def);
eq(m.step().id, "kind", "starts at the first step");
eq(m.position(), { n: 1, of: 5 }, "position: with no kind chosen yet the versions screen still counts");
eq(m.get("count"), 20, "defaults are applied from the first screen");
eq(m.canGoBack(), false, "cannot go back from the start");

// Required choice.
let r = m.next();
eq(r.ok, false, "required choice blocks Next");
eq(r.errors[0].name, "kind", "error names the field");
m.set("kind", "zzz");
eq(m.next().ok, false, "a value that is not one of the options is refused");
m.set("kind", "p2");
r = m.next();
eq([r.ok, m.step().id], [true, "size"], "moves on once valid");
eq(m.canGoBack(), true, "can go back after moving on");

// Number checks.
for (const [v, ok] of [[20, true], [4, false], [41, false], [10.5, false], [undefined, false], [NaN, false], ["12", false]]) {
  m.set("count", v);
  eq(m.validate().length === 0, ok, `count ${String(v)}`);
}
m.set("count", 10);
m.set("title", "this is far too long");
eq(m.validate().length, 1, "maxLength on an optional text field");
m.set("title", "");
eq(m.validate().length, 0, "an empty optional text field is fine");

// Skipping: with Paper 2 and no 'several', the versions screen is skipped, and left out of the count.
eq(m.position(), { n: 2, of: 4 }, "skipped step is left out of 'Step n of m'");
m.next();
eq(m.step().id, "topics", "skip jumps over a screen");
// Going back returns to the screen we really came from, even if answers would now change the skipping.
m.back();
eq(m.step().id, "size", "back returns to the previous shown screen");
m.set("kind", "p4");                          // now the versions screen is no longer skipped
eq(m.position(), { n: 2, of: 5 }, "position follows the answers");
m.next();
eq(m.step().id, "versions", "a screen that is no longer skipped appears");
eq(m.validate()[0].name, "agree", "mustBeTrue toggle");
m.set("agree", true);
m.next();
eq(m.step().id, "topics", "on to topics");

// Multi: min, max, options.
eq(m.validate().length, 1, "multi needs at least one");
m.set("topics", ["a", "b", "c"]);
eq(m.validate()[0].message.includes("no more than 2"), true, "multi max");
m.set("topics", ["a", "q"]);
eq(m.validate().length, 1, "multi values must be options");
m.set("topics", ["a", "b"]);
eq(m.validate().length, 0, "multi valid");

// Last step: hidden fields are not checked; step.validate can add messages; finish is reported.
m.next();
eq(m.step().id, "extra", "reached the last step");
eq(m.isLast(), true, "isLast on the last step");
eq(m.fields().length, 0, "show:false hides a field");
m.set("fail", true);
eq(m.validate(), [{ name: null, message: "custom failure" }], "step-level validate with a general message");
m.set("fail", false);
eq(m.next(), { ok: true, finished: true }, "finishing from the last step");

// Saved progress: restoring puts back the answers and the place; a changed version discards it.
const snap = JSON.parse(JSON.stringify(m.snapshot()));
eq([snap.stepId, snap.answers.kind, snap.history.length > 0], ["extra", "p4", true], "snapshot contents");
let m2 = W.createMachine(def, snap);
eq([m2.step().id, m2.get("kind"), m2.canGoBack()], ["extra", "p4", true], "restore keeps place and answers");
m2.back();
eq(m2.step().id, "topics", "restored history works with Back");
m2 = W.createMachine({ ...def, version: 2 }, snap);
eq([m2.step().id, m2.get("kind"), m2.get("count")], ["kind", undefined, 20], "a new version throws old progress away");
m2 = W.createMachine({ ...def, id: "other" }, snap);
eq(m2.step().id, "kind", "progress from another wizard is ignored");
m2 = W.createMachine(def, { ...snap, stepId: "gone" });
eq(m2.step().id, "kind", "an unknown saved step falls back to the start");
m2 = W.createMachine(def, { ...snap, answers: { __proto__: null, ["__proto__"]: 1, kind: "p4" } });
eq(Object.prototype.hasOwnProperty.call(m2.answers, "__proto__"), false, "saved answers cannot plant unsafe keys");

// Reset.
m.reset();
eq([m.step().id, m.get("kind"), m.get("count"), m.canGoBack()], ["kind", undefined, 20, false], "reset");

// A saved answer for a step that is skipped is not a place we can resume to.
const skipDef = { id: "s", steps: [{ id: "a", title: "A", skip: () => true }, { id: "b", title: "B" }] };
eq(W.createMachine(skipDef).step().id, "b", "a skipped first step is passed over");
eq(W.createMachine(skipDef).position(), { n: 1, of: 1 }, "position when the first step is skipped");

// A fields function and a select are validated the same way.
const fnDef = { id: "f", steps: [{ id: "a", title: "A", fields: (a) => [{ type: "select", name: "s", label: "S", options: [{ value: 1, label: "one" }] }, ...(a.s === 1 ? [{ type: "text", name: "t", label: "T" }] : [])] }] };
m = W.createMachine(fnDef);
eq(m.fields().length, 1, "fields function, before an answer");
m.set("s", 1);
eq(m.fields().length, 2, "fields function follows the answers");
eq(m.validate().map((e) => e.name), ["t"], "required text appears and is checked");

console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
