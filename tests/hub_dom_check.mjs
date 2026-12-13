// Runs the REAL site in a browser (Playwright) with a stand-in for the staff password vault and a small fake draft
// bank, to check the staff home screen ("What do you want to do?") end to end: it appears after the staff login and
// on a device that remembered the password, "Browse the Question Bank" leaves it, the Review wizard opens Review mode
// on the chosen bank with the chosen share, "Home" brings the screen back, "skip next time" works, and logging out
// closes it. Called by tests/test_hub_dom.py. Prints a JSON list of problems. WIZARD_SHOTS=<folder> saves screenshots.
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

// ---- 1. A student never sees the hub.
{
  const { page, errors } = await newPage(false);
  await page.click("#land-students");
  eq(await vis(page, "#hub"), false, "students never see the staff home");
  eq(await page.evaluate(() => window.Hub.open), false, "Hub is closed for students");
  eq(errors, [], "no page errors (students)");
  await page.context().close();
}

// ---- 2. A fresh staff login lands on the hub; Browse leaves it.
{
  const { page, errors } = await newPage(false);
  eq(await vis(page, "#landing"), true, "landing screen first");
  await page.evaluate(() => Vault.unlock());                              // what typing the right password does
  await page.waitForSelector("#hub:not([hidden])");
  eq(await vis(page, "#landing"), false, "landing is gone after login");
  eq(await page.locator("#hub-title").innerText(), "What do you want to do?", "hub heading");
  const cards = await page.locator(".hub-card").evaluateAll((els) => els.map((e) => [e.dataset.card, e.disabled]));
  eq(cards, [["build-test", false], ["quick-quiz", true], ["generate", true], ["review", false], ["browse", false]], "cards, in order; the planned ones are disabled");
  await shot(page, "1-hub");
  await page.click('[data-card="browse"]');
  eq(await vis(page, "#hub"), false, "Browse the Question Bank closes the hub");
  eq(await page.evaluate(() => document.body.classList.contains("hub-open")), false, "page scrolls again");

  await page.waitForSelector("#splash:not([hidden])");        // no subject chosen yet, so the subject chooser is next
  await page.click('[data-subject="physics"]');
  await page.waitForSelector("#splash", { state: "hidden" });

  // Home brings it back for staff.
  await page.click("#switch-role");
  eq(await vis(page, "#hub"), true, "Home opens the staff home screen");
  eq(await page.evaluate(() => document.activeElement.className.includes("hub-card")), true, "focus goes to a card");

  // ---- the Review wizard
  await page.click('[data-card="review"]');
  await page.waitForSelector(".wiz");
  eq(await page.locator(".wiz-title").innerText(), "Which questions do you want to review?", "review wizard opens");
  eq((await page.locator(".wiz-option").allInnerTexts()).map((t) => t.replace(/\s+/g, " ")), ["Physics Paper 2: Multiple choice 3 drafts"], "only banks with drafts, with counts");
  await shot(page, "2-review-wizard");
  await page.click(".wiz-next");
  eq(await vis(page, ".wiz-field-error:not([hidden])"), true, "must choose a pile");
  await page.click(".wiz-option");
  await page.click(".wiz-next");
  await page.getByText("Split it with colleagues").click();
  await page.getByLabel("How many reviewers are there in total?").fill("3");
  await page.getByLabel("Which reviewer are you?").fill("2");
  await shot(page, "3-split");
  await page.click(".wiz-next");
  eq((await page.locator(".wiz-summary").innerText()).replace(/\s+/g, " "), "Paper Physics Paper 2: Multiple choice Drafts in the pile 3 drafts Reviewing Share 2 of 3", "summary");
  // Exit returns to the hub, with progress kept.
  await page.click(".wiz-exit");
  eq(await vis(page, ".wiz"), false, "Exit closes the wizard");
  eq(await vis(page, "#hub"), true, "the hub is still there after Exit");
  await page.click('[data-card="review"]');
  await page.waitForSelector(".wiz");
  eq(await page.locator(".wiz-title").innerText(), "Ready to start", "wizard resumes on its last screen");
  await shot(page, "4-confirm");
  await page.click(".wiz-next");                       // Start reviewing
  await page.waitForSelector("body.reviewing");
  eq(await vis(page, ".wiz"), false, "wizard closes once Review mode is open");
  eq(await vis(page, "#hub"), false, "hub closes once Review mode is open");
  eq(await page.locator("#review-banner").isVisible(), true, "Review mode banner");
  eq(await page.inputValue("#f-share-n"), "3", "share total was set");
  eq(await page.inputValue("#f-share-k"), "2", "share number was set");
  eq(await page.evaluate(() => localStorage.getItem("qbank.review.share")), "2/3", "share is remembered for next time");
  await shot(page, "5-review-mode");

  // Logging out closes everything and shows the landing screen.
  await page.click("#switch-role");
  eq(await vis(page, "#hub"), true, "Home works from Review mode");
  await page.evaluate(() => Vault.logout());
  eq(await vis(page, "#hub"), false, "log out closes the hub");
  eq(await vis(page, "#landing"), true, "log out shows the landing screen");
  eq(errors, [], "no page errors (staff login)");
  await page.context().close();
}

// ---- 3. A device that remembered the password lands on the hub; "skip next time" is respected; a linked bank skips it.
{
  const { page, errors } = await newPage(true);
  await page.waitForSelector("#hub:not([hidden])");
  eq(await vis(page, "#landing"), false, "no landing screen on a remembered device");
  await page.check("#hub-skip");
  eq(await page.evaluate(() => localStorage.getItem("qbank.hub.skip")), "1", "skip choice is saved");
  await page.reload();
  await page.waitForTimeout(800);
  eq(await vis(page, "#hub"), false, "skipped: straight to the question bank next time");
  eq(await vis(page, "#landing"), false, "skipped: and no landing screen either");
  await page.click('[data-subject="physics"]');
  await page.waitForSelector("#splash", { state: "hidden" });
  await page.click("#switch-role");
  eq(await vis(page, "#hub"), true, "Home still opens it");
  eq(await page.isChecked("#hub-skip"), true, "the tick is shown as ticked");
  await page.uncheck("#hub-skip");
  eq(await page.evaluate(() => localStorage.getItem("qbank.hub.skip")), null, "unticking forgets it");
  await page.goto("about:blank");
  await page.goto(URL + "#physics-p2");
  await page.waitForTimeout(800);
  eq(await vis(page, "#hub"), false, "a link to a bank goes straight to the bank");
  eq(errors, [], "no page errors (remembered device)");
  await page.context().close();
}

// ---- 4. A phone-width screen.
{
  const { page } = await newPage(true);
  await page.setViewportSize({ width: 380, height: 740 });
  await page.waitForSelector("#hub:not([hidden])");
  eq(await page.evaluate(() => document.querySelector("#hub").scrollWidth <= window.innerWidth), true, "no sideways scrolling on a phone");
  await shot(page, "6-phone");
  await page.context().close();
}

await browser.close();
server.close();
console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
