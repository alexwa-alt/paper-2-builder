// Loads site/vault.js in Node and checks it can read what scripts/generator/vault.py wrote, and seal a request
// that Python can open. Run by tests/test_vault.py: node vault_interop.mjs <dir> <password>
import { readFileSync } from "node:fs";
import { join } from "node:path";
import vm from "node:vm";

const [dir, password] = process.argv.slice(2);
const files = { "data/staff/lock.json": join(dir, "lock.json"), "data/staff/drafts.enc": join(dir, "drafts.enc") };
const memory = {};
const context = {
  window: {}, crypto: globalThis.crypto, atob, btoa, TextEncoder, TextDecoder, Uint8Array, JSON, String,
  localStorage: { getItem: (k) => memory[k] ?? null, setItem: (k, v) => { memory[k] = v; }, removeItem: (k) => { delete memory[k]; } },
  fetch: async (url) => {
    const path = files[url];
    if (!path) return { ok: false, status: 404 };
    const bytes = readFileSync(path);
    return { ok: true, status: 200, json: async () => JSON.parse(bytes.toString("utf8")),
             arrayBuffer: async () => bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.length) };
  },
};
context.window = context;
vm.createContext(context);
vm.runInContext(readFileSync(new URL("../site/vault.js", import.meta.url), "utf8"), context);
const Vault = context.Vault;

const wrong = await Vault.unlock("not the password", false);
const ok = await Vault.unlock(password, true);
const drafts = await Vault.drafts();
const sealed = await Vault.seal({ kind: "review", sent: Date.now(), decisions: [{ id: "gen-0001", action: "reject" }] });
Vault.logout();
const resumedAfterLogout = await Vault.resume();
console.log(JSON.stringify({ wrong, ok, token: (await Vault.unlock(password, true)) && Vault.token, drafts, sealed,
                             resumedAfterLogout, resumed: await Vault.resume() }));
