/* Building a paper with AI (staff only): the parts that need no page, so tests/aibuild_check.mjs can run them in Node.

   How it works: the ordinary (conventional) builder makes a paper first. This file turns that paper and the questions it
   was chosen from into a request for the AI job (workflow 8): a SHORTLIST (the paper's questions plus extra ones from the
   same sections, about 2.5 times as many in all), a TARGET (how many questions or marks the paper must have) and QUOTAS
   (how many questions each section may have, within one of the conventional paper's). The AI picks and orders the paper
   from the shortlist, checking that no question gives away another's answer and that none repeat another's content.
   app.js does the page part (buttons, sending, waiting, showing the result).

   A question needs: id, effSection, and for structured papers tag.marks. */
(function (root) {
  "use strict";

  const FACTOR = 2.5;           // shortlist size relative to the paper
  const LIMIT = 300;            // the job refuses longer shortlists (config.yaml: ai_build.max_shortlist)
  const TICKET_WAIT_MS = 25 * 60 * 1000;

  function shuffled(a, rand) {
    a = a.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  const marksOf = (q) => (q.tag && q.tag.marks) || 0;

  // The request's content for a paper the conventional builder made.
  //   pool: the questions the conventional builder chose from; ids: the paper it made; mcq: Paper 2 style (counted in
  //   questions) or not (counted in marks); requested: the size asked for (questions or marks).
  // Returns {shortlist, target, quotas}.
  function plan({ pool, ids, mcq, requested, rand = Math.random, factor = FACTOR, limit = LIMIT }) {
    const byId = new Map(pool.map((q) => [q.id, q]));
    const chosen = ids.map((id) => byId.get(id)).filter(Boolean);
    const perSection = new Map();
    chosen.forEach((q) => perSection.set(q.effSection, (perSection.get(q.effSection) || 0) + 1));

    const quotas = {};
    perSection.forEach((n, s) => { quotas[s] = { min: Math.max(0, n - 1), max: n + 1 }; });

    // Extras only from sections the paper already uses, so every shortlisted question fits the quotas.
    const have = new Set(chosen.map((q) => q.id));
    const extras = new Map();
    for (const q of shuffled(pool, rand)) {
      if (have.has(q.id) || !perSection.has(q.effSection)) continue;
      if (!mcq && !marksOf(q)) continue;                      // a structured question without marks can't be placed
      if (!extras.has(q.effSection)) extras.set(q.effSection, []);
      extras.get(q.effSection).push(q);
    }
    const shortlist = chosen.map((q) => q.id);
    const more = [];
    perSection.forEach((n, s) => {
      const want = Math.max(0, Math.ceil(n * factor) - n);
      let list = extras.get(s) || [];
      if (!mcq) {       // marks must still add up: prefer extras worth the same as a question of the paper in this section
        const worth = new Set(chosen.filter((q) => q.effSection === s).map(marksOf));
        list = list.filter((q) => worth.has(marksOf(q))).concat(list.filter((q) => !worth.has(marksOf(q))));
      }
      more.push(...list.slice(0, want));
    });
    for (const q of shuffled(more, rand)) {
      if (shortlist.length >= limit) break;
      shortlist.push(q.id);
    }
    // Keep the paper's own questions first, then the extras: the order is no hint to the AI (the job shuffles it).

    let target;
    if (mcq) target = { count: chosen.length };
    else {
      const total = chosen.reduce((a, q) => a + marksOf(q), 0);
      target = total >= requested ? { marks: total } : { min_marks: total, max_marks: requested };
    }
    return { shortlist, target, quotas };
  }

  // MIXED papers (sections from several papers): the request has one part per paper, and a mixed check or result writes
  // each question as "<bank>/<id>" because ids repeat between banks.
  const qualify = (bank, id) => `${bank}/${id}`;
  // [{bank, ids}] in order of first appearance, from qualified ids ("physics-p4/p4-12"); a plain id has no bank ("").
  function splitOrder(order) {
    const out = [];
    for (const q of order || []) {
      const at = String(q).indexOf("/");
      const bank = at < 0 ? "" : String(q).slice(0, at), id = at < 0 ? String(q) : String(q).slice(at + 1);
      let part = out.find((p) => p.bank === bank);
      if (!part) out.push(part = { bank, ids: [] });
      part.ids.push(id);
    }
    return out;
  }

  // What the page should show for a finished job: {ok, order, lines (short messages), reasons [{id, text}],
  // concerns [text], swaps [text], unfixed [text], notes [text], cost}. ok is false when the conventional paper stays.
  function summarize(result) {
    const r = result || {};
    const concerns = (r.concerns || []).map((c) => {
      const ids = (c.ids || []).join(", ");
      const kind = { giveaway: "Give-away", overlap: "Overlap", flow: "Order" }[c.kind] || "Concern";
      return `${kind} (${ids}): ${c.explanation}`;
    });
    const swaps = (r.swaps || []).map((s) => `${s.out} replaced by ${s.in}: ${s.why}`);
    const order = r.order || [];
    const ok = !r.fallback && !r.error && order.length > 0;
    return {
      ok, mode: r.mode, order,
      error: r.error || "",
      why: r.why || [],
      reasons: order.map((id) => ({ id, text: (r.reasons || {})[id] || "" })),
      concerns, swaps,
      unfixed: r.unfixed || [],
      notes: r.data_notes || [],
      cost: r.usage && typeof r.usage.usd === "number" ? r.usage.usd : null,
    };
  }

  // How far along a job probably is, 0 to 0.95, from the time since it was sent. The site can't see inside the job, so
  // this is an estimate (a real build took about two minutes, plus a minute or so for the site to republish): it rises
  // quickly at first and slows down, and never reaches 100% until the result has really arrived.
  const TYPICAL_MS = 3 * 60 * 1000;
  function progress(elapsedMs, typical = TYPICAL_MS) {
    if (!(elapsedMs > 0)) return 0;
    return Math.min(0.95, 1 - Math.exp(-elapsedMs / (typical * 0.6)));
  }

  const api = { plan, summarize, progress, qualify, splitOrder, FACTOR, LIMIT, TICKET_WAIT_MS, TYPICAL_MS };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.AIBuild = api;
})(typeof window !== "undefined" ? window : globalThis);
