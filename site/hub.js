/* The staff home screen: "What do you want to do?" (staff only).

   After the staff password, staff land here instead of on the question bank. Each card is one task. A card either
   opens a WIZARD (a step-by-step helper, see wizard.js) or goes somewhere directly ("Browse the Question Bank").

   Each wizard lives in its own file (wz-review.js, ...) and adds its card with Hub.register(). Cards that are
   planned but not built yet are listed in SOON below, so staff can see what is coming; turning one on means
   registering a real card with the same id.

   A card is { id, title, description, order, start(host) }. `host` is what the page (app.js) offers the cards:
     host.browse()                      leave this screen for the question bank
     host.reviewBanks()                 (async) the banks that have AI-written drafts: [{key, label, count}]
     host.review(bankKey, {k, n})       (async) open Review mode on a bank, showing reviewer k's share of n
   Cards call Hub.launch(definition) to open a wizard; when it finishes the hub closes itself. */
window.Hub = (() => {
  "use strict";

  const SKIP_KEY = "qbank.hub.skip";
  const cards = new Map();
  let host = null;
  let el = null;

  // Planned wizards. A real card with the same id replaces its entry.
  const SOON = [
    { id: "build-test", order: 10, title: "Build a test", description: "Choose the paper, topics and size, and get a finished test to print" },
    { id: "quick-quiz", order: 20, title: "Make a quick quiz", description: "A Kahoot quiz or lesson starter from one topic" },
    { id: "generate", order: 30, title: "Get more questions written", description: "Ask the AI for questions where the bank is thin" },
  ];
  const BROWSE = { id: "browse", order: 100, title: "Browse the Question Bank", description: "Search and filter every question, and build a paper by hand", browse: true };

  const recall = () => { try { return localStorage.getItem(SKIP_KEY) === "1"; } catch { return false; } };
  const remember = (on) => { try { if (on) localStorage.setItem(SKIP_KEY, "1"); else localStorage.removeItem(SKIP_KEY); } catch { /* ignore */ } };

  function register(card) {
    if (!card || !card.id || typeof card.start !== "function") throw new Error("A hub card needs an id and a start function.");
    cards.set(card.id, { order: 50, ...card });
    if (el && !el.hidden) render();
  }

  function all() {
    const list = new Map(SOON.map((c) => [c.id, { ...c, soon: true }]));
    for (const [id, c] of cards) list.set(id, c);
    list.set(BROWSE.id, BROWSE);
    return [...list.values()].sort((a, b) => a.order - b.order);
  }

  function button(c) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "landing-btn hub-card" + (c.browse ? " is-browse" : "") + (c.soon ? " is-soon" : "");
    b.dataset.card = c.id;
    const t = document.createElement("strong"); t.textContent = c.title;
    const d = document.createElement("span"); d.textContent = c.description || "";
    b.append(t, d);
    if (c.soon) {
      b.disabled = true;
      const tag = document.createElement("em"); tag.className = "hub-soon"; tag.textContent = "Coming soon";
      b.append(tag);
    } else {
      b.addEventListener("click", () => (c.browse ? host.browse() : c.start(host)));
    }
    return b;
  }

  function render() {
    const grid = el.querySelector(".hub-cards");
    grid.textContent = "";
    for (const c of all()) grid.append(button(c));
    el.querySelector("#hub-skip").checked = recall();
  }

  function show(h) {
    host = h;
    el = el || document.getElementById("hub");
    if (!el.dataset.wired) {
      el.dataset.wired = "1";
      el.querySelector("#hub-skip").addEventListener("change", (e) => remember(e.target.checked));
    }
    render();
    el.hidden = false;
    document.body.classList.add("hub-open");
    (el.querySelector(".hub-card:not(:disabled)") || el).focus();
  }

  function hide() {
    if (!el) return;
    el.hidden = true;
    document.body.classList.remove("hub-open");
    if (window.Wizard) Wizard.closeAll("exit");
  }

  /* Opens a wizard on top of the hub. Exit returns to the hub; finishing a wizard that has done its job leaves the hub. */
  function launch(def, options = {}) {
    return Wizard.open(def, {
      ...options,
      onExit: (e) => { if (e.reason === "finish") hide(); if (options.onExit) options.onExit(e); },
    });
  }

  return { register, show, hide, launch, skipped: recall, all, get open() { return !!el && !el.hidden; } };
})();
