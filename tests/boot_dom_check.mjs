// The loading screen: it is on screen from the first paint, covers the landing screen while the questions load, says how far it is,
// and goes away when start-up has finished. Runs the REAL site with a stand-in vault. Called by tests/test_buildwiz.py.
// Prints {"problems": [...]}.
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { readFileSync, existsSync } from "node:fs";
import { createServer } from "node:http";
import { dirname, join, extname } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const { chromium } = require("playwright");
const problems = [];
const eq = (got, want, what) => { const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) problems.push(`${what}: got ${a}, expected ${b}`); };

// The vault stand-in: no encryption, just the parts of the real Vault that the page and Staff use.
const VAULT_STUB = `
window.Vault = (() => {
  const mk = (id) => ({ id, section: "1.1", chapter: 1, level: "core", created: "2026-01-02", engine: "test",
    stem: "Which unit measures force?", options: ["newton", "joule", "watt", "pascal"], answer: "A", explanation: "Force is in newtons.", difficulty: 2, subpoints: [] });
  let on = false;
  const api = {
    supported: true, repo: "x/y", token: "", ref: "main",
    get unlocked() { return on; },
    get remembered() { return localStorage.getItem("test.remembered") === "1"; },
    async resume() { on = true; return true; },
    async unlock() { on = true; window.dispatchEvent(new CustomEvent("staffchange", { detail: { unlocked: true } })); },
    logout() { on = false; window.dispatchEvent(new CustomEvent("staffchange", { detail: { unlocked: false } })); },
    async drafts() { return { version: 1, fingerprint: "f", notes: [], runs: [], banks: { "physics-p2": { next: 4, drafts: [mk("g1"), mk("g2"), mk("g3")] } } }; },
    async privateQuestions() { return []; },
    async imageURL() { return ""; },
  };
  return api;
})();
`;
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".png": "image/png" };
const server = createServer((req, res) => {
  const path = decodeURIComponent(req.url.split("?")[0]);
  if (path === "/vault.js") { res.writeHead(200, { "content-type": "text/javascript" }); res.end(VAULT_STUB); return; }
  const file = join(SITE, path === "/" ? "index.html" : path);
  if (!file.startsWith(SITE) || !existsSync(file) || !require("node:fs").statSync(file).isFile()) { res.writeHead(404); res.end("not found"); return; }
  res.writeHead(200, { "content-type": TYPES[extname(file)] || "application/octet-stream" });
  res.end(readFileSync(file));
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const URL = `http://127.0.0.1:${server.address().port}/`;

const browser = await chromium.launch({ args: ["--no-sandbox"] });
const ok = (c, what) => { if (!c) problems.push(what); };
const ctx = await browser.newContext({ viewport: { width: 900, height: 700 } });
const page = await ctx.newPage();
const errors = [];
page.on("pageerror", (e) => errors.push(e.message));
page.on("console", (m) => { if (m.type() === "error" && !/Failed to load resource|ERR_/.test(m.text())) errors.push(m.text()); });
await page.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => r.abort());       // no outside network (fonts, jsPDF)
// the first data file is slow, as on a first visit over a poor connection
await page.route("**/data/manifest.json", async (r) => { await new Promise((x) => setTimeout(x, 1500)); r.continue(); });
await page.goto(URL, { waitUntil: "commit" });
await page.waitForSelector("#boot", { state: "visible", timeout: 5000 });
ok(/Loading the question bank/.test(await page.locator("#boot").innerText()), "the loading screen says what is happening");
ok(await page.evaluate(() => { const b = document.getElementById("boot").getBoundingClientRect(); const top = document.elementFromPoint(b.width / 2, b.height / 2); return !!top && !!top.closest("#boot"); }), "it covers the page, including the landing screen");
await page.waitForFunction(() => /Loading the questions: \d+ of \d+ papers/.test(document.getElementById("boot")?.innerText || ""), null, { timeout: 30000 });
await page.waitForSelector("#boot", { state: "detached", timeout: 60000 });
ok(await page.locator("#land-students").isVisible(), "when it goes the landing screen is there");
await page.click("#land-students");
await page.waitForSelector("#splash:not([hidden]), #banks [data-bank]", { timeout: 30000 });
ok(errors.length === 0, `no page errors: ${errors.join("; ")}`);
// Dark mode: a visitor whose system is set to dark gets a dark loading screen (not a white flash); light stays light.
for (const [scheme, want] of [["dark", { bg: "rgb(17, 21, 28)", ink: "rgb(228, 233, 240)", spin: "rgb(143, 168, 255)" }],
                              ["light", { bg: "rgb(245, 247, 251)", ink: "rgb(27, 36, 51)", spin: "rgb(42, 73, 160)" }]]) {
  const c = await browser.newContext({ viewport: { width: 900, height: 700 }, colorScheme: scheme });
  const p = await c.newPage();
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => r.abort());
  await p.route("**/data/manifest.json", async (r) => { await new Promise((x) => setTimeout(x, 4000)); r.continue(); });
  await p.goto(URL, { waitUntil: "commit" });
  await p.waitForSelector("#boot", { state: "visible", timeout: 5000 });
  const got = await p.evaluate(() => { const s = (e, k) => getComputedStyle(document.querySelector(e))[k];
    return { bg: s("#boot", "backgroundColor"), ink: s("#boot", "color"), spin: s(".boot-spin", "borderTopColor") }; });
  eq(got, want, `the loading screen's colours in ${scheme} mode`);
  await c.close();
}
await browser.close();
server.close();
console.log(JSON.stringify({ problems }));
