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
    async privateQuestions(bank) { return bank === "physics-p2" ? ["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"].map((id) => ({ ...mk(id), status: "reserved" })) : []; },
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
const ok = (c, what) => { if (!c) problems.push(what); };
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
await page.waitForSelector(`.wiz-title:has-text("What's on the test?")`);
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 60000 });
eq(await page.locator(".wiz-count").innerText(), "Step 2 of 10", "ten screens to begin with (the sitting screen joins once the draft holds a reserved question)");
await page.getByText("Only some topics").click();
await page.click(".wiz-next");
eq(await vis(page, ".wiz-field-error:not([hidden])"), true, "some topics needs a topic");
const labels = await page.locator(".wiz-option").allInnerTexts();
if (!labels.some((t) => /Motion/i.test(t))) problems.push(`topic list should include Motion: ${labels.join(" | ")}`);
ok(labels.some((t) => /Whole unit: (Nuclear|Space|Radioactiv)/i.test(t)), `units that Paper 6 lacks (nuclear, space) can still be chosen: ${labels.filter((t) => /Whole unit/.test(t)).join(" | ")}`);
ok(labels.some((t) => /Paper 2: \d+, Paper 4: \d+/.test(t)), "each topic shows its questions over all the papers");
// Subtopics: each unit has a heading, a "whole unit" choice and its subtopics under it.
ok((await page.locator(".wiz-group-head").count()) >= 2, "the topic list is grouped by unit");
ok(labels.some((t) => /Whole unit/.test(t)), "each unit can be chosen whole");
ok(labels.some((t) => /^1\.2 /.test(t.trim())), `a subtopic such as 1.2 is on offer: ${labels.slice(0, 6).join(" | ")}`);
await page.locator(".wiz-option", { hasText: /^\s*1\.2 / }).first().click();
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('What should be in the test?')");
eq(await page.evaluate(() => [...document.querySelectorAll("#u-topics [data-usec]:checked")].map((b) => b.dataset.usec)), ["1.2"], "one subtopic ticks only that subtopic in the builder");
await page.click(".wiz-back");
await page.waitForSelector(`.wiz-title:has-text("What's on the test?")`);
await page.locator(".wiz-option", { hasText: /^\s*1\.2 / }).first().click();         // untick it again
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
await page.locator(".wiz").getByLabel("Note for the AI (optional)").fill("Don't include P = I²R: students haven't used it yet.");
// Stand-ins for the GitHub job: it records the request, and answers with the same questions but one swapped.
await page.evaluate(() => {
  window.__jobs = []; window.__hold = false;
  Staff.sendJob = async (wf, payload) => { window.__jobs.push(payload); return "T" + window.__jobs.length; };
  window.__alt = [];
  Staff.sendJob = ((orig) => async (wf, payload) => { if (wf === "alternatives.yml") { window.__alt.push(payload); return "A" + window.__alt.length; } return orig(wf, payload); })(Staff.sendJob);
  Vault.altResult = async () => ({ items: [], usage: { usd: 0.02, calls: 1 } });
  Vault.build = async (t) => {
    if (window.__hold) return null;
    const p = window.__jobs[+t.slice(1) - 1], sl = p.shortlist, n = p.target.count;
    const order = sl.slice(0, n), out = order.pop();
    order.push(sl[n]);
    return { mode: "build", order, swaps: [{ out, in: sl[n], why: "a better fit" }], concerns: [], usage: { usd: 0.06 }, reasons: {} };
  };
});
await page.click(".wiz-next");
eq(await page.locator(".wiz-title").innerText(), "Do you want multiple versions of this test?", "the versions question");
eq(await page.locator(".wiz").getByText("No, one version is enough").isVisible(), true, "one version is the default");
await page.click(".wiz-next");
eq(await page.locator(".wiz-title").innerText(), "How much help from the AI?", "the last choices screen starts the work");
eq(await page.locator(".wiz").getByLabel(/Let the AI choose/).isChecked(), true, "AI help is on by default");
eq(await page.evaluate(() => window.__jobs.length), 0, "nothing is sent before the teacher presses Next");
await page.evaluate(() => { window.__hold = true; });
await page.click(".wiz-next");                                   // Start building
await page.waitForSelector(".wiz-title:has-text('Name your test')");
await page.waitForSelector(".wiz-tasks .wiz-task:has-text('AI is improving the paper')");
ok(await page.locator(".wiz-tasks").innerText().then((t) => /Quick draft/.test(t)), "the strip shows the quick draft");
await page.waitForFunction(() => window.__jobs.length === 1, null, { timeout: 30000 });
const job = await page.evaluate(() => window.__jobs[0]);
eq(job.kind, "aibuild", "the AI job is sent right after the draft");
eq(job.note, "Don't include P = I²R: students haven't used it yet.", "the teacher's note from the size screen goes to the AI");
eq(job.target, { count: 10 }, "for the 10 Paper 2 questions only (the method question is kept out)");
if (!(job.shortlist.length > 10)) problems.push("the AI gets a wider shortlist than the paper");
{
  // The cover screen reports the marks chosen and pre-fills the exam-pace time (10 questions + a method question), which the teacher can change.
  const t = normalise(await page.locator(".wiz-fields").innerText());
  ok(/Your test is \d+ marks in total \(Paper 2: 10 questions, method question: about \d+ marks?\)/.test(t), `the cover screen reports the marks: ${t}`);
  const pre = +(await page.locator(".wiz").getByLabel("Time allowed").inputValue());
  ok(pre >= 5 && pre % 5 === 0, `the time allowed is pre-filled to a multiple of 5 minutes: ${pre}`);
  await page.locator(".wiz").getByLabel("Time allowed").fill("50");
}
await page.locator(".wiz").getByLabel("Title of the test").fill("Wizard test");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Will students sit this test?')");
await page.locator(".wiz-option", { hasText: "No, it is just for me" }).click();
await page.click(".wiz-next");
// While the AI works: the teacher chooses the method question. The quick draft's own is ticked first; picking another swaps it in the paper.
await page.waitForSelector(".wiz-title:has-text('Which method question?')");
await page.waitForSelector(".wiz-method");
ok((await page.locator(".wiz-method").count()) >= 2, "a handful of method questions are offered");
ok((await page.locator(".wiz-method").first().getAttribute("class")).includes("accepted"), "the quick draft's own method question starts chosen");
ok(/quick draft's choice/.test(await page.locator(".wiz-method summary").first().innerText()), "and says so");
const second = page.locator(".wiz-method").nth(1);
const wantId = (await second.getAttribute("data-key")).split(":").slice(1).join(":");
await second.locator("summary").click();
await second.getByLabel(/Use question .* in my test/).check();
await page.waitForFunction((id) => { try { return JSON.parse(localStorage.getItem("qbank.wizard.method")).id === id; } catch { return false; } }, wantId, { timeout: 15000 });
ok((await page.locator(".wiz-method.accepted").getAttribute("data-key")).endsWith(":" + wantId), "the chosen card is marked as the one in the test");
await shot(page, "method");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Your quick draft')");
const pv = normalise(await page.locator(".wiz-fields").innerText());
if (!/Paper 2\s+10\b/.test(pv) || !/Time allowed/.test(pv)) problems.push(`the draft screen should describe the paper: ${pv}`);
await shot(page, "draft");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-gate");                         // the AI is still working: the screen waits
ok(await page.locator(".wiz-next").isDisabled(), "Next waits for the AI");
await shot(page, "gate");
await page.evaluate(() => { window.__hold = false; });
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 60000 });   // published: the screen opens by itself
const joinText = normalise(await page.locator(".wiz-fields").innerText());
if (!/differs from the quick draft: 1 question new \(.*\), 1 question dropped/.test(joinText) || !/a better fit/.test(joinText) || !/US\$0.06/.test(joinText)) problems.push(`the AI screen should compare the paper with the draft, and show the swap and cost: ${joinText}`);
ok((await page.locator(".wiz-tasks").innerText()).includes("Spent so far: US$0.06"), "the real cost shows in the strip");
await shot(page, "join");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Check the whole test')");
await page.waitForSelector(".wiz-final-q", { timeout: 30000 });
eq(await page.locator(".wiz-final-q").count(), 11, "the preview shows all 10 questions and the method question");
eq(await page.locator(".wiz-final-q .alt-side .alt-left img").count() >= 11, true, "each question's pages are on the left");
ok((await page.locator(".wiz-final-q .alt-side .alt-right").first().innerText()).includes("Answer"), "and its answer or mark scheme on the right");
ok((await page.locator(".wiz-final-q").last().locator(".alt-right img").count()) >= 1, "the method question shows its mark scheme pictures");
eq(await page.locator(".wiz-fields .preview-sec").count(), 2, "a mixed test has a heading for each section");
await shot(page, "final");
// Accept / Change under every question; Change opens a picker of other questions, and a pick takes the question's place.
eq(await page.locator(".wiz-final-q input[type=radio][value=accept]:checked").count(), 11, "every question starts on Accept");
eq(await page.locator(".wiz-final-q input[type=radio][value=change]").count(), 11, "and can be changed");
const card2 = page.locator(".wiz-final-q").nth(1);
const was2 = await card2.getAttribute("data-id");
await card2.getByLabel("Change").check();
await page.waitForSelector(".wiz-final-q:nth-of-type(2) .wiz-picker .wiz-cand, .wiz-final-q .wiz-picker:not([hidden]) .wiz-cand", { timeout: 15000 });
await card2.scrollIntoViewIfNeeded();
await shot(page, "replace");
const pick = card2.locator(".wiz-picker .wiz-cand").first();
ok((await pick.locator(".alt-left img").count()) >= 1 && (await pick.innerText()).includes("Answer"), "each candidate shows its question and answer side by side");
ok((await card2.locator(".wiz-picker h4").count()) >= 1, "candidates are grouped by where they come from");
const newId = await pick.locator("[data-use-cand]").getAttribute("data-use-cand");
await pick.locator("[data-use-cand]").click();
await page.waitForSelector(`.wiz-final-q[data-id="${newId}"] .wiz-replaced`, { timeout: 15000 });
eq(await page.locator(".wiz-final-q").count(), 11, "the replacement takes the place of the question (same number of questions)");
eq(await page.locator(".wiz-final-q").nth(1).getAttribute("data-id"), newId, "in the same position");
// Undo puts the first question back, then the same replacement is chosen again and kept.
await page.locator(".wiz-final-q").nth(1).getByText("Undo").click();
await page.waitForSelector(`.wiz-final-q[data-id="${was2}"]`, { timeout: 15000 });
eq(await page.locator(".wiz-replaced").count(), 0, "Undo removes the Replaced badge");
await page.locator(".wiz-final-q").nth(1).getByLabel("Change").check();
await page.waitForSelector(`.wiz-final-q[data-id="${was2}"] .wiz-cand`, { timeout: 15000 });
await page.locator(`.wiz-final-q[data-id="${was2}"] [data-use-cand="${newId}"]`).click();
await page.waitForSelector(`.wiz-final-q[data-id="${newId}"] .wiz-replaced`, { timeout: 15000 });
await page.click(".wiz-next");
eq(await page.locator(".wiz-title").innerText(), "Ready", "summary");
await page.click(".wiz-next");                                   // Finish
await page.waitForSelector(".wiz-title:has-text('Your paper is ready')", { timeout: 30000 });
ok(/AI-improved paper/.test(await page.locator(".wiz").innerText()), "the AI's paper is in the panel");
for (const label of ["Download PDF with mark scheme", "Download PDF without mark scheme", "Download Word with mark scheme", "Download Word without mark scheme",
  "Download mark scheme as PDF", "Download mark scheme as Word", "Make a Kahoot quiz"]) {
  // The Kahoot button appears a moment after the paper is placed (the page updates it once the questions are drawn).
  const shown = await page.getByText(label).first().waitFor({ state: "visible", timeout: 8000 }).then(() => true, () => false);
  // The Kahoot button is offered exactly when the builder's own Kahoot button is usable: how many of the randomly chosen questions
  // fit a Kahoot quiz (length limits) varies from run to run, and a paper where none fit rightly gets no button.
  const builderCan = await page.evaluate(() => { const b = document.querySelector("#download-kahoot"); return !b.hidden && !b.disabled; });
  ok(shown || (/Kahoot/.test(label) && !builderCan), `the last screen offers: ${label}`);
}
// Download without the reserved-questions pop-up, because we said it is just for us. (The Word and PDF libraries come from
// the internet, which this test blocks, so the builders are replaced by ones that record what they were asked to build.)
await page.evaluate(() => {
  window.__builds = [];
  const note = (kind, sections, o) => window.__builds.push({ kind, sections: sections.length, minutes: o.minutes, title: o.title, key: !!o.key, markOnly: !!o.markOnly, fileTag: o.fileTag,
    last: sections.at(-1).questions.at(-1).id, all: sections.flatMap((x) => x.questions.map((q) => q.id)) });
  PaperWord.build = async (sections, o) => note("word", sections, o);
  PaperPDF.buildMixed = async (sections, o) => note("pdf", sections, o);
});
const keyBox = await page.isChecked("#p-key");
for (const [label, kind, key, markOnly, fileTag] of [
  ["Download Word with mark scheme", "word", true, false, "with-mark-scheme"], ["Download Word without mark scheme", "word", false, false, "without-mark-scheme"],
  ["Download PDF with mark scheme", "pdf", true, false, "with-mark-scheme"], ["Download PDF without mark scheme", "pdf", false, false, "without-mark-scheme"],
  ["Download mark scheme as Word", "word", true, true, "mark-scheme"], ["Download mark scheme as PDF", "pdf", true, true, "mark-scheme"]]) {
  const n = await page.evaluate(() => window.__builds.length);
  await page.getByRole("button", { name: label, exact: true }).click();
  await page.waitForFunction((n) => window.__builds.length > n, n, { timeout: 30000 });
  const got = await page.evaluate((n) => window.__builds[n], n);
  eq([got.kind, got.key, got.markOnly, got.fileTag], [kind, key, markOnly, fileTag], `${label}: builds a ${kind} file ${key ? "with" : "without"} the mark scheme${markOnly ? " only" : ""}`);
}
const word = (await page.evaluate(() => window.__builds[0]));
eq(word.minutes, 50, "the time the teacher set is the time on the cover page");
eq({ sections: word.sections, title: word.title }, { sections: 2, title: "Wizard test" }, "the file is built from the paper in the panel (two sections), with the title");
eq(word.last, wantId, "the method question the teacher chose ends the paper");
ok(word.all.includes(newId) && !word.all.includes(was2), "the question the teacher swapped in is in the downloaded paper, and the old one is not");
eq(await page.isChecked("#p-key"), keyBox, "downloading without the mark scheme leaves the panel's own tick box alone");
// Back from the finished screen: to the "Ready" screen (answers intact), and forward again to the same finished screen.
eq(await vis(page, ".wiz-back"), true, "the finished screen has a Back button");
await page.click(".wiz-back");
eq(await page.locator(".wiz-title").innerText(), "Ready", "Back goes to the Ready screen");
eq((await page.locator(".wiz-next").innerText()).trim(), "View export formats", "whose button says what happens next");
eq(await vis(page, ".wiz-exit"), true, "the Exit button is back");
ok(/Wizard test/.test(await page.locator(".wiz-fields").innerText()), "the summary still shows the answers");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Your paper is ready')", { timeout: 30000 });
await page.getByText("Download PDF with mark scheme").first().waitFor({ state: "visible", timeout: 8000 });
eq(await vis(page, "#use-dialog"), false, "the sitting answer was used, so no pop-up");
await page.click(".wiz-next");
await page.waitForSelector("#hub", { state: "hidden" });
eq(await page.locator("#paper-list > li:not(.sec-head)").count(), 11, "10 AI-chosen questions and the method question");
eq(await page.inputValue("#p-title"), "Wizard test", "the title was used");
eq(await page.isChecked("#p-cover"), true, "the cover page option was used");
eq(await vis(page, "#mixed-bar"), true, "Paper 2 plus a method question is a mixed test");
eq(await page.evaluate(() => window.__jobs.length), 1, "only one AI job was sent");

// Back to the wizard from the question bank: a link in the top bar brings back the finished screen.
eq(await vis(page, "#back-to-wizard"), true, "the question bank has a link back to Build a test");
eq((await page.locator("#back-to-wizard").innerText()).trim(), "Build a test", "it says so");
await page.click("#back-to-wizard");
await page.waitForSelector(".wiz-title:has-text('Your paper is ready')");
ok(/last test/.test(await page.locator(".wiz-notice").innerText()), "the finished screen comes back, saying it is the last test");
await page.getByText("Download PDF with mark scheme").first().waitFor({ state: "visible", timeout: 8000 });
await page.click(".wiz-next");                                   // Go to the question bank
await page.waitForSelector(".wiz", { state: "detached" });
eq(await vis(page, "#back-to-wizard"), true, "and the link stays");

// A second run: the AI never finishes, so the teacher uses the quick draft instead. The staff home card says there is a finished test.
await page.click("#switch-role");
ok(/last test is ready/.test(await page.locator('[data-card="build-test"]').innerText()), "the Build a test card says the last test is ready");
await page.click('[data-card="build-test"]');
await page.click(".wiz-restart");                                // Start a new test
await page.waitForSelector(".wiz-title:has-text('Which subject')");
await page.click(".wiz-exit");
eq(await vis(page, "#back-to-wizard"), false, "no link while nothing is saved");
await page.click('[data-card="build-test"]');
await page.waitForSelector(".wiz-title:has-text('Which subject')");
await page.evaluate(() => {
  window.__hold = true;
  // A variant bank that already holds one rewrite of every structured question (the real bank is encrypted and on GitHub).
  AltAI.stored = (book, qid, base, kind) => [{ id: "fake-" + qid, base, kind, status: "pending", solve: "agree", structured: true, pages: [], ms: [], changed: ["2 → 3"], notes: [], score: [1, 1] }];
});
await page.click(".wiz-next");
await page.waitForSelector(`.wiz-title:has-text("What's on the test?")`);
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 60000 });
// Leaving part-way: the staff home card and the question bank's link both say "Continue".
await page.click(".wiz-exit");
ok(/^Continue: Build a test/.test(await page.locator('[data-card="build-test"]').innerText()), "the card says Continue when answers are saved");
await page.click('[data-card="build-test"]');
await page.waitForSelector(".wiz-title:has-text('What')");
ok(/Picked up where you left off/.test(await page.locator(".wiz-notice").innerText()), "and the wizard picks up where it was left");
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 60000 });
await page.click(".wiz-next");
await page.locator(".wiz").getByLabel(/Paper 4,/).fill("20");
await page.click(".wiz-next");
await page.locator(".wiz-option", { hasText: "Yes, make extra versions" }).click();
await page.locator(".wiz").getByLabel("AI: new numbers").check();
await shot(page, "versions");
await page.click(".wiz-next");
await page.locator(".wiz").getByLabel(/Let the AI choose/).check();
await page.click(".wiz-next");
await page.click(".wiz-next");                                   // title
// (no sitting screen here: this Paper 4 test holds no reserved question, so nothing is sent to the AI that students could have seen)
eq(await page.locator(".wiz-title").innerText(), "Alternative questions we already have", "no reserved question in the draft, so the sitting screen is skipped");
// Extra versions with new numbers: first the rewrites already on file, side by side with the originals, then the shuffle plan.
await page.waitForSelector(".wiz-title:has-text('Alternative questions we already have')");
await page.waitForSelector(".wiz-fields .alt-side", { timeout: 30000 });
ok((await page.locator(".wiz-fields .alt-side .alt-left .alt-orig").count()) >= 1, "each question shows its original on the left");
ok((await page.locator(".wiz-fields .alt-side .alt-right .alt-variant").count()) >= 1, "and the rewrite on the right");
ok(/0 accepted/.test(await page.locator(".wiz-fields summary").first().innerText()), "nothing is accepted until the teacher says so");
await shot(page, "onfile");
await page.locator(".wiz-fields .alt-variant").first().getByLabel(/Use this wording/).check();
ok(/1 accepted/.test(await page.locator(".wiz-fields summary").first().innerText()), "ticking a rewrite accepts it");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('How the versions differ')");
await page.waitForSelector(".wiz-fields .alt-table", { timeout: 30000 });
ok((await page.locator(".wiz-fields .alt-table tbody tr").count()) >= 2, "the plan shows a row for each version");
const seed0 = await page.evaluate(() => JSON.parse(localStorage.getItem("qbank.alt.v1") || "{}").seed);
await page.locator("[data-wreshuffle]").click();
await page.waitForFunction((s0) => { try { return JSON.parse(localStorage.getItem("qbank.alt.v1")).seed !== s0; } catch { return false; } }, seed0, { timeout: 15000 });
await page.waitForSelector(".wiz-fields .alt-table");
await shot(page, "plan");
await page.click(".wiz-next");                                   // draft
await page.waitForSelector(".wiz-title:has-text('Your quick draft')");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-gate");
await page.click("text=Use the quick draft instead");
await page.waitForSelector(".wiz-gate", { state: "detached" });
ok(/quick draft/i.test(await page.locator(".wiz-fields").innerText()), "the escape keeps the quick draft");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Alternative questions')");
await page.waitForSelector(".wiz-gate", { state: "detached", timeout: 90000 });    // the top-up finishes
const rw = normalise(await page.locator(".wiz-fields").innerText());
if (!/ready/.test(rw)) problems.push(`the rewrites screen should report: ${rw}`);
const altJobs = await page.evaluate(() => window.__alt);
ok(altJobs.length >= 1 && altJobs.every((j) => j.kind === "alternatives" && j.items.every((it) => it.kinds[0] === "numbers" && it.want === 1)), `rewrite jobs should ask for new numbers: ${JSON.stringify(altJobs).slice(0, 200)}`);
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Check the whole test')");
await page.waitForSelector(".wiz-final-q", { timeout: 30000 });
ok((await page.locator(".wiz-final-q .alt-right .alt-variant").count()) >= 1, "the rewrite accepted for the extra version is shown beside its question");
ok(/Version B uses this wording/.test(await page.locator(".wiz-fields").innerText()), "and says which version uses it");
await page.click(".wiz-next");
eq(await page.locator(".wiz-title").innerText(), "Ready", "summary");
ok(/Versions 2 \(A to B\)/.test(normalise(await page.locator(".wiz-summary").innerText())), "the summary lists the versions");
await page.click(".wiz-next");
await page.waitForSelector(".wiz-title:has-text('Your paper is ready')", { timeout: 30000 });
ok(/quick draft/i.test(await page.locator(".wiz").innerText()), "the quick draft is in the panel");
eq(await vis(page, "#back-to-wizard"), true, "the link is there again once a test is finished");
await page.getByText("Review and download the extra versions").click();
await page.waitForSelector("#alt:not([hidden])");
eq(await page.isChecked("#alt-numbers"), true, "the versions view opens with new numbers ticked");
await page.waitForSelector("#alt-ai .alt-aiq", { timeout: 30000 });
ok(/1 accepted/.test(await page.locator("#alt-ai .alt-aiq summary").first().innerText()), "the rewrite accepted in the wizard is already accepted in the versions view");
eq(await page.evaluate(() => JSON.parse(localStorage.getItem("qbank.alt.v1")).alternatives), 1, "and one extra version");
await page.click("#alt-close");
const items2 = await page.locator("#paper-list > li:not(.sec-head)").count();
if (items2 < 1) problems.push("the quick draft should be in the panel");
eq(errors, [], "no page errors");
await page.context().close();
await browser.close(); server.close();
console.log(JSON.stringify({ problems }));
