// The Build a test wizard's topic list counts every paper, however the bank screen was left: with Paper 6 showing (it has no
// radioactivity or space questions) the wizard must still offer those units, with their totals over all the papers.
// Runs the REAL site with a stand-in vault. Called by tests/test_buildwiz.py. Prints {"problems": [...]}.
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
const shot = async (page, name) => { if (process.env.WIZARD_SHOTS) await page.screenshot({ path: join(process.env.WIZARD_SHOTS, `hub-${name}.png`) }); };
async function newPage(remembered) {
  const ctx = await browser.newContext({ viewport: { width: 1100, height: 800 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => { if (m.type() === "error" && !/Failed to load resource|ERR_/.test(m.text())) errors.push(m.text()); });
  await page.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => r.abort());       // no outside network (fonts, jsPDF)
  await page.addInitScript((rem) => { try { if (rem) localStorage.setItem("test.remembered", "1"); } catch { /* about:blank has no storage */ } }, remembered);
  await page.goto(URL);
  return { page, errors };
}

const ok = (c, what) => { if (!c) problems.push(what); };
const { page, errors } = await newPage(false);
await page.evaluate(() => Vault.unlock());
await page.waitForSelector("#hub:not([hidden])");
// Leave the staff home for the question bank, choose Physics and Paper 6, then come back to the staff home (as a teacher would).
await page.click(".hub-card.is-browse");
await page.waitForSelector("#splash:not([hidden]), #banks [data-bank]", { timeout: 30000 });
if (await page.locator("#splash:not([hidden])").count()) await page.locator("#splash button", { hasText: "Physics" }).first().click();
await page.waitForSelector('[data-bank="physics-p6"]', { timeout: 60000 });
await page.click('[data-bank="physics-p6"]');
await page.waitForSelector('[data-bank="physics-p6"][aria-pressed="true"]', { timeout: 30000 });
await page.click("#switch-role");
await page.waitForSelector("#hub:not([hidden])");
await page.click('[data-card="build-test"]');
await page.waitForSelector(".wiz");
await page.locator(".wiz .wiz-option", { hasText: "Physics" }).first().click();
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('What has been taught?')");
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 60000 });
await page.getByText("Only some topics").click();
await page.click(".wiz-next");
const labels = (await page.locator(".wiz-option").allInnerTexts()).map((t) => t.replace(/\s+/g, " ").trim());
const units = labels.filter((t) => /^Whole unit/.test(t));
ok(units.some((t) => /Whole unit: (Nuclear|Space|Radioactiv)/i.test(t)), `units that Paper 6 lacks can be chosen: ${units.join(" | ")}`);
ok(units.some((t) => /Paper 2: \d+, Paper 4: \d+/.test(t)), `each unit shows its questions over the papers: ${units.join(" | ")}`);
const nuclear = labels.find((t) => /Whole unit: (Nuclear|Radioactiv)/i.test(t)) || "";
ok(!/Paper 6/.test(nuclear), `Paper 6 is not credited with questions it does not have: ${nuclear}`);
// Choosing one of those subtopics ticks it in the builder, and only it.
const sub = labels.find((t) => /^\d+\.\d+ /.test(t) && /Nuclear|Radioactiv|Atom|Space|Earth|Stars|Universe/i.test(t));
ok(!!sub, `a subtopic of those units is on offer: ${labels.slice(0, 40).join(" | ")}`);
if (sub) {
  await page.locator(".wiz-option", { hasText: sub.split(" ").slice(0, 3).join(" ") }).first().click();
  await page.click(".wiz-next");
  await page.waitForSelector(".wiz-title:has-text('What should be in the test?')");
  const ticked = await page.evaluate(() => [...document.querySelectorAll("#u-topics [data-usec]:checked")].map((b) => b.dataset.usec));
  eq(ticked, [sub.split(" ")[0]], "that one subtopic is ticked in the builder");
}
ok(errors.length === 0, `no page errors: ${errors.join("; ")}`);
await browser.close();
server.close();
console.log(JSON.stringify({ problems }));
