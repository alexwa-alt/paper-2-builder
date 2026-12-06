/* End-of-unit tests: chooses a balanced test from the questions of one unit (one syllabus topic).

   Pure functions with no page code, so tests/unit_test_check.mjs can run them on the real bank files in Node.
   app.js does the interface and passes in the unit's questions, already filtered.

   A question needs: id, effSection, refs[0].sn, kinds (question types or practical skills), and optionally
   tag {difficulty, marks, subpoints} and reserved (a staff-only question).

   Balance, in order of priority:
   1. sections: questions (MCQ) are shared between the unit's sections in proportion to how often each comes up,
      at least one each where there is room; structured questions avoid repeating a section;
   2. learning objectives: as many different ones as possible;
   3. question types or practical skills: a mix, no type in more than half the test;
   4. difficulty: about a quarter easier, half standard, a quarter harder, as far as the unit allows;
   5. length: exactly the number of questions, or the closest possible total to the marks asked for.
   Options: prefer staff-only questions (students can't have seen them), and avoid questions used in earlier
   versions of the test. */
(function (root) {
  "use strict";

  const DIFF_SHARE = { 1: 0.25, 2: 0.5, 3: 0.25 };

  function shuffled(a, rand) {
    a = a.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }
  const bump = (m, k, by = 1) => m.set(k, (m.get(k) || 0) + by);
  const diffOf = (q) => q.tag?.difficulty || 2;          // untagged questions count as standard
  const marksOf = (q) => q.tag?.marks || 0;
  const subsOf = (q) => q.tag?.subpoints || [];

  // What the unit can hold: questions for multiple choice, tagged marks for structured papers.
  function capacity(pool, kind) {
    return kind === "mcq" ? pool.length : pool.reduce((a, q) => a + marksOf(q), 0);
  }

  // Share n items between groups in proportion to their weights (largest remainder), at most cap[g] each,
  // first one each if minOne. Ties are broken at random.
  function shareOut(groups, n, rand, minOne) {
    const share = new Map(groups.map((g) => [g.key, 0]));
    const cap = new Map(groups.map((g) => [g.key, g.cap]));
    if (minOne && groups.length <= n) groups.forEach((g) => share.set(g.key, Math.min(1, g.cap)));
    let left = n - [...share.values()].reduce((a, b) => a + b, 0);
    while (left > 0) {
      const room = groups.filter((g) => cap.get(g.key) > share.get(g.key));
      if (!room.length) break;
      const total = room.reduce((a, g) => a + g.weight, 0);
      const exact = room.map((g) => ({ g, x: (left * g.weight) / total }));
      let given = 0;
      exact.forEach((e) => {
        const add = Math.min(Math.floor(e.x), cap.get(e.g.key) - share.get(e.g.key));
        share.set(e.g.key, share.get(e.g.key) + add); given += add;
      });
      left -= given;
      for (const e of shuffled(exact, rand).sort((a, b) => (b.x % 1) - (a.x % 1))) {
        if (left <= 0) break;
        if (cap.get(e.g.key) > share.get(e.g.key)) { share.set(e.g.key, share.get(e.g.key) + 1); left--; }
      }
    }
    return share;
  }

  // Difficulty targets for n questions: a quarter / half / quarter, moving any share the unit can't fill to the
  // other levels.
  function diffTargets(pool, n, rand) {
    const have = new Map();
    pool.forEach((q) => bump(have, diffOf(q)));
    const groups = [1, 2, 3].map((d) => ({ key: d, weight: DIFF_SHARE[d], cap: have.get(d) || 0 }));
    return shareOut(groups, n, rand, false);
  }

  // The running state of one attempt, and the cost of adding a question to it (lower is better).
  function tracker(n, opts, targets) {
    const t = { secs: new Map(), subs: new Set(), kinds: new Map(), diffs: new Map(), pairs: new Set(),
                chosen: new Set(), n, maxKind: Math.ceil(n / 2) };
    t.cost = (q) => {
      let c = 0;
      if (opts.avoid?.has(q.id)) c += 100;
      if (opts.preferReserved && !q.reserved) c += 6;
      const subs = subsOf(q);
      if (subs.length) c += (4 * subs.filter((s) => t.subs.has(s)).length) / subs.length;
      for (const k of q.kinds || []) {
        const have = t.kinds.get(k) || 0;
        if (have + 1 > t.maxKind) c += 4;
        c += (have * 3) / n;
        if (subs.some((s) => t.pairs.has(`${s}|${k}`))) c += 3;   // same objective and same type: a near-repeat
      }
      const d = diffOf(q);
      if ((t.diffs.get(d) || 0) + 1 > (targets.get(d) || 0)) c += 2;
      return c;
    };
    t.add = (q) => {
      t.chosen.add(q);
      bump(t.secs, q.effSection);
      const subs = subsOf(q);
      subs.forEach((s) => t.subs.add(s));
      (q.kinds || []).forEach((k) => { bump(t.kinds, k); subs.forEach((s) => t.pairs.add(`${s}|${k}`)); });
      bump(t.diffs, diffOf(q));
    };
    return t;
  }

  // Syllabus order of sections, easier questions first within each section.
  function order(qs, sectionOrder) {
    const at = new Map(sectionOrder.map((c, i) => [c, i]));
    const pos = (q) => (at.has(q.effSection) ? at.get(q.effSection) : 1e6);
    return qs.slice().sort((a, b) => pos(a) - pos(b) || diffOf(a) - diffOf(b) || a.refs[0].sn - b.refs[0].sn);
  }

  // Many random attempts; pick at random among the near-best, so each press gives a different test.
  function bestOf(attempts, run, rand) {
    const papers = new Map();
    for (let i = 0; i < attempts; i++) {
      const p = run();
      const key = p.chosen.map((q) => q.id).sort().join(" ");
      if (!papers.has(key) || papers.get(key).score > p.score) papers.set(key, p);
    }
    const all = [...papers.values()];
    const lowest = Math.min(...all.map((p) => p.score));
    const good = all.filter((p) => p.score <= lowest + 1);
    return good[Math.floor(rand() * good.length)];
  }

  function chooseMCQ(pool, opts, rand) {
    const n = Math.min(opts.size, pool.length);
    const bySec = new Map();
    pool.forEach((q) => { if (!bySec.has(q.effSection)) bySec.set(q.effSection, []); bySec.get(q.effSection).push(q); });
    const targets = diffTargets(pool, n, rand);
    const avoidable = opts.avoid?.size && pool.filter((q) => !opts.avoid.has(q.id)).length >= n;
    return bestOf(opts.attempts || 150, () => {
      // Each section's share is capped by its unused questions, while there are enough unused ones overall.
      const fresh = (qs) => (avoidable ? qs.filter((q) => !opts.avoid.has(q.id)).length : qs.length);
      const groups = [...bySec].map(([key, qs]) => ({ key, weight: qs.length, cap: fresh(qs) }));
      const share = shareOut(groups, n, rand, true);
      const slots = shuffled([...share].flatMap(([sec, k]) => Array(k).fill(sec)), rand);
      const t = tracker(n, opts, targets);
      let score = 0;
      const options = new Map([...bySec].map(([s, qs]) => [s, shuffled(qs, rand)]));
      for (const sec of slots) {
        let best = null, bestCost = Infinity;
        for (const q of options.get(sec)) {
          if (t.chosen.has(q)) continue;
          const c = t.cost(q);
          if (c < bestCost) { best = q; bestCost = c; }
        }
        if (!best) continue;
        score += bestCost; t.add(best);
      }
      return { chosen: [...t.chosen], score };
    }, rand);
  }

  function chooseStructured(pool, opts, rand) {
    pool = pool.filter((q) => marksOf(q));
    const target = Math.min(opts.size, capacity(pool, "structured"));
    if (!pool.length || !target) return { chosen: [], score: 0 };
    const smallest = Math.min(...pool.map(marksOf));
    // Every question is longer than the test: take one of the shortest (the caller says so).
    if (smallest > target) {
      const shortest = pool.filter((q) => marksOf(q) === smallest);
      return { chosen: [shortest[Math.floor(rand() * shortest.length)]], score: 0 };
    }
    const mean = capacity(pool, "structured") / pool.length;
    const nEst = Math.max(1, Math.round(target / mean));
    const targets = diffTargets(pool, nEst, rand);
    const best = bestOf(opts.attempts || 600, () => {
      const t = tracker(nEst, opts, targets);
      let marks = 0, score = 0;
      const options = shuffled(pool, rand);
      while (target - marks >= smallest) {
        const room = target - marks;
        let best = null, bestCost = Infinity;
        for (const q of options) {
          if (marksOf(q) > room || t.chosen.has(q)) continue;
          const rest = room - marksOf(q);
          const c = t.cost(q) + (t.secs.get(q.effSection) || 0) * 8 + (rest === 0 ? -1 : rest < smallest ? 3 : 0) +
            rand() * 3;      // so that each attempt tries a different combination

          if (c < bestCost) { best = q; bestCost = c; }
        }
        if (!best) break;
        score += bestCost; marks += marksOf(best); t.add(best);
      }
      const chosen = closer([...t.chosen], pool, target, opts);
      marks = chosen.reduce((a, q) => a + marksOf(q), 0);
      return { chosen, score: score + Math.abs(target - marks) * 20 };
    }, rand);
    best.chosen = exactFill(best.chosen, pool, target);
    return best;
  }

  // Get closer to the target marks by adding a question that fits, or swapping one question for another
  // (questions from earlier versions only if nothing else gets as close).
  function closer(chosen, pool, target, opts) {
    const total = (qs) => qs.reduce((a, q) => a + marksOf(q), 0);
    const avoided = (q) => (opts.avoid?.has(q.id) ? 1 : 0);
    for (let round = 0; round < 6; round++) {
      const marks = total(chosen);
      if (marks === target) break;
      const inTest = new Set(chosen);
      let best = null, bestGap = target - marks, bestAvoid = 0;
      const consider = (next, gap) => {
        const av = next.reduce((a, q) => a + avoided(q), 0);
        if (gap < bestGap || (gap === bestGap && best && av < bestAvoid)) { best = next; bestGap = gap; bestAvoid = av; }
      };
      for (const o of pool) {
        if (inTest.has(o)) continue;
        if (marks + marksOf(o) <= target) consider([...chosen, o], target - marks - marksOf(o));
        chosen.forEach((q, i) => {
          const m = marks - marksOf(q) + marksOf(o);
          if (m <= target) consider(chosen.map((x, j) => (j === i ? o : x)), target - m);
        });
      }
      if (!best) break;
      chosen = best;
    }
    return chosen;
  }

  // If some set of the unit's questions gets closer to the target marks than `chosen`, switch to the closest such
  // set that keeps as many of the chosen (balanced) questions as possible: a small knapsack calculation.
  function exactFill(chosen, pool, target) {
    const marks = chosen.reduce((a, q) => a + marksOf(q), 0);
    if (marks === target) return chosen;
    const keep = new Set(chosen);
    const items = pool.filter((q) => marksOf(q) && marksOf(q) <= target);
    const NONE = -Infinity;
    let best = new Array(target + 1).fill(NONE);
    best[0] = 0;
    const took = [];                                  // took[i][s]: item i is in the best set making s marks
    items.forEach((q, i) => {
      const m = marksOf(q), v = keep.has(q) ? 1 : 0, next = best.slice(), row = new Uint8Array(target + 1);
      for (let s = m; s <= target; s++) {
        if (best[s - m] !== NONE && best[s - m] + v > next[s]) { next[s] = best[s - m] + v; row[s] = 1; }
      }
      best = next; took.push(row);
    });
    let s = target;
    while (s > 0 && best[s] === NONE) s--;
    if (s <= marks) return chosen;
    const out = [];
    for (let i = items.length - 1; i >= 0 && s > 0; i--) {
      if (took[i][s]) { out.push(items[i]); s -= marksOf(items[i]); }
    }
    return out;
  }

  // Build a test. opts: {kind: "mcq" | "structured", size: questions (MCQ) or marks, sectionOrder: [codes],
  // preferReserved, avoid: Set of ids, rand}. Returns {ids, count, marks, capacity, short, over, reused, reserved, …}.
  // over: every question was longer than the marks asked for, so the test is one of the shortest questions.
  function build(pool, opts) {
    const rand = opts.rand || Math.random;
    const cap = capacity(pool, opts.kind);
    let pick;
    if (opts.kind === "mcq") pick = chooseMCQ(pool, opts, rand);
    else {
      // Unused questions first; questions from earlier versions only if that gets strictly closer to the marks.
      const fresh = opts.avoid?.size ? pool.filter((q) => !opts.avoid.has(q.id)) : pool;
      pick = chooseStructured(fresh, opts, rand);
      const sum = (p) => p.chosen.reduce((a, q) => a + marksOf(q), 0);
      if (fresh !== pool && sum(pick) < Math.min(opts.size, capacity(pool, "structured"))) {
        const any = chooseStructured(pool, opts, rand);
        if (sum(any) > sum(pick)) pick = any;
      }
    }
    const qs = order(pick.chosen, opts.sectionOrder || []);
    return {
      ids: qs.map((q) => q.id),
      count: qs.length,
      marks: opts.kind === "mcq" ? qs.length : qs.reduce((a, q) => a + marksOf(q), 0),
      capacity: cap,
      short: cap < opts.size,
      over: opts.kind !== "mcq" && qs.length > 0 && qs.reduce((a, q) => a + marksOf(q), 0) > opts.size,
      reused: opts.avoid ? qs.filter((q) => opts.avoid.has(q.id)).length : 0,
      reserved: qs.filter((q) => q.reserved).length,
      sections: new Set(qs.map((q) => q.effSection)).size,
      objectives: new Set(qs.flatMap(subsOf)).size,
      diffs: [1, 2, 3].map((d) => qs.filter((q) => diffOf(q) === d).length),
    };
  }

  // The topic number in another paper that matches topic `num` of this paper: the topic with the same title, or
  // else the same number if that topic's title isn't one of this paper's (an older name for the same topic, such
  // as "General physics" for "Motion, forces and energy"). Papers can number their topics differently (Biology
  // Paper 4 has no "Biological molecules"), so the number alone isn't enough. Returns a string, or null.
  const normTitle = (t) => String(t || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
  function matchTopic(ourChapters, num, otherChapters) {
    num = String(num);
    const ref = ourChapters.find((c) => String(c.num) === num);
    const byTitle = otherChapters.find((c) => normTitle(c.title) === normTitle(ref?.title));
    if (byTitle) return String(byTitle.num);
    const ours = new Set(ourChapters.map((c) => normTitle(c.title)));
    const same = otherChapters.find((c) => String(c.num) === num);
    return same && !ours.has(normTitle(same.title)) ? num : null;
  }

  const api = { build, capacity, order, shareOut, matchTopic, normTitle };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.UnitTest = api;
})(typeof window !== "undefined" ? window : globalThis);
