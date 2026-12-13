/* The review queue (staff only): the stored AI-written and template variants that no teacher has looked at yet, riskiest first,
   one at a time, with the original question beside the rewritten one and its mark scheme. "Approve" and "Retire" are saved in the
   variant bank (the same decisions the test builder sends, see altai.js sendDecisions). An approved variant is offered before
   unreviewed ones; a retired one is never offered again.

   The ordering is pure (buildQueue, reasonsOf), so tests/review_check.mjs runs it in Node. The page part is at the bottom. */
window.Review = (() => {
  "use strict";

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  /* Why a variant deserves a careful look: [{text, weight}]. The weights add up to the variant's risk. */
  function reasonsOf(v, bank) {
    const notes = (v.notes || []).join(" | ");
    const out = [];
    const add = (text, weight) => out.push({ text, weight });
    if (v.solve === "disagree") add("The blind solver disagreed with the mark scheme", 5);
    else if (v.solve === "concern") add("The blind solver got full marks but raised a concern (see the notes)", 3);
    else if (v.solve === "uncertain") add("The blind solver could not be trusted on this question (it lost marks on the original too)", 3);
    if (Array.isArray(v.score) && v.score[0] < v.score[1]) add(`The blind solver scored ${v.score[0]} out of ${v.score[1]}`, 4);
    if (/false alarm/.test(notes)) add("A reviewer's concern about the mark scheme was overruled by the final check", 4);
    else if (/corrected in a final check/.test(notes)) add("The mark scheme was corrected in a final check", 2);
    if (/skills or steps differ/.test(notes)) add("The skills or steps differ from the original", 3);
    if (/judged (easier|harder)/.test(notes)) add("Judged easier or harder than the original", 3);
    if (/parametric:/.test(notes)) add("Made by a template (answers computed by code): check the wording reads naturally", 1);
    if (String(bank).startsWith("biology")) add("Biology has the weakest automatic checking", 2);
    return out;
  }

  const unreviewed = (v) => !v.status || v.status === "unreviewed";

  /* books: {bank: {questions: {qid: {variants: [...]}}}}. Returns [{bank, qid, v, reasons, risk}] for every unreviewed variant, riskiest
     first (then by bank and question). Variants whose question has changed since (base no longer matches) are left out when `bases`
     ({bank: {qid: fingerprint}}) is given. */
  function buildQueue(books, bases = null) {
    const out = [];
    for (const [bank, book] of Object.entries(books || {})) {
      for (const [qid, rec] of Object.entries((book && book.questions) || {})) {
        for (const v of rec.variants || []) {
          if (!unreviewed(v) || !v.structured) continue;
          const current = bases && bases[bank] && bases[bank][qid];
          if (current && v.base !== current) continue;
          const reasons = reasonsOf(v, bank);
          out.push({ bank, qid, v, reasons, risk: reasons.reduce((a, r) => a + r.weight, 0) });
        }
      }
    }
    const num = (id) => parseInt(String(id).replace(/\D+/g, ""), 10) || 0;
    return out.sort((a, b) => b.risk - a.risk || a.bank.localeCompare(b.bank) || num(a.qid) - num(b.qid) || String(a.v.id).localeCompare(String(b.v.id)));
  }

  function counts(books) {
    const c = { unreviewed: 0, approved: 0, retired: 0 };
    for (const book of Object.values(books || {})) {
      for (const rec of Object.values((book && book.questions) || {})) {
        for (const v of rec.variants || []) c[v.status === "approved" ? "approved" : v.status === "retired" ? "retired" : "unreviewed"]++;
      }
    }
    return c;
  }

  // ------------------------------------------------------------ the page (browser only)
  if (typeof document === "undefined" || !document.getElementById) return { reasonsOf, buildQueue, counts };

  const $ = (s) => document.querySelector(s);
  const st = { books: {}, orig: {}, bases: {}, queue: [], i: 0, pending: [], bank: "all", saving: false };
  const origPaths = (bank) => { const [subject, paper] = bank.split("-"); return `data/${subject}/${paper}`; };

  async function load() {
    $("#rev-body").innerHTML = `<p class="muted">Opening the variant banks…</p>`;
    st.books = {}; st.bases = {};
    for (const bank of AltAI.BANKS) {
      const book = await AltAI.readBank(bank).catch(() => null);
      if (!book) continue;
      st.books[bank] = book;
      if (!st.orig[bank]) {
        try {
          const raw = await (await fetch(`${origPaths(bank)}/questions.json`)).json();
          st.orig[bank] = Object.fromEntries((raw.questions || []).map((q) => [q.id, q]));
        } catch { st.orig[bank] = {}; }
      }
      try { st.bases[bank] = ((await (await fetch(`${origPaths(bank)}/alt_index.json`)).json()).questions) || {}; } catch { /* no index: keep everything */ }
    }
    rebuild();
  }

  function rebuild() {
    const only = st.bank === "all" ? st.books : Object.fromEntries(Object.entries(st.books).filter(([b]) => b === st.bank));
    st.queue = buildQueue(only, st.bases);
    st.i = 0;
    render();
  }

  const decided = () => st.pending.length;

  function render() {
    const body = $("#rev-body"), c = counts(st.books);
    const banks = Object.keys(st.books);
    $("#rev-summary").textContent = `${c.unreviewed} unreviewed, ${c.approved} approved, ${c.retired} retired` + (decided() ? `; ${decided()} decision${decided() === 1 ? "" : "s"} not saved yet` : "");
    $("#rev-save").disabled = !decided() || st.saving;
    $("#rev-save").textContent = st.saving ? "Saving…" : `Save decisions (${decided()})`;
    const picker = `<p class="rev-pick"><label>Bank <select id="rev-bank"><option value="all">All banks</option>${banks.map((b) =>
      `<option value="${esc(b)}"${b === st.bank ? " selected" : ""}>${esc(b)}</option>`).join("")}</select></label>
      <span class="muted small">${st.queue.length} to review, riskiest first</span></p>`;
    if (!banks.length) { body.innerHTML = `<p>No variant bank could be opened. Unlock staff mode first.</p>`; return; }
    if (st.i >= st.queue.length) {
      body.innerHTML = picker + `<p><strong>Nothing left to review${st.bank === "all" ? "" : " in this bank"}.</strong></p>`;
      wire();
      return;
    }
    const it = st.queue[st.i], q = (st.orig[it.bank] || {})[it.qid];
    const imgs = (list, enc) => (list || []).map((p) => `<img class="alt-pic" alt="" ${enc ? `data-enc="${esc(p.image)}"` : `src="${esc(p.image)}"`} loading="lazy">`).join("");
    const reasons = it.reasons.length ? `<ul class="rev-reasons">${it.reasons.map((r) => `<li>${esc(r.text)}</li>`).join("")}</ul>` : `<p class="muted small">No flags: every check passed cleanly.</p>`;
    const notes = (it.v.notes || []).length ? `<details><summary>Checker's notes (${it.v.notes.length})</summary><p class="small alt-notes">${it.v.notes.map(esc).join("<br>")}</p></details>` : "";
    const changed = (it.v.changed || []).length ? `<p class="small">Changed: ${it.v.changed.map(esc).join("; ")}</p>` : "";
    body.innerHTML = picker + `
      <p class="muted small">Variant ${st.i + 1} of ${st.queue.length} &middot; ${esc(it.bank)} question ${esc(it.qid)}${AltAI.isParametric(it.v) ? " &middot; <strong>Parametric template</strong>" : ""}</p>
      ${reasons}
      <div class="rev-grid">
        <div><p class="muted small"><b>Original</b></p><div class="alt-pics">${q ? imgs(q.pages || [{ image: q.image }], false) : "<p class='muted'>(original not found)</p>"}</div>
          <details><summary class="small">Original mark scheme</summary><div class="alt-pics">${q ? imgs(q.ms, false) : ""}</div></details></div>
        <div><p class="muted small"><b>Rewritten</b></p><div class="alt-pics">${imgs(it.v.pages, true)}</div>
          <p class="muted small"><b>Mark scheme for this version</b></p><div class="alt-pics">${imgs(it.v.ms, true)}</div></div>
      </div>
      ${changed}${notes}
      <p class="rev-actions"><button type="button" class="primary" data-act="approve">Approve (A)</button>
        <button type="button" data-act="retire">Retire (R)</button>
        <button type="button" class="ghost" data-act="skip">Skip (S)</button>
        <button type="button" class="ghost" data-act="back" ${st.i ? "" : "disabled"}>Back</button></p>`;
    body.querySelectorAll("img[data-enc]").forEach((img) => {
      Vault.imageURL(img.dataset.enc).then((u) => { img.src = u; }).catch(() => { img.alt = "Image could not be opened"; });
    });
    wire();
  }

  function wire() {
    const sel = $("#rev-bank");
    if (sel) sel.addEventListener("change", () => { st.bank = sel.value; rebuild(); });
    document.querySelectorAll("#rev-body [data-act]").forEach((b) => b.addEventListener("click", () => act(b.dataset.act)));
  }

  function act(a) {
    const it = st.queue[st.i];
    if (a === "back") { if (st.i) { st.i--; render(); } return; }
    if (!it) return;
    if (a === "approve" || a === "retire") {
      it.v.status = a === "approve" ? "approved" : "retired";
      st.pending.push({ bank: it.bank, qid: it.qid, id: it.v.id, action: a });
    }
    st.i++;
    if (st.pending.length >= 25) save();
    else render();
  }

  async function save() {
    if (!st.pending.length || st.saving) return;
    st.saving = true; render();
    const todo = st.pending.slice();
    try {
      const byBank = {};
      todo.forEach((d) => (byBank[d.bank] = byBank[d.bank] || []).push({ qid: d.qid, id: d.id, action: d.action }));
      for (const [bank, list] of Object.entries(byBank)) await AltAI.sendDecisions(bank, list);
      st.pending = st.pending.slice(todo.length);
      $("#rev-message").textContent = `Saved ${todo.length} decision${todo.length === 1 ? "" : "s"}. They reach the bank in a minute or two.`;
    } catch (e) {
      $("#rev-message").textContent = "Could not save: " + e.message + ". Your decisions are kept here; try again.";
    }
    st.saving = false;
    render();
  }

  function open() {
    $("#rev").hidden = false;
    document.body.classList.add("preview-open");
    $("#rev-message").textContent = "";
    load();
    $("#rev-close").focus();
  }

  async function close() {
    if (decided() && !st.saving) await save();
    $("#rev").hidden = true;
    document.body.classList.remove("preview-open");
  }

  function showButton() {
    const b = $("#review-variants");
    if (b) b.hidden = !(window.Vault && Vault.unlocked);
  }

  document.addEventListener("DOMContentLoaded", () => {
    const b = $("#review-variants");
    if (!b) return;
    b.addEventListener("click", open);
    $("#rev-close").addEventListener("click", close);
    $("#rev-save").addEventListener("click", save);
    document.addEventListener("keydown", (e) => {
      if ($("#rev").hidden || /^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName)) return;
      if (e.key === "Escape") close();
      else if (e.key === "a") act("approve");
      else if (e.key === "r") act("retire");
      else if (e.key === "s") act("skip");
    });
    window.addEventListener("staffchange", showButton);
    showButton();
    setTimeout(showButton, 1500);
  });

  return { reasonsOf, buildQueue, counts };
})();
