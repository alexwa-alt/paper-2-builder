// Drives the wizard engine's page part (site/wizard.js open()) in a real browser, with Playwright.
// Called by tests/test_wizard_dom.py. Prints a JSON list of problems (empty when all is well).
// Set WIZARD_SHOTS=<folder> to also save screenshots of each screen.
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const { chromium } = require("playwright");
const problems = [];
const eq = (got, want, what) => { const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) problems.push(`${what}: got ${a}, expected ${b}`); };

const browser = await chromium.launch({ args: ["--no-sandbox"] });
const page = await browser.newPage({ viewport: { width: 1000, height: 800 } });
const errors = [];
page.on("pageerror", (e) => errors.push(e.message));
page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
await page.goto("data:text/html,<!doctype html><title>t</title><body><button id='opener'>open</button></body>");
await page.addStyleTag({ content: readFileSync(join(SITE, "styles.css"), "utf8") });
await page.addScriptTag({ content: readFileSync(join(SITE, "wizard.js"), "utf8") });

await page.evaluate(() => {
  window.finished = null; window.exits = [];
  window.mem = {};
  window.storage = { get: (k) => window.mem[k] ?? null, set: (k, v) => { window.mem[k] = v; }, remove: (k) => { delete window.mem[k]; } };
  window.def = {
    id: "demo", version: 1, title: "Build a test", finishLabel: "Build it", busyLabel: "Building…",
    steps: [
      { id: "kind", title: "What kind of test?", help: "Pick the paper.", fields: [
        { type: "choice", name: "kind", label: "Paper", options: [
          { value: "p2", label: "Paper 2", description: "Multiple choice" }, { value: "p4", label: "Paper 4", description: "Theory" }] }] },
      { id: "size", title: "How big?", help: (a) => `A ${a.kind} paper.`, fields: [
        { type: "number", name: "count", label: "Questions", min: 5, max: 40, integer: true, default: 20, unit: "questions", presets: [10, 40] },
        { type: "text", name: "title", label: "Title", required: false, hint: "Printed on the cover." },
        { type: "toggle", name: "several", label: "Several classes sit it" },
        { type: "note", text: (a) => (a.several ? "We will make versions." : "") },
      ] },
      { id: "versions", title: "Versions", skip: (a) => !a.several, fields: [
        { type: "select", name: "v", label: "How many", options: [{ value: 1, label: "One" }, { value: 2, label: "Two" }] }] },
      { id: "topics", title: "Topics", fields: [{ type: "multi", name: "topics", label: "Topics", min: 1,
        options: ["A", "B", "C", "D"].map((x) => ({ value: x, label: "Topic " + x, group: x < "C" ? "First half" : "Second half" })) }] },
      { id: "confirm", title: "Check and build", fields: [{ type: "summary", rows: (a) => [["Paper", a.kind], ["Topics", a.topics || []], ["Questions", a.count]] }] },
    ],
    onFinish: async (a) => { await new Promise((r) => setTimeout(r, 50)); if (window.failOnce) { window.failOnce = false; throw new Error("network down"); } window.finished = a; return { n: 3 }; },
    done: { title: "Your test is ready", text: (r) => `${r.n} files made.`, closeLabel: "Close" },
  };
  window.start = () => Wizard.open(window.def, { storage: window.storage, onExit: (e) => window.exits.push(e.reason) });
});

const ok = (c, what) => { if (!c) problems.push(what); };
const shot = async (name) => { if (process.env.WIZARD_SHOTS) await page.screenshot({ path: join(process.env.WIZARD_SHOTS, `${name}.png`) }); };
const text = (sel) => page.locator(sel).first().innerText();
const visible = (sel) => page.locator(sel).first().isVisible();

await page.click("#opener");
await page.evaluate(() => window.start());
eq(await text(".wiz-title"), "What kind of test?", "first screen title");
eq(await text(".wiz-count"), "Step 1 of 4", "step count (the skipped versions screen is left out)");
eq(await page.evaluate(() => document.activeElement.className), "wiz-title", "focus goes to the heading");
eq(await page.locator(".wiz-back").isDisabled(), true, "Back is disabled on the first screen");
await shot("1-choice");

eq(await page.evaluate(() => /null|undefined/.test(document.querySelector(".wiz").innerText)), false, "no stray null/undefined text on screen");
// Next with nothing chosen shows an error beside the field and keeps us here.
await page.click(".wiz-next");
eq(await text(".wiz-field-error:not([hidden])"), "Please choose an option for “Paper”.", "required choice message");
eq(await text(".wiz-title"), "What kind of test?", "still on screen 1 after an error");
await shot("1b-error");
await page.getByText("Paper 4", { exact: false }).first().click();
eq(await visible(".wiz-field-error:not([hidden])"), false, "error clears when the field is changed");
await page.click(".wiz-next");
eq(await text(".wiz-title"), "How big?", "moves to screen 2");
eq(await text(".wiz-help"), "A p4 paper.", "help can be a function of the answers");
eq(await page.inputValue("#wiz-1-count") , "20", "default shown");

// Dynamic note and the count updating without losing the typed text.
await page.fill("input[type=text]", "Term 2");
await page.check("input[type=checkbox]");
eq(await text(".wiz-note"), "We will make versions.", "note updates as answers change");
eq(await page.inputValue("input[type=text]"), "Term 2", "typed text survives a dynamic update");
eq(await text(".wiz-count"), "Step 2 of 5", "the versions screen now counts");
await page.click(".wiz-preset >> text=40");
eq(await page.inputValue("#wiz-1-count"), "40", "preset button fills the number");
await page.fill("#wiz-1-count", "99");
await page.click(".wiz-next");
eq(await text(".wiz-field-error:not([hidden])"), "“Questions” must be at most 40.", "number max message");
await page.fill("#wiz-1-count", "12");
await shot("2-size");
await page.keyboard.press("Enter");                         // Enter in a number box goes on
eq(await text(".wiz-title"), "Versions", "Enter advances");

// Back goes to the real previous screen; Next remembers answers.
await page.click(".wiz-back");
eq(await text(".wiz-title"), "How big?", "Back");
eq(await page.inputValue("#wiz-1-count"), "12", "answers survive Back");
await page.click(".wiz-next");
await page.selectOption("select", { index: 2 });
await page.click(".wiz-next");
eq(await text(".wiz-title"), "Topics", "select then next");

// Saved progress: exit, reopen, and we are back here with a notice.
await page.click(".wiz-exit");
eq(await page.locator(".wiz").count(), 0, "Exit closes the wizard");
eq(await page.evaluate(() => window.exits), ["exit"], "onExit is told why");
await page.evaluate(() => window.start());
eq(await text(".wiz-title"), "Topics", "reopening resumes where we left off");
eq(await visible(".wiz-notice"), true, "resume notice is shown");

// Multi-choice: Tick all appears for 4+ options.
await page.click(".wiz-next");
eq(await text(".wiz-field-error:not([hidden])"), "Please choose at least 1 for “Topics”.", "multi min message");
eq(await page.locator(".wiz-group-head").allInnerTexts(), ["First half", "Second half"], "an option's group gives a heading above its first option");
await page.click("text=Tick all");
eq(await page.locator(".wiz-option input:checked").count(), 4, "Tick all");
await page.click("text=Clear");
await page.getByText("Topic B").click();
await page.getByText("Topic D").click();
await shot("4-multi");
await page.click(".wiz-next");
eq(await text(".wiz-title"), "Check and build", "last screen");
eq(await text(".wiz-next"), "Build it", "last button uses finishLabel");
eq((await text(".wiz-summary")).replace(/\s+/g, " "), "Paper p4 Topics B, D Questions 12", "summary rows");
await shot("5-summary");

// A failure keeps the answers and lets us try again.
await page.evaluate(() => { window.failOnce = true; });
await page.click(".wiz-next");
await page.waitForFunction(() => document.querySelector(".wiz-error")?.textContent.includes("network down"));
eq(await page.locator(".wiz-next").isEnabled(), true, "Next re-enabled after a failure");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Your test is ready')");
eq(await text(".wiz-help"), "3 files made.", "done screen text");
eq(await page.evaluate(() => window.finished.topics), ["B", "D"], "onFinish got the answers");
eq(await visible(".wiz-back"), false, "no Back on the done screen");
eq(await page.evaluate(() => Object.keys(window.mem).length), 0, "saved progress is cleared after finishing");
await shot("6-done");
await page.click(".wiz-next");
eq(await page.locator(".wiz").count(), 0, "Close closes");
eq(await page.evaluate(() => window.exits.at(-1)), "finish", "onExit reason is finish");
eq(await page.evaluate(() => document.body.classList.contains("wizard-open")), false, "page scrolling restored");

// Escape closes; Start again resets.
await page.evaluate(() => window.start());
await page.getByText("Paper 2").click();
await page.click(".wiz-next");
await page.keyboard.press("Escape");
eq(await page.locator(".wiz").count(), 0, "Escape closes");
await page.evaluate(() => window.start());
await page.click(".wiz-restart");
eq(await page.locator("input:checked").count(), 0, "Start again clears answers");

// A wizard that keeps its finished screen: finishing stores it, reopening shows it again, and "Start a new test" begins afresh.
await page.setViewportSize({ width: 1000, height: 800 });
await page.evaluate(() => {
  window.mem = {}; window.def.done.keep = true; window.exits = [];
  window.wizStatus = () => Wizard.status("demo", window.storage);
});
eq(await page.evaluate(() => window.wizStatus()), "", "nothing saved: no status");
await page.evaluate(() => window.start());
await page.getByText("Paper 2").click();
await page.click(".wiz-next");
await page.click(".wiz-exit");
eq(await page.evaluate(() => window.wizStatus()), "progress", "answers saved part-way: status is progress");
// seed the last screen, then finish
await page.evaluate(() => { window.mem["qbank.wizard.demo"] = JSON.stringify({ id: "demo", version: 1, stepId: "confirm", history: ["kind", "size", "topics"], answers: { kind: "p4", count: 12, topics: ["B", "D"] } }); window.start(); });
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Your test is ready')");
eq(await page.evaluate(() => JSON.parse(window.mem["qbank.wizard.demo.done"])), { n: 3 }, "the finished screen is kept");
eq(await page.evaluate(() => window.wizStatus()), "done", "status is done after finishing");
// done.back: true gives the finished screen a Back button to the last screen, with the answers still there.
eq(await visible(".wiz-back"), false, "no Back unless the wizard asks for it");
await page.evaluate(() => { window.def.done.back = true; });
await page.click(".wiz-next");
await page.evaluate(() => { window.mem["qbank.wizard.demo"] = JSON.stringify({ id: "demo", version: 1, stepId: "confirm", history: ["kind", "size", "topics"], answers: { kind: "p4", count: 12, topics: ["B", "D"] } }); window.start(); });
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Your test is ready')");
eq(await visible(".wiz-back"), true, "with done.back there is a Back button after finishing");
await page.click(".wiz-back");
eq(await visible(".wiz-exit"), true, "Back returns to the questions (Exit is back)");
eq(await page.evaluate(() => window.wizStatus()), "progress", "and the wizard is in progress again");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Your test is ready')");
eq(await page.evaluate(() => window.wizStatus()), "done", "going forward again finishes again");
await page.click(".wiz-next");
await page.evaluate(() => window.start());
await page.waitForSelector(".wiz-title:has-text('Your test is ready')");
eq(await visible(".wiz-back"), false, "reopened from the question bank there is nothing to go back to, so no Back");
await page.evaluate(() => { window.def.done.back = false; });
await page.click(".wiz-next");
await page.evaluate(() => window.start());
await page.waitForSelector(".wiz-title:has-text('Your test is ready')");
eq(await text(".wiz-help"), "3 files made.", "reopening shows the finished screen again");
ok(/last test/.test(await text(".wiz-notice")), "with a note saying what it is");
eq(await visible(".wiz-exit"), false, "no Exit on it");
await page.click(".wiz-restart");
eq(await text(".wiz-title"), "What kind of test?", "Start a new test goes back to the first screen");
eq(await visible(".wiz-exit"), true, "Exit is back");
eq(await page.evaluate(() => window.wizStatus()), "", "and nothing is kept any more");
await page.keyboard.press("Escape");

// Opening a second wizard replaces the first rather than stacking.
await page.evaluate(() => { window.start(); window.start(); });
eq(await page.locator(".wiz").count(), 1, "only one wizard at a time");

// Tab stays inside the wizard.
for (let i = 0; i < 12; i++) await page.keyboard.press("Tab");
eq(await page.evaluate(() => !!document.activeElement.closest(".wiz")), true, "focus stays inside");

// Phone width and a mistake in a definition.
await page.setViewportSize({ width: 380, height: 700 });
await shot("7-phone");
eq(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), true, "no sideways scrolling on a phone");
eq(await page.evaluate(() => { try { Wizard.open({ id: "bad", steps: [] }); return "no error"; } catch (e) { return e.message; } }), 'Wizard "bad" has no steps.', "bad definition is reported");

await browser.close();
for (const e of errors) problems.push(`page error: ${e}`);
console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
