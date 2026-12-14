/* IGCSE question bank - browsing, filtering and paper building.

   Staff mode (after the staff password, see vault.js and staff.js) adds two things:
   - reserved questions: AI-written questions kept encrypted for staff only, shown with the "Question pool" filter;
   - Review mode: the list shows the AI drafts waiting for a decision instead of the question bank, with the same
     filters, and the paper panel becomes a Decisions panel (release, reserve or reject, then send). */
(() => {
  "use strict";

  const $ = (sel, el = document) => el.querySelector(sel);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // Used until the first extraction or tagging run writes data/manifest.json.
  const DEFAULT_MANIFEST = {
    subjects: [
      { key: "biology", name: "Biology", code: "0610", syllabus: "data/biology/syllabus.json", banks: [
        { key: "biology-p2", label: "Paper 2", long: "Multiple choice", kind: "mcq", data: "data/biology/p2" },
        { key: "biology-p4", label: "Paper 4", long: "Theory", kind: "structured", focus: "theory", minutes_per_mark: 1, data: "data/biology/p4" },
        { key: "biology-p6", label: "Paper 6", long: "Alternative to practical", kind: "structured", data: "data/biology/p6" }] },
      { key: "chemistry", name: "Chemistry", code: "0620", syllabus: "data/chemistry/syllabus.json", banks: [
        { key: "chemistry-p2", label: "Paper 2", long: "Multiple choice", kind: "mcq", data: "data/chemistry/p2" },
        { key: "chemistry-p4", label: "Paper 4", long: "Theory", kind: "structured", focus: "theory", minutes_per_mark: 1, data: "data/chemistry/p4" },
        { key: "chemistry-p6", label: "Paper 6", long: "Alternative to practical", kind: "structured", data: "data/chemistry/p6" }] },
      { key: "physics", name: "Physics", code: "0625", syllabus: "data/syllabus.json", banks: [
        { key: "physics-p2", label: "Paper 2", long: "Multiple choice", kind: "mcq", data: "data" },
        { key: "physics-p4", label: "Paper 4", long: "Theory", kind: "structured", focus: "theory", minutes_per_mark: 1, data: "data/physics/p4" },
        { key: "physics-p6", label: "Paper 6", long: "Alternative to practical", kind: "structured", data: "data/p6" }] },
    ],
    skills: {
      readings: "Readings", tables: "Tables", graphs: "Graphs", calculations: "Calculations",
      conclusions: "Conclusions", planning: "Planning", precautions: "Precautions and accuracy",
      drawings: "Drawings", tests: "Tests and identification",
    },
    theory_types: {
      recall: "Knowledge and recall", explanation: "Describe and explain", calculation: "Calculations",
      data: "Data, graphs and diagrams", application: "Unfamiliar contexts",
    },
  };
  // Papers saved before subjects existed keep their storage keys.
  const LEGACY_STORE = { "physics-p2": "qb0625.paper.v1", "physics-p6": "qb0625.paper.p6.v1" };
  const LEGACY_HASH = { p2: "physics-p2", p6: "physics-p6" };
  const SUBJECT_ORDER = ["biology", "chemistry", "physics"];

  const SESSION_LABEL = { m: "Feb/Mar", s: "May/Jun", w: "Oct/Nov", ai: "AI-written",
    gemini: "Gemini", claude: "Claude", unknown: "Unknown AI" };     // the last three: who wrote a draft
  const SHARE_KEY = "qbank.review.share";
  const TYPE_LABEL = {
    calculation: "Calculation", graph_or_diagram: "Graph or diagram",
    practical: "Practical", conceptual: "Conceptual",
  };
  let SKILL_LABEL = DEFAULT_MANIFEST.skills;
  let THEORY_LABEL = DEFAULT_MANIFEST.theory_types;
  const DIFF_LABEL = { 1: "Easier", 2: "Standard", 3: "Harder" };
  const PAGE_SIZE = 40;

  const state = {
    subjects: [], subject: null, syllabi: {},
    bank: null, available: [], cache: {},
    questions: [], byId: new Map(), sections: [], chapters: [],
    sectionTitle: {}, objectives: new Map(),
    filtered: [], limit: PAGE_SIZE,
    paper: [], expanded: new Set(), msOpen: new Set(),
    f: {}, showAnswers: false, sort: "book",
    raw: {},                    // fetched bank files, reused when staff mode changes
    staff: false,               // staff mode: the staff password has been entered on this device
    review: false,              // Review mode: the list shows drafts waiting for a decision
    normal: null,               // the bank, filters and sort to return to when Review mode ends
    sel: null,                  // the selected draft in Review mode (keyboard shortcuts act on it)
    reviewLoaded: 0,            // when the drafts shown were loaded (Staff.loadedAt)
  };
  const isMCQ = () => state.bank.kind === "mcq";
  // Tier (Core / Extended): always for multiple choice; for theory and practical banks only once some of their
  // questions record a tier (Paper 4 has Extended and, from Paper 3, Core questions; Paper 6 has none).
  const hasTiers = () => isMCQ() || state.questions.some((q) => q.allLevels.length);
  const tierLabel = (levels) => levels.map((l) => (l === "core" ? "Core" : "Extended")).join(" + ");
  // True when a question passes a set of ticked tiers (none ticked = all). Questions with no tier always pass.
  const tierOK = (q, set) => !set.size || !q.allLevels.length || q.allLevels.some((l) => set.has(l));
  const isTheory = () => state.bank.focus === "theory";
  const kindLabels = () => (isMCQ() ? TYPE_LABEL : isTheory() ? THEORY_LABEL : SKILL_LABEL);

  function emptyFilters() {
    return { text: "", sections: new Set(), levels: new Set(), sessions: new Set(),
             types: new Set(), diffs: new Set(), yearFrom: 0, yearTo: 9999,
             subpoint: "", hidePaper: false, pool: "students", decision: "undecided", shareK: 1, shareN: 1 };
  }

  // ------------------------------------------------------------ storage
  const store = {
    load() {
      try { return JSON.parse(localStorage.getItem(storeKey())) || {}; } catch { return {}; }
    },
    save() {
      if (inMixed()) { syncMixed(); saveMixed(); return; }
      try {
        localStorage.setItem(storeKey(), JSON.stringify({
          ids: state.paper, title: $("#p-title").value, cover: $("#p-cover").checked,
          key: $("#p-key").checked, refs: $("#p-refs").checked,
        }));
      } catch { /* storage unavailable: the paper just won't persist */ }
    },
  };
  function storeKey() { return LEGACY_STORE[state.bank.key] || `qbank.paper.${state.bank.key}.v1`; }

  // ------------------------------------------------------------ mixed tests (state)
  // A mixed test holds questions from several papers of one subject, in sections (Paper 2 multiple choice first,
  // then Paper 4, then Paper 6), numbered straight through. While it is open, the paper panel shows the whole test
  // and state.paper is the section of the paper being browsed, so adding, removing and reordering work as usual.
  // Saved per subject: {on, sections: {bankKey: [ids]}, title, cover, key, refs}. The papers' own saved
  // papers are left alone.
  let mixed = null;
  const inMixed = () => !!(mixed && mixed.on && state.bank && !state.review);
  const mixedKey = () => `qbank.mixed.${state.subject.key}.v1`;
  function loadMixed() {
    try { mixed = JSON.parse(recall(mixedKey())) || null; } catch { mixed = null; }
  }
  function saveMixed() {
    try {
      if (mixed) localStorage.setItem(mixedKey(), JSON.stringify(mixed));
      else localStorage.removeItem(mixedKey());
    } catch { /* storage unavailable */ }
  }
  // Copy the panel (current section, title and options) into the mixed test.
  function syncMixed() {
    mixed.sections[state.bank.key] = state.paper.slice();
    Object.assign(mixed, { title: $("#p-title").value, cover: $("#p-cover").checked,
                           key: $("#p-key").checked, refs: $("#p-refs").checked });
  }
  function bankQuestion(bankKey, id) {
    const data = state.cache[bankKey];
    if (!data) return null;
    if (!data.byId) data.byId = new Map(data.all.map((q) => [q.id, q]));
    return data.byId.get(id) || null;
  }
  // The test's sections in paper order: [{bank, ids, questions, letter}], empty sections left out.
  function mixedSections() {
    const out = [];
    for (const b of state.subject.banks) {
      const ids = (b.key === state.bank.key ? state.paper : mixed.sections[b.key] || [])
        .filter((id) => bankQuestion(b.key, id));
      if (ids.length) out.push({ bank: b, ids, questions: ids.map((id) => bankQuestion(b.key, id)) });
    }
    out.forEach((sec, i) => { sec.letter = String.fromCharCode(65 + i); });
    return out;
  }
  const bankKind = (b) => (b.kind === "mcq" ? "mcq" : "structured");
  // The time the real exam would allow, from site/timing.js (the one place the ratios live).
  const mixedMinutes = (secs) => Timing.minutesForSections(secs.map((sec) =>
    ({ bank: sec.bank, count: sec.questions.length, marks: PaperPDF.totalMarks(sec.questions, bankKind(sec.bank)) })));
  // A time the teacher set in the Build a test wizard. It belongs to the paper the wizard built: if the questions in the panel
  // change afterwards, the time goes back to what the marks give.
  let wizardTime = null;   // {minutes, sig}
  const panelSig = () => aiParts().flatMap((p) => p.ids.map((id) => `${p.bank.key}/${id}`)).sort().join(",");
  const timeFor = (worked) => (wizardTime && wizardTime.sig === panelSig() ? wizardTime.minutes : worked);
  const paperMinutes = (qs) => Timing.minutesFor(state.bank, qs.length, PaperPDF.totalMarks(qs, state.bank.kind));
  // Fill the panel from a saved paper or mixed test.
  function applyPanel(saved, defaultTitle) {
    $("#p-title").value = saved.title || defaultTitle;
    $("#p-cover").checked = !!saved.cover;
    $("#p-key").checked = saved.key !== undefined ? saved.key : true;
    $("#p-refs").checked = !!saved.refs;
  }
  function bankDefaultTitle() {
    const subj = state.subject.name;
    return isMCQ() ? `${subj} practice paper` : isTheory() ? `${subj} theory paper` : `${subj} practical paper`;
  }
  // Show the mixed test in the panel (on) or go back to this paper's own paper (off). The mixed test stays saved.
  function showMixed(on) {
    if (!mixed) return;
    if (!on && inMixed()) syncMixed();
    mixed.on = on;
    saveMixed();
    if (on) {
      state.paper = (mixed.sections[state.bank.key] || []).filter((id) => state.byId.has(id));
      applyPanel(mixed, "Mixed test");
    } else {
      const saved = store.load();
      state.paper = (saved.ids || []).filter((id) => state.byId.has(id));
      applyPanel(saved, bankDefaultTitle());
    }
    showPaperMode();
    renderPaper();
    update(true);
  }
  function showPaperMode() {
    const on = inMixed();
    $("#mixed-bar").hidden = !on;
    $("#u-open-mixed").hidden = on || !mixed || !Object.values(mixed.sections).some((ids) => ids.length);
    $("#p-key-label").textContent = on ? "Answer key and mark schemes at the end"
      : isMCQ() ? "Answer key on the last page" : "Mark schemes at the end";
    if (on) $("#mixed-where").textContent = `Questions you add from ${state.bank.label} go into its section.`;
  }
  function remember(key, value) { try { localStorage.setItem(key, value); } catch { /* ignore */ } }
  function recall(key) { try { return localStorage.getItem(key); } catch { return null; } }

  async function fetchJSON(url, fallback) {
    try {
      const r = await fetch(url, { cache: "no-cache" });
      return r.ok ? await r.json() : fallback;
    } catch { return fallback; }
  }

  // ------------------------------------------------------------ data
  async function loadRaw(bank) {
    const old = state.raw[bank.key];
    if (old?.genStale) {          // a decisions job may have changed which questions are released
      old.gen = await fetchJSON(`${bank.data}/generated.json?v=${Date.now()}`, null);
      old.genStale = false;
    }
    if (!state.raw[bank.key]) {
      const [qdata, tags, gen, method] = await Promise.all([
        fetchJSON(`${bank.data}/questions.json`, null),
        fetchJSON(`${bank.data}/tags.json`, {}),
        fetchJSON(`${bank.data}/generated.json`, null),
        bank.kind === "structured" ? fetchJSON(`${bank.data}/method.json`, null) : null,   // Paper 6: the "write a method" questions
      ]);
      state.raw[bank.key] = { qdata, tags, gen, method };
    }
    return state.raw[bank.key];
  }

  async function loadBank(bank) {
    if (state.cache[bank.key]) return state.cache[bank.key];
    const raw = await loadRaw(bank);
    if (!raw.qdata) return null;
    const qdata = structuredClone(raw.qdata), tags = { ...raw.tags };
    // Staff mode: reserved questions are decrypted in this browser and never written to public files.
    const reserved = state.staff ? (await Vault.privateQuestions(bank.key).catch(() => []))
      .filter((q) => q.status === "reserved") : [];
    addGenerated(qdata, tags, raw.gen, reserved);
    if (!qdata.questions?.length) return null;   // an AI-only bank stays "coming soon" until a question is approved

    const repeatsOf = new Map();
    const methodIds = new Set(raw.method?.questions || []);      // scripts/method_questions.py: one part, 6 to 8 marks, planning a method
    for (const q of qdata.questions) {
      q.method = methodIds.has(q.id);
      q.pages = q.pages || [{ image: q.image, w_mm: q.w_mm, h_mm: q.h_mm }];
      q.ms = q.ms || [];
      const t = tags[q.id];
      q.tag = t && t.status === "done" ? t : null;
      q.repeatOf = q.tag?.repeat_of || null;
      if (q.repeatOf) {
        if (!repeatsOf.has(q.repeatOf)) repeatsOf.set(q.repeatOf, []);
        repeatsOf.get(q.repeatOf).push(q);
      }
      q.effSection = q.tag && q.tag.section_ok === false && q.tag.suggested_section
        ? q.tag.suggested_section : q.section;
      q.kinds = q.tag ? (q.tag.skills || q.tag.types || [q.tag.type]) : [];
    }
    for (const q of qdata.questions) {
      const reps = repeatsOf.get(q.id) || [];
      q.allRefs = [...q.refs, ...reps.flatMap((r) => r.refs)];
      q.allLevels = [...new Set([...q.levels, ...reps.flatMap((r) => r.levels)])];
      q.years = [...new Set(q.allRefs.map((r) => r.year))];
      q.sessions = [...new Set(q.allRefs.map((r) => r.session))];
      q.search = ((q.tag?.text || "") + " " + q.allRefs.map((r) => r.paper).join(" ")).toLowerCase();
    }
    const data = {
      all: qdata.questions,
      questions: qdata.questions.filter((q) => !q.repeatOf),
      sections: qdata.sections, chapters: qdata.chapters,
    };
    state.cache[bank.key] = data;
    return data;
  }

  // AI-written questions a teacher approved (generated.json, written by scripts/generator/review_apply.py).
  // They get a made-up reference ("AI-written") so year, session and sort filters treat them like the rest.
  // Reserved questions (staff mode only) are added the same way, marked reserved.
  function addGenerated(qdata, tags, gen, reserved = []) {
    const live = (gen?.questions || []).filter((q) => q.status === "live");
    const last = qdata.questions.reduce((m, q) => Math.max(m, q.refs?.[0]?.sn || 0), 0);
    [...live, ...reserved].forEach((g, i) => {
      const year = +String(g.approved || g.created || "").slice(0, 4) || new Date().getFullYear();
      tags[g.id] = g.tag;
      const q = {
        id: g.id, chapter: g.chapter, section: g.section, levels: g.levels || [], answer: g.answer ?? null,
        generated: true, explanation: g.explanation || "", reserved: g.status === "reserved",
        useDate: g.use_date || "", releaseOn: g.release_on || "",
        refs: [{ sn: last + i + 1, q: i + 1, paper: "AI-written", session: "ai", year, component: 0,
                 level: g.levels?.[0] || "both", answer: g.answer ?? null }],
      };
      if (g.pages) Object.assign(q, { pages: g.pages, ms: g.ms || [], ms_status: g.ms_status });   // structured
      else Object.assign(q, { image: g.image, w_mm: g.w_mm, h_mm: g.h_mm });
      qdata.questions.push(q);
    });
  }

  // ------------------------------------------------------------ subjects
  async function loadSyllabus(subject) {
    if (!(subject.key in state.syllabi)) {
      const data = await fetchJSON(subject.syllabus, null);
      state.syllabi[subject.key] = new Map((data?.objectives || []).map((o) => [o.code, o]));
    }
    return state.syllabi[subject.key];
  }

  function renderSplash() {
    $("#subject-cards").innerHTML = state.subjects.map((s) => {
      const banks = s.banks.filter((b) => b.ready);
      const status = banks.length ? banks.map((b) => `${b.label}: ${b.long}`).join("<br>") : "Coming soon";
      return `<button class="subject-card" data-subject="${s.key}" ${banks.length ? "" : "disabled"}>
        <span class="subject-name">${esc(s.name)}</span>
        <span class="subject-code">${esc(s.code)}</span>
        <span class="subject-status">${status}</span>
      </button>`;
    }).join("");
  }

  // The first screen: Students (no password) or Staff (password). A device that chose Students, or remembered the
  // staff password, skips it. "Home" (students) and Log out (staff) bring it back.
  function showLanding(show) {
    $("#landing").hidden = !show;
    document.body.classList.toggle("landing-open", show);
    if (show) $("#land-students").focus();
  }

  function wireLanding() {
    $("#land-students").addEventListener("click", () => { remember("qbank.role", "students"); showLanding(false); });
    $("#land-staff").addEventListener("click", () => Staff.open());     // the password box; cancelling leaves this screen showing
    // Home: staff go to their "What do you want to do?" screen, students to the Students / Staff screen.
    $("#switch-role").addEventListener("click", () => {
      if (state.staff) { showHub(true); return; }
      try { localStorage.removeItem("qbank.role"); } catch { /* ignore */ }
      showLanding(true);
    });
    $("#back-to-wizard").addEventListener("click", () => { if (window.Hub) Hub.start("build-test", hubHost); });
    window.addEventListener("staffchange", () => {
      const fresh = !$("#landing").hidden;                    // the password was typed on the landing screen
      if (window.Vault?.unlocked) { showLanding(false); if (fresh && !window.Hub?.skipped()) showHub(true); }
      else showHub(false);
    });
  }

  // ------------------------------------------------------------ staff home (hub.js)
  // What the home cards can ask of this page. Each wizard calls these instead of touching the page itself.
  let subjectsLoaded;
  const subjectsReady = new Promise((r) => { subjectsLoaded = r; });
  const hubHost = {
    browse: () => showHub(false),
    async reviewBanks() {
      await Staff.ready();
      return state.subjects.flatMap((s) => s.banks.map((b) => ({ key: b.key, label: `${s.name} ${b.label}: ${b.long}`, count: Staff.drafts(b.key).length })))
        .filter((b) => b.count);
    },
    async review(bankKey, share) {
      $("#f-share-k").value = share.k;
      $("#f-share-n").value = share.n;
      remember(SHARE_KEY, `${share.k}/${share.n}`);
      const subject = subjectOfBank(bankKey);
      if (!state.subject && subject) await chooseSubject(subject.key, bankKey);   // nothing chosen yet: Review mode needs a subject
      showSplash(false);
      await enterReview(bankKey);
    },
    // ---- Build a test wizard (wz-build.js). It fills in the ordinary builder's controls and presses its buttons.
    wizardChanged: updateWizardLink,                  // the wizard was left or finished: show or hide the question bank's link
    ready: () => subjectsReady,                       // resolves once start-up has loaded every subject's papers
    subjects: () => state.subjects.filter((s) => s.banks.some((b) => b.ready)).map((s) => ({ key: s.key, name: s.name })),
    catalog: buildCatalog,
    supply: buildSupply,
    estimate: buildEstimate,
    build: buildQuickDraft,
    aiSend: wizardAISend,
    aiPoll: wizardAIPoll,
    preview: wizardPreview,
    finish: wizardFinish,
    variantsSend: wizardVariantsSend,
    variantsPoll: wizardVariantsPoll,
    versions: wizardVersions,
    methodChoices: wizardMethodChoices,
    setMethod: wizardSetMethod,
    reviewMount: (el, o) => AltTests.reviewMount(el, o),
    planMount: (el, o) => AltTests.planMount(el, o),
    finalPreviewMount: (el, o) => AltTests.finalPreviewMount(el, o),
    replacements: wizardReplacements,
    replaceQuestion: wizardReplaceQuestion,
    openVersions: () => { showHub(false); $("#make-alternatives").click(); },
    download: wizardDownload,
    canKahoot: () => !$("#download-kahoot").hidden && !$("#download-kahoot").disabled,
    openKahoot: () => { showHub(false); $("#download-kahoot").click(); },
    timings: {
      median(key) {
        try { const l = (JSON.parse(localStorage.getItem("qbank.wizard.timings")) || {})[key] || []; if (l.length < 2) return null;
          const m = [...l].sort((a, b) => a - b); return m[Math.floor(m.length / 2)]; } catch { return null; }
      },
      add(key, ms) {
        try { const all = JSON.parse(localStorage.getItem("qbank.wizard.timings")) || {};
          all[key] = [...(all[key] || []), Math.round(ms)].slice(-10); localStorage.setItem("qbank.wizard.timings", JSON.stringify(all)); } catch { /* ignore */ }
      },
    },
  };

  // Make the page ready to build for one subject: the subject chosen, every one of its papers loaded, and no browsing
  // filters left over from before (the wizard asks for everything it needs itself).
  async function buildReady(subjectKey) {
    if (state.review) await exitReview(false);
    if (!state.subject || state.subject.key !== subjectKey) await chooseSubject(subjectKey);
    for (const b of state.available) if (!state.cache[b.key]) await loadBank(b);
    useFullTree();
  }
  // Build the topic list from the paper with the most topics (the three papers' questions are then drawn through it).
  function useFullTree() {
    const banks = PAPER_KINDS.map(bankForKind).filter((b) => b && state.cache[b.key]);
    if (!banks.length) { if (!treeKey || !state.cache[treeKey]) buildUnitTree(); return; }
    const rich = banks.reduce((a, b) => (liveSections(b.key).length > liveSections(a.key).length ? b : a), banks[0]);
    if (wizardTreeKey !== rich.key || treeKey !== rich.key) { wizardTreeKey = rich.key; buildUnitTree(); }
  }
  // Tick the topics in the builder's topic list: a list of unit numbers ("2": the whole unit) and/or subtopic codes ("2.1"), or
  // null for the whole syllabus.
  function buildTick(chapters) {
    const want = chapters ? new Set(chapters.map(String)) : null;
    document.querySelectorAll("#u-topics [data-usec]").forEach((b) => {
      const code = b.dataset.usec;
      b.checked = !want || want.has(code) || want.has(code.split(".")[0]);
    });
    syncUnitChapterBoxes();
    $("#u-tier").value = "";
    state.f = emptyFilters();
    $("#f-text").value = "";
  }
  async function buildCatalog(subjectKey) {
    await buildReady(subjectKey);
    const data = state.cache[treeKey];
    // What each subtopic holds in ALL the subject's papers (not just the one browsed): the tree's own sections, each matched to the
    // same topic in the other papers exactly as the builder will draw them.
    const papers = PAPER_KINDS.map((k) => ({ k, bank: bankForKind(k) })).filter((p) => p.bank && state.cache[p.bank.key]);
    const perBank = papers.map((p) => {
      const c = {};
      state.cache[p.bank.key].questions.forEach((q) => { if (!q.reserved || state.staff) c[q.effSection] = (c[q.effSection] || 0) + 1; });
      return { ...p, counts: c };
    });
    const holds = (code) => {
      const by = {};
      for (const p of perBank) {
        const codes = mapCodes(treeKey, p.bank.key, [code]);
        by[p.k] = [...codes].reduce((n, c) => n + (p.counts[c] || 0), 0);
      }
      return by;
    };
    const sum = (by) => Object.values(by).reduce((n, x) => n + x, 0);
    const chapters = data.chapters.map((ch) => {
      const secs = liveSections(treeKey).filter((x) => String(x.chapter) === String(ch.num));
      const sections = secs.map((x) => { const by = holds(x.code); return { code: x.code, title: x.title, count: sum(by), by }; }).filter((x) => x.count);
      const by = {};
      for (const k of PAPER_KINDS) by[k] = sections.reduce((n, x) => n + (x.by[k] || 0), 0);
      return { num: String(ch.num), title: ch.title, count: sum(by), by, live: secs.length, sections };
    }).filter((c) => c.live && c.count).map(({ live, ...c }) => c);
    const variants = !!(state.staff && window.Vault && Vault.unlocked && state.subject.banks.some((b) => AltAI.BANKS.includes(b.key)));   // the AI can rewrite questions of this subject
    return { chapters, variants, papers: Object.fromEntries(PAPER_KINDS.map((k) => [k, !!bankForKind(k)])) };
  }
  // What the chosen topics hold: questions for Paper 2, marks for Papers 4 and 6, and the method questions.
  function buildSupply(subjectKey, chapters) {
    const none = { p2: 0, p4: 0, p6: 0, method: { count: 0, marks: [] } };
    if (!state.subject || state.subject.key !== subjectKey || !treeKey) return none;
    useFullTree();
    buildTick(chapters);
    const out = { ...none, method: { count: 0, marks: [] } };
    for (const k of PAPER_KINDS) {
      const b = bankForKind(k);
      if (b && state.cache[b.key]) out[k] = UnitTest.capacity(unitPoolFor(b), bankKind(b));
    }
    const b6 = bankForKind("p6");
    if (b6 && state.cache[b6.key]) {
      const methods = unitPoolFor(b6).filter(AltTests.isMethod);
      out.method = { count: methods.length, marks: methods.map((q) => q.tag.marks) };
    }
    return out;
  }
  // Total marks and exam time for the sizes asked for, with the method question's marks added to Paper 6.
  function buildEstimate(subjectKey, sizes, methodMarks) {
    const secs = [];
    for (const k of PAPER_KINDS) {
      const b = bankForKind(k), extra = k === "p6" ? methodMarks || 0 : 0;
      if (!b || !(sizes[k] > 0 || extra)) continue;
      secs.push({ bank: b, count: k === "p2" ? sizes[k] : 1, marks: k === "p2" ? sizes[k] : sizes[k] + extra });
    }
    return { marks: secs.reduce((n, x) => n + x.marks, 0), minutes: Timing.minutesForSections(secs), papers: secs.length };
  }
  // The quick draft: the ordinary builder's paper (End-of-unit test way), then the method question on the end.
  async function buildQuickDraft(spec) {
    await buildReady(spec.subject);
    buildTick(spec.chapters);
    $("#u-unseen").checked = !!spec.unseen;
    PAPER_KINDS.forEach((k) => { stepEl(k).value = spec.sizes[k] || 0; });
    const anySize = PAPER_KINDS.some((k) => spec.sizes[k] > 0);
    const earlier = undoPaper;
    if (anySize) {
      await buildPaper(false, false);
      if (undoPaper === earlier) return { ok: false, message: autoMsgText() || "The quick draft could not be built." };
    }
    let message = anySize ? autoMsgText() : "", method = null;
    if (spec.method) {
      const m = await addMethodQuestion(anySize);
      if (m) { message = `${message} ${m.text}`.trim(); method = m.ref; }
      else message = `${message} No method question was available, so the paper has none.`.trim();
    }
    if (spec.title) setPanelField("#p-title", spec.title);
    refreshUnitBox();
    wizardApplied = "draft";
    try { localStorage.setItem("qbank.wizard.method", JSON.stringify(method)); } catch { /* ignore */ }
    wizardDraftSections = Object.fromEntries(aiParts().map((p) => [p.bank.key, p.ids.slice()]));
    // How many reserved (staff-only) questions are going to the AI (the method question is never sent), for the "Will students sit this test?" screen.
    const reserved = wizardPartsForAI(method).reduce((n, p) => n + p.ids.filter((id) => (bankQuestion(p.bank.key, id) || {}).reserved).length, 0);
    return { ok: true, message, method, marks: totalMarksOnScreen(), reserved };
  }
  // The message the builder left under its button, without the Undo / extra-action buttons.
  function autoMsgText() {
    const m = $("#auto-msg").cloneNode(true);
    m.querySelectorAll("button").forEach((x) => x.remove());
    return m.textContent.replace(/\s+/g, " ").trim();
  }
  const totalMarksOnScreen = () => aiParts().reduce((n, p) => n + PaperPDF.totalMarks(p.ids.map((id) => bankQuestion(p.bank.key, id)).filter(Boolean), bankKind(p.bank)), 0);
  // Put one method question last in the test: from the ticked topics if there is one, else from any topic.
  async function addMethodQuestion(hasPaper) {
    const b6 = bankForKind("p6");
    if (!b6) return "";
    const parts = hasPaper ? aiParts() : [];
    const chosen = new Set(parts.filter((p) => p.bank.key === b6.key).flatMap((p) => p.ids));
    let pool = unitPoolFor(b6).filter((q) => AltTests.isMethod(q) && !chosen.has(q.id)), elsewhere = false;
    if (!pool.length) {
      pool = unitBase(state.cache[b6.key].questions, true, false).filter((q) => AltTests.isMethod(q) && !chosen.has(q.id));
      elsewhere = true;
    }
    if (!pool.length) return "";
    const avoid = avoidFor(b6.key), fresh = pool.filter((q) => !avoid || !avoid.has(q.id));
    const q = pickOne(fresh.length ? fresh : pool);
    const sections = {};
    parts.forEach((p) => { sections[p.bank.key] = p.ids.slice(); });
    (sections[b6.key] = sections[b6.key] || []).push(q.id);
    if (!hasPaper) undoPaper = snapshot();
    await placeSections(sections, hasPaper ? $("#p-title").value || `Test: ${unitName()}` : `Method question: ${unitName() || "whole syllabus"}`);
    if (unitRun) unitRun.used.add(`${b6.key}|${q.id}`);
    return { ref: { bank: b6.key, id: q.id },
      text: `It ends with a ${q.tag.marks}-mark method question${elsewhere ? " from another topic (none on your topics was free)" : ""}.` };
  }
  // Show {bankKey: ids} as the paper: a mixed test if there is more than one paper, else the single paper.
  async function placeSections(sections, title) {
    const keys = Object.keys(sections);
    if (keys.length > 1) { openMixed(sections, title); return; }
    const bank = state.available.find((b) => b.key === keys[0]);
    if (inMixed()) showMixed(false);
    if (state.bank.key !== bank.key) await switchBank(bank.key);
    state.paper = sections[bank.key].slice();
    $("#p-title").value = title;
    paperChanged();
  }
  function setPanelField(sel, value) {
    const el = $(sel);
    if (el.type === "checkbox") el.checked = !!value; else el.value = value;
    el.dispatchEvent(new Event("input", { bubbles: true }));
  }

  // ---- Build a test wizard: the AI build as a background job, and putting the chosen paper in the panel
  const wizardPartsForAI = (ref) => aiParts()
    .map((p) => ({ bank: p.bank, ids: p.ids.filter((id) => !(ref && p.bank.key === ref.bank && id === ref.id)) }))   // the method question is never rewritten
    .filter((p) => p.ids.length);
  function wizardPlan(bank, ids) {
    const base = unitPoolFor(bank), have = new Set(base.map((q) => q.id));
    const qs = ids.map((id) => bankQuestion(bank.key, id)).filter(Boolean);
    const pool = base.concat(qs.filter((q) => !have.has(q.id)));
    const mcq = bank.kind === "mcq", marks = qs.reduce((a, q) => a + (q.tag?.marks || 0), 0);
    return AIBuild.plan({ pool, ids, mcq, requested: mcq ? ids.length : marks });
  }
  // Send the quick draft to the AI job (the same request the "Build with AI" button sends). Null: nothing for the AI to do.
  async function wizardAISend(spec, draft) {
    const parts = wizardPartsForAI(draft && draft.method);
    if (!parts.length || parts.every((p) => p.ids.length < 2)) return null;
    const mixedJob = parts.length > 1;
    const bank = mixedJob ? `mixed:${state.subject.key}` : parts[0].bank.key;
    const plans = parts.map((p) => ({ bank: p.bank.key, ...wizardPlan(p.bank, p.ids) }));
    const payload = mixedJob ? { parts: plans } : wizardPlan(parts[0].bank, parts[0].ids);
    const ticket = await Staff.sendJob("build-paper.yml", { kind: "aibuild", bank, mode: "build", note: String(spec.note || "").slice(0, 400), ...payload });
    // the quick draft's questions ("bank/id"), kept so the AI's paper can be compared with them when it arrives
    const drafted = parts.flatMap((p) => p.ids.map((id) => `${p.bank.key}/${id}`));
    const shortlist = plans.flatMap((p) => (p.shortlist || []).map((id) => `${p.bank}/${id}`));   // what the AI chose from, for the replacements
    wizardRank = { shortlist: new Set(shortlist), drafted: new Set(drafted) };
    return { ticket, bank, mixed: mixedJob, since: Date.now(), drafted, shortlist };
  }
  // Where a replacement question comes from, best first: the AI's shortlist, then the quick draft's own questions, then the bank.
  let wizardRank = { shortlist: new Set(), drafted: new Set() };
  async function wizardAIPoll(handle) {
    const res = await Vault.build(handle.ticket);
    if (!res) return null;
    if (Array.isArray(handle.shortlist)) wizardRank = { shortlist: new Set(handle.shortlist), drafted: new Set(handle.drafted || []) };
    const out = AIBuild.summarize(res);
    // The AI builds a fresh paper from a wider shortlist, so it can differ from the quick draft without listing any "swap".
    if (out.ok && Array.isArray(handle.drafted)) {
      const key = (id) => (String(id).includes("/") ? String(id) : `${handle.bank}/${id}`);
      const now = new Set(out.order.map(key)), was = new Set(handle.drafted);
      out.changes = { added: [...now].filter((k) => !was.has(k)), dropped: [...was].filter((k) => !now.has(k)) };
    }
    return out;
  }
  // The quick draft as it stands in the panel: a line for each paper, and the exam time.
  function wizardPreview() {
    const secs = aiParts().filter((p) => p.ids.length);
    const rows = secs.map((p) => {
      const qs = p.ids.map((id) => bankQuestion(p.bank.key, id)).filter(Boolean);
      return { label: p.bank.label, questions: qs.length, marks: p.bank.kind === "mcq" ? null : PaperPDF.totalMarks(qs, bankKind(p.bank)),
        topics: new Set(qs.map((q) => q.effSection.split(".")[0])).size };
    });
    const lines = rows.map((r) => `${r.label}: ${plural(r.questions, "question")}${r.marks == null ? "" : `, ${r.marks} marks`}, from ${plural(r.topics, "topic")}`);
    const minutes = Timing.minutesForSections(secs.map((p) => {
      const qs = p.ids.map((id) => bankQuestion(p.bank.key, id)).filter(Boolean);
      return { bank: p.bank, count: qs.length, marks: PaperPDF.totalMarks(qs, bankKind(p.bank)) };
    }));
    return { lines, rows, minutes };
  }
  // Leave the chosen paper in the panel: the AI's questions (with the method question put back on the end) or the quick
  // draft that is already there. Undo in the panel goes back to the quick draft.
  let wizardApplied = "draft", wizardDraftSections = null;     // which paper the wizard last left in the panel
  async function wizardFinish(spec) {
    const notes = [];
    let usedAI = false;
    const sig = spec.ai ? spec.ai.order.join(",") : "draft";
    if (sig === wizardApplied) usedAI = !!spec.ai;              // already in the panel (the wizard puts it there before the top-up)
    else if (!spec.ai && wizardDraftSections) {                 // back to the quick draft after the AI's paper was shown
      undoPaper = snapshot();
      await placeSections(Object.fromEntries(Object.entries(wizardDraftSections).map(([k, v]) => [k, v.slice()])), $("#p-title").value);
      wizardApplied = "draft";
    } else if (spec.ai) {
      const sections = {};
      const jobParts = spec.ai.mixed ? AIBuild.splitOrder(spec.ai.order).map((sp) => ({ bank: state.subject.banks.find((b) => b.key === sp.bank), ids: sp.ids }))
        : [{ bank: state.subject.banks.find((b) => b.key === spec.ai.bank), ids: spec.ai.order }];
      const good = jobParts.length && jobParts.every((p) => p.bank && p.ids.every((id) => bankQuestion(p.bank.key, id)));
      if (good) {
        jobParts.forEach((p) => { sections[p.bank.key] = p.ids.slice(); });
        let ref = spec.methodRef;
        if (!ref) { try { ref = JSON.parse(localStorage.getItem("qbank.wizard.method")); } catch { ref = null; } }     // kept in case of a reload
        if (ref) (sections[ref.bank] = sections[ref.bank] || []).push(ref.id);
        undoPaper = snapshot();
        await placeSections(sections, $("#p-title").value);
        usedAI = true;
        wizardApplied = sig;
      } else notes.push("The AI's paper includes questions this page can't show, so the quick draft is kept.");
    }
    if (spec.title) setPanelField("#p-title", spec.title);
    setPanelField("#p-cover", spec.cover);
    setPanelField("#p-key", spec.key);
    refreshUnitBox();
    wizardTime = spec.minutes > 0 ? { minutes: spec.minutes, sig: panelSig() } : null;
    const secs = aiParts().filter((p) => p.ids.length);
    const size = aiSize(secs);
    return { message: `${usedAI ? "The AI-improved paper" : "The quick draft"} is in the “Your paper” panel (${size}).${notes.length ? " " + notes.join(" ") : ""}` };
  }

  // Download the paper in the panel from the wizard's last screen. If the teacher already said when students sit the test, the
  // reserved questions are scheduled from those answers and the "is this for students?" pop-up is not shown again.
  // use: {sitting: "ask" | "no" | "yes", sitDate, release, releaseDate}. Returns "" when done, else a message.
  // what: "with" or "without" the mark scheme, or "marks" for the mark scheme alone (no cover or questions).
  async function wizardDownload(format, use, what = "with") {
    const btn = document.createElement("button");
    try {
      if (use && use.sitting === "yes") {
        const list = reservedInPaper();
        if (list.length && state.staff && window.Staff) await Staff.schedule(list, use.sitDate, use.release ? (use.releaseDate || use.sitDate) : null);
      }
      const skip = !!use && use.sitting !== "ask";
      const extra = what === "marks" ? { key: true, markOnly: true, fileTag: "mark-scheme" }
        : what === "without" ? { key: false, fileTag: "without-mark-scheme" } : { key: true, fileTag: "with-mark-scheme" };
      const r = await downloadPaper(btn, format, null, skip, extra);
      return r === false ? "The file was not made." : "";
    } catch (err) { return `Could not download: ${err.message}`; }
  }

  // ---- rewritten questions (variants) for the wizard: written in the background, read later by the Make alternatives view
  const wizardTexts = {};
  // The questions of the paper in the panel that the AI can rewrite: [{bank, id, base, structured}]. The method question
  // is left out (it is swapped for another one, never rewritten).
  async function wizardVariantRows(parts) {
    const rows = [];
    for (const p of parts) {
      if (!AltAI.BANKS.includes(p.bank.key)) continue;
      if (p.bank.kind === "mcq") {
        if (!wizardTexts[p.bank.key]) wizardTexts[p.bank.key] = await MCQText.load(p.bank);
        for (const id of p.ids) {
          const q = bankQuestion(p.bank.key, id), rec = q && MCQText.usable(q, wizardTexts[p.bank.key]) ? wizardTexts[p.bank.key][id] : null;
          if (rec) rows.push({ bank: p.bank.key, id, structured: false, base: await AltAI.fingerprint(rec.stem, rec.options, q.answer) });
        }
      } else {
        const idx = (await fetchJSON(`${p.bank.data}/alt_index.json`, null)) || {};
        for (const id of p.ids) {
          const q = bankQuestion(p.bank.key, id), base = (idx.questions || {})[id];
          if (base && !(q && AltTests.isMethod(q))) rows.push({ bank: p.bank.key, id, structured: true, base });
        }
      }
    }
    return rows;
  }
  // Ask the AI job (one job per paper, all at once) for the rewrites that are not in the variant bank yet. opts: {kind
  // (numbers, context or both), want (versions besides the first), exclude ("bank:id" already being written)}.
  async function wizardVariantsSend(spec, opts) {
    const rows = await wizardVariantRows(aiParts());
    const skip = new Set(opts.exclude || []);
    const jobs = [], sent = [];
    let have = 0, need = 0, usd = 0;
    for (const bank of [...new Set(rows.map((r) => r.bank))]) {
      const mine = rows.filter((r) => r.bank === bank);
      const book = (await AltAI.readBank(bank).catch(() => null)) || { questions: {} };
      const e = AltAI.estimate(book, mine.map((r) => ({ id: r.id, base: r.base })), [opts.kind], opts.want, mine[0].structured);
      have += e.have; need += e.need; usd += e.usd;
      const ids = e.questions.filter((id) => !skip.has(`${bank}:${id}`));
      if (!ids.length) continue;
      // Several jobs at once instead of one long one: a job writes up to 4 questions together and pays about 35 s to start, so a
      // request for many questions is quicker as a few jobs side by side (they save on top of each other safely).
      for (const chunk of AltAI.splitJobs(ids)) {
        const items = chunk.map((id) => ({ id, kinds: [opts.kind], want: opts.want }));
        const ticket = await Staff.sendJob("alternatives.yml", { kind: "alternatives", bank, items, cache_only: false, regenerate: [] });
        jobs.push({ bank, ticket, n: chunk.length });
      }
      ids.forEach((id) => sent.push(`${bank}:${id}`));
    }
    return { jobs, sent, have, need, usd: Math.round(usd * 100) / 100, since: Date.now() };
  }
  // null until every job's result is published, then what they cost and whether any reported a problem.
  async function wizardVariantsPoll(handle) {
    let usd = 0, calls = 0, done = 0, total = 0, waiting = false;
    const errors = [];
    // Every job's result at once. A result marked "partial" is the job's progress so far: it counts questions, not completion.
    const results = await Promise.all(handle.jobs.map((j) => Vault.altResult(j.ticket)));
    handle.jobs.forEach((j, i) => {
      const res = results[i];
      total += j.n || 0;
      if (!res || res.partial) { waiting = true; done += res ? res.done || 0 : 0; return; }
      done += j.n || 0;
      usd += Number((res.usage || {}).usd || 0); calls += (res.usage || {}).calls || 0;
      if (res.error) errors.push(res.error);
    });
    if (waiting) { handle.progress = total ? `${done} of ${total} questions written` : ""; return null; }
    return { ok: !errors.length, errors, usd: Math.round(usd * 1000) / 1000, calls };
  }
  // Questions that could take the place of one in the paper (the final check's "Change"): not already in the test, from the same
  // section with marks within one of it (a method question: another method question), the AI's shortlist first, then the quick
  // draft's questions the AI dropped, then the rest of the bank; nearest in marks first. Reserved questions follow the "unseen" tick.
  async function wizardReplacements(bankKey, id, limit = 40) {
    const bank = state.subject && state.subject.banks.find((b) => b.key === bankKey), q = bankQuestion(bankKey, id);
    if (!bank || !q || !state.cache[bankKey]) return [];
    const mcq = bank.kind === "mcq", marksOf = (x) => (mcq ? 1 : (x.tag && x.tag.marks) || 0), method = AltTests.isMethod(q);
    const inTest = new Set(aiParts().filter((p) => p.bank.key === bankKey).flatMap((p) => p.ids));
    const rank = (c) => (wizardRank.shortlist.has(`${bankKey}/${c.id}`) ? 0 : wizardRank.drafted.has(`${bankKey}/${c.id}`) ? 1 : 2);
    const names = ["Shortlisted by the AI", "From your quick draft", "More from the bank"];
    return unitBase(state.cache[bankKey].questions, true, true)
      .filter((c) => !inTest.has(c.id) && c.pages && c.pages.length
        && (method ? AltTests.isMethod(c) : c.effSection === q.effSection)
        && (mcq || (marksOf(c) > 0 && (!marksOf(q) || Math.abs(marksOf(c) - marksOf(q)) <= 1))))
      .sort((a, b) => (rank(a) - rank(b)) || (Math.abs(marksOf(a) - marksOf(q)) - Math.abs(marksOf(b) - marksOf(q))) || (a.id < b.id ? -1 : 1))
      .slice(0, limit)
      .map((c) => ({ bank: bankKey, id: c.id, marks: marksOf(c), ref: PaperPDF.refOf(c), section: c.effSection, answer: c.answer || "",
        pages: c.pages || [], ms: c.ms || [], group: names[rank(c)] }));
  }
  // Put another question in the paper in place of one (same bank, same position). If it is the method question, that is remembered too.
  let replaceQueue = Promise.resolve();
  function wizardReplaceQuestion(bankKey, from, to) {
    const run = replaceQueue.then(async () => {
      const sections = {};
      aiParts().forEach((p) => { sections[p.bank.key] = p.ids.slice(); });
      const at = (sections[bankKey] || []).indexOf(from);
      if (at < 0 || !bankQuestion(bankKey, to)) throw new Error("that question is not in the paper now");
      sections[bankKey][at] = to;
      undoPaper = snapshot();
      await placeSections(sections, $("#p-title").value);
      let method = null;
      try { method = JSON.parse(localStorage.getItem("qbank.wizard.method")); } catch { method = null; }
      if (method && method.bank === bankKey && method.id === from) {
        try { localStorage.setItem("qbank.wizard.method", JSON.stringify({ bank: bankKey, id: to })); } catch { /* ignore */ }
      }
      if (wizardApplied === "draft" && wizardDraftSections && wizardDraftSections[bankKey]) {       // the quick draft is what is showing
        const i = wizardDraftSections[bankKey].indexOf(from);
        if (i >= 0) wizardDraftSections[bankKey][i] = to;
      }
      return true;
    });
    replaceQueue = run.catch(() => false);
    return run;
  }
  // The method questions the teacher can choose from for the end of the test: the one the quick draft picked first, then others on the
  // ticked topics (or from any topic when there are none), nearest in marks first. [{bank, id, marks, ref, unit, pages, ms, current}]
  async function wizardMethodChoices(spec, limit = 15) {
    const b6 = bankForKind("p6");
    if (!b6 || !state.cache[b6.key]) return [];
    useFullTree();
    buildTick(spec.chapters);
    let cur = null;
    try { cur = JSON.parse(localStorage.getItem("qbank.wizard.method")); } catch { cur = null; }
    const now = new Set(aiParts().filter((p) => p.bank.key === b6.key).flatMap((p) => p.ids));
    let pool = unitPoolFor(b6).filter(AltTests.isMethod);
    if (!pool.length) pool = unitBase(state.cache[b6.key].questions, true, false).filter(AltTests.isMethod);
    const own = cur && cur.bank === b6.key ? bankQuestion(b6.key, cur.id) : null;
    const want = own && own.tag ? own.tag.marks : 7;
    const rest = pool.filter((q) => !(own && q.id === own.id) && !now.has(q.id))
      .sort((a, b) => (Math.abs(a.tag.marks - want) - Math.abs(b.tag.marks - want)) || (a.id < b.id ? -1 : 1));
    return [...(own && AltTests.isMethod(own) ? [own] : []), ...rest].slice(0, limit).map((q) => ({
      bank: b6.key, id: q.id, marks: q.tag.marks, ref: PaperPDF.refOf(q), unit: String(q.effSection || q.section || q.chapter || "").split(".")[0],
      pages: q.pages || [], ms: q.ms || [], current: !!(own && q.id === own.id),
    }));
  }
  // Swap the method question in the paper (the quick draft's, which the teacher has replaced by another) in place, and remember it as
  // the method question of this wizard run. One swap at a time.
  let methodQueue = Promise.resolve();
  function wizardSetMethod(ref) {
    methodQueue = methodQueue.then(async () => {
      let cur = null;
      try { cur = JSON.parse(localStorage.getItem("qbank.wizard.method")); } catch { cur = null; }
      if (!ref || !cur || (cur.bank === ref.bank && cur.id === ref.id)) return false;
      const sections = {};
      aiParts().forEach((p) => { sections[p.bank.key] = p.ids.slice(); });
      const at = (sections[cur.bank] || []).indexOf(cur.id);
      if (at < 0) return false;
      sections[cur.bank][at] = ref.id;
      undoPaper = snapshot();
      await placeSections(sections, $("#p-title").value);
      const kept = wizardDraftSections && wizardDraftSections[cur.bank];
      if (kept && kept.indexOf(cur.id) >= 0) kept[kept.indexOf(cur.id)] = ref.id;
      try { localStorage.setItem("qbank.wizard.method", JSON.stringify({ bank: ref.bank, id: ref.id })); } catch { /* ignore */ }
      return true;
    }).catch(() => false);
    return methodQueue;
  }
  // Set up the Make alternatives view the way the wizard asked (it reads its choices when it opens).
  function wizardVersions(v) {
    AltTests.forgetBooks();                                       // rewrites written while the wizard ran are read afresh
    AltTests.prefer(v.methodAlts || []);
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem("qbank.alt.v1")) || {}; } catch { saved = {}; }
    try {
      localStorage.setItem("qbank.alt.v1", JSON.stringify({ ...saved, shuffle: !!v.shuffle, alternatives: Math.max(1, Math.min(3, v.alts || 1)),
        numbers: !!v.numbers, context: !!v.context }));
    } catch { /* storage unavailable */ }
  }

  // The staff home screen (staff only). It is left out when they chose "straight to the Question Bank" last time.
  function showHub(show) {
    if (!window.Hub) return;
    if (show && !state.staff && !window.Vault?.unlocked) return;
    if (show) Hub.show(hubHost); else Hub.hide();
    updateWizardLink();
  }
  // The question bank's way back to the Build a test wizard: shown to staff while it has saved progress or a finished test to return to.
  function updateWizardLink() {
    const b = $("#back-to-wizard");
    if (!b) return;
    const st = state.staff && window.Hub && window.Wizard ? Hub.status("build-test") : "";
    b.hidden = !st;
    b.textContent = st === "progress" ? "Continue Build a test" : "Build a test";
  }

  function showSplash(show) {
    $("#splash").hidden = !show;
    document.body.classList.toggle("splash-open", show);
    if (show) renderSplash();
  }

  async function chooseSubject(key, bankKey) {
    const subject = state.subjects.find((s) => s.key === key && s.banks.some((b) => b.ready));
    if (!subject) { showSplash(true); return; }
    state.subject = subject;
    loadMixed();
    state.objectives = await loadSyllabus(subject);
    state.available = subject.banks.filter((b) => b.ready);
    $("#change-subject").textContent = subject.name;
    remember("qbank.subject", subject.key);
    showSplash(false);
    if (state.review) {
      await switchReviewBank(bankKey || reviewBanks()[0]?.key);
      return;
    }
    await switchBank(bankKey || recall(`qbank.bank.${subject.key}`) || state.available[0].key);
  }

  // ------------------------------------------------------------ bank switching
  function renderBankTabs() {
    const banks = state.review ? reviewBanks() : state.available;
    const n = (b) => (state.review ? ` (${Staff.drafts(b.key).length.toLocaleString()})` : "");
    $("#banks").innerHTML = banks.length < 2 && !state.review ? "" : banks.map((b) =>
      `<button data-bank="${b.key}" aria-pressed="${b.key === state.bank?.key}" title="${esc(b.long)}">${esc(b.label)}<span class="only-wide">: ${esc(b.long)}</span>${n(b)}</button>`).join("");
  }

  async function switchBank(key, keepFilters = null) {
    if (state.review) return switchReviewBank(key, keepFilters);
    const bank = state.available.find((b) => b.key === key) || state.available[0];
    $("#close-splash").hidden = false;
    const data = await loadBank(bank);
    state.bank = bank;
    state.questions = data.questions;
    state.byId = new Map(data.all.map((q) => [q.id, q]));
    state.sections = data.sections;
    state.chapters = data.chapters;
    state.sectionTitle = {};
    state.sections.forEach((s) => (state.sectionTitle[s.code] = s.title));
    state.expanded.clear();
    state.msOpen.clear();
    closePreview();
    state.f = emptyFilters();
    $("#f-text").value = "";
    $("#f-hide-paper").checked = false;

    if (inMixed()) {
      state.paper = (mixed.sections[bank.key] || []).filter((id) => state.byId.has(id));
      applyPanel(mixed, "Mixed test");
    } else {
      const saved = store.load();
      state.paper = (saved.ids || []).filter((id) => state.byId.has(id));
      applyPanel(saved, bankDefaultTitle());
    }

    $("#f-levels-wrap").hidden = !hasTiers();
    $("#f-types-legend").textContent = isMCQ() || isTheory() ? "Question type" : "Practical skills";
    $("#show-answers-label").textContent = isMCQ() ? "Show answers" : "Show mark schemes";
    showPaperMode();
    document.title = `${state.subject.name} ${bank.label} question bank`;

    const total = state.questions.length;
    const tagged = state.questions.filter((q) => q.tag).length;
    $("#progress").textContent = (state.available.length < 2 ? `${bank.label}: ${bank.long}. ` : "") + (tagged >= total
      ? `${total.toLocaleString()} question${total === 1 ? "" : "s"}, all tagged`
      : `${total.toLocaleString()} questions, ${tagged.toLocaleString()} tagged so far`);

    renderBankTabs();
    showAutoFormat();
    buildFilters();
    setupUnitBox();
    if (keepFilters) restoreFilters(keepFilters);
    showMode();
    renderPaper();
    update();
    remember(`qbank.bank.${state.subject.key}`, bank.key);
    if (location.hash !== `#${bank.key}`) history.replaceState(null, "", `#${bank.key}`);
  }

  // ------------------------------------------------------------ filters UI
  function chip(group, value, label) {
    return `<label class="chip"><input type="checkbox" data-group="${group}" value="${esc(value)}"><span>${esc(label)}</span></label>`;
  }

  function buildFilters() {
    const counts = {};
    state.questions.forEach((q) => (counts[q.effSection] = (counts[q.effSection] || 0) + 1));
    $("#f-sections").innerHTML = state.chapters.map((ch) => {
      const secs = state.sections.filter((s) => s.chapter === ch.num && counts[s.code]);
      if (!secs.length) return "";
      const n = secs.reduce((a, s) => a + (counts[s.code] || 0), 0);
      if (secs.length === 1 && secs[0].code === String(ch.num)) {
        // a topic with no subtopics: one checkbox, no fold-out
        return `<label class="sec topic"><input type="checkbox" data-section="${secs[0].code}">
          <span>${ch.num} ${esc(ch.title)}</span><span class="n">${n}</span></label>`;
      }
      return `<details>
        <summary><input type="checkbox" data-chapter="${ch.num}" aria-label="All of ${esc(ch.title)}">
          <span>${ch.num} ${esc(ch.title)}</span><span class="n">${n}</span></summary>
        ${secs.map((s) => `<label class="sec"><input type="checkbox" data-section="${s.code}">
          <span>${s.code} ${esc(s.title)}</span><span class="n">${counts[s.code] || 0}</span></label>`).join("")}
      </details>`;
    }).join("");

    $("#f-levels").innerHTML = chip("levels", "core", "Core") + chip("levels", "extended", "Extended");
    const sessions = [...new Set(state.questions.flatMap((q) => q.sessions))].sort();
    $("#f-sessions").innerHTML = sessions.map((k) => chip("sessions", k, SESSION_LABEL[k] || k.toUpperCase())).join("");
    $("#f-types").innerHTML = Object.entries(kindLabels()).map(([k, v]) => chip("types", k, v)).join("");
    $("#f-diffs").innerHTML = Object.entries(DIFF_LABEL).map(([k, v]) => chip("diffs", k, v)).join("");

    const years = [...new Set(state.questions.flatMap((q) => q.years))].sort();
    const opts = years.map((y) => `<option value="${y}">${state.review ? dayLabel(y) : y}</option>`).join("");
    $("#f-year-from").innerHTML = opts;
    $("#f-year-to").innerHTML = opts;
    state.yearMin = years[0];
    state.yearMax = years[years.length - 1];
    $("#f-year-from").value = state.yearMin;
    $("#f-year-to").value = state.yearMax;

    // learning objectives: only those actually used by this bank's tags
    const used = new Set(state.questions.flatMap((q) => q.tag?.subpoints || []));
    state.bankObjectives = [...state.objectives.values()].filter((o) => used.has(o.code));
    $("#f-subpoint-wrap").hidden = !state.bankObjectives.length;
    fillSubpoints();
  }

  function fillSubpoints() {
    const sel = $("#f-subpoint");
    const keep = sel.value;
    const chapters = new Set([...state.f.sections].map((s) => s.split(".")[0]));
    const objs = (state.bankObjectives || []).filter((o) =>
      !chapters.size || chapters.has(o.section.split(".")[0]));
    sel.innerHTML = `<option value="">Any</option>` + objs.map((o) =>
      `<option value="${esc(o.code)}">${esc(o.code)} ${esc(o.text.length > 70 ? o.text.slice(0, 68) + "…" : o.text)}</option>`).join("");
    sel.value = objs.some((o) => o.code === keep) ? keep : "";
    state.f.subpoint = sel.value;
  }

  function syncChapterBoxes() {
    document.querySelectorAll("[data-chapter]").forEach((box) => {
      const secs = [...document.querySelectorAll(`[data-section^="${box.dataset.chapter}."]`)];
      const on = secs.filter((s) => s.checked).length;
      box.checked = on === secs.length && on > 0;
      box.indeterminate = on > 0 && on < secs.length;
    });
  }

  function readFilters() {
    const f = state.f;
    f.text = $("#f-text").value.trim().toLowerCase();
    f.sections = new Set([...document.querySelectorAll("[data-section]:checked")].map((b) => b.dataset.section));
    for (const g of ["levels", "sessions", "types", "diffs"]) {
      f[g] = new Set([...document.querySelectorAll(`[data-group="${g}"]:checked`)].map((b) => b.value));
    }
    const yf = +$("#f-year-from").value, yt = +$("#f-year-to").value;
    f.yearFrom = Math.min(yf, yt);
    f.yearTo = Math.max(yf, yt);
    f.hidePaper = $("#f-hide-paper").checked;
    f.subpoint = $("#f-subpoint").value;
    f.pool = document.querySelector("[name=f-pool]:checked")?.value || "students";
    f.decision = document.querySelector("[name=f-decision]:checked")?.value || "undecided";
    f.shareN = Math.max(1, Math.min(99, +$("#f-share-n").value || 1));
    f.shareK = Math.max(1, Math.min(f.shareN, +$("#f-share-k").value || 1));
  }

  // Put saved filters back on the page (after Review mode, or after the drafts are reloaded).
  function restoreFilters(f) {
    document.querySelectorAll("[data-section]").forEach((b) => { b.checked = f.sections.has(b.dataset.section); });
    syncChapterBoxes();
    for (const g of ["levels", "sessions", "types", "diffs"]) {
      document.querySelectorAll(`[data-group="${g}"]`).forEach((b) => { b.checked = f[g].has(b.value); });
    }
    $("#f-text").value = f.text;
    const has = (sel, v) => [...$(sel).options].some((o) => +o.value === v);
    if (has("#f-year-from", f.yearFrom)) $("#f-year-from").value = f.yearFrom;
    if (has("#f-year-to", f.yearTo)) $("#f-year-to").value = f.yearTo;
    $("#f-hide-paper").checked = f.hidePaper;
    for (const [name, v] of [["f-pool", f.pool], ["f-decision", f.decision]]) {
      const box = document.querySelector(`[name=${name}][value=${v}]`);
      if (box) box.checked = true;
    }
    state.f.sections = f.sections;
    fillSubpoints();
    if ([...$("#f-subpoint").options].some((o) => o.value === f.subpoint)) $("#f-subpoint").value = f.subpoint;
  }

  function wireFilters() {
    $("#filters").addEventListener("change", (e) => {
      const t = e.target;
      if (t.dataset.chapter) {
        document.querySelectorAll(`[data-section^="${t.dataset.chapter}."]`).forEach((s) => (s.checked = t.checked));
      }
      if (t.dataset.chapter || t.dataset.section) {
        syncChapterBoxes();
        readFilters();
        fillSubpoints();
      }
      update();
    });
    $("#f-sections").addEventListener("click", (e) => {
      if (e.target.matches("summary input")) e.stopPropagation();
    }, true);
    let timer;
    $("#f-text").addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(update, 200); });
    const share = recall(SHARE_KEY);
    if (share) { const [k, n] = share.split("/"); $("#f-share-k").value = k; $("#f-share-n").value = n; }
    for (const id of ["#f-share-k", "#f-share-n"]) {
      $(id).addEventListener("input", () => {
        readFilters();
        if (+$("#f-share-k").value > state.f.shareN) $("#f-share-k").value = state.f.shareN;
        remember(SHARE_KEY, `${state.f.shareK}/${state.f.shareN}`);
        update();
      });
    }
    $("#reset-filters").addEventListener("click", () => {
      document.querySelectorAll("#filters input[type=checkbox]").forEach((b) => { b.checked = false; b.indeterminate = false; });
      document.querySelectorAll("[name=f-pool][value=students], [name=f-decision][value=undecided]").forEach((b) => { b.checked = true; });
      $("#f-text").value = "";
      $("#f-year-from").value = state.yearMin;
      $("#f-year-to").value = state.yearMax;
      readFilters();
      fillSubpoints();
      update();
    });
  }

  // ------------------------------------------------------------ matching
  // A fixed share of the drafts for each reviewer, worked out from the bank and id (FNV-1a hash).
  function shareOf(q, n) {
    let h = 2166136261;
    for (const c of `${state.bank.key}/${q.id}`) h = Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0;
    return (h % n) + 1;
  }

  function matches(q) {
    const f = state.f;
    if (state.review) {
      const p = Staff.pendingFor(state.bank.key, q.id);
      if (f.decision === "undecided" && p) return false;
      if (f.decision === "pending" && !p) return false;
      if (f.shareN > 1 && shareOf(q, f.shareN) !== f.shareK) return false;
    } else if (state.staff) {
      if (f.pool === "students" && q.reserved) return false;
      if (f.pool === "reserved" && !q.reserved) return false;
    } else if (q.reserved) return false;
    if (f.sections.size && !f.sections.has(q.effSection)) return false;
    if (f.levels.size && !tierOK(q, f.levels)) return false;
    if (f.sessions.size && !q.sessions.some((s) => f.sessions.has(s))) return false;
    if (!q.years.some((y) => y >= f.yearFrom && y <= f.yearTo)) return false;
    if (f.types.size && !q.kinds.some((k) => f.types.has(k))) return false;
    if (f.diffs.size && !(q.tag && f.diffs.has(String(q.tag.difficulty)))) return false;
    if (f.subpoint && !(q.tag && q.tag.subpoints.includes(f.subpoint))) return false;
    if (!state.review && f.hidePaper && state.paper.includes(q.id)) return false;
    if (f.text) {
      for (const word of f.text.split(/\s+/)) if (!q.search.includes(word)) return false;
    }
    return true;
  }

  function sortList(list) {
    const sn = (q) => q.refs[0].sn;
    if (state.sort === "new") return list.sort((a, b) => Math.max(...b.years) - Math.max(...a.years) || sn(a) - sn(b));
    if (state.sort === "old") return list.sort((a, b) => Math.min(...a.years) - Math.min(...b.years) || sn(a) - sn(b));
    return list.sort((a, b) => sn(a) - sn(b));
  }

  // ------------------------------------------------------------ results
  function refText(r) { return r.session === "ai" ? "AI-written question" : r.session === "draft" ? r.paper : `${r.paper} Q${r.q}`; }

  function imgTag(p, alt) {
    // Reserved questions' images are encrypted: hydrate() decrypts them once the tag is on the page.
    const src = p.image.endsWith(".enc") ? `data-enc="${esc(p.image)}"` : `src="${esc(p.image)}" loading="lazy"`;
    return `<img ${src} alt="${esc(alt)}"
      width="${Math.round(p.w_mm * 10)}" height="${Math.round(p.h_mm * 10)}" style="--w:${p.w_mm}">`;
  }

  function hydrate(root = document) {
    if (window.Staff && state.staff) Staff.hydrate(root);
  }

  function tagChips(q) {
    if (!q.tag) return "";
    const labels = kindLabels();
    return q.tag.subpoints.map((c) => {
      const o = state.objectives.get(c);
      return `<span class="tag" title="${esc(o ? o.text : "")}">${esc(c)}</span>`;
    }).join("") +
      q.kinds.map((k) => `<span class="tag">${esc(labels[k] || k)}</span>`).join("") +
      `<span class="tag">${esc(DIFF_LABEL[q.tag.difficulty] || "")}</span>`;
  }

  function msHTML(q) {
    if (q.ms_status === "not_applicable") return `<div class="ms"><p class="muted">No mark scheme is published for this question.</p></div>`;
    if (!q.ms.length) return `<div class="ms"><p class="muted">No mark scheme was found for this question.</p></div>`;
    return `<div class="ms"><h3>Mark scheme</h3>${q.ms.map((p) => imgTag(p, "Mark scheme")).join("")}</div>`;
  }

  function slipHTML(q) {
    const pos = state.paper.indexOf(q.id);
    const inPaper = pos >= 0;
    const number = inMixed() ? mixedOffset() + pos + 1 : pos + 1;
    const refs = q.allRefs;
    const moved = q.effSection !== q.section
      ? `<span class="moved" title="Filed under ${esc(q.section)} in the book">moved from ${esc(q.section)}</span>` : "";
    const head = [
      `<span class="slip-sec">${esc(q.effSection)} ${esc(state.sectionTitle[q.effSection] || "")}</span>`,
      moved,
      `<span class="slip-refs" title="${esc(refs.map(refText).join("\n"))}">${esc(refText(refs[0]))}${refs.length > 1 ? ` and ${refs.length - 1} more` : ""}</span>`,
    ];
    if (isMCQ()) {
      head.push(`<span class="slip-refs">${tierLabel(q.allLevels)}</span>`);
    } else {
      if (q.allLevels.length) head.push(`<span class="slip-refs">${tierLabel(q.allLevels)}</span>`);
      if (q.tag?.marks) head.push(`<span class="slip-refs">${q.tag.marks} marks</span>`);
      head.push(`<span class="slip-refs">${q.pages.length} page${q.pages.length === 1 ? "" : "s"}</span>`);
    }

    const expanded = isMCQ() || state.expanded.has(q.id);
    const pages = expanded ? q.pages : q.pages.slice(0, 1);
    const showMS = !isMCQ() && (state.showAnswers || state.msOpen.has(q.id));
    const answer = isMCQ() && state.showAnswers
      ? `<span class="answer">Answer <b>${esc(q.answer || "?")}</b></span>` : "";
    const explain = q.generated && state.showAnswers && q.explanation
      ? `<p class="explain"><b>Why:</b> ${esc(q.explanation)}</p>` : "";
    if (q.generated) head.splice(1, 0, `<span class="ai-badge" title="Written by AI and checked by a teacher">AI-written</span>`);
    if (q.reserved) head.splice(1, 0, `<span class="reserved-badge" title="${esc("Reserved for staff: students can't see this question" + (q.releaseOn ? `. Planned for use on ${q.useDate}; it will be released to students on ${q.releaseOn}.` : q.useDate ? `. Planned for use on ${q.useDate}; it stays reserved until you release it.` : ""))}">Staff only</span>`);

    const actions = [];
    if (!isMCQ() && q.pages.length > 1) {
      actions.push(`<button data-expand="${q.id}">${expanded ? "Show first page only" : `Show all ${q.pages.length} pages`}</button>`);
    }
    if (!isMCQ()) {
      actions.push(`<button data-ms="${q.id}">${showMS ? "Hide mark scheme" : "Mark scheme"}</button>`);
    }
    actions.push(`<button class="add-btn" data-toggle="${q.id}">${inPaper ? `Remove (question ${number})` : inMixed() ? "Add to test" : "Add to paper"}</button>`);

    return `<article class="slip${inPaper ? " in-paper" : ""}" data-id="${q.id}">
      <div class="slip-head">${head.join("")}</div>
      <div class="slip-body">${pages.map((p, i) => imgTag(p, `Question ${refText(refs[0])}, page ${i + 1}`)).join("")}</div>
      ${showMS ? msHTML(q) : ""}
      ${explain}
      <div class="slip-foot">
        <div class="tags">${answer}${tagChips(q)}</div>
        <div class="slip-actions">${actions.join("")}</div>
      </div>
    </article>`;
  }

  function update(keepLimit = false) {
    readFilters();
    state.filtered = sortList(state.questions.filter(matches));
    if (!keepLimit) state.limit = PAGE_SIZE;
    render();
    refreshUnitBox();
  }

  function render() {
    const list = state.filtered;
    const n = list.length;
    if (state.review) {
      const total = state.questions.length;
      $("#result-count").textContent = `${n.toLocaleString()} draft${n === 1 ? "" : "s"}` +
        (n !== total ? ` of ${total.toLocaleString()} waiting` : " waiting");
    } else $("#result-count").textContent = `${n.toLocaleString()} question${n === 1 ? "" : "s"}`;
    $("#list").innerHTML = n
      ? list.slice(0, state.limit).map(state.review ? reviewSlipHTML : slipHTML).join("")
      : state.review
        ? `<div class="empty"><p>No drafts match these filters.</p><p>${state.questions.length ? "Try clearing a filter on the left, or choose <b>All</b> under Decision." : "No drafts are waiting in this bank."}</p></div>`
        : `<div class="empty"><p>No questions match these filters.</p><p>Try clearing a filter on the left.</p></div>`;
    $("#more").hidden = n <= state.limit;
    $("#more").textContent = `Show more (${(n - state.limit).toLocaleString()} left)`;
    hydrate($("#list"));
    if (state.review) { renderDecisions(); return; }

    const f = state.f;
    const usesTags = f.types.size || f.diffs.size || f.subpoint;
    const untagged = state.questions.length - state.questions.filter((q) => q.tag).length;
    const note = $("#tag-note");
    note.hidden = !(usesTags && untagged > 0);
    note.textContent = `${isMCQ() || isTheory() ? "Type" : "Skill"}, difficulty and learning-objective filters only include tagged questions. ${untagged.toLocaleString()} are still waiting to be tagged.`;
  }

  function rerenderSlip(id) {
    const el = document.querySelector(`.slip[data-id="${CSS.escape(id)}"]`);
    if (el) el.outerHTML = (state.review ? reviewSlipHTML : slipHTML)(state.byId.get(id));
    hydrate($("#list"));
  }

  function wireResults() {
    $("#list").addEventListener("click", (e) => {
      if (state.review) return onReviewClick(e);
      const b = e.target.closest("button");
      if (!b) return;
      if (b.dataset.toggle) togglePaper(b.dataset.toggle);
      if (b.dataset.expand) {
        const id = b.dataset.expand;
        state.expanded.has(id) ? state.expanded.delete(id) : state.expanded.add(id);
        rerenderSlip(id);
      }
      if (b.dataset.ms) {
        const id = b.dataset.ms;
        if (state.showAnswers) { state.showAnswers = false; $("#show-answers").checked = false; render(); return; }
        state.msOpen.has(id) ? state.msOpen.delete(id) : state.msOpen.add(id);
        rerenderSlip(id);
      }
    });
    $("#more").addEventListener("click", () => { state.limit += PAGE_SIZE; render(); });
    $("#show-answers").addEventListener("change", (e) => { state.showAnswers = e.target.checked; render(); });
    $("#sort").addEventListener("change", (e) => { state.sort = e.target.value; update(); });
    $("#add-random").addEventListener("click", () => {
      const n = Math.max(1, Math.min(100, +$("#random-n").value || 10));
      const pool = state.filtered.filter((q) => !state.paper.includes(q.id));
      for (let i = pool.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [pool[i], pool[j]] = [pool[j], pool[i]];
      }
      pool.slice(0, n).forEach((q) => state.paper.push(q.id));
      paperChanged();
    });
    $("#banks").addEventListener("click", (e) => {
      const b = e.target.closest("[data-bank]");
      if (b && b.dataset.bank !== state.bank.key) switchBank(b.dataset.bank);
    });
    $("#list").addEventListener("submit", onReviewSubmit);
  }

  // ------------------------------------------------------------ paper
  function togglePaper(id) {
    const i = state.paper.indexOf(id);
    if (i >= 0) state.paper.splice(i, 1); else state.paper.push(id);
    paperChanged();
  }

  function paperChanged() {
    store.save();
    renderPaper();
    update(true);
    refreshAI();
  }

  function paperQuestions() { return state.paper.map((id) => state.byId.get(id)); }

  // Number of questions in the mixed test's sections before the current paper's section.
  function mixedOffset() {
    let n = 0;
    for (const sec of mixedSections()) { if (sec.bank.key === state.bank.key) break; n += sec.ids.length; }
    return n;
  }

  function paperItemHTML(q, i, n, len, bankKey) {
    const sec = `${q.effSection} ${titleOfSection(bankKey, q.effSection)}`;
    const b = bankKey ? ` data-bank="${bankKey}"` : "";
    return `<li>
        <span class="ref" title="${esc(sec)}">${esc(refText(q.refs[0]))}<small>${esc(sec)}</small></span>
        <button data-move="-1" data-i="${i}"${b} aria-label="Move up" ${i === 0 ? "disabled" : ""}>↑</button>
        <button data-move="1" data-i="${i}"${b} aria-label="Move down" ${i === len - 1 ? "disabled" : ""}>↓</button>
        <button data-remove="${i}"${b} aria-label="Remove">✕</button>
      </li>`;
  }
  function titleOfSection(bankKey, code) {
    if (!bankKey || bankKey === state.bank.key) return state.sectionTitle[code] || "";
    return (state.cache[bankKey]?.sections || []).find((s) => s.code === code)?.title || "";
  }

  function renderMixedPaper() {
    const secs = mixedSections();
    const n = secs.reduce((a, sec) => a + sec.ids.length, 0);
    $("#paper-count").textContent = n;
    $("#paper-count-top").textContent = n;
    $("#paper-empty").hidden = n > 0;
    $("#download").disabled = $("#download-word").disabled = n === 0;
    $("#preview-paper").disabled = $("#make-alternatives").disabled = n === 0;
    $("#clear-paper").disabled = n === 0;
    updateKahoot();
    let k = 0;
    $("#paper-list").innerHTML = secs.map((sec) => {
      const marks = PaperPDF.totalMarks(sec.questions, bankKind(sec.bank));
      const head = `<li class="sec-head">Section ${sec.letter}: ${esc(sec.bank.label)} ${esc(sec.bank.long)}` +
        `<small>${sec.ids.length} question${sec.ids.length === 1 ? "" : "s"}${marks ? `, ${marks} marks` : ""}</small></li>`;
      return head + sec.questions.map((q, i) => paperItemHTML(q, i, ++k, sec.ids.length, sec.bank.key)).join("");
    }).join("");
    const mins = mixedMinutes(secs);
    const parts = [];
    if (n) {
      const plural = (x, w) => `${x} ${w}${x === 1 ? "" : "s"}`;
      const marks = secs.map((sec) => PaperPDF.totalMarks(sec.questions, bankKind(sec.bank)));
      parts.push(plural(n, "question"));
      if (marks.every((m) => m)) parts.push(plural(marks.reduce((a, m) => a + m, 0), "mark"));
      parts.push(`about ${plural(PaperPDF.estimateMixedPages(pdfSections(secs)), "page")} of questions`);
      parts.push(Timing.words(mins));
    }
    $("#p-summary").textContent = parts.length ? parts.join(", ") + "." : "";
    if (!$("#preview").hidden) renderPreview();
  }
  const pdfSections = (secs) => secs.map((sec) => ({ kind: bankKind(sec.bank), name: sec.bank.long.replace(/ \(Extended\)$/, ""),
                                                     questions: sec.questions }));

  // Which of the paper's multiple-choice questions can have their A-D options shuffled (a checked text version exists).
  const mcqBank = () => state.subject.banks.find((b) => b.kind === "mcq");
  // The hook that makes Version B shuffle options too (site/mcqtext.js); its pictures are drawn in the browser.
  async function optionShuffler(rng, draw, keepOptions) {
    const bank = mcqBank();
    return MCQText.hook({ [bank.key]: await MCQText.load(bank) }, () => bank.key, rng ? { rng, draw, keepOptions: !!keepOptions } : {});
  }

  // ------------------------------------------------------------ Make alternatives (site/alternatives.js)
  // The test as sections for the version builder; bank lets a question be told apart from another bank's question
  // with the same id.
  function altSections() {
    if (inMixed()) {
      return mixedSections().map((sec) => ({ kind: bankKind(sec.bank), bank: sec.bank.key,
        name: sec.bank.long.replace(/ \(Extended\)$/, ""), questions: sec.questions }));
    }
    return [{ kind: bankKind(state.bank), bank: state.bank.key, name: state.bank.long, questions: paperQuestions() }];
  }
  // Set what the PDF/Word builders need to make the versions: how many, a seeded shuffle, fixed questions and the
  // A-D option shuffler (which draws with the same random stream, so the screen plan matches the file).
  async function applyAlt(o, alt, hasMCQ) {
    const rng = PaperPDF.seededRng(alt.seed);
    // o.bank: lets a single paper's fixed questions be recognised (a mixed test's sections carry their own bank)
    Object.assign(o, { versions: alt.versions, shuffle: false, shuffleStructured: true, pinned: alt.pinned, random: rng, bank: state.bank.key,
      keepOrder: !!alt.keepOrder, variantFor: alt.variantFor || undefined, swapFor: alt.swapFor || undefined });
    if (hasMCQ) o.retypeset = await optionShuffler(rng, undefined, alt.keepOrder);
  }
  function wireAlternatives() {
    AltTests.init({
      sections: altSections,
      hasStructured: () => altSections().some((s) => s.kind !== "mcq"),
      usable: (q) => MCQText.usable(q, altTexts),
      // Load the checked texts (which questions can have their A-D options shuffled) before the screen is drawn.
      prepare: async () => { const bank = mcqBank(); altTexts = bank ? await MCQText.load(bank) : {}; },
      // A no-drawing version of the option shuffler: same random choices, no pictures made.
      hookFor: (rng, keepOptions) => optionShuffler(rng, async () => ({ url: "", w_mm: 0, h_mm: 0 }), keepOptions),
      // The questions of a paper type (to find other "write a method" questions to swap in).
      bankQuestions: async (key) => { const b = state.subject.banks.find((x) => x.key === key); const d = b ? await loadBank(b) : null; return d ? d.questions : []; },
      staff: () => !!(state.staff && window.Vault && Vault.unlocked && window.Staff),
      // The paper type the AI can rewrite (a bank key the job accepts), or "" when this subject has none.
      aiBanks: () => (state.subject ? state.subject.banks.filter((b) => AltAI.BANKS.includes(b.key)).map((b) => b.key) : []),
      isStructured: (key) => { const b = state.subject.banks.find((x) => x.key === key); return !!b && b.kind !== "mcq"; },
      // Public list of the structured questions the AI can rewrite, with the fingerprint of each as it is now (no question text).
      altIndex: (key) => fetchJSON(`${state.subject.banks.find((x) => x.key === key).data}/alt_index.json`, null),
      textRec: (q, s) => (s.bank === (mcqBank() || {}).key ? altTexts[q.id] : null),
      title: () => $("#p-title").value.trim() || "Alternative test",
      download: (btn, format, alt) => downloadPaper(btn, format, alt),
      beforeOpen: () => {
        document.querySelectorAll(".panel.open").forEach((p) => p.classList.remove("open"));
        $("#scrim").hidden = true;
      },
    });
  }
  let altTexts = {};

  function renderPaper() {
    if (state.review) return;
    if (inMixed()) { renderMixedPaper(); return; }
    const ids = state.paper;
    const qs = paperQuestions();
    $("#paper-count").textContent = ids.length;
    $("#paper-count-top").textContent = ids.length;
    $("#paper-empty").hidden = ids.length > 0;
    $("#download").disabled = $("#download-word").disabled = ids.length === 0;
    $("#preview-paper").disabled = $("#make-alternatives").disabled = ids.length === 0;
    $("#clear-paper").disabled = ids.length === 0;
    updateKahoot();
    $("#paper-list").innerHTML = ids.map((id, i) => paperItemHTML(state.byId.get(id), i, i + 1, ids.length)).join("");
    const mins = paperMinutes(qs);
    const marks = PaperPDF.totalMarks(qs, state.bank.kind);
    const parts = [];
    if (ids.length) {
      parts.push(`${ids.length} question${ids.length === 1 ? "" : "s"}`);
      const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
      if (marks) parts.push(plural(marks, "mark"));
      parts.push(`about ${plural(PaperPDF.estimatePages(qs, state.bank.kind), "page")} of questions`);
      parts.push(Timing.words(mins));
    }
    $("#p-summary").textContent = parts.length ? parts.join(", ") + "." : "";
    if (!$("#preview").hidden) renderPreview();
  }

  // ------------------------------------------------------------ preview
  function renderPreview() {
    // One group per section in a mixed test; otherwise a single group with no heading.
    const groups = inMixed()
      ? mixedSections().map((sec) => ({ bank: sec.bank, questions: sec.questions,
          head: `Section ${sec.letter}: ${sec.bank.label} ${sec.bank.long}` }))
      : [{ bank: state.bank, questions: paperQuestions(), head: "" }];
    const total = groups.reduce((a, g) => a + g.questions.length, 0);
    $("#preview-title").textContent = $("#p-title").value.trim() || "Your paper";
    $("#preview-summary").textContent = $("#p-summary").textContent;
    $("#preview-download").disabled = $("#preview-download-word").disabled = total === 0;
    if (!total) {
      $("#preview-list").innerHTML = `<div class="empty"><p>Your paper is empty.</p><p>Close this preview and add some questions.</p></div>`;
      return;
    }
    let n = 0;
    $("#preview-list").innerHTML = groups.map((g) => (g.head ? `<h3 class="preview-sec">${esc(g.head)}</h3>` : "") +
      g.questions.map((q, i) => {
        const num = ++n;
        const b = inMixed() ? ` data-bank="${g.bank.key}"` : "";
        const meta = [
          `${q.effSection} ${titleOfSection(g.bank.key, q.effSection)}`,
          refText(q.refs[0]),
          ...(q.tag?.marks ? [`${q.tag.marks} marks`] : []),
          ...(g.bank.kind === "mcq" ? [`Answer ${q.answer || "?"}`] : []),
        ];
        return `<section class="preview-q" data-id="${q.id}">
        <div class="preview-q-head">
          <span class="preview-num">${num}</span>
          <span class="preview-meta">${meta.map((m) => `<span>${esc(m)}</span>`).join("")}</span>
          <span class="preview-q-actions">
            <button data-pmove="-1" data-i="${i}"${b} aria-label="Move question ${num} up" ${i === 0 ? "disabled" : ""}>↑</button>
            <button data-pmove="1" data-i="${i}"${b} aria-label="Move question ${num} down" ${i === g.questions.length - 1 ? "disabled" : ""}>↓</button>
            <button data-premove="${i}"${b}>Remove</button>
          </span>
        </div>
        <div class="preview-pages">${q.pages.map((p, k) => imgTag(p, `Question ${num}, page ${k + 1}`)).join("")}</div>
      </section>`;
      }).join("")).join("");
    hydrate($("#preview-list"));
  }

  function openPreview() {
    document.querySelectorAll(".panel.open").forEach((p) => p.classList.remove("open"));
    $("#scrim").hidden = true;
    $("#preview").hidden = false;
    document.body.classList.add("preview-open");
    renderPreview();
    $("#preview-close").focus();
  }

  function closePreview() {
    $("#preview").hidden = true;
    document.body.classList.remove("preview-open");
  }

  function wirePreview() {
    $("#preview-paper").addEventListener("click", openPreview);
    $("#preview-close").addEventListener("click", closePreview);
    $("#preview-download").addEventListener("click", (e) => downloadPaper(e.currentTarget));
    $("#preview-download-word").addEventListener("click", (e) => downloadPaper(e.currentTarget, "word"));
    $("#preview-list").addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      const list = listFor(b.dataset.bank);
      if (b.dataset.premove !== undefined) list.splice(+b.dataset.premove, 1);
      if (b.dataset.pmove) {
        const i = +b.dataset.i, j = i + +b.dataset.pmove;
        [list[i], list[j]] = [list[j], list[i]];
      }
      paperChanged();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !$("#preview").hidden) closePreview();
    });
  }

  // The list a panel or preview button acts on: another paper's section of the mixed test, or state.paper.
  function listFor(bankKey) {
    if (!inMixed() || !bankKey || bankKey === state.bank.key) return state.paper;
    // Keep only questions that still exist, so positions match what is shown.
    mixed.sections[bankKey] = (mixed.sections[bankKey] || []).filter((id) => bankQuestion(bankKey, id));
    return mixed.sections[bankKey];
  }

  function wirePaper() {
    $("#paper-list").addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      const list = listFor(b.dataset.bank);
      if (b.dataset.remove !== undefined) list.splice(+b.dataset.remove, 1);
      if (b.dataset.move) {
        const i = +b.dataset.i, j = i + +b.dataset.move;
        [list[i], list[j]] = [list[j], list[i]];
      }
      paperChanged();
    });
    ["#p-title", "#p-cover", "#p-key", "#p-refs"].forEach((s) =>
      $(s).addEventListener("input", () => { store.save(); renderPaper(); }));
    wireBuilder();
    $("#clear-paper").addEventListener("click", () => {
      if (inMixed()) {
        if (!confirm("Remove all questions from your mixed test, in every section?")) return;
        Object.keys(mixed.sections).forEach((k) => { mixed.sections[k] = []; });
        state.paper = []; paperChanged();
        return;
      }
      if (confirm("Remove all questions from your paper?")) { state.paper = []; paperChanged(); }
    });
    $("#download").addEventListener("click", (e) => downloadPaper(e.currentTarget));
    $("#download-word").addEventListener("click", (e) => downloadPaper(e.currentTarget, "word"));
    wireKahoot();
    wireUse();
    $("#leave-mixed").addEventListener("click", () => showMixed(false));
    $("#u-open-mixed").addEventListener("click", () => showMixed(true));
  }

  // ------------------------------------------------------------ reserved questions in an export
  // A reserved question stays staff-only until a test using it is set. So exporting a test that contains any asks
  // whether it's for students and when, and can release those questions on that date: the dates go to workflow 5
  // (Staff.schedule) and workflow 7 releases them each morning. Answering "no" records nothing.
  const reservedOf = (bank, qs) => qs.filter((q) => q.reserved).map((q) => ({ bank, id: q.id }));
  const reservedInPaper = () => inMixed()
    ? mixedSections().flatMap((s) => reservedOf(s.bank.key, s.questions))
    : reservedOf(state.bank.key, paperQuestions());
  // Only the questions that fit into the Kahoot file are exported.
  function reservedInKahoot() {
    const items = kahootItems(), fit = new Set(PaperKahoot.plan(items).rows.map((r) => r.id));
    const bank = inMixed() ? mixedSections()[0].bank.key : state.bank.key;
    return reservedOf(bank, items.map((i) => i.q).filter((q) => fit.has(q.id)));
  }

  const localDate = (d = new Date()) => d.toLocaleDateString("en-CA");     // YYYY-MM-DD in the teacher's time zone
  let useAsk = null;                                                         // {list, resolve, failed}

  // Resolves true when the export should go ahead (after saving the dates, if the teacher gave any), false if
  // they cancelled. Resolves true at once when the test has no reserved questions.
  function confirmReservedUse(list) {
    if (!list.length || !state.staff || !window.Staff) return Promise.resolve(true);
    const n = list.length, dlg = $("#use-dialog");
    $("#use-summary").textContent = `${n === 1 ? "1 question" : n + " questions"} in this test ${n === 1 ? "is" : "are"} reserved for staff, so students haven't seen ${n === 1 ? "it" : "them"}. Once students sit the test they will have.`;
    document.querySelectorAll('input[name="use-students"]').forEach((r) => { r.checked = false; });
    $("#use-date").value = "";
    $("#use-date").min = "";
    $("#use-release").checked = true;
    $("#use-release-date").value = "";
    delete $("#use-release-date").dataset.byHand;
    $("#use-error").hidden = $("#use-skip").hidden = true;
    $("#use-go").textContent = "Download";
    return new Promise((resolve) => {
      useAsk = { list, resolve, failed: false };
      updateUse();
      dlg.showModal();
    });
  }

  function useAnswer() { return document.querySelector('input[name="use-students"]:checked')?.value || ""; }

  // Show or hide the date fields, keep the release date following the test date until it is chosen by hand, and
  // enable Download only when the answer is complete.
  function updateUse(e) {
    if (!useAsk) return;
    const yes = useAnswer() === "yes", rel = $("#use-release").checked;
    const use = $("#use-date").value, relDate = $("#use-release-date");
    $("#use-details").hidden = !yes;
    $("#use-release-wrap").hidden = !rel;
    if (e?.target.id === "use-release-date") relDate.dataset.byHand = "1";
    else if (!relDate.dataset.byHand) relDate.value = use;          // follows the test date until chosen by hand
    relDate.min = use;
    let ok = !!useAnswer(), note = "";
    if (yes) {
      ok = !!use && (!rel || (!!relDate.value && relDate.value >= use));
      if (rel && relDate.value && use && relDate.value < use) note = "Questions can't be released before the test is set.";
      else if (rel && relDate.value) {
        const n = useAsk.list.length, them = n === 1 ? "this question" : `these ${n} questions`;
        note = (relDate.value <= localDate() ? `${them[0].toUpperCase()}${them.slice(1)} will be released within a few minutes of pressing Download.`
          : `${them[0].toUpperCase()}${them.slice(1)} will be released at 6 am (Bangkok time) on ${new Date(relDate.value + "T12:00").toLocaleDateString([], { day: "numeric", month: "long", year: "numeric" })}.`)
          + " Released questions can't be made reserved again.";
      } else if (!rel) note = "The questions stay reserved. You can release them later in Staff tools → Approved questions.";
    }
    $("#use-note").textContent = note;
    $("#use-note").classList.toggle("bad", yes && rel && !!use && !!relDate.value && relDate.value < use);
    if (e) { $("#use-error").hidden = true; }
    $("#use-go").disabled = !ok;
  }

  function finishUse(ok) {
    const a = useAsk;
    if (!a) return;
    useAsk = null;
    const dlg = $("#use-dialog");
    if (dlg.open) dlg.close();
    a.resolve(ok);
  }

  async function useGo() {
    const a = useAsk, btn = $("#use-go");
    if (!a) return;
    if (useAnswer() !== "yes") return finishUse(true);
    const label = btn.textContent;
    btn.disabled = true;
    btn.textContent = "Saving…";
    try {
      await Staff.schedule(a.list, $("#use-date").value, $("#use-release").checked ? $("#use-release-date").value : null);
      finishUse(true);
    } catch (err) {
      console.error(err);
      $("#use-error").textContent = `The dates couldn't be saved: ${err.message}`;
      $("#use-error").hidden = $("#use-skip").hidden = false;
      btn.textContent = "Try again";
      btn.disabled = false;
    }
  }

  function wireUse() {
    const dlg = $("#use-dialog");
    dlg.addEventListener("input", updateUse);
    dlg.addEventListener("change", updateUse);
    dlg.addEventListener("close", () => finishUse(false));          // Esc
    $("#use-go").addEventListener("click", useGo);
    $("#use-skip").addEventListener("click", () => finishUse(true));
    $("#use-cancel").addEventListener("click", () => finishUse(false));
  }

  // ------------------------------------------------------------ Kahoot
  // The multiple-choice questions a Kahoot quiz can be made from: Paper 2, or Section A of a mixed test.
  function kahootItems() {
    if (inMixed()) {
      const first = mixedSections()[0];
      return first && first.bank.kind === "mcq" ? first.questions.map((q, i) => ({ q, n: i + 1 })) : [];
    }
    return state.bank.kind === "mcq" ? paperQuestions().map((q, i) => ({ q, n: i + 1 })) : [];
  }

  function updateKahoot() {
    const items = kahootItems(), btn = $("#download-kahoot");
    btn.hidden = !items.length;
    if (!items.length) return;
    const fit = PaperKahoot.plan(items).rows.length;
    btn.textContent = `Kahoot quiz (.xlsx): ${fit} of ${items.length} question${items.length === 1 ? "" : "s"} fit`;
    btn.disabled = fit === 0;
  }

  function openKahoot() {
    const items = kahootItems(), dlg = $("#kahoot-dialog");
    const p = PaperKahoot.plan(items), out = PaperKahoot.summarise(p.skipped);
    const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
    $("#kahoot-summary").textContent = `${p.rows.length} of ${plural(items.length, "question")} can go into the quiz` +
      (inMixed() ? " (Section A only)." : ".");
    $("#kahoot-left-out").innerHTML = out.length
      ? `<p>Left out:</p><ul>${out.map((o) => `<li>${plural(o.count, "question")}: ${esc(o.reason)} (${o.numbers.map((n) => `Q${n}`).join(", ")})</li>`).join("")}</ul>`
      : "";
    $("#kahoot-time").innerHTML = PaperKahoot.TIME_LIMITS.map((t) =>
      `<option value="${t}"${t === PaperKahoot.DEFAULT_TIME ? " selected" : ""}>${t}</option>`).join("");
    $("#kahoot-go").disabled = !p.rows.length;
    dlg.showModal();
  }

  async function downloadKahoot() {
    const btn = $("#kahoot-go"), label = btn.textContent;
    if (!(await confirmReservedUse(reservedInKahoot()))) return;
    btn.disabled = true;
    btn.textContent = "Building…";
    try {
      const rows = PaperKahoot.plan(kahootItems(), { time: +$("#kahoot-time").value }).rows;
      await PaperKahoot.download(rows, $("#p-title").value.trim() || "quiz");
      $("#kahoot-dialog").close();
    } catch (err) {
      console.error(err);
      alert("The Kahoot file couldn't be built: " + err.message);
    } finally {
      btn.disabled = false;
      btn.textContent = label;
    }
  }

  function wireKahoot() {
    $("#download-kahoot").addEventListener("click", openKahoot);
    $("#kahoot-go").addEventListener("click", downloadKahoot);
    $("#kahoot-cancel").addEventListener("click", () => $("#kahoot-dialog").close());
  }

  // format: "pdf" or "word" (an editable .docx, see site/word.js).
  // alt (from Make alternatives): {versions, seed, pinned}: print that many versions, shuffled with that seed. Resolves
  // with the option-shuffling statistics (alt only), or false if the download was cancelled or failed.
  // extra: build options that replace the panel's own (the wizard sets key, markOnly and fileTag this way).
  async function downloadPaper(btn, format = "pdf", alt = null, skipAsk = false, extra = null) {
    const word = format === "word";
    const label = btn.textContent;
    if (!skipAsk && !(await confirmReservedUse(reservedInPaper()))) return false;
    btn.disabled = true;
    btn.textContent = word ? "Building Word file…" : "Building PDF…";
    const build = word ? PaperWord.build : null;
    try {
      if (inMixed()) {
        const secs = mixedSections();
        const o = {
          paperName: "Mixed test", subject: state.subject.key, subjectName: state.subject.name, code: state.subject.code,
          title: $("#p-title").value.trim() || "Mixed test",
          cover: $("#p-cover").checked, key: $("#p-key").checked, refs: $("#p-refs").checked,
          minutes: timeFor(mixedMinutes(secs)),
        };
        if (alt) await applyAlt(o, alt, secs.some((s) => bankKind(s.bank) === "mcq"));
        if (extra) Object.assign(o, extra);
        const sections = alt ? altSections().map((s) => ({ ...s, bank: s.bank })) : pdfSections(secs);
        if (word) await build(sections, { ...o, mixed: true });
        else await PaperPDF.buildMixed(sections, o);
        if (alt) return MCQText.lastStats();
        return;
      }
      const qs = paperQuestions();
      const o = {
        kind: state.bank.kind, paperName: state.bank.long,
        subject: state.subject.key, subjectName: state.subject.name, code: state.subject.code,
        title: $("#p-title").value.trim() || bankDefaultTitle(),
        cover: $("#p-cover").checked,
        key: $("#p-key").checked,
        refs: $("#p-refs").checked,
        minutes: timeFor(paperMinutes(qs)),
      };
      if (alt) await applyAlt(o, alt, bankKind(state.bank) === "mcq");
      if (extra) Object.assign(o, extra);
      if (word) await build([{ kind: bankKind(state.bank), name: state.bank.long, questions: qs, bank: state.bank.key }], o);
      else await PaperPDF.build(qs, o);
      if (alt) return MCQText.lastStats();
    } catch (err) {
      console.error(err);
      alert(`The ${word ? "Word file" : "PDF"} couldn't be built: ` + err.message);
      return false;
    } finally {
      btn.disabled = false;
      btn.textContent = label;
    }
  }

  // ------------------------------------------------------------ staff mode
  // Which parts of the page show: normal, staff mode, or Review mode.
  function showMode() {
    const r = state.review, st = state.staff;
    document.body.classList.toggle("staff-mode", st);
    document.body.classList.toggle("reviewing", r);
    $("#staff-controls").hidden = !st;
    refreshAI();
    $("#open-staff").hidden = !st;
    updateWizardLink();
    $("#switch-role").title = st ? "Go back to the staff home screen" : "Go back to the Students / Staff screen";
    $("#review-banner").hidden = !r;
    $("#review-toggle").setAttribute("aria-pressed", String(r));
    $("#review-toggle").firstChild.textContent = r ? "Leave Review mode " : "Review drafts ";
    $("#f-pool-wrap").hidden = !st || r;
    $("#f-decision-wrap").hidden = !r;
    $("#f-share-wrap").hidden = !r;
    $("#f-hide-paper-wrap").hidden = r;
    $("#show-answers-wrap").hidden = r;
    $("#random-wrap").hidden = r;
    $("#paper").hidden = r;
    $("#decisions").hidden = !r;
    $("#open-paper-label").textContent = r ? "Decisions" : "Your paper";
    $("#f-year-legend").textContent = r ? "Date written" : "Exam year";
    if (state.bank) $("#f-levels-wrap").hidden = !hasTiers();
    updateReviewCount();
  }

  function updateReviewCount() {
    if (!state.staff || !window.Staff) return;
    const n = Staff.store ? Object.keys(Staff.store.banks || {}).reduce((a, b) => a + Staff.drafts(b).length, 0) : null;
    $("#review-count").textContent = n === null ? "…" : n.toLocaleString();
    const unsent = Staff.pendingList().length;
    $("#review-unsent").hidden = !unsent;
    $("#review-unsent").textContent = unsent ? `${unsent.toLocaleString()} unsent` : "";
    $("#review-unsent").title = unsent ? "Decisions not yet sent: they are only in this browser until you press Send decisions" : "";
    if (state.review) $("#paper-count-top").textContent = unsent;
  }

  const ago = (t) => {
    const m = Math.round((Date.now() - t) / 60000);
    return m < 1 ? "just now" : m === 1 ? "1 minute ago" : m < 90 ? `${m} minutes ago` : `${Math.round(m / 60)} hours ago`;
  };

  // A line about saving: the site's age, this browser's saves not yet showing, colleagues' recent saves.
  function activityHTML() {
    const a = Staff.activity();
    const bits = [];
    if (a.built) bits.push(`Site updated ${ago(a.built)}`);
    if (a.waiting) bits.push(`${a.waiting} of your saves still to show`);
    if (a.colleagues) bits.push(`${a.colleagues} save${a.colleagues === 1 ? "" : "s"} by colleagues in the last 10 minutes`);
    if (a.checked) bits.push(`checked ${ago(a.checked)}`);
    return bits.join(" · ");
  }

  // Staff mode switched on or off (password typed, remembered device, or Log out): reload so reserved questions
  // appear or disappear.
  async function staffChanged() {
    const on = !!(window.Vault && Vault.unlocked);
    if (on === state.staff) return;
    state.staff = on;
    if (!on) { try { localStorage.removeItem("qbank.role"); } catch { /* ignore */ } showLanding(true); }
    state.cache = {};
    let back = null;
    if (!on && state.review) {          // locked during Review mode: back to the question bank
      back = state.normal || {};
      state.review = false;
      state.normal = null;
      state.sel = null;
      if (window.Staff) Staff.editing = null;
      state.sort = back.sort || "book";
      $("#sort").value = state.sort;
    }
    for (const s of state.subjects) {
      for (const b of s.banks) b.ready = !!(await loadBank(b));
    }
    if (state.subject) {
      state.available = state.subject.banks.filter((b) => b.ready);
      if (!back) readFilters();
      const key = back ? back.bank : state.bank?.key;
      if (state.available.length) await switchBank(key || state.available[0].key, back ? back.f || null : state.f);
    }
    showMode();
    if (on) { Staff.ready().then(updateReviewCount); aiResume(); }
    else { aiNotes(null); aiProgress(null); }   // the AI's notes quote staff-only questions
  }

  // ------------------------------------------------------------ Review mode
  const dayLabel = (n) => {
    const s = String(n);
    if (s.length !== 8) return "Unknown";
    const d = new Date(+s.slice(0, 4), +s.slice(4, 6) - 1, +s.slice(6, 8));
    const thisYear = d.getFullYear() === new Date().getFullYear();
    return d.toLocaleDateString([], thisYear ? { day: "numeric", month: "short" } : { day: "numeric", month: "short", year: "2-digit" });
  };

  // Banks of this subject with drafts waiting (or the current one).
  function reviewBanks() {
    const banks = state.subject.banks.filter((b) => Staff.drafts(b.key).length || b.key === state.bank?.key);
    return banks.length ? banks : state.subject.banks.filter((b) => b.ready).slice(0, 1);
  }

  async function enterReview(bankKey) {
    if (!state.staff) return;
    if (!state.review) {
      readFilters();
      state.normal = { bank: state.bank?.key, f: state.f, sort: state.sort, limit: state.limit };
    }
    state.review = true;
    $("#list").innerHTML = `<div class="empty"><p>Loading the drafts…</p></div>`;
    showMode();
    if (!(await Staff.ready())) { await exitReview(false); return; }
    let key = bankKey || state.bank?.key;
    if (bankKey) {
      const subject = subjectOfBank(bankKey);
      if (subject && subject !== state.subject) {
        state.subject = subject;
        state.objectives = await loadSyllabus(subject);
        state.available = subject.banks.filter((b) => b.ready);
        $("#change-subject").textContent = subject.name;
      }
    }
    if (!Staff.drafts(key).length) key = reviewBanks()[0]?.key || key;
    await switchReviewBank(key);
  }

  async function exitReview(restore = true) {
    state.review = false;
    state.sel = null;
    Staff.editing = null;
    document.querySelectorAll(".panel.open").forEach((p) => p.classList.remove("open"));
    const back = state.normal;
    state.normal = null;
    showMode();
    if (!restore) return;
    const key = back?.bank && state.available.some((b) => b.key === back.bank) ? back.bank : state.available[0]?.key;
    state.sort = back?.sort || "book";
    $("#sort").value = state.sort;
    if (key) await switchBank(key, back?.f || null);
  }

  // Drafts shaped like questions, so the usual filters, sorting and paging work on them.
  function draftQuestion(d, order) {
    const day = +String(d.created || "").slice(0, 10).replace(/-/g, "") || 0;
    const levels = d.parts ? [] : [d.level === "core" ? "core" : "extended"];
    const text = d.parts ? [d.context, ...d.parts.map((p) => p.text), ...d.parts.flatMap((p) => p.mark_points || [])].join(" ")
      : [d.stem, ...(d.options || []), d.explanation].join(" ");
    const num = +(String(d.id).match(/(\d+)$/) || [0, 0])[1];
    const refs = [{ sn: (order[d.section] ?? 9999) * 100000 + num, q: num, paper: d.id, session: "draft", year: day }];
    return {
      id: d.id, draft: d, chapter: d.chapter, section: d.section, effSection: d.section, levels, allLevels: levels,
      tag: { subpoints: d.subpoints || [], difficulty: d.difficulty || 2 },
      kinds: d.parts ? (d.skills || []) : [d.working ? "calculation" : "conceptual"],
      years: [day], sessions: [d.engine || "unknown"], refs, allRefs: refs, pages: [], ms: [],
      search: `${text} ${d.id} ${(d.subpoints || []).join(" ")}`.toLowerCase(),
    };
  }

  async function switchReviewBank(key, keepFilters = null) {
    const bank = state.subject.banks.find((b) => b.key === key) || reviewBanks()[0];
    const raw = await loadRaw(bank);
    state.bank = bank;
    const sections = [...(raw.qdata?.sections || [])];
    const chapters = [...(raw.qdata?.chapters || [])];
    const drafts = Staff.drafts(bank.key);
    for (const d of drafts) {               // a bank with no past papers: sections come from the drafts
      if (d.section && !sections.some((s) => s.code === d.section)) {
        const ch = +String(d.section).split(".")[0] || d.chapter || 0;
        sections.push({ code: d.section, chapter: ch, title: "" });
        if (!chapters.some((c) => c.num === ch)) chapters.push({ num: ch, title: `Topic ${ch}` });
      }
    }
    chapters.sort((a, b) => a.num - b.num);
    const order = {};
    sections.forEach((s, i) => { order[s.code] = i; });
    state.questions = drafts.map((d) => draftQuestion(d, order));
    state.byId = new Map(state.questions.map((q) => [q.id, q]));
    state.sections = sections;
    state.chapters = chapters;
    state.sectionTitle = {};
    sections.forEach((s) => (state.sectionTitle[s.code] = s.title));
    state.reviewLoaded = Staff.loadedAt;
    if (!keepFilters) {
      state.f = emptyFilters();
      $("#f-text").value = "";
      state.sel = null;
      Staff.editing = null;
    }
    $("#f-types-legend").textContent = isMCQ() || isTheory() ? "Question type" : "Practical skills";
    document.title = `Review: ${state.subject.name} ${bank.label}`;
    $("#progress").textContent = `${bank.label}: ${bank.long}. ${drafts.length.toLocaleString()} draft${drafts.length === 1 ? "" : "s"} waiting.`;
    renderBankTabs();
    buildFilters();
    if (keepFilters) restoreFilters(keepFilters);
    else document.querySelectorAll("[name=f-decision][value=undecided]").forEach((b) => { b.checked = true; });
    showMode();
    update(!!keepFilters);
    if (location.hash !== `#${bank.key}`) history.replaceState(null, "", `#${bank.key}`);
  }

  // The drafts changed (a job finished, or "Check for new drafts"): rebuild the list, keeping the filters.
  function reviewDataChanged() {
    readFilters();
    switchReviewBank(state.bank.key, state.f);
  }

  function reviewSlipHTML(q) {
    const d = q.draft;
    const bank = state.bank.key;
    const k = Staff.keyOf(bank, d.id);
    const p = Staff.pendingFor(bank, d.id);
    const sel = state.sel === d.id;
    if (Staff.editing === k) return `<article class="slip review-slip selected" data-id="${esc(d.id)}">${Staff.editFormHTML(d)}</article>`;
    const sec = `${q.effSection} ${state.sectionTitle[q.effSection] || ""}`;
    return `<article class="slip review-slip${p ? " decided" : ""}${sel ? " selected" : ""}" data-id="${esc(d.id)}" tabindex="-1">
      <div class="slip-head"><span class="slip-sec">${esc(sec)}</span><span class="draft-badge">Draft</span>
        <span class="slip-refs">${Staff.draftMeta(d)}</span></div>
      <div class="slip-body draft">${Staff.draftBodyHTML(d)}</div>
      ${Staff.decisionHTML(p)}
      <div class="slip-foot"><div class="tags">${tagChips(q)}</div>
        <div class="slip-actions draft-actions"${p ? " hidden" : ""}>${Staff.draftButtons(d)}</div></div>
    </article>`;
  }

  // The draft after this one in the list (or before, at the end), to select once this one is decided.
  function nextAfter(id) {
    const list = state.filtered;
    const i = list.findIndex((q) => q.id === id);
    if (i < 0) return state.sel;
    const keepsDecided = state.f.decision !== "undecided";
    return (list[i + 1] || (keepsDecided ? list[i] : list[i - 1]))?.id || null;
  }

  function decideDraft(id, action) {
    const bank = state.bank.key;
    if (action === "edit") { Staff.editing = Staff.keyOf(bank, id); state.sel = id; rerenderSlip(id); focusSel(); return; }
    const extra = action === "reject" ? Staff.askReason("reject") : {};
    if (extra === null) return;
    state.sel = nextAfter(id);
    Staff.decide(bank, id, action, extra);
  }

  function onReviewClick(e) {
    const b = e.target.closest("button");
    const card = e.target.closest(".review-slip");
    if (card && !b && !e.target.closest("form")) { state.sel = card.dataset.id; markSelected(); return; }
    if (!b) return;
    if (b.dataset.act) decideDraft(b.dataset.key.slice(b.dataset.key.indexOf("/") + 1), b.dataset.act);
    else if (b.dataset.undo) {
      const k = b.dataset.undo;
      Staff.undo(k.slice(0, k.indexOf("/")), k.slice(k.indexOf("/") + 1));
    } else if (b.hasAttribute("data-cancel-edit")) {
      const id = Staff.editing.slice(Staff.editing.indexOf("/") + 1);
      Staff.editing = null;
      rerenderSlip(id);
    }
  }

  function onReviewSubmit(e) {
    const form = e.target.closest("[data-form=edit]");
    if (!form || !state.review) return;
    e.preventDefault();
    const k = form.dataset.key;
    const d = Staff.findDraft(k);
    const r = Staff.readEdit(form, d);
    if (r.error) { alert(r.error); return; }
    const action = e.submitter?.dataset.then || "approve";
    Staff.editing = null;
    state.sel = nextAfter(d.id);
    Staff.decide(state.bank.key, d.id, action, Object.keys(r.edit).length ? { edit: r.edit } : {});
  }

  function markSelected() {
    document.querySelectorAll(".review-slip.selected").forEach((el) => el.classList.remove("selected"));
    const el = state.sel && document.querySelector(`.review-slip[data-id="${CSS.escape(state.sel)}"]`);
    if (el) el.classList.add("selected");
    return el;
  }

  function focusSel() {
    if (!state.sel) return;
    const i = state.filtered.findIndex((q) => q.id === state.sel);
    if (i >= state.limit) { state.limit = i + 10; render(); }
    const el = markSelected();
    if (el) el.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }

  function onReviewKey(e) {
    if (!state.review || e.ctrlKey || e.metaKey || e.altKey) return;
    // Typing in a box is never a shortcut; on a tick-box or option, letters are but arrow keys keep their usual job.
    if (e.target.closest("textarea, select, [contenteditable], input:not([type=checkbox]):not([type=radio])")) return;
    if (e.target.closest("input") && e.key.startsWith("Arrow")) return;
    if (!$("#staff")?.hidden && $("#staff")) return;
    if (!$("#preview").hidden || !$("#splash").hidden || !$("#landing").hidden) return;
    const list = state.filtered;
    if (!list.length && e.key.toLowerCase() !== "u") return;
    const i = Math.max(0, list.findIndex((q) => q.id === state.sel));
    const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    const move = (j) => { state.sel = list[Math.max(0, Math.min(list.length - 1, j))].id; focusSel(); };
    const current = () => (state.sel && state.byId.has(state.sel) ? state.sel : list[0].id);
    if (key === "j" || key === "ArrowDown") move(state.sel ? i + 1 : 0);
    else if (key === "k" || key === "ArrowUp") move(i - 1);
    else if (key === "r") decideDraft(current(), "approve");
    else if (key === "s") decideDraft(current(), "reserve");
    else if (key === "x") decideDraft(current(), "reject");
    else if (key === "e") decideDraft(current(), "edit");
    else if (key === "u") {
      const p = Staff.undoLast();
      if (p && p.bank === state.bank.key) { state.sel = p.id; focusSel(); }
    } else return;
    e.preventDefault();
  }

  // ------------------------------------------------------------ Decisions panel (Review mode)
  function renderDecisions() {
    const all = Staff.pendingList();
    const counts = Staff.counts();
    const st = Staff.status;
    const bank = state.bank.key;
    const open = state.filtered.filter((q) => !Staff.pendingFor(bank, q.id));
    const n = open.length;
    const at = Staff.loadedAt ? new Date(Staff.loadedAt).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "";
    const recent = all.filter((p) => Staff.DRAFT_ACTIONS.includes(p.action)).sort((a, b) => (b.at || 0) - (a.at || 0)).slice(0, 8);
    $("#dec-count").textContent = all.length;
    $("#paper-count-top").textContent = all.length;
    $("#dec-body").innerHTML = `
      <p class="dec-counts">${all.length ? Object.entries(counts).map(([a, k]) =>
        `<span class="dec-${Staff.ACTION[a]?.cls || ""}">${k.toLocaleString()} to ${(Staff.ACTION[a]?.verb || a).toLowerCase()}</span>`).join("")
        : `<span class="muted">No decisions yet.</span>`}</p>
      <button class="primary wide" id="dec-send"${all.length && !Staff.watching ? "" : " disabled"}>Send decisions</button>
      ${st.text ? `<div class="dec-status ${esc(st.kind)}">${st.progress !== null ? `<progress max="100" value="${st.progress}"></progress>` : ""}<span>${esc(st.text)}</span></div>` : ""}
      ${all.length ? (() => {
        const oldest = Math.min(...all.map((p) => p.at || Date.now()));
        const old = Date.now() - oldest > 10 * 60 * 1000;
        return `<p class="small unsent-note${old ? " warn" : ""}">${all.length.toLocaleString()} decision${all.length === 1 ? "" : "s"} not sent yet${old ? `, the oldest from ${ago(oldest)}` : ""}.
          They are only in this browser until you send them. Sending often means colleagues see your decisions sooner.</p>`;
      })() : `<p class="muted small">Released questions appear for students, and reserved ones for staff, a minute or two after sending.</p>`}
      <h3>All ${n.toLocaleString()} undecided draft${n === 1 ? "" : "s"} shown</h3>
      <div class="dec-bulk">
        <button data-bulk="approve"${n ? "" : " disabled"}>Release all</button>
        <button data-bulk="reserve" class="reserve-btn"${n ? "" : " disabled"}>Reserve all</button>
        <button data-bulk="reject"${n ? "" : " disabled"}>Reject all</button>
      </div>
      ${recent.length ? `<h3>Recent decisions</h3><ul class="dec-recent">${recent.map((p) =>
        `<li><span class="dec-${Staff.ACTION[p.action]?.cls || ""}">${esc(Staff.ACTION[p.action]?.verb || p.action)}</span>
          ${esc(p.bank.replace(/-/g, " "))} ${esc(p.id)}${p.edit ? " (edited)" : ""}
          <button class="link" data-undo-key="${esc(Staff.keyOf(p.bank, p.id))}">Undo</button></li>`).join("")}</ul>` : ""}
      ${all.length ? `<button class="ghost wide" id="dec-clear">Undo all ${all.length.toLocaleString()} decisions</button>` : ""}
      <p class="muted small dec-checked">${esc(activityHTML() || `Drafts last checked ${at}`)}
        <button class="link" id="dec-check"${Staff.reloading ? " disabled" : ""}>${Staff.reloading ? "Checking…" : "Check for new drafts"}</button></p>
      <details class="dec-keys"><summary>Keyboard shortcuts</summary>
        <p><kbd>R</kbd> release · <kbd>S</kbd> reserve · <kbd>X</kbd> reject · <kbd>E</kbd> edit · <kbd>U</kbd> undo ·
          <kbd>J</kbd>/<kbd>↓</kbd> next · <kbd>K</kbd>/<kbd>↑</kbd> previous. They act on the highlighted draft.</p></details>`;
  }

  function wireDecisions() {
    $("#dec-body").addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      if (b.id === "dec-send") Staff.send();
      else if (b.id === "dec-check") Staff.reload();
      else if (b.id === "dec-clear") {
        if (confirm(`Undo all ${Staff.pendingList().length} decisions you haven't sent yet?`)) Staff.clearPending();
      } else if (b.dataset.undoKey) {
        const k = b.dataset.undoKey;
        Staff.undo(k.slice(0, k.indexOf("/")), k.slice(k.indexOf("/") + 1));
      } else if (b.dataset.bulk) {
        const bank = state.bank.key;
        const open = state.filtered.filter((q) => !Staff.pendingFor(bank, q.id));
        const what = { approve: "release them to students", reserve: "reserve them for staff only", reject: "reject them" }[b.dataset.bulk];
        if (!open.length || !confirm(`Mark all ${open.length.toLocaleString()} undecided drafts shown (with your current filters) to ${what}?\n\nOnly do this if you have read them. Nothing changes until you press Send decisions, and you can undo before then.`)) return;
        Staff.decideMany(open.map((q) => ({ bank, id: q.id })), b.dataset.bulk);
      }
    });
  }

  function wireStaff() {
    $("#review-toggle").addEventListener("click", () => (state.review ? exitReview() : enterReview()));
    $("#review-exit").addEventListener("click", () => exitReview());
    $("#staff-lock").addEventListener("click", () => {
      if (Staff.pendingList().length && !confirm("Log out of staff mode? Your decisions not yet sent stay saved in this browser for next time.")) return;
      Vault.logout();
    });
    window.addEventListener("staffchange", () => staffChanged());
    let seen = 0;
    window.addEventListener("staffupdate", (e) => {
      updateReviewCount();
      if (Staff.loadedAt !== seen && !Staff.reloading && !e.detail?.status) {
        // The drafts were loaded again (a job finished, or a teacher checked): released and private questions
        // may have changed too.
        const first = seen === 0;
        seen = Staff.loadedAt;
        if (!first) {
          for (const r of Object.values(state.raw)) r.genStale = true;
          state.cache = {};
          if (!state.review && state.bank) { readFilters(); switchBank(state.bank.key, state.f); }
        }
      }
      if (!state.review) return;
      if (e.detail?.status) { renderDecisions(); return; }
      if (Staff.loadedAt !== state.reviewLoaded && !Staff.reloading) { reviewDataChanged(); return; }
      update(true);
      focusSel();
    });
    document.addEventListener("keydown", onReviewKey);
    window.QBank = { startReview: (bankKey) => enterReview(bankKey) };
  }

  // ------------------------------------------------------------ choosing questions
  // The question-choosing for a full paper, from the questions given (the pool). Both ways of building a paper
  // (Full paper and End-of-unit test) are in "building a paper", below.
  const topicOf = (q) => String(q.effSection || q.section || q.chapter || "?").split(".")[0];
  let undoPaper = null;

  function shuffled(a) {
    a = a.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }
  const bump = (m, k) => m.set(k, (m.get(k) || 0) + 1);
  const pickOne = (list) => list[Math.floor(Math.random() * list.length)];

  // Book order, as in a real paper: by section in syllabus order, then by place in the book. `sections` is the
  // paper's own section list.
  function bookOrder(qs, sections) {
    const secIndex = new Map(sections.map((s, i) => [s.code, i]));
    const at = (q) => secIndex.has(q.effSection) ? secIndex.get(q.effSection) : 1e6;
    return qs.slice().sort((a, b) => at(a) - at(b) || a.refs[0].sn - b.refs[0].sn);
  }

  // Paper 2. Returns {ids} or {problem}.
  function chooseMCQ(pool, fmt) {
    const n = fmt.count;
    if (pool.length < n) {
      return { problem: `only ${pool.length} question${pool.length === 1 ? " matches" : "s match"} (${n} needed)` };
    }
    const byTopic = new Map();
    pool.forEach((q) => { const t = topicOf(q); if (!byTopic.has(t)) byTopic.set(t, []); byTopic.get(t).push(q); });
    const topics = [...byTopic.keys()];

    // Share out the questions: one per topic first (if there's room), the rest in proportion to the topic's size
    // (largest remainder), never more than a topic has.
    const share = new Map(topics.map((t) => [t, 0]));
    if (topics.length <= n) topics.forEach((t) => share.set(t, 1));
    let left = n - [...share.values()].reduce((a, b) => a + b, 0);
    while (left > 0) {
      const room = topics.filter((t) => byTopic.get(t).length > share.get(t));
      const total = room.reduce((a, t) => a + byTopic.get(t).length, 0);
      const exact = room.map((t) => ({ t, x: (left * byTopic.get(t).length) / total }));
      let given = 0;
      exact.forEach((e) => {
        const add = Math.min(Math.floor(e.x), byTopic.get(e.t).length - share.get(e.t));
        share.set(e.t, share.get(e.t) + add); given += add;
      });
      left -= given;
      // Hand out what's left one at a time, biggest remainders first (random among ties).
      for (const e of shuffled(exact).sort((a, b) => (b.x % 1) - (a.x % 1))) {
        if (left <= 0) break;
        if (byTopic.get(e.t).length > share.get(e.t)) { share.set(e.t, share.get(e.t) + 1); left--; }
      }
    }

    // Within each topic: spread the subtopics, and keep the difficulty mix close to the filtered bank's.
    const diffTarget = new Map();
    pool.forEach((q) => bump(diffTarget, q.tag?.difficulty || 0));
    diffTarget.forEach((v, k) => diffTarget.set(k, (v * n) / pool.length));
    const diffs = new Map(), chosen = [];
    for (const t of shuffled(topics)) {
      const options = shuffled(byTopic.get(t)), secs = new Map();
      for (let k = 0; k < share.get(t); k++) {
        let best = null, bestScore = Infinity;
        for (const q of options) {
          if (chosen.includes(q)) continue;
          const d = q.tag?.difficulty || 0;
          const score = (secs.get(q.effSection) || 0) * 2 + Math.max(0, (diffs.get(d) || 0) + 1 - diffTarget.get(d));
          if (score < bestScore) { best = q; bestScore = score; }
        }
        chosen.push(best); bump(secs, best.effSection); bump(diffs, best.tag?.difficulty || 0);
      }
    }
    return { ids: bookOrder(chosen, fmt.sections).map((q) => q.id) };
  }

  // Paper 4 and Paper 6: hit the mark total exactly if the filtered questions allow it, with as little repetition of
  // topics (and, for Paper 6, practical skills) as possible. Many random tries; pick at random among the best few,
  // so pressing the button again gives a different paper.
  function chooseStructured(pool, fmt) {
    pool = pool.filter((q) => q.tag?.marks);
    const target = fmt.marks;
    const available = pool.reduce((a, q) => a + q.tag.marks, 0);
    if (available < target) {
      return { problem: `the matching tagged questions add up to only ${available} marks (${target} needed)` };
    }
    const smallest = Math.min(...pool.map((q) => q.tag.marks));
    const papers = new Map();
    for (let attempt = 0; attempt < 600; attempt++) {
      const chosen = [], topics = new Map(), kinds = new Map();
      let marks = 0, overlap = 0;
      const cost = (q) => (topics.get(topicOf(q)) || 0) * 10 + q.kinds.reduce((a, k) => a + (kinds.get(k) || 0), 0);
      const options = shuffled(pool);
      while (target - marks >= smallest) {
        const room = target - marks;
        let best = null, bestScore = Infinity;
        for (const q of options) {
          if (q.tag.marks > room || chosen.includes(q)) continue;
          // Prefer a question that finishes the paper exactly, or leaves room for at least one more.
          const rest = room - q.tag.marks;
          const score = cost(q) + (rest === 0 ? -1 : rest < smallest ? 3 : 0);
          if (score < bestScore) { best = q; bestScore = score; }
        }
        if (!best) break;
        overlap += cost(best);
        chosen.push(best); marks += best.tag.marks;
        bump(topics, topicOf(best)); best.kinds.forEach((k) => bump(kinds, k));
      }
      const score = Math.abs(target - marks) * 20 + overlap;
      const key = chosen.map((q) => q.id).sort().join(" ");
      if (!papers.has(key) || papers.get(key).score > score) papers.set(key, { chosen, marks, score });
    }
    const all = [...papers.values()];
    const lowest = Math.min(...all.map((p) => p.score));
    const pick = pickOne(all.filter((p) => p.score <= lowest + 2));
    return { ids: bookOrder(pick.chosen, fmt.sections).map((q) => q.id), marks: pick.marks,
             poolTopics: new Set(pool.map(topicOf)).size };
  }

  // What Undo puts back: the paper, its title, length and options, and the unit-test versions made so far.
  // (and whether a mixed test was open, with a copy of it).
  function snapshot() {
    if (inMixed()) syncMixed();
    return { ids: state.paper.slice(), title: $("#p-title").value,
             cover: $("#p-cover").checked, key: $("#p-key").checked, refs: $("#p-refs").checked,
             run: unitRun && { ...unitRun, used: new Set(unitRun.used) },
             mixedOn: inMixed(), mixed: mixed && JSON.parse(JSON.stringify(mixed)) };
  }

  function restore(u) {
    mixed = u.mixed;
    unitRun = u.run;
    if (u.mixedOn) {
      mixed.on = true;
      state.paper = (mixed.sections[state.bank.key] || []).filter((id) => state.byId.has(id));
      applyPanel(mixed, "Mixed test");
    } else {
      if (mixed) mixed.on = false;
      state.paper = u.ids.filter((id) => state.byId.has(id));
      applyPanel(u, u.title);
    }
    saveMixed();
    showPaperMode();
    paperChanged();
    refreshUnitBox();
  }

  // A message under the auto-build buttons, with an optional Undo and one optional extra action {label, run}.
  function setAutoMsg(text, kind, undo, extra) {
    const m = $("#auto-msg");
    m.className = "msg" + (kind ? " " + kind : "");
    m.textContent = text;
    const link = (label, run) => {
      const b = document.createElement("button");
      b.type = "button"; b.className = "link"; b.textContent = label;
      b.addEventListener("click", run);
      m.append(" ", b);
    };
    if (undo) {
      link("Undo", () => {
        const u = undoPaper;
        undoPaper = null; setAutoMsg("");
        restore(u);
      });
    }
    if (extra) link(extra.label, extra.run);
  }

  // ------------------------------------------------------------ building a paper
  // One builder serves both ways in. What to build: Paper 2, Paper 4, Paper 6 or a balanced mix (the radios under
  // "Add questions"). From which topics: all of them for a Full paper, the ticked ones for an End-of-unit test.
  // How big: the official size for a Full paper (Paper 2: 40 questions, Paper 4: 80 marks, Paper 6: 40 marks), or
  // the target marks typed for a unit test. The time is never chosen: it follows from the marks (site/timing.js),
  // so a full paper gets exactly the official time. Both replace the paper, with an Undo.
  //   Full paper: Paper 2 spreads the questions across every topic, roughly as often as each comes up in past
  //     papers (at least one per topic); Papers 4 and 6 hit the marks exactly if the questions allow it, each from a
  //     different topic where possible.
  //   End-of-unit test: unittest.js shares the marks between the ticked sections and balances the rest.
  //   Balanced mix: Section A 10 one-mark multiple-choice questions, Section B Paper 4 questions filling the
  //     middle, Section C one long Paper 6 question last, opened as a mixed test.
  const MIX_MCQ = 10;                 // marks of multiple choice at the start of a balanced mix
  const MIX_TOTAL = 80;               // marks of a balanced full paper
  const MIX_MIN_STRUCTURED = 10;      // the least Paper 4 a balanced mix is worth building with
  const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
  const sizeWord = (b, n) => plural(n, b.kind === "mcq" ? "question" : "mark");
  const an = (n) => (/^(8|11|18)/.test(String(n)) && !/^(8|11|18)\d\d\d/.test(String(n)) ? "an" : "a");
  const normTitle = UnitTest.normTitle;
  let unitRun = null;     // the versions built for one set of choices: {sig, used: Set of "bank|id", version}

  const modeValue = () => document.querySelector("input[name=p-mode]:checked")?.value || "full";
  const aiScope = () => document.querySelector("input[name=ai-scope]:checked")?.value || "unit";
  const inAI = () => modeValue() === "ai";
  // What is being built: the AI tab builds a full paper or a unit test, so it behaves like one of those.
  const buildKind = () => (inAI() ? aiScope() : modeValue());
  const kindValue = () => document.querySelector("input[name=p-kind]:checked")?.value || "p2";
  const KIND_LABEL = { p2: "Paper 2", p4: "Paper 4", p6: "Paper 6", mix: "Balanced mix" };
  const bankForKind = (k) => state.available.find((b) => (k === "p2" ? b.kind === "mcq"
    : b.kind !== "mcq" && b.focus === (k === "p4" ? "theory" : "practical")));
  const kindOfBank = (b) => (b.kind === "mcq" ? "p2" : b.focus === "theory" ? "p4" : "p6");
  const mixBanks = () => ({ p2: bankForKind("p2"), p4: bankForKind("p4"), p6: bankForKind("p6") });
  const canMix = () => Object.values(mixBanks()).every(Boolean);
  const sectionsOf = (b) => state.cache[b.key].sections;
  // The official size of one paper, as text: "80 marks · 1 hour 15 minutes".
  function officialText(k) {
    if (k === "mix") return "";
    const b = bankForKind(k), o = Timing.officialOf(b);
    return `${sizeWord(b, o.size)} · ${Timing.words(o.minutes)}`;
  }

  // ---- the topic picker (End-of-unit test): the left panel's tree, with its own ticks. It lists the topics of the
  // paper being built (the paper being browsed); other papers are matched to it by title (UnitTest.matchTopic).
  let treeKey = null;                                   // the bank the tree was built from
  // The topic list is built from the paper being browsed, except while the Build a test wizard runs: then from the paper with the
  // fullest syllabus, so every unit can be chosen (Paper 6 has no radioactivity or space, but Papers 2 and 4 do).
  let wizardTreeKey = null;
  const treeBank = () => (wizardTreeKey && state.available.find((b) => b.key === wizardTreeKey)) || state.bank;
  const unitTicked = () => [...document.querySelectorAll("#u-topics [data-usec]:checked")].map((b) => b.dataset.usec);

  // Sections that have questions, by chapter, for one bank.
  function liveSections(key) {
    const data = state.cache[key], has = new Set(data.questions.map((q) => q.effSection));
    return data.sections.filter((s) => has.has(s.code));
  }
  // The sections of bank `toKey` that match the ticked section codes of bank `fromKey`: the same topic (matched by
  // title), and in it either every section (if every one was ticked) or the ones with the same title.
  function mapCodes(fromKey, toKey, codes) {
    const ticked = new Set(codes);
    if (fromKey === toKey) return ticked;
    const from = state.cache[fromKey], to = state.cache[toKey];
    const fromSecs = liveSections(fromKey), toSecs = liveSections(toKey), out = new Set();
    for (const ch of from.chapters) {
      const secs = fromSecs.filter((s) => String(s.chapter) === String(ch.num));
      const on = secs.filter((s) => ticked.has(s.code));
      if (!on.length) continue;
      const num = UnitTest.matchTopic(from.chapters, ch.num, to.chapters);
      if (num == null) continue;
      const titles = new Set(on.map((s) => normTitle(s.title)));
      toSecs.filter((s) => String(s.chapter) === num).forEach((s) => {
        if (on.length === secs.length || s.code === num || titles.has(normTitle(s.title))) out.add(s.code);
      });
    }
    return out;
  }

  function buildUnitTree(ticks = null) {
    const tb = treeBank();
    if (!state.cache[tb.key]) return;
    const data = state.cache[tb.key];
    // Keep the ticks: from the page if the tree is already there, else the ones passed in (saved), matched across papers.
    const before = treeKey ? unitTicked() : ticks?.codes || [];
    const from = treeKey || ticks?.bank;
    const keep = from && state.cache[from] ? mapCodes(from, tb.key, before) : new Set();
    const counts = {};
    data.questions.forEach((q) => { if (!q.reserved || state.staff) counts[q.effSection] = (counts[q.effSection] || 0) + 1; });
    $("#u-topics").innerHTML = data.chapters.map((ch) => {
      const secs = liveSections(tb.key).filter((s) => String(s.chapter) === String(ch.num));
      if (!secs.length) return "";
      const n = secs.reduce((a, s) => a + (counts[s.code] || 0), 0);
      if (secs.length === 1 && secs[0].code === String(ch.num)) {
        return `<label class="sec topic"><input type="checkbox" data-usec="${secs[0].code}">
          <span>${ch.num} ${esc(ch.title)}</span><span class="n">${n}</span></label>`;
      }
      return `<details>
        <summary><input type="checkbox" data-uchap="${ch.num}" aria-label="All of ${esc(ch.title)}">
          <span>${ch.num} ${esc(ch.title)}</span><span class="n">${n}</span></summary>
        ${secs.map((s) => `<label class="sec"><input type="checkbox" data-usec="${s.code}">
          <span>${s.code} ${esc(s.title)}</span><span class="n">${counts[s.code] || 0}</span></label>`).join("")}
      </details>`;
    }).join("");
    document.querySelectorAll("#u-topics [data-usec]").forEach((b) => { b.checked = keep.has(b.dataset.usec); });
    treeKey = tb.key;
    syncUnitChapterBoxes();
  }
  function syncUnitChapterBoxes() {
    document.querySelectorAll("#u-topics [data-uchap]").forEach((box) => {
      const secs = [...document.querySelectorAll(`#u-topics [data-usec^="${box.dataset.uchap}."]`)];
      const on = secs.filter((s) => s.checked).length;
      box.checked = on === secs.length && on > 0;
      box.indeterminate = on > 0 && on < secs.length;
    });
  }
  // A short name for what is ticked, for the title and messages: "1 Motion, forces and energy", "3 topics".
  function unitName() {
    const data = state.cache[treeKey], ticked = new Set(unitTicked());
    const chapters = data.chapters.filter((ch) => liveSections(treeKey).some((s) =>
      String(s.chapter) === String(ch.num) && ticked.has(s.code)));
    if (!chapters.length) return "";
    if (chapters.length === 1) {
      const ch = chapters[0], secs = liveSections(treeKey).filter((s) => String(s.chapter) === String(ch.num));
      const on = secs.filter((s) => ticked.has(s.code));
      return `${ch.num} ${ch.title}` + (on.length === secs.length || secs.length === 1 ? "" : ` (${on.map((s) => s.code).join(", ")})`);
    }
    return chapters.length <= 3 ? chapters.map((c) => `${c.num} ${c.title}`).join(" + ") : `${chapters.length} topics`;
  }
  const unitTitle = (name, letter) => `Unit test: ${name}${unitRun.version > 1 ? `, version ${letter}` : ""}`;

  // ---- the questions each way in draws from
  // The questions the current filters allow for one paper, ignoring topic, learning objective, tier and "hide
  // questions in my paper". In staff mode with "prefer questions students haven't seen", staff-only questions are
  // included. For another paper (neutral), the question-type filter and search are ignored too: they belong to
  // this paper. staffPool: whether that tick box applies (End-of-unit test only).
  function unitBase(list = state.questions, neutral = false, staffPool = true) {
    const f = state.f;
    const saved = { sections: f.sections, subpoint: f.subpoint, levels: f.levels, hidePaper: f.hidePaper, pool: f.pool,
                    types: f.types, text: f.text };
    Object.assign(f, { sections: new Set(), subpoint: "", levels: new Set(), hidePaper: false });
    if (neutral) Object.assign(f, { types: new Set(), text: "" });
    if (staffPool && state.staff && $("#u-unseen").checked) f.pool = "all";
    try { return list.filter(matches); } finally { Object.assign(f, saved); }
  }
  // Full paper: the paper being browsed uses all its current filters (so you can build on topics 1 to 3 only);
  // a balanced mix is built from the whole syllabus of each paper.
  function fullPool(bank, neutral) {
    if (neutral) return unitBase(state.cache[bank.key].questions, true, false);
    return state.questions.filter((q) => {
      const hide = state.f.hidePaper;
      state.f.hidePaper = false;
      const ok = matches(q);
      state.f.hidePaper = hide;
      return ok;
    });
  }
  // End-of-unit test: the ticked topics in one paper, after filters and tier.
  function unitPoolFor(bank) {
    const tier = $("#u-tier-wrap").hidden ? "" : $("#u-tier").value;
    const codes = mapCodes(treeKey, bank.key, unitTicked());
    const base = bank.key === state.bank.key ? unitBase() : unitBase(state.cache[bank.key].questions, true);
    return base.filter((q) => codes.has(q.effSection) && (!tier || !q.allLevels.length || q.allLevels.includes(tier)));
  }

  // ---- what the panel shows
  // End-of-unit test: the marks asked for from each paper (Paper 2: questions). 0 = not in the test.
  const PAPER_KINDS = ["p2", "p4", "p6"];
  const stepEl = (k) => document.querySelector(`[data-ustep="${k}"]`);
  const unitSizes = () => Object.fromEntries(PAPER_KINDS.map((k) => [k, Math.max(0, Math.round(+stepEl(k)?.value || 0))]));
  function unitSig() {
    return JSON.stringify([unitSizes(), unitTicked(), $("#u-tier").value, $("#u-unseen").checked]);
  }
  const prefsKey = () => `qbank.unit.${state.subject.key}`;
  function saveUnitPrefs() {
    if (!treeKey) return;
    remember(prefsKey(), JSON.stringify({ bank: treeKey, codes: unitTicked(), sizes: unitSizes(),
      mix: $("#u-mix-total").value, tier: $("#u-tier").value, unseen: $("#u-unseen").checked }));
  }
  let prefsFor = null;
  // Called when the bank changes: the paper radios follow the paper being browsed, the tree is rebuilt.
  function setupUnitBox() {
    const first = prefsFor !== state.subject.key;
    wizardTreeKey = null;                       // the page is being browsed again: its own paper's topics
    let prefs = {};
    if (first) { try { prefs = JSON.parse(recall(prefsKey())) || {}; } catch { prefs = {}; } }
    if (first) { treeKey = null; prefsFor = state.subject.key; }
    if (kindValue() !== "mix" || !canMix()) {
      const r = document.querySelector(`input[name=p-kind][value="${kindOfBank(state.bank)}"]`);
      if (r) r.checked = true;
    }
    if (first) {
      PAPER_KINDS.forEach((k) => { stepEl(k).value = prefs.sizes?.[k] || 0; });
      $("#u-mix-total").value = prefs.mix || "";
      $("#u-tier").value = prefs.tier || "";
      $("#u-unseen").checked = prefs.unseen !== false;
    }
    refreshKinds();
    buildUnitTree(first && prefs.bank ? { bank: prefs.bank, codes: prefs.codes || [] } : null);
    refreshUnitBox();
  }

  // Which papers can be built, and what each says about its size. Called when the mode, paper or bank changes.
  function refreshKinds() {
    if (!state.bank || state.review) return;
    $("#p-kinds-wrap").hidden = buildKind() !== "full";
    document.querySelectorAll("input[name=p-kind]").forEach((r) => {
      const k = r.value, ok = k === "mix" ? canMix() : !!bankForKind(k);
      r.closest("label").hidden = !ok;
      r.disabled = !ok;
      if (!ok) return;   // this subject has no such paper yet (e.g. Chemistry has only Paper 2): nothing to describe
      r.closest("label").querySelector("small").textContent = k === "mix"
        ? `(about ${MIX_TOTAL} marks: ${MIX_MCQ} multiple choice, Paper 4, one long Paper 6 question)` : `(${officialText(k)})`;
    });
    const checked = document.querySelector("input[name=p-kind]:checked");
    if (!checked || checked.disabled) document.querySelector("input[name=p-kind]:not(:disabled)").checked = true;
    renderAutoSummary();
  }
  // The note in the Full paper block: what it builds.
  function renderAutoSummary() {
    if (!state.bank) return;
    const k = kindValue();
    const hint = {
      p2: "Questions spread across every topic, roughly as often as each topic comes up in past papers.",
      p4: "Questions adding up to the marks, each from a different topic where possible.",
      p6: "Questions adding up to the marks, with a mix of topics and practical skills.",
      mix: `Section A: ${MIX_MCQ} multiple-choice questions. Section B: Paper 4 questions filling the middle. ` +
           "Section C: one long Paper 6 question last. It opens as a mixed test.",
    }[k];
    const bank = k === "mix" ? null : bankForKind(k);
    const where = k === "mix" ? " Topic filters are ignored: it draws on every topic."
      : bank?.key === state.bank.key ? " Your filters still apply."
      : ` This switches the list to ${bank?.label}.`;
    $("#auto-summary").textContent = `${k === "mix" ? "" : officialText(k) + ". "}${hint}${where}`;
  }
  function showAutoFormat() {
    renderAutoSummary();
    setAutoMsg("");
  }
  function setMode() {
    const mode = modeValue(), scope = buildKind();
    $("#mode-full").hidden = mode !== "full";
    $("#unit-box").hidden = scope !== "unit";
    $("#mode-hand").hidden = mode !== "hand";
    $("#ai-top").hidden = $("#ai-bottom").hidden = mode !== "ai";
    $("#unit-box").classList.toggle("ai-scope", mode === "ai");     // the AI tab has its own build button
    refreshKinds();
    if (scope === "unit") refreshUnitBox();
  }

  // Capacity of the ticked topics for each paper, and which options show. Called after every filter change.
  function refreshUnitBox() {
    if (!state.bank || state.review || !treeKey) return;
    $("#u-unseen-wrap").hidden = !state.staff;
    const ticked = unitTicked().length, sizes = unitSizes(), p2 = bankForKind("p2");
    // Tier: only when the multiple-choice or theory questions in play have both Core and Extended ones.
    let tiers = new Set();
    if (ticked) {
      const wasHidden = $("#u-tier-wrap").hidden;
      $("#u-tier-wrap").hidden = true;                  // so the pool isn't narrowed by the tier itself
      for (const b of [p2, bankForKind("p4")].filter((x) => x && (x.key === state.bank.key || state.cache[x.key]))) {
        unitPoolFor(b).forEach((q) => q.allLevels.forEach((l) => tiers.add(l)));
      }
      $("#u-tier-wrap").hidden = wasHidden;
    }
    $("#u-tier-wrap").hidden = !(tiers.has("core") && tiers.has("extended"));

    const parts = [];
    let total = 0;
    PAPER_KINDS.forEach((k) => {
      const row = document.querySelector(`[data-urow="${k}"]`), b = bankForKind(k);
      row.hidden = !b;
      if (!b) return;
      let note = "";
      if (ticked) {
        const pool = unitPoolFor(b), cap = UnitTest.capacity(pool, bankKind(b));
        note = b.kind === "mcq" ? `${plural(cap, "question")} on these topics`
          : `${plural(cap, "mark")} in ${plural(pool.filter((q) => q.tag?.marks).length, "question")} on these topics`;
        row.classList.toggle("too-big", sizes[k] > cap);
      } else row.classList.remove("too-big");
      row.querySelector(".u-pcap").textContent = note;
      if (sizes[k] > 0) { parts.push(`${b.label} ${sizeWord(b, sizes[k])}`); total += sizes[k]; }
    });
    $("#u-capacity").textContent = !ticked ? "Tick at least one topic."
      : !parts.length ? "Set the marks for at least one paper."
      : `This test: ${parts.join(", ")}${parts.length > 1 ? ` (${total} marks)` : ""}.`;
    $("#u-again").hidden = !(unitRun && unitRun.sig === unitSig());
    showPaperMode();
  }

  // ---- building
  const avoidFor = (bankKey) => {
    if (!unitRun?.version) return null;
    const pre = `${bankKey}|`;
    return new Set([...unitRun.used].filter((k) => k.startsWith(pre)).map((k) => k.slice(pre.length)));
  };
  const startRun = (again) => {
    const sig = unitSig();
    if (!again || !unitRun || unitRun.sig !== sig) unitRun = { sig, used: new Set(), version: 0 };
  };

  // Choose `size` (questions for Paper 2, marks otherwise) from the pool of one paper: the full-paper way (spread
  // across the syllabus, exact marks) or the unit-test way (unittest.js). Returns {ids, marks, ...} or {problem}.
  function chooseFor(bank, pool, size, full) {
    const sections = sectionsOf(bank);
    if (full) {
      const r = bank.kind === "mcq" ? chooseMCQ(pool, { count: size, sections }) : chooseStructured(pool, { marks: size, sections });
      return r.problem ? r : { ...r, marks: r.marks ?? r.ids.length };
    }
    const r = UnitTest.build(pool, { kind: bankKind(bank), size, sectionOrder: sections.map((s) => s.code),
      preferReserved: state.staff && $("#u-unseen").checked, avoid: avoidFor(bank.key) });
    return r.ids.length ? r : { ids: [], problem: "the matching questions have no marks yet (they are still being tagged)" };
  }
  // The long Paper 6 question that ends a balanced mix: one of the longest in the pool, at most maxMarks.
  function longQuestion(pool, avoid, maxMarks) {
    let tagged = pool.filter((q) => q.tag?.marks && q.tag.marks <= maxMarks);
    const fresh = tagged.filter((q) => !avoid?.has(q.id));
    if (fresh.length) tagged = fresh;
    if (!tagged.length) return null;
    const top = Math.max(...tagged.map((q) => q.tag.marks));
    return pickOne(tagged.filter((q) => q.tag.marks >= Math.min(top, Math.max(top - 2, 8))));
  }

  async function buildPaper(full, again) {
    if (full) {
      const k = kindValue();
      saveUnitPrefs();
      if (k === "mix") buildMix();
      else await buildSingle(k, true, false, Timing.officialOf(bankForKind(k)).size);
      return;
    }
    if (!unitTicked().length) { setAutoMsg("Tick at least one topic.", "bad"); return; }
    const sizes = unitSizes(), kinds = PAPER_KINDS.filter((k) => sizes[k] > 0 && bankForKind(k));
    if (!kinds.length) { setAutoMsg("Set the marks for at least one paper.", "bad"); return; }
    saveUnitPrefs();
    if (kinds.length === 1) await buildSingle(kinds[0], false, again, sizes[kinds[0]]);
    else buildCustomMixed(sizes, kinds, again);
  }

  async function buildSingle(k, full, again, target) {
    const bank = bankForKind(k);
    const switched = bank.key !== state.bank.key;
    if (switched) await switchBank(bank.key);          // a paper's questions live with its bank
    const pool = full ? fullPool(state.bank) : unitPoolFor(state.bank);
    const name = full ? "" : unitName();
    const extra = state.staff && !full ? { label: "Write more questions for these topics", run: () => writeMoreFor(pool) } : null;
    if (!pool.length) {
      setAutoMsg(full ? `Can't build a full paper: no question matches${state.f.text || state.f.sections.size ? "" : " (this bank doesn't have enough questions yet)"}. Try clearing some filters.`
        : `No questions in ${name} match your filters. Try clearing some filters or ticking more topics.`, "bad", false, extra);
      return;
    }
    if (!full) startRun(again);
    const result = chooseFor(state.bank, pool, target, full);
    if (result.problem) {
      setAutoMsg(full ? `Can't build a full paper: ${result.problem}. ${pool.length < state.questions.length ? "Try clearing some filters." : "This bank doesn't have enough questions yet."}`
        : `Can't build the test: ${result.problem}.`, "bad", false, extra);
      return;
    }
    undoPaper = snapshot();
    if (inMixed()) showMixed(false);                 // the mixed test stays saved
    let letter = "A";
    if (!full) {
      unitRun.version++;
      result.ids.forEach((id) => unitRun.used.add(`${state.bank.key}|${id}`));
      letter = String.fromCharCode(64 + unitRun.version);
      $("#p-title").value = unitTitle(name, letter);
    }
    state.paper = result.ids;
    paperChanged();

    const qs = paperQuestions();
    const topics = new Set(qs.map(topicOf)).size;
    const r = result, mcq = isMCQ();
    let text = (switched ? `Switched to ${state.bank.label}. ` : "") + (full
      ? (mcq ? `Built a ${qs.length}-question paper covering ${plural(topics, "topic")}.`
        : `Built ${an(r.marks)} ${r.marks}-mark paper: ${plural(qs.length, "question")} from ${plural(topics, "topic")}.`)
      : (mcq ? `Built ${unitRun.version > 1 ? `version ${letter}: ` : ""}${an(r.count)} ${r.count}-question test on ${name}`
        : `Built ${unitRun.version > 1 ? `version ${letter}: ` : ""}${an(r.marks)} ${r.marks}-mark test on ${name}, ${plural(r.count, "question")}`) +
        ` from ${plural(r.sections, "section")}, covering ${plural(r.objectives, "learning objective")}` +
        ` (${r.diffs[0]} easier, ${r.diffs[1]} standard, ${r.diffs[2]} harder).`);
    if (full) {
      if (!mcq && r.marks !== target) text += ` The filtered questions can't make exactly ${target} marks, so this is the closest.`;
      else if (!mcq && topics < Math.min(qs.length, r.poolTopics)) text += " Some topics appear twice: the filtered questions are too few to avoid it.";
    } else {
      if (mcq && r.count < target) text += ` These topics have only ${plural(r.count, "matching question")}.`;
      if (r.over) text += ` Every matching question here is longer than ${target} marks, so this is one of the shortest.`;
      else if (!mcq && r.marks < target) {
        text += r.short ? ` These topics have only ${plural(r.capacity, "matching mark")}.`
          : ` The questions can't make exactly ${target} marks, so this is the closest.`;
      }
      if (r.reused) text += ` ${plural(r.reused, "question")} also appear${r.reused === 1 ? "s" : ""} in an earlier version: there are too few questions to avoid it.`;
      if (state.staff && $("#u-unseen").checked) text += ` ${r.reserved} ${r.reserved === 1 ? "is" : "are"} staff-only.`;
      if (unitRun.version > 1) text += " Undo goes back to the previous version.";
    }
    setAutoMsg(text, "good", undoPaper.ids.length > 0 || undoPaper.mixedOn, !full && (r.short || r.reused) ? extra : null);
    refreshUnitBox();
    if (aiWanted()) aiBuild(pool, result, target, text);
  }

  // ------------------------------------------------------------ AI paper builder (staff only)
  // The ordinary builder above always runs first. With "Choose with AI" ticked, its paper and a larger shortlist go to
  // the AI job (workflow 8, via Staff.sendJob); the page then waits for the encrypted result to be published
  // (Vault.build) and swaps the AI's paper in, with Undo. If the job fails or the AI can't do it, the ordinary paper
  // stays. The pending job is kept in this browser (qbank.ai.pending) so reloading or logging out doesn't lose it.
  // What goes in the request and how the result is read is in aibuild.js.
  const AI_PENDING = "qbank.ai.pending";
  const AI_POLL_MS = 20 * 1000;
  let aiBusy = false, aiUndo = null;
  const aiWanted = () => state.staff && !state.review && inAI();
  const aiLoad = () => { try { return JSON.parse(localStorage.getItem(AI_PENDING)); } catch { return null; } };
  const aiSave = (p) => { try { p ? localStorage.setItem(AI_PENDING, JSON.stringify(p)) : localStorage.removeItem(AI_PENDING); } catch { /* ignore */ } };

  // The paper on screen as parts: one per section of an open mixed test, or the one paper being browsed.
  const aiParts = () => (inMixed() ? mixedSections().map((s) => ({ bank: s.bank, ids: s.ids.slice() }))
    : [{ bank: state.bank, ids: state.paper.slice() }]);
  const aiKey = (parts = aiParts()) => parts.map((p) => `${p.bank.key}:${p.ids.join(",")}`).join("|");   // to tell whether the paper changed
  // "12 questions, 30 marks" for a list of parts (marks counted the way the printed paper counts them).
  function aiSize(parts) {
    const n = parts.reduce((a, p) => a + p.ids.length, 0);
    const marks = parts.reduce((a, p) => a + PaperPDF.totalMarks(p.ids.map((id) => bankQuestion(p.bank.key, id)).filter(Boolean), bankKind(p.bank)), 0);
    return parts.length === 1 && parts[0].bank.kind === "mcq" ? plural(n, "question") : `${plural(n, "question")}, ${marks} marks`;
  }
  const aiPoolFor = (bank) => (buildKind() === "unit" && unitTicked().length ? unitPoolFor(bank)
    : fullPool(bank, inMixed() || bank.key !== state.bank.key));

  function refreshAI() {
    if (!$("#ai-bottom")) return;
    const staff = state.staff && !state.review;
    $("#p-mode-ai").hidden = !staff;
    $("#p-mode-bar").classList.toggle("four", staff);
    if (!staff && inAI()) {                                 // logged out (or in Review mode) on the AI tab: back to Full paper
      document.querySelector("input[name=p-mode][value=full]").checked = true;
      setMode();
    }
    const some = staff && aiParts().reduce((a, p) => a + p.ids.length, 0) >= 2;
    $("#ai-check").hidden = !some;
    $("#ai-check").disabled = aiBusy;
    $("#ai-run").hidden = !some;
    $("#ai-run").disabled = aiBusy;
    $("#ai-build").disabled = aiBusy;
  }

  // The clash list (aibuild.js, scripts/aibuild/clashes.py): next to each give-away or overlap the AI reports, "Real clash" and
  // "Fine" teach the builder. Choices are queued here and sent together by "Save to the clash list" (one job, no AI call),
  // because every job is a GitHub run. clashSent remembers what was sent this visit: the list file shows it a minute or
  // two later.
  let aiShown = null;                  // the AI notes on screen, so a click can redraw them
  let clashBook = null;                // the clash list as last read from the site
  let clashNote = "";
  const clashQueue = new Map();        // pair key -> decision chosen but not sent yet
  const clashSent = new Map();         // pair key -> status sent this visit ("" = forgotten)
  const clashNow = (c) => {
    const q = clashQueue.get(c.key);
    if (q) return q.status === "forget" ? "" : q.status;
    return clashSent.has(c.key) ? clashSent.get(c.key) : (AIBuild.clashStatus(clashBook, c.kind, c.cids) || c.status);
  };

  function clashControls(c) {
    const box = document.createElement("span");
    box.className = "clash-actions";
    const now = clashNow(c), queued = clashQueue.has(c.key);
    const say = document.createElement("small");
    say.textContent = `${queued ? "Not sent yet: " : ""}${AIBuild.CLASH_STATUS[now] || "Not on the clash list yet"}`;
    box.append(say);
    const act = (label, status, title) => {
      const b = document.createElement("button");
      b.type = "button"; b.className = "link"; b.textContent = label; b.title = title;
      b.addEventListener("click", () => {
        if (status === null) clashQueue.delete(c.key);
        else clashQueue.set(c.key, AIBuild.clashDecision(c, status));
        clashNote = "";
        aiNotes(aiShown);
      });
      box.append(b);
    };
    if (now !== "confirmed") act("Real clash", "confirmed", "Keep these two questions out of the same paper from now on");
    if (now !== "dismissed") act("Fine", "dismissed", "These two can share a paper: the AI will stop reporting them");
    if (now) act("Forget", "forget", "Remove this pair from the clash list");
    if (queued) act("Undo", null, "Take back this choice before it is sent");
    return box;
  }

  async function clashSave() {
    const decisions = [...clashQueue.values()];
    if (!decisions.length) return;
    clashNote = "Sending…"; aiNotes(aiShown);
    try {
      await Staff.sendJob("build-paper.yml", { kind: "clashes", decisions });
      decisions.forEach((d) => clashSent.set(AIBuild.pairKey(d.kind, d.ids[0], d.ids[1]), d.status === "forget" ? "" : d.status));
      clashQueue.clear();
      clashNote = `Sent ${plural(decisions.length, "decision")}. They reach the clash list in a minute or two; the next AI build or check uses them.`;
    } catch (err) { clashNote = `Could not send: ${err.message}`; }
    aiNotes(aiShown);
  }

  function aiNotes(s) {
    const box = $("#ai-notes");
    aiShown = s;
    box.replaceChildren();
    if (!s) { box.hidden = true; return; }
    const add = (tag, text, cls) => { const e = document.createElement(tag); e.textContent = text; if (cls) e.className = cls; box.append(e); return e; };
    const list = (title, items, cls) => {
      if (!items.length) return;
      add("h5", title);
      const ul = document.createElement("ul");
      items.forEach((t) => { const li = document.createElement("li"); if (cls) li.className = cls; li.textContent = t; ul.append(li); });
      box.append(ul);
    };
    const head = add("h4", "AI notes");
    const close = document.createElement("button");
    close.type = "button"; close.className = "link"; close.textContent = "Hide";
    close.addEventListener("click", () => aiNotes(null));
    head.append(close);
    if (s.error || s.why.length) list("Why it didn't work", [s.error, ...s.why].filter(Boolean), "ai-bad");
    if (s.concernItems.length) {
      add("h5", "Concerns it found");
      const ul = document.createElement("ul");
      s.concernItems.forEach((c) => {
        const li = document.createElement("li");
        li.className = "ai-bad";
        li.append(c.text);
        if (c.key) li.append(clashControls(c));
        ul.append(li);
      });
      box.append(ul);
    }
    if (clashQueue.size || clashNote) {
      const bar = add("p", clashNote || `${plural(clashQueue.size, "clash choice")} not sent yet.`, "clash-bar");
      if (clashQueue.size) {
        const b = document.createElement("button");
        b.type = "button"; b.textContent = "Save to the clash list";
        b.addEventListener("click", () => clashSave());
        bar.append(" ", b);
      }
    }
    const counts = AIBuild.clashCounts(clashBook);
    if (counts) add("p", `The clash list holds: ${counts}.`, "ai-id");
    list("Questions swapped", s.swaps);
    list("Left unfixed", s.unfixed, "ai-bad");
    list("About the data", s.notes);
    list("Why each question is there", s.reasons.filter((r) => r.text).map((r, i) => `${r.id}: ${r.text}`));
    if (s.cost !== null) add("p", `This cost about $${s.cost.toFixed(2)}.`, "ai-id");
    box.hidden = false;
  }

  // A bar under the message while a job runs. It is an estimate from the time since sending (AIBuild.progress): the
  // site can't see inside the job. Hidden when the job ends, is stopped, or you log out.
  let aiClock = null;
  function aiProgress(p) {
    clearInterval(aiClock); aiClock = null;
    const box = $("#ai-progress");
    if (!p) { box.hidden = true; return; }
    const bar = box.querySelector(".ai-bar"), fill = bar.firstElementChild, label = box.querySelector("small");
    const paint = () => {
      const ms = Date.now() - p.since, f = AIBuild.progress(ms), mins = Math.floor(ms / 60000), secs = Math.floor(ms / 1000) % 60;
      fill.style.width = `${Math.round(f * 100)}%`;
      bar.setAttribute("aria-valuenow", String(Math.round(f * 100)));
      const stage = ms < 8000 ? "Sent to GitHub" : f < 0.6 ? "The AI is working" : f < 0.9 ? "Nearly there: checking the result" : "Waiting for the site to publish the result";
      label.textContent = `${stage}. ${mins}:${String(secs).padStart(2, "0")} so far (usually about 3 minutes).`;
    };
    box.hidden = false; paint();
    aiClock = setInterval(paint, 1000);
  }

  function aiStop() {
    aiSave(null); aiBusy = false; aiProgress(null); refreshAI();
    setAutoMsg("Stopped waiting for the AI. Its result, if it finishes, is not used.", "", undoPaper?.ids.length > 0);
  }

  function aiBuild(pool, result, requested, builtText, fresh) {
    let plan;
    try { plan = AIBuild.plan({ pool, ids: result.ids, mcq: isMCQ(), requested }); }
    catch (err) { setAutoMsg(`${builtText} The AI could not be asked: ${err.message}`, "bad", true); return; }
    aiUndo = fresh ? snapshot() : undoPaper;
    aiSubmit("build", plan, builtText);
  }

  // A mixed test: one part per paper, each with its own shortlist, target and quotas (AIBuild.plan), so the AI chooses
  // every paper's questions and checks the whole test for give-aways and overlap across papers.
  function aiBuildMixed(builtText, fresh) {
    const parts = aiParts();
    if (parts.length < 2) {
      setAutoMsg(`${builtText ? builtText + " " : ""}Only one paper has questions here, so there is nothing mixed for the AI to do.`, "", true);
      return;
    }
    let sent;
    try {
      sent = parts.map(({ bank, ids }) => {
        const base = aiPoolFor(bank), have = new Set(base.map((q) => q.id));
        const qs = ids.map((id) => bankQuestion(bank.key, id)).filter(Boolean);
        const pool = base.concat(qs.filter((q) => !have.has(q.id)));       // questions added by hand count too
        const mcq = bank.kind === "mcq", marks = qs.reduce((a, q) => a + (q.tag?.marks || 0), 0);
        return { bank: bank.key, ...AIBuild.plan({ pool, ids, mcq, requested: mcq ? ids.length : marks }) };
      });
    } catch (err) { setAutoMsg(`${builtText} The AI could not be asked: ${err.message}`, "bad", true); return; }
    aiUndo = fresh ? snapshot() : undoPaper;
    aiSubmit("build", { parts: sent }, builtText, true);
  }

  // The "Improve my current paper with AI" button: the AI improves the paper on screen (built by the usual builder or by hand).
  function aiRun() {
    if (inMixed()) { aiBuildMixed("", true); return; }
    if (state.paper.length < 2) { setAutoMsg("Build a paper or add at least two questions first.", "bad"); return; }
    const base = buildKind() === "unit" && unitTicked().length ? unitPoolFor(state.bank) : fullPool(state.bank);
    const have = new Set(base.map((q) => q.id));
    const pool = base.concat(paperQuestions().filter((q) => !have.has(q.id)));   // questions added by hand count too
    const marks = paperQuestions().reduce((a, q) => a + (q.tag?.marks || 0), 0);
    aiBuild(pool, { ids: state.paper.slice() }, isMCQ() ? state.paper.length : marks, "", true);
  }

  // The "Build with AI" button: the usual builder first (full paper, chosen topics or a mix of papers), then the AI
  // (buildSingle for one paper, buildMix / buildCustomMixed for several).
  async function aiBuildClick() {
    if (aiBusy) { setAutoMsg("An AI job is already running: wait for it, or stop waiting first.", "bad"); return; }
    await buildPaper(aiScope() === "full", false);
  }

  async function aiCheck() {
    const parts = aiParts(), total = parts.reduce((a, p) => a + p.ids.length, 0);
    if (total < 2) { setAutoMsg("Add at least two questions first.", "bad"); return; }
    aiUndo = null;
    if (inMixed()) {
      const order = parts.flatMap((p) => p.ids.map((id) => AIBuild.qualify(p.bank.key, id)));
      await aiSubmit("check", { order, shortlist: [] }, "", true);
    } else await aiSubmit("check", { shortlist: state.paper.slice(), order: state.paper.slice() }, "");
  }

  async function aiSubmit(mode, payload, builtText, isMixed = false) {
    if (aiBusy) { setAutoMsg("An AI job is already running: wait for it, or stop waiting first.", "bad"); return; }
    aiBusy = true; refreshAI();
    const undoable = () => !!aiUndo && (aiUndo.ids.length > 0 || aiUndo.mixedOn);
    try {
      setAutoMsg(`${builtText ? builtText + " " : ""}Sending ${mode === "check" ? "your paper" : "it"} to the AI…`, "", undoable());
      const note = ($("#ai-note").value || "").trim().slice(0, 400);
      const bank = isMixed ? `mixed:${state.subject.key}` : state.bank.key;
      const ticket = await Staff.sendJob("build-paper.yml", { kind: "aibuild", bank, mode, note, ...payload });
      const p = { ticket, bank, mixed: isMixed, mode, since: Date.now(), base: aiKey(), built: builtText };
      aiSave(p);
      aiWait(p);
    } catch (err) {
      aiBusy = false; refreshAI();
      setAutoMsg(`${builtText ? builtText + " " : ""}The AI could not be asked: ${err.message}${mode === "build" ? " You keep the usual paper." : ""}`, "bad", undoable());
    }
  }

  // Wait for the job: it takes a few minutes, then the site republishes the result a minute or so later.
  function aiWait(p) {
    aiBusy = true; refreshAI();
    const text = (extra) => `${p.built ? p.built + " " : ""}${extra}`;
    const show = () => setAutoMsg(text(p.mode === "check" ? "The AI is checking your paper. This usually takes a few minutes…"
      : "The AI is choosing and checking the questions. This usually takes a few minutes; you can keep working."), "",
      !!aiUndo && (aiUndo.ids.length > 0 || aiUndo.mixedOn), { label: "Stop waiting", run: aiStop });
    show();
    aiProgress(p);
    const tick = async () => {
      const cur = aiLoad();
      if (!cur || cur.ticket !== p.ticket) { aiBusy = false; aiProgress(null); refreshAI(); return; }      // stopped, or handled by another tab
      if (!state.staff) { aiBusy = false; aiProgress(null); refreshAI(); return; }                          // logged out: resumes after login
      if (Date.now() - p.since > AIBuild.TICKET_WAIT_MS) {
        aiSave(null); aiBusy = false; aiProgress(null); refreshAI();
        setAutoMsg(text("The AI has not finished after 25 minutes. Check the repository's Actions tab. You keep the usual paper."), "bad", !!aiUndo);
        return;
      }
      if (document.hidden) { setTimeout(tick, 5000); return; }
      try {
        const res = await Vault.build(p.ticket);
        if (res) { await aiFinish(p, res); return; }
      } catch { /* network blip: try again */ }
      setTimeout(tick, AI_POLL_MS);
    };
    setTimeout(tick, 15 * 1000);
  }

  async function aiFinish(p, res) {
    aiSave(null); aiBusy = false; aiProgress(null);
    const s = AIBuild.summarize(res);
    clashNote = "";
    try { clashBook = await Vault.clashes(); } catch { /* the notes still show what the result says */ }
    const word = p.mode === "check" ? "check" : "build";
    if (!s.ok) {
      refreshAI(); aiNotes(s);
      setAutoMsg(`${p.built ? p.built + " " : ""}The AI could not ${word} the paper${s.error ? ": " + s.error : ""}. ${p.mode === "build" ? "You keep the usual paper." : ""} See the AI notes below.`.replace(/\.\./g, "."),
        "bad", !!aiUndo && (aiUndo.ids.length > 0 || aiUndo.mixedOn));
      return;
    }
    if ((p.mixed ? `mixed:${state.subject.key}` : state.bank.key) !== p.bank) {
      refreshAI();
      setAutoMsg("The AI has finished a paper for another paper type than the one you are on now. Go back to it and run the AI again.", "bad");
      return;
    }
    // The AI's paper as parts [{bank, ids}]: a mixed result has qualified ids ("<bank>/<id>"), in paper order.
    const parts = [];
    if (p.mixed) {
      for (const sp of AIBuild.splitOrder(s.order)) {
        const bank = state.subject.banks.find((b) => b.key === sp.bank);
        if (bank) parts.push({ bank, ids: sp.ids.filter((id) => bankQuestion(bank.key, id)) });
        if (!bank || parts[parts.length - 1].ids.length !== sp.ids.length) parts.length = 0;
        if (!parts.length) break;
      }
    } else {
      const ids = s.order.filter((id) => state.byId.has(id));
      if (ids.length === s.order.length) parts.push({ bank: state.bank, ids });
    }
    if (!parts.length || (p.mixed && !mixed)) {
      refreshAI(); aiNotes(s);
      setAutoMsg("The AI's paper includes questions this page can't show (the list may have changed). Try again.", "bad");
      return;
    }
    const sameAsNow = aiKey(parts) === aiKey();
    const apply = () => {
      if (inMixed()) syncMixed();
      const before = aiUndo || snapshot();
      aiUndo = null;
      if (p.mixed) {
        parts.forEach((x) => { mixed.sections[x.bank.key] = x.ids; });
        saveMixed();
        showMixed(true);                                      // opens (or refreshes) the mixed test with the AI's sections
      } else state.paper = parts[0].ids;
      paperChanged();
      undoPaper = before;
      refreshAI(); aiNotes(s);
      const size = aiSize(parts);
      const n = s.concerns.length;
      setAutoMsg(p.mode === "check"
        ? `The AI checked your paper (${size}): ${n ? `${plural(n, "concern")} found${s.swaps.length ? `, ${plural(s.swaps.length, "question")} swapped` : ""}` : "no problems found"}. See the notes below.`
        : `The AI chose this paper (${size}): ${n ? `${plural(n, "concern")} found and handled` : "no give-aways or overlaps found"}. See the notes below.`,
        "good", before.ids.length > 0 || before.mixedOn);
    };
    if (p.mode === "check" && sameAsNow) { apply(); return; }
    if (aiKey() !== p.base) {                        // the teacher changed the paper while waiting: ask first
      refreshAI(); aiNotes(s);
      setAutoMsg("The AI has finished, but you changed the paper meanwhile, so it was not replaced.", "", false,
        { label: "Use the AI's paper instead", run: apply });
      return;
    }
    apply();
  }

  function aiResume() {
    const p = aiLoad();
    if (!p || aiBusy || !state.staff) return;
    if (Date.now() - p.since > AIBuild.TICKET_WAIT_MS) { aiSave(null); return; }
    if ((p.mixed ? `mixed:${state.subject.key}` : state.bank?.key) === p.bank) aiWait(p);
  }

  function wireAI() {
    $("#ai-build").addEventListener("click", () => aiBuildClick());
    document.querySelectorAll("input[name=ai-scope]").forEach((r) => r.addEventListener("change", setMode));
    $("#ai-check").addEventListener("click", () => aiCheck());
    $("#ai-run").addEventListener("click", () => aiRun());
    refreshAI();
  }

  // Open sections ({bankKey: ids}) as the mixed test, cover on, replacing the one before (Undo brings it back).
  function openMixed(sections, title) {
    mixed = { on: true, sections, title, cover: true, key: $("#p-key").checked, refs: $("#p-refs").checked };
    saveMixed();
    state.paper = (sections[state.bank.key] || []).slice();
    applyPanel(mixed, "Mixed test");
    showPaperMode();
    paperChanged();
  }

  // Full paper, Balanced mix: Section A, MIX_MCQ one-mark questions; Section C, one long Paper 6 question; Section B,
  // Paper 4 for the rest (MIX_TOTAL marks in all), from the whole syllabus. Opens as a mixed test.
  function buildMix() {
    const m = mixBanks(), target = MIX_TOTAL;
    // The Tier chips on the left apply here (the other filters are ignored for a balanced mix).
    const pools = Object.fromEntries(Object.entries(m).map(([k, b]) =>
      [k, fullPool(b, true).filter((q) => tierOK(q, state.f.levels))]));
    const empty = Object.entries(pools).filter(([, p]) => !p.length).map(([k]) => m[k].label);
    if (empty.length) {
      setAutoMsg(`Can't build a balanced mix: no ${empty.join(" or ")} questions. Try clearing some filters.`, "bad");
      return;
    }
    const a = Math.min(MIX_MCQ, pools.p2.length);
    const six = longQuestion(pools.p6, null, target - a - MIX_MIN_STRUCTURED);
    if (!six) {
      setAutoMsg("The Paper 6 questions that match have no marks yet (they are still being tagged).", "bad");
      return;
    }
    const c = six.tag.marks, bMarks = target - a - c;
    const A = chooseFor(m.p2, pools.p2, a, true), B = chooseFor(m.p4, pools.p4, bMarks, true);
    const bad = [A, B].find((x) => x.problem);
    if (bad) { setAutoMsg(`Can't build a balanced mix: ${bad.problem}.`, "bad"); return; }

    undoPaper = snapshot();
    openMixed({ [m.p2.key]: A.ids, [m.p4.key]: B.ids, [m.p6.key]: [six.id] }, `${state.subject.name} balanced mix`);
    const total = A.marks + B.marks + c;
    let text = `Built a balanced mix, ${total} marks: Section A, ${plural(A.ids.length, "multiple-choice question")}; ` +
      `Section B, ${B.marks} marks of Paper 4 in ${plural(B.ids.length, "question")}; Section C, one ${c}-mark Paper 6 question.`;
    if (total !== target) text += ` The questions can't make exactly ${target} marks, so this is the closest.`;
    setAutoMsg(text + " Questions you add now go into the test.", "good", true);
    refreshUnitBox();
    if (aiWanted()) aiBuildMixed(text);
  }

  // End-of-unit test with marks from two or three papers: one section per paper, each chosen like a single-paper
  // unit test, opened as a mixed test.
  function buildCustomMixed(sizes, kinds, again) {
    const name = unitName();
    const parts = kinds.map((k) => ({ k, b: bankForKind(k), size: sizes[k] }));
    parts.forEach((p) => { p.pool = unitPoolFor(p.b); });
    const live = parts.filter((p) => p.pool.length), empty = parts.filter((p) => !p.pool.length);
    const thin = live[0] || parts[0];
    const extra = state.staff ? { label: `Write more ${thin.b.label} questions for these topics`, run: () => writeMoreFor(thin.pool, thin.b) } : null;
    if (!live.length) {
      setAutoMsg(`No questions in ${name} match your filters in ${empty.map((p) => p.b.label).join(" or ")}. Try clearing some filters or ticking more topics.`, "bad", false, extra);
      return;
    }
    startRun(again);
    const built = live.map((p) => ({ ...p, r: chooseFor(p.b, p.pool, p.size, false) }));
    const results = built.filter((x) => !x.r.problem);
    built.filter((x) => x.r.problem).forEach((x) => empty.push(x));
    if (!results.length) {
      setAutoMsg(`The questions in ${name} that match have no marks yet (they are still being tagged).`, "bad", false, extra);
      return;
    }
    undoPaper = snapshot();
    unitRun.version++;
    results.forEach((x) => x.r.ids.forEach((id) => unitRun.used.add(`${x.b.key}|${id}`)));
    const letter = String.fromCharCode(64 + unitRun.version);
    const sections = {};
    results.forEach((x) => { sections[x.b.key] = x.r.ids; });
    openMixed(sections, unitTitle(name, letter));

    const secs = mixedSections();
    const text = secs.map((sec) => {
      const x = results.find((y) => y.b.key === sec.bank.key);
      return `Section ${sec.letter}, ${sec.bank.label}: ` + (sec.bank.kind === "mcq"
        ? plural(x.r.count, "question") : `${plural(x.r.marks, "mark")} in ${plural(x.r.count, "question")}`);
    });
    let msg = `Built ${unitRun.version > 1 ? `version ${letter} of ` : ""}a mixed test on ${name}: ${text.join("; ")}.`;
    const notes = [];
    results.forEach((x) => {
      const asked = sizeWord(x.b, x.size);
      if (x.b.kind === "mcq" && x.r.count < x.size) notes.push(`${x.b.label} has only ${plural(x.r.count, "matching question")} on these topics`);
      else if (x.r.over) notes.push(`every ${x.b.label} question on these topics is longer than ${asked}, so it has one of the shortest`);
      else if (x.b.kind !== "mcq" && x.r.marks < x.size) notes.push(x.r.short
        ? `${x.b.label} has only ${plural(x.r.capacity, "matching mark")} on these topics`
        : `${x.b.label}'s questions can't make exactly ${asked}, so it has the closest`);
      if (x.r.reused) notes.push(`${plural(x.r.reused, `${x.b.label} question`)} also appear${x.r.reused === 1 ? "s" : ""} in an earlier version`);
    });
    empty.forEach((p) => notes.push(`${p.b.label} has no matching questions on these topics, so it is left out`));
    if (notes.length) msg += ` Note: ${notes.join("; ")}.`;
    if (state.staff && $("#u-unseen").checked) {
      const n = results.reduce((a, x) => a + (x.r.reserved || 0), 0);
      msg += ` ${n} ${n === 1 ? "is" : "are"} staff-only.`;
    }
    msg += " Questions you add now go into the test.";
    if (unitRun.version > 1) msg += " Undo goes back to the previous version.";
    setAutoMsg(msg, "good", true, notes.length ? extra : null);
    refreshUnitBox();
    if (aiWanted()) aiBuildMixed(msg);
  }

  // Staff: open the question writer on the thinnest ticked section of the topics.
  async function writeMoreFor(pool, bank = state.bank) {
    const counts = new Map([...mapCodes(treeKey, bank.key, unitTicked())].map((c) => [c, 0]));
    pool.forEach((q) => counts.has(q.effSection) && bump(counts, q.effSection));
    const order = [...counts].sort((a, b) => a[1] - b[1]).map(([c]) => c);
    const num = order[0]?.split(".")[0];
    await Staff.open("generate");
    const bankSel = document.getElementById("g-bank");
    if (bankSel && bankSel.value !== bank.key && [...bankSel.options].some((o) => o.value === bank.key)) {
      bankSel.value = bank.key;
      bankSel.dispatchEvent(new Event("change", { bubbles: true }));
      await new Promise((r) => setTimeout(r, 300));
    }
    const sel = document.getElementById("g-section");
    const code = sel && (order.find((c) => [...sel.options].some((o) => o.value === c)) ||
      [...sel.options].find((o) => num && o.value.split(".")[0] === num)?.value);
    if (code) { sel.value = code; sel.dispatchEvent(new Event("change", { bubbles: true })); }
  }

  function wireBuilder() {
    document.querySelectorAll("input[name=p-mode]").forEach((r) => r.addEventListener("change", setMode));
    document.querySelectorAll("input[name=p-kind]").forEach((r) => r.addEventListener("change", () => {
      refreshKinds();
      saveUnitPrefs();
    }));
    $("#u-topics").addEventListener("change", (e) => {
      const t = e.target;
      if (t.dataset.uchap) {
        document.querySelectorAll(`#u-topics [data-usec^="${t.dataset.uchap}."]`).forEach((s) => (s.checked = t.checked));
      }
      syncUnitChapterBoxes();
      refreshUnitBox(); saveUnitPrefs();
    });
    $("#u-topics").addEventListener("click", (e) => {
      if (e.target.matches("summary input")) e.stopPropagation();
    }, true);
    $("#unit-box").addEventListener("change", (e) => {
      if (e.target.id === "u-tier" || e.target.id === "u-unseen") { refreshUnitBox(); saveUnitPrefs(); }
    });
    $("#u-papers").addEventListener("input", () => { refreshUnitBox(); saveUnitPrefs(); });
    // Quick fill: spread a total across the papers (the steppers can be changed afterwards).
    $("#u-mix-fill").addEventListener("click", () => {
      const total = Math.round(+$("#u-mix-total").value);
      if (!(total >= 15)) { setAutoMsg("Type a total of at least 15 marks to fill.", "bad"); return; }
      const split = Timing.balancedSplit(total);
      PAPER_KINDS.forEach((k) => { if (bankForKind(k)) stepEl(k).value = split[k]; });
      setAutoMsg("");
      refreshUnitBox(); saveUnitPrefs();
    });
    $("#auto-build").addEventListener("click", () => buildPaper(true, false));
    $("#u-build").addEventListener("click", () => buildPaper(false, false));
    $("#u-again").addEventListener("click", () => buildPaper(false, true));
  }

  // ------------------------------------------------------------ drawers
  function wireDrawers() {
    const scrim = $("#scrim");
    const open = (id, btn) => {
      $(id).classList.add("open");
      scrim.hidden = false;
      btn?.setAttribute("aria-expanded", "true");
    };
    const closeAll = () => {
      document.querySelectorAll(".panel.open").forEach((p) => p.classList.remove("open"));
      scrim.hidden = true;
      document.querySelectorAll("[aria-expanded]").forEach((b) => b.setAttribute("aria-expanded", "false"));
    };
    $("#open-filters").addEventListener("click", (e) => open("#filters", e.currentTarget));
    $("#open-paper").addEventListener("click", (e) => open(state.review ? "#decisions" : "#paper", e.currentTarget));
    document.querySelectorAll("[data-close]").forEach((b) => b.addEventListener("click", closeAll));
    scrim.addEventListener("click", closeAll);
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeAll(); });
  }

  // ------------------------------------------------------------ start
  function subjectOfBank(key) {
    return state.subjects.find((s) => s.banks.some((b) => b.key === key));
  }

  // The loading screen (the #boot block in index.html) stays up until start-up has finished, with a line saying how far it is.
  const boot = (() => {
    const el = document.getElementById("boot"), t0 = Date.now();
    const note = () => document.getElementById("boot-note");
    return {
      say(text) {
        if (note()) note().textContent = text + (Date.now() - t0 > 12000 ? ". This is taking a while: the connection may be slow." : "");
      },
      hide() {
        if (!el) return;
        el.classList.add("is-done");
        setTimeout(() => el.remove(), 500);
      },
      fail(err) {
        console.error(err);
        if (!el) return;
        el.querySelector("h2").textContent = "Something went wrong";
        el.querySelector(".boot-spin").hidden = true;
        if (note()) note().textContent = "The question bank could not start. Reload the page to try again.";
        el.setAttribute("role", "alert");
      },
    };
  })();

  async function start() {
    wireDrawers();
    wireLanding();
    // A device that remembered the staff password starts in staff mode (so reserved questions load with the rest).
    if (window.Vault?.remembered) {
      try { state.staff = await Vault.resume(); } catch { state.staff = false; }
    }
    if (state.staff || recall("qbank.role") === "students") showLanding(false);
    else showLanding(true);
    // A staff device that remembered the password lands on the staff home, unless a bank was linked to directly.
    if (state.staff && !location.hash.slice(1) && window.Hub && !Hub.skipped()) showHub(true);
    const manifest = (await fetchJSON("data/manifest.json", null)) || DEFAULT_MANIFEST;
    SKILL_LABEL = { ...DEFAULT_MANIFEST.skills, ...(manifest.skills || {}) };
    THEORY_LABEL = { ...DEFAULT_MANIFEST.theory_types, ...(manifest.theory_types || {}) };
    state.subjects = [...manifest.subjects].sort((a, b) =>
      SUBJECT_ORDER.indexOf(a.key) - SUBJECT_ORDER.indexOf(b.key));
    const bankTotal = state.subjects.reduce((n, s) => n + s.banks.length, 0);
    let bankDone = 0;
    for (const s of state.subjects) {
      for (const b of s.banks) {
        boot.say(`Loading the questions: ${bankDone} of ${bankTotal} papers`);
        b.ready = !!(await loadBank(b));
        bankDone++;
      }
    }
    subjectsLoaded();
    wireFilters();
    wireResults();
    wirePaper();
    wirePreview();
    wireAlternatives();
    wireDecisions();
    wireStaff();
    wireAI();
    $("#subject-cards").addEventListener("click", (e) => {
      const card = e.target.closest("[data-subject]");
      if (card && !card.disabled) chooseSubject(card.dataset.subject);
    });
    $("#change-subject").addEventListener("click", () => showSplash(true));
    $("#close-splash").addEventListener("click", () => { if (state.subject) showSplash(false); });

    const hash = LEGACY_HASH[location.hash.slice(1)] || location.hash.slice(1);
    const fromHash = subjectOfBank(hash);
    if (fromHash) await chooseSubject(fromHash.key, hash);
    else if (recall("qbank.subject") || recall("qb0625.bank")) await chooseSubject(recall("qbank.subject") || "physics");
    else showSplash(true);
    $("#close-splash").hidden = !state.subject;
    showMode();
    if (state.staff) Staff.ready().then(updateReviewCount);
    if (window.Vault?.unlocked !== state.staff) staffChanged();     // unlocked while the page was loading
    else aiResume();

    window.addEventListener("hashchange", () => {
      const key = LEGACY_HASH[location.hash.slice(1)] || location.hash.slice(1);
      const subject = subjectOfBank(key);
      if (!subject || key === state.bank?.key) return;
      if (subject !== state.subject) chooseSubject(subject.key, key);
      else switchBank(key);
    });
  }

  start().then(boot.hide, boot.fail);
})();
