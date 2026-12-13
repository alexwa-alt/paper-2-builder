// Drives the wizard's background-task layer (status strip, gate, stale notice, resume, retry) in a real browser.
// Called by tests/test_wizard_dom.py. Prints {"problems": [...]}.
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const { chromium } = require("playwright");
const problems = [];
const ok = (c, what) => { if (!c) problems.push(what); };
const eq = (got, want, what) => { const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) problems.push(`${what}: got ${a}, expected ${b}`); };

const browser = await chromium.launch({ args: ["--no-sandbox"] });
const page = await browser.newPage({ viewport: { width: 1000, height: 800 } });
const errors = [];
page.on("pageerror", (e) => errors.push(e.message));
page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
await page.goto("data:text/html,<!doctype html><title>t</title><body></body>");
await page.addStyleTag({ content: readFileSync(join(SITE, "styles.css"), "utf8") });
await page.addScriptTag({ content: readFileSync(join(SITE, "wiztasks.js"), "utf8") });
await page.addScriptTag({ content: readFileSync(join(SITE, "wizard.js"), "utf8") });

await page.evaluate(() => {
  window.mem = {}; window.exits = []; window.escaped = 0;
  window.storage = { get: (k) => window.mem[k] ?? null, set: (k, v) => { window.mem[k] = v; }, remove: (k) => { delete window.mem[k]; } };
  window.mk = (opts) => ({
    id: "tasks-demo", version: 1, title: "Build a test",
    tasks: { build: WizardTasks.fakeTask({ label: "AI build", dependsOn: ["topic"], estimateMs: 1500, durationMs: 1500, estimateUsd: 0.07, usd: 0.07, persistResult: true, ...opts }) },
    steps: [
      { id: "topic", title: "Topic", fields: [{ type: "text", name: "topic", label: "Topic", default: "forces" }], starts: ["build"] },
      { id: "filler", title: "Filler screen", fields: [{ type: "note", text: (a, ctx) => `Job is ${ctx.tasks.get("build").status}.` }] },
      { id: "result", title: "Result", needs: ["build"], gate: { escape: { label: "Use the quick draft instead", run: () => { window.escaped++; } } },
        fields: [{ type: "note", text: (a, ctx) => `Got: ${ctx.tasks.result("build") ? ctx.tasks.result("build").value : "nothing"}` }] },
    ],
    onFinish: async () => ({}), done: { title: "Done", text: () => "ok" },
  });
  window.start = (opts) => Wizard.open(mk(opts), { storage: storage, onExit: (e) => exits.push(e.reason) });
});
const text = (sel) => page.locator(sel).first().innerText();
const count = (sel) => page.locator(sel).count();
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// 1. Starting at the first screen; strip appears with the job; filler screen shows it running.
await page.evaluate(() => window.start({}));
eq(await count(".wiz-tasks:not([hidden])"), 0, "no strip before anything starts");
await page.click(".wiz-next");
ok(await page.locator(".wiz-tasks").isVisible(), "strip visible once the job starts");
ok((await text(".wiz-tasks")).includes("AI build"), "strip names the job");
ok((await text(".wiz-field, .wiz-fields")).includes("running"), "filler screen sees the job running");
// 2. Going on to the gated screen: gate shows while running, Next disabled, then unblocks by itself.
await page.click(".wiz-next");
ok(await page.locator(".wiz-gate").isVisible(), "gate shown while the job runs");
ok(await page.locator(".wiz-next").isDisabled(), "Next disabled behind the gate");
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 5000 });
ok((await text(".wiz-fields")).includes("Got: result 1"), "screen appears by itself with the result");
ok(await page.locator(".wiz-next").isEnabled(), "Next enabled once the result is in");
ok((await text(".wiz-tasks")).includes("Spent so far: US$0.07"), "spend line shows the real cost");
// 3. Stale: go back, change the answer, strip flags it; moving on restarts it.
await page.click(".wiz-back"); await page.click(".wiz-back");
await page.fill("input[type=text]", "waves");
ok((await text(".wiz-tasks")).includes("out of date"), "strip flags the job as out of date after an edit");
await page.click(".wiz-next");
await sleep(100);
eq(await page.evaluate(() => mk && 0), 0, "noop");
ok((await text(".wiz-tasks")).includes("AI build"), "strip still there after restart");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 5000 });
ok((await text(".wiz-fields")).includes("Got: result 2"), "the job was run again after the change");
// 4. Exit and reopen mid-job: it resumes.
await page.evaluate(() => { document.querySelector(".wiz-restart")?.click(); });
await page.evaluate(() => Wizard.closeAll("test"));
await page.evaluate(() => { window.mem = {}; });
await page.evaluate(() => window.start({ durationMs: 2500, estimateMs: 2500 }));
await page.click(".wiz-next");
await page.evaluate(() => Wizard.closeAll("exit"));
eq(await count(".wiz"), 0, "wizard closed");
await page.evaluate(() => window.start({ durationMs: 2500, estimateMs: 2500 }));
ok(await page.locator(".wiz-notice, .wiz-restart").first().isVisible(), "reopen says it picked up where it left off");
ok((await text(".wiz-tasks")).includes("AI build"), "the running job is shown again after reopening");
// 5. Gate escape.
await page.click(".wiz-next");
ok(await page.locator(".wiz-gate").isVisible(), "gate again");
await page.click("text=Use the quick draft instead");
eq(await page.evaluate(() => window.escaped), 1, "escape handler ran");
eq(await count(".wiz-gate"), 0, "gate gone after the escape");
ok((await text(".wiz-fields")).includes("Got: nothing"), "screen opens without the result after the escape");
// 6. Failure and retry.
await page.evaluate(() => Wizard.closeAll("x")); await page.evaluate(() => { window.mem = {}; });
await page.evaluate(() => window.start({ fail: "Server said no", durationMs: 300, estimateMs: 300 }));
await page.click(".wiz-next"); await page.click(".wiz-next");
await page.waitForSelector(".wiz-gate .wiz-field-error", { timeout: 5000 });
ok((await text(".wiz-gate")).includes("Server said no"), "gate shows the failure message");
ok(await page.locator(".wiz-gate button:has-text('Try again')").isVisible(), "Try again offered");
await page.click(".wiz-gate button:has-text('Try again')");
ok(await page.locator(".wiz-gate progress").isVisible(), "retrying shows progress again");
ok(!(await page.content()).includes(">null<"), "no stray null text");
eq(errors, [], "page errors");
await browser.close();
console.log(JSON.stringify({ problems }));
