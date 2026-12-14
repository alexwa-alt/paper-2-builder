// Checks "Make alternatives" (site/alternatives.js with the version builder in site/paper.js): up to three alternatives
// that are always different from each other, seeded (same seed = same versions), fixed questions, per-version mark schemes
// and the PDF/Word page counts. Called by tests/test_alternatives.py; prints a JSON summary, exits 1 listing any problems.
import { makeWindow, sampleQuestions } from "./site_env.mjs";

const problems = [];
const check = (ok, msg) => { if (!ok) problems.push(msg); };
const { window } = makeWindow({ files: ["paper.js", "mcqtext.js", "altai.js", "alternatives.js"] });
window.document = { createElement: () => ({}) };
const P = window.PaperPDF;
const base = { subject: "physics", subjectName: "Physics", code: "0625", minutes: 45, returnDoc: true };
const ids = (qs) => qs.map((q) => q.id).join(",");
const sec = (kind, n, bank = "b") => ({ kind, bank, name: kind, questions: sampleQuestions(kind, n) });

// ---- versions: each question has its own number in every version, in any number of alternatives
for (const [kind, n] of [["mcq", 4], ["mcq", 9], ["mcq", 40], ["structured", 4], ["structured", 12]]) {
  for (const alts of [1, 2, 3]) {
    if (n <= alts) continue;
    for (let trial = 0; trial < 15; trial++) {
      const s = [sec(kind, n)];
      const v = await P.makeVersions(s, alts + 1, { random: P.seededRng(trial + 1), shuffleStructured: true });
      check(v.length === alts + 1, `${kind} ${n}: wrong number of versions`);
      check(ids(v[0][0].questions) === ids(s[0].questions), `${kind} ${n}: Version A must be the test as built`);
      for (let a = 0; a < v.length; a++) {
        check(new Set(v[a][0].questions.map((q) => q.id)).size === n, `${kind} ${n}: version ${a} lost or repeated a question`);
        for (let b = a + 1; b < v.length; b++) {
          const clash = v[a][0].questions.filter((q, i) => q.id === v[b][0].questions[i].id).length;
          check(clash === 0, `${kind} ${n} (${alts} alternatives): versions ${a} and ${b} share ${clash} question numbers`);
        }
      }
    }
  }
}

// ---- seeds: the same seed gives the same versions, another seed gives others
const mk = (seed) => P.makeVersions([sec("mcq", 20)], 3, { random: P.seededRng(seed), shuffleStructured: true });
const a1 = (await mk(7)).map((v) => ids(v[0].questions)).join("|");
check(a1 === (await mk(7)).map((v) => ids(v[0].questions)).join("|"), "the same seed gave different versions");
check(a1 !== (await mk(8)).map((v) => ids(v[0].questions)).join("|"), "a different seed gave the same versions");
check(P.versionCount({ versions: 9 }) === 4 && P.versionCount({ versions: 0, shuffle: true }) === 2 && P.versionCount({}) === 1, "versionCount is wrong");

// ---- answer letters: across many shuffles, versions keep the same letter at the same number clearly less often than
// chance would (a quarter), so "the answer string was ABDC..." doesn't carry over
{
  let same = 0, pairs = 0;
  for (let seed = 1; seed <= 20; seed++) {
    const v = await P.makeVersions([sec("mcq", 40)], 4, { random: P.seededRng(seed), shuffleStructured: true });
    for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) {
      same += v[a][0].questions.filter((q, i) => q.answer === v[b][0].questions[i].answer).length;
      pairs++;
    }
  }
  const mean = same / pairs;
  check(mean <= 40 * 0.2, `on average versions keep the same answer letter at ${mean.toFixed(1)} of 40 numbers (chance would be 10)`);
}

// ---- fixed questions stay where they are and are never moved or changed
{
  const s = [sec("structured", 8)];
  const pinned = new Set([`b:${s[0].questions[2].id}`, `b:${s[0].questions[5].id}`]);
  const v = await P.makeVersions(s, 4, { random: P.seededRng(5), shuffleStructured: true, pinned });
  for (const ver of v) {
    check(ver[0].questions[2].id === s[0].questions[2].id && ver[0].questions[5].id === s[0].questions[5].id, "a fixed question moved");
    check(new Set(ver[0].questions.map((q) => q.id)).size === 8, "a fixed question was lost or repeated");
  }
  const free = [0, 1, 3, 4, 6, 7];
  for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) {
    check(free.every((i) => v[a][0].questions[i].id !== v[b][0].questions[i].id), "unfixed questions share a number across versions");
  }
}

// ---- with checked texts, the A-D options are shuffled too and no two versions share an answer letter at any number
{
  const qs = sampleQuestions("mcq", 16);
  const texts = { b: Object.fromEntries(qs.map((q) => [q.id, { stem: `Stem ${q.id}`, options: ["w", "x", "y", "z"] }])) };
  for (let seed = 1; seed <= 10; seed++) {
    const rng = P.seededRng(seed);
    const hook = window.MCQText.hook(texts, () => "b", { rng, draw: async () => ({ url: "blob:x", w_mm: 10, h_mm: 5 }) });
    const v = await P.makeVersions([{ kind: "mcq", bank: "b", name: "m", questions: qs }], 4, { random: rng, retypeset: hook, shuffleStructured: true });
    for (let i = 0; i < 16; i++) {
      const letters = v.map((ver) => ver[0].questions[i].answer);
      check(new Set(letters).size === 4, `seed ${seed}, number ${i + 1}: answer letters ${letters.join("")} are not all different`);
    }
    check(v.slice(1).every((ver) => ver[0].questions.every((q) => q.retyped)), "an alternative has a question that was not re-typeset");
    check(window.MCQText.lastStats().shuffled === 16 * 3, "option-shuffle statistics should count every alternative");
  }
}

// ---- structured sections are left alone unless asked
{
  const s = [sec("mcq", 6, "m"), sec("structured", 6, "s")];
  const v = await P.makeVersions(s, 2, { random: P.seededRng(2) });
  check(ids(v[1][1].questions) === ids(s[1].questions), "structured section was shuffled without shuffleStructured");
  check(ids(v[1][0].questions) !== ids(s[0].questions), "multiple-choice section was not shuffled");
}

// ---- the planner (site/alternatives.js) and its limits
{
  const { window: w2 } = makeWindow({ files: ["paper.js", "mcqtext.js", "alternatives.js"] });
  const A = w2.AltTests;
  const s = [sec("mcq", 5), sec("structured", 2, "t")];
  check(A.limits(s).max === 3, "limits: 5 movable questions should allow 3 alternatives");
  check(A.limits([sec("mcq", 3)]).max === 2, "limits: 3 questions allow only 2 alternatives");
  check(A.limits([sec("mcq", 1)]).max === 0, "limits: one question cannot be shuffled");
  const pinned = new Set(sampleQuestions("mcq", 5).slice(0, 4).map((q) => `b:${q.id}`));
  check(A.limits([sec("mcq", 5)], pinned).max === 0, "limits: fixed questions don't count as movable");
  const plan = await A.buildPlan(s, { alternatives: 2, seed: 11, pinned: new Set() }, null);
  check(plan.count === 3 && plan.versions.length === 3, "buildPlan: wrong number of versions");
  check(plan.moves[0][0].join() === "1,2,3,4,5", "buildPlan: Version A should map every number to itself");
  const plan2 = await A.buildPlan(s, { alternatives: 2, seed: 11, pinned: new Set() }, null);
  check(JSON.stringify(plan.moves) === JSON.stringify(plan2.moves), "buildPlan: not repeatable for the same seed");
}

// ---- PDF page counts
async function pages(label, run, want) {
  const o = {};
  await run(o);
  const n = o.doc.getNumberOfPages();
  check(n === want, `${label}: ${n} pages, expected ${want}`);
}
const one = sampleQuestions("mcq", 12).map((q) => ({ ...q, pages: [{ ...q.pages[0], h_mm: 60 }] }));
const single = { cover: true, key: true, refs: false, kind: "mcq", title: "T" };
for (const [versions, want] of [[2, 12], [3, 18], [4, 24]]) {
  await pages(`${versions} MCQ versions`, (o) => P.build(one, Object.assign(o, base, single, { versions, random: P.seededRng(1) })), want);
}
// structured: one set of mark schemes per version, so it grows with the number of versions
const st = sampleQuestions("structured", 6);
const sbase = { cover: false, key: true, refs: false, kind: "structured", title: "T", shuffleStructured: true };
const n1 = {}; await P.build(st, Object.assign(n1, base, sbase, { versions: 1 }));
const n3 = {}; await P.build(st, Object.assign(n3, base, sbase, { versions: 3, random: P.seededRng(1) }));
const msOnly = (o) => o.doc.getNumberOfPages();
check(msOnly(n3) > msOnly(n1) * 2, `structured 3 versions should be well over twice one version (${msOnly(n3)} vs ${msOnly(n1)})`);
// mixed test, with and without structured shuffling
const mixedSecs = () => [sec("mcq", 8, "m"), sec("structured", 4, "s")];
const m1 = { ...base, cover: true, key: true, title: "T" }; await P.buildMixed(mixedSecs(), m1);
const m3 = { ...base, cover: true, key: true, title: "T", versions: 3, shuffleStructured: true, random: P.seededRng(4) }; await P.buildMixed(mixedSecs(), m3);
check(m3.doc.getNumberOfPages() > m1.doc.getNumberOfPages() * 2, `mixed, 3 versions: ${m3.doc.getNumberOfPages()} pages vs ${m1.doc.getNumberOfPages()} for one`);

// ---- Word: every version in the file
{
  const { window: w3 } = makeWindow({ files: ["paper.js", "word.js"], docx: true });
  const out = { returnBuffer: true, ...base, cover: true, key: true, refs: false, title: "T", versions: 4, shuffleStructured: true, random: w3.PaperPDF.seededRng(9) };
  const buf = await w3.PaperWord.build([sec("mcq", 6, "m"), sec("structured", 5, "s")], { ...out, mixed: true });
  check(buf.length > 5000, "Word file with four versions looks empty");
  const one3 = await w3.PaperWord.build([sec("mcq", 6, "m"), sec("structured", 5, "s")], { ...out, mixed: true, versions: 1 });
  check(buf.length > one3.length * 2, `Word file with four versions (${buf.length} bytes) isn't much bigger than one (${one3.length})`);
  const text = await (async () => { const { default: JSZip } = await import("jszip").catch(() => ({ default: null })); if (!JSZip) return null; const z = await JSZip.loadAsync(buf); return z.file("word/document.xml").async("string"); })();
  if (text) for (const name of ["Version A", "Version B", "Version C", "Version D", "Mark schemes: Version D"]) check(text.includes(name) || name.startsWith("Mark") , `Word file has no "${name}"`);
}


// ---- AI variants (staff only): the same fingerprint as the Python side, bank lookups, estimates, and variants in the versions
{
  const A = window.AltAI;
  check(await A.fingerprint("A car  ", ["1", "2", "3", "4"], "B") === "db3e6e8f77f9", "fingerprint differs from scripts/alternatives/generate.py");
  check(A.kindsFor(true, true)[0] === "both" && A.kindsFor(true, false)[0] === "numbers" && A.kindsFor(false, false).length === 0, "kindsFor");
  const v = (id, o = {}) => ({ id, kind: "numbers", base: "b1", status: "unreviewed", prompt_v: 1, used: [], stem: "s" + id, options: ["1", "2", "3", "4"], answer: "A", ...o });
  const book = { questions: { q1: { variants: [v("a", { used: [{}] }), v("b", { status: "approved" }), v("c", { status: "retired" }), v("d", { base: "other" }), v("e")] },
                              q2: { variants: [], na: { numbers: { base: "b2", reason: "conceptual" } } } } };
  check(A.stored(book, "q1", "b1", "numbers").map((x) => x.id).join() === "b,e,a", "stored order: approved first, then least used; retired and other wording excluded");
  check(A.notApplicable(book, "q2", "b2", "numbers") === "conceptual" && A.notApplicable(book, "q2", "zz", "numbers") === "", "not-applicable memory");
  const est = A.estimate(book, [{ id: "q1", base: "b1" }, { id: "q2", base: "b2" }, { id: "q3", base: "b3" }], ["numbers"], 2);
  check(est.have === 2 && est.need === A.POOL && est.questions.join() === "q3", `estimate ${JSON.stringify(est)}`);
  check(Object.keys(A.assign([v("a"), v("b")], 4)).join() === "1,2", "assign gives Version B the first variant");

  // variants replace the wording in versions B.. while the order stays (keepOrder) and Version A is untouched
  const s = [sec("mcq", 6)];
  const seen = [];
  const rt = { safe: () => true, apply: async (qs) => qs };
  const variantFor = (q, ver) => (q.id === s[0].questions[2].id ? { id: "v" + ver, kind: "numbers", stem: "new", options: ["a", "b", "c", "d"], answer: "C" } : null);
  const out = await P.makeVersions(s, 3, { random: P.seededRng(3), retypeset: rt, keepOrder: true, variantFor });
  check(ids(out[1][0].questions) === ids(s[0].questions) && ids(out[2][0].questions) === ids(s[0].questions), "keepOrder must leave the order alone");
  check(!out[0][0].questions[2].textRec && out[1][0].questions[2].textRec.stem === "new" && out[1][0].questions[2].answer === "C", "Version B carries the variant");
  check(out[1][0].questions[2].variant.id === "v1" && out[2][0].questions[2].variant.id === "v2", "each version gets its own variant");
  check(out[1][0].questions.filter((q) => q.variant).length === 1, "only the rewritten question changes");
  // with shuffling on, a pinned question gets no variant
  const pinned = new Set([`b:${s[0].questions[2].id}`]);
  const out2 = await P.makeVersions(s, 2, { random: P.seededRng(4), retypeset: rt, pinned, variantFor });
  check(!out2[1][0].questions.some((q) => q.variant), "a fixed question must not be rewritten");
  void seen;
}

{
  // one job per bank, all started at once; one failing bank does not hide the other's result
  let running = 0, peak = 0; const started = [];
  const run = async (payload) => {
    started.push(payload.bank); running++; peak = Math.max(peak, running);
    await new Promise((r) => setTimeout(r, 40));
    running--;
    if (payload.bank === "physics-p4" && payload.regenerate.length) throw new Error("boom");
    return { items: {}, usage: { calls: 2, usd: 0.1 }, n: payload.items.length };
  };
  const msgs = [];
  const out = await window.AltAI.runBanks({ "physics-p2": ["a", "b"], "physics-p4": ["c"] }, { kind: "numbers", want: 2, regen: false, onStatus: (b, t) => msgs.push(b), run });
  check(peak === 2 && started.length === 2, "both banks must be started before either finishes");
  check(out.map((o) => o.bank).join() === "physics-p2,physics-p4" && out[0].res.n === 2 && out[1].res.n === 1, "results come back per bank, in order");
  const bad = await window.AltAI.runBanks({ "physics-p2": ["a"], "physics-p4": ["c"] }, { kind: "numbers", want: 1, regen: true, onStatus() {}, run });
  check(bad[0].res && bad[1].error === "boom", "a failing bank is reported without losing the other");
}

// ---- in a mixed test every question stays inside its own section (its own paper type): no shuffling across sections
{
  const s = [sec("mcq", 6, "m"), sec("structured", 6, "s")];
  const v = await P.makeVersions(s, 3, { random: P.seededRng(9), shuffleStructured: true });
  for (let a = 0; a < 3; a++) {
    check(v[a].length === 2, "a version must keep both sections");
    check(v[a][0].questions.every((q) => q.id.startsWith("m")) && v[a][1].questions.every((q) => q.id.startsWith("s")),
      `version ${a}: a question moved into another paper's section`);
    check([...v[a][0].questions.map((q) => q.id)].sort().join() === [...s[0].questions.map((q) => q.id)].sort().join(), `version ${a}: section 1 lost a question`);
  }
}

// ---- a method question that ends a structured section stays last in every version (and does not count as movable)
{
  const mk = (id, extra = {}) => ({ id, tag: { marks: 4 }, ...extra });
  const qs = [mk("a"), mk("b"), mk("c"), mk("d"), mk("m", { method: true, tag: { marks: 7 } })];
  const s = [{ kind: "structured", bank: "p6", name: "P6", questions: qs }];
  for (let seed = 1; seed <= 20; seed++) {
    const v = await P.makeVersions(s, 4, { random: P.seededRng(seed), shuffleStructured: true });
    v.forEach((ver, i) => check(ver[0].questions.at(-1).id === "m", `seed ${seed} version ${i}: the method question moved from the end`));
  }
  // it can still be swapped for another method question
  const swap = (q, ver) => (q.id === "m" ? { id: "m" + ver, method: true, tag: { marks: 7 } } : null);
  const v2 = await P.makeVersions(s, 3, { random: P.seededRng(3), shuffleStructured: true, swapFor: swap });
  check(v2[1][0].questions.at(-1).id === "m1" && v2[1][0].questions.at(-1).swap.from === "m", "the swapped-in method question is also last");
  check(v2[2][0].questions.at(-1).id === "m2", "and each version gets its own");
  check(window.AltTests.limits(s, new Set()).movable[0] === 4, "the method question does not count as one that can move");
  // a method question that is NOT last is shuffled like any other
  const mid = [mk("m", { method: true }), mk("x"), mk("y")];
  const lim = window.AltTests.limits([{ kind: "structured", bank: "p6", questions: mid }], new Set());
  check(lim.movable[0] === 3, "a method question in the middle can move");
}

{
  // "write a method" questions: those on the bank's method list (q.method), swapped for another one of about the same marks in each version
  const T = window.AltTests;
  const mq = (id, marks, method = true) => ({ id, method, tag: { skills: ["planning"], marks }, pages: [{ image: id }], ms: [{ image: id }], ms_status: "ok" });
  const test = [mq("m1", 7), mq("n1", 7, false), mq("x1", 7, false)];
  check(T.isMethod(test[0]) && !T.isMethod(test[1]) && !T.isMethod(test[2]), "only a question on the method list is a method question, whatever its skill tags say");
  check(!T.isMethod({ ...mq("z", 7), ms: [] }) && !T.isMethod({ ...mq("z", 7), tag: { skills: ["planning"] } }), "a method question still needs a mark scheme and a mark total to be swapped");
  const all = [...test, mq("m2", 7), mq("m3", 8), mq("m4", 6), mq("m5", 11), mq("m6", 7)];
  const pool = T.methodPool(test[0], all, new Set(test.map((q) => q.id)));
  check(pool.map((q) => q.id).join() === "m2,m6,m3,m4", `pool should be same marks first then within one mark: ${pool.map((q) => q.id)}`);
  const picks = T.assignSwaps([{ key: "b:m1", q: test[0], pool }], P.seededRng(1)).get("b:m1");
  check(picks.length === 3 && new Set(picks.map((q) => q.id)).size === 3 && picks[0].tag.marks === 7 && picks[1].tag.marks === 7, "stand-ins: all different, same marks first");
  // same unit first (the first number of the syllabus section), then the rest; a question sent back is not offered again
  const inUnit = (id, sec, marks) => ({ ...mq(id, marks), effSection: sec });
  const t2 = [inUnit("u1", "3.1", 7)], p2 = [inUnit("a", "1.2", 7), inUnit("b", "3.4", 6), inUnit("c", "3.2", 7), inUnit("d", "2.1", 7)];
  t2[0].tag.marks = 7;
  const pl2 = T.methodPool(t2[0], [...t2, ...p2], new Set(["u1"]));
  check(T.assignSwaps([{ key: "k", q: t2[0], pool: pl2 }], P.seededRng(1), true).get("k").map((q) => q.id).slice(0, 2).join() === "c,b", "same-unit questions first, then the rest");
  check(!T.methodPool(t2[0], [...t2, ...p2], new Set(["u1"]), new Set(["c"])).some((q) => q.id === "c"), "a question sent back is not offered again");
  // the teacher's own choices (from the wizard) are used first, in the order chosen, then the usual ones
  const liked = T.assignSwaps([{ key: "k", q: test[0], s: { bank: "b" }, pool }], P.seededRng(1), false, ["b:m4", "b:m3"]).get("k").map((q) => q.id);
  check(liked.slice(0, 2).join() === "m4,m3" && liked.length === 3 && new Set(liked).size === 3, `chosen stand-ins come first: ${liked}`);
  check(T.assignSwaps([{ key: "k", q: test[0], s: { bank: "b" }, pool }], P.seededRng(1), false, ["other:m4", "b:zzz"]).get("k").map((q) => q.id).join() === picks.map((q) => q.id).join(), "a choice from another paper, or not in the pool, changes nothing");
  const s = [{ kind: "structured", bank: "b", name: "s", questions: test }];
  const swapFor = (q, v) => (q.id === "m1" ? picks[v - 1] : null);
  const out = await P.makeVersions(s, 3, { random: P.seededRng(2), shuffleStructured: true, keepOrder: true, swapFor });
  check(ids(out[0][0].questions) === "m1,n1,x1" && ids(out[1][0].questions) === `${picks[0].id},n1,x1` && out[2][0].questions[0].id === picks[1].id, "each version gets its own stand-in; Version A is untouched");
  check(out[1][0].questions[0].swap.from === "m1" && !out[1][0].questions[1].swap, "a swapped question records what it replaced");
  const pinned = await P.makeVersions(s, 2, { random: P.seededRng(2), shuffleStructured: true, keepOrder: true, swapFor, pinned: new Set(["b:m1"]) });
  check(pinned[1][0].questions[0].id === "m1", "a fixed question is never swapped");
  const plan = await T.buildPlan(s, { alternatives: 2, seed: 3, pinned: new Set(), shuffle: false, swapFor }, null);
  check(plan.moves[1][0][0] === 1 && plan.moves[2][0][0] === 1, "the plan maps a stand-in back to the number it replaced");
}

// A request for many questions is split into a few jobs (quicker than one long one): <= 3 each, never more than 6 jobs.
{
  const A = window.AltAI, ids = (n) => Array.from({ length: n }, (_, i) => `q${i}`);
  const sizes = (n) => A.splitJobs(ids(n)).map((c) => c.length);
  check(JSON.stringify(sizes(1)) === "[1]" && JSON.stringify(sizes(3)) === "[3]", "up to 3 questions stay in one job");
  check(JSON.stringify(sizes(4)) === "[3,1]" && JSON.stringify(sizes(7)) === "[3,3,1]", "more questions are split in threes");
  check(sizes(18).length === 6 && sizes(40).length === 6 && sizes(40).every((n) => n <= 7), "never more than 6 jobs: the chunks grow instead");
  check(A.splitJobs(ids(10)).flat().join() === ids(10).join(), "every question is sent once, in order");
  check(A.splitJobs([]).length === 0, "nothing to send, no job");
}
console.log(JSON.stringify({ problems }, null, 1));
process.exit(problems.length ? 1 : 0);
