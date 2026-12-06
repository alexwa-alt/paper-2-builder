/* 0625 question bank - browsing, filtering and paper building. */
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
        { key: "biology-p4", label: "Paper 4", long: "Theory (Extended)", kind: "structured", focus: "theory", minutes_per_mark: 1, data: "data/biology/p4" },
        { key: "biology-p6", label: "Paper 6", long: "Alternative to practical", kind: "structured", data: "data/biology/p6" }] },
      { key: "chemistry", name: "Chemistry", code: "0620", syllabus: "data/chemistry/syllabus.json", banks: [
        { key: "chemistry-p2", label: "Paper 2", long: "Multiple choice", kind: "mcq", data: "data/chemistry/p2" },
        { key: "chemistry-p4", label: "Paper 4", long: "Theory (Extended)", kind: "structured", focus: "theory", minutes_per_mark: 1, data: "data/chemistry/p4" },
        { key: "chemistry-p6", label: "Paper 6", long: "Alternative to practical", kind: "structured", data: "data/chemistry/p6" }] },
      { key: "physics", name: "Physics", code: "0625", syllabus: "data/syllabus.json", banks: [
        { key: "physics-p2", label: "Paper 2", long: "Multiple choice", kind: "mcq", data: "data" },
        { key: "physics-p4", label: "Paper 4", long: "Theory (Extended)", kind: "structured", focus: "theory", minutes_per_mark: 1, data: "data/physics/p4" },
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

  const SESSION_LABEL = { m: "Feb/Mar", s: "May/Jun", w: "Oct/Nov", ai: "AI-written" };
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
  };
  const isMCQ = () => state.bank.kind === "mcq";
  const isTheory = () => state.bank.focus === "theory";
  const kindLabels = () => (isMCQ() ? TYPE_LABEL : isTheory() ? THEORY_LABEL : SKILL_LABEL);

  function emptyFilters() {
    return { text: "", sections: new Set(), levels: new Set(), sessions: new Set(),
             types: new Set(), diffs: new Set(), yearFrom: 0, yearTo: 9999,
             subpoint: "", hidePaper: false };
  }

  // ------------------------------------------------------------ storage
  const store = {
    load() {
      try { return JSON.parse(localStorage.getItem(storeKey())) || {}; } catch { return {}; }
    },
    save() {
      try {
        localStorage.setItem(storeKey(), JSON.stringify({
          ids: state.paper, title: $("#p-title").value, cover: $("#p-cover").checked,
          key: $("#p-key").checked, refs: $("#p-refs").checked, time: $("#p-time").value,
        }));
      } catch { /* storage unavailable: the paper just won't persist */ }
    },
  };
  function storeKey() { return LEGACY_STORE[state.bank.key] || `qbank.paper.${state.bank.key}.v1`; }
  function remember(key, value) { try { localStorage.setItem(key, value); } catch { /* ignore */ } }
  function recall(key) { try { return localStorage.getItem(key); } catch { return null; } }

  async function fetchJSON(url, fallback) {
    try {
      const r = await fetch(url, { cache: "no-cache" });
      return r.ok ? await r.json() : fallback;
    } catch { return fallback; }
  }

  // ------------------------------------------------------------ data
  async function loadBank(bank) {
    if (state.cache[bank.key]) return state.cache[bank.key];
    const [qdata, tags, gen] = await Promise.all([
      fetchJSON(`${bank.data}/questions.json`, null),
      fetchJSON(`${bank.data}/tags.json`, {}),
      fetchJSON(`${bank.data}/generated.json`, null),
    ]);
    if (!qdata) return null;
    addGenerated(qdata, tags, gen);
    if (!qdata.questions?.length) return null;   // an AI-only bank stays "coming soon" until a question is approved

    const repeatsOf = new Map();
    for (const q of qdata.questions) {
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
  function addGenerated(qdata, tags, gen) {
    const live = (gen?.questions || []).filter((q) => q.status === "live");
    const last = qdata.questions.reduce((m, q) => Math.max(m, q.refs?.[0]?.sn || 0), 0);
    live.forEach((g, i) => {
      const year = +String(g.approved || g.created || "").slice(0, 4) || new Date().getFullYear();
      tags[g.id] = g.tag;
      const q = {
        id: g.id, chapter: g.chapter, section: g.section, levels: g.levels || [], answer: g.answer ?? null,
        generated: true, explanation: g.explanation || "",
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

  function showSplash(show) {
    $("#splash").hidden = !show;
    document.body.classList.toggle("splash-open", show);
    if (show) renderSplash();
  }

  async function chooseSubject(key, bankKey) {
    const subject = state.subjects.find((s) => s.key === key && s.banks.some((b) => b.ready));
    if (!subject) { showSplash(true); return; }
    state.subject = subject;
    state.objectives = await loadSyllabus(subject);
    state.available = subject.banks.filter((b) => b.ready);
    $("#change-subject").textContent = subject.name;
    remember("qbank.subject", subject.key);
    showSplash(false);
    await switchBank(bankKey || recall(`qbank.bank.${subject.key}`) || state.available[0].key);
  }

  // ------------------------------------------------------------ bank switching
  function renderBankTabs() {
    $("#banks").innerHTML = state.available.length < 2 ? "" : state.available.map((b) =>
      `<button data-bank="${b.key}" aria-pressed="${b === state.bank}" title="${esc(b.long)}">${esc(b.label)}<span class="only-wide">: ${esc(b.long)}</span></button>`).join("");
  }

  async function switchBank(key) {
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

    const saved = store.load();
    state.paper = (saved.ids || []).filter((id) => state.byId.has(id));
    const subj = state.subject.name;
    $("#p-title").value = saved.title ||
      (isMCQ() ? `${subj} practice paper` : isTheory() ? `${subj} theory paper` : `${subj} practical paper`);
    $("#p-cover").checked = !!saved.cover;
    $("#p-key").checked = saved.key !== undefined ? saved.key : true;
    $("#p-refs").checked = !!saved.refs;
    $("#p-time").value = saved.time || "";

    $("#f-levels-wrap").hidden = !isMCQ();
    $("#f-types-legend").textContent = isMCQ() || isTheory() ? "Question type" : "Practical skills";
    $("#show-answers-label").textContent = isMCQ() ? "Show answers" : "Show mark schemes";
    $("#p-key-label").textContent = isMCQ() ? "Answer key on the last page" : "Mark schemes at the end";
    document.title = `${state.subject.name} ${bank.label} question bank`;

    const total = state.questions.length;
    const tagged = state.questions.filter((q) => q.tag).length;
    $("#progress").textContent = (state.available.length < 2 ? `${bank.label}: ${bank.long}. ` : "") + (tagged >= total
      ? `${total.toLocaleString()} question${total === 1 ? "" : "s"}, all tagged`
      : `${total.toLocaleString()} questions, ${tagged.toLocaleString()} tagged so far`);

    renderBankTabs();
    showAutoFormat();
    buildFilters();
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
    const opts = years.map((y) => `<option value="${y}">${y}</option>`).join("");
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
    $("#reset-filters").addEventListener("click", () => {
      document.querySelectorAll("#filters input[type=checkbox]").forEach((b) => { b.checked = false; b.indeterminate = false; });
      $("#f-text").value = "";
      $("#f-year-from").value = state.yearMin;
      $("#f-year-to").value = state.yearMax;
      readFilters();
      fillSubpoints();
      update();
    });
  }

  // ------------------------------------------------------------ matching
  function matches(q) {
    const f = state.f;
    if (f.sections.size && !f.sections.has(q.effSection)) return false;
    if (isMCQ() && f.levels.size && !q.allLevels.some((l) => f.levels.has(l))) return false;
    if (f.sessions.size && !q.sessions.some((s) => f.sessions.has(s))) return false;
    if (!q.years.some((y) => y >= f.yearFrom && y <= f.yearTo)) return false;
    if (f.types.size && !q.kinds.some((k) => f.types.has(k))) return false;
    if (f.diffs.size && !(q.tag && f.diffs.has(String(q.tag.difficulty)))) return false;
    if (f.subpoint && !(q.tag && q.tag.subpoints.includes(f.subpoint))) return false;
    if (f.hidePaper && state.paper.includes(q.id)) return false;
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
  function refText(r) { return r.session === "ai" ? "AI-written question" : `${r.paper} Q${r.q}`; }

  function imgTag(p, alt) {
    return `<img src="${esc(p.image)}" alt="${esc(alt)}" loading="lazy"
      width="${Math.round(p.w_mm * 10)}" height="${Math.round(p.h_mm * 10)}" style="--w:${p.w_mm}">`;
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
    const refs = q.allRefs;
    const moved = q.effSection !== q.section
      ? `<span class="moved" title="Filed under ${esc(q.section)} in the book">moved from ${esc(q.section)}</span>` : "";
    const head = [
      `<span class="slip-sec">${esc(q.effSection)} ${esc(state.sectionTitle[q.effSection] || "")}</span>`,
      moved,
      `<span class="slip-refs" title="${esc(refs.map(refText).join("\n"))}">${esc(refText(refs[0]))}${refs.length > 1 ? ` and ${refs.length - 1} more` : ""}</span>`,
    ];
    if (isMCQ()) {
      head.push(`<span class="slip-refs">${q.allLevels.map((l) => (l === "core" ? "Core" : "Extended")).join(" + ")}</span>`);
    } else {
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

    const actions = [];
    if (!isMCQ() && q.pages.length > 1) {
      actions.push(`<button data-expand="${q.id}">${expanded ? "Show first page only" : `Show all ${q.pages.length} pages`}</button>`);
    }
    if (!isMCQ()) {
      actions.push(`<button data-ms="${q.id}">${showMS ? "Hide mark scheme" : "Mark scheme"}</button>`);
    }
    actions.push(`<button class="add-btn" data-toggle="${q.id}">${inPaper ? `Remove (question ${pos + 1})` : "Add to paper"}</button>`);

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
  }

  function render() {
    const list = state.filtered;
    const n = list.length;
    $("#result-count").textContent = `${n.toLocaleString()} question${n === 1 ? "" : "s"}`;
    $("#list").innerHTML = n
      ? list.slice(0, state.limit).map(slipHTML).join("")
      : `<div class="empty"><p>No questions match these filters.</p><p>Try clearing a filter on the left.</p></div>`;
    $("#more").hidden = n <= state.limit;
    $("#more").textContent = `Show more (${(n - state.limit).toLocaleString()} left)`;

    const f = state.f;
    const usesTags = f.types.size || f.diffs.size || f.subpoint;
    const untagged = state.questions.length - state.questions.filter((q) => q.tag).length;
    const note = $("#tag-note");
    note.hidden = !(usesTags && untagged > 0);
    note.textContent = `${isMCQ() || isTheory() ? "Type" : "Skill"}, difficulty and learning-objective filters only include tagged questions. ${untagged.toLocaleString()} are still waiting to be tagged.`;
  }

  function rerenderSlip(id) {
    const el = document.querySelector(`.slip[data-id="${CSS.escape(id)}"]`);
    if (el) el.outerHTML = slipHTML(state.byId.get(id));
  }

  function wireResults() {
    $("#list").addEventListener("click", (e) => {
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
  }

  function paperQuestions() { return state.paper.map((id) => state.byId.get(id)); }

  function renderPaper() {
    const ids = state.paper;
    const qs = paperQuestions();
    $("#paper-count").textContent = ids.length;
    $("#paper-count-top").textContent = ids.length;
    $("#paper-empty").hidden = ids.length > 0;
    $("#download").disabled = ids.length === 0;
    $("#preview-paper").disabled = ids.length === 0;
    $("#clear-paper").disabled = ids.length === 0;
    $("#paper-list").innerHTML = ids.map((id, i) => {
      const q = state.byId.get(id);
      const sec = `${q.effSection} ${state.sectionTitle[q.effSection] || ""}`;
      return `<li>
        <span class="ref" title="${esc(sec)}">${esc(refText(q.refs[0]))}<small>${esc(sec)}</small></span>
        <button data-move="-1" data-i="${i}" aria-label="Move up" ${i === 0 ? "disabled" : ""}>↑</button>
        <button data-move="1" data-i="${i}" aria-label="Move down" ${i === ids.length - 1 ? "disabled" : ""}>↓</button>
        <button data-remove="${i}" aria-label="Remove">✕</button>
      </li>`;
    }).join("");
    const auto = PaperPDF.suggestMinutes(qs, state.bank.kind, state.bank.minutes_per_mark);
    const mins = +$("#p-time").value || auto;
    $("#p-time").placeholder = `auto (${auto})`;
    $("#p-time-wrap").hidden = !$("#p-cover").checked;
    const marks = PaperPDF.totalMarks(qs, state.bank.kind);
    const parts = [];
    if (ids.length) {
      parts.push(`${ids.length} question${ids.length === 1 ? "" : "s"}`);
      const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
      if (marks) parts.push(plural(marks, "mark"));
      parts.push(`about ${plural(PaperPDF.estimatePages(qs, state.bank.kind), "page")} of questions`);
      if ($("#p-cover").checked) parts.push(`${mins} minutes`);
    }
    $("#p-summary").textContent = parts.length ? parts.join(", ") + "." : "";
    if (!$("#preview").hidden) renderPreview();
  }

  // ------------------------------------------------------------ preview
  function renderPreview() {
    const qs = paperQuestions();
    $("#preview-title").textContent = $("#p-title").value.trim() || "Your paper";
    $("#preview-summary").textContent = $("#p-summary").textContent;
    $("#preview-download").disabled = qs.length === 0;
    if (!qs.length) {
      $("#preview-list").innerHTML = `<div class="empty"><p>Your paper is empty.</p><p>Close this preview and add some questions.</p></div>`;
      return;
    }
    $("#preview-list").innerHTML = qs.map((q, i) => {
      const meta = [
        `${q.effSection} ${state.sectionTitle[q.effSection] || ""}`,
        refText(q.refs[0]),
        ...(q.tag?.marks ? [`${q.tag.marks} marks`] : []),
        ...(isMCQ() ? [`Answer ${q.answer || "?"}`] : []),
      ];
      return `<section class="preview-q" data-id="${q.id}">
        <div class="preview-q-head">
          <span class="preview-num">${i + 1}</span>
          <span class="preview-meta">${meta.map((m) => `<span>${esc(m)}</span>`).join("")}</span>
          <span class="preview-q-actions">
            <button data-pmove="-1" data-i="${i}" aria-label="Move question ${i + 1} up" ${i === 0 ? "disabled" : ""}>↑</button>
            <button data-pmove="1" data-i="${i}" aria-label="Move question ${i + 1} down" ${i === qs.length - 1 ? "disabled" : ""}>↓</button>
            <button data-premove="${i}">Remove</button>
          </span>
        </div>
        <div class="preview-pages">${q.pages.map((p, k) => imgTag(p, `Question ${i + 1}, page ${k + 1}`)).join("")}</div>
      </section>`;
    }).join("");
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
    $("#preview-list").addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      if (b.dataset.premove !== undefined) state.paper.splice(+b.dataset.premove, 1);
      if (b.dataset.pmove) {
        const i = +b.dataset.i, j = i + +b.dataset.pmove;
        [state.paper[i], state.paper[j]] = [state.paper[j], state.paper[i]];
      }
      paperChanged();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !$("#preview").hidden) closePreview();
    });
  }

  function wirePaper() {
    $("#paper-list").addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      if (b.dataset.remove !== undefined) state.paper.splice(+b.dataset.remove, 1);
      if (b.dataset.move) {
        const i = +b.dataset.i, j = i + +b.dataset.move;
        [state.paper[i], state.paper[j]] = [state.paper[j], state.paper[i]];
      }
      paperChanged();
    });
    ["#p-title", "#p-cover", "#p-key", "#p-refs", "#p-time"].forEach((s) =>
      $(s).addEventListener("input", () => { store.save(); renderPaper(); }));
    $("#clear-paper").addEventListener("click", () => {
      if (confirm("Remove all questions from your paper?")) { state.paper = []; paperChanged(); }
    });
    $("#download").addEventListener("click", (e) => downloadPaper(e.currentTarget));
    $("#auto-build").addEventListener("click", autoBuild);
  }

  async function downloadPaper(btn) {
    btn.disabled = true;
    btn.textContent = "Building PDF…";
    try {
      const qs = paperQuestions();
      await PaperPDF.build(qs, {
        kind: state.bank.kind, paperName: state.bank.long,
        subject: state.subject.key, subjectName: state.subject.name, code: state.subject.code,
        title: $("#p-title").value.trim() || "Physics practice paper",
        cover: $("#p-cover").checked,
        key: $("#p-key").checked,
        refs: $("#p-refs").checked,
        minutes: +$("#p-time").value ||
          PaperPDF.suggestMinutes(qs, state.bank.kind, state.bank.minutes_per_mark),
      });
    } catch (err) {
      console.error(err);
      alert("The PDF couldn't be built: " + err.message);
    } finally {
      btn.disabled = false;
      btn.textContent = "Download PDF";
    }
  }

  // ------------------------------------------------------------ auto-build
  // Builds a full paper in the shape of a real Cambridge IGCSE (Extended) paper from the questions that match
  // the current filters, spreading it across the syllabus. It replaces the paper, with an Undo.
  //   Paper 2: 40 one-mark questions (45 minutes). Each topic gets a share in proportion to how often it comes up
  //            in the filtered bank (so roughly as often as in real papers), and at least one question each.
  //   Paper 4: questions adding up to 80 marks (1 hour 15 minutes), each from a different topic where possible.
  //   Paper 6: questions adding up to 40 marks (1 hour), varying the topics and the practical skills.
  const AUTO_FORMATS = {
    mcq: { count: 40, minutes: 45, summary: "40 questions · 45 minutes",
           hint: "40 questions spread across every topic, roughly as often as each topic comes up in past papers." },
    theory: { marks: 80, minutes: 75, summary: "80 marks · 1 hour 15 minutes",
              hint: "Questions adding up to 80 marks, each from a different topic where possible." },
    practical: { marks: 40, minutes: 60, summary: "40 marks · 1 hour",
                 hint: "Questions adding up to 40 marks, with a mix of topics and practical skills." },
  };
  const autoFormat = () => AUTO_FORMATS[isMCQ() ? "mcq" : isTheory() ? "theory" : "practical"];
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

  // Book order, as in a real paper: by section in syllabus order, then by place in the book.
  function bookOrder(qs) {
    const secIndex = new Map(state.sections.map((s, i) => [s.code, i]));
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
    return { ids: bookOrder(chosen).map((q) => q.id) };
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
    return { ids: bookOrder(pick.chosen).map((q) => q.id), marks: pick.marks,
             poolTopics: new Set(pool.map(topicOf)).size };
  }

  function setAutoMsg(text, kind, undo) {
    const m = $("#auto-msg");
    m.className = "msg" + (kind ? " " + kind : "");
    m.textContent = text;
    if (undo) {
      const b = document.createElement("button");
      b.type = "button"; b.className = "link"; b.textContent = "Undo";
      b.addEventListener("click", () => {
        state.paper = undoPaper.filter((id) => state.byId.has(id));
        undoPaper = null; setAutoMsg(""); paperChanged();
      });
      m.append(" ", b);
    }
  }

  function autoBuild() {
    const fmt = autoFormat();
    const pool = state.questions.filter((q) => {   // the current filters, but not "hide questions in my paper"
      const hide = state.f.hidePaper;
      state.f.hidePaper = false;
      const ok = matches(q);
      state.f.hidePaper = hide;
      return ok;
    });
    const result = isMCQ() ? chooseMCQ(pool, fmt) : chooseStructured(pool, fmt);
    if (result.problem) {
      const filtered = pool.length < state.questions.length;
      setAutoMsg(`Can't build a full paper: ${result.problem}. ` + (filtered
        ? "Try clearing some filters." : "This bank doesn't have enough questions yet."), "bad");
      return;
    }
    undoPaper = state.paper.slice();
    state.paper = result.ids;
    $("#p-time").value = fmt.minutes;               // the real paper's time, for the cover page
    paperChanged();
    const qs = paperQuestions();
    const topics = new Set(qs.map(topicOf)).size;
    let text = isMCQ()
      ? `Built a ${qs.length}-question paper covering ${topics} topic${topics === 1 ? "" : "s"}.`
      : `Built ${/^(8|11|18)/.test(String(result.marks)) ? "an" : "a"} ${result.marks}-mark paper: ` +
        `${qs.length} questions from ${topics} topic${topics === 1 ? "" : "s"}.`;
    if (!isMCQ() && result.marks !== fmt.marks) {
      text += ` The filtered questions can't make exactly ${fmt.marks} marks, so this is the closest.`;
    } else if (!isMCQ() && topics < Math.min(qs.length, result.poolTopics)) {
      text += " Some topics appear twice: the filtered questions are too few to avoid it.";
    }
    setAutoMsg(text, "good", undoPaper.length > 0);
  }

  function showAutoFormat() {
    const fmt = autoFormat();
    $("#auto-summary").textContent = `${fmt.summary}. ${fmt.hint} Ticked filters still apply.`;
    setAutoMsg("");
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
    $("#open-paper").addEventListener("click", (e) => open("#paper", e.currentTarget));
    document.querySelectorAll("[data-close]").forEach((b) => b.addEventListener("click", closeAll));
    scrim.addEventListener("click", closeAll);
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeAll(); });
  }

  // ------------------------------------------------------------ start
  function subjectOfBank(key) {
    return state.subjects.find((s) => s.banks.some((b) => b.key === key));
  }

  async function start() {
    wireDrawers();
    const manifest = (await fetchJSON("data/manifest.json", null)) || DEFAULT_MANIFEST;
    SKILL_LABEL = { ...DEFAULT_MANIFEST.skills, ...(manifest.skills || {}) };
    THEORY_LABEL = { ...DEFAULT_MANIFEST.theory_types, ...(manifest.theory_types || {}) };
    state.subjects = [...manifest.subjects].sort((a, b) =>
      SUBJECT_ORDER.indexOf(a.key) - SUBJECT_ORDER.indexOf(b.key));
    for (const s of state.subjects) {
      for (const b of s.banks) b.ready = !!(await loadBank(b));
    }
    wireFilters();
    wireResults();
    wirePaper();
    wirePreview();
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

    window.addEventListener("hashchange", () => {
      const key = LEGACY_HASH[location.hash.slice(1)] || location.hash.slice(1);
      const subject = subjectOfBank(key);
      if (!subject || key === state.bank?.key) return;
      if (subject !== state.subject) chooseSubject(subject.key, key);
      else switchBank(key);
    });
  }

  start();
})();
