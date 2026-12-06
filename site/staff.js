/* Staff tools (password-protected): generate new Paper 2 questions with AI, and approve or reject the drafts.
   Students never see any of this unless they have the staff password.

   How it works:
   - The staff password unlocks a limited GitHub token (stored encrypted in data/staff/lock.json, see vault.js).
   - "Generate" starts the GitHub workflow generate.yml; "Send decisions" starts review.yml. Each request is
     encrypted first, because workflow inputs are visible to anyone on the public Actions tab.
   - New drafts are written to data/staff/drafts.enc (encrypted). They reach the site when GitHub republishes
     it (the "3. Publish site" workflow), so this page follows both jobs and then reloads the drafts.
   - Approved questions are drawn as images and added to the bank's public generated.json (app.js shows them). */
(() => {
  "use strict";
  const $ = (sel, el = document) => el.querySelector(sel);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const PENDING_KEY = "qbank.staff.pending.v1";   // decisions not yet sent: {id: {bank, action, reason, edit}}
  const SENT_KEY = "qbank.staff.sent.v1";         // ids already sent, hidden until the site updates: {id: time}
  const WATCH_KEY = "qbank.staff.watch.v1";       // the job being followed, so a reload picks it up again
  const SENT_TTL = 30 * 60 * 1000;
  const WATCH_LIMIT = 45 * 60 * 1000;
  const SECONDS_PER_BATCH = 150;                  // rough time for one batch (write, check, review)
  const DIFF = { 1: "Easier", 2: "Standard", 3: "Harder" };

  const S = {
    manifest: null, banks: [], bankInfo: {}, store: null, view: "generate", bankKey: "",
    pending: load(PENDING_KEY, {}), sent: load(SENT_KEY, {}), editing: null, watching: false,
    loaded: 0, reloading: false,
  };

  function load(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* ignore */ } }
  async function getJSON(url, fallback = null) {
    try { const r = await fetch(url, { cache: "no-cache" }); return r.ok ? await r.json() : fallback; }
    catch { return fallback; }
  }

  // ------------------------------------------------------------ dialog shell
  function build() {
    const d = document.createElement("div");
    d.className = "staff";
    d.id = "staff";
    d.hidden = true;
    d.setAttribute("role", "dialog");
    d.setAttribute("aria-modal", "true");
    d.setAttribute("aria-labelledby", "staff-title");
    d.innerHTML = `
      <div class="staff-bar">
        <h2 id="staff-title">Staff tools</h2>
        <nav class="staff-tabs" id="staff-tabs" hidden>
          <button data-view="generate">Generate</button>
          <button data-view="drafts">Draft bank <span class="count" id="staff-draft-count">0</span></button>
          <button data-view="released">Released</button>
        </nav>
        <div class="staff-actions">
          <button class="ghost" id="staff-logout" hidden>Log out</button>
          <button id="staff-close">Close</button>
        </div>
      </div>
      <div class="staff-progress" id="staff-progress" hidden>
        <progress id="staff-bar" max="100" value="0"></progress><span id="staff-progress-text"></span>
      </div>
      <p class="staff-msg" id="staff-msg" hidden></p>
      <div class="staff-body" id="staff-body"></div>`;
    document.body.appendChild(d);
    $("#staff-close").addEventListener("click", close);
    $("#staff-logout").addEventListener("click", () => { Vault.logout(); S.store = null; render(); });
    $("#staff-tabs").addEventListener("click", (e) => {
      const b = e.target.closest("[data-view]");
      if (!b) return;
      S.view = b.dataset.view;
      // New drafts can arrive at any time (a job started from GitHub, a fill): reload if the copy is a minute old.
      if (S.view !== "generate" && Vault.unlocked && Date.now() - S.loaded > 60 * 1000) reload();
      else render();
    });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !d.hidden) close(); });
    $("#staff-body").addEventListener("click", onClick);
    $("#staff-body").addEventListener("submit", onSubmit);
    $("#staff-body").addEventListener("change", onChange);
  }

  async function open() {
    if (!$("#staff")) build();
    $("#staff").hidden = false;
    document.body.classList.add("no-scroll");
    if (!Vault.unlocked) {
      try { await Vault.resume(); } catch (e) { message(e.message, "bad"); }
    }
    if (Vault.unlocked) await refresh();      // every time, so drafts written since the last visit show
    render();
    const w = load(WATCH_KEY, null);
    if (w && Vault.unlocked && !S.watching && Date.now() - w.since < WATCH_LIMIT) watch(w);
  }

  function close() {
    $("#staff").hidden = true;
    document.body.classList.remove("no-scroll");
  }

  function message(text, kind = "") {
    const m = $("#staff-msg");
    m.hidden = !text;
    m.className = `staff-msg ${kind}`;
    m.textContent = text || "";
  }

  // ------------------------------------------------------------ data
  async function refresh() {
    S.manifest = await getJSON("data/manifest.json", S.manifest || { subjects: [] });
    S.bankInfo = {};
    S.loaded = Date.now();
    S.banks = [];
    for (const s of S.manifest.subjects) {
      for (const b of s.banks) if ((b.ai ?? b.kind === "mcq") && b.available) S.banks.push({ ...b, subject: s });
    }
    if (!S.bankKey && S.banks.length) {
      const hash = location.hash.slice(1);
      S.bankKey = (S.banks.find((b) => b.key === hash) || S.banks[0]).key;
    }
    try { S.store = await Vault.drafts(); } catch (e) { message(e.message, "bad"); S.store = null; }
    const now = Date.now();
    for (const [id, t] of Object.entries(S.sent)) if (now - t > SENT_TTL) delete S.sent[id];
    save(SENT_KEY, S.sent);
  }

  async function bankInfo(key) {
    if (S.bankInfo[key]) return S.bankInfo[key];
    const b = S.banks.find((x) => x.key === key);
    const [q, syl, gen] = await Promise.all([
      getJSON(`${b.data}/questions.json`, { sections: [] }),
      getJSON(b.subject.syllabus, { objectives: [] }),
      getJSON(`${b.data}/generated.json`, { questions: [] }),
    ]);
    const known = new Set(q.sections.map((s) => s.code));
    const info = {
      sections: q.sections.filter((s) => syl.objectives.some((o) => o.section === s.code) || !known.size),
      objectives: syl.objectives, released: gen.questions || [],
    };
    S.bankInfo[key] = info;
    return info;
  }

  const draftsOf = (key) => ((S.store?.banks?.[key]?.drafts) || []).filter((d) => !S.sent[d.id]);
  const allDrafts = () => S.banks.flatMap((b) => draftsOf(b.key));
  const pendingCount = () => Object.keys(S.pending).length;

  // ------------------------------------------------------------ views
  function render() {
    const body = $("#staff-body");
    const unlocked = Vault.unlocked;
    $("#staff-tabs").hidden = !unlocked;
    $("#staff-logout").hidden = !unlocked;
    if (!unlocked) { body.innerHTML = loginHTML(); $("#staff-password")?.focus(); return; }
    $("#staff-draft-count").textContent = allDrafts().length;
    document.querySelectorAll("#staff-tabs [data-view]").forEach((b) =>
      b.classList.toggle("active", b.dataset.view === S.view));
    if (S.view === "generate") renderGenerate();
    else if (S.view === "drafts") renderDrafts();
    else renderReleased();
  }

  function loginHTML() {
    if (!Vault.supported) return `<p>This browser can't open the staff tools (no Web Crypto). Try an up-to-date browser.</p>`;
    return `<form class="staff-login" data-form="login">
      <p>These tools are for teachers. Enter the staff password to generate new questions and review drafts.</p>
      <label class="field"><span>Staff password</span>
        <input type="password" id="staff-password" autocomplete="current-password" required></label>
      <label class="check"><input type="checkbox" id="staff-remember"> Remember on this device</label>
      <button class="primary" type="submit">Unlock</button>
    </form>`;
  }

  function bankSelect(id) {
    return `<label class="field"><span>Question bank</span><select id="${id}">${S.banks.map((b) =>
      `<option value="${b.key}"${b.key === S.bankKey ? " selected" : ""}>${esc(b.subject.name)} ${esc(b.label)}</option>`).join("")}</select></label>`;
  }

  // Average cost per question kept, from this bank's recent runs (any bank if it has none).
  function costText(engine) {
    const runs = (S.store?.runs || []).filter((r) => r.engine === engine);
    const kept = runs.reduce((a, r) => a + (r.drafted || 0), 0);
    const usd = runs.reduce((a, r) => a + (r.usd || 0), 0);
    if (!runs.length) return engine === "claude" ? "Claude is paid per use (roughly a few US cents per question)."
      : "Gemini's free tier costs nothing (it has a daily limit).";
    if (usd === 0) return `Recent ${engine} runs cost nothing (free tier).`;
    return `Recent ${engine} runs cost about $${(usd / Math.max(kept, 1)).toFixed(3)} per question kept.`;
  }

  const isStructured = (key) => S.banks.find((b) => b.key === key)?.kind === "structured";
  const SKILLS = () => ({ ...(S.manifest?.skills || {}) });
  const TYPES = () => ({ ...(S.manifest?.theory_types || {}) });
  const isTheory = (key) => S.banks.find((b) => b.key === key)?.focus === "theory";

  async function renderGenerate() {
    const body = $("#staff-body");
    if (!S.banks.length) { body.innerHTML = `<p>No question bank is ready for AI questions yet.</p>`; return; }
    const info = await bankInfo(S.bankKey);
    const structured = isStructured(S.bankKey);
    const theory = isTheory(S.bankKey);
    const skills = Object.entries(theory ? TYPES() : SKILLS()).filter(([k]) => k !== "tests");
    const today = new Date().toISOString().slice(0, 10);
    const runsToday = (S.store?.runs || []).filter((r) => String(r.date).startsWith(today)).length;
    body.innerHTML = `<form class="staff-form" data-form="generate">
      <p class="muted">Writes new ${structured ? `${theory ? "Paper 4 (theory)" : "Paper 6 (alternative to practical)"} questions and their mark schemes`
        : "multiple-choice questions"} with AI${structured ? " (graphs and grids are drawn by code, not by the AI)" : ""}. Each one is checked automatically and by a
        second AI review, then waits in the <b>Draft bank</b> until a teacher approves it. Students only see
        approved questions.</p>
      ${bankSelect("g-bank")}
      <label class="field"><span>Number of questions</span>
        <select id="g-count">${(structured ? [1, 2, 4, 6] : [4, 8, 16, 24]).map((n) =>
          `<option${n === (structured ? 2 : 8) ? " selected" : ""}>${n}</option>`).join("")}</select></label>
      <label class="field"><span>Topic</span>
        <select id="g-section"><option value="">Whatever the bank needs most</option>${info.sections.map((s) =>
          `<option value="${esc(s.code)}">${esc(s.code)} ${esc(s.title)}</option>`).join("")}</select></label>
      <fieldset id="g-objectives-wrap" hidden><legend>Learning objectives (optional)</legend><div id="g-objectives"></div></fieldset>
      ${structured ? `<fieldset><legend>${theory ? "Question types" : "Practical skills"} to include (optional)</legend>${skills.map(([k, label]) =>
        `<label class="check"><input type="checkbox" value="${esc(k)}" data-skill> <span>${esc(label)}</span></label>`).join("")}</fieldset>` : ""}
      <div class="row">
        <label class="field"${structured ? " hidden" : ""}><span>Tier</span><select id="g-level">
          <option value="">Mixed</option><option value="core">Core only</option><option value="extended">Extended</option></select></label>
        <label class="field"><span>Difficulty</span><select id="g-diff">
          <option value="">Mixed</option><option value="1">Easier</option><option value="2">Standard</option><option value="3">Harder</option></select></label>
        <label class="field"><span>AI</span><select id="g-engine">
          <option value="gemini">Gemini</option><option value="claude">Claude (paid)</option></select></label>
      </div>
      <p class="muted small" id="g-cost">${esc(costText("gemini"))} Runs today: ${runsToday}.</p>
      <button class="primary" type="submit" id="g-go"${S.watching ? " disabled" : ""}>Generate questions</button>
    </form>`;
  }

  function objectivesHTML(info, section) {
    return info.objectives.filter((o) => o.section === section).map((o) =>
      `<label class="check"><input type="checkbox" value="${esc(o.code)}" data-obj>
        <span><b>${esc(o.code)}</b> ${o.level === "core" ? "" : "<i>(Supplement)</i> "}${esc(o.text)}</span></label>`).join("");
  }

  // A graph or blank grid from a structured draft's figure spec, drawn in the browser (the PNG is made on approval).
  function figureSVG(f, n, svg) {
    if (svg) {        // circuits and scales: the real drawing, made when the draft was written
      return `<figure class="draft-fig"><img alt="Fig. ${n}" src="data:image/svg+xml;base64,${btoa(unescape(encodeURIComponent(svg)))}">
        <figcaption>Fig. ${n}${f.kind === "scale" ? ` (${esc(f.instrument.replace("_", " "))} reading ${esc(f.reading)} ${esc(f.unit)})` : ""}</figcaption></figure>`;
    }
    if (f.kind === "circuit" || f.kind === "scale") {
      return `<p class="muted small">Fig. ${n}: ${esc(f.kind)} (no preview: it is drawn when approved)</p>`;
    }
    const W = 280, H = 200, L = f.kind === "graph" ? 34 : 4, B = f.kind === "graph" ? 26 : 4;
    const pw = W - L - 6, ph = H - B - 6;
    const lines = [];
    for (let i = 0; i <= 14; i++) lines.push(`<line x1="${L + i * pw / 14}" y1="6" x2="${L + i * pw / 14}" y2="${6 + ph}" stroke="#999" stroke-width="${i % 1 ? 0.3 : 0.6}"/>`);
    for (let j = 0; j <= 10; j++) lines.push(`<line x1="${L}" y1="${6 + j * ph / 10}" x2="${L + pw}" y2="${6 + j * ph / 10}" stroke="#999" stroke-width="0.6"/>`);
    let marks = "";
    if (f.kind === "graph" && f.x_max > 0 && f.y_max > 0) {
      const X = (x) => L + (x / f.x_max) * pw, Y = (y) => 6 + ph - (y / f.y_max) * ph;
      const pts = (f.points || []).filter((p) => p.length === 2).sort((a, b) => a[0] - b[0]);
      marks = pts.map(([x, y]) => `<path d="M${X(x) - 3} ${Y(y) - 3}l6 6m0 -6l-6 6" stroke="#000" stroke-width="1.2"/>`).join("");
      if (f.line !== "none" && pts.length > 1) {
        if (f.line === "straight") {
          const n = pts.length, mx = pts.reduce((a, p) => a + p[0], 0) / n, my = pts.reduce((a, p) => a + p[1], 0) / n;
          const sxx = pts.reduce((a, p) => a + (p[0] - mx) ** 2, 0), sxy = pts.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0);
          const m = sxx ? sxy / sxx : 0, c = my - m * mx, x1 = pts[n - 1][0] * 1.05;
          marks += `<line x1="${X(0)}" y1="${Y(c)}" x2="${X(x1)}" y2="${Y(c + m * x1)}" stroke="#000" stroke-width="1"/>`;
        } else marks += `<polyline fill="none" stroke="#000" stroke-width="1" points="${pts.map(([x, y]) => `${X(x)},${Y(y)}`).join(" ")}"/>`;
      }
      marks += `<text x="${L + pw / 2}" y="${H - 4}" font-size="10" text-anchor="middle">${esc(f.x_label)} (0 to ${esc(f.x_max)})</text>
        <text x="10" y="${6 + ph / 2}" font-size="10" text-anchor="middle" transform="rotate(-90 10 ${6 + ph / 2})">${esc(f.y_label)} (0 to ${esc(f.y_max)})</text>`;
    }
    return `<figure class="draft-fig"><svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Fig. ${n}">${lines.join("")}${marks}</svg>
      <figcaption>Fig. ${n}${f.kind === "grid" ? " (blank grid for the student's graph)" : ""}</figcaption></figure>`;
  }

  const ANSWER_SPACE = { lines: "dotted lines", value: "answer line", table: "completes Table 1", grid: "plots on the grid",
    space: "space for a drawing", none: "no answer space" };

  function structuredHTML(d) {
    const table = (d.table || []).length ? `<table class="data">${d.table.map((r, i) =>
      `<tr>${r.map((c) => (i ? `<td>${esc(c) || "<i>…</i>"}</td>` : `<th>${esc(c)}</th>`)).join("")}</tr>`).join("")}</table><p class="muted small">Table 1</p>` : "";
    const total = d.parts.reduce((a, p) => a + (p.marks || 0), 0);
    return `<p class="draft-stem">${esc(d.context)}</p>${table}
      ${(d.figures || []).map((f, i) => figureSVG(f, i + 1, d.fig_svg?.[i])).join("")}
      <ol class="draft-parts">${d.parts.map((p) => `<li><b>${esc(p.label)}</b> ${esc(p.text)}
        ${p.answer === "value" ? `<span class="muted">${esc(p.prefix)} …… ${esc(p.unit)}</span>` : ""}
        <span class="muted small">(${esc(ANSWER_SPACE[p.answer] || p.answer)})</span> <b>[${p.marks}]</b>
        <ul class="draft-ms">${(p.mark_points || []).map((m) => `<li>${esc(m)}</li>`).join("")}</ul></li>`).join("")}</ol>
      ${(d.review_concerns || []).length ? `<div class="draft-concerns"><b>The AI reviewer had concerns about this question.</b>
        Check them before approving (edit or reject if they are right):<ul>${d.review_concerns.map((c) =>
        `<li>${esc(c)}</li>`).join("")}</ul></div>` : ""}
      <p class="draft-explain"><b>Total ${total} marks.</b> ${isTheory(d.bank) ? "Types" : "Skills"}: ${esc((d.skills || []).map((k) => (isTheory(d.bank) ? TYPES() : SKILLS())[k] || k).join(", "))}</p>`;
  }

  function draftHTML(d) {
    const p = S.pending[d.id];
    const objs = (d.subpoints || []).join(", ");
    const meta = [d.review_concerns?.length ? "⚠ reviewer concerns" : "", d.section, objs, d.parts ? "" : d.level === "core" ? "Core" : "Extended", DIFF[d.difficulty] || "",
      d.engine].filter(Boolean).map(esc).join(" · ");
    if (S.editing === d.id) return editHTML(d);
    const table = (d.table || []).length ? `<table class="data">${d.table.map((r, i) =>
      `<tr>${r.map((c) => (i ? `<td>${esc(c)}</td>` : `<th>${esc(c)}</th>`)).join("")}</tr>`).join("")}</table>` : "";
    const status = p ? `<p class="decision ${p.action}">Will be ${p.action === "approve" ? (p.edit ? "approved with your edits" : "approved")
      : "rejected"}${p.reason ? `: ${esc(p.reason)}` : ""} <button class="link" data-undo="${d.id}">Undo</button></p>` : "";
    return `<article class="draft${p ? " decided" : ""}" data-id="${d.id}">
      <p class="draft-meta">${esc(d.id)} · ${meta}</p>
      ${d.parts ? structuredHTML(d) : `<p class="draft-stem">${esc(d.stem)}</p>${table}
      <ol class="draft-opts" type="A">${d.options.map((o, i) =>
        `<li class="${"ABCD"[i] === d.answer ? "right" : ""}">${esc(o)}</li>`).join("")}</ol>
      <p class="draft-explain"><b>Explanation:</b> ${esc(d.explanation)}</p>`}
      ${d.working ? `<p class="draft-explain muted small">Working checked by code: <code>${esc(d.working)}</code></p>` : ""}
      ${status}
      <div class="draft-actions"${p ? " hidden" : ""}>
        <button class="primary" data-approve="${d.id}">Approve</button>
        <button data-edit="${d.id}">Edit</button>
        <button data-reject="${d.id}">Reject…</button>
      </div>
    </article>`;
  }

  function editStructuredHTML(d) {
    const e = S.pending[d.id]?.edit || {};
    const parts = d.parts.map((p, i) => ({ ...p, ...(e.parts?.[i] || {}) }));
    return `<form class="draft editing" data-form="edit" data-id="${d.id}">
      <p class="draft-meta">${esc(d.id)} · editing</p>
      <label class="field"><span>Opening text</span><textarea id="e-context" rows="5">${esc(e.context ?? d.context)}</textarea></label>
      ${parts.map((p, i) => `<fieldset><legend>Part ${esc(p.label)}</legend>
        <label class="field"><span>Question</span><textarea data-part-text="${i}" rows="2">${esc(p.text)}</textarea></label>
        <label class="field"><span>Mark points (one per line: one line = one mark)</span>
          <textarea data-part-ms="${i}" rows="${Math.max(2, p.mark_points.length + 1)}">${esc(p.mark_points.join("\n"))}</textarea></label>
      </fieldset>`).join("")}
      <p class="muted small">Table 1, graphs and answer spaces can't be edited here; reject the question if they are wrong.</p>
      <div class="draft-actions"><button class="primary" type="submit">Approve with edits</button>
        <button type="button" data-cancel-edit>Cancel</button></div>
    </form>`;
  }

  function editHTML(d) {
    if (d.parts) return editStructuredHTML(d);
    const e = S.pending[d.id]?.edit || d;
    return `<form class="draft editing" data-form="edit" data-id="${d.id}">
      <p class="draft-meta">${esc(d.id)} · editing</p>
      <label class="field"><span>Question</span><textarea id="e-stem" rows="3">${esc(e.stem)}</textarea></label>
      ${(e.options || d.options).map((o, i) => `<label class="field inline"><span>${"ABCD"[i]}</span>
        <input type="text" data-opt="${i}" value="${esc(o)}"></label>`).join("")}
      <label class="field inline"><span>Correct answer</span><select id="e-answer">${["A", "B", "C", "D"].map((x) =>
        `<option${x === (e.answer || d.answer) ? " selected" : ""}>${x}</option>`).join("")}</select></label>
      <label class="field"><span>Explanation</span><textarea id="e-explain" rows="3">${esc(e.explanation)}</textarea></label>
      <p class="muted small">Tables can't be edited here; reject the question if its table is wrong.</p>
      <div class="draft-actions"><button class="primary" type="submit">Approve with edits</button>
        <button type="button" data-cancel-edit>Cancel</button></div>
    </form>`;
  }

  function trayHTML() {
    const n = pendingCount();
    const at = S.loaded ? new Date(S.loaded).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "";
    return `<div class="staff-tray"><span>${n ? `${n} decision${n === 1 ? "" : "s"} ready to send.` : "Approve or reject drafts, then send your decisions."}</span>
      <button class="primary" id="send-decisions"${n && !S.watching ? "" : " disabled"}>Send decisions</button></div>
      <p class="muted small staff-checked">Last checked ${esc(at)}
        <button class="link" id="check-drafts"${S.reloading ? " disabled" : ""}>${S.reloading ? "Checking…" : "Check for new drafts"}</button></p>`;
  }

  async function reload() {
    if (S.reloading) return;
    S.reloading = true;
    render();
    try { await refresh(); } finally { S.reloading = false; render(); }
  }

  function renderDrafts() {
    const list = allDrafts();
    $("#staff-body").innerHTML = trayHTML() + (list.length ? S.banks.map((b) => {
      const ds = draftsOf(b.key);
      if (!ds.length) return "";
      const open = ds.filter((d) => !S.pending[d.id]).length;
      return `<h3>${esc(b.subject.name)} ${esc(b.label)} <span class="muted">(${ds.length})</span>
        ${open > 1 ? `<button class="small" data-approve-all="${b.key}">Approve all ${open}</button>` : ""}</h3>` + ds.map(draftHTML).join("");
    }).join("") : `<p class="muted">No drafts are waiting. Use <b>Generate</b> to write some.</p>`);
  }

  async function renderReleased() {
    const body = $("#staff-body");
    body.innerHTML = `${trayHTML()}<div class="staff-form">${bankSelect("r-bank")}</div><div id="r-list"><p class="muted">Loading…</p></div>`;
    const info = await bankInfo(S.bankKey);
    const qs = [...info.released].reverse();
    $("#r-list").innerHTML = qs.length ? qs.map((q) => {
      const p = S.pending[q.id];
      const status = p ? `<p class="decision ${p.action}">Will be ${p.action === "hide" ? "hidden" : "restored"}${p.reason ? `: ${esc(p.reason)}` : ""}
        <button class="link" data-undo="${q.id}">Undo</button></p>` : "";
      return `<article class="draft${q.status === "hidden" ? " hidden-q" : ""}" data-id="${q.id}">
        <p class="draft-meta">${esc(q.id)} · ${esc(q.section)} · ${q.status === "hidden" ? "<b>hidden from students</b>" : "live"} ·
          approved ${esc(String(q.approved || "").slice(0, 10))}</p>
        ${q.pages ? [...q.pages, ...(q.ms || [])].map((pg) => `<img src="${esc(pg.image)}" alt="" style="max-width:${pg.w_mm * 4}px">`).join("")
          : `<img src="${esc(q.image)}" alt="" style="max-width:${q.w_mm * 4}px">
        <p class="draft-explain"><b>Answer ${esc(q.answer)}.</b> ${esc(q.explanation)}</p>`}
        ${status}
        <div class="draft-actions"${p ? " hidden" : ""}>${q.status === "hidden"
          ? `<button data-restore="${q.id}">Show to students again</button>`
          : `<button data-hide="${q.id}">Hide from students…</button>`}</div>
      </article>`;
    }).join("") : `<p class="muted">No AI-written questions have been approved for this bank yet.</p>`;
  }

  // ------------------------------------------------------------ actions
  function decide(id, action, extra = {}) {
    const bank = S.banks.find((b) => draftsOf(b.key).some((d) => d.id === id))?.key || S.bankKey;
    S.pending[id] = { bank, action, ...extra };
    save(PENDING_KEY, S.pending);
    render();
  }

  async function onSubmit(e) {
    e.preventDefault();
    const form = e.target.closest("[data-form]");
    if (form.dataset.form === "login") {
      const btn = form.querySelector("button");
      btn.disabled = true;
      try {
        const ok = await Vault.unlock($("#staff-password").value, $("#staff-remember").checked);
        if (!ok) { message("That password is not right.", "bad"); btn.disabled = false; return; }
        message("");
        await refresh();
        render();
      } catch (err) { message(err.message, "bad"); btn.disabled = false; }
    } else if (form.dataset.form === "generate") {
      generate();
    } else if (form.dataset.form === "edit" && allDrafts().find((x) => x.id === form.dataset.id)?.parts) {
      const id = form.dataset.id;
      const d = allDrafts().find((x) => x.id === id);
      const edit = {};
      const context = $("#e-context").value.trim();
      if (!context) { message("The opening text is empty.", "bad"); return; }
      if (context !== d.context) edit.context = context;
      const parts = d.parts.map((p, i) => {
        const text = form.querySelector(`[data-part-text="${i}"]`).value.trim();
        const ms = form.querySelector(`[data-part-ms="${i}"]`).value.split("\n").map((x) => x.trim()).filter(Boolean);
        return { text, mark_points: ms, marks: ms.length };
      });
      const bad = parts.findIndex((p) => !p.text || !p.mark_points.length);
      if (bad >= 0) { message(`Part ${d.parts[bad].label} needs its question and at least one mark point.`, "bad"); return; }
      if (parts.some((p, i) => p.text !== d.parts[i].text || JSON.stringify(p.mark_points) !== JSON.stringify(d.parts[i].mark_points))) {
        edit.parts = parts;
      }
      S.editing = null;
      message("");
      decide(id, "approve", Object.keys(edit).length ? { edit } : {});
    } else if (form.dataset.form === "edit") {
      const id = form.dataset.id;
      const d = allDrafts().find((x) => x.id === id);
      const edit = {
        stem: $("#e-stem").value.trim(), answer: $("#e-answer").value, explanation: $("#e-explain").value.trim(),
        options: [...form.querySelectorAll("[data-opt]")].map((i) => i.value.trim()),
      };
      if (!edit.stem || edit.options.some((o) => !o)) { message("The question and all four options need text.", "bad"); return; }
      for (const k of Object.keys(edit)) if (JSON.stringify(edit[k]) === JSON.stringify(d[k])) delete edit[k];
      S.editing = null;
      message("");
      decide(id, "approve", Object.keys(edit).length ? { edit } : {});
    }
  }

  async function onChange(e) {
    if (e.target.id === "g-bank" || e.target.id === "r-bank") {
      S.bankKey = e.target.value;
      render();
    } else if (e.target.id === "g-section") {
      const info = await bankInfo(S.bankKey);
      const sec = e.target.value;
      $("#g-objectives-wrap").hidden = !sec;
      $("#g-objectives").innerHTML = sec ? objectivesHTML(info, sec) : "";
    } else if (e.target.id === "g-engine") {
      $("#g-cost").textContent = costText(e.target.value);
    }
  }

  function onClick(e) {
    const t = e.target.closest("button");
    if (!t) return;
    if (t.dataset.approve) decide(t.dataset.approve, "approve");
    else if (t.dataset.approveAll) {
      const ds = draftsOf(t.dataset.approveAll).filter((d) => !S.pending[d.id]);
      if (!confirm(`Approve all ${ds.length} remaining drafts in this bank? Students will see them once you press Send decisions. Only do this if you have read them.`)) return;
      for (const d of ds) S.pending[d.id] = { bank: t.dataset.approveAll, action: "approve" };
      save(PENDING_KEY, S.pending);
      render();
    }
    else if (t.dataset.edit) { S.editing = t.dataset.edit; render(); }
    else if (t.hasAttribute("data-cancel-edit")) { S.editing = null; render(); }
    else if (t.dataset.reject) {
      const reason = prompt("Why reject it? (Optional, but it helps: the AI is told to avoid this next time.)", "");
      if (reason !== null) decide(t.dataset.reject, "reject", reason.trim() ? { reason: reason.trim() } : {});
    } else if (t.dataset.hide) {
      const reason = prompt("Why hide it from students? (Optional: the AI is told to avoid this next time.)", "");
      if (reason !== null) decide(t.dataset.hide, "hide", reason.trim() ? { reason: reason.trim() } : {});
    } else if (t.dataset.restore) decide(t.dataset.restore, "restore");
    else if (t.dataset.undo) { delete S.pending[t.dataset.undo]; save(PENDING_KEY, S.pending); render(); }
    else if (t.id === "send-decisions") sendDecisions();
    else if (t.id === "check-drafts") reload();
  }

  // ------------------------------------------------------------ GitHub
  async function github(path, opts = {}) {
    const r = await fetch(`https://api.github.com/repos/${Vault.repo}/${path}`, {
      ...opts,
      headers: { Authorization: `Bearer ${Vault.token}`, Accept: "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", ...(opts.headers || {}) },
    });
    if (r.status === 401 || r.status === 403) {
      throw new Error("GitHub refused the request: the site's token may have expired. Ask the site administrator to renew the GEN_DISPATCH_TOKEN secret and run \"0. Set up staff tools\".");
    }
    if (!r.ok) throw new Error(`GitHub could not do that (error ${r.status}).`);
    return r.status === 204 ? null : r.json();
  }

  async function dispatch(workflow, payload, inputs = {}) {
    const request = await Vault.seal({ ...payload, sent: Date.now() });
    await github(`actions/workflows/${workflow}/dispatches`, {
      method: "POST", body: JSON.stringify({ ref: Vault.ref, inputs: { request, ...inputs } }),
    });
  }

  async function generate() {
    const objectives = [...document.querySelectorAll("[data-obj]:checked")].map((b) => b.value);
    const payload = {
      kind: "generate", bank: $("#g-bank").value, count: +$("#g-count").value, section: $("#g-section").value,
      subpoints: objectives, level: $("#g-level").value, difficulty: $("#g-diff").value,
      skills: [...document.querySelectorAll("[data-skill]:checked")].map((b) => b.value),
    };
    const engine = $("#g-engine").value;
    const since = Date.now();
    $("#g-go").disabled = true;
    try {
      progress(3, "Sending the request…");
      await dispatch("generate.yml", payload, { engine });
      const batches = Math.ceil(payload.count / (isStructured(payload.bank) ? 2 : 8));
      watch({ since, workflow: "generate.yml", what: `${payload.count} questions`, seconds: batches * SECONDS_PER_BATCH });
    } catch (err) {
      endProgress();
      message(err.message, "bad");
      $("#g-go").disabled = false;
    }
  }

  async function sendDecisions() {
    const decisions = Object.entries(S.pending).map(([id, p]) => ({ id, ...p }));
    if (!decisions.length) return;
    const since = Date.now();
    try {
      progress(3, "Sending your decisions…");
      await dispatch("review.yml", { kind: "review", decisions });
      for (const d of decisions) S.sent[d.id] = since;
      S.pending = {};
      save(PENDING_KEY, S.pending);
      save(SENT_KEY, S.sent);
      render();
      watch({ since, workflow: "review.yml", what: "your decisions", seconds: 60 });
    } catch (err) {
      endProgress();
      message(err.message, "bad");
    }
  }

  function progress(value, text) {
    $("#staff-progress").hidden = false;
    $("#staff-bar").value = value;
    $("#staff-progress-text").textContent = text;
  }
  function endProgress() { $("#staff-progress").hidden = true; }

  async function latestRun(workflow, after, event = "workflow_dispatch") {
    const runs = await github(`actions/workflows/${workflow}/runs?event=${event}&per_page=5`);
    return runs?.workflow_runs?.find((r) => new Date(r.created_at).getTime() >= after - 60000) || null;
  }

  // Follow the job, then the site update that publishes its result, then reload the drafts.
  function watch(w) {
    S.watching = true;
    save(WATCH_KEY, w);
    message("");
    const finish = (text, kind) => {
      S.watching = false;
      save(WATCH_KEY, null);
      endProgress();
      message(text, kind);
      render();
    };
    const tick = async () => {
      try {
        const run = await latestRun(w.workflow, w.since);
        if (!run || run.status === "queued") progress(6, "Waiting for GitHub to start the job…");
        else if (run.status !== "completed") {
          const started = new Date(run.run_started_at || run.created_at).getTime();
          const done = Math.min((Date.now() - started) / 1000 / w.seconds, 0.97);
          progress(10 + 60 * done, w.workflow === "generate.yml"
            ? `Writing and checking ${w.what}… (usually ${Math.ceil(w.seconds / 60)}–${Math.ceil(w.seconds / 30)} minutes)`
            : `Saving ${w.what}…`);
        } else if (run.conclusion !== "success") {
          return finish("The job stopped with a problem. Open the repository's Actions tab to see why, or try again.", "bad");
        } else {
          const publish = await latestRun("pages.yml", new Date(run.updated_at).getTime() - 60000, "workflow_run");
          if (!publish || publish.status !== "completed") progress(80, "Publishing the update to the site…");
          else {
            await refresh();
            S.bankInfo = {};
            return finish(w.workflow === "generate.yml"
              ? "Finished. New drafts are in the Draft bank (if none appear, the AI's questions didn't pass the checks: try again)."
              : "Saved. Approved questions are now on the site for students.", "good");
          }
        }
      } catch (err) { /* network blip: keep trying */ }
      if (Date.now() - w.since < WATCH_LIMIT) setTimeout(tick, 10000);
      else finish("Still not finished after 45 minutes: check the repository's Actions tab.", "bad");
    };
    tick();
  }

  // ------------------------------------------------------------ start
  document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("open-staff");
    if (btn) btn.addEventListener("click", open);
  });
  if (document.readyState !== "loading") document.getElementById("open-staff")?.addEventListener("click", open);
})();
