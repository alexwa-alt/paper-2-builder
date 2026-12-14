// Checks the shuffled copy ("Version B") of site/paper.js: the shuffle itself, and the PDF it makes.
// Called by tests/test_shuffle.py; prints a JSON summary, exits 1 with a list of problems if any check fails.
import { makeWindow, sampleQuestions } from "./site_env.mjs";

const problems = [];
const check = (ok, msg) => { if (!ok) problems.push(msg); };
const { window } = makeWindow({ files: ["paper.js"] });
const P = window.PaperPDF;
const base = { subject: "physics", subjectName: "Physics", code: "0625", minutes: 45, returnDoc: true };
const ids = (qs) => qs.map((q) => q.id).join(",");

// ---- the shuffle: same questions, none left in its own place, answer letters rarely line up
for (const n of [2, 3, 5, 20, 40]) {
  const qs = sampleQuestions("mcq", n);
  for (let trial = 0; trial < 30; trial++) {
    const out = P.shuffleOrder(qs);
    check(out.length === n && new Set(out.map((q) => q.id)).size === n, `n=${n}: the shuffle lost or repeated a question`);
    check(out.every((q, i) => q.id !== qs[i].id), `n=${n}: a question stayed where it was`);
    if (n >= 20) {
      const same = out.filter((q, i) => q.answer === qs[i].answer).length;
      check(same <= n * 0.15, `n=${n}: ${same} answers kept the same letter at the same number`);
    }
  }
}
check(P.shuffleOrder(sampleQuestions("mcq", 1)).length === 1, "one question should come back unchanged");
const qs0 = sampleQuestions("mcq", 6);
check(ids(qs0) === "mcq-1,mcq-2,mcq-3,mcq-4,mcq-5,mcq-6", "the shuffle changed its input list");
const mix = [{ kind: "mcq", name: "MC", questions: sampleQuestions("mcq", 6) }, { kind: "structured", name: "T", questions: sampleQuestions("structured", 3) }];
const sh = P.shuffleSections(mix);
check(ids(sh[1].questions) === ids(mix[1].questions), "structured sections must keep their order");
check(ids(sh[0].questions) !== ids(mix[0].questions), "multiple-choice section was not shuffled");
check(P.canShuffle(mix) && !P.canShuffle([mix[1]]) && !P.canShuffle([{ kind: "mcq", questions: sampleQuestions("mcq", 1) }]), "canShuffle is wrong");

// ---- PDF pages: cover + questions twice, then two answer keys
async function pages(label, run, want) {
  const o = {};
  await run(o);
  const n = o.doc.getNumberOfPages();
  check(n === want, `${label}: ${n} pages, expected ${want}`);
  return n;
}
// Same-height questions, so both versions paginate alike: cover + 4 pages of questions + a key page each.
const one = sampleQuestions("mcq", 12).map((q) => ({ ...q, pages: [{ ...q.pages[0], h_mm: 60 }] }));
const single = { cover: true, key: true, refs: false, kind: "mcq", title: "T" };
const build = (extra) => (o) => P.build(one, Object.assign(o, base, single, extra));
const nPlain = await pages("plain", build({}), 6);                                       // cover, 4 pages of questions, key
await pages("shuffled", build({ shuffle: true }), 12);                                    // twice that: 2 x (cover + 4 pages) + 2 keys
await pages("shuffled, no key", build({ key: false, shuffle: true }), 10);
await pages("shuffled, no cover", build({ cover: false, shuffle: true }), 10);
const mixedSecs = () => [{ kind: "mcq", name: "MC", questions: sampleQuestions("mcq", 8) }, { kind: "structured", name: "T", questions: sampleQuestions("structured", 3) }];
const mixedPlain = await (async () => { const o = { ...base, cover: true, key: true, title: "T" }; await P.buildMixed(mixedSecs(), o); return o.doc.getNumberOfPages(); })();
const o2 = { ...base, cover: true, key: true, title: "T", shuffle: true };
await P.buildMixed(mixedSecs(), o2);
const nMixed = o2.doc.getNumberOfPages();
// Mixed: Version B repeats the whole test (cover, every section) but the mark schemes are printed once, so the file is
// more than the plain one and at most twice as long (Version B's question pages can paginate a page differently).
check(nMixed > mixedPlain && nMixed <= mixedPlain * 2 + 1, `mixed shuffled has ${nMixed} pages, plain ${mixedPlain}`);
// Mark scheme only (the wizard's "mark scheme on its own"): no cover and no question pages, just the answer key / mark schemes.
await pages("mark scheme only, multiple choice", build({ markOnly: true, key: false }), 1);                     // the key is one page
const marksOnly = { ...base, cover: true, title: "T", markOnly: true };
const oM = { ...marksOnly }; await P.buildMixed(mixedSecs(), oM);
const oQ = { ...base, cover: true, key: false, title: "T" }; await P.buildMixed(mixedSecs(), oQ);
check(oM.doc.getNumberOfPages() >= 2 && oM.doc.getNumberOfPages() < mixedPlain, `mark scheme only (mixed): ${oM.doc.getNumberOfPages()} pages, the whole test is ${mixedPlain}`);
check(oM.doc.getNumberOfPages() + oQ.doc.getNumberOfPages() === mixedPlain, `mark scheme only (${oM.doc.getNumberOfPages()}) plus the questions alone (${oQ.doc.getNumberOfPages()}) should make the whole file (${mixedPlain})`);
for (const [label, run] of [["single", () => P.build(sampleQuestions("mcq", 1), { ...base, ...single, shuffle: true })],
                            ["mixed", () => P.buildMixed([{ kind: "structured", name: "T", questions: sampleQuestions("structured", 2) }], { ...base, cover: true, shuffle: true, title: "T" })]]) {
  let refused = false;
  try { await run(); } catch { refused = true; }
  check(refused, `${label}: a shuffled copy with nothing to shuffle should be refused`);
}

console.log(JSON.stringify({ summary: { plainPages: nPlain, mixedPlain, nMixed }, problems }, null, 1));
process.exit(problems.length ? 1 : 0);
