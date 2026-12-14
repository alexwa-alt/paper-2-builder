/* The wizard engine: a full-screen, step-by-step helper that walks a teacher through one task.

   A wizard is described by DATA (a "definition"), not by code that builds a page. The engine draws the screen, the
   Back / Next buttons and the progress bar, checks each answer before moving on, and remembers where the teacher got
   to, so closing the tab does not lose their work. Every wizard (Build a test, Make a quick quiz, ...) is one
   definition handed to this engine.

   A definition looks like this:

     {
       id: "build-test",                 // names the saved progress; keep it the same between releases
       version: 1,                       // raise it when the steps change: old saved progress is then thrown away
       title: "Build a test",            // small heading above every screen
       finishLabel: "Download",          // the last Next button (default "Finish")
       busyLabel: "Building…",           // shown while onFinish runs (default "Working…")
       steps: [ step, step, ... ],
       onFinish: async (answers, ctx) => result,      // runs after the last screen; may return a value for done
       done: { title, text, render(el, result, ctx), closeLabel, keep, back }   // optional "all finished" screen; keep: true remembers it, so
                                          // reopening the wizard shows it again (with "Start a new test") until a new run is started;
                                          // back: true gives it a Back button to the last screen (the answers are all still there; going
                                          // forward again runs onFinish again)
     }

   and a step looks like this:

     {
       id: "size",                       // unique inside the wizard
       title: "How big should it be?",   // the big heading
       help: "Plain-English sentence or two explaining the screen.",   // string, or function(answers)
       skip: (answers, tasks) => boolean, // optional (tasks.result(key) gives a background task's result): true hides this screen (and it is left out of "Step 2 of 5")
       fields: [ field, ... ],           // or function(answers) returning them
       validate: (answers) => message | [message, ...] | [{name, message}] | null   // optional extra check
     }

   Field kinds (every field has a name, which is the key its answer is stored under in `answers`):

     choice   pick one:       { type:"choice", name, label, options:[{value,label,description?}], layout:"cards"|"list" }
     multi    pick several:   { type:"multi",  name, label, options:[...], min?, max?,
                                exclusive?(set, value, checked)  // edit the Set of ticked values after a tick, to keep choices consistent
                                tickAll?(option)                 // which options "Tick all" ticks (default: all) }
     number   a number:       { type:"number", name, label, min?, max?, step?, integer?, unit?, presets?:[20,40] }
     text     a line (or box): { type:"text",  name, label, multiline?, maxLength?, placeholder? }
     select   a drop-down:    { type:"select", name, label, options:[...] }
     toggle   one tick box:   { type:"toggle", name, label, mustBeTrue? }
     note     a message:      { type:"note",   text: string | (answers) => string, tone?: "info"|"warn" }
     summary  a read-back:    { type:"summary", rows: (answers) => [[label, value], ...] }
     custom   anything else:  { type:"custom", name?, render(el, ctx) }   // ctx: {get, set, answers, refresh}; may
                                                                         // return {update(answers), destroy()}
   `fields` may be a function when the list itself depends on earlier answers; it is rebuilt only when the set of
   fields (types, names, labels) changes, and `default` only works on fields written out in a plain array.
   Any field can also have: default, hint (small text under the label), required (default true for choice, multi,
   select, text and number; false makes it optional), show: (answers) => boolean (hides the field and skips its check),
   error: "your own message".

   BACKGROUND TASKS (slow jobs such as an AI build; see wiztasks.js for the task format). Put them in the definition as
   `tasks: { aibuild: {...} }`, then connect them to screens:
     step.starts: ["aibuild"]   pressing Next on this screen starts the job (or restarts it if its answers changed)
     step.needs:  ["aibuild"]   this screen needs the result: until it is ready the screen shows a "gate" with a progress bar,
                                and Next waits. Once the result arrives the screen appears by itself.
     step.gate:   { escape: { label: "Use the quick draft instead", run(ctx) } }
                                a way out of the gate (the screen then opens without the result); optional
   While any job has started, a status strip under the progress bar shows each one (a bar, the time left, "out of date" if the
   answers it was built from have changed) and what has been spent so far. Going Back and changing an answer a job depends on
   marks it out of date; it is redone when the teacher moves on past the screen that starts it. Jobs keep going if the wizard is
   closed with Exit, and are picked up again (from their saved handle) when it is reopened or the page is reloaded.
   Functions in a definition (help, note text, summary rows) are called as fn(answers, ctx); ctx.tasks (when the wizard has
   tasks) offers get(key), usable(key), result(key), start(key), retry(key), cancel(key), staleKeys(), spent().

   Layers:
   - createMachine(definition, saved?) is PURE: the answers, which step is current, going forward and back,
     skipping and checking. No page code, so tests/wizard_check.mjs runs it in Node.
   - open(definition, options) draws it: the overlay, focus handling, saved progress. options: {storage, onExit,
     persist}. storage is {get(key), set(key, value), remove(key)} (default: this browser's localStorage); persist:false
     keeps nothing. open() returns {machine, close(), el}. */
(function (root) {
  "use strict";
  const GLOBAL_ROOT = root;

  const VERSION_KEY_PREFIX = "qbank.wizard.";
  const DONE_SUFFIX = ".done";

  // ---------------------------------------------------------------- the pure part

  const isFn = (x) => typeof x === "function";
  const blank = (v) => v === undefined || v === null || (typeof v === "string" && v.trim() === "") || (Array.isArray(v) && !v.length);
  const FIELDS_WITH_ANSWERS = new Set(["choice", "multi", "number", "text", "select", "toggle", "custom"]);
  const REQUIRED_BY_DEFAULT = new Set(["choice", "multi", "number", "text", "select"]);

  /* Stops a mistake in a definition showing up as a blank screen: throws a message that names the problem. */
  function checkDefinition(def) {
    if (!def || typeof def !== "object") throw new Error("A wizard needs a definition object.");
    if (!def.id || typeof def.id !== "string") throw new Error("A wizard needs a string id.");
    if (!Array.isArray(def.steps) || !def.steps.length) throw new Error(`Wizard "${def.id}" has no steps.`);
    const seen = new Set();
    for (const s of def.steps) {
      if (!s || !s.id) throw new Error(`Wizard "${def.id}": every step needs an id.`);
      if (seen.has(s.id)) throw new Error(`Wizard "${def.id}": two steps are called "${s.id}".`);
      seen.add(s.id);
      if (!s.title) throw new Error(`Wizard "${def.id}": step "${s.id}" needs a title.`);
      for (const k of [...(s.starts || []), ...(s.needs || [])]) {
        if (!def.tasks || !def.tasks[k]) throw new Error(`Wizard "${def.id}": step "${s.id}" mentions a task "${k}" that the wizard does not define.`);
      }
      if (Array.isArray(s.fields)) {
        for (const f of s.fields) {
          if (!f || !f.type) throw new Error(`Step "${s.id}": a field has no type.`);
          if (FIELDS_WITH_ANSWERS.has(f.type) && f.type !== "custom" && !f.name) throw new Error(`Step "${s.id}": a ${f.type} field needs a name.`);
        }
      }
    }
  }

  const SAFE_NAME = (n) => typeof n === "string" && n !== "__proto__" && n !== "constructor" && n !== "prototype";

  function createMachine(def, saved) {
    checkDefinition(def);
    const steps = def.steps;
    const indexOf = new Map(steps.map((s, i) => [s.id, i]));
    let answers = Object.create(null);
    let current = 0;
    let history = [];                 // indexes of the screens already passed, so Back returns to them exactly

    let taskView = null;              // set by open(): lets a screen's skip() look at background task results (second argument)
    const skipped = (i) => isFn(steps[i].skip) && !!steps[i].skip(answers, taskView);
    const firstOpen = () => { for (let i = 0; i < steps.length; i++) if (!skipped(i)) return i; return 0; };
    const nextOpen = (from) => { for (let i = from + 1; i < steps.length; i++) if (!skipped(i)) return i; return -1; };

    function fieldsOf(step) {
      const list = isFn(step.fields) ? step.fields(answers) : step.fields || [];
      return list.filter((f) => !isFn(f.show) || f.show(answers));
    }

    function applyDefaults() {
      answers = Object.create(null);
      for (const s of steps) {
        const list = Array.isArray(s.fields) ? s.fields : [];
        for (const f of list) {
          if (f.name && SAFE_NAME(f.name) && f.default !== undefined) answers[f.name] = clone(f.default);
        }
      }
    }
    const clone = (v) => (v === undefined ? v : JSON.parse(JSON.stringify(v)));

    function reset() {
      applyDefaults();
      history = [];
      current = firstOpen();
    }

    reset();
    if (saved && saved.id === def.id && saved.version === (def.version ?? 1) && saved.answers && typeof saved.answers === "object") {
      for (const [k, v] of Object.entries(saved.answers)) if (SAFE_NAME(k)) answers[k] = v;
      if (indexOf.has(saved.stepId) && !skipped(indexOf.get(saved.stepId))) {
        current = indexOf.get(saved.stepId);
        history = (Array.isArray(saved.history) ? saved.history : []).filter((id) => indexOf.has(id)).map((id) => indexOf.get(id));
      }
    }

    function optionValues(f) {
      const opts = isFn(f.options) ? f.options(answers) : f.options || [];
      return opts.map((o) => o.value);
    }

    /* The problems with the current screen's answers: [{name, message}]. Empty when it is fine to go on. */
    function validate() {
      const step = steps[current];
      const errors = [];
      const add = (name, message) => errors.push({ name: name || null, message });
      for (const f of fieldsOf(step)) {
        if (!FIELDS_WITH_ANSWERS.has(f.type) || f.type === "custom") continue;
        const v = answers[f.name];
        const need = f.required === undefined ? REQUIRED_BY_DEFAULT.has(f.type) : !!f.required;
        const label = f.label || f.name;
        const own = (fallback) => add(f.name, f.error || fallback);
        if (f.type === "toggle") { if (f.mustBeTrue && !v) own(`Please tick “${label}” to carry on.`); continue; }
        if (blank(v)) {
          if (need) own(f.type === "text" || f.type === "number" ? `Please fill in “${label}”.`
            : f.type === "multi" && f.min ? `Please choose at least ${f.min} for “${label}”.` : `Please choose an option for “${label}”.`);
          continue;
        }
        if (f.type === "choice" || f.type === "select") {
          if (!optionValues(f).includes(v)) own(`Please choose an option for “${label}”.`);
        } else if (f.type === "multi") {
          const allowed = optionValues(f);
          if (!Array.isArray(v) || v.some((x) => !allowed.includes(x))) own(`Please choose from the options for “${label}”.`);
          else if (f.min !== undefined && v.length < f.min) own(`Please choose at least ${f.min} for “${label}”.`);
          else if (f.max !== undefined && v.length > f.max) own(`Please choose no more than ${f.max} for “${label}”.`);
        } else if (f.type === "number") {
          if (typeof v !== "number" || !Number.isFinite(v)) own(`“${label}” must be a number.`);
          else if (f.integer && !Number.isInteger(v)) own(`“${label}” must be a whole number.`);
          else if (f.min !== undefined && v < f.min) own(`“${label}” must be at least ${f.min}.`);
          else if (f.max !== undefined && v > f.max) own(`“${label}” must be at most ${f.max}.`);
        } else if (f.type === "text") {
          if (f.date && !/^\d{4}-\d{2}-\d{2}$/.test(String(v))) own(`Please choose a date for “${label}”.`);
          else if (f.maxLength !== undefined && String(v).length > f.maxLength) own(`“${label}” can be at most ${f.maxLength} characters.`);
        }
      }
      if (isFn(step.validate)) {
        const extra = step.validate(answers);
        for (const e of [].concat(extra || [])) {
          if (typeof e === "string") add(null, e);
          else if (e && e.message) add(e.name, e.message);
        }
      }
      return errors;
    }

    const api = {
      def,
      get answers() { return answers; },
      get(name) { return answers[name]; },
      set(name, value) { if (!SAFE_NAME(name)) throw new Error(`Bad answer name: ${name}`); answers[name] = value; },
      step() { return steps[current]; },
      fields() { return fieldsOf(steps[current]); },
      validate,
      /* Moves on if the current screen is valid. {ok:false, errors} stays put; {ok:true, finished:true} means there is
         no screen after this one (the caller then runs onFinish); otherwise {ok:true, step}. */
      next() {
        const errors = validate();
        if (errors.length) return { ok: false, errors };
        const n = nextOpen(current);
        if (n < 0) return { ok: true, finished: true };
        history.push(current);
        current = n;
        return { ok: true, step: steps[current] };
      },
      back() {
        if (!history.length) return false;
        current = history.pop();
        return true;
      },
      canGoBack() { return history.length > 0; },
      isLast() { return nextOpen(current) < 0; },
      isFirst() { return !history.length; },
      setTaskView(v) { taskView = v; },
      /* Where we are among the screens that will actually be shown given the answers so far. */
      position() {
        const shown = steps.map((s, i) => i).filter((i) => i === current || !skipped(i));
        return { n: shown.indexOf(current) + 1, of: shown.length };
      },
      progressIds() { return steps.map((s, i) => i).filter((i) => i === current || !skipped(i)).map((i) => steps[i].id); },
      reset,
      snapshot() {
        return { id: def.id, version: def.version ?? 1, stepId: steps[current].id, history: history.map((i) => steps[i].id), answers: { ...answers } };
      },
    };
    return api;
  }

  // ---------------------------------------------------------------- the page part (browser only)

  let uid = 0;
  let active = null;

  function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v === undefined || v === null || v === false) continue;
      if (k === "class") el.className = v;
      else if (k === "text") el.textContent = v;
      else if (k.startsWith("on") && isFn(v)) el.addEventListener(k.slice(2), v);
      else if (v === true) el.setAttribute(k, "");
      else el.setAttribute(k, String(v));
    }
    for (const kid of kids.flat()) if (kid !== null && kid !== undefined && kid !== false) el.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
    return el;
  }

  function defaultStorage() {
    return {
      get(key) { try { return localStorage.getItem(key); } catch { return null; } },
      set(key, value) { try { localStorage.setItem(key, value); } catch { /* storage full or blocked: carry on without saving */ } },
      remove(key) { try { localStorage.removeItem(key); } catch { /* ignore */ } },
    };
  }

  function open(def, options = {}) {
    if (active) active.close("replaced");
    const storage = options.persist === false ? null : options.storage || defaultStorage();
    const key = VERSION_KEY_PREFIX + def.id, doneKey = key + DONE_SUFFIX;

    let saved = null;
    if (storage) { try { saved = JSON.parse(storage.get(key) || "null"); } catch { saved = null; } }
    const machine = createMachine(def, saved);
    const resumed = !!saved && !machine.isFirst();
    let doneSaved = null;                                  // the last finished run, when the wizard keeps it and nothing is in progress
    if (storage && !resumed && def.done && def.done.keep) { try { doneSaved = JSON.parse(storage.get(doneKey) || "null"); } catch { doneSaved = null; } }
    const Tasks = GLOBAL_ROOT.WizardTasks || (typeof require === "function" ? (() => { try { return require("./wiztasks.js"); } catch (e) { return null; } })() : null);
    if (def.tasks && !Tasks) throw new Error("This wizard has background tasks, so wiztasks.js must be loaded before wizard.js.");
    const manager = def.tasks ? Tasks.createTaskManager(def.tasks, { getAnswers: () => machine.answers, save: () => save() }) : null;

    if (manager) machine.setTaskView({ result: (k) => manager.result(k) });
    const id = ++uid;
    const previousFocus = document.activeElement;
    const titleId = `wiz-title-${id}`;
    const els = {};
    let mounted = [];                  // the fields on screen: {field, wrap, input?, update?, destroy?, errorEl}
    let busy = false;
    let closed = false;
    let doneMode = false;              // true once the "all finished" screen is showing: Next then simply closes
    const bypassed = new Set();        // steps whose gate the teacher chose to skip ("Use the quick draft instead")
    let tick = null;                   // the once-a-second timer that moves the progress bars

    const root = h("div", { class: "wiz", role: "dialog", "aria-modal": "true", "aria-labelledby": titleId },
      h("div", { class: "wiz-inner" },
        els.head = h("header", { class: "wiz-head" },
          h("p", { class: "wiz-kicker", text: def.title || "" }),
          els.bar = h("ol", { class: "wiz-bar", "aria-hidden": "true" }),
          els.count = h("p", { class: "wiz-count" }),
          els.tasks = h("div", { class: "wiz-tasks", hidden: true, "aria-label": "Work going on in the background", role: "group" }),
          els.live = h("p", { class: "wiz-sr", role: "status", "aria-live": "polite" })),
        els.body = h("main", { class: "wiz-body" },
          els.notice = h("p", { class: "wiz-notice", hidden: true }),
          els.title = h("h2", { class: "wiz-title", id: titleId, tabindex: "-1" }),
          els.help = h("p", { class: "wiz-help" }),
          els.fields = h("div", { class: "wiz-fields" }),
          els.error = h("div", { class: "wiz-error", role: "alert" })),
        els.foot = h("footer", { class: "wiz-foot" },
          els.exit = h("button", { type: "button", class: "ghost wiz-exit", onclick: () => close("exit") }, "Exit"),
          els.saved = h("span", { class: "wiz-saved muted small", text: storage ? "Your answers are saved" : "" }),
          h("span", { class: "wiz-gap" }),
          els.back = h("button", { type: "button", class: "wiz-back", onclick: goBack }, "Back"),
          els.next = h("button", { type: "button", class: "primary wiz-next", onclick: goNext }, "Next"))));

    // ---- saving
    function save() {
      if (!storage) return;
      const snap = machine.snapshot();
      if (manager) snap.tasks = manager.snapshot();
      storage.set(key, JSON.stringify(snap));
    }
    function forget() { if (storage) storage.remove(key); }

    // ---- fields
    const ctx = {
      get answers() { return machine.answers; },
      get: (name) => machine.get(name),
      set: (name, value) => { machine.set(name, value); changed(name); },
      refresh: () => refreshDynamic(),
      close: (why) => close(why || "exit"),
      tasks: manager ? {
        get: (k) => manager.get(k), usable: (k) => manager.usable(k), result: (k) => manager.result(k), all: () => manager.all(),
        start: (k) => manager.start(k), retry: (k) => manager.retry(k), cancel: (k) => manager.cancel(k),
        staleKeys: () => manager.staleKeys(), spent: () => manager.spent(),
      } : null,
    };

    function optionsOf(f) { return isFn(f.options) ? f.options(machine.answers) : f.options || []; }
    const textOf = (x) => (isFn(x) ? x(machine.answers, ctx) : x);

    function fieldShell(f, tag = "div") {
      const wrap = h(tag, { class: `wiz-field wiz-f-${f.type}` });
      return wrap;
    }

    function hintAndError(f, m) {
      const hintId = `wiz-${id}-${f.name || mounted.length}-hint`;
      const errId = `wiz-${id}-${f.name || mounted.length}-err`;
      m.hintId = f.hint ? hintId : null;
      m.errorEl = h("p", { class: "wiz-field-error", id: errId, hidden: true });
      m.errId = errId;
      return [f.hint ? h("p", { class: "wiz-hint muted small", id: hintId, text: f.hint }) : null, m.errorEl].filter(Boolean);
    }

    function describe(input, m) { input.setAttribute("aria-describedby", [m.hintId, m.errId].filter(Boolean).join(" ")); }

    function cardOptions(f, m, multi) {
      const name = `wiz-${id}-${f.name}`;
      const list = h("div", { class: `wiz-options ${f.layout === "list" ? "is-list" : "is-cards"}` });
      const opts = optionsOf(f);
      m.inputs = [];
      opts.forEach((o, i) => {
        // An option can name a group; the first option of each group gets a heading above it (the topic list: unit, then subtopics).
        if (o.group && (i === 0 || opts[i - 1].group !== o.group)) list.append(h("div", { class: "wiz-group-head", text: o.group }));
        const input = h("input", { type: multi ? "checkbox" : "radio", name, value: String(i) });
        const cur = machine.get(f.name);
        input.checked = multi ? Array.isArray(cur) && cur.includes(o.value) : cur === o.value;
        input.addEventListener("change", () => {
          if (multi) {
            const now = new Set(machine.get(f.name) || []);
            if (input.checked) now.add(o.value); else now.delete(o.value);
            if (isFn(f.exclusive)) f.exclusive(now, o.value, input.checked);          // e.g. a whole unit and its subtopics never both stay ticked
            ctx.set(f.name, opts.map((x) => x.value).filter((v) => now.has(v)));   // keeps the options' own order
            syncInputs(m);                                                          // show any boxes the rule just cleared
          } else ctx.set(f.name, o.value);
        });
        m.inputs.push(input);
        list.append(h("label", { class: "wiz-option" }, input,
          h("span", { class: "wiz-option-text" },
            h("span", { class: "wiz-option-label", text: o.label }),
            o.description ? h("span", { class: "wiz-option-desc muted small", text: o.description }) : null)));
      });
      return list;
    }

    function mountField(f) {
      const m = { field: f, update: null, destroy: null };
      const wrap = fieldShell(f, f.type === "choice" || f.type === "multi" ? "fieldset" : "div");
      m.wrap = wrap;
      const labelText = f.label || "";
      switch (f.type) {
        case "choice":
        case "multi": {
          const multi = f.type === "multi";
          wrap.append(h("legend", { class: "wiz-label", text: labelText }), ...hintAndError(f, m), cardOptions(f, m, multi));
          if (multi && (f.selectAll !== false) && optionsOf(f).length > 3) {
            wrap.append(h("p", { class: "wiz-bulk" },
              h("button", { type: "button", class: "ghost", onclick: () => { ctx.set(f.name, (isFn(f.tickAll) ? optionsOf(f).filter(f.tickAll) : optionsOf(f)).map((o) => o.value)); syncInputs(m); } }, "Tick all"),
              h("button", { type: "button", class: "ghost", onclick: () => { ctx.set(f.name, []); syncInputs(m); } }, "Clear")));
          }
          break;
        }
        case "number": {
          const input = h("input", { type: "number", id: `wiz-${id}-${f.name}`, min: f.min, max: f.max, step: f.step ?? (f.integer ? 1 : "any"), inputmode: "decimal" });
          const cur = machine.get(f.name);
          input.value = typeof cur === "number" ? String(cur) : "";
          input.addEventListener("input", () => { const t = input.value.trim(); ctx.set(f.name, t === "" ? undefined : Number(t)); });
          m.input = input;
          wrap.append(h("label", { class: "wiz-label", for: input.id, text: labelText }), ...hintAndError(f, m),
            h("div", { class: "wiz-inline" }, input, f.unit ? h("span", { class: "muted", text: f.unit }) : null,
              ...(f.presets || []).map((p) => h("button", { type: "button", class: "ghost wiz-preset", onclick: () => { input.value = String(p); ctx.set(f.name, p); } }, String(p)))));
          describe(input, m);
          break;
        }
        case "text": {
          const input = h(f.multiline ? "textarea" : "input", { id: `wiz-${id}-${f.name}`, rows: f.multiline ? 4 : undefined, type: f.multiline ? undefined : f.date ? "date" : "text", min: f.min, maxlength: f.maxLength, placeholder: f.placeholder });
          input.value = machine.get(f.name) ?? "";
          input.addEventListener("input", () => ctx.set(f.name, input.value));
          m.input = input;
          wrap.append(h("label", { class: "wiz-label", for: input.id, text: labelText }), ...hintAndError(f, m), input);
          describe(input, m);
          break;
        }
        case "select": {
          const input = h("select", { id: `wiz-${id}-${f.name}` });
          const opts = optionsOf(f);
          input.append(h("option", { value: "", text: f.placeholder || "Choose…" }));
          opts.forEach((o, i) => input.append(h("option", { value: String(i), text: o.label })));
          const cur = machine.get(f.name);
          const at = opts.findIndex((o) => o.value === cur);
          input.value = at >= 0 ? String(at) : "";
          input.addEventListener("change", () => ctx.set(f.name, input.value === "" ? undefined : opts[Number(input.value)].value));
          m.input = input;
          wrap.append(h("label", { class: "wiz-label", for: input.id, text: labelText }), ...hintAndError(f, m), input);
          describe(input, m);
          break;
        }
        case "toggle": {
          const input = h("input", { type: "checkbox", id: `wiz-${id}-${f.name}` });
          input.checked = !!machine.get(f.name);
          input.addEventListener("change", () => ctx.set(f.name, input.checked));
          m.input = input;
          wrap.append(h("label", { class: "wiz-toggle" }, input, h("span", { text: labelText })), ...hintAndError(f, m));
          describe(input, m);
          break;
        }
        case "note": {
          const p = h("p", { class: `wiz-note is-${f.tone || "info"}` });
          const fill = () => { p.textContent = textOf(f.text) || ""; p.hidden = !p.textContent; };
          fill();
          m.update = fill;
          wrap.append(p);
          break;
        }
        case "summary": {
          const dl = h("dl", { class: "wiz-summary" });
          const fill = () => {
            dl.textContent = "";
            for (const [k, v] of f.rows(machine.answers, ctx)) dl.append(h("dt", { text: k }), h("dd", { text: Array.isArray(v) ? v.join(", ") : String(v ?? "") }));
          };
          fill();
          m.update = fill;
          if (f.label) wrap.append(h("p", { class: "wiz-label", text: f.label }));
          wrap.append(dl);
          break;
        }
        case "custom": {
          const box = h("div", { class: "wiz-custom" });
          wrap.append(...(f.label ? [h("p", { class: "wiz-label", text: f.label })] : []), box);
          const r = f.render(box, ctx);
          if (r && isFn(r.update)) m.update = () => r.update(machine.answers);
          if (r && isFn(r.destroy)) m.destroy = () => r.destroy();
          else if (isFn(r)) m.destroy = r;
          break;
        }
        default:
          throw new Error(`Unknown field type "${f.type}".`);
      }
      return m;
    }

    function syncInputs(m) {
      const cur = machine.get(m.field.name);
      const opts = optionsOf(m.field);
      (m.inputs || []).forEach((input, i) => { input.checked = Array.isArray(cur) ? cur.includes(opts[i].value) : cur === opts[i].value; });
    }

    function unmountFields() {
      for (const m of mounted) { try { m.destroy?.(); } catch { /* a faulty custom field must not block leaving the screen */ } }
      mounted = [];
      els.fields.textContent = "";
    }

    /* Fields whose visibility or text depends on other answers are updated in place, so typing is never interrupted. */
    function refreshDynamic() {
      const step = machine.step();
      if (isFn(step.fields)) {
        // The list itself depends on the answers: rebuild only if the set of fields changed (same types, names, labels).
        const want = machine.fields();
        const sig = (f) => `${f.type}:${f.name || ""}:${f.label || ""}`;
        const same = want.length === mounted.length && want.every((f, i) => sig(f) === sig(mounted[i].field));
        if (!same) { renderStep({ keepFocus: true }); return; }
      } else {
        for (const m of mounted) if (isFn(m.field.show)) m.wrap.hidden = !m.field.show(machine.answers);
      }
      for (const m of mounted) { try { m.update?.(); } catch { /* ignore */ } }
      if (!doneMode) renderProgress();
      if (isFn(step.help)) els.help.textContent = step.help(machine.answers, ctx);
    }

    function renderStep(opts = {}) {
      const step = machine.step();
      const focused = opts.keepFocus && document.activeElement && root.contains(document.activeElement) ? document.activeElement.id : null;
      unmountFields();
      els.title.textContent = step.title;
      root.classList.toggle("is-wide", !!step.wide);      // a step can ask for nearly the full screen width (e.g. to show page images large)
      const help = textOf(step.help);
      els.help.textContent = help || "";
      els.help.hidden = !help;
      const gated = isGated(step);
      const list = gated ? [] : isFn(step.fields) ? machine.fields() : step.fields || [];
      for (const f of list) {
        const m = mountField(f);
        if (isFn(f.show) && !f.show(machine.answers)) m.wrap.hidden = true;
        mounted.push(m);
        els.fields.append(m.wrap);
      }
      gateShown = gated;
      if (gated) renderGate(step);
      renderProgress();
      renderTasks();
      els.back.hidden = false;
      els.back.disabled = !machine.canGoBack() || busy;
      els.next.textContent = gated ? (step.gate && step.gate.waitLabel) || "Waiting…" : machine.isLast() ? def.finishLabel || "Finish" : step.nextLabel || "Next";
      els.next.disabled = busy || gated;
      showErrors([]);
      if (opts.keepFocus) { if (focused) document.getElementById(focused)?.focus(); }
      else els.title.focus();
      els.body.scrollTop = 0;
      root.scrollTop = 0;
    }

    // ---- background tasks: the gate, the status strip
    let gateShown = false;
    function isGated(step) {
      return !!manager && !!step.needs && !bypassed.has(step.id) && step.needs.some((k) => !manager.usable(k));
    }

    const minutes = (ms) => { const m = Math.ceil(ms / 60000); return m <= 1 ? "about a minute" : `about ${m} minutes`; };
    function taskLine(v) {
      if (v.status === "running") return v.refetch ? "loading the result…" : v.overdue ? "taking longer than usual" : `${minutes(v.remainingMs)} to go`;
      if (v.status === "failed") return "didn't finish";
      if (v.status === "cancelled") return "stopped";
      if (v.stale) return "out of date";
      return v.status === "done" ? "ready" : "not started";
    }
    const money = (usd, estimated) => `${estimated ? "about " : ""}US$${usd.toFixed(2)}`;

    function progressBar(v) {
      const pr = h("progress", { max: "100", value: String(Math.round(v.progress * 100)), "aria-label": `${v.label}: progress` });
      return pr;
    }

    /* The gate: shown instead of the screen's fields while a task it needs has no usable result. */
    function renderGate(step) {
      els.fields.textContent = "";
      for (const k of step.needs) {
        if (manager.usable(k)) continue;
        const v = manager.get(k);
        const box = h("div", { class: "wiz-gate", "data-task": k });
        box.append(h("p", { class: "wiz-gate-title", text: v.stale && v.status === "done" ? `${v.label}: your answers changed, so this needs doing again` : v.label }));
        if (v.status === "running") {
          box.append(progressBar(v), h("p", { class: "muted small wiz-gate-line", text: v.note ? `${taskLine(v)} · ${v.note}` : taskLine(v) }));
        } else if (v.status === "failed") {
          box.append(h("p", { class: "wiz-field-error", text: v.error || "It didn't finish." }),
            h("button", { type: "button", onclick: () => { manager.retry(k); renderStep(); } }, "Try again"));
        } else {
          const redo = h("button", { type: "button", onclick: () => { manager.start(k); renderStep(); } }, v.stale ? "Do it again" : "Start");
          box.append(h("p", { class: "muted small", text: v.stale ? "The answers it was built from have changed." : "It has not been started." }), redo);
        }
        els.fields.append(box);
      }
      const esc = step.gate && step.gate.escape;
      if (esc) {
        els.fields.append(h("p", { class: "wiz-gate-escape" },
          h("button", { type: "button", class: "ghost", onclick: async () => {
            bypassed.add(step.id);
            try { if (isFn(esc.run)) await esc.run(ctx); } finally { renderStep(); }
          } }, esc.label || "Carry on without it")));
      }
    }

    /* The strip under the progress bar: one line for each task that has started, and the spending. */
    function renderTasks() {
      if (!manager || doneMode) { els.tasks.hidden = true; return; }
      const list = manager.all();
      els.tasks.textContent = "";
      els.tasks.hidden = !list.length;
      if (!list.length) return;
      for (const v of list) {
        const row = h("div", { class: `wiz-task is-${v.stale ? "stale" : v.status}`, "data-task": v.key },
          h("span", { class: "wiz-task-label", text: v.label }),
          v.status === "running" ? progressBar(v) : null,
          h("span", { class: "wiz-task-status muted small", text: taskLine(v) }));
        if (v.status === "failed") row.append(h("button", { type: "button", class: "ghost wiz-task-retry", onclick: () => { manager.retry(v.key); } }, "Try again"));
        els.tasks.append(row);
      }
      const sp = manager.spent();
      if (sp.usd > 0) els.tasks.append(h("p", { class: "wiz-spent muted small", text: `Spent so far: ${money(sp.usd, sp.estimated)}` }));
      const stale = manager.staleKeys();
      if (stale.length) els.tasks.append(h("p", { class: "wiz-task-warn small", text: "Your answers changed, so the work marked “out of date” will be done again when you carry on." }));
    }

    function ensureTick() {
      if (tick || !manager || closed) return;
      tick = setInterval(() => {
        if (closed || !manager.anyRunning()) { clearInterval(tick); tick = null; if (!closed) renderTasks(); return; }
        renderTasks();
        if (gateShown) updateGate();
      }, 1000);
    }

    /* Moves the gate's bars along without redrawing the whole screen. */
    function updateGate() {
      for (const box of els.fields.querySelectorAll(".wiz-gate[data-task]")) {
        const v = manager.get(box.dataset.task);
        const pr = box.querySelector("progress");
        if (pr && v.status === "running") pr.value = Math.round(v.progress * 100);
        const line = box.querySelector(".wiz-gate-line");
        if (line && v.status === "running") line.textContent = v.note ? `${taskLine(v)} · ${v.note}` : taskLine(v);
      }
    }

    const SAY = { done: (v) => `${v.label}: ready.`, failed: (v) => `${v.label}: it didn't finish.`, stale: (v) => `${v.label}: out of date.`, start: (v) => `${v.label}: started.` };
    function onTaskEvent(e) {
      if (closed) return;
      const v = manager.get(e.key);
      if (SAY[e.type]) els.live.textContent = SAY[e.type](v);
      if (!doneMode) {
        const step = machine.step();
        if (step.needs && step.needs.includes(e.key) && ["done", "failed", "stale", "current", "start", "cancelled"].includes(e.type)) {
          if (isGated(step) !== gateShown || e.type !== "note") { renderStep({ keepFocus: !isGated(step) === gateShown ? false : true }); }
        }
        renderTasks();
        if (gateShown) updateGate();
      }
      if (e.type === "start") ensureTick();
      save();
    }

    /* "Step 2 of 5" and the bar. Redrawn after every answer too, because an answer can add or remove a screen. */
    function renderProgress() {
      const { n, of } = machine.position();
      els.count.textContent = `Step ${n} of ${of}`;
      els.bar.textContent = "";
      for (let i = 1; i <= of; i++) els.bar.append(h("li", { class: i < n ? "is-done" : i === n ? "is-current" : "" }));
    }

    function showErrors(errors) {
      els.error.textContent = "";
      for (const m of mounted) { m.errorEl && (m.errorEl.hidden = true, m.errorEl.textContent = ""); m.input?.removeAttribute("aria-invalid"); }
      let firstBad = null;
      const general = [];
      for (const e of errors) {
        const m = e.name && mounted.find((x) => x.field.name === e.name);
        if (m && m.errorEl) {
          m.errorEl.hidden = false;
          m.errorEl.textContent = e.message;
          m.input?.setAttribute("aria-invalid", "true");
          if (!firstBad) firstBad = m.input || m.inputs?.[0] || null;
        } else general.push(e.message);
      }
      for (const g of general) els.error.append(h("p", { text: g }));
      if (firstBad) firstBad.focus();
      else if (general.length) els.error.scrollIntoView?.({ block: "nearest" });
    }

    function changed(name) {
      // Editing a field clears its own error message.
      const m = mounted.find((x) => x.field.name === name);
      if (m && m.errorEl && !m.errorEl.hidden) { m.errorEl.hidden = true; m.errorEl.textContent = ""; m.input?.removeAttribute("aria-invalid"); }
      els.error.textContent = "";
      if (manager) manager.check();
      save();
      refreshDynamic();
      renderTasks();
    }

    // ---- moving about
    function goBack() {
      if (busy) return;
      if (doneMode) { leaveDone(); return; }
      const leaving = machine.step();
      if (!machine.back()) return;
      bypassed.delete(leaving.id);
      save();
      renderStep();
    }

    async function goNext() {
      if (busy) return;
      if (doneMode) { close("finish"); return; }
      const leaving = machine.step();
      const r = machine.next();
      if (!r.ok) { showErrors(r.errors); return; }
      if (manager) for (const k of leaving.starts || []) manager.start(k);       // the screen that starts a job does so as we leave it
      bypassed.delete(leaving.id);
      if (!r.finished) { save(); renderStep(); ensureTick(); return; }
      busy = true;
      els.next.disabled = els.back.disabled = true;
      els.next.textContent = def.busyLabel || "Working…";
      let result;
      try {
        result = isFn(def.onFinish) ? await def.onFinish({ ...machine.answers }, ctx) : undefined;
      } catch (err) {
        busy = false;
        els.next.disabled = false;
        els.back.disabled = !machine.canGoBack();
        els.next.textContent = def.finishLabel || "Finish";
        showErrors([{ name: null, message: `That didn't work: ${err && err.message ? err.message : err}. Your answers are kept, so you can try again.` }]);
        return;
      }
      busy = false;
      if (closed) return;
      forget();
      // keep: the finished screen is remembered, so the teacher can come back to it from the question bank until a new run starts
      if (def.done && def.done.keep && storage && result && typeof result === "object") storage.set(doneKey, JSON.stringify(result));
      if (def.done) showDone(result, { canGoBack: true }); else close("finish");
    }

    // Back from the finished screen to the last question screen, with every answer as it was. The remembered finished screen is dropped:
    // from here the wizard is "in progress" again until the teacher goes forward once more.
    function leaveDone() {
      doneMode = false;
      if (storage) storage.remove(doneKey);
      els.notice.hidden = true; els.notice.textContent = "";
      els.exit.hidden = false;
      els.saved.textContent = storage ? "Your answers are saved" : "";
      save();
      renderStep();
    }

    function showDone(result, opts = {}) {
      unmountFields();
      els.bar.textContent = "";
      els.count.textContent = "All done";
      els.title.textContent = textOf(def.done.title) || "All done";
      const text = isFn(def.done.text) ? def.done.text(result) : def.done.text;
      els.help.textContent = text || "";
      els.help.hidden = !text;
      els.back.hidden = !(opts.canGoBack && def.done.back);
      els.back.disabled = false;
      els.exit.hidden = true;
      els.saved.textContent = "";
      els.tasks.hidden = true;
      els.next.disabled = false;
      els.next.textContent = def.done.closeLabel || "Close";
      doneMode = true;
      if (isFn(def.done.render)) { const box = h("div", { class: "wiz-custom" }); els.fields.append(box); def.done.render(box, result, ctx); }
      els.title.focus();
    }

    function close(reason) {
      if (closed) return;
      closed = true;
      if (tick) { clearInterval(tick); tick = null; }
      if (manager) { unsubscribeTasks(); manager.pause(); }
      unmountFields();
      document.removeEventListener("keydown", onKey, true);
      root.remove();
      document.body.classList.remove("wizard-open");
      if (active && active.el === root) active = null;
      if (previousFocus && previousFocus.focus && document.contains(previousFocus)) previousFocus.focus();
      if (isFn(options.onExit)) options.onExit({ reason, answers: { ...machine.answers } });
    }

    function onKey(e) {
      if (closed) return;
      if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); if (!busy) close("exit"); return; }
      if (e.key === "Enter" && !e.shiftKey && !e.isComposing) {
        const t = e.target;
        if (t && t.tagName === "INPUT" && (t.type === "text" || t.type === "number")) { e.preventDefault(); goNext(); }
        return;
      }
      if (e.key === "Tab") {                       // keep keyboard focus inside the wizard
        const items = [...root.querySelectorAll("a[href], button:not(:disabled), input:not(:disabled), select:not(:disabled), textarea:not(:disabled), [tabindex='-1'].wiz-title")]
          .filter((el) => el.offsetParent !== null || el === document.activeElement);
        if (!items.length) return;
        const first = items[0], last = items[items.length - 1];
        if (!root.contains(document.activeElement)) { e.preventDefault(); first.focus(); }
        else if (e.shiftKey && (document.activeElement === first || document.activeElement === els.title)) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    }

    // ---- go
    document.body.append(root);
    document.body.classList.add("wizard-open");
    document.addEventListener("keydown", onKey, true);
    let unsubscribeTasks = () => {};
    if (manager) {
      manager.restore(saved && saved.tasks);
      unsubscribeTasks = manager.subscribe(onTaskEvent);
      manager.resume();
      if (manager.anyRunning()) ensureTick();
    }
    if (resumed) {
      els.notice.hidden = false;
      els.notice.append("Picked up where you left off. ",
        h("button", { type: "button", class: "ghost wiz-restart", onclick: () => {
          machine.reset(); if (manager) manager.reset(); forget(); els.notice.hidden = true; bypassed.clear(); renderStep();
        } }, "Start again"));
    }
    if (doneSaved && typeof doneSaved === "object") {
      showDone(doneSaved);
      els.notice.hidden = false;
      els.notice.append("This is the end of your last test. The buttons use whatever is in the “Your paper” panel now. ",
        h("button", { type: "button", class: "ghost wiz-restart", onclick: () => {
          storage.remove(doneKey);
          machine.reset(); if (manager) manager.reset(); forget();
          doneMode = false; bypassed.clear();
          els.notice.hidden = true; els.notice.textContent = "";
          els.exit.hidden = false; els.saved.textContent = "Your answers are saved"; els.next.disabled = false;
          renderStep(); save();
        } }, "Start a new test"));
    } else {
      renderStep();
      save();
    }

    active = { el: root, close };
    return { machine, el: root, close };
  }

  /* Closes whatever wizard is open (used when staff log out). */
  function closeAll(reason = "exit") { if (active) active.close(reason); }

  /* Where a wizard stands, for the places that offer to go back to it: "progress" (answers saved part-way), "done" (finished, and it
     keeps its last finished screen: see done.keep) or "". */
  function status(id, storage = defaultStorage()) {
    try {
      const saved = JSON.parse(storage.get(VERSION_KEY_PREFIX + id) || "null");
      if (saved && Array.isArray(saved.history) && saved.history.length) return "progress";
      return storage.get(VERSION_KEY_PREFIX + id + DONE_SUFFIX) ? "done" : "";
    } catch { return ""; }
  }

  const api = { createMachine, open, closeAll, checkDefinition, status };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.Wizard = api;
})(typeof window !== "undefined" ? window : globalThis);
