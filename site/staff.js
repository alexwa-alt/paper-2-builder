/* Staff tools (password-protected). Students never see any of this unless they have the staff password.

   - The staff password unlocks a limited GitHub token (stored encrypted in data/staff/lock.json, see vault.js) and
     turns on "staff mode" for the whole page (app.js shows reserved questions and the Review mode switch).
   - The dialog has three tabs: Generate (starts workflow generate.yml), Draft bank (a summary, with a button to
     review on the main page) and Approved questions (hide, restore, release or delete questions).
   - Decisions are kept in this browser until "Send decisions" starts workflow review.yml. Each request is
     encrypted, because workflow inputs are visible to anyone on the public Actions tab, and carries a short random
     reference number (the "ticket") in the job's name, so this page follows its own jobs among other teachers'.
   - After a job, the page waits until the published site shows the result, then checks that every decision was
     applied. Any that weren't go back into the list of decisions to send: nothing is dropped silently.

   window.Staff is used by app.js for Review mode: the same decisions, draft cards and edit forms. */
(() => {
  "use strict";
  const $ = (sel, el = document) => el.querySelector(sel);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const PENDING_KEY = "qbank.staff.pending.v2";   // decisions not yet sent: {"bank/id": {bank, id, action, reason, edit, at}}
  const SENT_KEY = "qbank.staff.sent.v2";         // sent, waiting to be confirmed: {"bank/id": {bank, id, action, ticket, at, ...}}
  const WATCH_KEY = "qbank.staff.watch.v2";       // the jobs being followed, so a reload picks them up again
  const WATCHER_KEY = "qbank.staff.watcher";      // which open tab follows the jobs: {tab, at} (one tab asks GitHub)
  const STATUS_KEY = "qbank.staff.status";        // the latest status message, shared with the other open tabs
  const TAB = Math.random().toString(36).slice(2);
  const CHECK_MS = 60 * 1000;                     // in Review mode, look for colleagues' saves this often (site only)
  const MINE_KEY = "qbank.staff.tickets";        // tickets this browser sent (the newest 100), to tell colleagues' apart
  const SAVED_LIMIT = 6 * 60 * 60 * 1000;         // forget a saved decision whose receipt never showed after this
  const OLD_PENDING_KEY = "qbank.staff.pending.v1";
  const WATCH_LIMIT = 60 * 60 * 1000;             // give up following a job after an hour
  const PUBLISH_LIMIT = 20 * 60 * 1000;           // wait this long for the site to show a finished job's result
  const POLL_MS = 30 * 1000;                      // one GitHub request per check: the token is shared by all staff
  const MAX_REQUEST = 60000;                      // characters; GitHub refuses larger workflow inputs
  const SECONDS_PER_BATCH = 150;                  // rough time for one batch (write, check, review)
  const DIFF = { 1: "Easier", 2: "Standard", 3: "Harder" };
  const ACTION = {                                // how each decision is described
    approve: { verb: "Release", done: "released to students", cls: "good" },
    reserve: { verb: "Reserve", done: "reserved for staff", cls: "reserve" },
    reject: { verb: "Reject", done: "rejected", cls: "bad" },
    hide: { verb: "Hide", done: "hidden from students", cls: "bad" },
    restore: { verb: "Show again", done: "shown to students again", cls: "good" },
    release: { verb: "Release", done: "released to students", cls: "good" },
    remove: { verb: "Delete", done: "deleted", cls: "bad" },
  };
  const DRAFT_ACTIONS = ["approve", "reserve", "reject"];

  const S = {
    manifest: null, banks: [], bankInfo: {}, store: null, view: "generate", bankKey: "",
    pending: loadPending(), sent: load(SENT_KEY, {}), undoStack: [], editing: null,
    loaded: 0, reloading: false, loading: null, status: { text: "", kind: "", progress: null }, watching: false,
    site: null,                                   // the published site's version.json: {commit, built}
  };

  function load(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* ignore */ } }
  async function getJSON(url, fallback = null) {
    try { const r = await fetch(`${url}?v=${Date.now()}`, { cache: "no-store" }); return r.ok ? await r.json() : fallback; }
    catch { return fallback; }
  }
  const keyOf = (bank, id) => `${bank}/${id}`;

  // Decisions saved by the older page were keyed by id alone (ids repeat across banks).
  function loadPending() {
    const now = load(PENDING_KEY, null);
    if (now) return now;
    const old = load(OLD_PENDING_KEY, {});
    const out = {};
    for (const [id, p] of Object.entries(old)) if (p?.bank) out[keyOf(p.bank, id)] = { ...p, id };
    try { localStorage.removeItem(OLD_PENDING_KEY); } catch { /* ignore */ }
    save(PENDING_KEY, out);
    return out;
  }

  // Tell the dialog and the main page that decisions, drafts or the status changed.
  function changed() {
    if ($("#staff") && !$("#staff").hidden) render();
    window.dispatchEvent(new CustomEvent("staffupdate"));
  }

  function setStatus(text, kind = "", progress = null, share = true) {
    S.status = { text, kind, progress };
    if (share) save(STATUS_KEY, { ...S.status, tab: TAB, at: Date.now() });
    renderStatus();
    window.dispatchEvent(new CustomEvent("staffupdate", { detail: { status: true } }));
  }

  // ------------------------------------------------------------ data
  async function refresh() {
    S.manifest = await getJSON("data/manifest.json", S.manifest || { subjects: [] });
    S.bankInfo = {};
    S.banks = [];
    for (const s of S.manifest.subjects) {
      for (const b of s.banks) if ((b.ai ?? b.kind === "mcq") && b.available) S.banks.push({ ...b, subject: s });
    }
    if (!S.bankKey && S.banks.length) {
      const hash = location.hash.slice(1);
      S.bankKey = (S.banks.find((b) => b.key === hash) || S.banks[0]).key;
    }
    S.site = await getJSON("version.json", S.site);
    try {
      const fresh = await Vault.drafts(S.store?.fingerprint);
      if (fresh === null) { S.checked = Date.now(); return false; }        // nothing changed since last time
      S.store = fresh;
    } catch (e) { setStatus(e.message, "bad"); S.store = null; }
    S.loaded = S.checked = Date.now();
    settle();
    return true;
  }

  // Decisions this browser sent that a job has saved: once the job's receipt is on the site, say what happened.
  // Applied ones are done; ones a colleague had already decided are dropped (theirs stands); ones that couldn't be
  // applied (a broken edit, say) go back into the list. Works after a reload too: the receipt is all it needs.
  function settle() {
    const receipts = new Map((S.store?.receipts || []).map((r) => [r.ticket, r]));
    let applied = 0, decided = 0, failed = 0, touched = false;
    for (const [k, p] of Object.entries(S.sent)) {
      const r = receipts.get(p.ticket);
      if (!r) {
        if (p.saved && Date.now() - p.saved > SAVED_LIMIT) { delete S.sent[k]; touched = true; }
        continue;
      }
      const skip = (r.skipped || []).find((x) => x.key === k);
      if (skip && skip.why === "error") {
        const { ticket, sentAt, saved, ...rest } = p;
        S.pending[k] = { ...rest, problem: skip.detail || "could not be applied" };
        failed++;
      } else if (skip) decided++;
      else applied++;
      delete S.sent[k];
      touched = true;
    }
    if (!touched) return;
    save(PENDING_KEY, S.pending);
    save(SENT_KEY, S.sent);
    S.bankInfo = {};
    if (decided || failed) {
      const parts = [];
      if (decided) parts.push(decided === 1
        ? "1 of your decisions was on a question a colleague had already decided, so theirs stands."
        : `${decided} of your decisions were on questions colleagues had already decided, so theirs stand.`);
      if (failed) parts.push(`${failed} couldn't be applied and ${failed === 1 ? "is" : "are"} back in your list (see the note on ${failed === 1 ? "it" : "each"}).`);
      setStatus(parts.join(" "), failed ? "bad" : "");
    } else if (applied && !S.watching && S.status.kind === "good" && /^Saved/.test(S.status.text)) {
      setStatus(`Saved, and now showing on the site.`, "good");
    }
  }

  // What the published site shows about everyone's saving (no GitHub requests).
  function activity() {
    const mine = new Set([...load(MINE_KEY, []), ...Object.values(S.sent).map((p) => p.ticket)]);
    const since = Date.now() - 10 * 60 * 1000;
    const colleagues = (S.store?.receipts || []).filter((r) => !mine.has(r.ticket) && new Date(r.date).getTime() > since).length;
    const waiting = new Set(Object.values(S.sent).filter((p) => p.saved).map((p) => p.ticket)).size;
    const built = S.site?.built ? new Date(S.site.built).getTime() : null;
    return { built, waiting, colleagues, checked: S.checked || S.loaded };
  }

  // Only the status and the Decisions panel need redrawing (nothing about the drafts changed).
  const statusChanged = () => { renderStatus(); window.dispatchEvent(new CustomEvent("staffupdate", { detail: { status: true } })); };

  async function reload() {
    if (S.reloading) return S.loading;
    S.reloading = true;
    statusChanged();
    let fresh = true;
    S.loading = refresh().then((c) => { fresh = c !== false; }).finally(() => {
      S.reloading = false;
      if (fresh) changed(); else statusChanged();
    });
    return S.loading;
  }

  // The drafts loaded at least once (Review mode calls this).
  async function ready() {
    if (!Vault.unlocked) return false;
    if (!S.store) await reload();
    return !!S.store;
  }

  async function bankInfo(key) {
    if (S.bankInfo[key]) return S.bankInfo[key];
    const b = S.banks.find((x) => x.key === key);
    const [q, syl, gen, priv] = await Promise.all([
      getJSON(`${b.data}/questions.json`, { sections: [] }),
      getJSON(b.subject.syllabus, { objectives: [] }),
      getJSON(`${b.data}/generated.json`, { questions: [] }),
      Vault.privateQuestions(key).catch(() => []),
    ]);
    // A bank that numbers its topics its own way (Biology Papers 4 and 6) is asked for questions by syllabus section.
    const own = b.own_sections ? ((syl.outline || {}).sections || []) : q.sections;
    const known = new Set(own.map((s) => s.code));
    const info = {
      sections: own.filter((s) => syl.objectives.some((o) => o.section === s.code) || !known.size),
      objectives: syl.objectives, released: (gen.questions || []).filter((x) => x.status !== "hidden"), private: priv,
    };
    S.bankInfo[key] = info;
    return info;
  }

  const draftsOf = (bank) => ((S.store?.banks?.[bank]?.drafts) || []).filter((d) => !S.sent[keyOf(bank, d.id)]);
  const pendingList = () => Object.entries(S.pending).map(([k, p]) => ({ key: k, ...p }));
  const isStructured = (key) => S.banks.find((b) => b.key === key)?.kind === "structured";
  const isTheory = (key) => S.banks.find((b) => b.key === key)?.focus === "theory";
  const SKILLS = () => ({ ...(S.manifest?.skills || {}) });
  const TYPES = () => ({ ...(S.manifest?.theory_types || {}) });

  // ------------------------------------------------------------ decisions
  function decide(bank, id, action, extra = {}) {
    const k = keyOf(bank, id);
    S.pending[k] = { bank, id, action, at: Date.now(), ...extra };
    S.undoStack.push(k);
    save(PENDING_KEY, S.pending);
    changed();
  }

  function decideMany(items, action) {
    for (const { bank, id } of items) {
      const k = keyOf(bank, id);
      S.pending[k] = { bank, id, action, at: Date.now() };
    }
    S.undoStack = [];
    save(PENDING_KEY, S.pending);
    changed();
  }

  function undo(bank, id) {
    delete S.pending[keyOf(bank, id)];
    save(PENDING_KEY, S.pending);
    changed();
  }

  function undoLast() {
    while (S.undoStack.length) {
      const k = S.undoStack.pop();
      if (S.pending[k]) {
        const p = S.pending[k];
        delete S.pending[k];
        save(PENDING_KEY, S.pending);
        changed();
        return p;
      }
    }
    return null;
  }

  function clearPending() {
    S.pending = {};
    S.undoStack = [];
    save(PENDING_KEY, S.pending);
    changed();
  }

  function counts() {
    const out = {};
    for (const p of Object.values(S.pending)) out[p.action] = (out[p.action] || 0) + 1;
    return out;
  }

  // ------------------------------------------------------------ draft cards (dialog and Review mode)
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
    for (let i = 0; i <= 14; i++) lines.push(`<line x1="${L + i * pw / 14}" y1="6" x2="${L + i * pw / 14}" y2="${6 + ph}" stroke="#999" stroke-width="0.6"/>`);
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

  function tableHTML(rows, blanks = false) {
    return (rows || []).length ? `<table class="data">${rows.map((r, i) =>
      `<tr>${r.map((c) => (i ? `<td>${esc(c) || (blanks ? "<i>…</i>" : "")}</td>` : `<th>${esc(c)}</th>`)).join("")}</tr>`).join("")}</table>` : "";
  }

  function structuredHTML(d) {
    const table = (d.table || []).length ? `${tableHTML(d.table, true)}<p class="muted small">Table 1</p>` : "";
    const total = d.parts.reduce((a, p) => a + (p.marks || 0), 0);
    const names = isTheory(d.bank) ? TYPES() : SKILLS();
    return `<p class="draft-stem">${esc(d.context)}</p>${table}
      ${(d.figures || []).map((f, i) => figureSVG(f, i + 1, d.fig_svg?.[i])).join("")}
      <ol class="draft-parts">${d.parts.map((p) => `<li><b>${esc(p.label)}</b> ${esc(p.text)}
        ${p.answer === "value" ? `<span class="muted">${esc(p.prefix)} …… ${esc(p.unit)}</span>` : ""}
        <span class="muted small">(${esc(ANSWER_SPACE[p.answer] || p.answer)})</span> <b>[${p.marks}]</b>
        <ul class="draft-ms">${(p.mark_points || []).map((m) => `<li>${esc(m)}</li>`).join("")}</ul></li>`).join("")}</ol>
      <p class="draft-explain"><b>Total ${total} marks.</b> ${isTheory(d.bank) ? "Types" : "Skills"}: ${esc((d.skills || []).map((k) => names[k] || k).join(", "))}</p>`;
  }

  // The question itself, as text: drafts have no picture until a teacher approves them.
  function draftBodyHTML(d) {
    const concerns = (d.review_concerns || []).length ? `<div class="draft-concerns"><b>The AI reviewer had concerns about this question.</b>
        Check them before approving (edit or reject if they are right):<ul>${d.review_concerns.map((c, i) =>
        `<li>${esc(c)}${(d.review_concerns_completed || []).includes(i)
          ? ` <span class="muted small">(the reviewer's comment was cut off when saved; its ending was completed by AI)</span>` : ""}</li>`).join("")}</ul></div>` : "";
    const body = d.parts ? structuredHTML(d) : `<p class="draft-stem">${esc(d.stem)}</p>${tableHTML(d.table)}
      <ol class="draft-opts" type="A">${d.options.map((o, i) =>
        `<li class="${"ABCD"[i] === d.answer ? "right" : ""}">${esc(o)}</li>`).join("")}</ol>
      <p class="draft-explain"><b>Explanation:</b> ${esc(d.explanation)}</p>`;
    return body + concerns +
      (d.working ? `<p class="draft-explain muted small">Working checked by code: <code>${esc(d.working)}</code></p>` : "");
  }

  function draftMeta(d) {
    return [d.review_concerns?.length ? "⚠ reviewer concerns" : "", d.section, (d.subpoints || []).join(", "),
      d.parts ? "" : d.level === "core" ? "Core" : "Extended", DIFF[d.difficulty] || "", d.engine,
      String(d.created || "").slice(0, 10)].filter(Boolean).map(esc).join(" · ");
  }

  function decisionHTML(p) {
    if (!p) return "";
    const a = ACTION[p.action] || { done: p.action, cls: "" };
    return `<p class="decision ${a.cls}">${p.problem ? `<strong>Not saved: ${esc(p.problem)}.</strong> ` : ""}Will be ${a.done}${p.edit ? " with your edits" : ""}${p.reason ? `: ${esc(p.reason)}` : ""}
      <button class="link" data-undo="${esc(keyOf(p.bank, p.id))}">Undo</button></p>`;
  }

  function draftButtons(d) {
    const k = esc(keyOf(d.bank, d.id));
    return `<button class="primary" data-act="approve" data-key="${k}" title="Release to students (R)">Release</button>
      <button class="reserve-btn" data-act="reserve" data-key="${k}" title="Reserve for staff only (S)">Reserve</button>
      <button data-act="reject" data-key="${k}" title="Reject (X)">Reject…</button>
      <button data-act="edit" data-key="${k}" title="Edit (E)">Edit</button>`;
  }

  function editStructuredHTML(d, e) {
    const parts = d.parts.map((p, i) => ({ ...p, ...(e.parts?.[i] || {}) }));
    return `<label class="field"><span>Opening text</span><textarea data-e="context" rows="5">${esc(e.context ?? d.context)}</textarea></label>
      ${parts.map((p, i) => `<fieldset><legend>Part ${esc(p.label)}</legend>
        <label class="field"><span>Question</span><textarea data-part-text="${i}" rows="2">${esc(p.text)}</textarea></label>
        <label class="field"><span>Mark points (one per line: one line = one mark)</span>
          <textarea data-part-ms="${i}" rows="${Math.max(2, p.mark_points.length + 1)}">${esc(p.mark_points.join("\n"))}</textarea></label>
      </fieldset>`).join("")}
      <p class="muted small">Table 1, graphs and answer spaces can't be edited here; reject the question if they are wrong.</p>`;
  }

  function editMCQHTML(d, e) {
    return `<label class="field"><span>Question</span><textarea data-e="stem" rows="3">${esc(e.stem ?? d.stem)}</textarea></label>
      ${(e.options || d.options).map((o, i) => `<label class="field inline"><span>${"ABCD"[i]}</span>
        <input type="text" data-opt="${i}" value="${esc(o)}"></label>`).join("")}
      <label class="field inline"><span>Correct answer</span><select data-e="answer">${["A", "B", "C", "D"].map((x) =>
        `<option${x === (e.answer || d.answer) ? " selected" : ""}>${x}</option>`).join("")}</select></label>
      <label class="field"><span>Explanation</span><textarea data-e="explanation" rows="3">${esc(e.explanation ?? d.explanation)}</textarea></label>
      <p class="muted small">Tables can't be edited here; reject the question if its table is wrong.</p>`;
  }

  function editFormHTML(d) {
    const e = S.pending[keyOf(d.bank, d.id)]?.edit || {};
    return `<form class="draft editing" data-form="edit" data-key="${esc(keyOf(d.bank, d.id))}">
      <p class="draft-meta">${esc(d.id)} · editing</p>
      ${d.parts ? editStructuredHTML(d, e) : editMCQHTML(d, e)}
      <div class="draft-actions"><button class="primary" type="submit" data-then="approve">Release with edits</button>
        <button type="submit" class="reserve-btn" data-then="reserve">Reserve with edits</button>
        <button type="button" data-cancel-edit>Cancel</button></div>
    </form>`;
  }

  // Read an edit form: {edit} (only what changed) or {error}.
  function readEdit(form, d) {
    const val = (k) => form.querySelector(`[data-e="${k}"]`).value.trim();
    const edit = {};
    if (d.parts) {
      const context = val("context");
      if (!context) return { error: "The opening text is empty." };
      if (context !== d.context) edit.context = context;
      const parts = d.parts.map((p, i) => {
        const text = form.querySelector(`[data-part-text="${i}"]`).value.trim();
        const ms = form.querySelector(`[data-part-ms="${i}"]`).value.split("\n").map((x) => x.trim()).filter(Boolean);
        return { text, mark_points: ms, marks: ms.length };
      });
      const bad = parts.findIndex((p) => !p.text || !p.mark_points.length);
      if (bad >= 0) return { error: `Part ${d.parts[bad].label} needs its question and at least one mark point.` };
      if (parts.some((p, i) => p.text !== d.parts[i].text || JSON.stringify(p.mark_points) !== JSON.stringify(d.parts[i].mark_points))) {
        edit.parts = parts;
      }
      return { edit };
    }
    const all = { stem: val("stem"), answer: val("answer"), explanation: val("explanation"),
      options: [...form.querySelectorAll("[data-opt]")].map((i) => i.value.trim()) };
    if (!all.stem || all.options.some((o) => !o)) return { error: "The question and all four options need text." };
    for (const k of Object.keys(all)) if (JSON.stringify(all[k]) !== JSON.stringify(d[k])) edit[k] = all[k];
    return { edit };
  }

  function findDraft(k) {
    const i = k.indexOf("/");
    const bank = k.slice(0, i), id = k.slice(i + 1);
    return ((S.store?.banks?.[bank]?.drafts) || []).find((d) => d.id === id);
  }

  // Ask for a reason (reject, hide, delete); null if the teacher cancelled.
  function askReason(action) {
    const q = { reject: "Why reject it? (Optional, but it helps: the AI is told to avoid this next time.)",
      hide: "Why hide it from students? (Optional: the AI is told to avoid this next time.)",
      remove: "Why delete it? (Optional: the AI is told to avoid this next time.)" }[action];
    if (!q) return {};
    const reason = prompt(q, "");
    if (reason === null) return null;
    return reason.trim() ? { reason: reason.trim() } : {};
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
          <button data-view="released">Approved questions</button>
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
      // Switch at once; then, if the copy is a minute old, look for new drafts (which redraws only if something changed).
      render();
      if (S.view !== "generate" && Vault.unlocked && Date.now() - S.loaded > 60 * 1000) reload();
    });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !d.hidden) close(); });
    $("#staff-body").addEventListener("click", onClick);
    $("#staff-body").addEventListener("submit", onSubmit);
    $("#staff-body").addEventListener("change", onChange);
  }

  async function open(view) {
    if (!$("#staff")) build();
    if (view) S.view = view;
    $("#staff").hidden = false;
    document.body.classList.add("no-scroll");
    if (!Vault.unlocked) {
      try { await Vault.resume(); } catch (e) { setStatus(e.message, "bad"); }
    }
    if (Vault.unlocked) await refresh();      // every time, so drafts written since the last visit show
    render();
  }

  function close() {
    $("#staff").hidden = true;
    document.body.classList.remove("no-scroll");
  }

  function renderStatus() {
    if (!$("#staff")) return;
    const { text, kind, progress } = S.status;
    $("#staff-progress").hidden = progress === null;
    if (progress !== null) { $("#staff-bar").value = progress; $("#staff-progress-text").textContent = text; }
    const m = $("#staff-msg");
    m.hidden = !text || progress !== null;
    m.className = `staff-msg ${kind}`;
    m.textContent = text || "";
  }

  // ------------------------------------------------------------ views
  function render() {
    if (!$("#staff")) return;
    const body = $("#staff-body");
    const unlocked = Vault.unlocked;
    $("#staff-tabs").hidden = !unlocked;
    $("#staff-logout").hidden = !unlocked;
    renderStatus();
    if (!unlocked) { body.innerHTML = loginHTML(); $("#staff-password")?.focus(); return; }
    $("#staff-draft-count").textContent = S.banks.reduce((a, b) => a + draftsOf(b.key).length, 0).toLocaleString();
    document.querySelectorAll("#staff-tabs [data-view]").forEach((b) =>
      b.classList.toggle("active", b.dataset.view === S.view));
    if (S.view === "generate") renderGenerate();
    else if (S.view === "drafts") renderDrafts();
    else renderReleased();
  }

  function loginHTML() {
    if (!Vault.supported) return `<p>This browser can't open the staff tools (no Web Crypto or compression support). Try an up-to-date browser.</p>`;
    return `<form class="staff-login" data-form="login">
      <p>These tools are for teachers. Enter the staff password to generate and review AI-written questions and
        to see reserved (staff-only) questions on the main page.</p>
      <label class="field"><span>Staff password</span>
        <input type="password" id="staff-password" autocomplete="current-password" required></label>
      <label class="check"><input type="checkbox" id="staff-remember"> Remember on this device</label>
      <p class="muted small">Only tick this on your own computer, never on a shared or student one: anyone using it
        would see reserved questions. Use <b>Log out</b> to switch staff mode off.</p>
      <button class="primary" type="submit">Unlock</button>
    </form>`;
  }

  function bankSelect(id) {
    return `<label class="field"><span>Question bank</span><select id="${id}">${S.banks.map((b) =>
      `<option value="${b.key}"${b.key === S.bankKey ? " selected" : ""}>${esc(b.subject.name)} ${esc(b.label)}</option>`).join("")}</select></label>`;
  }

  // Average cost per question kept, from recent runs.
  function costText(engine) {
    const runs = (S.store?.runs || []).filter((r) => r.engine === engine);
    const kept = runs.reduce((a, r) => a + (r.drafted || 0), 0);
    const usd = runs.reduce((a, r) => a + (r.usd || 0), 0);
    if (!runs.length) return engine === "claude" ? "Claude is paid per use (roughly a few US cents per question)."
      : "Gemini's free tier costs nothing (it has a daily limit).";
    if (usd === 0) return `Recent ${engine} runs cost nothing (free tier).`;
    return `Recent ${engine} runs cost about $${(usd / Math.max(kept, 1)).toFixed(3)} per question kept.`;
  }

  async function renderGenerate() {
    const body = $("#staff-body");
    if (!S.banks.length) { body.innerHTML = `<p>No question bank is ready for AI questions yet.</p>`; return; }
    const info = await bankInfo(S.bankKey);
    if (S.view !== "generate") return;          // the user switched tab while this was loading
    const structured = isStructured(S.bankKey);
    const theory = isTheory(S.bankKey);
    const skills = Object.entries(theory ? TYPES() : SKILLS()).filter(([k]) => k !== "tests");
    const today = new Date().toISOString().slice(0, 10);
    const runsToday = (S.store?.runs || []).filter((r) => String(r.date).startsWith(today)).length;
    body.innerHTML = `<form class="staff-form" data-form="generate">
      <p class="muted">Writes new ${structured ? `${theory ? "Paper 4 (theory)" : "Paper 6 (alternative to practical)"} questions and their mark schemes`
        : "multiple-choice questions"} with AI${structured ? " (graphs and grids are drawn by code, not by the AI)" : ""}. Each one is checked automatically and by a
        second AI review, then waits in the <b>Draft bank</b> until a teacher releases it to students, reserves it
        for staff, or rejects it.</p>
      ${bankSelect("g-bank")}
      <label class="field"><span>Number of questions${window.Help ? Help.icon('How many questions to ask for. Any that still fail the automatic checks after one repair attempt are dropped, so you can end up with fewer drafts than you asked for.', 'Number of questions') : ""}</span>
        <select id="g-count">${(structured ? [1, 2, 4, 6] : [4, 8, 16, 24]).map((n) =>
          `<option${n === (structured ? 2 : 8) ? " selected" : ""}>${n}</option>`).join("")}</select></label>
      <label class="field"><span>Topic${window.Help ? Help.icon("Leave it on 'Whatever the bank needs most' to let the site pick the section with the fewest questions per learning objective. Choose a topic to aim at it, then optionally tick learning objectives.", 'Topic') : ""}</span>
        <select id="g-section"><option value="">Whatever the bank needs most</option>${info.sections.map((s) =>
          `<option value="${esc(s.code)}">${esc(s.code)} ${esc(s.title)}</option>`).join("")}</select></label>
      <fieldset id="g-objectives-wrap" hidden><legend>Learning objectives (optional)</legend><div id="g-objectives"></div></fieldset>
      ${structured ? `<fieldset><legend>${theory ? "Question types" : "Practical skills"} to include (optional)</legend>${skills.map(([k, label]) =>
        `<label class="check"><input type="checkbox" value="${esc(k)}" data-skill> <span>${esc(label)}</span></label>`).join("")}</fieldset>` : ""}
      <div class="row">
        <label class="field"${structured ? " hidden" : ""}><span>Tier</span><select id="g-level">
          <option value="">Mixed</option><option value="core">Core only</option><option value="extended">Extended</option></select></label>
        <label class="field"><span>Difficulty${window.Help ? Help.icon('Mixed gives a spread of easier, standard and harder questions. Choose one level to fill a gap, for example more harder questions for top sets.', 'Difficulty') : ""}</span><select id="g-diff">
          <option value="">Mixed</option><option value="1">Easier</option><option value="2">Standard</option><option value="3">Harder</option></select></label>
        <label class="field"><span>AI${window.Help ? Help.icon("Gemini is free but has a daily limit. Claude is paid per use: roughly a few US cents per question, charged to the Claude API key set up for this site. Every draft still needs a teacher's approval either way.", 'Which AI') : ""}</span><select id="g-engine">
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

  function trayHTML() {
    const n = pendingList().length;
    const at = S.loaded ? new Date(S.loaded).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "";
    const c = counts();
    const parts = Object.entries(c).map(([a, k]) => `${k} to ${(ACTION[a]?.verb || a).toLowerCase()}`);
    return `<div class="staff-tray"><span>${n ? `${parts.join(", ")}.` : "Make your decisions, then send them."}</span>
      <button class="primary" id="send-decisions"${n && !S.watching ? "" : " disabled"}>Send decisions</button></div>
      <p class="muted small staff-checked">Last checked ${esc(at)}
        <button class="link" id="check-drafts"${S.reloading ? " disabled" : ""}>${S.reloading ? "Checking…" : "Check for new drafts"}</button></p>`;
  }

  // Draft bank: a summary per bank. Drafts are reviewed on the main page, with its filters.
  function renderDrafts() {
    const rows = S.banks.map((b) => {
      const ds = draftsOf(b.key);
      const decided = ds.filter((d) => S.pending[keyOf(b.key, d.id)]).length;
      const flagged = ds.filter((d) => d.review_concerns?.length).length;
      return `<tr><th scope="row">${esc(b.subject.name)} ${esc(b.label)}</th><td>${ds.length.toLocaleString()}</td>
        <td>${decided.toLocaleString()}</td><td>${flagged.toLocaleString()}</td>
        <td>${ds.length ? `<button class="primary small" data-review="${b.key}">Review on the main page</button>` : ""}</td></tr>`;
    }).join("");
    $("#staff-body").innerHTML = trayHTML() + `<div class="staff-form">
      <p>Drafts are reviewed on the main page in <b>Review mode</b>, where the usual filters (topic, learning objective,
        difficulty, question type…) narrow them down. Each draft can be <b>released</b> to students, <b>reserved</b> for
        staff only (for unseen tests), or <b>rejected</b>.</p>
      <table class="staff-summary"><thead><tr><th>Bank</th><th>Waiting</th><th>Decided, not sent</th><th>Reviewer concerns</th><th></th></tr></thead>
        <tbody>${rows}</tbody></table>
      <p class="muted small">Keyboard shortcuts in Review mode: <kbd>R</kbd> release, <kbd>S</kbd> reserve, <kbd>X</kbd> reject,
        <kbd>E</kbd> edit, <kbd>U</kbd> undo, <kbd>J</kbd>/<kbd>K</kbd> or arrow keys to move.</p></div>`;
  }

  function imagesHTML(q) {
    const imgs = q.pages ? [...q.pages, ...(q.ms || [])] : [q];
    return imgs.map((pg) => (pg.image.endsWith(".enc")
      ? `<img data-enc="${esc(pg.image)}" alt="" style="max-width:${pg.w_mm * 4}px">`
      : `<img src="${esc(pg.image)}" alt="" style="max-width:${pg.w_mm * 4}px">`)).join("");
  }

  function approvedHTML(q, buttons) {
    const p = S.pending[keyOf(S.bankKey, q.id)];
    const state = { live: "on the site for students", reserved: "<b>reserved for staff</b>", hidden: "<b>hidden from students</b>" }[q.status] || esc(q.status);
    return `<article class="draft${q.status === "hidden" ? " hidden-q" : ""}${p ? " decided" : ""}" data-id="${esc(q.id)}">
      <p class="draft-meta">${esc(q.id)} · ${esc(q.section)} · ${state} · approved ${esc(String(q.approved || "").slice(0, 10))}</p>
      ${imagesHTML(q)}
      ${q.pages ? "" : `<p class="draft-explain"><b>Answer ${esc(q.answer)}.</b> ${esc(q.explanation)}</p>`}
      ${decisionHTML(p ? { ...p, bank: S.bankKey, id: q.id } : null)}
      <div class="draft-actions"${p ? " hidden" : ""}>${buttons.map(([a, label]) =>
        `<button data-act="${a}" data-key="${esc(keyOf(S.bankKey, q.id))}">${label}</button>`).join("")}</div>
    </article>`;
  }

  async function renderReleased() {
    const body = $("#staff-body");
    body.innerHTML = `${trayHTML()}<div class="staff-form">${bankSelect("r-bank")}
      <p class="muted small">Released questions are on the site for students. Reserved questions are kept encrypted for
        staff (Staff mode, filter <b>Question pool</b>). Hidden questions are kept encrypted and shown to nobody. Releasing
        a reserved question can't be undone: once a question has been public it stays in the repository's history.</p></div>
      <div id="r-list"><p class="muted">Loading…</p></div>`;
    const info = await bankInfo(S.bankKey);
    if (S.view !== "released") return;          // the user switched tab while this was loading
    const live = [...info.released].reverse();
    const reserved = info.private.filter((q) => q.status === "reserved").reverse();
    const hidden = info.private.filter((q) => q.status === "hidden").reverse();
    const section = (title, qs, buttons, none) => `<h3>${title} <span class="muted">(${qs.length})</span></h3>` +
      (qs.length ? qs.map((q) => approvedHTML(q, buttons)).join("") : `<p class="muted">${none}</p>`);
    $("#r-list").innerHTML =
      section("Reserved for staff", reserved, [["release", "Release to students…"], ["remove", "Delete…"]], "No reserved questions in this bank.") +
      section("Released to students", live, [["hide", "Hide from students…"]], "No AI-written questions have been released in this bank yet.") +
      section("Hidden", hidden, [["restore", "Show to students again"], ["remove", "Delete…"]], "No hidden questions in this bank.");
    hydrate($("#r-list"));
  }

  // Decrypt the images of private questions into blob: URLs.
  function hydrate(root) {
    root.querySelectorAll("img[data-enc]:not([src])").forEach((img) => {
      Vault.imageURL(img.dataset.enc).then((u) => { img.src = u; }).catch(() => { img.alt = "Image could not be opened"; });
    });
  }

  // ------------------------------------------------------------ dialog events
  async function onSubmit(e) {
    e.preventDefault();
    const form = e.target.closest("[data-form]");
    if (form.dataset.form === "login") {
      const btn = form.querySelector("button");
      btn.disabled = true;
      const fromLanding = !document.getElementById("landing")?.hidden;   // opened from the Students / Staff screen
      try {
        const ok = await Vault.unlock($("#staff-password").value, $("#staff-remember").checked);
        if (!ok) { setStatus("That password is not right.", "bad"); btn.disabled = false; return; }
        setStatus("");
        if (fromLanding) { close(); refresh().then(render).catch(() => {}); return; }   // straight to the question bank
        await refresh();
        render();
      } catch (err) { setStatus(err.message, "bad"); btn.disabled = false; }
    } else if (form.dataset.form === "generate") {
      generate();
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
    if (t.dataset.review) { close(); window.QBank?.startReview(t.dataset.review); }
    else if (t.dataset.act) {
      const [bank, id] = [t.dataset.key.slice(0, t.dataset.key.indexOf("/")), t.dataset.key.slice(t.dataset.key.indexOf("/") + 1)];
      const action = t.dataset.act;
      if (action === "release" && !confirm("Release this question to students? This can't be undone: once it has been public it stays in the repository's history, so it can never be an unseen question again.")) return;
      const extra = askReason(action);
      if (extra !== null) decide(bank, id, action, extra);
    } else if (t.dataset.undo) {
      const k = t.dataset.undo;
      delete S.pending[k];
      save(PENDING_KEY, S.pending);
      changed();
    } else if (t.id === "send-decisions") send();
    else if (t.id === "check-drafts") reload();
  }

  // ------------------------------------------------------------ GitHub
  async function github(path, opts = {}) {
    const r = await fetch(`https://api.github.com/repos/${Vault.repo}/${path}`, {
      ...opts,
      headers: { Authorization: `Bearer ${Vault.token}`, Accept: "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", ...(opts.headers || {}) },
    });
    if (r.status === 403 && r.headers.get("x-ratelimit-remaining") === "0") {
      const reset = new Date(+r.headers.get("x-ratelimit-reset") * 1000);
      throw Object.assign(new Error(`GitHub's hourly limit for the staff tools is used up; it resets at ${reset.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}.`), { limit: reset });
    }
    if (r.status === 401 || r.status === 403) {
      throw new Error("GitHub refused the request: the site's token may have expired. Ask the site administrator to renew the GEN_DISPATCH_TOKEN secret and run \"0. Set up staff tools\".");
    }
    if (!r.ok) throw new Error(`GitHub could not do that (error ${r.status}).`);
    return r.status === 204 ? null : r.json();
  }

  const newTicket = () => Array.from(crypto.getRandomValues(new Uint8Array(4)), (b) => b.toString(16).padStart(2, "0")).join("");

  async function dispatch(workflow, request, ticket, inputs = {}) {
    await github(`actions/workflows/${workflow}/dispatches`, {
      method: "POST", body: JSON.stringify({ ref: Vault.ref, inputs: { request, ticket, ...inputs } }),
    });
  }

  // Send a sealed request to a staff workflow and return its ticket (used by the AI paper builder).
  async function sendJob(workflow, payload) {
    if (!Vault.unlocked) throw new Error("Staff mode is locked, so the request can't be sent.");
    const ticket = newTicket();
    const sealed = await Vault.seal({ ...payload, ticket, sent: Date.now() });
    if (sealed.length > MAX_REQUEST) throw new Error("This request is too large to send.");
    await dispatch(workflow, sealed, ticket);
    return ticket;
  }

  async function generate() {
    const objectives = [...document.querySelectorAll("[data-obj]:checked")].map((b) => b.value);
    const payload = {
      kind: "generate", bank: $("#g-bank").value, count: +$("#g-count").value, section: $("#g-section").value,
      subpoints: objectives, level: $("#g-level").value, difficulty: $("#g-diff").value,
      skills: [...document.querySelectorAll("[data-skill]:checked")].map((b) => b.value), sent: Date.now(),
    };
    const engine = $("#g-engine").value;
    const since = Date.now();
    const ticket = newTicket();
    $("#g-go").disabled = true;
    try {
      setStatus("Sending the request…", "", 3);
      await dispatch("generate.yml", await Vault.seal(payload), ticket, { engine });
      const batches = Math.ceil(payload.count / (isStructured(payload.bank) ? 2 : 8));
      watch({ kind: "generate", workflow: "generate.yml", tickets: [ticket], since, bank: payload.bank,
              what: `${payload.count} questions`, seconds: batches * SECONDS_PER_BATCH });
    } catch (err) {
      setStatus(err.message, "bad");
      $("#g-go").disabled = false;
    }
  }

  // A teacher exported a test containing reserved questions and said when it will be used and, optionally, when
  // its reserved questions should go to students (YYYY-MM-DD). Sent at once, not queued in the Decisions panel:
  // workflow 5 records the dates (a release date that has already come releases the question straight away) and
  // workflow 7 releases the rest each morning. items: [{bank, id}].
  async function schedule(items, use, release) {
    if (!Vault.unlocked) throw new Error("Staff mode is locked, so the dates can't be sent.");
    const decisions = items.map((i) => ({ bank: i.bank, id: i.id, action: "schedule", use, release: release || null }));
    const sealed = await Vault.seal({ kind: "review", sent: Date.now(), groups: [], decisions });
    if (sealed.length > MAX_REQUEST) throw new Error("This test has too many reserved questions to send at once.");
    await dispatch("review.yml", sealed, newTicket());
  }

  // Decisions as compact requests: those with no reason or edit are grouped by bank and action. A request that
  // is too long for GitHub's limit on workflow inputs is split in two, and so on.
  function toRequest(items) {
    const groups = {}, decisions = [];
    for (const p of items) {
      if (p.reason || p.edit) decisions.push({ bank: p.bank, id: p.id, action: p.action,
        ...(p.reason ? { reason: p.reason } : {}), ...(p.edit ? { edit: p.edit } : {}) });
      else (groups[`${p.bank} ${p.action}`] ||= { bank: p.bank, action: p.action, ids: [] }).ids.push(p.id);
    }
    return { kind: "review", sent: Date.now(), groups: Object.values(groups), decisions };
  }

  async function sealChunks(items) {
    const sealed = await Vault.seal(toRequest(items));
    if (sealed.length <= MAX_REQUEST || items.length === 1) return [{ items, sealed }];
    const half = Math.ceil(items.length / 2);
    return [...await sealChunks(items.slice(0, half)), ...await sealChunks(items.slice(half))];
  }

  async function send() {
    const items = pendingList();
    if (!items.length || S.watching) return;
    const since = Date.now();
    const tickets = [], sizes = {};
    try {
      setStatus("Sending your decisions…", "", 3);
      const chunks = await sealChunks(items);
      for (const c of chunks) {
        const ticket = newTicket();
        await dispatch("review.yml", c.sealed, ticket);
        tickets.push(ticket);
        sizes[ticket] = c.items.length;
        save(MINE_KEY, [...load(MINE_KEY, []), ticket].slice(-100));
        for (const p of c.items) {
          S.sent[keyOf(p.bank, p.id)] = { ...p, ticket, sentAt: since };
          delete S.pending[keyOf(p.bank, p.id)];
        }
        save(PENDING_KEY, S.pending);
        save(SENT_KEY, S.sent);
      }
      S.undoStack = [];
      changed();
      watch({ kind: "review", workflow: "review.yml", tickets, sizes, since, what: "your decisions", seconds: 60 + 20 * chunks.length });
    } catch (err) {
      setStatus(err.message + (tickets.length ? " Some decisions were sent; the rest are still waiting to be sent." : ""), "bad");
      if (tickets.length) watch({ kind: "review", workflow: "review.yml", tickets, sizes, since, what: "your decisions", seconds: 90 });
      changed();
    }
  }

  async function runsFor(w) {
    const after = new Date(w.since - 2 * 60 * 1000).toISOString().slice(0, 19) + "Z";
    const data = await github(`actions/workflows/${w.workflow}/runs?event=workflow_dispatch&per_page=100&created=%3E%3D${after}`);
    const runs = data?.workflow_runs || [];
    return w.tickets.map((t) => runs.find((r) => String(r.display_title || r.name || "").includes(t)) || null);
  }

  // Only one open tab asks GitHub about the jobs; the others show its status (shared through localStorage).
  function amWatcher() {
    const now = Date.now(), cur = load(WATCHER_KEY, null);
    if (cur && cur.tab !== TAB && now - cur.at < 3 * POLL_MS) return false;
    save(WATCHER_KEY, { tab: TAB, at: now });
    return true;
  }
  function stopWatching() {
    if (load(WATCHER_KEY, null)?.tab === TAB) { try { localStorage.removeItem(WATCHER_KEY); } catch { /* ignore */ } }
  }

  // Follow the jobs until they finish. A decisions job that succeeded has saved (sync.py pushes before it ends),
  // so its decisions count as saved straight away; settle() reports colleagues' clashes once the site shows the
  // job's receipt. A generate job is followed until its drafts show on the site.
  function watch(w) {
    S.watching = true;
    save(WATCH_KEY, w);
    changed();
    const finish = (text, kind) => {
      S.watching = false;
      save(WATCH_KEY, null);
      stopWatching();
      setStatus(text, kind);
      changed();
    };
    const again = (ms = POLL_MS) => {
      if (Date.now() - w.since > WATCH_LIMIT) {
        if (w.kind === "review") returnUnconfirmed(Object.keys(S.sent).filter((k) => w.tickets.includes(S.sent[k].ticket) && !S.sent[k].saved));
        return finish("Still not finished after an hour: check the repository's Actions tab. Any decisions not yet applied are back in your list.", "bad");
      }
      setTimeout(tick, ms);
    };
    const tick = async () => {
      if (document.hidden) return again(5000);         // no requests while the tab is in the background
      if (!load(WATCH_KEY, null)) {                     // another tab finished following these jobs
        S.watching = false;
        changed();
        return;
      }
      if (!amWatcher()) return again();                 // another tab is asking GitHub; its status shows here too
      try {
        if (!w.jobsDone) {
          const runs = await runsFor(w);
          const waiting = runs.filter((r) => !r || r.status !== "completed");
          if (waiting.length) {
            const started = runs.filter((r) => r && r.status === "in_progress");
            if (!started.length) setStatus(`Waiting for GitHub to start ${runs.length > 1 ? "the jobs" : "the job"}…`, "", 6);
            else {
              const t0 = Math.min(...started.map((r) => new Date(r.run_started_at || r.created_at).getTime()));
              const done = Math.min((Date.now() - t0) / 1000 / w.seconds, 0.97);
              setStatus(w.kind === "generate"
                ? `Writing and checking ${w.what}… (usually ${Math.ceil(w.seconds / 60)}–${Math.ceil(w.seconds / 30)} minutes)`
                : `Saving ${w.what}…${runs.length > 1 ? ` (${runs.length - waiting.length} of ${runs.length} jobs done)` : ""}`, "", 10 + 60 * done);
            }
            return again();
          }
          const failed = w.tickets.filter((t, i) => runs[i].conclusion !== "success");
          w.failed = failed;
          w.jobsDone = Date.now();
          save(WATCH_KEY, w);
          if (w.kind === "review" && failed.length) {
            returnUnconfirmed(Object.keys(S.sent).filter((k) => failed.includes(S.sent[k].ticket)));
            if (failed.length === w.tickets.length) {
              return finish("The job stopped with a problem, so your decisions are back in your list: send them again. If it happens again, open the repository's Actions tab to see why.", "bad");
            }
          }
          if (w.kind === "generate" && failed.length) {
            return finish("The job stopped with a problem. Open the repository's Actions tab to see why, or try again.", "bad");
          }
          if (w.kind === "review") {
            const now = Date.now();
            let n = 0;
            for (const p of Object.values(S.sent)) {
              if (w.tickets.includes(p.ticket) && !failed.includes(p.ticket)) { p.saved = now; n++; }
            }
            if (w.sizes) n = w.tickets.filter((t) => !failed.includes(t)).reduce((a, t) => a + (w.sizes[t] || 0), 0);
            save(SENT_KEY, S.sent);
            finish(`Saved: ${n} decision${n === 1 ? "" : "s"}. ${n === 1 ? "It shows" : "They show"} on the site in a minute or two.` +
              (failed.length ? " Some could not be saved and are back in your list: send them again." : ""), failed.length ? "" : "good");
            reload();                                    // the receipt may already be published
            return;
          }
        }
        // The job has saved; the site republishes a minute or two later. Read the published files (no GitHub
        // API requests) until the result shows.
        setStatus("Publishing the update to the site…", "", 85);
        await refresh();
        if (w.kind === "generate") {
          const arrived = (S.store?.runs || []).some((r) => r.bank === w.bank && new Date(r.date).getTime() >= w.since - 60000);
          if (arrived) return finish("Finished. New drafts are in the Draft bank (if none appear, the AI's questions didn't pass the checks: try again).", "good");
        }
        if (Date.now() - w.jobsDone > PUBLISH_LIMIT) {
          return finish("The site hasn't shown the new drafts yet: check the Draft bank again in a few minutes.", "bad");
        }
        return again();
      } catch (err) {
        if (err.limit) { setStatus(err.message, "bad", null); return again(Math.max(POLL_MS, err.limit - Date.now() + 5000)); }
        return again();                                  // network blip: keep trying
      }
    };
    tick();
  }

  function returnUnconfirmed(keys) {
    for (const k of keys) {
      const p = S.sent[k];
      if (!p) continue;
      const { ticket, sentAt, ...rest } = p;
      S.pending[k] = rest;
      delete S.sent[k];
    }
    save(PENDING_KEY, S.pending);
    save(SENT_KEY, S.sent);
  }

  // ------------------------------------------------------------ start
  function resumeWatch() {
    const w = load(WATCH_KEY, null);
    if (w && Vault.unlocked && !S.watching && Date.now() - w.since < WATCH_LIMIT) watch(w);
  }

  // Another tab changed the decisions or the status: pick up its changes (otherwise each tab would overwrite the
  // other's decisions when it next saved).
  window.addEventListener("storage", (e) => {
    if (e.key === PENDING_KEY || e.key === SENT_KEY) {
      S.pending = load(PENDING_KEY, {});
      S.sent = load(SENT_KEY, {});
      changed();
    } else if (e.key === STATUS_KEY) {
      const st = load(STATUS_KEY, null);
      if (st) setStatus(st.text, st.kind, st.progress, false);
    } else if (e.key === WATCH_KEY && e.newValue && !S.watching && Vault.unlocked) resumeWatch();
  });

  // In Review mode, look at the published site now and then, so colleagues' decisions disappear from the list and
  // receipts for this browser's saves are read. Only the small meta file is downloaded when nothing changed.
  setInterval(() => {
    if (!Vault.unlocked || document.hidden || S.reloading || S.editing) return;
    const reviewing = document.body.classList.contains("reviewing");
    const unsettled = Object.values(S.sent).some((p) => p.saved);
    if ((reviewing || unsettled) && Date.now() - (S.checked || 0) >= CHECK_MS - 1000) reload();
  }, 10 * 1000);

  // Leaving the page with decisions not yet sent: the browser asks "Leave site?". They are kept anyway, but on this
  // device only.
  window.addEventListener("beforeunload", (e) => {
    if (Vault.unlocked && Object.keys(S.pending).length) { e.preventDefault(); e.returnValue = ""; }
  });

  window.addEventListener("staffchange", (e) => {
    if (e.detail?.unlocked) resumeWatch();
    else { S.store = null; changed(); }
  });

  document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("open-staff")?.addEventListener("click", () => open());
  });
  if (document.readyState !== "loading") document.getElementById("open-staff")?.addEventListener("click", () => open());

  window.Staff = {
    open, ready, reload, sendJob, decide, decideMany, undo, undoLast, clearPending, send, schedule, counts, findDraft, readEdit,
    draftBodyHTML, draftMeta, draftButtons, decisionHTML, editFormHTML, askReason, hydrate, keyOf,
    ACTION, DRAFT_ACTIONS,
    get drafts() { return draftsOf; },
    get store() { return S.store; },
    get loadedAt() { return S.loaded; },
    get reloading() { return S.reloading; },
    get watching() { return S.watching; },
    get status() { return S.status; },
    get pending() { return S.pending; },
    pendingFor: (bank, id) => S.pending[keyOf(bank, id)],
    pendingList,
    sentFor: (bank, id) => S.sent[keyOf(bank, id)],
    get editing() { return S.editing; },
    set editing(k) { S.editing = k; },
    decisionsSinceUndo: () => S.undoStack.length,
    activity,
  };
  if (Vault.unlocked) resumeWatch();
})();
