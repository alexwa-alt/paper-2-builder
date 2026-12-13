/* Make alternatives, the AI half (staff only). The pure helpers here are tested in Node (tests/altai_check.mjs); the
   functions that talk to GitHub use Vault and Staff, which only exist in the browser.

   How it works, in short:
   - The AI writes new wordings of a question ("variants") in a staff-only GitHub job (workflow 9). Each variant has already
     been checked by code and by a second, blind AI that solves it. Every variant is kept in an encrypted "variant bank"
     (site/data/staff/alternatives/<bank>.enc), so a question that was rewritten once never costs anything again.
   - This file reads the bank to see what is already stored (free), asks the job only for what is missing, and returns
     the variants for the screen to show. Nothing is printed until the teacher has accepted it.
   - A variant belongs to ONE wording of ONE question: its "base" is a fingerprint of the question text, so if the
     question's text is edited, old variants are no longer offered. */
window.AltAI = (() => {
  "use strict";

  const BANKS = ["physics-p2", "chemistry-p2", "biology-p2", "physics-p4", "physics-p6", "chemistry-p4", "chemistry-p6", "biology-p4", "biology-p6"];            // banks the job accepts (config.yaml: alternatives.banks)
  const POOL = 3;                          // the job writes at least this many at a time, so spares wait in the bank
  const USD_STRUCT = 0.07;                 // structured questions (measured about US$0.07 per variant that passes)
  const USD_EACH = 0.012;                  // rough cost of one new variant (measured: about 0.006 context, 0.017 numbers)
  const KINDS = { numbers: "New numbers", context: "New context", both: "New numbers and context" };

  /* The same fingerprint as scripts/alternatives/generate.py (SHA-1 of the trimmed pieces joined by \x1f, first 12 hex). */
  async function fingerprint(stem, options, answer) {
    const raw = [String(stem).trim(), ...options.map((o) => String(o).trim()), String(answer)].join("\x1f");
    const h = await crypto.subtle.digest("SHA-1", new TextEncoder().encode(raw));
    return [...new Uint8Array(h)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 12);
  }

  /* Which kinds the ticked boxes mean: numbers only, context only, or both together (one combined rewrite). */
  function kindsFor(numbers, context) {
    return numbers && context ? ["both"] : numbers ? ["numbers"] : context ? ["context"] : [];
  }

  /* Stored variants for one question and kind that can still be offered: same question wording, not retired; approved first,
     then the least used. Variants written by an older prompt come last. */
  function stored(book, qid, base, kind) {
    const list = (((book || {}).questions || {})[qid] || {}).variants || [];
    const rank = (v) => [isParametric(v) ? 0 : 1, v.prompt_v === currentPrompt ? 0 : 1, v.status === "approved" ? 0 : 1, (v.used || []).length];
    return list.filter((v) => v.base === base && v.kind === kind && v.status !== "retired")
      .sort((a, b) => { const x = rank(a), y = rank(b); for (let i = 0; i < 4; i++) if (x[i] !== y[i]) return x[i] - y[i]; return 0; });
  }
  let currentPrompt = 1;

  /* A variant made by code from a parametric template (every answer computed from formulas); they are offered first. */
  function isParametric(v) { return ((v.notes || [])[0] || "").startsWith("parametric:"); }

  /* Was this question already judged "can't be rewritten this way"? Returns the reason or "". */
  function notApplicable(book, qid, base, kind) {
    const na = ((((book || {}).questions || {})[qid] || {}).na || {})[kind];
    return na && na.base === base ? (na.reason || "not suitable") : "";
  }

  /* What a request would cost. rows: [{id, base}], kinds, want. Returns {have, need, usd, questions}: have = variants in the
     bank, need = new variants the job would write (it writes at least POOL at a time), questions = those that need the job. */
  function estimate(book, rows, kinds, want, structured = false) {
    let have = 0, need = 0; const questions = [];
    for (const r of rows) {
      let missing = false;
      for (const kind of kinds) {
        const got = stored(book, r.id, r.base, kind).length;
        have += Math.min(got, want);
        if (got < want && !notApplicable(book, r.id, r.base, kind)) { need += Math.max(POOL, want - got); missing = true; }
      }
      if (missing) questions.push(r.id);
    }
    return { have, need, usd: Math.round(need * (structured ? USD_STRUCT : USD_EACH) * 100) / 100, questions };
  }

  /* The variants the screen should offer for a question, version by version: Version B gets the first, C the second, ... */
  function assign(list, versions) {
    const out = {};
    for (let v = 1; v < versions; v++) if (list[v - 1]) out[v] = list[v - 1];
    return out;
  }

  /* Plain-English label for the blind solver's verdict. */
  function verdict(v) {
    switch (v.solve) {
      case "agree": return { text: "Checked: a second AI, solving it blind, got the same answer", tone: "good" };
      case "concern": return { text: "Checked: a blind solver got full marks, but raised a concern (see the notes)", tone: "warn" };
      case "uncertain": return { text: "Checked by code; the blind solver could not be trusted for this question", tone: "warn" };
      case "disagree": return { text: "The blind solver disagreed", tone: "bad" };
      default: return { text: "Checked by code", tone: "warn" };
    }
  }

  // ------------------------------------------------------------ browser only
  async function readBank(bank) {
    if (!window.Vault || !Vault.unlocked) return null;
    return Vault.altBank(bank);
  }

  /* Send the job and wait for its encrypted result. onStatus(text) is told what is happening. Resolves with the result
     ({items, usage, error?}); rejects with a readable Error. */
  /* Start one job per bank, all at once, and wait for every one. byBank: {bank: [question ids]}. Each bank's outcome is
     {bank, res} or {bank, error}, so one bank failing never hides what another finished. `run` is runJob (a stand-in in tests). */
  async function runBanks(byBank, { kind, want, regen, onStatus, signal, run = runJob }) {
    return Promise.all(Object.entries(byBank).map(async ([bank, ids]) => {
      const items = ids.map((id) => ({ id, kinds: [kind], want }));
      try {
        const res = await run({ bank, items, cache_only: false, regenerate: regen ? ids : [] }, (t) => onStatus(bank, t), { signal });
        return { bank, res };
      } catch (e) {
        return { bank, error: e.message };
      }
    }));
  }

  async function runJob(payload, onStatus, { signal } = {}) {
    onStatus("Sending the request…");
    const ticket = await Staff.sendJob("alternatives.yml", { kind: "alternatives", ...payload });
    const t0 = Date.now(), LIMIT = 25 * 60 * 1000;
    onStatus("The AI is writing and checking variants. This usually takes a few minutes; you can keep this window open.");
    await new Promise((r) => setTimeout(r, 20000));
    for (;;) {
      if (signal && signal.aborted) throw new Error("Stopped waiting. The job may still finish; its variants will be in the bank next time.");
      if (Date.now() - t0 > LIMIT) throw new Error("The job has not finished after 25 minutes. Check the repository's Actions tab; whatever it finished is kept in the bank.");
      if (!document.hidden) {
        try { const res = await Vault.altResult(ticket); if (res) return res; } catch { /* network blip: try again */ }
      }
      await new Promise((r) => setTimeout(r, 15000));
    }
  }

  /* Tell the bank what the teacher decided: [{qid, id, action: approve|retire|used, test, date}]. Fire and forget. */
  async function sendDecisions(bank, decisions) {
    if (!decisions.length) return;
    const chunks = [];
    for (let i = 0; i < decisions.length; i += 150) chunks.push(decisions.slice(i, i + 150));
    for (const c of chunks) await Staff.sendJob("alternatives.yml", { kind: "alt-decide", bank, decisions: c });
  }

  /* A request for many questions is quicker as a few jobs side by side than as one long job: a job writes up to 4 questions together
     and pays about 35 s to start. At most `per` questions each, and never more than `most` jobs (GitHub runs many at once). */
  function splitJobs(ids, per = 3, most = 6) {
    const size = Math.max(per, Math.ceil(ids.length / most)), out = [];
    for (let i = 0; i < ids.length; i += size) out.push(ids.slice(i, i + size));
    return out;
  }

  return { splitJobs, isParametric, BANKS, KINDS, POOL, USD_EACH, USD_STRUCT, fingerprint, kindsFor, stored, notApplicable, estimate, assign, verdict, readBank, runJob, runBanks, sendDecisions,
           setPromptVersion: (n) => { currentPrompt = n; } };
})();
