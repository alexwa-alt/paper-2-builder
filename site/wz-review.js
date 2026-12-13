/* The "Review AI-written questions" wizard (staff only): choose which pile of drafts, say whether you are sharing the
   work with colleagues, then land in Review mode with that bank and share already set.

   definition(banks, host, remembered) is pure (no page code), so tests/hub_check.mjs can run it in Node.
     banks:      [{key, label, count}], the banks that have drafts (from host.reviewBanks)
     host:       {review(bankKey, {k, n})}
     remembered: {k, n}, the share this reviewer used last time (optional) */
(function (root) {
  "use strict";

  const plural = (n, w) => `${n.toLocaleString()} ${w}${n === 1 ? "" : "s"}`;

  function definition(banks, host, remembered = {}) {
    const lastN = remembered.n > 1 ? remembered.n : 2;
    const lastK = remembered.k >= 1 && remembered.k <= lastN ? remembered.k : 1;
    const byKey = new Map(banks.map((b) => [b.key, b]));
    return {
      id: "review-drafts",
      version: 1,
      title: "Review AI-written questions",
      finishLabel: "Start reviewing",
      busyLabel: "Opening Review mode…",
      steps: [
        {
          id: "bank",
          title: "Which questions do you want to review?",
          help: "Each paper has its own pile of AI-written drafts waiting for a teacher's decision.",
          fields: [{
            type: "choice", name: "bank", label: "Paper",
            options: banks.map((b) => ({ value: b.key, label: b.label, description: plural(b.count, "draft") })),
            layout: "list",
          }],
          validate: () => (banks.length ? null : "There are no AI-written drafts to review yet. Ask for some to be written first."),
        },
        {
          id: "share",
          title: "Is anyone helping you?",
          help: "If several colleagues review the same pile, you can split it so nobody checks the same question twice.",
          fields: [
            {
              type: "choice", name: "mode", label: "How will you review?", default: "solo", layout: "list",
              options: [
                { value: "solo", label: "Just me", description: "You will see every draft in the pile." },
                { value: "split", label: "Split it with colleagues", description: "Each reviewer sees a different share of the drafts." },
              ],
            },
            { type: "number", name: "n", label: "How many reviewers are there in total?", min: 2, max: 99, integer: true, default: lastN, show: (a) => a.mode === "split" },
            { type: "number", name: "k", label: "Which reviewer are you?", hint: "Each person picks a different number, starting from 1.", min: 1, max: 99, integer: true, default: lastK, show: (a) => a.mode === "split" },
          ],
          validate: (a) => (a.mode === "split" && a.k > a.n ? [{ name: "k", message: "Your reviewer number can't be higher than the number of reviewers." }] : null),
        },
        {
          id: "confirm",
          title: "Ready to start",
          help: "This opens Review mode: one draft at a time, with the usual filters to narrow them down.",
          fields: [
            {
              type: "summary",
              rows: (a) => [
                ["Paper", (byKey.get(a.bank) || {}).label || ""],
                ["Drafts in the pile", plural((byKey.get(a.bank) || {}).count || 0, "draft")],
                ["Reviewing", a.mode === "split" ? `Share ${a.k} of ${a.n}` : "Every draft"],
              ],
            },
            { type: "note", text: "For each draft you choose Release (students can see it), Reserve (staff only, for tests with unseen questions) or Reject. Nothing changes until you press Send decisions." },
          ],
        },
      ],
      onFinish: async (a) => host.review(a.bank, a.mode === "split" ? { k: a.k, n: a.n } : { k: 1, n: 1 }),
    };
  }

  function register(Hub, Wizard) {
    Hub.register({
      id: "review", order: 40,
      title: "Review AI-written questions",
      description: "Decide which drafts students see, staff keep, or get rejected",
      async start(host) {
        let banks = [];
        try { banks = await host.reviewBanks(); } catch { banks = []; }
        let remembered = {};
        try { const [k, n] = (localStorage.getItem("qbank.review.share") || "").split("/").map(Number); remembered = { k, n }; } catch { /* ignore */ }
        Hub.launch(definition(banks, host, remembered));
      },
    });
  }

  const api = { definition, register };
  if (typeof module === "object" && module.exports) module.exports = api;
  else { root.WzReview = api; if (root.Hub && root.Wizard) register(root.Hub, root.Wizard); }
})(typeof window !== "undefined" ? window : globalThis);
