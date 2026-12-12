// Loads the site's browser scripts (paper.js, word.js) in Node, with just enough of a browser around them:
// jsPDF and docx from tests/node_modules, a fetch that serves a small PNG for every image, and FileReader.
import { createRequire } from "node:module";
import { readFileSync, existsSync } from "node:fs";
import vm from "node:vm";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const HERE = dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);

// A real 8x4 greyscale PNG (so jsPDF and Word can read its size).
export const PNG = Buffer.from(
  "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAECAAAAAA7dGRGAAAAD0lEQVR4nGNgGAWjYBQAAAQAAAEFoEpNAAAAAElFTkSuQmCC", "base64");

// realImages: serve the question pictures from the site folder (when they exist) instead of the tiny sample PNG.
export function makeWindow({ siteDir = join(HERE, "..", "site"), files = ["paper.js"], docx = false, jspdfSrc = null, realImages = false } = {}) {
  const { jsPDF } = jspdfSrc ? { jsPDF: require(jspdfSrc).jsPDF } : require("jspdf");
  const fetched = [];
  const window = { jspdf: { jsPDF } };
  if (docx) window.docx = require("docx");
  const sandbox = {
    window, console, Date, Math, JSON, Promise, Uint8Array, ArrayBuffer, Blob, URL, setTimeout, atob, btoa,
    crypto: globalThis.crypto, TextEncoder,
    document: { createElement: () => ({}) },
    fetch: async (url) => {
      fetched.push(url);
      const file = join(siteDir, url);
      const bytes = realImages && existsSync(file) ? readFileSync(file) : PNG;
      return new Response(bytes, { headers: { "content-type": "image/png" } });
    },
    FileReader: class {
      readAsDataURL(blob) {
        blob.arrayBuffer().then((buf) => {
          this.result = `data:image/png;base64,${Buffer.from(buf).toString("base64")}`;
          this.onload();
        });
      }
    },
  };
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  for (const f of files) {
    const src = typeof f === "string" ? readFileSync(f.includes("/") ? f : join(siteDir, f), "utf8") : f.src;
    vm.runInContext(src, sandbox, { filename: typeof f === "string" ? f : "inline" });
  }
  return { window, fetched };
}

const img = (n, w = 120, h = 40) => ({ image: `images/t/${n}.png`, w_mm: w, h_mm: h });
export function sampleQuestions(kind, count) {
  return Array.from({ length: count }, (_, i) => ({
    id: `${kind}-${i + 1}`,
    pages: kind === "mcq" ? [img(`m${i}`, 120, 30 + (i % 3) * 20)] : [img(`s${i}a`, 160, 150), ...(i % 2 ? [img(`s${i}b`, 160, 100)] : [])],
    ms: kind === "mcq" ? [] : [img(`ms${i}`, 150, 40)],
    ms_status: "ok",
    answer: kind === "mcq" ? "ABCD"[i % 4] : null,
    tag: kind === "mcq" ? null : { marks: 4 + (i % 3) },
    refs: [{ paper: `0625_w22_qp_${kind === "mcq" ? 22 : 42}`, q: i + 1 }],
    generated: false,
  }));
}
