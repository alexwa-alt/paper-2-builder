/**
 * Compile a folder of Cambridge past papers into one "super PDF" for the question bank.
 *
 * HOW TO USE (Google Apps Script, https://script.google.com):
 *   1. New project > paste this whole file in > save.
 *   2. Edit the CONFIG block below (folder ID and which paper to compile).
 *   3. Choose the function  compilePapers  in the toolbar > Run. Approve the permissions the first time.
 *   4. The result is saved in the folder CONFIG.outputFolderId (or your My Drive if left blank), named like
 *      "0625_paper6_compiled_part1.pdf". Check View > Logs for a summary and anything skipped.
 *   5. Download it and attach it to the GitHub release "source-pdf" (README: "Adding a subject's PDFs").
 *
 * WHAT IT DOES
 *   - Walks the folder and all its session sub-folders ("2025 June", ...).
 *   - Recognises both file-name styles: 0625_s25_qp_61.pdf  and  "0625 Physics June 2026 Question Paper  63.pdf".
 *   - Keeps only the component you ask for (CONFIG.componentDigit: "6" = Paper 6, "4" = Paper 4, "2" = Paper 2).
 *   - Orders them oldest first; each question paper is followed by its own mark scheme.
 *   - Puts a divider page in front of every file with its ID in plain text, e.g. "0625_s25_qp_61",
 *     so the extraction script can tell where each paper starts and stops.
 *
 * ONE FILE FOR EVERYTHING (Biology, Chemistry, ...): choose  compileAll  instead and fill in CONFIG_ALL below.
 *   - It does every subject and paper in CONFIG_ALL.jobs in one go, and puts a SECTION page in front of each group
 *     ("Chemistry (0620)  /  Paper 4") so you can see where one paper type ends and the next starts.
 *   - Apps Script stops any run after 6 minutes, so compileAll stops itself at about 4, saves what it has, and tells
 *     you to run it again. It remembers what is done (in "script properties"), so just keep pressing Run until the
 *     log says ALL DONE. Run  resetCompileAll  first if you want to start over.
 *   - Output is  all_papers_compiled_part1.pdf, part2, ...  (the files are cut at about CONFIG_ALL.maxPartMB because
 *     Apps Script runs out of memory on one huge PDF). Put all the parts in ONE GitHub release; the ingest scripts
 *     read the section and file divider pages, so it does not matter where a part ends.
 *
 * pdf-lib is a free PDF library. Apps Script cannot merge PDFs by itself, so this file downloads pdf-lib from a CDN
 * (a public file host) each time it runs. If your school network or Google blocks that, the log will say so.
 */

const CONFIG = {
  folderId: "1WnJ02guge-ElaqBovoOxMus9UDS4A3Ay",  // the top folder that holds "2025 June" etc.
  componentDigit: "6",                              // "6" = Paper 6 (practical), "4" = Paper 4, "2" = Paper 2
  subjectCode: "0625",                              // Physics. Files for other subjects are skipped.
  outputFolderId: "",                               // blank = save in My Drive
  maxPartMB: 35,                                    // start a new output file after this much input (memory guard)
  pdfLibUrl: "https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js",
};

/** Settings for compileAll (several subjects and papers into one set of files). */
const CONFIG_ALL = {
  jobs: [
    { subject: "0620", name: "Chemistry", folderId: "1rj6wMFaFGir-CoLTFPU33Jkq-usFkMil" },
    { subject: "0610", name: "Biology",   folderId: "123gHgurqKAtxuiLWXkwt_Vndfmxu7zX2" },
  ],
  // Paper 1 and 3 are the Core versions of Paper 2 and 4 (same layout, easier); 6 is the alternative to practical.
  components: ["1", "2", "3", "4", "6"],
  outputFolderId: "",                // blank = save in My Drive
  outputName: "all_papers_compiled", // -> all_papers_compiled_part1.pdf ...
  maxPartMB: 12,                     // Apps Script has little memory: Biology's picture-heavy files ran out at 35
  stopAfterSeconds: 240,             // leave time to save before Apps Script's 6 minute limit
};
const PAPER_TITLES = {
  "1": "Paper 1 - Multiple choice (Core)",
  "2": "Paper 2 - Multiple choice (Extended)",
  "3": "Paper 3 - Theory (Core)",
  "4": "Paper 4 - Theory (Extended)",
  "6": "Paper 6 - Alternative to practical",
};

const MONTH_TO_SESSION = {
  feb: "m", february: "m", mar: "m", march: "m",
  may: "s", jun: "s", june: "s",
  oct: "w", october: "w", nov: "w", november: "w",
};
const KIND = { "question paper": "qp", "mark scheme": "ms", qp: "qp", ms: "ms" };

async function compilePapers() {
  const PDFLib = loadPdfLib_();
  const files = collectFiles_(DriveApp.getFolderById(CONFIG.folderId));
  const wanted = files.filter(f => f.component[0] === CONFIG.componentDigit);
  wanted.sort(compareFiles_);
  Logger.log("Found %s matching PDFs (of %s recognised for subject %s).",
             String(wanted.length), String(files.length), CONFIG.subjectCode);
  if (!wanted.length) throw new Error("No matching PDFs. Check folderId, subjectCode and componentDigit.");

  const unpaired = findUnpaired_(wanted);
  if (unpaired.length) Logger.log("WARNING: no partner file for: %s", unpaired.join(", "));

  let part = 1, bytesIn = 0, doc = null, added = [];
  for (const f of wanted) {
    // Only start a new part at the start of a question-paper/mark-scheme pair, never in between.
    if (doc && f.kind === "qp" && bytesIn > CONFIG.maxPartMB * 1024 * 1024) {
      await save_(doc, part++, added);
      doc = null; bytesIn = 0; added = [];
    }
    if (!doc) doc = await PDFLib.PDFDocument.create();
    const size = await appendFile_(PDFLib, doc, f);
    if (size) { bytesIn += size; added.push(f.id); }
  }
  if (doc) await save_(doc, part, added);
}

/**
 * Several subjects and papers into one set of files, with a SECTION page before each group. Safe to run again:
 * groups already saved are skipped (see the notes at the top of this file).
 */
async function compileAll() {
  const started = Date.now();
  const props = PropertiesService.getScriptProperties();
  // done: groups (subject + paper) completely saved. partial: files of the group in progress that are already saved.
  const state = Object.assign({ done: [], part: 1, partial: null }, JSON.parse(props.getProperty("compileAll") || "{}"));
  const PDFLib = loadPdfLib_();

  // every group = one subject + one paper type, e.g. Chemistry Paper 4
  const groups = [];
  for (const job of CONFIG_ALL.jobs) {
    const files = collectFiles_(DriveApp.getFolderById(job.folderId), [], job.subject);
    for (const c of CONFIG_ALL.components) {
      const wanted = files.filter(f => f.component[0] === c).sort(compareFiles_);
      const key = `${job.subject}_paper${c}`;
      Logger.log("%s %s: %s PDFs (%s question papers, %s mark schemes)", job.name, PAPER_TITLES[c], String(wanted.length),
                 String(wanted.filter(f => f.kind === "qp").length), String(wanted.filter(f => f.kind === "ms").length));
      const unpaired = findUnpaired_(wanted);
      if (unpaired.length) Logger.log("  WARNING: no partner file for: %s", unpaired.join(", "));
      if (wanted.length) groups.push({ key, job, c, wanted });
    }
  }

  let doc = null, bytesIn = 0, ids = [];
  let cur = null;               // the group being read: {key, saved: ids of its files that are in a saved part or in doc}
  let pendingDone = [];         // groups fully read into doc; they count as done once doc is saved
  const persist = () => props.setProperty("compileAll", JSON.stringify(state));
  const saveNow = async () => {
    if (!doc) return;
    const d = doc;
    doc = null; bytesIn = 0;                          // let the memory go before the (big) save
    await saveAll_(d, state.part++, ids.length);
    ids = [];
    state.done.push(...pendingDone);
    pendingDone = [];
    // files of an unfinished group that are now safely saved (so a restart does not repeat them)
    state.partial = cur && cur.saved.length && state.done.indexOf(cur.key) < 0 ? { key: cur.key, ids: cur.saved.slice() } : null;
    persist();
  };
  const timeUp = () => (Date.now() - started) / 1000 > CONFIG_ALL.stopAfterSeconds;

  for (const g of groups) {
    if (state.done.indexOf(g.key) >= 0) { Logger.log("Already done: %s", g.key); continue; }
    const before = state.partial && state.partial.key === g.key ? state.partial.ids : [];
    const todo = g.wanted.filter(f => before.indexOf(f.id) < 0);
    cur = { key: g.key, saved: before.slice() };
    let section = before.length ? "continued" : "new";    // the section page to print before the next file
    for (const f of todo) {
      // start a new part only before a question paper, so a paper and its mark scheme stay together
      if (doc && f.kind === "qp" && bytesIn > CONFIG_ALL.maxPartMB * 1048576) {
        await saveNow();
        section = "continued";
      }
      if (timeUp()) {
        await saveNow();
        Logger.log("STOPPED EARLY to stay inside Apps Script's time limit. Run compileAll again to carry on.");
        return;
      }
      if (!doc) { doc = await PDFLib.PDFDocument.create(); section = section || "continued"; }
      if (section) { await addSectionPage_(PDFLib, doc, g, section === "continued"); section = null; }
      const n = await appendFile_(PDFLib, doc, f);
      if (n) { bytesIn += n; ids.push(f.id); cur.saved.push(f.id); }
    }
    pendingDone.push(g.key);
    Logger.log("Read %s (%s files)", g.key, String(g.wanted.length));
  }
  await saveNow();
  Logger.log("ALL DONE. Parts saved: %s. Put every all_papers_compiled_part*.pdf in one GitHub release.", String(state.part - 1));
}

/** Forget what compileAll has finished, so the next run starts from the beginning. */
function resetCompileAll() {
  PropertiesService.getScriptProperties().deleteProperty("compileAll");
  Logger.log("compileAll progress cleared.");
}

/** A page that says which subject and paper the next files belong to. The ingest scripts ignore it; people read it. */
async function addSectionPage_(PDFLib, doc, g, continued) {
  const font = await doc.embedFont(PDFLib.StandardFonts.HelveticaBold);
  const page = doc.addPage([595, 842]);
  page.drawText("SECTION", { x: 60, y: 760, size: 14, font });
  page.drawText(`${g.job.name} (${g.job.subject})`, { x: 60, y: 710, size: 30, font });
  page.drawText(PAPER_TITLES[g.c], { x: 60, y: 670, size: 20, font });
  page.drawText(continued ? "(continued from the previous file)"
                           : `${g.wanted.length} files in this section: each question paper, then its mark scheme`,
                { x: 60, y: 640, size: 10, font });
}

async function saveAll_(doc, part, fileCount) {
  const bytes = await doc.save();
  const name = `${CONFIG_ALL.outputName}_part${part}.pdf`;
  const blob = Utilities.newBlob(Utilities.base64Decode(Utilities.base64Encode(bytes)), "application/pdf", name);
  const folder = CONFIG_ALL.outputFolderId ? DriveApp.getFolderById(CONFIG_ALL.outputFolderId) : DriveApp.getRootFolder();
  const out = folder.createFile(blob);
  Logger.log("Saved %s (%s MB, %s source files)\n%s", name, (bytes.length / 1048576).toFixed(1), String(fileCount), out.getUrl());
}

/** Append a divider page and then the file's pages. Returns bytes read, or 0 if the file was skipped. */
async function appendFile_(PDFLib, doc, f) {
  let src;
  try {
    const raw = f.file.getBlob().getBytes();
    const loaded = await quietWarnings_(() => PDFLib.PDFDocument.load(new Uint8Array(raw), { ignoreEncryption: true }));
    src = loaded.result;
    if (loaded.count) Logger.log("Note: %s had %s minor oddities in its PDF structure (ignored).", f.id, String(loaded.count));
    const font = await doc.embedFont(PDFLib.StandardFonts.HelveticaBold);
    const page = doc.addPage([595, 842]);
    page.drawText("SOURCE FILE", { x: 60, y: 760, size: 14, font });
    page.drawText(f.id, { x: 60, y: 720, size: 28, font });
    page.drawText(f.name.slice(0, 80), { x: 60, y: 690, size: 10, font });
    const pages = await doc.copyPages(src, src.getPageIndices());
    pages.forEach(p => doc.addPage(p));
    return raw.length;
  } catch (e) {
    Logger.log("SKIPPED %s (%s): %s", f.id, f.name, e);
    return 0;
  }
}

async function save_(doc, part, ids) {
  const bytes = await doc.save();
  const name = `${CONFIG.subjectCode}_paper${CONFIG.componentDigit}_compiled_part${part}.pdf`;
  // Signed-byte round trip: Utilities wants signed bytes, pdf-lib gives unsigned.
  const blob = Utilities.newBlob(Utilities.base64Decode(Utilities.base64Encode(bytes)), "application/pdf", name);
  const folder = CONFIG.outputFolderId ? DriveApp.getFolderById(CONFIG.outputFolderId) : DriveApp.getRootFolder();
  const out = folder.createFile(blob);
  Logger.log("Saved %s (%s MB, %s source files: %s ... %s)\n%s", name,
             (bytes.length / 1048576).toFixed(1), ids.length, ids[0], ids[ids.length - 1], out.getUrl());
}

/* ---------- finding and naming files ---------- */

function collectFiles_(folder, out, subject) {
  out = out || [];
  subject = subject || CONFIG.subjectCode;
  const files = folder.getFilesByType(MimeType.PDF);
  while (files.hasNext()) {
    const file = files.next();
    const info = parseName_(file.getName());
    if (info && info.subject === subject) out.push(Object.assign({ file, name: file.getName() }, info));
  }
  const subs = folder.getFolders();
  while (subs.hasNext()) collectFiles_(subs.next(), out, subject);
  return out;
}

/** "0625_s25_qp_61.pdf" or "0625 Physics June 2026 Question Paper  63.pdf" -> {subject, session, yy, kind, component, id} */
function parseName_(name) {
  let m = name.match(/^(\d{4})_([msw])(\d{2})_(qp|ms)_(\d{2})\.pdf$/i);
  if (m) return build_(m[1], m[2].toLowerCase(), m[3], m[4].toLowerCase(), m[5]);
  m = name.match(/^(\d{4})\s+.*?\b(feb\w*|mar\w*|may|jun\w*|oct\w*|nov\w*)\s+(\d{4})\s+(question paper|mark scheme)\s+(\d{2})\.pdf$/i);
  if (m) {
    const session = MONTH_TO_SESSION[m[2].toLowerCase()] || MONTH_TO_SESSION[m[2].toLowerCase().slice(0, 3)];
    if (session) return build_(m[1], session, m[3].slice(2), KIND[m[4].toLowerCase()], m[5]);
  }
  return null;   // examiner reports, grade thresholds, anything else
}

function build_(subject, session, yy, kind, component) {
  return { subject, session, yy, kind, component, id: `${subject}_${session}${yy}_${kind}_${component}` };
}

function compareFiles_(a, b) {
  const order = { m: 0, s: 1, w: 2 };
  return (a.yy - b.yy) || (order[a.session] - order[b.session]) ||
         (a.component - b.component) || (a.kind === b.kind ? 0 : a.kind === "qp" ? -1 : 1);
}

function findUnpaired_(files) {
  const have = new Set(files.map(f => f.id));
  return files.filter(f => !have.has(f.id.replace(/_(qp|ms)_/, f.kind === "qp" ? "_ms_" : "_qp_"))).map(f => f.id);
}

/* ---------- loading pdf-lib and waiting for its promises ---------- */

function loadPdfLib_() {
  // pdf-lib pauses now and then while reading big files, using setTimeout, which Apps Script doesn't have.
  // Running the callback straight away is all it needs.
  if (typeof setTimeout === "undefined") {
    globalThis.setTimeout = (fn) => { fn(); return 0; };
  }
  const code = UrlFetchApp.fetch(CONFIG.pdfLibUrl).getContentText();
  // The library attaches itself to the global object when run as a plain function.
  const lib = new Function(code + "\nreturn (typeof PDFLib !== 'undefined') ? PDFLib : this.PDFLib;")();
  if (!lib) throw new Error("Could not load pdf-lib from " + CONFIG.pdfLibUrl);
  return lib;
}

/**
 * pdf-lib warns "Trying to parse invalid object" / "Invalid object ref" about small oddities inside some
 * Cambridge PDFs. They don't stop it reading the file, so they are counted per file instead of filling the log.
 */
function quietWarnings_(fn) {
  const original = console.warn;
  let count = 0;
  console.warn = () => { count++; };
  return fn().finally(() => { console.warn = original; }).then(result => ({ result, count }));
}
