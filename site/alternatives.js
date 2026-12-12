/* "Make alternatives": the view that turns one test into up to three alternative versions (B, C, D), so classes who
   sit the test on different days cannot pass answers on to each other.

   Phase 1 (this file): shuffling only. The AI options (numbers, context, data) are shown but switched off until they
   are built; see PLAN-alternative-tests.md. Everything here is plain browser code, and the planning part (buildPlan,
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
    const movable = sections.map((s) => s.questions.filter((q) => !pinned.has(pinKey(s, q))).length);
    const biggest = Math.max(0, ...movable);
    return { max: biggest < 2 ? 0 : Math.min(MAX_ALT, biggest - 1), movable };
  }

  /* The versions for a seed. cfg: {alternatives, seed, pinned (Set of "bank:id")}. makeHook(rng): the A-D option
     shuffler from mcqtext.js (drawing nothing, for the on-screen plan) or null. Returns the sections of each version
     (index 0 is the test as built) and, for each section, where each question went. */
  async function buildPlan(sections, cfg, makeHook) {
    const P = window.PaperPDF;
    const count = cfg.alternatives + 1;
    const rng = P.seededRng(cfg.seed);
    const hasMCQ = sections.some((s) => s.kind === "mcq");
    const retypeset = hasMCQ && makeHook ? await makeHook(rng) : null;
    const versions = await P.makeVersions(sections, count, {
      random: rng, retypeset, shuffleStructured: true, pinned: cfg.pinned,
    });
    // moves[version][section] = for each number in that section, the number (within the section) it had in Version A
    const moves = versions.map((secs) => secs.map((s, si) => {
      const where = new Map(sections[si].questions.map((q, i) => [q.id, i + 1]));
      return s.questions.map((q) => where.get(q.id));
    }));
    return { versions, moves, count };
  }

  // ---------------------------------------------------------------- the view
  let host = null, cfg = null, token = 0;
  const $ = (sel) => document.querySelector(sel);

  function load() {
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY)) || {}; } catch { /* none saved */ }
    return { shuffle: saved.shuffle !== false, alternatives: saved.alternatives || 1, seed: saved.seed || newSeed(),
             pinned: new Set(saved.pinned || []) };
  }
  function save() {
    try {
      localStorage.setItem(KEY, JSON.stringify({ shuffle: cfg.shuffle, alternatives: cfg.alternatives, seed: cfg.seed, pinned: [...cfg.pinned] }));
    } catch { /* storage unavailable: the choices just won't persist */ }
  }

  const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
  const letter = (i) => String.fromCharCode(65 + i);

  // The AI options. They are listed so teachers can see what is coming, but cannot be ticked yet.
  const AI_OPTIONS = [
    ["AI numerical rewriting", "Questions with calculations are given a new, valid set of values, and the answer and mark scheme are worked out again."],
    ["AI context shifting", "The scenario of a question is rewritten (snooker balls on a table become steel balls on ice) while the physics stays the same."],
    ["AI data regeneration", "Questions built on a table or graph get a new, similar set of data, with the answer worked out from it."],
  ];

  function shell() {
    const help = (t, topic) => `<span class="help" data-help="${esc(t)}">${esc(topic)}</span>`;
    return `
    <section class="alt-card" aria-labelledby="alt-h-options">
      <h3 id="alt-h-options"><span class="step-n">1</span> How should the alternatives differ?</h3>
      <fieldset class="options alt-options">
        <label class="check"><input type="checkbox" id="alt-shuffle"> <span>Shuffle question order ${help("Every alternative puts the questions in a different order, and no two versions have the same question at the same number. In multiple-choice sections the A, B, C and D options are also shuffled for questions that have a checked text version, so the answer letters differ too. Other questions keep their picture and option order.\n\nStructured questions are shuffled as well; their mark schemes are then printed once for each version, because the question numbers differ.", "Shuffle question order")}</span></label>
        ${AI_OPTIONS.map(([name, text], i) => `<label class="check alt-off"><input type="checkbox" disabled aria-describedby="alt-soon-${i}">
          <span>${esc(name)} <span class="alt-soon" id="alt-soon-${i}">Not built yet</span> ${help(text + "\n\nThis will use AI, so it will be staff only and will show a cost estimate first.", name)}</span></label>`).join("")}
      </fieldset>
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
    if (e.target.id === "alt-shuffle") cfg.shuffle = e.target.checked;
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
    if (e.target.id === "alt-reshuffle") { cfg.seed = newSeed(); save(); refresh(); }
  }

  async function refresh() {
    const mine = ++token;
    await host.prepare();
    if (mine !== token) return;
    const sections = host.sections();
    const lim = limits(sections, cfg.pinned);
    const alts = Math.min(cfg.alternatives, lim.max);
    const total = sections.reduce((a, s) => a + s.questions.length, 0);
    const word = $("#alt-download-word"), pdf = $("#alt-download");
    $("#alt-summary").textContent = `${plural(total, "question")}${sections.length > 1 ? ` in ${plural(sections.length, "section")}` : ""}`;

    const note = $("#alt-count-note");
    const ready = cfg.shuffle && lim.max >= 1;
    $("#alt-count").max = Math.max(1, lim.max);
    $("#alt-count").disabled = !ready;
    if (!cfg.shuffle) note.textContent = "Tick at least one option above.";
    else if (lim.max < 1) note.textContent = "A test needs at least two questions that can move (not fixed) to make an alternative.";
    else {
      note.textContent = `This makes ${plural(alts + 1, "version")}: Version A (your test as it is now)${alts ? ` and ${[...Array(alts)].map((_, i) => `Version ${letter(i + 1)}`).join(", ").replace(/, ([^,]*)$/, " and $1")}` : ""}.`
        + (cfg.alternatives > lim.max ? ` (Limited to ${lim.max}: every version needs its own number for each question.)` : "")
        + (sections.some((s, i) => lim.movable[i] >= 2 && lim.movable[i] < alts + 1)
          ? " A section with fewer questions than versions can't be different in every version." : "");
    }
    pdf.disabled = word.disabled = !ready;
    $("#alt-reshuffle").disabled = !ready;

    renderQuestions(sections);
    if (!ready) { $("#alt-plan").innerHTML = `<p class="muted">Nothing to show yet.</p>`; return; }
    const plan = await buildPlan(sections, { ...cfg, alternatives: alts }, host.hookFor);
    if (mine !== token) return;                               // a newer change has replaced this one
    renderPlan(sections, plan);
  }

  // Which question number each section starts at (numbering runs straight through the sections).
  const starts = (sections) => { let n = 1; return sections.map((s) => { const at = n; n += s.questions.length; return at; }); };

  function renderPlan(sections, plan) {
    const start = starts(sections);
    $("#alt-plan").innerHTML = `
      <p class="muted small">Each row is a version. The number in each box is that question's number in Version A (your test as it is now).
      Every column has a different number in every row.</p>
      ${sections.map((s, si) => {
        const head = sections.length > 1 ? `<h4>${esc(s.name)}</h4>` : "";
        const cols = s.questions.map((_, i) => `<th scope="col">${start[si] + i}</th>`).join("");
        const rows = plan.versions.map((secs, vi) => {
          const cells = plan.moves[vi][si].map((from, i) => {
            const q = secs[si].questions[i];
            const fixed = cfg.pinned.has(pinKey(s, q));
            return `<td class="${vi && !fixed && from === i + 1 ? "same" : ""}${fixed ? " fixed" : ""}">${start[si] + from - 1}</td>`;
          }).join("");
          const ans = s.kind === "mcq"
            ? `<tr class="alt-ans"><th scope="row">${letter(vi)} answers</th>${secs[si].questions.map((q) => `<td>${esc(q.answer || "?")}</td>`).join("")}</tr>` : "";
          return `<tr><th scope="row">${vi ? `Version ${letter(vi)}` : "Version A"}</th>${cells}</tr>${ans}`;
        }).join("");
        return `${head}<div class="alt-scroll"><table class="alt-table"><thead><tr><th scope="col">Number</th>${cols}</tr></thead><tbody>${rows}</tbody></table></div>`;
      }).join("")}`;
  }

  function renderQuestions(sections) {
    const start = starts(sections);
    const out = sections.map((s, si) => {
      const rows = s.questions.map((q, i) => {
        const key = pinKey(s, q);
        const fixed = cfg.pinned.has(key);
        const what = fixed ? "Stays where it is, unchanged"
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

  async function download(btn, format) {
    const lim = limits(host.sections(), cfg.pinned);
    const alternatives = Math.min(cfg.alternatives, lim.max);
    $("#alt-message").textContent = "";
    const stats = await host.download(btn, format, { versions: alternatives + 1, seed: cfg.seed, pinned: cfg.pinned });
    if (stats === false) return;                              // cancelled or failed (the page has already said so)
    // The statistics add up over all the alternatives, so divide to say what happened in each.
    const each = (n) => Math.round(n / Math.max(1, alternatives));
    $("#alt-message").textContent = stats && stats.shuffled
      ? `In each alternative the A–D options were shuffled in ${each(stats.shuffled)} of ${each(stats.total)} multiple-choice question${each(stats.total) === 1 ? "" : "s"}. Those were re-typeset from checked text, so skim them before printing. Each version has its own answer key${host.hasStructured() ? " and mark schemes" : ""}.`
      : `Downloaded ${plural(alternatives + 1, "version")}. Each version has its own answer key${host.hasStructured() ? " and mark schemes" : ""}.`;
  }

  function init(h) {
    host = h;
    $("#make-alternatives").addEventListener("click", () => { host.beforeOpen(); open(); });
    $("#alt-close").addEventListener("click", close);
    $("#alt-download").addEventListener("click", (e) => download(e.currentTarget, "pdf"));
    $("#alt-download-word").addEventListener("click", (e) => download(e.currentTarget, "word"));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !$("#alt").hidden) close(); });
  }

  return { init, limits, buildPlan, pinKey, MAX_ALT };
})();
