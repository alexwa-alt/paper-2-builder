// Loads site/vault.js in Node and checks it can read what scripts/generator/vault.py and store.py wrote, and seal
// requests that Python can open. Run by tests/test_vault.py: node vault_interop.mjs <site folder> <password>
import { readFileSync, existsSync } from "node:fs";
import { join } from "node:path";
import vm from "node:vm";

const [dir, password] = process.argv.slice(2);
const memory = {};
const context = {
  window: {}, crypto: globalThis.crypto, atob, btoa, TextEncoder, TextDecoder, Uint8Array, JSON, String, Promise,
  Blob, Response, URL, CompressionStream, DecompressionStream, CustomEvent: class {},
  localStorage: { getItem: (k) => memory[k] ?? null, setItem: (k, v) => { memory[k] = v; }, removeItem: (k) => { delete memory[k]; } },
  fetch: async (url) => {
    const path = join(dir, decodeURIComponent(url.split("?")[0]));
    if (!existsSync(path)) return { ok: false, status: 404 };
    const bytes = readFileSync(path);
    return { ok: true, status: 200, json: async () => JSON.parse(bytes.toString("utf8")),
             arrayBuffer: async () => bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.length) };
  },
};
context.window = context;
context.window.dispatchEvent = () => {};
vm.createContext(context);
vm.runInContext(readFileSync(new URL("../site/vault.js", import.meta.url), "utf8"), context);
const Vault = context.Vault;

const wrong = await Vault.unlock("not the password", false);
const ok = await Vault.unlock(password, true);
const drafts = await Vault.drafts();
const priv = { questions: await Vault.privateQuestions("physics-p2") };
const imageURL = await Vault.imageURL(priv.questions[0].image);
const image = Buffer.from(await (await fetch(imageURL)).arrayBuffer()).toString("latin1");
const sealed = await Vault.seal({ kind: "review", sent: Date.now(), decisions: [{ id: "gen-0001", action: "reject" }] });
const ids = Array.from({ length: 1500 }, (_, i) => `gen-${String(i).padStart(4, "0")}`);
const sealedBig = await Vault.seal({ kind: "review", sent: Date.now(), groups: [{ bank: "physics-p2", action: "approve", ids }] });
Vault.logout();
const resumedAfterLogout = await Vault.resume();
console.log(JSON.stringify({ wrong, ok, token: (await Vault.unlock(password, true)) && Vault.token, drafts, sealed,
                             sealedBig, private: priv, image, resumedAfterLogout, resumed: await Vault.resume() }));
