// Checks the review queue's ordering (site/review.js): only unreviewed structured variants, riskiest first, stale ones left out.
// Called by tests/test_review.py; prints a JSON summary, exits 1 listing any problems.
import { makeWindow } from "./site_env.mjs";

const problems = [];
const check = (ok, msg) => { if (!ok) problems.push(msg); };
const { window } = makeWindow({ files: ["altai.js", "review.js"] });
const R = window.Review;
const v = (id, extra = {}) => ({ id, structured: true, base: "b1", status: "unreviewed", solve: "agree", notes: [], ...extra });
const books = {
  "physics-p4": { questions: { "p4-2": { variants: [v("clean"), v("old", { status: "approved" }), v("gone", { status: "retired" }), v("stale", { base: "zz" })] },
                               "p4-10": { variants: [v("unsure", { solve: "uncertain" })] } } },
  "biology-p6": { questions: { "p6-3": { variants: [v("arb", { solve: "uncertain", notes: ["check: a reviewer's concern about the mark scheme was re-checked and judged a false alarm (x)"] }),
                                                    { id: "mcq", base: "b1" }] } } },
};
const q = R.buildQueue(books, { "physics-p4": { "p4-2": "b1", "p4-10": "b1" }, "biology-p6": { "p6-3": "b1" } });
check(q.map((x) => x.v.id).join() === "arb,unsure,clean", `order was ${q.map((x) => x.v.id)}`);
check(q[0].risk === 3 + 4 + 2, `risk of the arbitrated biology variant was ${q[0].risk}`);
check(!q.some((x) => ["old", "gone", "stale", "mcq"].includes(x.v.id)), "reviewed, retired, stale or non-structured variants must not be queued");
check(R.reasonsOf(v("t", { notes: ["parametric: made by code"] }), "physics-p4").length === 1, "a template variant has one (small) flag");
check(R.reasonsOf(v("s", { solve: "agree", score: [3, 4] }), "physics-p4")[0].weight === 4, "a lost mark is a heavy flag");
const c = R.counts(books);
check(c.approved === 1 && c.retired === 1 && c.unreviewed === 5, `counts were ${JSON.stringify(c)}`);
console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
