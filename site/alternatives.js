/* "Make alternatives": the view that turns one test into up to three alternative versions (B, C, D), so classes who
   sit the test on different days cannot pass answers on to each other.

   Shuffling works for everyone. The AI options (new numbers, new context) are staff only and use altai.js, which keeps
   every AI-written variant in an encrypted bank; AI data regeneration is not built yet. See PLAN-alternative-tests.md. Everything here is plain browser code, and the planning part (buildPlan,
   limits) is pure so tests/alternatives_check.mjs can run it in Node.

   How it fits with the rest of the site:
   - paper.js does the shuffling (PaperPDF.makeVersions) and prints every version (PDF) - word.js does the same for Word.
   - The shuffle is driven by a seed. The same seed gives the same versions, so what this view shows is exactly what is
     printed, and "Reshuffle" just picks a new seed.
   - app.js gives this file a "host" with what it needs from the page: the test's sections, the checked-text lookup
     (for shuffling A-D options), and the download function. */
window.AltTests = (() => {
  "use strict";

  const MAX_ALT = 3;                                   // alternatives besides the original (Version A)
  const KEY = "qbank.alt.v1";
  const newSeed = () => Math.floor(Math.random() * 0xFFFFFFFF) >>> 0;
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const pinKey = (s, q) => `${s.bank || ""}:${q.id}`;

  // ---------------------------------------------------------------- pure planning
  /* How many alternatives this test can have. Every version must put each question at a number no other version
     uses, which needs at least (versions) questions that can move in some section, so the biggest section (not
     counting fixed questions) sets the limit. Returns {max, movable} (movable: questions per section that can move). */
  function limits(sections, pinned = new Set()) {
    // a method question that ends a section stays last in every version, so it does not count as able to move
    const movable = sections.map((s) => s.questions.filter((q, i) => !pinned.has(pinKey(s, q))
      && !(s.kind !== "mcq" && s.questions.length > 1 && i === s.questions.length - 1 && q.method === true && q.tag && q.tag.marks)).length);
    const biggest = Math.max(0, ...movable);
    return { max: biggest < 2 ? 0 : Math.min(MAX_ALT, biggest - 1), movable };
  }

  /* The versions for a seed. cfg: {alternatives, seed, pinned (Set of "bank:id"), shuffle (default true), variantFor (AI variants)}. makeHook(rng): the A-D option
     shuffler from mcqtext.js (drawing nothing, for the on-screen plan) or null. Returns the sections of each version
     (index 0 is the test as built) and, for each section, where each question went. */
  async function buildPlan(sections, cfg, makeHook) {
    const P = window.PaperPDF;
    const count = cfg.alternatives + 1;
    const rng = P.seededRng(cfg.seed);
    const hasMCQ = sections.some((s) => s.kind === "mcq");
    const shuffle = cfg.shuffle !== false;
    const retypeset = hasMCQ && makeHook ? await makeHook(rng, !shuffle) : null;
    const versions = await P.makeVersions(sections, count, {
      random: rng, retypeset, shuffleStructured: true, pinned: cfg.pinned,
      keepOrder: !shuffle, variantFor: cfg.variantFor || undefined, swapFor: cfg.swapFor || undefined,
    });
    // moves[version][section] = for each number in that section, the number (within the section) it had in Version A
    const moves = versions.map((secs) => secs.map((s, si) => {
      const where = new Map(sections[si].questions.map((q, i) => [q.id, i + 1]));
      return s.questions.map((q) => where.get(q.swap ? q.swap.from : q.id));
    }));
    return { versions, moves, count };
  }

  // ---------------------------------------------------------------- "write a method" questions (no AI)
  /* Many end-of-unit tests finish with a practical question where the student writes a method (Paper 6 "plan an investigation").
     Which practical it is doesn't matter, so another such question can stand in for it. A method question is one big question
     with one part only and 6 to 8 marks, with its page images and mark scheme. scripts/method_questions.py works that out from
     the text versions and writes site/data/<bank>/method.json; app.js reads it and sets q.method. (Keep the rule in one place:
     scripts/alternatives/methods.py.) It also needs a mark total here, to find stand-ins of about the same marks. */
  const isMethod = (q) => !!(q && q.method && q.tag && q.tag.marks && q.pages && q.pages.length && q.ms && q.ms.length);
  /* Other questions of the same bank that could stand in for q: also method questions, within one mark of it, not already in the test.
     Same marks first. Returns them in a fixed order (sorted by id) so a seeded shuffle is repeatable. */
  const unitOf = (q) => String(q.effSection || q.section || q.chapter || "").split(".")[0];
  function methodPool(q, all, inTest, no = new Set()) {
    const m = q.tag.marks;
    return all.filter((c) => c.id !== q.id && !inTest.has(c.id) && !no.has(c.id) && isMethod(c) && Math.abs(c.tag.marks - m) <= 1)
      .sort((a, b) => (Math.abs(a.tag.marks - m) - Math.abs(b.tag.marks - m)) || (a.id < b.id ? -1 : 1));
  }
  /* rows: [{key, q, pool}]. For each one picks up to MAX_ALT different stand-ins (none used twice in the test), the same marks first,
     shuffled within each mark total by the seeded random function. Returns Map key -> [question, ...] (index 0 is for Version B). */
  function assignSwaps(rows, rng, sameUnit = false, prefer = []) {
    const taken = new Set(), out = new Map();
    for (const r of rows) {
      const groups = new Map();
      // with sameUnit, questions from the same unit (the first number of the syllabus section) come before the rest
      for (const c of r.pool) { const d = (sameUnit && unitOf(c) !== unitOf(r.q) ? 100 : 0) + Math.abs(c.tag.marks - r.q.tag.marks); if (!groups.has(d)) groups.set(d, []); groups.get(d).push(c); }
      const ordered = [...groups.keys()].sort((a, b) => a - b).flatMap((d) => { const g = groups.get(d); for (let i = g.length - 1; i > 0; i--) { const j = Math.floor(rng() * (i + 1)); [g[i], g[j]] = [g[j], g[i]]; } return g; });
      // "bank:id" the teacher chose in the wizard come first, in the order chosen; the rest follow as before
      const bank = (r.s || {}).bank;
      const liked = prefer.map((k) => r.pool.find((c) => `${bank}:${c.id}` === k)).filter(Boolean);
      const picks = [];
      for (const c of [...liked, ...ordered]) { if (picks.length >= MAX_ALT) break; if (!taken.has(c.id)) { taken.add(c.id); picks.push(c); } }
      out.set(r.key, picks);
    }
    return out;
  }

  // ---------------------------------------------------------------- the view
  let host = null, cfg = null, token = 0, curAlts = 1;
  /* The method questions in the test: rows [{key, q, s, pool}] and how many alternatives the stand-ins can cover (cap). */
  const sw = { rows: [], cap: 0, no: new Set(), prefer: [] };           // no: stand-ins the teacher sent back ("Use a different one")
  /* The AI part's state. It lives as long as the page, so reopening the view keeps the review. rows: one per question that can
     be rewritten (checked text, not fixed): {id, key, base, no (number in the test)}. use / no: variant ids the teacher accepted /
     rejected. book: the variant bank as last read (null until read). */
  const ai = { kind: "", rows: [], books: {}, idx: {}, bases: new Map(), est: null, need: [], busy: false, status: "", error: "", usage: null,
               use: new Set(), no: new Set(), abort: null, ms: new Set(),
               listOf(r) { return AltAI.stored(ai.books[r.bank], r.id, r.base, ai.kind); } };
  /* The text with every word that is not in the original wrapped in <mark>, so the changes stand out (numbers, new objects). */
  function hl(text, ref) {
    const known = new Set(String(ref || "").toLowerCase().split(/\s+/).map((w) => w.replace(/[.,;:()]+$/, "")));
    return String(text).split(/(\s+)/).map((w) => (/^\s*$/.test(w) || known.has(w.toLowerCase().replace(/[.,;:()]+$/, "")) ? markup(w) : `<mark>${markup(w)}</mark>`)).join("");
  }
  const markup = (t) => esc(t).replace(/\^\{([^}]*)\}/g, "<sup>$1</sup>").replace(/_\{([^}]*)\}/g, "<sub>$1</sub>");
  const $ = (sel) => document.querySelector(sel);

  function load() {
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY)) || {}; } catch { /* none saved */ }
    return { shuffle: saved.shuffle !== false, alternatives: saved.alternatives || 1, seed: saved.seed || newSeed(),
             pinned: new Set(saved.pinned || []), numbers: !!saved.numbers, context: !!saved.context, methods: saved.methods !== false, sameUnit: saved.sameUnit !== false };
  }
  function save() {
    try {
      localStorage.setItem(KEY, JSON.stringify({ shuffle: cfg.shuffle, alternatives: cfg.alternatives, seed: cfg.seed, pinned: [...cfg.pinned], numbers: cfg.numbers, context: cfg.context, methods: cfg.methods, sameUnit: cfg.sameUnit }));
    } catch { /* storage unavailable: the choices just won't persist */ }
  }

  const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
  const letter = (i) => String.fromCharCode(65 + i);

  const NUMBERS_HELP = "Questions with calculations are given a new, valid set of values. Questions built on a table or a graph get a new, similar set of data (the table or graph is redrawn, and the answers and mark scheme are worked out from it again). A picture that shows no numbers is printed unchanged; one that does is left out and described in words. The AI writes the new question; code then checks the arithmetic, and a second AI solves it blind to confirm the answer. You review every rewritten question before it is printed.";
  const CONTEXT_HELP = "The scenario of a question is rewritten (snooker balls on a table become steel balls on ice) while the physics stays the same. The AI writes it, a second AI solves it blind, and you review every rewritten question before it is printed.";

  function shell() {
    const help = (t, topic) => `<span class="help" data-help="${esc(t)}">${esc(topic)}</span>`;
    return `
    <section class="alt-card" aria-labelledby="alt-h-options">
      <h3 id="alt-h-options"><span class="step-n">1</span> How should the alternatives differ?</h3>
      <fieldset class="options alt-options">
        <label class="check"><input type="checkbox" id="alt-shuffle"> <span>Shuffle question order ${help("Every alternative puts the questions in a different order, and no two versions have the same question at the same number. In multiple-choice sections the A, B, C and D options are also shuffled for questions that have a checked text version, so the answer letters differ too. Other questions keep their picture and option order.\n\nStructured questions are shuffled as well; their mark schemes are then printed once for each version, because the question numbers differ.", "Shuffle question order")}</span></label>
        <label class="check"><input type="checkbox" id="alt-numbers"> <span>AI numerical rewriting <span class="alt-soon" data-staff-note>Staff only</span> ${help(NUMBERS_HELP, "AI numerical rewriting")}</span></label>
        <label class="check"><input type="checkbox" id="alt-context"> <span>AI context shifting <span class="alt-soon" data-staff-note>Staff only</span> ${help(CONTEXT_HELP, "AI context shifting")}</span></label>
        <label class="check" id="alt-methods-row" hidden><input type="checkbox" id="alt-methods"> <span>Swap in a different method question <span id="alt-methods-n"></span> ${help("Some tests end with a practical question where students write a method (plan an investigation). Which practical it is doesn't matter, because the skill is the same, so each alternative can use a different one: another past-paper question of the same kind (one big question, no parts) and about the same marks. No AI is used, and each version prints its own mark scheme.", "Swap in a different method question")}</span></label>
      </fieldset>
      <label class="check alt-sub" id="alt-sameunit-row" hidden><input type="checkbox" id="alt-sameunit"> <span>Prefer questions from the same unit as the one they replace</span></label>
      <p class="muted small" id="alt-ai-note"></p>
    </section>
    <section class="alt-card" id="alt-ai-card" aria-labelledby="alt-h-ai" hidden>
      <h3 id="alt-h-ai"><span class="step-n">AI</span> Alternative questions</h3>
      <div id="alt-ai"></div>
    </section>
    <section class="alt-card" id="alt-swap-card" aria-labelledby="alt-h-swap" hidden>
      <h3 id="alt-h-swap"><span class="step-n">⇄</span> Swapped-in method questions</h3>
      <div id="alt-swap"></div>
    </section>
    <section class="alt-card" aria-labelledby="alt-h-count">
      <h3 id="alt-h-count"><span class="step-n">2</span> How many alternatives?</h3>
      <label class="field inline alt-count"><span>Alternatives to make (1 to ${MAX_ALT})</span>
        <input type="number" id="alt-count" min="1" max="${MAX_ALT}" step="1" inputmode="numeric"></label>
      <p class="muted small" id="alt-count-note"></p>
    </section>
    <section class="alt-card" aria-labelledby="alt-h-plan">
      <h3 id="alt-h-plan"><span class="step-n">3</span> The versions
        <button type="button" class="ghost" id="alt-reshuffle">Reshuffle</button></h3>
      <div id="alt-plan"><p class="muted">Working out the versions…</p></div>
    </section>
    <section class="alt-card" aria-labelledby="alt-h-q">
      <h3 id="alt-h-q"><span class="step-n">4</span> Your questions</h3>
      <p class="muted small">Tick <b>Keep fixed</b> for a question that must stay exactly as it is and where it is in every version.</p>
      <div id="alt-questions"></div>
    </section>
    <p id="alt-message" class="muted small" role="status" aria-live="polite"></p>`;
  }

  function open() {
    cfg = load();
    $("#alt").hidden = false;
    document.body.classList.add("preview-open");
    $("#alt-body").innerHTML = shell();
    $("#alt-shuffle").checked = cfg.shuffle;
    $("#alt-methods").checked = cfg.methods;
    $("#alt-sameunit").checked = cfg.sameUnit;
    const staff = host.staff();
    for (const id of ["numbers", "context"]) {
      const box = $(`#alt-${id}`);
      box.disabled = !staff || !host.aiBanks().length;
      box.checked = !box.disabled && cfg[id];
      cfg[id] = box.checked;
    }
    document.querySelectorAll("[data-staff-note]").forEach((el) => { el.hidden = staff; });
    $("#alt-ai-note").textContent = !staff ? "The AI options are for staff: unlock staff mode to use them."
      : !host.aiBanks().length ? "The AI options are not available for this paper type yet (they work for Physics Paper 2 and Paper 4)." : "";
    $("#alt-count").value = cfg.alternatives;
    $("#alt-body").addEventListener("input", onInput);
    $("#alt-body").addEventListener("click", onClick);
    refresh();
    $("#alt-close").focus();
  }

  function close() {
    $("#alt").hidden = true;
    document.body.classList.remove("preview-open");
    $("#alt-body").removeEventListener("input", onInput);
    $("#alt-body").removeEventListener("click", onClick);
  }

  function onInput(e) {
    if (e.target.dataset && e.target.dataset.ms !== undefined) {          // show or hide the mark schemes, no redraw needed
      if (e.target.checked) ai.ms.add(e.target.dataset.ms); else ai.ms.delete(e.target.dataset.ms);
      const side = e.target.closest(".alt-aiq").querySelector(".alt-side");
      side.classList.toggle("show-ms", e.target.checked);
      return;
    }
    if (e.target.id === "alt-shuffle") cfg.shuffle = e.target.checked;
    else if (e.target.id === "alt-methods") cfg.methods = e.target.checked;
    else if (e.target.id === "alt-sameunit") cfg.sameUnit = e.target.checked;
    else if (e.target.id === "alt-numbers" || e.target.id === "alt-context") cfg[e.target.id.slice(4)] = e.target.checked;
    else if (e.target.dataset && e.target.dataset.use !== undefined) {
      if (e.target.checked) ai.use.add(e.target.dataset.use); else ai.use.delete(e.target.dataset.use);
      if (e.target.checked) ai.no.delete(e.target.dataset.use); else ai.no.add(e.target.dataset.use);
    }
    else if (e.target.id === "alt-count") {
      const n = Math.floor(+e.target.value);
      if (!Number.isFinite(n)) return;                        // still typing
      cfg.alternatives = Math.max(1, Math.min(MAX_ALT, n));
    } else if (e.target.dataset && e.target.dataset.pin !== undefined) {
      const k = e.target.dataset.pin;
      if (e.target.checked) cfg.pinned.add(k); else cfg.pinned.delete(k);
    } else return;
    save();
    refresh();
  }

  function onClick(e) {
    if (e.target.id === "alt-reshuffle") { cfg.seed = newSeed(); save(); refresh(); return; }
    const b = e.target.closest ? e.target.closest("button") : null;
    if (!b) return;
    if (b.dataset.swapno) { sw.no.add(b.dataset.swapno); refresh(); return; }
    if (b.id === "alt-swap-reset") { sw.no.clear(); refresh(); return; }
    if (b.id === "alt-ai-write") generate(ai.need, false);
    else if (b.dataset.regen) { const [bank, id] = b.dataset.regen.split("/"); generate([{ bank, id }], true); }
    else if (b.id === "alt-ai-accept") {
      for (const r of ai.rows) for (const v of ai.listOf(r)) if (v.solve === "agree" && !ai.no.has(v.id)) ai.use.add(v.id);
      refresh();
    } else if (b.id === "alt-ai-stop" && ai.abort) ai.abort.abort();
  }

  async function refresh() {
    const mine = ++token;
    await host.prepare();
    if (mine !== token) return;
    const sections = host.sections();
    const lim = limits(sections, cfg.pinned);
    const kinds = AltAI.kindsFor(cfg.numbers, cfg.context);
    curAlts = Math.max(1, cfg.alternatives);
    await loadAI(sections, kinds);
    if (mine !== token) return;
    await loadSwaps(sections);
    if (mine !== token) return;
    const accepted = ai.rows.reduce((n, r) => n + acceptedFor(r).length, 0);
    // With shuffling on, every version needs its own number for each question, which caps the count; with only AI variants
    // the order doesn't change, so the count is the teacher's choice.
    const cap = Math.max(cfg.shuffle ? lim.max : (kinds.length && accepted ? MAX_ALT : 0), cfg.methods ? sw.cap : 0);
    const alts = Math.min(cfg.alternatives, cap);
    curAlts = Math.max(1, cfg.alternatives);
    const total = sections.reduce((a, s) => a + s.questions.length, 0);
    const word = $("#alt-download-word"), pdf = $("#alt-download");
    $("#alt-summary").textContent = `${plural(total, "question")}${sections.length > 1 ? ` in ${plural(sections.length, "section")}` : ""}`;

    const note = $("#alt-count-note");
    const ready = cap >= 1;
    $("#alt-count").max = Math.max(1, cap);
    $("#alt-count").disabled = !ready;
    if (!cfg.shuffle && !kinds.length && !(cfg.methods && sw.cap)) note.textContent = "Tick at least one option above.";
    else if (!cfg.shuffle && !accepted) note.textContent = "Accept at least one rewritten question below to make alternatives without shuffling.";
    else if (cap < 1) note.textContent = "A test needs at least two questions that can move (not fixed) to make an alternative.";
    else {
      note.textContent = `This makes ${plural(alts + 1, "version")}: Version A (your test as it is now)${alts ? ` and ${[...Array(alts)].map((_, i) => `Version ${letter(i + 1)}`).join(", ").replace(/, ([^,]*)$/, " and $1")}` : ""}.`
        + (cfg.shuffle && cfg.alternatives > lim.max ? ` (Limited to ${lim.max}: every version needs its own number for each question.)` : "")
        + (cfg.shuffle && sections.some((s, i) => lim.movable[i] >= 2 && lim.movable[i] < alts + 1)
          ? " A section with fewer questions than versions can't be different in every version." : "");
    }
    pdf.disabled = word.disabled = !ready;
    $("#alt-reshuffle").disabled = !ready;

    renderQuestions(sections);
    renderAI(kinds, alts);
    renderSwapReview(alts);
    if (!ready) { $("#alt-plan").innerHTML = `<p class="muted">Nothing to show yet.</p>`; return; }
    const plan = await buildPlan(sections, { ...cfg, alternatives: alts, variantFor: kinds.length && accepted ? makeVariantFor(alts) : null, swapFor: makeSwapFor() }, host.hookFor);
    if (mine !== token) return;                               // a newer change has replaced this one
    renderPlan(sections, plan);
  }

  // ---------------------------------------------------------------- stand-in method questions (everyone)
  async function loadSwaps(sections) {
    sw.rows = []; sw.cap = 0;
    const cache = (loadSwaps.cache = loadSwaps.cache || {});
    for (const s of sections) {
      if (s.kind === "mcq" || !s.questions.some(isMethod)) continue;
      if (!cache[s.bank]) cache[s.bank] = (host.bankQuestions ? await host.bankQuestions(s.bank).catch(() => []) : []) || [];
      const inTest = new Set(sections.filter((x) => x.bank === s.bank).flatMap((x) => x.questions.map((q) => q.id)));
      for (const q of s.questions) {
        if (!isMethod(q) || cfg.pinned.has(pinKey(s, q))) continue;
        const pool = methodPool(q, cache[s.bank], inTest, sw.no);
        if (pool.length) sw.rows.push({ key: pinKey(s, q), q, s, pool });
      }
    }
    sw.cap = Math.min(MAX_ALT, Math.max(0, ...sw.rows.map((r) => r.pool.length)));
    const row = $("#alt-methods-row");
    if (row) {
      row.hidden = !sw.rows.length;
      $("#alt-sameunit-row").hidden = !sw.rows.length || !cfg.methods;
      $("#alt-methods-n").textContent = sw.rows.length ? `(${plural(sw.rows.length, "question")} in this test)` : "";
    }
  }
  // (question, version, section) -> the stand-in question for that version, or null. The same seed always gives the same picks.
  const swapPicks = () => assignSwaps(sw.rows, window.PaperPDF.seededRng((cfg.seed ^ 0x9e3779b9) >>> 0), cfg.sameUnit, sw.prefer);
  function makeSwapFor() {
    if (!cfg.methods || !sw.rows.length) return null;
    const picks = swapPicks();
    return (q, v, s) => ((picks.get(pinKey(s, q)) || [])[v - 1]) || null;
  }

  // ---------------------------------------------------------------- AI variants (staff only)
  const acceptedFor = (r) => ai.listOf(r).filter((v) => ai.use.has(v.id)).slice(0, MAX_ALT);
  function makeVariantFor(alts) {
    const map = new Map();
    for (const r of ai.rows) {
      // a structured variant is drawn pages (pictures); a multiple-choice one is typeset by the browser from its text
      map.set(r.key, AltAI.assign(acceptedFor(r), alts + 1));
    }
    return (q, v, s) => (map.get(pinKey(s, q)) || {})[v] || null;
  }

  /* Marks, not just questions: a multiple-choice question is 1 mark; a structured question is worth its tagged marks (null when
     a question has none, so the figure is then shown as "at least"). */
  const marksOf = (q, kind) => (kind === "mcq" ? 1 : (q.tag && q.tag.marks) || null);
  function marksSummary(sections, rows) {
    const kindOf = (r) => (r.structured ? "structured" : "mcq");
    let total = 0, totalUnknown = 0, adapt = 0, adaptUnknown = 0;
    for (const s of sections) for (const q of s.questions) {
      const m = marksOf(q, s.kind);
      if (m === null) totalUnknown++; else total += m;
    }
    for (const r of rows) {
      const m = marksOf(r.q, kindOf(r));
      if (m === null) adaptUnknown++; else adapt += m;
    }
    return { total, totalUnknown, adapt, adaptUnknown };
  }
  // "23 of 61 marks", "at least 23 of 61 marks" when some questions have no mark tag
  function marksText(m) {
    if (!m) return "";
    const of = m.total ? ` of ${m.total}${m.totalUnknown ? "+" : ""}` : "";
    return `${m.adaptUnknown ? "at least " : ""}${m.adapt}${of} mark${m.adapt === 1 && !of ? "" : "s"}`;
  }

  /* Work out which questions can be rewritten and what the variant banks already hold. Multiple choice: a question with a checked
     text version (fingerprinted here). Structured: a question listed in the bank's public alt_index.json (ids and fingerprints). */
  async function loadAI(sections, kinds) {
    ai.kind = kinds[0] || "";
    const banks = host.aiBanks();
    if (!ai.kind || !banks.length || !host.staff()) { ai.rows = []; ai.est = null; ai.need = []; return; }
    for (const b of banks) {
      if (!ai.books[b]) ai.books[b] = (await AltAI.readBank(b).catch(() => null)) || { questions: {} };
      if (!ai.idx[b] && host.isStructured(b)) ai.idx[b] = (await host.altIndex(b).catch(() => null)) || {};
    }
    const rows = [];
    let n = 1;
    for (const s of sections) {
      for (const q of s.questions) {
        const num = n++;
        if (!banks.includes(s.bank) || cfg.pinned.has(pinKey(s, q))) continue;
        if (s.kind === "mcq") {
          if (!host.usable(q, s.bank)) continue;
          const rec = host.textRec(q, s);
          if (!rec) continue;
          const id = `${s.bank}:${q.id}:${rec.stem}`;
          if (!ai.bases.has(id)) ai.bases.set(id, await AltAI.fingerprint(rec.stem, rec.options, q.answer));
          rows.push({ id: q.id, key: pinKey(s, q), no: num, bank: s.bank, structured: false, rec, q, base: ai.bases.get(id) });
        } else {
          const base = ((ai.idx[s.bank] || {}).questions || {})[q.id];
          if (base) rows.push({ id: q.id, key: pinKey(s, q), no: num, bank: s.bank, structured: true, rec: null, q, base });
        }
      }
    }
    ai.rows = rows;
    ai.marks = marksSummary(sections, rows);
    const est = { have: 0, need: 0, usd: 0, questions: [] };
    for (const b of banks) {
      const mine = rows.filter((r) => r.bank === b);
      if (!mine.length) continue;
      const e = AltAI.estimate(ai.books[b], mine.map((r) => ({ id: r.id, base: r.base })), [ai.kind], curAlts, mine[0].structured);
      est.have += e.have; est.need += e.need; est.usd += e.usd;
      est.questions.push(...e.questions.map((id) => ({ bank: b, id })));
    }
    est.usd = Math.round(est.usd * 100) / 100;
    ai.est = est;
    ai.need = est.questions.slice(0, 60);
  }

  /* Ask the job for variants of [{bank, id}] (one job per paper type, one after the other). */
  async function generate(entries, regen) {
    if (ai.busy || !entries.length) return;
    ai.busy = true; ai.error = ""; ai.abort = new AbortController();
    renderAI(AltAI.kindsFor(cfg.numbers, cfg.context), curAlts);
    try {
      const byBank = {};
      for (const e of entries) (byBank[e.bank] = byBank[e.bank] || []).push(e.id);
      let calls = 0, usd = 0;
      // One job per bank, all started at once (the banks are separate files and the jobs save on top of each other safely),
      // so a mixed test takes as long as its slowest bank, not the banks added together.
      const states = {};
      const say = (bank, t) => {
        states[bank] = t;
        ai.status = Object.entries(states).map(([b, s]) => (Object.keys(byBank).length > 1 ? `${b}: ${s}` : s)).join("  |  ");
        const el = $("#alt-ai-status"); if (el) el.textContent = ai.status;
      };
      const outcomes = await AltAI.runBanks(byBank, { kind: ai.kind, want: curAlts, regen, onStatus: say, signal: ai.abort.signal });
      for (const o of outcomes) {
        if (o.error) ai.error = [ai.error, `${o.bank}: ${o.error}`].filter(Boolean).join(" ");
        else {
          if (o.res.error) ai.error = [ai.error, o.res.error].filter(Boolean).join(" ");
          calls += (o.res.usage || {}).calls || 0; usd += Number((o.res.usage || {}).usd || 0);
        }
        ai.books[o.bank] = (await AltAI.readBank(o.bank).catch(() => null)) || ai.books[o.bank];
      }
      ai.usage = { calls, usd };
    } catch (e) {
      ai.error = e.message;
    } finally {
      ai.busy = false; ai.abort = null; ai.status = "";
      if (!$("#alt").hidden) refresh();
    }
  }

  const imgs = (list, enc, cls = "alt-pic") => (list || []).map((p) =>
    `<img class="${cls}" alt="" ${enc ? `data-enc="${esc(p.image)}"` : `src="${esc(p.image)}"`} loading="lazy">`).join("");

  const SUP = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹", "-": "⁻" };
  const sup = (s) => String(s).replace(/\^\{?(-?\d+)\}?/g, (_, d) => [...d].map((c) => SUP[c]).join(""));

  function variantCard(v, r, readonly = false) {
    const verdict = AltAI.verdict(v);
    const on = ai.use.has(v.id), off = ai.no.has(v.id);
    const head = `<p class="muted small">${AltAI.isParametric(v) ? "<strong>Parametric template</strong>: new values chosen by code, every answer computed from formulas. " : ""}${v.setting ? `New setting: ${esc(v.setting)}. ` : ""}${v.structured && v.score ? `A blind solver scored ${v.score[0]} out of ${v.score[1]}. ` : ""}
        <span class="alt-verdict ${verdict.tone}">${esc(verdict.text)}</span>${v.older ? " (written by an older version of the prompt)" : ""}${(v.used || []).length ? ` Used in ${plural(v.used.length, "test")} before.` : ""}</p>`;
    const use = readonly ? "" : `<label class="check"><input type="checkbox" data-use="${esc(v.id)}" ${on ? "checked" : ""} aria-label="Use this wording for question ${r.no}"> <span>Use this wording</span></label>`;
    if (r.structured) {
      const changed = (v.changed || []).length ? `<p class="small">Changed: ${(v.changed || []).map((c) => esc(sup(c))).join("; ")}</p>` : "";
      const notes = (v.notes || []).length ? `<p class="small alt-notes">${(v.notes || []).map(esc).join("<br>")}</p>` : "";
      return `<div class="alt-variant${on ? " accepted" : ""}${off ? " rejected" : ""}">
        <div class="alt-pics">${imgs(v.pages, true)}</div>
        <div class="alt-ms"><p class="muted small">Mark scheme for this version</p><div class="alt-pics">${imgs(v.ms, true)}</div></div>
        ${changed}${notes}${head}${use}</div>`;
    }
    const q = (v.quantities || []).map((x) => `${esc(x.name)}: ${esc(x.old)} → ${esc(x.new)} ${esc(x.unit || "")}`).join("; ");
    return `<div class="alt-variant${on ? " accepted" : ""}${off ? " rejected" : ""}">
      <p class="alt-vstem">${hl(v.stem, r.rec.stem)}</p>
      <ol class="alt-vopts" type="A">${v.options.map((o, k) => `<li${"ABCD"[k] === v.answer ? ' class="right"' : ""}>${hl(o, r.rec.options.join(" "))}</li>`).join("")}</ol>
      <p class="muted small">${q ? `Values: ${q}. ` : ""}Answer ${esc(v.answer)}.</p>${head}${use}</div>`;
  }

  function originalCard(r) {
    if (r.structured) {
      return `<div class="alt-orig"><p class="muted small"><b>Original</b></p><div class="alt-pics">${imgs(r.q.pages, false)}</div>
        <div class="alt-ms"><p class="muted small">Original mark scheme</p><div class="alt-pics">${imgs(r.q.ms, false)}</div></div></div>`;
    }
    return `<div class="alt-orig"><p class="muted small"><b>Original</b></p><p class="alt-vstem">${markup(r.rec.stem)}</p>
      <ol class="alt-vopts" type="A">${r.rec.options.map((o, k) => `<li${"ABCD"[k] === r.q.answer ? ' class="right"' : ""}>${markup(o)}</li>`).join("")}</ol></div>`;
  }

  function renderAI(kinds, alts) {
    const card = $("#alt-ai-card"), box = $("#alt-ai");
    card.hidden = !kinds.length || !host.staff() || !host.aiBanks().length;
    if (card.hidden) return;
    const label = AltAI.KINDS[ai.kind] || "";
    const est = ai.est || { have: 0, need: 0, usd: 0, questions: [] };
    const withVariants = ai.rows.filter((r) => ai.listOf(r).length);
    const accepted = ai.rows.reduce((n, r) => n + acceptedFor(r).length, 0);
    const nS = ai.rows.filter((r) => r.structured).length;
    const parts = [];
    parts.push(`<p><b>${esc(label)}</b>: ${plural(ai.rows.length, "question")}${ai.rows.length ? ` (${esc(marksText(ai.marks))})` : ""} in this test can be rewritten${nS ? ` (${nS} structured)` : ""}: past-paper questions with a text version${nS ? " and, for structured questions, no figure, a graph, scale or circuit the code can redraw, or a picture that is kept as printed (when it shows no numbers) or described in words (when it does)" : ""}, not kept fixed.
      The bank already holds ${plural(est.have, "usable variant")} for them.</p>`);
    if (!ai.rows.length) parts.push(`<p class="muted">No question in this test qualifies.</p>`);
    else if (ai.busy) {
      parts.push(`<p role="status"><span id="alt-ai-status">${esc(ai.status || "Working…")}</span> <button type="button" class="ghost" id="alt-ai-stop">Stop waiting</button></p>`);
    } else if (est.need > 0) {
      parts.push(`<p>${plural(ai.need.length, "question")} still need${ai.need.length === 1 ? "s" : ""} new variants: the AI would write about ${est.need} (roughly <b>US$${est.usd.toFixed(2)}</b>). It takes a few minutes${nS ? " (longer for structured questions, which are also drawn)" : ""}, and what it writes is stored, so it is never paid for twice.
        <button type="button" class="primary" id="alt-ai-write">Write the missing variants</button></p>`);
    } else parts.push(`<p>Everything needed is already in the bank, so there is no AI cost.</p>`);
    if (ai.error) parts.push(`<p class="bad" role="alert">${esc(ai.error)}</p>`);
    if (ai.usage && ai.usage.calls) parts.push(`<p class="muted small">Last job: ${ai.usage.calls} AI calls, about US$${Number(ai.usage.usd || 0).toFixed(3)}.</p>`);
    if (withVariants.length) {
      parts.push(`<p><b>${accepted}</b> accepted. Only wording you accept is used; a question without one keeps its original wording (still shuffled if you ticked shuffle).
        Each alternative uses a different variant of the same question, in order (Version B the first accepted, Version C the second). A rewritten structured question comes with its own mark scheme, printed with that version.
        <button type="button" id="alt-ai-accept">Accept all that the second AI confirmed</button></p>`);
      parts.push(reviewList(withVariants, true));
    }
    const nothing = ai.rows.filter((r) => !ai.listOf(r).length && AltAI.notApplicable(ai.books[r.bank], r.id, r.base, ai.kind));
    if (nothing.length) parts.push(`<p class="muted small">Not suitable for ${esc(label.toLowerCase())} (the AI said so, and it is remembered): questions ${nothing.map((r) => r.no).join(", ")}.</p>`);
    const open = new Set([...box.querySelectorAll("details[data-q][open]")].map((d) => d.dataset.q));
    box.innerHTML = parts.join("");
    box.querySelectorAll("details[data-q]").forEach((d) => { d.open = open.size ? open.has(d.dataset.q) || d.open : d.open; });
    // Drawn pages are encrypted files: the staff key opens them into blob: addresses.
    openImages(box);
  }
  function openImages(box) {
    box.querySelectorAll("img[data-enc]").forEach((img) => {
      Vault.imageURL(img.dataset.enc).then((u) => { img.src = u; }).catch(() => { img.alt = "Image could not be opened"; });
    });
  }
  /* The side-by-side review: one fold-out per question, the original on the left and every stored rewrite on the right (with
     "Use this wording" boxes). Shared by the Make alternatives view and the Build a test wizard (regen: the "write new variants"
     button, which only the view has). */
  function reviewList(rows, regen) {
    return rows.map((r) => `<details class="alt-aiq" data-q="${esc(r.key)}" ${acceptedFor(r).length ? "" : "open"}>
        <summary>Question ${r.no} (${esc(window.PaperPDF.refOf(r.q))}): ${plural(ai.listOf(r).length, "variant")}, ${acceptedFor(r).length} accepted</summary>
        ${r.structured ? `<label class="check alt-mstoggle"><input type="checkbox" data-ms="${esc(r.key)}" ${ai.ms.has(r.key) ? "checked" : ""}> <span>Show mark schemes</span></label>` : ""}
        <div class="alt-side${ai.ms.has(r.key) ? " show-ms" : ""}">
          <div class="alt-left">${originalCard(r)}</div>
          <div class="alt-right"><p class="muted small"><b>Rewritten</b>${r.structured ? "" : " (new words are highlighted)"}</p>${ai.listOf(r).map((v) => variantCard(v, r)).join("")}</div>
        </div>
        ${regen ? `<button type="button" class="ghost" data-regen="${esc(r.bank)}/${esc(r.id)}" ${ai.busy ? "disabled" : ""}>Write new variants for this question</button>` : ""}</details>`).join("");
  }

  /* The side-by-side review of the swapped-in method questions (for everyone, no AI): the original on the left, what each version
     gets on the right, with its mark scheme on request. "Use a different one" sends a stand-in back and the next candidate replaces it. */
  function renderSwapReview(alts) {
    const card = $("#alt-swap-card"), box = $("#alt-swap");
    card.hidden = !cfg.methods || !sw.rows.length;
    if (card.hidden) return;
    const picks = swapPicks(), ref = window.PaperPDF.refOf;
    const where = (q) => `${ref(q)}, ${q.tag.marks} marks, unit ${esc(unitOf(q) || "?")}`;
    const open = new Set([...box.querySelectorAll("details[data-q][open]")].map((d) => d.dataset.q));
    const first = !box.querySelector("details");
    const no = (r) => { let n = 0; for (const s of host.sections()) { for (const q of s.questions) { n++; if (pinKey(s, q) === r.key) return n; } } return n; };
    box.innerHTML = `<p class="muted small">Another past-paper question of the same kind replaces this one in each alternative, so students are asked to write a method for a different practical.
      ${cfg.sameUnit ? "Questions from the same unit are picked first." : ""} Each version prints the new question's own mark scheme.
      ${sw.no.size ? `<button type="button" class="ghost" id="alt-swap-reset">Forget the ones I sent back</button>` : ""}</p>` +
      sw.rows.map((r) => {
        const list = (picks.get(r.key) || []).slice(0, alts);
        return `<details class="alt-aiq" data-q="${esc(r.key)}" ${first || open.has(r.key) ? "open" : ""}>
          <summary>Question ${no(r)} (${esc(ref(r.q))}): ${plural(list.length, "stand-in")} for ${plural(alts, "alternative")}</summary>
          <label class="check alt-mstoggle"><input type="checkbox" data-ms="${esc(r.key)}" ${ai.ms.has(r.key) ? "checked" : ""}> <span>Show mark schemes</span></label>
          <div class="alt-side${ai.ms.has(r.key) ? " show-ms" : ""}">
            <div class="alt-left"><div class="alt-orig"><p class="muted small"><b>Original</b> (Version A): ${where(r.q)}</p><div class="alt-pics">${imgs(r.q.pages, false)}</div>
              <div class="alt-ms"><p class="muted small">Original mark scheme</p><div class="alt-pics">${imgs(r.q.ms, false)}</div></div></div></div>
            <div class="alt-right">${list.length ? list.map((c, i) => `<div class="alt-variant accepted"><p class="muted small"><b>Version ${letter(i + 1)}</b>: ${where(c)}</p>
                <div class="alt-pics">${imgs(c.pages, false)}</div>
                <div class="alt-ms"><p class="muted small">Mark scheme for this version</p><div class="alt-pics">${imgs(c.ms, false)}</div></div>
                <button type="button" class="ghost" data-swapno="${esc(c.id)}">Use a different one</button></div>`).join("")
              : `<p class="muted">No other suitable question, so the original is used in every version.</p>`}</div>
          </div></details>`;
      }).join("");
  }

  // Which question number each section starts at (numbering runs straight through the sections).
  const starts = (sections) => { let n = 1; return sections.map((s) => { const at = n; n += s.questions.length; return at; }); };

  function renderPlan(sections, plan) { $("#alt-plan").innerHTML = planHTML(sections, plan); }
  function planHTML(sections, plan) {
    const start = starts(sections);
    return `
      <p class="muted small">Each row is a version. The number in each box is that question's number in Version A (your test as it is now).
      Every column has a different number in every row${sections.some((s) => s.questions.length === 1) ? " (except a section with only one question, which cannot move)" : ""}. ✎ marks a question whose wording was rewritten by the AI.</p>
      ${sections.map((s, si) => {
        const head = sections.length > 1 ? `<h4>${esc(s.name)}</h4>` : "";
        const cols = s.questions.map((_, i) => `<th scope="col">${start[si] + i}</th>`).join("");
        const rows = plan.versions.map((secs, vi) => {
          const cells = plan.moves[vi][si].map((from, i) => {
            const q = secs[si].questions[i];
            const fixed = cfg.pinned.has(pinKey(s, q));
            const unchanged = vi && !fixed && from === i + 1 && !q.variant && !q.swap;
            return `<td class="${unchanged ? (s.questions.length < 2 ? "single" : "same") : ""}${fixed ? " fixed" : ""}${q.variant ? " ai" : ""}${q.swap ? " swap" : ""}"${q.swap ? ` title="A different method question: ${esc(window.PaperPDF.refOf(q))}"` : ""}${q.variant ? ` title="AI-rewritten wording (${esc(AltAI.KINDS[q.variant.kind] || "")})"` : ""}>${start[si] + from - 1}${q.variant ? " ✎" : ""}${q.swap ? " ⇄" : ""}</td>`;
          }).join("");
          const ans = s.kind === "mcq"
            ? `<tr class="alt-ans"><th scope="row">${letter(vi)} answers</th>${secs[si].questions.map((q) => `<td>${esc(q.answer || "?")}</td>`).join("")}</tr>` : "";
          return `<tr><th scope="row">${vi ? `Version ${letter(vi)}` : "Version A"}</th>${cells}</tr>${ans}`;
        }).join("");
        // one question can't be moved, so a grey outline (not a red warning) and a note on what would help
        const alone = s.questions.length === 1 && !cfg.pinned.has(pinKey(s, s.questions[0])) && plan.versions.length > 1
          && plan.versions.slice(1).some((secs) => !secs[si].questions[0].variant)
          ? `<p class="muted small">Only one question in this section, so it can't move and keeps its number in every version. If classes could share it, rewrite it with the AI options above so each version has different numbers or wording.</p>` : "";
        const swaps = plan.versions.slice(1).some((secs) => secs[si].questions.some((q) => q.swap))
          ? `<p class="muted small">⇄ a different method-writing question is swapped in: ${plan.versions.slice(1).map((secs, vi) => {
              const l = secs[si].questions.filter((q) => q.swap).map((q) => `${esc(window.PaperPDF.refOf(q))} replaces question ${start[si] + plan.moves[vi + 1][si][secs[si].questions.indexOf(q)] - 1}`);
              return l.length ? `Version ${letter(vi + 1)}: ${l.join(", ")}` : "";
            }).filter(Boolean).join("; ")}.</p>` : "";
        return `${head}<div class="alt-scroll"><table class="alt-table"><thead><tr><th scope="col">Number</th>${cols}</tr></thead><tbody>${rows}</tbody></table></div>${swaps}${alone}`;
      }).join("")}`;
  }

  function renderQuestions(sections) {
    const start = starts(sections);
    const out = sections.map((s, si) => {
      const rows = s.questions.map((q, i) => {
        const key = pinKey(s, q);
        const fixed = cfg.pinned.has(key);
        const swappable = !fixed && cfg.methods && sw.rows.some((r) => r.key === key);
        const what = fixed ? "Stays where it is, unchanged"
          : swappable ? `Moves; a different method-writing question is swapped in for each alternative (${sw.rows.find((r) => r.key === key).pool.length} to choose from)`
          : s.kind === "mcq"
            ? (host.usable(q, s.bank) ? "Moves; its A–D options are shuffled too" : "Moves; its options stay as printed (a picture)")
            : "Moves to a new number";
        return `<tr><th scope="row">${start[si] + i}</th><td>${esc(window.PaperPDF.refOf(q))}</td><td>${esc(what)}</td>
          <td><label class="check"><input type="checkbox" data-pin="${esc(key)}" ${fixed ? "checked" : ""} aria-label="Keep question ${start[si] + i} fixed"> <span>Keep fixed</span></label></td></tr>`;
      }).join("");
      return `${sections.length > 1 ? `<h4>${esc(s.name)}</h4>` : ""}<div class="alt-scroll"><table class="alt-table alt-qtable">
        <thead><tr><th scope="col">No.</th><th scope="col">Source</th><th scope="col">What happens</th><th scope="col"></th></tr></thead><tbody>${rows}</tbody></table></div>`;
    }).join("");
    // Keep the scroll position and focus when a box is ticked.
    const box = $("#alt-questions"), focus = document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.pin : null;
    const top = $("#alt-body").scrollTop;
    box.innerHTML = out;
    $("#alt-body").scrollTop = top;
    if (focus !== null && focus !== undefined) {
      const again = [...box.querySelectorAll("[data-pin]")].find((el) => el.dataset.pin === focus);
      if (again) again.focus();
    }
  }

  /* After a download: tell the variant bank which variants were used (so later tests prefer fresh ones), accepted or rejected. */
  async function recordDecisions(alts) {
    const test = host.title(), date = new Date().toISOString().slice(0, 10), byBank = {};
    for (const r of ai.rows) {
      const out = (byBank[r.bank] = byBank[r.bank] || []);
      acceptedFor(r).slice(0, alts).forEach((v) => { out.push({ qid: r.id, id: v.id, action: "approve" }, { qid: r.id, id: v.id, action: "used", test, date }); });
      for (const v of ai.listOf(r)) if (ai.no.has(v.id)) out.push({ qid: r.id, id: v.id, action: "retire" });
    }
    for (const [bank, list] of Object.entries(byBank)) {
      try { await AltAI.sendDecisions(bank, list); } catch { /* the PDF is made; the bank just doesn't learn from this test */ }
    }
  }

  async function download(btn, format) {
    const lim = limits(host.sections(), cfg.pinned);
    const swapCap = cfg.methods ? sw.cap : 0;
    const alternatives = Math.min(cfg.alternatives, Math.max(cfg.shuffle ? lim.max : (swapCap ? swapCap : MAX_ALT), swapCap));
    $("#alt-message").textContent = "";
    const kinds = AltAI.kindsFor(cfg.numbers, cfg.context);
    const useAI = kinds.length && host.staff() && ai.rows.some((r) => acceptedFor(r).length);
    const aiAlts = useAI && !cfg.shuffle ? Math.min(cfg.alternatives, MAX_ALT) : alternatives;
    const stats = await host.download(btn, format, { versions: aiAlts + 1, seed: cfg.seed, pinned: cfg.pinned, keepOrder: !cfg.shuffle,
      variantFor: useAI ? makeVariantFor(aiAlts) : null, swapFor: makeSwapFor() });
    if (stats === false) return;
    if (useAI) await recordDecisions(aiAlts);                              // cancelled or failed (the page has already said so)
    // The statistics add up over all the alternatives, so divide to say what happened in each.
    const each = (n) => Math.round(n / Math.max(1, alternatives));
    $("#alt-message").textContent = stats && stats.shuffled
      ? `In each alternative the A–D options were shuffled in ${each(stats.shuffled)} of ${each(stats.total)} multiple-choice question${each(stats.total) === 1 ? "" : "s"}. Those were re-typeset from checked text, so skim them before printing. Each version has its own answer key${host.hasStructured() ? " and mark schemes" : ""}.`
      : `Downloaded ${plural(alternatives + 1, "version")}. Each version has its own answer key${host.hasStructured() ? " and mark schemes" : ""}.`;
  }

  // ---------------------------------------------------------------- for the Build a test wizard
  /* The wizard keeps the teacher busy with the same views while its AI jobs run: the side-by-side review of the rewrites the bank
     already holds, and the plan of the versions. What is accepted is kept in `ai` (the same sets the view uses), so choosing
     in the wizard means the view opens with those choices made. */
  const clampAlts = (n) => Math.max(1, Math.min(MAX_ALT, Math.floor(+n) || 1));
  function saveSeed(seed) {                               // only the seed: the other choices are the view's until the wizard finishes
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY)) || {}; } catch { saved = {}; }
    try { localStorage.setItem(KEY, JSON.stringify({ ...saved, seed })); } catch { /* not saved */ }
  }
  function prefer(list) { sw.prefer = (list || []).map(String); }      // "bank:id" of method questions to use first as stand-ins
  function forgetBooks() { ai.books = {}; }                             // so the view reads rewrites written since
  /* opts: {numbers, context, alts}. Draws into el; returns {count(), destroy()} once the bank has been read. */
  async function reviewMount(el, opts) {
    cfg = load();
    cfg.numbers = !!opts.numbers; cfg.context = !!opts.context;
    curAlts = clampAlts(opts.alts);
    forgetBooks();
    await host.prepare();
    await loadAI(host.sections(), AltAI.kindsFor(cfg.numbers, cfg.context));
    const withVariants = () => ai.rows.filter((r) => ai.listOf(r).length);
    function draw() {
      const open = new Set([...el.querySelectorAll("details[data-q][open]")].map((d) => d.dataset.q));
      const list = withVariants(), accepted = ai.rows.reduce((n, r) => n + acceptedFor(r).length, 0);
      el.innerHTML = list.length
        ? `<p><b>${plural(list.length, "question")}</b> in your quick draft already ${list.length === 1 ? "has" : "have"} rewrites on file${ai.rows.length > list.length ? ` (${plural(ai.rows.length - list.length, "other question")} will get new ones from the AI)` : ""}. Tick <b>Use this wording</b> for the ones you like; ${accepted} accepted so far. You can change your mind in the final review.
            <button type="button" data-wacc>Accept all that the second AI confirmed</button></p>${reviewList(list, false)}`
        : `<p class="muted">The variant bank holds no rewrites for these questions yet, so the AI is writing them for you now.</p>`;
      el.querySelectorAll("details[data-q]").forEach((d) => { d.open = open.size ? open.has(d.dataset.q) : d.open; });
      openImages(el);
    }
    const onInput = (e) => {
      const d = e.target.dataset || {};
      if (d.ms !== undefined) { if (e.target.checked) ai.ms.add(d.ms); else ai.ms.delete(d.ms); e.target.closest(".alt-aiq").querySelector(".alt-side").classList.toggle("show-ms", e.target.checked); return; }
      if (d.use === undefined) return;
      if (e.target.checked) { ai.use.add(d.use); ai.no.delete(d.use); } else { ai.use.delete(d.use); ai.no.add(d.use); }
      draw();
    };
    const onClick = (e) => {
      if (!e.target.closest || !e.target.closest("[data-wacc]")) return;
      for (const r of ai.rows) for (const v of ai.listOf(r)) if (v.solve === "agree" && !ai.no.has(v.id)) ai.use.add(v.id);
      draw();
    };
    el.addEventListener("input", onInput); el.addEventListener("click", onClick);
    draw();
    return { count: () => withVariants().length, destroy() { el.removeEventListener("input", onInput); el.removeEventListener("click", onClick); } };
  }
  /* The plan of the versions for the paper as it is now. opts: {alts, shuffle, numbers, context, prefer}. "Reshuffle" picks a new
     seed and keeps it, so the view shows the same versions when it opens. */
  async function planMount(el, opts) {
    cfg = load();
    cfg.shuffle = opts.shuffle !== false; cfg.alternatives = clampAlts(opts.alts);
    cfg.numbers = !!opts.numbers; cfg.context = !!opts.context;
    if (opts.prefer) prefer(opts.prefer);
    let gone = false, mine = 0;
    async function draw() {
      const now = ++mine;
      await host.prepare();
      const sections = host.sections(), kinds = AltAI.kindsFor(cfg.numbers, cfg.context);
      curAlts = cfg.alternatives;
      await loadAI(sections, kinds);
      await loadSwaps(sections);
      const lim = limits(sections, cfg.pinned), accepted = ai.rows.reduce((n, r) => n + acceptedFor(r).length, 0);
      const cap = Math.max(cfg.shuffle ? lim.max : (kinds.length && accepted ? MAX_ALT : 0), cfg.methods ? sw.cap : 0);
      const alts = Math.min(cfg.alternatives, cap);
      if (gone || now !== mine) return;
      if (alts < 1) { el.innerHTML = `<p class="muted">A test needs at least two questions that can move to make a shuffled version, so there is nothing to approve here.</p>`; return; }
      const plan = await buildPlan(sections, { ...cfg, alternatives: alts, variantFor: kinds.length && accepted ? makeVariantFor(alts) : null, swapFor: makeSwapFor() }, host.hookFor);
      if (gone || now !== mine) return;
      el.innerHTML = `<p class="muted small">This is worked out from your quick draft. If the AI swaps some questions the order is shuffled the same way, so the numbers can move a little.
          <button type="button" class="ghost" data-wreshuffle>Reshuffle</button></p>${planHTML(sections, plan)}`;
    }
    const onClick = (e) => { if (e.target.closest && e.target.closest("[data-wreshuffle]")) { cfg.seed = newSeed(); saveSeed(cfg.seed); draw(); } };
    el.addEventListener("click", onClick);
    await draw();
    return { destroy() { gone = true; el.removeEventListener("click", onClick); } };
  }

  /* The whole final test as one long page, for the Build a test wizard's last check. Like Preview paper, but every question is laid out
     side by side as in the review above: the question on the left and, on the right, its mark scheme (the answer, for multiple
     choice) followed by the rewritten wording accepted for each extra version.
     Each question also has Accept / Change. Change opens a picker of other questions that could take its place (opts.replace
     gives the host's candidates(bank, id) and apply(bank, from, to)); a replaced question keeps the original wording in any extra
     version, because no rewrite is accepted for it. opts: {alts, numbers, context, replace}. */
  const picsOf = (list) => `<div class="alt-pics">${(list || []).map((p) =>
    `<img class="alt-pic" alt="" ${/\.enc$/.test(p.image) ? `data-enc="${esc(p.image)}"` : `src="${esc(p.image)}"`} loading="lazy">`).join("")}</div>`;
  const replaced = new Map();                             // "bank:newId" -> {from: id the teacher replaced, ref}: kept so Undo can put it back
  function candidateHTML(c) {
    const marks = c.marks ? `${c.marks} mark${c.marks === 1 ? "" : "s"}` : "";
    return `<div class="wiz-cand"><p class="muted small"><b>${esc(c.ref)}</b>${marks ? ` · ${esc(marks)}` : ""}${c.section ? ` · section ${esc(c.section)}` : ""}</p>
      <div class="alt-side show-ms">
        <div class="alt-left">${picsOf(c.pages)}</div>
        <div class="alt-right">${c.ms && c.ms.length ? `<div class="alt-ms"><p class="muted small">Mark scheme</p>${picsOf(c.ms)}</div>` : `<p><b>Answer ${esc(c.answer || "?")}</b></p>`}</div>
      </div><button type="button" class="primary" data-use-cand="${esc(c.id)}">Use this one</button></div>`;
  }
  async function finalPreviewMount(el, opts) {
    cfg = load();
    cfg.numbers = !!opts.numbers; cfg.context = !!opts.context;
    const alts = clampAlts(opts.alts), rep = opts.replace || null;
    curAlts = alts;
    forgetBooks();
    const cands = new Map(), shown = new Map();           // question key -> its candidates, and how many are showing
    let busy = false, gone = false;

    async function draw() {
      await host.prepare();
      const sections = host.sections(), kinds = AltAI.kindsFor(cfg.numbers, cfg.context);
      await loadAI(sections, kinds);
      if (gone) return;
      const scroller = el.closest(".wiz-body"), top = scroller ? scroller.scrollTop : 0;
      const ref = window.PaperPDF.refOf, present = new Set(sections.flatMap((s) => s.questions.map((q) => `${s.bank}:${q.id}`)));
      for (const k of [...replaced.keys()]) if (!present.has(k)) replaced.delete(k);        // the paper was rebuilt: forget old swaps
      let n = 0, marks = 0, changed = 0;
      const body = sections.map((s) => {
        const head = sections.length > 1 ? `<h3 class="preview-sec">${esc(s.name)}</h3>` : "";
        return head + s.questions.map((q) => {
          const no = ++n, key = pinKey(s, q), row = ai.rows.find((r) => r.key === key), swap = replaced.get(`${s.bank}:${q.id}`);
          if (swap) changed++;
          const mark = s.kind === "mcq" ? 1 : (q.tag && q.tag.marks) || 0;
          marks += mark;
          const rewrites = row && kinds.length && !swap ? acceptedFor(row).slice(0, alts) : [];
          const meta = [ref(q), ...(mark ? [`${mark} mark${mark === 1 ? "" : "s"}`] : []), ...(s.kind === "mcq" ? [`Answer ${q.answer || "?"}`] : [])];
          const scheme = s.kind === "mcq"
            ? `<p><b>Answer ${esc(q.answer || "?")}</b></p>`
            : `<div class="alt-ms"><p class="muted small">Mark scheme</p>${picsOf(q.ms)}</div>`;
          const choose = rep ? `<div class="wiz-choose" role="radiogroup" aria-label="Question ${no}">
              <label class="check"><input type="radio" name="wiz-chg-${no}" value="accept" checked> <span>Accept</span></label>
              <label class="check"><input type="radio" name="wiz-chg-${no}" value="change"> <span>Change</span></label>
              ${swap ? `<span class="wiz-replaced">Replaced (was ${esc(swap.ref)})</span> <button type="button" class="ghost" data-undo="${esc(s.bank)}:${esc(q.id)}">Undo</button>` : ""}
            </div><div class="wiz-picker" hidden></div>` : "";
          const keep = swap && kinds.length && alts ? `<p class="muted small">The extra versions use this question's original wording (no rewrite is accepted for it).</p>` : "";
          return `<section class="preview-q wiz-final-q${swap ? " is-replaced" : ""}" data-q="${esc(key)}" data-bank="${esc(s.bank)}" data-id="${esc(q.id)}">
            <div class="preview-q-head"><span class="preview-num">${no}</span><span class="preview-meta">${meta.map((m) => `<span>${esc(m)}</span>`).join("")}</span></div>
            ${choose}
            <div class="alt-side show-ms">
              <div class="alt-left"><div class="alt-orig"><p class="muted small"><b>Question</b></p>${picsOf(q.pages)}</div></div>
              <div class="alt-right">${scheme}${keep}${rewrites.map((v, i) => `<p class="muted small"><b>Version ${letter(i + 1)}</b> uses this wording:</p>${variantCard(v, row, true)}`).join("")}</div>
            </div></section>`;
        }).join("");
      }).join("");
      el.innerHTML = n
        ? `<p class="muted small">${plural(n, "question")}${marks ? `, ${plural(marks, "mark")}` : ""}${changed ? `, ${changed} replaced` : ""}. Scroll down to see them all, as they will be printed.${rep ? " Choose Change under a question to pick another one." : ""}</p><div class="wiz-final">${body}</div>`
        : `<p class="muted">The paper is empty.</p>`;
      openImages(el);
      if (scroller) scroller.scrollTop = top;
    }

    function fillPicker(card) {
      const box = card.querySelector(".wiz-picker"), key = card.dataset.q, list = cands.get(key) || [], k = shown.get(key) || 3;
      let last = "";
      box.innerHTML = list.length
        ? list.slice(0, k).map((c) => { const h = c.group && c.group !== last ? `<h4>${esc(c.group)}</h4>` : ""; last = c.group || last; return h + candidateHTML(c); }).join("")
          + (list.length > k ? `<button type="button" class="ghost" data-more>Show ${Math.min(5, list.length - k)} more</button>` : "")
        : `<p class="muted">No other question in the bank fits this one (same section, similar marks).</p>`;
      openImages(box);
    }
    async function openPicker(card) {
      const box = card.querySelector(".wiz-picker"), key = card.dataset.q;
      box.hidden = false;
      if (!cands.has(key)) {
        box.textContent = "Looking for other questions…";
        try { cands.set(key, (await rep.candidates(card.dataset.bank, card.dataset.id)) || []); } catch (e) { box.textContent = `Could not list questions (${e.message}).`; return; }
      }
      fillPicker(card);
    }
    async function apply(bank, from, to, undoTo) {
      if (busy) return;
      busy = true;
      try {
        const old = host.sections().flatMap((s) => (s.bank === bank ? s.questions : [])).find((x) => x.id === from);
        const oldRef = old ? window.PaperPDF.refOf(old) : from;
        await rep.apply(bank, from, to);
        const before = replaced.get(`${bank}:${from}`);      // a swap of a swap still remembers the first question
        replaced.delete(`${bank}:${from}`);
        if (!undoTo) replaced.set(`${bank}:${to}`, before || { from, ref: oldRef });     // Undo: the original is back, nothing to remember
        cands.clear(); shown.clear();
        await draw();
      } catch (e) {
        el.insertAdjacentHTML("afterbegin", `<p class="bad" role="alert">The question could not be replaced (${esc(e.message)}).</p>`);
      } finally { busy = false; }
    }
    const onChange = (e) => {
      if (!e.target.matches || !e.target.matches('input[type="radio"][name^="wiz-chg-"]')) return;
      const card = e.target.closest(".wiz-final-q");
      if (e.target.value === "change") openPicker(card); else card.querySelector(".wiz-picker").hidden = true;
    };
    const onClick = (e) => {
      const b = e.target.closest ? e.target.closest("button") : null;
      if (!b) return;
      const card = b.closest(".wiz-final-q");
      if (b.dataset.useCand !== undefined) apply(card.dataset.bank, card.dataset.id, b.dataset.useCand, false);
      else if (b.dataset.more !== undefined) { shown.set(card.dataset.q, (shown.get(card.dataset.q) || 3) + 5); fillPicker(card); }
      else if (b.dataset.undo !== undefined) {
        const [bank, ...id] = b.dataset.undo.split(":"), now = id.join(":"), was = replaced.get(`${bank}:${now}`);
        if (was) apply(bank, now, was.from, true);
      }
    };
    el.addEventListener("change", onChange); el.addEventListener("click", onClick);
    await draw();
    return { destroy() { gone = true; el.removeEventListener("change", onChange); el.removeEventListener("click", onClick); el.textContent = ""; } };
  }

  function init(h) {
    host = h;
    $("#make-alternatives").addEventListener("click", () => { host.beforeOpen(); open(); });
    $("#alt-close").addEventListener("click", close);
    $("#alt-download").addEventListener("click", (e) => download(e.currentTarget, "pdf"));
    $("#alt-download-word").addEventListener("click", (e) => download(e.currentTarget, "word"));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !$("#alt").hidden) close(); });
  }

  return { init, limits, buildPlan, pinKey, MAX_ALT, renderPlan, isMethod, methodPool, assignSwaps, reviewMount, planMount, finalPreviewMount, prefer, forgetBooks };
})();
