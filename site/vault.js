/* Staff vault: opens the encrypted staff files in the browser (Web Crypto API).
   Matches scripts/generator/vault.py and store.py: PBKDF2-HMAC-SHA256(password, salt, iterations) -> AES-256-GCM,
   data stored as nonce (12 bytes) + ciphertext, JSON gzip-compressed before encryption.

   data/staff/lock.json             the salt, a password check and the GitHub token (encrypted)
   data/staff/drafts/meta.enc       the draft bank's list of files, notes and run log
   data/staff/drafts/<bank>/<section>.enc   the drafts themselves (drafts.enc: the older single file)
   data/staff/builds/<ticket>.enc   the result of one AI paper-building job
   data/staff/private/<bank>.enc    reserved (staff-only) and hidden questions; their images in private/img/

   Students never load any of this: nothing here runs until someone types the staff password or a device that
   remembered it reloads the page. Unlocking or locking tells the rest of the page with a "staffchange" event. */
window.Vault = (() => {
  "use strict";
  const STORE = "qbank.staff.key";
  const REPO_ONLY = "data/staff/alternatives/images/";     // files the site publish leaves out (.github/workflows/pages.yml)
  const CHECK_TEXT = "igcse-staff password check";
  let lock = null, key = null, token = "";
  let privateBanks = null;           // banks with private questions, from the draft bank's meta.enc (null: unknown)
  const images = new Map();          // encrypted image path -> promise of a blob: URL
  const sections = new Map();        // "bank/section" -> {hash, drafts}: section files already downloaded

  const fromB64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
  const toB64 = (bytes) => {
    let s = "";
    const b = new Uint8Array(bytes);
    for (let i = 0; i < b.length; i += 8192) s += String.fromCharCode(...b.subarray(i, i + 8192));
    return btoa(s);
  };
  const store = {
    get() { try { return localStorage.getItem(STORE); } catch { return null; } },
    set(v) { try { localStorage.setItem(STORE, v); } catch { /* private mode: not remembered */ } },
    clear() { try { localStorage.removeItem(STORE); } catch { /* ignore */ } },
  };
  const changed = () => {
    try { window.dispatchEvent(new CustomEvent("staffchange", { detail: { unlocked: !!key } })); } catch { /* tests */ }
  };
  // Files change while the page is open: skip the browser's and GitHub Pages' caches.
  const fresh = (url) => fetch(`${url}?v=${Date.now()}`, { cache: "no-store" });

  async function loadLock() {
    if (lock) return lock;
    const r = await fetch("data/staff/lock.json", { cache: "no-store" });
    if (!r.ok) throw new Error("The staff tools have not been set up yet: run '0. Set up staff tools' on GitHub (see the README).");
    lock = await r.json();
    if (lock.version !== 1) throw new Error("This page is out of date. Please reload it.");
    return lock;
  }

  async function decrypt(k, bytes) {
    return new Uint8Array(await crypto.subtle.decrypt({ name: "AES-GCM", iv: bytes.slice(0, 12) }, k, bytes.slice(12)));
  }

  async function encrypt(k, bytes) {
    const nonce = crypto.getRandomValues(new Uint8Array(12));
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: nonce }, k, bytes));
    const out = new Uint8Array(12 + ct.length);
    out.set(nonce);
    out.set(ct, 12);
    return out;
  }

  async function pipe(bytes, stream) {
    return new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(stream)).arrayBuffer());
  }
  const gunzip = (bytes) => pipe(bytes, new DecompressionStream("gzip"));
  const canGzip = () => typeof CompressionStream === "function";

  async function openJSON(bytes) {
    let plain = await decrypt(key, bytes);
    if (plain[0] === 0x1f && plain[1] === 0x8b) plain = await gunzip(plain);   // JSON never starts like gzip
    return JSON.parse(new TextDecoder().decode(plain));
  }

  // GitHub Pages sometimes answers a busy moment with 429 or a 5xx (a staff login asks for a few hundred small files at once): those
  // are tried again after a short wait, a few times, before the failure is reported. A missing file (404) is an answer, not a fault.
  const RETRY_WAIT_MS = 400, TRIES = 4;
  async function fetchBytes(url) {
    let r = null, failure = "";
    for (let n = 1; n <= TRIES; n++) {
      try { r = await fresh(url); failure = ""; } catch (e) { r = null; failure = "no connection"; }
      if (r && r.status === 404) return null;
      if (r && r.ok) return new Uint8Array(await r.arrayBuffer());
      if (r && r.status !== 429 && r.status < 500) break;          // another kind of refusal: not worth repeating
      if (r) failure = `error ${r.status}`;
      if (n < TRIES) await new Promise((done) => setTimeout(done, RETRY_WAIT_MS * 2 ** (n - 1) + Math.random() * 200));
    }
    throw new Error(`Could not load ${url} (${failure || `error ${r.status}`}).`);
  }
  // Run async jobs a few at a time, not all at once.
  async function inBatches(jobs, size = 8) {
    const out = [];
    let next = 0;
    await Promise.all(Array.from({ length: Math.min(size, jobs.length) }, async () => {
      while (next < jobs.length) { const i = next++; out[i] = await jobs[i](); }
    }));
    return out;
  }

  async function fetchJSON(url) {
    const bytes = await fetchBytes(url);
    return bytes && openJSON(bytes);
  }

  /* A file straight from the repository through GitHub's API (with the staff token), or null if it is not there. The published
     site lags a commit by a minute or two, but the API shows a new file within a second, so a job's result can be read as soon
     as the job has saved it. The API answers fresh ("no-store"), but is rate-limited (one token is shared by all staff), so it is
     only used for the results people are waiting for. */
  async function apiBytes(path) {
    if (!token || !lock || !lock.repo) return null;
    const r = await fetch(`https://api.github.com/repos/${lock.repo}/contents/${path}?ref=${encodeURIComponent(lock.ref || "main")}`, {
      cache: "no-store",
      headers: { Authorization: `Bearer ${token}`, Accept: "application/vnd.github.raw+json", "X-GitHub-Api-Version": "2022-11-28" },
    });
    if (r.status === 404) return null;
    if (!r.ok) throw new Error(`GitHub answered ${r.status} for ${path}`);
    return new Uint8Array(await r.arrayBuffer());
  }
  // The published copy first (free, no limit), then the repository itself.
  async function resultJSON(path) {
    const bytes = (await fetchBytes(`data/staff/${path}`)) || (await apiBytes(`site/data/staff/${path}`));
    return bytes && openJSON(bytes);
  }

  async function works(k) {
    try { return new TextDecoder().decode(await decrypt(k, fromB64(lock.check))) === CHECK_TEXT; } catch { return false; }
  }

  async function open(k) {
    key = k;
    token = lock.token ? new TextDecoder().decode(await decrypt(k, fromB64(lock.token))) : "";
  }

  async function deriveKey(password, salt, iterations) {
    const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(password), "PBKDF2", false, ["deriveKey"]);
    return crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations, hash: "SHA-256" },
      base, { name: "AES-GCM", length: 256 }, true, ["encrypt", "decrypt"]);
  }

  return {
    get supported() { return !!(window.crypto && crypto.subtle && typeof DecompressionStream === "function"); },
    get unlocked() { return !!key; },
    get remembered() { return !!store.get(); },
    get repo() { return lock && lock.repo; },
    get ref() { return (lock && lock.ref) || "main"; },
    get token() { return token; },

    // Use the key remembered on this device, if it still works.
    async resume() {
      if (key) return true;
      if (!store.get()) return false;
      await loadLock();
      try {
        const k = await crypto.subtle.importKey("raw", fromB64(store.get()), "AES-GCM", true, ["encrypt", "decrypt"]);
        if (await works(k)) { await open(k); changed(); return true; }
      } catch { /* fall through */ }
      store.clear();          // the password changed since this device logged in
      return false;
    },

    async unlock(password, remember) {
      await loadLock();
      const k = await deriveKey(password, fromB64(lock.salt), lock.iterations);
      if (!(await works(k))) return false;
      await open(k);
      if (remember) store.set(toB64(await crypto.subtle.exportKey("raw", k)));
      else store.clear();
      changed();
      return true;
    },

    logout() {
      store.clear();
      key = null;
      token = "";
      privateBanks = null;
      sections.clear();
      for (const p of images.values()) p.then((u) => URL.revokeObjectURL(u)).catch(() => {});
      images.clear();
      changed();
    },

    // The decrypted draft bank: {banks: {bank: {next, drafts}}, notes, runs, receipts, fingerprint}.
    // fingerprint changes whenever anything in the draft bank changed. With same (the fingerprint of the draft bank
    // the caller already has), it returns null if nothing changed: then only the small meta file is downloaded.
    async drafts(same) {
      const metaBytes = await fetchBytes("data/staff/drafts/meta.enc");
      if (!metaBytes) {     // not yet moved to the split layout
        privateBanks = null;
        return (await fetchJSON("data/staff/drafts.enc")) || { version: 1, banks: {}, notes: [], runs: [] };
      }
      const fingerprint = toB64(metaBytes.slice(0, 12));    // the random nonce: new every time the file is written
      if (same && same === fingerprint) return null;
      const meta = await openJSON(metaBytes);
      privateBanks = Array.isArray(meta.private) ? meta.private : null;
      const out = { version: 1, banks: {}, notes: meta.notes || [], runs: meta.runs || [], receipts: meta.receipts || [],
        fingerprint };
      const jobs = [];
      for (const [bank, files] of Object.entries(meta.files || {})) {
        const b = out.banks[bank] = { next: (meta.next || {})[bank] || 1, drafts: [] };
        for (const f of files) {
          const name = `${bank}/${f}`, hash = meta.hashes?.[bank]?.[f];
          const known = sections.get(name);
          if (hash && known && known.hash === hash) { b.drafts.push(...known.drafts); continue; }
          jobs.push(() => fetchJSON(`data/staff/drafts/${bank}/${encodeURIComponent(f)}.enc`).then((d) => {
            const ds = d?.drafts || [];
            if (hash) sections.set(name, { hash, drafts: ds });
            b.drafts.push(...ds);
          }));
        }
      }
      await inBatches(jobs);
      const num = (d) => +(String(d.id).match(/(\d+)$/) || [0, 0])[1];
      for (const b of Object.values(out.banks)) b.drafts.sort((a, c) => num(a) - num(c));
      return out;
    },

    // A bank's private questions (reserved for staff, or hidden from students).
    async privateQuestions(bank) {
      if (!key) return [];
      if (privateBanks === null) {
        const meta = await fetchJSON("data/staff/drafts/meta.enc").catch(() => null);
        privateBanks = meta && Array.isArray(meta.private) ? meta.private : [];
        if (!meta) privateBanks = null;      // older layout: just try the file
      }
      if (privateBanks && !privateBanks.includes(bank)) return [];
      return ((await fetchJSON(`data/staff/private/${bank}.enc`)) || { questions: [] }).questions || [];
    },

    // The result of an AI paper-building job (workflow 8), or null while it isn't published yet.
    async build(ticket) {
      if (!key || !/^[A-Za-z0-9_-]{6,64}$/.test(ticket)) return null;
      return resultJSON(`builds/${ticket}.enc`);
    },

    // The result of a Make alternatives job (workflow 9), or null while it isn't published yet.
    async altResult(ticket) {
      if (!key || !/^[A-Za-z0-9_-]{6,64}$/.test(ticket)) return null;
      return resultJSON(`alternatives/results/${ticket}.enc`);
    },

    // The variant bank of a paper type: {version, questions: {id: {variants, na}}}, or null when nothing is stored yet.
    async altBank(bank) {
      if (!key || !/^[a-z0-9-]{1,40}$/.test(bank)) return null;
      // The repository's copy first (fresh the moment a job saves it, whereas the published site is a minute or two behind),
      // the published one if GitHub cannot be asked.
      const path = `data/staff/alternatives/${bank}.enc`;
      let bytes = null;
      try { bytes = await apiBytes(`site/${path}`); } catch { /* fall back to the published copy */ }
      return bytes ? openJSON(bytes) : fetchJSON(path);
    },

    // The clash list (scripts/aibuild/clashes.py): {version, pairs: {key: record}}, or null when nothing is saved yet.
    async clashes() {
      if (!key) return null;
      return fetchJSON("data/staff/clashes.enc");
    },

    // An encrypted image as a blob: URL that <img> and the PDF builder can use (kept until logout).
    imageURL(path) {
      if (!key) return Promise.reject(new Error("Locked"));
      if (!images.has(path)) {
        const p = (async () => {
          let r = null;
          // The extra versions' page images are not on the published site (they are staff-only and make up a third of it):
          // they come from the repository. Their names are fingerprints, so a file never changes and may be cached.
          if (path.startsWith(REPO_ONLY) && lock && lock.repo) {
            try { r = await fetch(`https://raw.githubusercontent.com/${lock.repo}/${encodeURIComponent(lock.ref || "main")}/site/${path}`); } catch { r = null; }
          }
          if (!r || !r.ok) r = await fetch(path, { cache: "no-cache" });
          if (!r.ok) throw new Error(`Could not load ${path}`);
          const png = await decrypt(key, new Uint8Array(await r.arrayBuffer()));
          return URL.createObjectURL(new Blob([png], { type: "image/png" }));
        })();
        p.catch(() => images.delete(path));
        images.set(path, p);
      }
      return images.get(path);
    },

    // Encrypt a request for a GitHub workflow (vault.py open_request, version 2): "2." + base64(nonce + ct),
    // the JSON gzip-compressed when the browser can.
    async seal(obj) {
      let bytes = new TextEncoder().encode(JSON.stringify(obj));
      if (canGzip()) bytes = await pipe(bytes, new CompressionStream("gzip"));
      return "2." + toB64(await encrypt(key, bytes));
    },

    // For the tests (tests/vault_interop.mjs).
    _test: { deriveKey, encrypt, decrypt, fromB64, toB64, setLock(l) { lock = l; }, async setKey(k) { await open(k); } },
  };
})();
