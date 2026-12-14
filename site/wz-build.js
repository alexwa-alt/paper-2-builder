/* The "Build a test" wizard (staff only). This file is the first stage: it asks what the test is for and builds the
   quick draft (the paper the ordinary builder makes instantly, with no AI). The AI build and the variants are added
   in later stages (see PLAN-build-test-wizard.md).

   Flow: subject, topics, size, last choices (this screen STARTS the work), then screens that are useful while it runs
   (title and cover page, a look at the quick draft), then the screen that needs the AI's result (it waits if the AI is
   not finished, and can be skipped to use the quick draft), then a summary. The quick draft and the AI job are two
   background tasks (see wiztasks.js); the draft is built at once and the AI job is sent right after it.

   definition(host, remembered) is pure (no page code), so tests/buildwiz_check.mjs can run it in Node.
     host (what the page offers; every answer comes back already worked out, nothing here touches the page):
       ready():                          Promise that resolves when subjects() is complete (optional)
       subjects():                       [{key, name}]            subjects that have questions
       catalog(subjectKey):              Promise<{chapters:[{num, title, count}], papers:{p2, p4, p6}}>
                                         loads the subject's questions (slow the first time) and lists its topics and which
                                         papers it has (a paper is true or false)
       supply(subjectKey, chapters):     {p2, p4, p6, method:{count, marks}}   what the chosen topics hold: questions for
                                         Paper 2, marks for Papers 4 and 6, and the method questions
       estimate(subjectKey, sizes, methodMarks): {marks, minutes, papers}   total marks, exam time, number of papers
       build(spec):                      Promise<{ok, message, method}>   builds the quick draft into the "Your paper" panel;
                                         `method` in its result is {bank, id} of the method question that ends it, or null
       aiSend(spec, draft):              Promise<handle|null>   sends the quick draft (without its method question) to the AI
                                         job; null when there is nothing for the AI to do. The handle is small, JSON-safe
       aiPoll(handle):                   Promise<result|null>   null until the job's result is published, then
                                         {ok, error, swaps[], concerns[], cost, ...}
       preview():                        {lines[], minutes}   what the quick draft looks like now
       finish(spec):                     Promise<{message}>   leaves the chosen paper (AI result or quick draft) in the panel
       variantsSend(spec, {kind, want, exclude}): Promise<handle>  asks the AI job for the rewrites of the paper in the panel
                                         that the variant bank does not hold yet; handle {jobs, sent[], have, need, usd}
       variantsPoll(handle):             Promise<result|null>   null until every job is published, then {ok, errors, usd}
       versions({shuffle, numbers, context, alts}): sets up the Make alternatives view the way the teacher asked
       openVersions():                   opens the Make alternatives view
       methodChoices(spec):              Promise<[{bank, id, marks, ref, unit, pages, ms, current}]>   method questions to choose from (the
                                         quick draft's own first)
       setMethod({bank, id}):            Promise   puts that method question in the paper in place of the quick draft's
       reviewMount(el, {numbers, context, alts}): Promise<{count(), destroy()}>   draws the side-by-side review of the rewrites the variant
                                         bank already holds into el; what the teacher accepts is remembered for the Make alternatives view
       planMount(el, {alts, shuffle, numbers, context, prefer}): Promise<{destroy()}>   draws the plan of the versions (with Reshuffle)
       replacements(bank, id):           Promise<[{bank, id, marks, ref, section, answer, pages, ms, group}]>   other questions that could take the place
                                         of one in the paper (the final check's Change), best first
       replaceQuestion(bank, from, to):  Promise   puts `to` in the paper in place of `from`
       finalPreviewMount(el, {alts, numbers, context, replace}): Promise<{destroy()}>   draws the whole paper in the panel as one long side-by-side
                                         preview (question left; mark scheme and accepted rewrites right)
       (versions() also gets methodAlts: ["bank:id", ...] to use first as stand-in method questions)
       download(format, use, what):      Promise<string>   downloads "pdf" or "word"; what is "with" (default) or "without" the mark scheme, or
                                         "marks" for the mark scheme on its own; use says when students sit the test (see the
                                         "sitting" screen); resolves "" when done or a message when it went wrong
       canKahoot(), openKahoot():        whether a Kahoot quiz can be made from the paper, and open that dialog
       timings (optional):               {median(key), add(key, ms)} how long the AI jobs really took, kept in this browser
       (catalog also says `variants`: whether the AI can rewrite this subject's questions)
     remembered: {subject}, what was chosen last time (optional) */
(function (root) {
  "use strict";

  const plural = (n, w) => `${n.toLocaleString()} ${w}${n === 1 ? "" : "s"}`;
  const PAPERS = [
    { key: "p2", name: "Paper 2", what: "multiple choice", unit: "questions", hint: "1 mark each" },
    { key: "p4", name: "Paper 4", what: "theory", unit: "marks", hint: "" },
    { key: "p6", name: "Paper 6", what: "practical", unit: "marks", hint: "" },
  ];
  const NOTE_MAX = 400;                                     // the AI job's limit (scripts/aibuild/choose.py MAX_NOTE)
  const noteOf = (a) => String(a.note || "").trim().slice(0, NOTE_MAX);
  const num = (v) => Math.max(0, Math.round(+v || 0));
  const sizesOf = (a, has) => Object.fromEntries(PAPERS.map((p) => [p.key, has(p.key) ? num(a[p.key]) : 0]));
  // "Paper 2 (10 questions), Paper 4 (40 marks), a method question"
  function describe(sizes, method) {
    const parts = PAPERS.filter((p) => sizes[p.key] > 0).map((p) => `${p.name}: ${plural(sizes[p.key], p.unit.replace(/s$/, ""))}`);
    if (method) parts.push("a method question to finish");
    return parts.join(", ");
  }
  // The typical size of the method questions on offer (the middle one), to add to the total.
  // The topic list: each unit with a "whole unit" choice and its subtopics under it (values "2" and "2.1").
  // "14 questions (Paper 2: 8, Paper 4: 6)": the total over all the papers, then where they are.
  const holdsText = (x) => {
    const parts = PAPERS.filter((p) => x.by && x.by[p.key]).map((p) => `${p.name}: ${x.by[p.key].toLocaleString()}`);
    return plural(x.count, "question") + (parts.length > 1 ? ` (${parts.join(", ")})` : parts.length === 1 ? ` (${parts[0].split(":")[0]} only)` : "");
  };
  const topicOptions = (chapters) => chapters.flatMap((c) => [
    { value: String(c.num), group: `${c.num} ${c.title}`, label: `Whole unit: ${c.title}`, description: holdsText(c) },
    ...(c.sections || []).map((s) => ({ value: s.code, group: `${c.num} ${c.title}`, label: `${s.code} ${s.title}`, description: holdsText(s) })),
  ]);
  // What was chosen, in words: "2 units and 3 subtopics".
  const topicsText = (values) => {
    const units = values.filter((v) => !String(v).includes(".")).length, subs = values.length - units;
    return [units ? plural(units, "whole unit") : "", subs ? plural(subs, "subtopic") : ""].filter(Boolean).join(" and ");
  };
  // The method question the teacher chose on the method screen, if it was chosen for the paper as it is now (else the quick draft's own).
  const BUILD_FROM_KEYS = ["subject", "scope", "chapters", "p2", "p4", "p6", "method", "unseen", "ai", "note"];
  const methodKey = (r) => `${r.bank}:${r.id}`;
  const methodSig = (a) => JSON.stringify(BUILD_FROM_KEYS.map((k) => a[k]));
  const methodAltsOf = (a) => (a.methodFor === methodSig(a) && Array.isArray(a.methodAlts) ? a.methodAlts : []);
  const methodPickOf = (a, draft) => {
    if (a.methodPick && a.methodFor === methodSig(a)) { const [bank, ...id] = String(a.methodPick).split(":"); return { bank, id: id.join(":") }; }
    return draft ? draft.method || null : null;
  };
  // "45 minutes", "1 hour", "1 hour 15 minutes"
  const minutesText = (m) => {
    const h = Math.floor(m / 60), r = m % 60;
    return [h ? `${h} hour${h === 1 ? "" : "s"}` : "", r || !h ? `${r} minute${r === 1 ? "" : "s"}` : ""].filter(Boolean).join(" ");
  };
  const TIME_MIN = 5, TIME_MAX = 360;
  const methodMarksOf = (m) => (m && m.marks && m.marks.length ? [...m.marks].sort((x, y) => x - y)[Math.floor(m.marks.length / 2)] : 0);

  // When to look for a result the first time: 80% of the usual wait seen on this browser (a result is never there sooner than a job's
  // start-up and first AI call, about 15 s), else the default. Looking early costs little, but looking at 0 s is pointless.
  const firstLookMs = (median, dflt, floor = 15000) => (median ? Math.max(floor, Math.round(median * 0.8)) : dflt);

  function definition(host, remembered = {}, opts = {}) {
    const pollMs = opts.pollMs ?? 6000;
    const T = host.timings || { median: () => null, add: () => {} };           // real waits seen on this browser tune the progress bars
    const firstLook = (key, preset, dflt) => (preset != null ? preset : firstLookMs(T.median(key), dflt));
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    const subjects = host.subjects();
    const catalogs = {};                                    // subject key -> what host.catalog() returned
    const has = (a, k) => !!(catalogs[a.subject] && catalogs[a.subject].papers[k]);
    const chaptersOf = (a) => (a.scope === "all" || !Array.isArray(a.chapters) ? null : a.chapters);
    const supplyOf = (a) => host.supply(a.subject, chaptersOf(a));
    const methodOf = (a) => (a.method ? methodMarksOf(supplyOf(a).method) : 0);
    const specOf = (a) => ({
      subject: a.subject, chapters: chaptersOf(a), sizes: sizesOf(a, (k) => has(a, k)), method: !!a.method && has(a, "p6"),
      unseen: !!a.unseen, note: noteOf(a),
    });
    // What host.finish() needs to leave the chosen paper in the panel: the AI's paper if it is usable, else the quick draft.
    // The time allowed that the teacher set on the cover screen (0 = none set: the cover page works it out from the marks).
    const minutesOf = (a) => (Number.isFinite(a.minutes) && a.minutes >= TIME_MIN ? Math.round(a.minutes) : 0);
    // What the official exam pace gives for the sizes chosen, to the next 5 minutes; 0 when nothing is chosen yet.
    const suggestedOf = (a) => {
      if (!a.subject || !catalogs[a.subject]) return { marks: 0, minutes: 0, papers: 0 };
      const sizes = sizesOf(a, (k) => has(a, k)), m = methodOf(a);
      return PAPERS.some((p) => sizes[p.key] > 0) || m ? host.estimate(a.subject, sizes, m) : { marks: 0, minutes: 0, papers: 0 };
    };
    const finishSpecOf = (a, ctx) => {
      const draft = ctx && ctx.tasks && ctx.tasks.result("draft");
      const r = ctx && ctx.tasks && ctx.tasks.result("aibuild");
      const useAI = aiUseful(a) && a.use !== "draft" && r && !r.skipped && ctx.tasks.usable("aibuild");
      return { ...specOf(a), title: String(a.title || "").trim(), cover: !!a.cover, key: true, minutes: minutesOf(a), ai: useAI ? r : null, methodRef: methodPickOf(a, draft) };
    };
    // The AI has something to do unless the test is only a method question (which is never rewritten).
    const aiUseful = (a) => !!a.ai && PAPERS.some((p) => has(a, p.key) && num(a[p.key]) > 0);
    const VERSION_FROM = ["versions", "alts", "numbers", "context"];
    const variantsWanted = (a) => a.versions === "yes" && !!(catalogs[a.subject] || {}).variants && !!(a.numbers || a.context) && PAPERS.some((p) => has(a, p.key) && num(a[p.key]) > 0);
    const kindOf = (a) => (a.numbers && a.context ? "both" : a.numbers ? "numbers" : "context");
    // A rough upper cost before the draft exists (the real figure comes from the variant bank once it does): per question
    // measured about 1.6 cents for Paper 2, 11 cents for Paper 4 (about 6 marks) and 22 cents for Paper 6 (about 8 marks).
    const roughVariantUsd = (a) => Math.round((num(a.p2) * 0.016 + (num(a.p4) / 6) * 0.11 + (num(a.p6) / 8) * 0.22) * 100) / 100;
    let variantsHandle = null, aiResult = null;               // read by the top-up (what is already being written; the AI's paper)
    const BUILD_FROM = BUILD_FROM_KEYS;
    let drafting = null;                                    // the promise of the quick draft being built (read by the AI task)

    async function pollVariants(handle, ctl, key) {
      if (handle.skip) return { skipped: true };
      if (!handle.jobs.length) return { ok: true, have: handle.have, need: 0, usd: 0, instant: true };   // everything was in the bank already
      await sleep(Math.max(0, (handle.since || Date.now()) + firstLook(key, opts.variantFirstMs, 30000) - Date.now()));
      while (!ctl.aborted) {
        let r = null;
        try { r = await host.variantsPoll(handle); } catch { r = null; }
        if (r) { const took = Date.now() - (handle.since || Date.now()); T.add(key, took); return { ok: r.ok, errors: r.errors, have: handle.have, need: handle.need, usd: r.usd, took }; }
        ctl.report(handle.progress ? `alternative questions: ${handle.progress}` : "waiting for the alternative questions");
        await sleep(opts.variantPollMs ?? 8000);
      }
      return { skipped: true };
    }

    return {
      id: "build-test",
      version: 1,
      title: "Build a test",
      finishLabel: "View export formats",
      busyLabel: "Building your paper…",
      tasks: {
        // Loading a subject's questions takes a few seconds the first time, so it starts as soon as the subject is chosen.
        catalog: {
          label: "Loading the questions",
          dependsOn: ["subject"],
          estimateMs: 6000,
          timeoutMs: 120000,
          start: (a) => ({ subject: a.subject }),
          async wait(handle) {
            const c = await host.catalog(handle.subject);
            catalogs[handle.subject] = c;
            return { subject: handle.subject };
          },
        },
        // The quick draft: the ordinary builder, instantly. Its small result is kept in saved progress so that a reload
        // does not build another, different, draft.
        draft: {
          label: "Quick draft",
          dependsOn: BUILD_FROM,
          estimateMs: 2000,
          persistResult: true,
          start: (a) => { drafting = host.build(specOf(a)); return drafting.then((r) => ({ r })); },
          wait: async (handle) => {
            if (!handle.r.ok) throw new Error(handle.r.message || "The quick draft could not be built.");
            return handle.r;
          },
        },
        // The AI build: sent as soon as the draft exists; the result is read when it is published.
        aibuild: {
          label: "AI is improving the paper",
          dependsOn: BUILD_FROM,
          estimateMs: T.median("aibuild") || 180000,
          cost: () => 0.07,
          persistResult: true,
          async start(a) {
            if (!aiUseful(a)) return { skip: true };
            const draft = drafting ? await drafting : null;
            if (!draft || !draft.ok) return { skip: true };
            const handle = await host.aiSend(specOf(a), draft);
            return handle || { skip: true };
          },
          async wait(handle, ctl) {
            if (handle.skip) return { skipped: true };
            await sleep(Math.max(0, (handle.since || Date.now()) + firstLook("aibuild", opts.pollFirstMs, 30000) - Date.now()));
            while (!ctl.aborted) {
              let r = null;
              try { r = await host.aiPoll(handle); } catch { r = null; }          // a network blip: try again
              if (r) {
                if (!r.ok) {
                  const why = r.error || (r.why || []).slice(0, 2).join("; ");       // the job's own reason, so the failure can be understood
                  throw new Error(`The AI could not build the paper${why ? ": " + why : ""}.`);
                }
                // Only what the later screens need is kept in saved progress.
                const took = Date.now() - (handle.since || Date.now());
                T.add("aibuild", took);
                aiResult = { ok: true, order: r.order, bank: handle.bank, mixed: !!handle.mixed };
                return { ok: true, order: r.order, swaps: r.swaps, changes: r.changes || null, concerns: r.concerns, cost: r.cost, took, bank: handle.bank, mixed: !!handle.mixed,
                  ...(typeof r.cost === "number" ? { usd: r.cost } : {}) };
              }
              ctl.report("waiting for the result");
              await sleep(pollMs);
            }
            return { skipped: true };
          },
        },
        // Speculative start: the rewrites for the quick draft's questions are written while the AI is still choosing the
        // paper. Anything the AI swaps in later is a small top-up.
        variants: {
          label: "Writing alternative questions",
          dependsOn: [...BUILD_FROM, ...VERSION_FROM],
          estimateMs: T.median("variants") || 240000,
          cost: (a) => (variantsWanted(a) ? roughVariantUsd(a) : 0),
          persistResult: true,
          async start(a) {
            if (!variantsWanted(a)) return { skip: true };
            const draft = drafting ? await drafting : null;
            if (!draft || !draft.ok) return { skip: true };
            variantsHandle = await host.variantsSend(specOf(a), { kind: kindOf(a), want: num(a.alts) || 1, exclude: [] });
            return variantsHandle;
          },
          wait: (handle, ctl) => pollVariants(handle, ctl, "variants"),
        },
        // Started when the teacher has chosen between the AI's paper and the quick draft: puts that paper in the panel and
        // asks for rewrites of any question the speculative job did not cover.
        topup: {
          label: "Writing alternative questions for the final paper",
          dependsOn: [...BUILD_FROM, ...VERSION_FROM, "use"],
          startAfter: ["aibuild"],                  // as soon as the AI's paper is known, not when the teacher reaches the next screen
          estimateMs: T.median("topup") || 180000,
          persistResult: true,
          async start(a) {
            if (!variantsWanted(a)) return { skip: true };
            const useAI = aiUseful(a) && a.use !== "draft" && aiResult;
            await host.finish({ ...specOf(a), title: String(a.title || "").trim(), cover: !!a.cover, key: true, minutes: minutesOf(a), ai: useAI ? aiResult : null, methodRef: methodPickOf(a, drafting ? await drafting : null) });
            return host.variantsSend(specOf(a), { kind: kindOf(a), want: num(a.alts) || 1, exclude: variantsHandle ? variantsHandle.sent : [] });
          },
          wait: (handle, ctl) => pollVariants(handle, ctl, "topup"),
        },
      },
      steps: [
        {
          id: "subject",
          title: "Which subject is the test for?",
          starts: ["catalog"],
          fields: [{
            type: "choice", name: "subject", label: "Subject", layout: "list",
            default: (subjects.find((s) => s.key === remembered.subject) || subjects[0] || {}).key,
            options: subjects.map((s) => ({ value: s.key, label: s.name })),
          }],
        },
        {
          id: "topics",
          title: "What's on the test?",
          help: "Questions come only from the topics you choose. Choose “whole syllabus” for an end-of-year test.",
          needs: ["catalog"],
          fields: [
            {
              type: "choice", name: "scope", label: "Which topics?", default: "all", layout: "list",
              options: [
                { value: "all", label: "The whole syllabus" },
                { value: "some", label: "Only some topics", description: "Choose whole units, or just the subtopics you have taught." },
              ],
            },
            {
              type: "multi", name: "chapters", label: "Topics and subtopics", min: 1, show: (a) => a.scope === "some",
              hint: "Tick a whole unit, or only some of its subtopics. Ticking a whole unit clears its subtopics, and ticking a subtopic clears its whole unit.",
              exclusive: (set, value, checked) => {
                if (!checked) return;
                const v = String(value);
                if (v.includes(".")) set.delete(v.split(".")[0]);                       // a subtopic "2.1": drop the whole unit "2"
                else for (const x of [...set]) if (String(x).startsWith(v + ".")) set.delete(x);   // a whole unit "2": drop "2.1", "2.2"...
              },
              tickAll: (o) => !String(o.value).includes("."),                           // "Tick all" means every whole unit
              options: (a) => topicOptions((catalogs[a.subject] || {}).chapters || []),
            },
          ],
        },
        {
          id: "size",
          title: "What should be in the test?",
          help: (a) => "Set a size for each paper you want. Leave a paper at 0 to leave it out. More than one makes a mixed test with a section for each paper.",
          fields: [
            ...PAPERS.map((p) => ({
              type: "number", name: p.key, label: `${p.name}, ${p.what}`, min: 0, max: p.key === "p2" ? 100 : 200, integer: true,
              default: p.key === "p4" ? 40 : 0, unit: p.hint ? `${p.unit} (${p.hint})` : p.unit,
              show: (a) => has(a, p.key),
              presets: p.key === "p2" ? [0, 10, 20, 40] : [0, 20, 40, 60],
            })),
            {
              type: "toggle", name: "method", label: "End with a relevant method question",
              hint: "A planning question (one big question, about 6 to 8 marks) that asks students to write a method. It is added on top of the Paper 6 marks.",
              show: (a) => has(a, "p6"),
            },
            {
              type: "text", name: "note", label: "Note for the AI (optional)", multiline: true, maxLength: NOTE_MAX, required: false,
              placeholder: "e.g. Don't include P = I²R, because students haven't used that formula yet.",
              hint: "Anything you do or don't want in the test. The AI follows it when it chooses the questions; the quick draft ignores it.",
              show: (a) => a.ai !== false,
            },
            {
              type: "note",
              text: (a) => {
                if (!a.subject || !catalogs[a.subject]) return "";
                const sizes = sizesOf(a, (k) => has(a, k)), sup = supplyOf(a), m = methodOf(a);
                const lines = [];
                const total = describe(sizes, a.method);
                if (total) {
                  const e = host.estimate(a.subject, sizes, m);
                  lines.push(`${e.marks} marks · about ${e.minutes} minutes · ${e.papers > 1 ? `${e.papers} papers in one test` : "one paper"}`);
                }
                const room = PAPERS.filter((p) => has(a, p.key)).map((p) => `${plural(sup[p.key], p.unit.replace(/s$/, ""))} of ${p.name}`);
                lines.push(`On these topics there are ${room.join(", ")}${has(a, "p6") ? `, and ${plural(sup.method.count, "method question")}` : ""}.`);
                for (const p of PAPERS) if (has(a, p.key) && sizes[p.key] > sup[p.key]) lines.push(`${p.name}: these topics hold only ${plural(sup[p.key], p.unit.replace(/s$/, ""))}, so you will get fewer than ${sizes[p.key]}.`);
                if (a.method && sup.method.count === 0) lines.push("No method question matches these topics, so one from any topic will be used.");
                return lines.join("\n");
              },
            },
          ],
          validate: (a) => {
            const sizes = sizesOf(a, (k) => has(a, k));
            if (!PAPERS.some((p) => sizes[p.key] > 0) && !a.method) return "Choose a size for at least one paper, or tick the method question.";
            if (a.method && !has(a, "p6")) return "This subject has no Paper 6 questions to take a method question from.";
            return null;
          },
        },
        {
          id: "versions",
          title: "Do you want multiple versions of this test?",
          help: "For neighbouring classes, a re-sit, or just a spare for students who were absent. Each version has the same questions in a different order, or with alternative questions that have new numbers or a new setting.",
          fields: [
            {
              type: "choice", name: "versions", label: "Multiple versions?", default: "no", layout: "list",
              options: [
                { value: "no", label: "No, one version is enough" },
                { value: "yes", label: "Yes, make extra versions", description: "You review and download them at the end." },
              ],
            },
            { type: "number", name: "alts", label: "How many extra versions?", hint: "Version A is the test as you build it; extra versions are B, C and D.", min: 1, max: 3, integer: true, default: 1, show: (a) => a.versions === "yes" },
            { type: "toggle", name: "shuffle", label: "Shuffle the order of the questions (free)", default: true, show: (a) => a.versions === "yes", hint: "Also shuffles the A to D options in multiple-choice questions, so the answer letters differ." },
            {
              type: "toggle", name: "numbers", label: "AI: new numbers", default: false,
              show: (a) => a.versions === "yes" && !!(catalogs[a.subject] || {}).variants,
              hint: "Calculation questions get a new, valid set of values (tables and graphs get new data). Checked by code and by a second AI.",
            },
            {
              type: "toggle", name: "context", label: "AI: new context", default: false,
              show: (a) => a.versions === "yes" && !!(catalogs[a.subject] || {}).variants,
              hint: "The scenario changes while the physics stays the same.",
            },
            {
              type: "note",
              text: (a) => {
                if (a.versions !== "yes") return "";
                if (!(a.numbers || a.context)) return "Shuffled versions are free and instant.";
                return `The AI writes the alternative questions in the background while you carry on. Ones already stored are free: the most this could cost for a test this size is about US$${roughVariantUsd(a).toFixed(2)}, and usually much less.`;
              },
            },
          ],
          validate: (a) => (a.versions === "yes" && !a.shuffle && !a.numbers && !a.context ? "Choose at least one way for the versions to differ." : null),
        },
        {
          id: "options",
          title: "How much help from the AI?",
          help: "These choices change which questions are picked, so they are asked before the work starts. Pressing Next builds your quick draft at once and, if you want it, sends it to the AI. At the end you can review and change any of the questions the AI chose.",
          starts: ["draft", "aibuild", "variants"],
          nextLabel: "Start building",
          fields: [
            {
              type: "toggle", name: "ai", label: "Let the AI choose and check the final questions", default: true,
              hint: "The AI picks the best questions from a wider shortlist and checks that none gives away the answer to another. It works in the background for about 3 minutes and costs about 7 cents. You can keep going, and you can always use the quick draft instead.",
            },
            {
              type: "toggle", name: "unseen", label: "Prefer questions students haven't seen", default: true,
              hint: "Uses staff-only (reserved) questions first, so the test is fair for a class that has practised on the released ones.",
            },
          ],
        },
        {
          id: "cover",
          title: "Name your test",
          help: (a, ctx) => (aiUseful(a) ? "While the AI works, set up the front page. None of this changes which questions are chosen." : "Set up the front page."),
          fields: [
            { type: "text", name: "title", label: "Title of the test", required: false, hint: "Leave it blank and we will name it from the topics." },
            {
              // Reports the marks chosen on the size screen, so the teacher can judge the time below.
              type: "note",
              text: (a) => {
                const e = suggestedOf(a);
                if (!e.marks) return "";
                const sizes = sizesOf(a, (k) => has(a, k)), m = methodOf(a);
                const parts = PAPERS.filter((p) => sizes[p.key] > 0).map((p) => `${p.name}: ${plural(sizes[p.key], p.unit.replace(/s$/, ""))}`);
                if (a.method && m) parts.push(`method question: about ${plural(m, "mark")}`);
                return `Your test is ${plural(e.marks, "mark")} in total (${parts.join(", ")}).`;
              },
            },
            {
              // Fills in the suggested time the first time (and again if the size changes), unless the teacher has typed their own.
              type: "custom",
              render(box, ctx) {
                const a = ctx.answers, sug = suggestedOf(a).minutes;
                if (sug && (!Number.isFinite(a.minutes) || a.minutes === a.minutesAuto)) { a.minutes = sug; a.minutesAuto = sug; }
                else if (sug) a.minutesAuto = sug;
                box.hidden = true;
              },
            },
            {
              type: "number", name: "minutes", label: "Time allowed", required: false, integer: true, min: TIME_MIN, max: TIME_MAX, unit: "minutes",
              hint: "Printed on the cover page. We suggest the time the real exam would allow for this many marks (CAIE pace: Paper 2 is 45 minutes for 40 questions, Paper 4 is 1 hour 15 for 80 marks, Paper 6 is 1 hour for 40 marks), to the next 5 minutes. Change it if your lesson is shorter or longer.",
            },
            {
              type: "note",
              text: (a) => {
                const sug = suggestedOf(a).minutes;
                if (!sug) return "";
                return minutesOf(a) && minutesOf(a) !== sug ? `Suggested: ${minutesText(sug)}. You have set ${minutesText(minutesOf(a))}.` : `Suggested for these marks: ${minutesText(sug)}.`;
              },
            },
            { type: "toggle", name: "cover", label: "Add an exam-style cover page", default: true },
          ],
          validate: (a) => (Number.isFinite(a.minutes) && a.minutes < TIME_MIN ? [{ name: "minutes", message: `Please allow at least ${TIME_MIN} minutes.` }] : null),
        },
        {
          id: "sitting",
          title: "Will students sit this test?",
          help: "If the test uses staff-only (reserved) questions, students will have seen them once they sit it. Saying when now means you will not be asked again when you download, and the questions can be released to students afterwards. This screen only appears when the draft contains reserved questions.",
          // Only asked when the quick draft has chosen at least one reserved question to send to the AI.
          skip: (a, tasks) => {
            if (!a.unseen) return true;
            const d = tasks && tasks.result ? tasks.result("draft") : null;
            return !(d && d.reserved > 0);
          },
          fields: [
            {
              type: "choice", name: "sitting", label: "Is it for students?", default: "ask", layout: "list",
              options: [
                { value: "ask", label: "I will decide when I download", description: "You will be asked then, if the test has any reserved questions." },
                { value: "yes", label: "Yes, students will sit it" },
                { value: "no", label: "No, it is just for me", description: "Nothing is recorded." },
              ],
            },
            { type: "text", name: "sitDate", label: "Date students sit it", date: true, show: (a) => a.sitting === "yes" },
            { type: "toggle", name: "release", label: "Release the questions to students afterwards", default: true, show: (a) => a.sitting === "yes", hint: "Released questions can't be made reserved again." },
            { type: "text", name: "releaseDate", label: "Release them on", date: true, required: false, show: (a) => a.sitting === "yes" && a.release, hint: "Leave it blank to release them on the day of the test. They are released at 6 am (Bangkok time)." },
          ],
          validate: (a) => (a.sitting === "yes" && a.release && a.releaseDate && a.sitDate && a.releaseDate < a.sitDate
            ? [{ name: "releaseDate", message: "Questions can't be released before the test is set." }] : null),
        },
        {
          id: "onfile",
          title: "Alternative questions we already have",
          help: "The variant bank (the encrypted store of every alternative question the AI has written) already holds alternative questions for some of yours. Choose the ones you like now, while the AI works. Original on the left, alternative on the right.",
          skip: (a) => !variantsWanted(a),
          needs: ["draft"],
          fields: [{
            type: "custom",
            render(el, ctx) {
              const a = ctx.answers;
              let mounted = null, gone = false;
              el.textContent = "Looking in the variant bank…";
              host.reviewMount(el, { numbers: !!a.numbers, context: !!a.context, alts: num(a.alts) || 1 })
                .then((m) => { if (gone) m.destroy(); else mounted = m; })
                .catch((e) => { if (!gone) el.textContent = `The variant bank could not be read (${e.message}). You can carry on: the alternative questions are reviewed again at the end.`; });
              return { destroy() { gone = true; if (mounted) mounted.destroy(); } };
            },
          }],
        },
        {
          id: "method",
          title: "Which method question?",
          help: "The test ends with a question that asks students to write a method. Choose the one for your test (Version A). If you are making extra versions, you can also tick others to use in them.",
          skip: (a) => !(a.method && has(a, "p6")),
          needs: ["draft"],
          fields: [{
            type: "custom",
            render(el, ctx) {
              let gone = false, shown = 5, choices = [];
              const draft = () => ctx.tasks && ctx.tasks.result ? ctx.tasks.result("draft") : null;
              const effective = () => { const r = methodPickOf(ctx.answers, draft()); return r ? methodKey(r) : (choices[0] ? methodKey(choices[0]) : ""); };
              const alts = () => (methodAltsOf(ctx.answers) || []).filter((k) => k !== effective());
              const el_ = (tag, attrs = {}, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(attrs)) { if (k === "text") n.textContent = v; else if (k === "checked") n.checked = !!v; else n.setAttribute(k, v); } n.append(...kids); return n; };
              const pics = (list) => el_("div", { class: "alt-pics" }, ...(list || []).map((p) => {
                const img = el_("img", { class: "alt-pic", alt: "", loading: "lazy" });
                if (/\.enc$/.test(p.image) && window.Vault) Vault.imageURL(p.image).then((u) => { img.src = u; }).catch(() => { img.alt = "Image could not be opened"; });
                else img.src = p.image;
                return img;
              }));
              function remember(pick, more) {
                ctx.set("methodFor", methodSig(ctx.answers));
                ctx.set("methodPick", pick);
                ctx.set("methodAlts", more);
              }
              function draw() {
                if (gone) return;
                el.textContent = "";
                if (!choices.length) { el.append(el_("p", { class: "muted", text: "No method question is available for these topics." })); return; }
                const now = effective(), more = alts(), extra = ctx.answers.versions === "yes";
                el.append(el_("p", { class: "muted small", text: `${choices.length} method question${choices.length === 1 ? "" : "s"} to choose from, the nearest in marks first.${extra ? " Tick “Also use in extra versions” to offer others as stand-ins; the first ones ticked go into Version B, C and D." : ""}` }));
                choices.slice(0, shown).forEach((c) => {
                  const key = methodKey(c), chosen = key === now;
                  const use = el_("input", { type: "radio", name: "wiz-method", "aria-label": `Use question ${c.ref} in my test`, checked: chosen });
                  use.addEventListener("change", () => { remember(key, more.filter((k) => k !== key)); host.setMethod({ bank: c.bank, id: c.id }); draw(); });
                  const row = [el_("label", { class: "check" }, use, el_("span", { text: "Use in my test" }))];
                  if (extra && !chosen) {
                    const also = el_("input", { type: "checkbox", "aria-label": `Also use question ${c.ref} in the extra versions`, checked: more.includes(key) });
                    also.addEventListener("change", () => { remember(now, also.checked ? [...more, key] : more.filter((k) => k !== key)); draw(); });
                    row.push(el_("label", { class: "check" }, also, el_("span", { text: "Also use in extra versions" })));
                  }
                  const card = el_("details", { class: "alt-aiq wiz-method" + (chosen ? " accepted" : ""), "data-key": key, ...(chosen ? { open: "" } : {}) },
                    el_("summary", { text: `${c.ref}: ${c.marks} marks${c.unit ? `, unit ${c.unit}` : ""}${c.current ? " (the quick draft's choice)" : ""}${chosen ? " ✓ in your test" : more.includes(key) ? " ✓ stand-in" : ""}` }),
                    el_("div", { class: "alt-side show-ms" },
                      el_("div", { class: "alt-left" }, el_("p", { class: "muted small", text: "Question" }), pics(c.pages)),
                      el_("div", { class: "alt-right" }, el_("p", { class: "muted small", text: "Mark scheme" }), pics(c.ms))),
                    ...row);
                  el.append(card);
                });
                if (choices.length > shown) {
                  const b = el_("button", { type: "button", class: "ghost", text: `Show ${Math.min(5, choices.length - shown)} more` });
                  b.addEventListener("click", () => { shown += 5; draw(); });
                  el.append(b);
                }
              }
              el.textContent = "Finding method questions…";
              host.methodChoices(specOf(ctx.answers)).then((c) => { choices = c || []; draw(); })
                .catch((e) => { if (!gone) el.textContent = `Method questions could not be listed (${e.message}). The quick draft's one is kept.`; });
              return { destroy() { gone = true; } };
            },
          }],
        },
        {
          id: "plan",
          title: "How the versions differ",
          help: "Each row is a version of your test and each column a question. Check the shuffle looks right, or press Reshuffle for a different one. You can still change anything when you review the versions at the end.",
          skip: (a) => !(a.versions === "yes" && a.shuffle),
          needs: ["draft"],
          fields: [{
            type: "custom",
            render(el, ctx) {
              const a = ctx.answers;
              let mounted = null, gone = false;
              el.textContent = "Working out the versions…";
              host.planMount(el, { alts: num(a.alts) || 1, shuffle: true, numbers: !!a.numbers && variantsWanted(a), context: !!a.context && variantsWanted(a), prefer: methodAltsOf(a) })
                .then((m) => { if (gone) m.destroy(); else mounted = m; })
                .catch((e) => { if (!gone) el.textContent = `The versions could not be shown (${e.message}). You can carry on and review them at the end.`; });
              return { destroy() { gone = true; if (mounted) mounted.destroy(); } };
            },
          }],
        },
        {
          id: "draft",
          title: "Your quick draft",
          help: (a, ctx) => (aiUseful(a) ? "This is what the conventional builder made. The AI is improving it in the background; you will see what it changed next." : "This is what the conventional builder made."),
          needs: ["draft"],
          fields: [{
            type: "custom",
            // A short heading, a table with a row for each paper, the time, then any notes, instead of one long block of text.
            render(box, ctx) {
              const add = (tag, attrs, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(attrs || {})) { if (k === "text") n.textContent = v; else n.setAttribute(k, v); } n.append(...kids); return n; };
              const fill = () => {
                box.textContent = "";
                const d = ctx && ctx.tasks && ctx.tasks.result("draft");
                if (!d) return;
                const pv = host.preview(), rows = pv.rows || [];
                // the builder's message is a run of sentences: the first says what was built, the rest are notes
                const sentences = String(d.message || "").split(/(?<=[.!?])\s+/).map((x) => x.trim()).filter(Boolean);
                const tail = /^Questions you add now go into the test\.?$/, undo = /^Undo goes back/;
                const lead = sentences.shift() || "";
                const notes = sentences.filter((x) => !tail.test(x) && !undo.test(x));
                const colon = lead.indexOf(": ");
                box.append(add("p", { class: "wiz-draft-lead", text: (colon > 0 && rows.length ? lead.slice(0, colon) : lead).replace(/\.$/, "") }));
                if (rows.length) {
                  const hasMarks = rows.some((r) => r.marks != null);
                  const head = add("tr", {}, ...["Paper", "Questions", ...(hasMarks ? ["Marks"] : []), "Topics"].map((t) => add("th", { scope: "col", text: t })));
                  const body = rows.map((r) => add("tr", {}, add("th", { scope: "row", text: r.label }), add("td", { text: String(r.questions) }), ...(hasMarks ? [add("td", { text: r.marks == null ? "–" : String(r.marks) })] : []), add("td", { text: String(r.topics) })));
                  box.append(add("table", { class: "wiz-draft-table" }, add("thead", {}, head), add("tbody", {}, ...body)));
                }
                const chosen = minutesOf(ctx.answers || {});
                if (chosen) box.append(add("p", { class: "wiz-draft-time" }, add("strong", { text: "Time allowed: " }), document.createTextNode(minutesText(chosen))));
                else if (pv.minutes) box.append(add("p", { class: "wiz-draft-time" }, add("strong", { text: "Time allowed: " }), document.createTextNode(`about ${pv.minutes} minutes`)));
                if (notes.length) box.append(add("ul", { class: "wiz-draft-notes" }, ...notes.map((x) => add("li", { text: x }))));
                box.append(add("p", { class: "muted small", text: "Questions you add now go into the test." }));
              };
              fill();
              return { update: fill };
            },
          }],
        },
        {
          id: "join",
          title: "The AI-improved paper",
          help: "The AI chose the final questions from a wider shortlist and checked the paper for give-aways and overlaps.",
          skip: (a) => !aiUseful(a),
          needs: ["aibuild"],
          starts: ["topup"],
          gate: { escape: { label: "Use the quick draft instead", run: (ctx) => ctx.set("use", "draft") }, waitLabel: "Waiting for the AI…" },
          fields: [
            {
              type: "custom",
              // Split into parts: what the AI found, what changed (as a list) and what it cost, instead of one block of text.
              render(box, ctx) {
                const add = (tag, attrs, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(attrs || {})) { if (k === "text") n.textContent = v; else n.setAttribute(k, v); } n.append(...kids); return n; };
                const fill = () => {
                  box.textContent = "";
                  const r = ctx && ctx.tasks && ctx.tasks.result("aibuild");
                  if (!r || r.skipped) { box.append(add("p", { class: "wiz-note is-info", text: "You are using the quick draft." })); return; }
                  const n = (r.concerns || []).length, sw = r.swaps || [];
                  box.append(add("p", { class: "wiz-draft-lead", text: n ? `The AI found ${plural(n, "concern")} and handled ${n === 1 ? "it" : "them"}.` : "The AI found no give-aways or overlaps." }));
                  // The AI builds a fresh paper from a wider shortlist, so compare it with the quick draft rather than trusting its swap list.
                  const short = (k) => String(k).split("/").pop(), ch = r.changes;
                  const added = ch ? ch.added : [], dropped = ch ? ch.dropped : [];
                  const swapList = () => add("ul", { class: "wiz-draft-notes" }, ...sw.map((x) => add("li", { text: String(x).replace(/^•\s*/, "") })));
                  if (added.length || dropped.length) {
                    box.append(add("p", { text: `The AI's paper differs from the quick draft: ${plural(added.length, "question")} new${added.length ? ` (${added.map(short).join(", ")})` : ""}, ${plural(dropped.length, "question")} dropped${dropped.length ? ` (${dropped.map(short).join(", ")})` : ""}.` }));
                    if (sw.length) box.append(swapList());
                  } else if (sw.length) box.append(add("p", { text: `${plural(sw.length, "question")} swapped from the quick draft:` }), swapList());
                  else box.append(add("p", { text: ch ? "It kept the questions in the quick draft and checked their order." : "It checked the order of the paper." }));
                  if (typeof r.cost === "number") box.append(add("p", { class: "muted small", text: `This cost about US$${r.cost.toFixed(2)}${r.took ? ` and took about ${plural(Math.max(1, Math.round(r.took / 60000)), "minute")}` : ""}.` }));
                };
                fill();
                return { update: fill };
              },
            },
            {
              type: "choice", name: "use", label: "Which paper do you want?", default: "ai", layout: "list",
              options: [
                { value: "ai", label: "The AI-improved paper" },
                { value: "draft", label: "The quick draft", description: "You can still switch later with Undo in the Your paper panel." },
              ],
            },
          ],
        },
        {
          id: "rewrites",
          title: "Alternative questions",
          help: "The AI writes alternative versions of your questions (same skill tested, new numbers or a new setting) into the variant bank (an encrypted store that remembers every one, so a question is only ever paid for once). You approve each one in the next step.",
          skip: (a) => !variantsWanted(a),
          needs: ["variants", "topup"],
          gate: { escape: { label: "Carry on with shuffling only" }, waitLabel: "Waiting for the alternative questions…" },
          fields: [{
            type: "custom",
            // A headline, a short two-line summary of what was stored and written, any problems as a list, and the cost.
            render(box, ctx) {
              const add = (tag, attrs, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(attrs || {})) { if (k === "text") n.textContent = v; else n.setAttribute(k, v); } n.append(...kids); return n; };
              const fill = () => {
                box.textContent = "";
                const rs = ["variants", "topup"].map((k) => ctx && ctx.tasks && ctx.tasks.result(k)).filter((r) => r && !r.skipped);
                if (!rs.length) { box.append(add("p", { class: "wiz-note is-info", text: "No alternative questions were written." })); return; }
                const have = Math.max(...rs.map((r) => r.have || 0)), usd = rs.reduce((n, r) => n + (r.usd || 0), 0);
                const bad = rs.flatMap((r) => r.errors || []);
                box.append(add("p", { class: "wiz-draft-lead", text: "Alternative questions ready" }),
                  add("ul", { class: "wiz-draft-notes" },
                    add("li", { text: `${have} were already stored` }),
                    add("li", { text: "the rest were written just now" })),
                  add("p", { class: "muted small", text: usd ? `They cost about US$${usd.toFixed(2)}.` : "Nothing new needed writing, so this was free." }));
                if (bad.length) box.append(add("p", { class: "wiz-label", text: bad.length === 1 ? "One problem" : `${bad.length} problems` }), add("ul", { class: "wiz-draft-notes" }, ...bad.map((e) => add("li", { text: String(e) }))));
              };
              fill();
              return { update: fill };
            },
          }],
        },
        {
          id: "final",
          title: "Check the whole test",
          wide: true,
          help: "Here is the finished test from start to end. Each question is on the left with its mark scheme on the right, and any alternative questions you accepted for the extra versions underneath. Use Back to change anything.",
          needs: ["draft"],
          fields: [{
            type: "custom",
            render(el, ctx) {
              const a = ctx.answers;
              let mounted = null, gone = false;
              el.textContent = "Putting your paper together…";
              // the paper has to be in the panel to be shown: this places the AI's paper (or the quick draft) there, as finishing would
              host.finish(finishSpecOf(a, ctx))
                .then(() => {
                  const ready = variantsWanted(a) && ctx.tasks.usable("variants") && ctx.tasks.usable("topup");
                  return host.finalPreviewMount(el, {
                    alts: num(a.alts) || 1, numbers: a.versions === "yes" && ready && !!a.numbers, context: a.versions === "yes" && ready && !!a.context,
                    replace: host.replacements && host.replaceQuestion ? { candidates: host.replacements, apply: host.replaceQuestion } : null,
                  });
                })
                .then((m) => { if (gone) m.destroy(); else mounted = m; })
                .catch((e) => { if (!gone) el.textContent = `The preview could not be shown (${e.message}). You can still carry on: the paper is built when you press the last button.`; });
              return { destroy() { gone = true; if (mounted) mounted.destroy(); } };
            },
          }],
        },
        {
          id: "confirm",
          title: "Ready",
          help: "Press the “View export formats” button (bottom right) to build the paper. The next screen lets you download the paper as PDF or Word, with or without the mark scheme (or the mark scheme on its own), and also puts it in the “Your paper” panel, where you can change it by hand.",
          fields: [{
            type: "summary",
            rows: (a, ctx) => {
              const sizes = sizesOf(a, (k) => has(a, k));
              const subject = (subjects.find((s) => s.key === a.subject) || {}).name || "";
              const chapters = chaptersOf(a);
              const r = ctx && ctx.tasks && ctx.tasks.result("aibuild");
              const usingAI = aiUseful(a) && a.use !== "draft" && r && !r.skipped;
              return [
                ["Subject", subject],
                ["Topics", chapters ? topicsText(chapters) : "The whole syllabus"],
                ["In the test", describe(sizes, a.method) || "Nothing yet"],
                ...(a.versions === "yes" ? [["Versions", `${num(a.alts) + 1} (A to ${String.fromCharCode(65 + num(a.alts))}): ${[a.shuffle ? "shuffled" : "", a.numbers ? "new numbers" : "", a.context ? "new context" : ""].filter(Boolean).join(", ")}`]] : []),
                ["Questions chosen by", usingAI ? "The AI (checked for give-aways)" : "The quick draft"],
                ...(usingAI && noteOf(a) ? [["Note for the AI", noteOf(a)]] : []),
                ...(String(a.title || "").trim() ? [["Title", String(a.title).trim()]] : []),
                ...(minutesOf(a) ? [["Time allowed", minutesText(minutesOf(a))]] : []),
              ];
            },
          }],
        },
      ],
      onFinish: async (a, ctx) => {
        const out = await host.finish(finishSpecOf(a, ctx));
        out.use = { sitting: a.unseen ? a.sitting || "ask" : "ask", sitDate: a.sitDate || "", release: !!a.release, releaseDate: a.releaseDate || "" };
        out.kahoot = !!host.canKahoot && host.canKahoot();
        if (a.versions !== "yes") return out;
        // Only use the AI's rewrites if they finished (the teacher may have chosen to carry on without them).
        const ready = variantsWanted(a) && ctx.tasks.usable("variants") && ctx.tasks.usable("topup");
        host.versions({ shuffle: !!a.shuffle, numbers: ready && !!a.numbers, context: ready && !!a.context, alts: num(a.alts) || 1, methodAlts: methodAltsOf(a) });
        return { ...out, versions: true, message: `${out.message} Your extra versions are set up: open them to review and download.` };
      },
      done: {
        title: () => "Your paper is ready",
        text: (r) => (r && r.message) || "The paper is in the “Your paper” panel.",
        closeLabel: "Go to the question bank",
        back: true,                                       // Back goes to this "Ready" screen, to change something and build again
        keep: true,                                       // the question bank's "Build a test" link can bring this screen back
        render(el, r, ctx) {
          if (!r) return;
          const say = document.createElement("p");
          say.className = "muted small"; say.setAttribute("role", "status");
          const add = (label, run) => {
            const b = document.createElement("button");
            b.type = "button"; b.className = "wide"; b.textContent = label;
            b.addEventListener("click", async () => {
              b.disabled = true; say.textContent = "";
              try { say.textContent = (await run()) || ""; } finally { b.disabled = false; }
            });
            el.append(b);
          };
          const group = (heading, items) => {
            const h = document.createElement("p");
            h.className = "wiz-dl-head"; h.textContent = heading;
            el.append(h);
            items.forEach(([label, format, what]) => add(label, () => host.download(format, r.use, what)));
          };
          group("The paper", [
            ["Download PDF with mark scheme", "pdf", "with"],
            ["Download PDF without mark scheme", "pdf", "without"],
            ["Download Word with mark scheme", "word", "with"],
            ["Download Word without mark scheme", "word", "without"],
          ]);
          group("The mark scheme on its own", [
            ["Download mark scheme as PDF", "pdf", "marks"],
            ["Download mark scheme as Word", "word", "marks"],
          ]);
          if (r.kahoot) add("Make a Kahoot quiz…", () => { ctx.close("finish"); setTimeout(() => host.openKahoot(), 0); return ""; });
          if (r.versions) add("Review and download the extra versions", () => { ctx.close("finish"); setTimeout(() => host.openVersions(), 0); return ""; });
          el.append(say);
        },
      },
    };
  }

  function register(Hub, Wizard) {
    Hub.register({
      id: "build-test", order: 10,
      title: "Build a test",
      description: "Choose the topics and size, and get a ready-made paper",
      status: () => Wizard.status("build-test"),
      async start(host) {
        if (host.ready) await host.ready();               // the subjects' papers finish loading at start-up
        let remembered = {};
        try { remembered = { subject: localStorage.getItem("qbank.subject") || undefined }; } catch { /* ignore */ }
        Hub.launch(definition(host, remembered));
      },
    });
  }

  const api = { noteOf, topicOptions, topicsText, firstLookMs, definition, register, describe, methodMarksOf, sizesOf, PAPERS };
  if (typeof module === "object" && module.exports) module.exports = api;
  else { root.WzBuild = api; if (root.Hub && root.Wizard) register(root.Hub, root.Wizard); }
})(typeof window !== "undefined" ? window : globalThis);
