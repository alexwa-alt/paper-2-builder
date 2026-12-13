// Runs the REAL site with a stand-in vault to check the Build a test wizard end to end (quick draft, no AI): subject, topics,
// sizes, the method question, building into the Your paper panel. Called by tests/test_buildwiz.py. Prints {"problems": [...]}.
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

const vis = (page, sel) => page.locator(sel).first().isVisible();
const normalise = (t) => t.replace(/\s+/g, " ").trim();
const { page, errors } = await newPage(false);
await page.evaluate(() => Vault.unlock());
await page.waitForSelector("#hub:not([hidden])");
eq(await page.locator('[data-card="build-test"]').isDisabled(), false, "the Build a test card is now live");
await page.click('[data-card="build-test"]');
await page.waitForSelector(".wiz");
eq(await page.locator(".wiz-title").innerText(), "Which subject is the test for?", "starts with the subject");
await page.locator(".wiz .wiz-option", { hasText: "Physics" }).first().click();
await page.click(".wiz-next");
// The topics screen waits for the subject's questions to load, then appears by itself.
await page.waitForSelector(".wiz-title:has-text('What has been taught?')");
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 60000 });
eq(await page.locator(".wiz-count").innerText(), "Step 2 of 5", "five screens");
await page.getByText("Only some topics").click();
await page.click(".wiz-next");
eq(await vis(page, ".wiz-field-error:not([hidden])"), true, "some topics needs a topic");
const labels = await page.locator(".wiz-option").allInnerTexts();
if (!labels.some((t) => /Motion/i.test(t))) problems.push(`topic list should include Motion: ${labels.join(" | ")}`);
await page.locator(".wiz-option", { hasText: "Motion" }).first().click();
await page.click(".wiz-next");

// Size screen.
eq(await page.locator(".wiz-title").innerText(), "What should be in the test?", "size screen");
eq(await page.locator(".wiz").getByLabel(/Paper 2,/).inputValue(), "0", "Paper 2 starts at 0");
eq(await page.locator(".wiz").getByLabel(/Paper 4,/).inputValue(), "40", "Paper 4 starts at 40 marks");
eq(await page.locator(".wiz").getByLabel(/Paper 6,/).inputValue(), "0", "Paper 6 starts at 0");
const note0 = normalise(await page.locator(".wiz-fields").innerText());
if (!/40 marks · about \d+ minutes · one paper/.test(note0)) problems.push(`size note should give total and time: ${note0}`);
await shot(page, "size");
await page.locator(".wiz").getByLabel(/Paper 2,/).fill("10");
await page.locator(".wiz").getByLabel(/Paper 4,/).fill("0");
await page.locator(".wiz").getByLabel(/Paper 6,/).fill("0");
await page.locator(".wiz").getByLabel("End with a relevant method question").check();
await page.click(".wiz-next");
await page.click(".wiz-next");                                   // the last choices
eq(await page.locator(".wiz-title").innerText(), "Ready to build the quick draft", "summary screen");
await page.click(".wiz-back"); await page.locator(".wiz").getByLabel("Title of the test").fill("Wizard test"); await page.click(".wiz-next");
await page.click(".wiz-next");                                   // Build the quick draft
await page.waitForSelector(".wiz-title:has-text('Your quick draft is ready')", { timeout: 60000 });
const done = normalise(await page.locator(".wiz").innerText());
if (!/method question/.test(done)) problems.push(`done screen should mention the method question: ${done}`);
await shot(page, "done");
await page.click(".wiz-next");                                   // Open it in the question bank
await page.waitForSelector("#hub", { state: "hidden" });
const items = await page.locator("#paper-list > li").count();
if (items < 2) problems.push(`the paper should hold 10 questions and a method question, but has ${items} items`);
eq(await page.inputValue("#p-title"), "Wizard test", "the title was used");
eq(await vis(page, "#mixed-bar"), true, "Paper 2 plus a method question is a mixed test");
eq(errors, [], "no page errors");
await page.context().close();
await browser.close(); server.close();
console.log(JSON.stringify({ problems }));
