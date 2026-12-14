// Checks site/wiztasks.js (background tasks for wizards) in Node with a fake clock and fake jobs: starting once, progress,
// results, failures and retries, timeouts, cancelling, going stale when an answer changes (and current again when it is put
// back), saved state and resuming after a reload, and the running total of spending. Called by tests/test_wizard.py.
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const T = require(join(dirname(fileURLToPath(import.meta.url)), "..", "site", "wiztasks.js"));
const problems = [];
const eq = (got, want, what) => { const a = JSON.stringify(got), b = JSON.stringify(want); if (a !== b) problems.push(`${what}: got ${a}, expected ${b}`); };
const near = (got, want, tol, what) => { if (!(Math.abs(got - want) <= tol)) problems.push(`${what}: got ${got}, expected about ${want}`); };
const throws = (fn, what) => { try { fn(); problems.push(`${what}: did not throw`); } catch { /* expected */ } };

// A fake clock: now(), and timers that only fire when the test moves time forward.
function makeClock() {
  let t = 1000, id = 0;
  const q = new Map();
  const flush = async () => { for (let i = 0; i < 8; i++) await Promise.resolve(); };
  return {
    now: () => t,
    timers: { set: (f, ms) => { q.set(++id, { at: t + ms, f }); return id; }, clear: (i) => q.delete(i) },
    async advance(ms) {
      const target = t + ms;
      for (;;) {
        await flush();
        const next = [...q.entries()].filter(([, v]) => v.at <= target).sort((a, b) => a[1].at - b[1].at || a[0] - b[0])[0];
        if (!next) break;
        q.delete(next[0]); t = Math.max(t, next[1].at); next[1].f();
      }
      t = target;
      await flush();
    },
    pending: () => q.size,
  };
}

function setup(jobOpts = {}, extra = {}) {
  const clock = makeClock();
  const answers = { topics: ["a"], size: 40, title: "x" };
  const saved = [];
  const def = T.fakeTask({ label: "AI build", dependsOn: ["topics", "size"], durationMs: 60000, estimateMs: 120000, estimateUsd: 0.05, now: clock.now, timers: clock.timers, ...jobOpts });
  const defs = { build: def, ...(extra.defs || {}) };
  const m = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => answers, save: (s) => saved.push(s) });
  return { clock, answers, saved, def, defs, m };
}

// Definition mistakes are caught.
throws(() => T.createTaskManager({ x: { label: "x" } }), "a task needs start and wait");
throws(() => T.createTaskManager({ x: { start() {}, wait() {} } }), "a task needs a label");
throws(() => T.createTaskManager({ x: { label: "x", start() {}, wait() {}, dependsOn: "size" } }), "dependsOn must be a list");
throws(() => setup().m.start("nope"), "an unknown task");

// The progress curve: starts at 0, rises, slows, never reaches 100%.
eq(T.curve(0), 0, "curve at the start");
near(T.curve(180000 * 0.6 * 1), 1 - Math.exp(-1), 1e-9, "curve shape");
eq(T.curve(1e12), 0.95, "curve never reaches 100%");
near(T.curve(120000, 120000), 0.81, 0.01, "about 80% at the typical time");

// Never started.
{
  const { m } = setup();
  eq(m.get("build").status, "idle", "idle before it starts");
  eq([m.usable("build"), m.all().length, m.anyRunning()], [false, 0, false], "nothing started yet");
  eq(m.spent(), { usd: 0, estimated: false }, "nothing spent yet");
}

// A normal run.
{
  const { m, clock, def } = setup({ usd: 0.07 });
  const events = [];
  m.subscribe((e) => events.push(e.type));
  m.start("build");
  await clock.advance(0);
  eq(m.get("build").status, "running", "running after start");
  eq([def.stats.start, def.stats.wait], [1, 1], "the job was sent once and followed once");
  eq(m.get("build").note, "working", "report() reaches the status");
  eq(m.spent(), { usd: 0.05, estimated: true }, "the estimate counts as spent once started");
  await clock.advance(30000);
  const mid = m.get("build");
  eq(mid.status, "running", "still running half way");
  near(mid.progress, 1 - Math.exp(-30000 / 72000), 1e-6, "progress follows the curve");
  eq([mid.remainingMs, mid.overdue], [90000, false], "time left");
  eq(m.usable("build"), false, "not usable while running");
  await clock.advance(30001);
  eq(m.get("build").status, "done", "done when the job finishes");
  eq([m.usable("build"), m.result("build").value, m.get("build").progress], [true, "result 1", 1], "usable, with its result");
  eq(m.spent(), { usd: 0.07, estimated: false }, "the real cost replaces the estimate");
  eq(m.anyRunning(), false, "nothing running now");
  eq(clock.pending(), 0, "the timeout timer is cleared when it finishes");
  eq(events, ["start", "note", "done"], "events");
  // Starting again with the same answers does nothing.
  m.start("build");
  await clock.advance(0);
  eq(def.stats.start, 1, "same answers, so it is not sent again");
}

// Stale: an answer it depends on changes (a different one does not matter), and it is current again if put back.
{
  const { m, clock, answers, def } = setup();
  m.start("build");
  await clock.advance(61000);
  eq(m.usable("build"), true, "done and usable");
  answers.title = "other";
  eq(m.check(), [], "an answer it does not depend on changes nothing");
  eq(m.usable("build"), true, "still usable");
  answers.size = 50;
  eq(m.check(), ["build"], "an answer it depends on makes it stale");
  eq([m.usable("build"), m.get("build").stale, m.staleKeys()], [false, true, ["build"]], "stale: not usable");
  eq(m.result("build"), undefined, "a stale result is not handed out");
  eq(m.check(), [], "only reported once");
  answers.size = 40;
  m.check();
  eq([m.usable("build"), m.staleKeys()], [true, []], "put the answer back and it is current again");
  answers.size = 60;
  m.check();
  m.start("build");
  await clock.advance(0);
  eq(def.stats.start, 2, "starting a stale task sends a new job");
  await clock.advance(61000);
  eq([m.usable("build"), m.result("build").value], [true, "result 2"], "the new result is the one used");
}

// A result that arrives for an old run is ignored; a stale-while-running job is still followed.
{
  const { m, clock, answers, def } = setup({ durationMs: 60000 });
  m.start("build");
  await clock.advance(10000);
  answers.size = 99;
  m.check();
  eq(m.get("build").status, "running", "a stale job keeps running (it is already paid for)");
  m.start("build");                                  // restart for the new answers while the old one is still going
  await clock.advance(0);
  eq(def.stats.start, 2, "restarted");
  await clock.advance(51000);                        // the OLD job finishes now; the new one is not due yet
  eq(m.get("build").status, "running", "the old job's result does not complete the new run");
  await clock.advance(20000);
  eq([m.usable("build"), m.result("build").value], [true, "result 2"], "only the new run's result counts");
}

// Failure and retry.
{
  const { m, clock } = setup({ fail: "network down" });
  m.start("build");
  await clock.advance(61000);
  const v = m.get("build");
  eq([v.status, v.error, m.usable("build")], ["failed", "network down", false], "failure is reported");
  m.retry("build");
  await clock.advance(0);
  eq(m.get("build").status, "running", "retry starts again");
}
{
  // start() itself throws
  const clock = makeClock();
  const m = T.createTaskManager({ x: { label: "x", start: async () => { throw new Error("no token"); }, wait: async () => 1 } }, { now: clock.now, timers: clock.timers });
  m.start("x");
  await clock.advance(0);
  eq([m.get("x").status, m.get("x").error], ["failed", "no token"], "a job that cannot be sent fails with the reason");
}

// Timeout.
{
  const { m, clock } = setup({ durationMs: 1e9, timeoutMs: 600000 });
  m.start("build");
  await clock.advance(599000);
  eq(m.get("build").status, "running", "running just before the limit");
  await clock.advance(2000);
  eq([m.get("build").status, m.get("build").error], ["failed", "It has not finished after 10 minutes."], "times out");
}

// Cancel.
{
  const { m, clock, def } = setup();
  m.start("build");
  await clock.advance(1000);
  m.cancel("build");
  eq([m.get("build").status, def.stats.cancel], ["cancelled", 1], "cancelled, and the job is told");
  await clock.advance(120000);
  eq(m.get("build").status, "cancelled", "a cancelled job's result is ignored");
  eq(clock.pending(), 0, "no timers left");
}

// Saved state: pause (the wizard is closed), restore into a new manager (reloaded), resume.
{
  const { m, clock, answers, saved, def, defs } = setup({ usd: 0.06 });
  m.start("build");
  await clock.advance(20000);
  m.pause();
  await clock.advance(100000);                     // the job finishes while nobody is following it
  eq(m.get("build").status, "running", "paused tasks stay running in the saved state");
  const snap = JSON.parse(JSON.stringify(saved[saved.length - 1]));
  eq(Object.keys(snap.build).sort(), ["error", "estimateUsd", "fp", "finishedAt", "handle", "note", "stale", "startedAt", "status", "usd"].sort(), "what is saved (no result)");
  eq(snap.build.handle.id, 1, "the handle is saved");
  const m2 = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => answers });
  m2.restore(snap);
  eq(m2.get("build").status, "running", "restored as running");
  m2.resume();
  await clock.advance(0);
  eq(def.stats.start, 1, "resuming does not send the job again");
  eq(def.stats.wait, 2, "resuming follows the same job");
  eq([m2.usable("build"), m2.result("build").value, m2.get("build").usd], [true, "result 1", 0.06], "the job's result is picked up after a reload");
}
{
  // a task that was done when saved: its result is fetched again (not kept in saved state), unless persistResult is on
  const { m, clock, answers, saved, defs } = setup();
  m.start("build");
  await clock.advance(61000);
  const snap = JSON.parse(JSON.stringify(saved[saved.length - 1]));
  eq(snap.build.status, "done", "saved as done");
  const m2 = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => answers });
  m2.restore(snap);
  eq([m2.get("build").status, m2.get("build").refetch, m2.usable("build")], ["running", true, false], "its result is being fetched again");
  m2.resume();
  await clock.advance(0);
  eq([m2.usable("build"), m2.result("build").value], [true, "result 1"], "and arrives");
}
{
  const clock = makeClock();
  const answers = { size: 1 };
  const saved = [];
  const defs = { k: T.fakeTask({ label: "k", dependsOn: ["size"], durationMs: 10, persistResult: true, result: "kept", now: clock.now, timers: clock.timers }) };
  const m = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => answers, save: (s) => saved.push(s) });
  m.start("k");
  await clock.advance(50);
  const snap = JSON.parse(JSON.stringify(saved[saved.length - 1]));
  eq(snap.k.result.value, "kept", "persistResult keeps the result");
  const m2 = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => answers });
  m2.restore(snap);
  eq([m2.usable("k"), m2.result("k").value, defs.k.stats.wait], [true, "kept", 1], "restored as done with no second fetch");
}
{
  // saved while the job was still being sent: no handle, so it cannot be followed
  const { m, clock, defs, answers } = setup();
  const m2 = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => answers });
  m2.restore({ build: { status: "running", fp: m.fingerprint("build"), handle: null, startedAt: 1, estimateUsd: 0.05 } });
  m2.resume();
  eq([m2.get("build").status, m2.get("build").error.includes("interrupted")], ["failed", true], "a job with no saved handle is reported as interrupted");
}
{
  // answers that changed while the wizard was closed: the restored task is stale
  const { m, clock, defs, answers, saved } = setup();
  m.start("build");
  await clock.advance(61000);
  const snap = JSON.parse(JSON.stringify(saved[saved.length - 1]));
  const m2 = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => ({ ...answers, size: 7 }) });
  m2.restore(snap);
  eq(m2.staleKeys(), ["build"], "restored task is stale when its answers differ now");
  eq(m2.restore({ build: { status: "done" } }), undefined, "restoring twice changes nothing");
  eq(m2.get("build").stale, true, "still stale");
}

// Two tasks together; spending adds up; the order follows the definition.
{
  const clock = makeClock();
  const answers = { a: 1, b: 1 };
  const defs = {
    first: T.fakeTask({ label: "first", dependsOn: ["a"], durationMs: 30000, estimateUsd: 0.05, usd: 0.04, now: clock.now, timers: clock.timers }),
    second: T.fakeTask({ label: "second", dependsOn: ["b"], durationMs: 90000, estimateUsd: 0.5, now: clock.now, timers: clock.timers }),
  };
  const m = T.createTaskManager(defs, { now: clock.now, timers: clock.timers, getAnswers: () => answers });
  m.start("second"); m.start("first");
  await clock.advance(0);
  eq(m.all().map((v) => v.key), ["first", "second"], "listed in definition order");
  eq(m.spent(), { usd: 0.55, estimated: true }, "both estimates");
  await clock.advance(31000);
  eq([m.usable("first"), m.usable("second"), m.anyRunning()], [true, false, true], "they finish independently");
  eq(m.spent(), { usd: 0.54, estimated: true }, "one real cost and one estimate");
  answers.a = 2;
  eq(m.check(), ["first"], "only the task that depends on the changed answer goes stale");
  eq([m.usable("second"), m.get("second").stale], [false, false], "the other is untouched (still running, not stale)");
  await clock.advance(60000);
  eq([m.usable("second"), m.staleKeys()], [true, ["first"]], "second finishes; first stays stale");
}

// A faulty listener does not stop anything.
{
  const { m, clock } = setup();
  m.subscribe(() => { throw new Error("boom"); });
  m.start("build");
  await clock.advance(61000);
  eq(m.usable("build"), true, "a throwing listener is ignored");
}

// A task with startAfter starts by itself when the one it follows finishes: once, only for a result that is current, and not after a failure.
{
  const { m, clock, answers, defs } = setup({}, { defs: { next: T.fakeTask({ label: "Next", dependsOn: ["topics", "size"], durationMs: 1000, now: () => 0, timers: { set() {}, clear() {} } }) } });
  defs.next.startAfter = ["build"];
  let started = 0;
  const realStart = defs.next.start;
  defs.next.start = async (a, c) => { started++; return realStart(a, c); };
  m.start("build");
  await clock.advance(30000);
  eq([m.get("next").status, started], ["idle", 0], "nothing starts while the first task is still running");
  await clock.advance(40000);
  eq([m.get("build").status, m.get("next").status, started], ["done", "running", 1], "it starts the moment the first task is done");
  m.start("next");
  eq(started, 1, "pressing the screen's own start afterwards does not send a second job");
}
{
  const { m, clock, answers, defs } = setup({ fail: "no" }, { defs: { next: T.fakeTask({ label: "Next", dependsOn: ["topics"], now: () => 0, timers: { set() {}, clear() {} } }) } });
  defs.next.startAfter = "build";
  m.start("build");
  await clock.advance(70000);
  eq([m.get("build").status, m.get("next").status], ["failed", "idle"], "a failed task does not start the one after it");
}

console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
