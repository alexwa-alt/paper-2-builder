/* Background tasks for wizards: slow jobs (an AI build, writing variants) that start on one screen, run while the teacher
   keeps answering questions, and are picked up on a later screen. Used by wizard.js; it has no page code, so
   tests/wiztasks_check.mjs runs it in Node with a fake clock.

   A TASK is described in the wizard's definition (`tasks: { aibuild: {...} }`):

     {
       label: "The AI is choosing the questions",   // shown in the status strip
       dependsOn: ["topics", "size"],                // the answers this job is built from (see "stale" below)
       estimateMs: 180000,                           // a typical run, for the progress bar (default 3 minutes)
       timeoutMs: 1500000,                           // give up after this long (default 25 minutes)
       cost: (answers) => 0.05,                      // estimated US dollars, optional
       persistResult: false,                         // true: keep the result in saved progress (small, not secret, results only)
       start: async (answers, ctl) => handle,        // sends the job; returns a small JSON-safe "handle" (a ticket number)
       wait:  async (handle, ctl) => result,         // follows the job until its result is ready; must be safe to call again
       cancel: (handle) => {},                       // optional: tell the job to stop
       startAfter: ["aibuild"],                      // optional: start this task by itself the moment those tasks finish (and
                                                     // are not out of date), instead of waiting for a screen to start it
     }

   Why start and wait are separate: only the handle is saved, so a closed tab or a reload can pick the job up again by
   calling wait(handle). The result of a finished job is fetched again the same way unless persistResult is on.
   ctl = { report(text), aborted, now() }: report() puts a line of progress in the status strip; aborted becomes true when the
   task has been replaced or stopped, so a polling loop can quit.

   STALE: each task remembers a fingerprint of the answers named in dependsOn. If one of them changes (the teacher goes Back and
   edits it), the task is marked stale: its result must not be used. The job keeps running (it is already paid for), and if the
   answer is put back the task is current again. Nothing restarts on its own: a screen with `starts` restarts it when the teacher
   moves on, or the gate offers a restart.

   Statuses: idle (never started), running, done, failed, cancelled. `stale` is a separate flag. usable(key) is true only for a
   done, not stale task.

   The estimate of spending: cost(answers) when a task starts, replaced by result.usd when the result says what it really cost. */
(function (root) {
  "use strict";

  const DEFAULT_ESTIMATE_MS = 3 * 60 * 1000;
  const DEFAULT_TIMEOUT_MS = 25 * 60 * 1000;
  const REFETCH_TIMEOUT_MS = 5 * 60 * 1000;
  const isFn = (x) => typeof x === "function";

  function hash(str) {                       // djb2: short, stable, enough to tell two answer sets apart
    let h = 5381;
    for (let i = 0; i < str.length; i++) h = ((h << 5) + h + str.charCodeAt(i)) | 0;
    return (h >>> 0).toString(36);
  }

  function fingerprintOf(names, answers) {
    return hash(JSON.stringify((names || []).map((n) => (answers[n] === undefined ? null : answers[n]))));
  }

  /* How far along a job probably is, 0 to 0.95, from the time since it started: quick at first, then slower, never 100% until the
     result has really arrived. At the typical time it is about 80%. */
  function curve(elapsedMs, estimateMs = DEFAULT_ESTIMATE_MS) {
    if (!(elapsedMs > 0)) return 0;
    return Math.min(0.95, 1 - Math.exp(-elapsedMs / (estimateMs * 0.6)));
  }

  function checkTasks(defs) {
    for (const [key, d] of Object.entries(defs || {})) {
      if (!d || !isFn(d.start) || !isFn(d.wait)) throw new Error(`Task "${key}" needs start and wait functions.`);
      if (!d.label) throw new Error(`Task "${key}" needs a label.`);
      if (d.dependsOn !== undefined && !Array.isArray(d.dependsOn)) throw new Error(`Task "${key}": dependsOn must be a list of answer names.`);
    }
  }

  function createTaskManager(defs, opts = {}) {
    checkTasks(defs);
    const now = opts.now || (() => Date.now());
    const timers = opts.timers || { set: (f, ms) => setTimeout(f, ms), clear: (t) => clearTimeout(t) };
    const getAnswers = opts.getAnswers || (() => ({}));
    const save = opts.save || (() => {});
    const keys = Object.keys(defs || {});
    const state = Object.create(null);            // key -> the task's saved state
    const gen = Object.create(null);              // key -> generation: a result from an older generation is ignored
    const clocks = Object.create(null);           // key -> the timeout timer
    const listeners = new Set();
    keys.forEach((k) => { gen[k] = 0; });

    const emit = (type, key) => { for (const fn of [...listeners]) { try { fn({ type, key }); } catch { /* a faulty listener must not stop the job */ } } };
    const persist = () => { try { save(snapshot()); } catch { /* storage problems must not stop the job */ } };
    const def = (key) => { if (!defs || !defs[key]) throw new Error(`Unknown task "${key}".`); return defs[key]; };
    const fingerprint = (key) => fingerprintOf(def(key).dependsOn, getAnswers());
    const stopClock = (key) => { if (clocks[key] !== undefined) { timers.clear(clocks[key]); delete clocks[key]; } };

    function ctl(key, g) {
      return {
        report(text) { if (gen[key] === g && state[key]) { state[key].note = String(text || ""); emit("note", key); } },
        get aborted() { return gen[key] !== g; },
        now,
      };
    }

    function finishFailed(key, g, err) {
      if (gen[key] !== g || !state[key]) return;
      stopClock(key);
      gen[key]++;                                  // a late result must not undo the failure
      Object.assign(state[key], { status: "failed", error: err && err.message ? err.message : String(err), finishedAt: now() });
      emit("failed", key);
      persist();
    }

    async function attach(key, g, refetch = false) {
      const t = state[key];
      const limit = refetch ? REFETCH_TIMEOUT_MS : (def(key).timeoutMs ?? DEFAULT_TIMEOUT_MS) - (now() - t.startedAt);
      stopClock(key);
      clocks[key] = timers.set(() => {
        const mins = Math.round((refetch ? REFETCH_TIMEOUT_MS : (def(key).timeoutMs ?? DEFAULT_TIMEOUT_MS)) / 60000);
        finishFailed(key, g, new Error(`It has not finished after ${mins} minutes.`));
      }, Math.max(0, limit));
      try {
        const result = await def(key).wait(t.handle, ctl(key, g));
        if (gen[key] !== g) return;
        stopClock(key);
        Object.assign(t, { status: "done", result, finishedAt: now(), refetch: false, error: "" });
        if (result && typeof result.usd === "number") t.usd = result.usd;
        emit("done", key);
        persist();
        // tasks that are waiting for this one start now (a no-op if they are already running or done for these answers)
        if (t.fp === fingerprint(key)) {
          for (const k2 of keys) {
            if (!defs[k2].startAfter || ![].concat(defs[k2].startAfter).includes(key)) continue;
            try { start(k2); } catch { /* the other task reports its own trouble */ }
          }
        }
      } catch (err) {
        finishFailed(key, g, err);
      }
    }

    /* Starts the task unless it is already running or done for the current answers. {force: true} starts again regardless (retry).
       Returns the public view of the task. */
    function start(key, { force = false } = {}) {
      const d = def(key);
      const answers = getAnswers();
      const fp = fingerprintOf(d.dependsOn, answers);
      const cur = state[key];
      if (!force && cur && cur.fp === fp && (cur.status === "running" || cur.status === "done")) {
        cur.stale = false;
        return view(key);
      }
      stopClock(key);
      const g = ++gen[key];
      let est = 0;
      try { est = isFn(d.cost) ? Number(d.cost(answers)) || 0 : 0; } catch { est = 0; }
      const t = state[key] = { status: "running", fp, handle: null, startedAt: now(), finishedAt: null, error: "", note: "",
        estimateUsd: est, usd: null, result: undefined, stale: false, refetch: false };
      emit("start", key);
      persist();
      (async () => {
        let handle;
        try { handle = await d.start(JSON.parse(JSON.stringify(answers)), ctl(key, g)); }
        catch (err) { finishFailed(key, g, err); return; }
        if (gen[key] !== g) return;
        t.handle = handle === undefined ? null : handle;
        persist();
        attach(key, g);
      })();
      return view(key);
    }

    /* Call after the answers change: marks the tasks whose inputs changed as stale (and current again if the answer is put back).
       Returns the keys that just became stale. */
    function check() {
      const newly = [];
      for (const key of keys) {
        const t = state[key];
        if (!t || t.status === "cancelled") continue;
        const stale = t.fp !== fingerprint(key);
        if (stale !== !!t.stale) {
          t.stale = stale;
          if (stale) newly.push(key);
          emit(stale ? "stale" : "current", key);
          persist();
        }
      }
      return newly;
    }

    function cancel(key) {
      const t = state[key];
      if (!t || t.status !== "running") return;
      gen[key]++;
      stopClock(key);
      try { if (isFn(def(key).cancel)) def(key).cancel(t.handle); } catch { /* best effort */ }
      Object.assign(t, { status: "cancelled", finishedAt: now() });
      emit("cancelled", key);
      persist();
    }

    const usable = (key) => !!state[key] && state[key].status === "done" && !state[key].stale;
    const result = (key) => (usable(key) ? state[key].result : undefined);

    function view(key) {
      const t = state[key], d = def(key);
      const estimateMs = d.estimateMs || DEFAULT_ESTIMATE_MS;
      if (!t) return { key, label: d.label, status: "idle", stale: false, started: false, progress: 0, elapsedMs: 0, estimateMs, remainingMs: estimateMs,
        overdue: false, note: "", error: "", usd: 0, usdEstimated: false };
      const elapsed = t.status === "running" ? Math.max(0, now() - t.startedAt) : Math.max(0, (t.finishedAt || now()) - t.startedAt);
      return {
        key, label: d.label, status: t.status, stale: !!t.stale, started: true, refetch: !!t.refetch,
        progress: t.status === "done" ? 1 : t.status === "running" ? (t.refetch ? 0.95 : curve(elapsed, estimateMs)) : 0,
        elapsedMs: elapsed, estimateMs, remainingMs: Math.max(0, estimateMs - elapsed), overdue: t.status === "running" && elapsed > estimateMs,
        note: t.note || "", error: t.error || "",
        usd: typeof t.usd === "number" ? t.usd : t.estimateUsd || 0, usdEstimated: typeof t.usd !== "number",
      };
    }

    /* Every task that has been started, in the order the definition lists them. */
    const all = () => keys.filter((k) => state[k]).map(view);
    const staleKeys = () => keys.filter((k) => state[k] && state[k].stale);
    const anyRunning = () => keys.some((k) => state[k] && state[k].status === "running");

    function spent() {
      let usd = 0, estimated = false;
      for (const k of keys) {
        const t = state[k];
        if (!t) continue;
        if (typeof t.usd === "number") usd += t.usd; else if (t.estimateUsd) { usd += t.estimateUsd; estimated = true; }     // free tasks (no cost) don't make the total an estimate
      }
      return { usd: Math.round(usd * 100) / 100, estimated };
    }

    function snapshot() {
      const out = {};
      for (const k of keys) {
        const t = state[k];
        if (!t) continue;
        out[k] = { status: t.status, fp: t.fp, handle: t.handle, startedAt: t.startedAt, finishedAt: t.finishedAt, error: t.error, note: "",
          estimateUsd: t.estimateUsd, usd: t.usd, stale: !!t.stale };
        if (defs[k].persistResult && t.status === "done") out[k].result = t.result;
      }
      return out;
    }

    /* Puts saved tasks back (call resume() afterwards to pick running ones up again). A task that was still running or finished
       but whose result was not kept is re-attached by resume(); one whose handle was never saved (closed while it was being
       sent) is reported as failed, since there is nothing to follow. */
    function restore(saved) {
      for (const k of keys) {
        const s = saved && saved[k];
        if (!s || typeof s !== "object" || !s.status || state[k]) continue;
        state[k] = { status: s.status, fp: s.fp, handle: s.handle ?? null, startedAt: s.startedAt || now(), finishedAt: s.finishedAt || null,
          error: s.error || "", note: "", estimateUsd: s.estimateUsd || 0, usd: typeof s.usd === "number" ? s.usd : null, result: s.result,
          stale: !!s.stale, refetch: false };
        if (s.status === "done" && !("result" in s) && !defs[k].persistResult) {
          state[k].status = "running"; state[k].refetch = true;        // the result has to be fetched again
        }
      }
      check();
    }

    function resume() {
      for (const k of keys) {
        const t = state[k];
        if (!t || t.status !== "running") continue;
        const g = ++gen[k];
        if (t.handle === null || t.handle === undefined) { finishFailed(k, g, new Error("It was interrupted before it had been sent. Please start it again.")); continue; }
        attach(k, g, !!t.refetch);
      }
    }

    /* Stop following the jobs in this page (the wizard was closed) without cancelling them: they stay "running" in the saved state
       and resume() picks them up again. */
    function pause() { for (const k of keys) { gen[k]++; stopClock(k); } }

    /* Forget every task (the teacher chose "Start again"). Jobs already sent keep running on their own; their results are ignored. */
    function reset() { pause(); for (const k of keys) delete state[k]; persist(); }

    const subscribe = (fn) => { listeners.add(fn); return () => listeners.delete(fn); };

    return { start, retry: (key) => start(key, { force: true }), check, cancel, usable, result, get: view, all, staleKeys, anyRunning, spent,
      snapshot, restore, resume, pause, reset, subscribe, keys: () => keys.slice(), fingerprint };
  }

  /* A stand-in job for tests and demos: finishes after durationMs (by the clock it is given) with `result`, or fails. It saves
     a handle with the due time, so it can be picked up again after pause()/restore() like a real job.
     opts: label, dependsOn, estimateMs, durationMs, usd (the real cost, in the result), estimateUsd, result, fail (true, or a message),
     now, timers. The returned definition has `stats` counting how many times start and wait were called. */
  function fakeTask(opts = {}) {
    const now = opts.now || (() => Date.now());
    const timers = opts.timers || { set: (f, ms) => setTimeout(f, ms), clear: (t) => clearTimeout(t) };
    const stats = { start: 0, wait: 0, cancel: 0 };
    return {
      label: opts.label || "A fake job",
      dependsOn: opts.dependsOn || [],
      estimateMs: opts.estimateMs,
      timeoutMs: opts.timeoutMs,
      persistResult: !!opts.persistResult,
      cost: () => opts.estimateUsd || 0,
      stats,
      async start() { stats.start++; return { id: stats.start, due: now() + (opts.durationMs ?? 1000) }; },
      wait(handle, ctl) {
        stats.wait++;
        return new Promise((resolve, reject) => {
          timers.set(() => {
            if (opts.fail) reject(new Error(typeof opts.fail === "string" ? opts.fail : "The fake job failed."));
            else resolve({ value: opts.result ?? `result ${handle.id}`, ...(typeof opts.usd === "number" ? { usd: opts.usd } : {}) });
          }, Math.max(0, handle.due - now()));
          if (ctl && ctl.report) ctl.report("working");
        });
      },
      cancel() { stats.cancel++; },
    };
  }

  const api = { createTaskManager, fakeTask, curve, fingerprintOf, DEFAULT_ESTIMATE_MS, DEFAULT_TIMEOUT_MS };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.WizardTasks = api;
})(typeof window !== "undefined" ? window : globalThis);
