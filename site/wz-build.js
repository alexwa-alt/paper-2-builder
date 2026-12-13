/* The "Build a test" wizard (staff only). This file is the first stage: it asks what the test is for and builds the
   quick draft (the paper the ordinary builder makes instantly, with no AI). The AI build and the variants are added
   in later stages (see PLAN-build-test-wizard.md).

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
       build(spec):                      Promise<{ok, message, ...}>   builds the quick draft into the "Your paper" panel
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

  function definition(host, remembered = {}) {
    const subjects = host.subjects();
    const catalogs = {};                                    // subject key -> what host.catalog() returned
    const has = (a, k) => !!(catalogs[a.subject] && catalogs[a.subject].papers[k]);
    const chaptersOf = (a) => (a.scope === "all" || !Array.isArray(a.chapters) ? null : a.chapters);
    const supplyOf = (a) => host.supply(a.subject, chaptersOf(a));
    const methodOf = (a) => (a.method ? methodMarksOf(supplyOf(a).method) : 0);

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
          title: "A few last choices",
          help: "These change which questions are picked, so they are asked now.",
          fields: [
            {
              type: "toggle", name: "unseen", label: "Prefer questions students haven't seen", default: true,
              hint: "Uses staff-only (reserved) questions first, so the test is fair for a class that has practised on the released ones.",
            },
            { type: "text", name: "title", label: "Title of the test", required: false, hint: "Leave it blank and we will name it from the topics." },
          ],
        },
        {
          id: "confirm",
          title: "Ready to build the quick draft",
          help: "The quick draft is made instantly, with no AI. It opens in the “Your paper” panel, where you can change it by hand.",
          fields: [{
            type: "summary",
            rows: (a) => {
              const sizes = sizesOf(a, (k) => has(a, k));
              const subject = (subjects.find((s) => s.key === a.subject) || {}).name || "";
              const chapters = chaptersOf(a);
              return [
                ["Subject", subject],
                ["Topics", chapters ? plural(chapters.length, "topic") : "The whole syllabus"],
                ["In the test", describe(sizes, a.method) || "Nothing yet"],
                ["Questions", a.unseen ? "Prefer questions students haven't seen" : "Any released questions"],
                ...(String(a.title || "").trim() ? [["Title", String(a.title).trim()]] : []),
              ];
            },
          }],
        },
      ],
      onFinish: async (a) => {
        const sizes = sizesOf(a, (k) => has(a, k));
        return host.build({
          subject: a.subject, chapters: chaptersOf(a), sizes, method: !!a.method && has(a, "p6"),
          unseen: !!a.unseen, title: String(a.title || "").trim(),
        });
      },
      done: {
        title: (a) => "Your quick draft is ready",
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
