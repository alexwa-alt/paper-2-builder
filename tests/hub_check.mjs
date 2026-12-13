// Checks the "Review AI-written questions" wizard definition (site/wz-review.js) with the wizard step machine, in Node.
// Called by tests/test_hub.py. Prints a JSON list of problems (empty when all is well).
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const W = require(join(SITE, "wizard.js"));
const R = require(join(SITE, "wz-review.js"));
const problems = [];
const eq = (got, want, what) => { const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) problems.push(`${what}: got ${a}, expected ${b}`); };

const banks = [{ key: "physics-p2", label: "Physics Paper 2", count: 37 }, { key: "biology-p4", label: "Biology Paper 4", count: 1 }];
const calls = [];
const host = { review: async (...a) => { calls.push(a); } };

// Pile, then solo.
let def = R.definition(banks, host);
let m = W.createMachine(def);
eq(m.step().id, "bank", "starts by choosing a pile");
eq(m.next().ok, false, "a pile must be chosen");
m.set("bank", "nope");
eq(m.next().ok, false, "only listed piles are accepted");
m.set("bank", "physics-p2");
eq(m.next().ok, true, "a listed pile is fine");
eq(m.get("mode"), "solo", "reviewing alone is the default");
eq(m.fields().map((f) => f.name), ["mode"], "the reviewer boxes are hidden when reviewing alone");
eq(m.next().ok, true, "on to the summary");
eq(m.step().id, "confirm", "last screen is the summary");
eq(m.isLast(), true, "summary is the last screen");
await def.onFinish(m.answers);
eq(calls.at(-1), ["physics-p2", { k: 1, n: 1 }], "solo review asks for everything (share 1 of 1)");

// Split: boxes appear, and the number is checked against the total.
m = W.createMachine(def);
m.set("bank", "biology-p4"); m.next();
m.set("mode", "split");
eq(m.fields().map((f) => f.name), ["mode", "n", "k"], "reviewer boxes appear when splitting");
eq([m.get("n"), m.get("k")], [2, 1], "defaults: 2 reviewers, you are number 1");
m.set("k", 3);
eq(m.validate().map((e) => e.name), ["k"], "reviewer number cannot exceed the total");
m.set("k", 2);
eq(m.validate().length, 0, "2 of 2 is fine");
m.set("k", 1); m.set("n", 1);
eq(m.validate().map((e) => e.name), ["n"], "splitting needs at least 2 reviewers");
m.set("n", 3); m.set("k", 2);
m.next();
eq(m.fields()[0].rows(m.answers), [["Paper", "Biology Paper 4"], ["Drafts in the pile", "1 draft"], ["Reviewing", "Share 2 of 3"]], "summary rows");
await def.onFinish(m.answers);
eq(calls.at(-1), ["biology-p4", { k: 2, n: 3 }], "split review passes the share");

// The share used last time is offered again; nonsense is ignored.
def = R.definition(banks, host, { k: 2, n: 4 });
m = W.createMachine(def);
eq([m.get("n"), m.get("k")], [4, 2], "remembered share is the default");
def = R.definition(banks, host, { k: 9, n: 4 });
eq(W.createMachine(def).get("k"), 1, "a remembered number above the total is dropped");
def = R.definition(banks, host, { k: NaN, n: NaN });
eq([W.createMachine(def).get("n"), W.createMachine(def).get("k")], [2, 1], "garbage remembered values are ignored");

// No drafts at all: the first screen explains and will not continue.
def = R.definition([], host);
m = W.createMachine(def);
const r = m.next();
eq(r.ok, false, "no drafts: cannot continue");
eq(r.errors.some((e) => e.message.includes("no AI-written drafts")), true, "no drafts: says why");

console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
