// Checks site/aibuild.js (the request for the AI paper builder, and reading its result). Called by tests/test_aibuild_site.py.
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import assert from "node:assert/strict";

const require = createRequire(import.meta.url);
const AIBuild = require(join(dirname(fileURLToPath(import.meta.url)), "..", "site", "aibuild.js"));

let seed = 7;
const rand = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 2 ** 32; };

// A pool of 120 questions in 6 sections; the "paper" is 12 of them (2 per section).
const pool = Array.from({ length: 120 }, (_, i) => ({ id: `q${i}`, effSection: `1.${(i % 6) + 1}`, tag: { marks: (i % 5) + 1 } }));
const ids = pool.filter((q, i) => i < 12).map((q) => q.id);

// MCQ plan: count target, quotas within one of the paper, extras only from the paper's sections, no duplicates.
{
  const p = AIBuild.plan({ pool, ids, mcq: true, requested: 12, rand });
  assert.deepEqual(p.target, { count: 12 });
  assert.equal(new Set(p.shortlist).size, p.shortlist.length);
  assert.deepEqual(p.shortlist.slice(0, 12), ids, "the paper's own questions come first");
  assert.equal(p.shortlist.length, 30, "2.5 times the paper");
  assert.deepEqual(p.quotas["1.1"], { min: 1, max: 3 });
  const sections = new Set(ids.map((id) => pool.find((q) => q.id === id).effSection));
  for (const id of p.shortlist) assert.ok(sections.has(pool.find((q) => q.id === id).effSection));
}

// Structured plan: exact marks when the paper reached them; otherwise a range up to the requested marks.
{
  const total = ids.reduce((a, id) => a + pool.find((q) => q.id === id).tag.marks, 0);
  assert.deepEqual(AIBuild.plan({ pool, ids, mcq: false, requested: total, rand }).target, { marks: total });
  assert.deepEqual(AIBuild.plan({ pool, ids, mcq: false, requested: total + 3, rand }).target, { min_marks: total, max_marks: total + 3 });
}

// Structured: questions without marks are never shortlisted as extras.
{
  const odd = pool.map((q, i) => (i >= 12 ? { ...q, tag: null } : q));
  const p = AIBuild.plan({ pool: odd, ids, mcq: false, requested: 30, rand });
  assert.equal(p.shortlist.length, 12);
}

// Structured: extras worth the same marks as the paper's questions come first, so exact-marks targets stay possible.
{
  const sec = Array.from({ length: 30 }, (_, i) => ({ id: `s${i}`, effSection: "2.1", tag: { marks: [7, 20, 21].includes(i) ? 6 : 1 + (i % 4) } }));
  const p = AIBuild.plan({ pool: sec, ids: ["s7"], mcq: false, requested: 6, rand });
  assert.equal(p.shortlist.length, 3);                       // the question plus ceil(1 * 2.5) - 1 = 2 extras
  assert.deepEqual(p.shortlist.slice(1).sort(), ["s20", "s21"], "the extras are the other 6-mark questions");
}

// The shortlist never passes the limit.
{
  const p = AIBuild.plan({ pool, ids, mcq: true, requested: 12, rand, limit: 20 });
  assert.equal(p.shortlist.length, 20);
}

// Reading a result.
{
  const ok = AIBuild.summarize({ mode: "build", order: ["a", "b"], reasons: { a: "x", b: "" }, concerns: [{ ids: ["a", "b"], kind: "giveaway", explanation: "b reveals a" }],
    swaps: [{ out: "c", in: "b", why: "overlap" }], unfixed: ["u"], data_notes: ["n"], usage: { usd: 0.0712 } });
  assert.ok(ok.ok);
  assert.equal(ok.concerns[0], "Give-away (a, b): b reveals a");
  assert.equal(ok.swaps[0], "c replaced by b: overlap");
  assert.equal(ok.cost, 0.0712);
  assert.deepEqual(ok.reasons, [{ id: "a", text: "x" }, { id: "b", text: "" }]);
  assert.equal(AIBuild.summarize({ fallback: true, why: ["z"], order: [] }).ok, false);
  assert.equal(AIBuild.summarize({ error: "quota", order: ["a"] }).ok, false);
  assert.equal(AIBuild.summarize(null).ok, false);
}
// The progress estimate: starts at 0, only rises, never reaches 100%.
{
  assert.equal(AIBuild.progress(0), 0);
  assert.equal(AIBuild.progress(-5), 0);
  let last = 0;
  for (const s of [5, 30, 90, 180, 400, 3600]) { const f = AIBuild.progress(s * 1000); assert.ok(f > last && f <= 0.95 || f === 0.95); last = f; }
  assert.equal(AIBuild.progress(3600 * 1000), 0.95);
  assert.ok(AIBuild.progress(180 * 1000) > 0.7 && AIBuild.progress(180 * 1000) < 0.9);
}
// Mixed papers: qualified ids and splitting them back into one part per paper, in order of first appearance.
{
  assert.equal(AIBuild.qualify("physics-p4", "p4-12"), "physics-p4/p4-12");
  assert.deepEqual(AIBuild.splitOrder(["a/q1", "a/q2", "b/x-1", "b/x-2", "c/y"]),
    [{ bank: "a", ids: ["q1", "q2"] }, { bank: "b", ids: ["x-1", "x-2"] }, { bank: "c", ids: ["y"] }]);
  assert.deepEqual(AIBuild.splitOrder(["q1", "q2"]), [{ bank: "", ids: ["q1", "q2"] }]);
  assert.deepEqual(AIBuild.splitOrder(null), []);
}
// The clash list: the key matches Python's (clashes.pair_key), concerns carry what the buttons need, and statuses are read from the book.
{
  assert.equal(AIBuild.pairKey("overlap", "b/q2", "b/q1"), "overlap|b/q1|b/q2");
  assert.equal(AIBuild.pairKey("giveaway", "physics-p4/p4-12", "physics-p2/q7"), "giveaway|physics-p2/q7|physics-p4/p4-12");
  const r = AIBuild.summarize({ order: ["a", "b"], concerns: [
    { ids: ["a", "b"], kind: "overlap", explanation: "same", key: "overlap|p/a|p/b", cids: ["p/a", "p/b"], status: "suggested" },
    { ids: ["a", "b"], kind: "giveaway", explanation: "b states a", known: true, key: "giveaway|p/a|p/b", cids: ["p/a", "p/b"], status: "confirmed" },
    { ids: ["b"], kind: "flow", explanation: "too early" },
    { ids: ["a", "b"], kind: "flow", explanation: "order", key: "x", cids: ["p/a", "p/b"] }] });
  assert.deepEqual(r.concerns.length, 4);
  assert.deepEqual(r.concernItems.map((c) => [c.key, c.status, c.known]), [
    ["overlap|p/a|p/b", "suggested", false], ["giveaway|p/a|p/b", "confirmed", true], ["", "", false], ["", "", false]]);
  assert.deepEqual(r.concernItems[2].cids, [], "an order problem is not a clash between two questions");
  assert.deepEqual(AIBuild.clashDecision(r.concernItems[0], "confirmed"),
    { ids: ["p/a", "p/b"], kind: "overlap", status: "confirmed", explanation: "" });
  const book = { pairs: { "overlap|p/a|p/b": { status: "dismissed" }, "giveaway|p/a|p/c": { status: "confirmed" }, "overlap|p/c|p/d": { status: "suggested" } } };
  assert.equal(AIBuild.clashStatus(book, "overlap", ["p/b", "p/a"]), "dismissed");
  assert.equal(AIBuild.clashStatus(book, "giveaway", ["p/a", "p/b"]), "");
  assert.equal(AIBuild.clashStatus(null, "overlap", ["p/a", "p/b"]), "");
  assert.equal(AIBuild.clashStatus(book, "overlap", ["p/a"]), "");
  assert.equal(AIBuild.clashCounts(book), "1 confirmed, 1 marked fine, 1 suggested");
  assert.equal(AIBuild.clashCounts({ pairs: {} }), "");
  assert.equal(AIBuild.clashCounts(null), "");
}
console.log("ok");
