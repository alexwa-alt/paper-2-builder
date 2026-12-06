/* Help popovers: the small round "?" icons beside controls.

   Put one anywhere, in index.html or in HTML written by a script:
     <span class="help" data-help="What this control does.">Topic name</span>
   The text inside the span names the topic for screen readers ("Help: Topic name"); it is not shown.
   A blank line in data-help starts a new paragraph.

   With a mouse, hovering shows the help and clicking keeps it open. On a touch screen, a tap opens it.
   Escape, a click elsewhere or scrolling closes it. Scripts can make an icon with Help.icon(text, topic). */
(() => {
  "use strict";

  const pop = document.createElement("div");
  pop.className = "help-pop";
  pop.id = "help-pop";
  pop.setAttribute("role", "tooltip");
  pop.hidden = true;

  let current = null;   // the icon whose help is showing
  let pinned = false;   // opened by a click or tap (stays until closed), not just by hovering
  let hoverTimer = 0;

  // Icons are made "live" when they first appear: a button role, keyboard focus and an accessible name.
  function prepare(el) {
    if (el.dataset.helpReady) return;
    el.dataset.helpReady = "1";
    const topic = el.textContent.trim();
    el.textContent = "?";
    el.setAttribute("role", "button");
    el.setAttribute("tabindex", "0");
    el.setAttribute("aria-label", topic ? `Help: ${topic}` : "Help");
    el.setAttribute("aria-expanded", "false");
  }
  const prepareAll = (root = document) => root.querySelectorAll(".help:not([data-help-ready])").forEach(prepare);

  function show(el, pin) {
    clearTimeout(hoverTimer);
    if (current && current !== el) hide();
    prepare(el);
    current = el;
    pinned = pin;
    pop.replaceChildren(...String(el.dataset.help || "").split(/\n\s*\n/).map((t) => {
      const p = document.createElement("p");
      p.textContent = t.replace(/\s+/g, " ").trim();
      return p;
    }));
    if (!pop.isConnected) document.body.appendChild(pop);
    pop.hidden = false;
    el.setAttribute("aria-expanded", "true");
    el.setAttribute("aria-describedby", pop.id);
    place(el);
  }

  function hide() {
    clearTimeout(hoverTimer);
    if (current) {
      current.setAttribute("aria-expanded", "false");
      current.removeAttribute("aria-describedby");
    }
    current = null;
    pinned = false;
    pop.hidden = true;
  }

  // Below the icon if there is room, otherwise above; always inside the window.
  function place(el) {
    const r = el.getBoundingClientRect();
    const gap = 8, edge = 8;
    pop.style.left = "0px"; pop.style.top = "0px";
    const w = pop.offsetWidth, h = pop.offsetHeight;
    const vw = document.documentElement.clientWidth, vh = window.innerHeight;
    const left = Math.min(Math.max(edge, r.left + r.width / 2 - w / 2), vw - w - edge);
    const below = r.bottom + gap + h <= vh - edge || r.top - gap - h < edge;
    pop.style.left = `${left}px`;
    pop.style.top = `${below ? r.bottom + gap : r.top - gap - h}px`;
    pop.classList.toggle("above", !below);
    pop.style.setProperty("--arrow-x", `${Math.min(Math.max(12, r.left + r.width / 2 - left), w - 12)}px`);
  }

  // Clicks: preventDefault stops the click also ticking a checkbox or opening a fold-out the icon sits in.
  document.addEventListener("click", (e) => {
    const el = e.target.closest?.(".help");
    if (el) {
      e.preventDefault();
      e.stopPropagation();
      if (current === el && pinned) hide(); else show(el, true);
    } else if (current && !pop.contains(e.target)) hide();
  }, true);

  document.addEventListener("keydown", (e) => {
    const el = e.target.closest?.(".help");
    if (el && (e.key === "Enter" || e.key === " ")) {
      e.preventDefault();
      e.stopPropagation();
      if (current === el) hide(); else show(el, true);
    } else if (e.key === "Escape" && current) {
      e.stopPropagation();          // close only the help, not the staff tools or preview behind it
      const el2 = current;
      hide();
      el2.focus();
    }
  }, true);

  // Hover (mouse only: on touch screens a tap does the work).
  document.addEventListener("pointerover", (e) => {
    if (e.pointerType !== "mouse") return;
    const el = e.target.closest?.(".help");
    if (!el || el === current) { if (el || pop.contains(e.target)) clearTimeout(hoverTimer); return; }
    if (pinned) return;
    clearTimeout(hoverTimer);
    hoverTimer = setTimeout(() => show(el, false), 150);
  });
  document.addEventListener("pointerout", (e) => {
    if (e.pointerType !== "mouse" || pinned) return;
    const from = e.target.closest?.(".help") || (pop.contains(e.target) ? pop : null);
    if (!from) return;
    const to = e.relatedTarget;
    if (to && (to === current || pop.contains(to))) return;
    clearTimeout(hoverTimer);
    hoverTimer = setTimeout(() => { if (!pinned) hide(); }, 200);
  });

  // Keyboard users get the help when the icon has focus, and lose it when focus moves on.
  document.addEventListener("focusin", (e) => {
    const el = e.target.closest?.(".help");
    if (el && el.matches(":focus-visible")) show(el, false);
  });
  document.addEventListener("focusout", (e) => {
    if (e.target === current && !pinned) hide();
  });

  // The icon moves when the page or a panel scrolls: close rather than leave the help floating.
  document.addEventListener("scroll", (e) => { if (current && !pop.contains(e.target)) hide(); }, true);
  window.addEventListener("resize", () => { if (current) hide(); });

  // Icons written later by scripts (filters, staff tools) are prepared as they appear.
  const ready = () => {
    prepareAll();
    new MutationObserver((muts) => {
      for (const m of muts) for (const n of m.addedNodes) {
        if (n.nodeType !== 1) continue;
        if (n.matches(".help")) prepare(n); else prepareAll(n);
      }
    }).observe(document.body, { childList: true, subtree: true });
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ready); else ready();

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  window.Help = {
    icon: (text, topic = "") => `<span class="help" data-help="${esc(text)}">${esc(topic)}</span>`,
    hide,
  };
})();
