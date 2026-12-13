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
     remembered: {subject}, what was chosen last time (optional) */
(function (root) {
  "use strict";

  const plural = (n, w) => `${n.toLocaleString()} ${w}${n === 1 ? "" : "s"}`;
  const PAPERS = [
    { key: "p2", name: "Paper 2", what: "multiple choice", unit: "questions", hint: "1 mark each" },
    { key: "p4", name: "Paper 4", what: "theory", unit: "marks", hint: "" },
    { key: "p6", name: "Paper 6", what: "practical", unit: "marks", hint: "" },
  ];
  const num = (v) => Math.max(0, Math.round(+v || 0));
  const sizesOf = (a, has) => Object.fromEntries(PAPERS.map((p) => [p.key, has(p.key) ? num(a[p.key]) : 0]));
  // "Paper 2 (10 questions), Paper 4 (40 marks), a method question"
  function describe(sizes, method) {
    const parts = PAPERS.filter((p) => sizes[p.key] > 0).map((p) => `${p.name}: ${plural(sizes[p.key], p.unit.replace(/s$/, ""))}`);
    if (method) parts.push("a method question to finish");
    return parts.join(", ");
  }
  // The typical size of the method questions on offer (the middle one), to add to the total.
  const methodMarksOf = (m) => (m && m.marks && m.marks.length ? [...m.marks].sort((x, y) => x - y)[Math.floor(m.marks.length / 2)] : 0);

  function definition(host, remembered = {}, opts = {}) {
    const pollFirstMs = opts.pollFirstMs ?? 15000, pollMs = opts.pollMs ?? 20000;
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    const subjects = host.subjects();
    const catalogs = {};                                    // subject key -> what host.catalog() returned
    const has = (a, k) => !!(catalogs[a.subject] && catalogs[a.subject].papers[k]);
    const chaptersOf = (a) => (a.scope === "all" || !Array.isArray(a.chapters) ? null : a.chapters);
    const supplyOf = (a) => host.supply(a.subject, chaptersOf(a));
    const methodOf = (a) => (a.method ? methodMarksOf(supplyOf(a).method) : 0);
    const specOf = (a) => ({
      subject: a.subject, chapters: chaptersOf(a), sizes: sizesOf(a, (k) => has(a, k)), method: !!a.method && has(a, "p6"),
      unseen: !!a.unseen,
    });
    // The AI has something to do unless the test is only a method question (which is never rewritten).
    const aiUseful = (a) => !!a.ai && PAPERS.some((p) => has(a, p.key) && num(a[p.key]) > 0);
    const BUILD_FROM = ["subject", "scope", "chapters", "p2", "p4", "p6", "method", "unseen", "ai"];
    let drafting = null;                                    // the promise of the quick draft being built (read by the AI task)

    return {
      id: "build-test",
      version: 1,
      title: "Build a test",
      finishLabel: "Build the quick draft",
      busyLabel: "Building your quick draft…",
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
          estimateMs: 180000,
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
            await sleep(Math.max(0, (handle.since || Date.now()) + pollFirstMs - Date.now()));
            while (!ctl.aborted) {
              let r = null;
              try { r = await host.aiPoll(handle); } catch { r = null; }          // a network blip: try again
              if (r) {
                if (!r.ok) throw new Error(`The AI could not build the paper${r.error ? ": " + r.error : ""}.`);
                // Only what the later screens need is kept in saved progress.
                return { ok: true, order: r.order, swaps: r.swaps, concerns: r.concerns, cost: r.cost, bank: handle.bank, mixed: !!handle.mixed,
                  ...(typeof r.cost === "number" ? { usd: r.cost } : {}) };
              }
              ctl.report("waiting for the result");
              await sleep(pollMs);
            }
            return { skipped: true };
          },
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
          title: "What has been taught?",
          help: "Questions come only from the topics you choose. Choose “whole syllabus” for an end-of-year test.",
          needs: ["catalog"],
          fields: [
            {
              type: "choice", name: "scope", label: "Which topics?", default: "all", layout: "list",
              options: [
                { value: "all", label: "The whole syllabus" },
                { value: "some", label: "Only some topics", description: "You choose them next." },
              ],
            },
            {
              type: "multi", name: "chapters", label: "Topics", min: 1, show: (a) => a.scope === "some",
              options: (a) => ((catalogs[a.subject] || {}).chapters || []).map((c) => ({ value: String(c.num), label: `${c.num} ${c.title}`, description: plural(c.count, "question") })),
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
          id: "options",
          title: "How much help from the AI?",
          help: "These choices change which questions are picked, so they are asked before the work starts. Pressing Next builds your quick draft at once and, if you want it, sends it to the AI.",
          starts: ["draft", "aibuild"],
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
            { type: "toggle", name: "cover", label: "Add an exam-style cover page", default: true },
            { type: "toggle", name: "key", label: "Put the answers / mark scheme on the last page", default: true, hint: "Untick it to print a copy for students." },
          ],
        },
        {
          id: "draft",
          title: "Your quick draft",
          help: (a, ctx) => (aiUseful(a) ? "This is what the conventional builder made. The AI is improving it in the background; you will see what it changed next." : "This is what the conventional builder made."),
          needs: ["draft"],
          fields: [{
            type: "note",
            text: (a, ctx) => {
              const d = ctx && ctx.tasks && ctx.tasks.result("draft");
              if (!d) return "";
              const pv = host.preview();
              return [d.message, ...pv.lines, pv.minutes ? `Time allowed: about ${pv.minutes} minutes.` : ""].filter(Boolean).join("\n");
            },
          }],
        },
        {
          id: "join",
          title: "The AI-improved paper",
          help: "The AI chose the final questions from a wider shortlist and checked the paper for give-aways and overlaps.",
          skip: (a) => !aiUseful(a),
          needs: ["aibuild"],
          gate: { escape: { label: "Use the quick draft instead", run: (ctx) => ctx.set("use", "draft") }, waitLabel: "Waiting for the AI…" },
          fields: [
            {
              type: "note",
              text: (a, ctx) => {
                const r = ctx && ctx.tasks && ctx.tasks.result("aibuild");
                if (!r || r.skipped) return "You are using the quick draft.";
                const n = (r.concerns || []).length, sw = r.swaps || [];
                const lines = [n ? `The AI found ${plural(n, "concern")} and handled ${n === 1 ? "it" : "them"}.` : "The AI found no give-aways or overlaps."];
                if (sw.length) lines.push(`${plural(sw.length, "question")} swapped from the quick draft:`, ...sw.map((x) => "• " + x));
                else lines.push("It kept the questions in the quick draft and checked their order.");
                if (typeof r.cost === "number") lines.push(`This cost about US$${r.cost.toFixed(2)}.`);
                return lines.join("\n");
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
          id: "confirm",
          title: "Ready",
          help: "Pressing the button puts the paper in the “Your paper” panel, where you can change it by hand, preview it and download it.",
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
                ["Topics", chapters ? plural(chapters.length, "topic") : "The whole syllabus"],
                ["In the test", describe(sizes, a.method) || "Nothing yet"],
                ["Questions chosen by", usingAI ? "The AI (checked for give-aways)" : "The quick draft"],
                ...(String(a.title || "").trim() ? [["Title", String(a.title).trim()]] : []),
              ];
            },
          }],
        },
      ],
      onFinish: async (a, ctx) => {
        const draft = ctx && ctx.tasks && ctx.tasks.result("draft");
        const r = ctx && ctx.tasks && ctx.tasks.result("aibuild");
        const useAI = aiUseful(a) && a.use !== "draft" && r && !r.skipped && ctx.tasks.usable("aibuild");
        return host.finish({
          ...specOf(a), title: String(a.title || "").trim(), cover: !!a.cover, key: !!a.key,
          ai: useAI ? r : null, methodRef: draft ? draft.method || null : null,
        });
      },
      done: {
        title: () => "Your paper is ready",
        text: (r) => (r && r.message) || "The paper is in the “Your paper” panel.",
        closeLabel: "Open it in the question bank",
      },
    };
  }

  function register(Hub, Wizard) {
    Hub.register({
      id: "build-test", order: 10,
      title: "Build a test",
      description: "Choose the topics and size, and get a ready-made paper",
      async start(host) {
        if (host.ready) await host.ready();               // the subjects' papers finish loading at start-up
        let remembered = {};
        try { remembered = { subject: localStorage.getItem("qbank.subject") || undefined }; } catch { /* ignore */ }
        Hub.launch(definition(host, remembered));
      },
    });
  }

  const api = { definition, register, describe, methodMarksOf, sizesOf, PAPERS };
  if (typeof module === "object" && module.exports) module.exports = api;
  else { root.WzBuild = api; if (root.Hub && root.Wizard) register(root.Hub, root.Wizard); }
})(typeof window !== "undefined" ? window : globalThis);
