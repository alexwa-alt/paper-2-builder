// Loads site/vault.js in Node and checks it can read what scripts/generator/vault.py and store.py wrote, and seal
// requests that Python can open. Run by tests/test_vault.py: node vault_interop.mjs <site folder> <password>
import { readFileSync, existsSync } from "node:fs";
import { join } from "node:path";
import vm from "node:vm";

const [dir, password, apiDir] = process.argv.slice(2);
const apiCalls = [], rawCalls = [], flaky = {}, flakyCalls = [];
const memory = {};
const context = {
  window: {}, crypto: globalThis.crypto, atob, btoa, TextEncoder, TextDecoder, Uint8Array, JSON, String, Promise,
  Blob, Response, URL, CompressionStream, DecompressionStream, CustomEvent: class {}, setTimeout,
  localStorage: { getItem: (k) => memory[k] ?? null, setItem: (k, v) => { memory[k] = v; }, removeItem: (k) => { delete memory[k]; } },
  fetch: async (url, init) => {
    if (String(url).startsWith("https://api.github.com/repos/owner/repo/contents/")) {      // GitHub's API: files straight from the repository
      const rel = decodeURIComponent(String(url).slice("https://api.github.com/repos/owner/repo/contents/".length).split("?")[0]);
      apiCalls.push({ rel, auth: init?.headers?.Authorization, cache: init?.cache, ref: new URL(url).searchParams.get("ref") });
      const file = join(apiDir || "/nonexistent", rel);
      if (!existsSync(file)) return { ok: false, status: 404 };
      const bytes = readFileSync(file);
      return { ok: true, status: 200, arrayBuffer: async () => bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.length) };
    }
    if (String(url).startsWith("https://raw.githubusercontent.com/owner/repo/main/")) {       // the repository's raw files
      const rel = decodeURIComponent(String(url).slice("https://raw.githubusercontent.com/owner/repo/main/".length).split("?")[0]);
      rawCalls.push(rel);
      const file = join(apiDir || "/nonexistent", rel);
      if (!existsSync(file)) return { ok: false, status: 404 };
      const bytes = readFileSync(file);
      return { ok: true, status: 200, arrayBuffer: async () => bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.length) };
    }
    const path = join(dir, decodeURIComponent(url.split("?")[0]));
    flaky[path] = (flaky[path] || 0) + 1;                                   // the site is busy: the first answers for a file are 503
    if (url.includes("drafts/physics-p2/") && flaky[path] <= 2) { flakyCalls.push(path); return { ok: false, status: 503 }; }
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
// A job's result: the published copy if there is one, else the repository through the API (new files show there at once).
const onlyInRepo = await Vault.build("abc123");
const published = await Vault.build("pub123");
const calls = { afterOnlyInRepo: apiCalls.length };
const nowhere = await Vault.build("zzz999");
const altOnlyInRepo = await Vault.altResult("alt123");
const bank = await Vault.altBank("physics-p4");                  // a bank saved in the repository (newer than the published copy)
const bankPublishedOnly = await Vault.altBank("chemistry-p4");   // the repository has none: the published copy
const altImg = await Vault.imageURL("data/staff/alternatives/images/physics-p4/aaa-q1.enc");        // only in the repository: raw host
const altImgOnSite = await Vault.imageURL("data/staff/alternatives/images/physics-p4/bbb-q1.enc");   // only on the site: fallback
const altBytes = Buffer.from(await (await fetch(altImg)).arrayBuffer()).toString("latin1");
const altSiteBytes = Buffer.from(await (await fetch(altImgOnSite)).arrayBuffer()).toString("latin1");

const results = { flakyTries: flakyCalls.length, onlyInRepo, published, nowhere, altOnlyInRepo, bank, bankPublishedOnly, altBytes, altSiteBytes, rawCalls, apiCalls, calls };
Vault.logout();
const resumedAfterLogout = await Vault.resume();
console.log(JSON.stringify({ wrong, ok, token: (await Vault.unlock(password, true)) && Vault.token, drafts, sealed,
                             sealedBig, private: priv, image, results, resumedAfterLogout, resumed: await Vault.resume() }));
