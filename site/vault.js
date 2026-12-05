/* Staff vault: opens the encrypted staff files in the browser (Web Crypto API).
   Matches scripts/generator/vault.py: PBKDF2-HMAC-SHA256(password, salt, iterations) -> AES-256-GCM, data stored
   as nonce (12 bytes) + ciphertext. data/staff/lock.json holds the salt, a password check and the GitHub token
   (encrypted); data/staff/drafts.enc is the draft bank. Students never load any of this. */
window.Vault = (() => {
  "use strict";
  const STORE = "qbank.staff.key";
  const CHECK_TEXT = "igcse-staff password check";
  let lock = null, key = null, token = "";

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
    get supported() { return !!(window.crypto && crypto.subtle); },
    get unlocked() { return !!key; },
    get repo() { return lock && lock.repo; },
    get ref() { return (lock && lock.ref) || "main"; },
    get token() { return token; },

    // Use the key remembered on this device, if it still works.
    async resume() {
      if (!store.get()) return false;
      await loadLock();
      try {
        const k = await crypto.subtle.importKey("raw", fromB64(store.get()), "AES-GCM", true, ["encrypt", "decrypt"]);
        if (await works(k)) { await open(k); return true; }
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
      return true;
    },

    logout() { store.clear(); key = null; token = ""; },

    // The decrypted draft bank (JSON), or an empty one if none exists yet.
    async drafts() {
      const r = await fetch("data/staff/drafts.enc", { cache: "no-store" });
      if (r.status === 404) return { version: 1, banks: {}, notes: [], runs: [] };
      if (!r.ok) throw new Error("Could not load the draft bank.");
      return JSON.parse(new TextDecoder().decode(await decrypt(key, new Uint8Array(await r.arrayBuffer()))));
    },

    // Encrypt a request for a GitHub workflow (vault.py open_request): base64(JSON {v: 1, data: base64(nonce+ct)}).
    async seal(obj) {
      const blob = await encrypt(key, new TextEncoder().encode(JSON.stringify(obj)));
      return btoa(JSON.stringify({ v: 1, data: toB64(blob) }));
    },

    // For the tests (tests/vault_interop.mjs).
    _test: { deriveKey, encrypt, decrypt, fromB64, toB64, setLock(l) { lock = l; }, async setKey(k) { await open(k); } },
  };
})();
