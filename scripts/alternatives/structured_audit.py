"""Phase 1 of the structured-questions plan (PLAN-alternative-structured.md): sort every Paper 4 / Paper 6 question by what
could be rewritten, using the text versions already read by workflow 2c (enriched.json). No AI, no cost.

  A  no figure at all                          -> numbers, context and data can all be rewritten and re-rendered
  B  only figures that code can redraw         -> a graph, a scale reading or a circuit (the AI gives numbers, code draws it)
  C  at least one figure we cannot redraw      -> photographs, drawings, apparatus, formulae: shuffle only

This is an ESTIMATE from the figures' descriptions (key words), so the pilot must confirm it. The report lists question ids only,
never question text.

  python scripts/alternatives_structured_audit.py            # writes pilot-reports/structured-audit.{md,json}
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from common import bank_paths, get_bank, iter_banks, load_config, load_json  # noqa: E402

KINDS = (
    ("circuit", re.compile(r"\bcircuit diagram\b", re.I)),
    ("graph", re.compile(r"\b(line |distance-time |speed-time |blank )?graph\b|\b[xy]-axis\b", re.I)),
    ("scale", re.compile(r"\b(thermometer|measuring cylinder|forcemeter|ruler|micrometer|vernier|burette|meter|balance)\b[^.]{0,60}\bscale\b|\bscale\b[^.]{0,40}\b(labelled|marked|from)\b|\b(ammeter|voltmeter|meter|balance) (shows|reads|reading)", re.I)),
)
REDRAWABLE = {k for k, _ in KINDS}
NOTE = {"A": "no figure", "B": "figures the code can redraw", "C": "has a figure that cannot be redrawn"}


def figure_kind(description):
    """circuit, graph or scale when code can draw it; otherwise "other" (photograph, drawing, apparatus, formula ...)."""
    # a photograph or drawing of apparatus is never redrawable, even if its description mentions a scale
    if re.match(r"\s*(photo|photograph|photomicro|drawing|perspective|black and white|apparatus|side[- ]view|side view|not to scale|full[- ]scale|rectangle)", description, re.I):
        return "other"
    for kind, rx in KINDS:
        if rx.search(description):
            return kind
    return "other"


def classify(record):
    """(class, [figure kinds]) for one enriched question record."""
    kinds = [figure_kind(f.get("description", "")) for f in record.get("figures") or []]
    if not kinds:
        return "A", kinds
    return ("B" if all(k in REDRAWABLE for k in kinds) else "C"), kinds


def has_calculation(record):
    return any(re.search(r"\b(calculate|determine|find the value|state the value)\b", p.get("text", ""), re.I) for p in record.get("parts") or [])


def audit(cfg, banks):
    out = {}
    for bank in banks:
        paths = bank_paths(cfg, bank)
        rec = load_json(paths["data"] / "enriched.json", {})
        classes = {"A": [], "B": [], "C": []}
        calc = {"A": 0, "B": 0, "C": 0}
        kinds = {}
        for qid, r in rec.items():
            if r.get("status") not in (None, "done"):
                continue
            c, ks = classify(r)
            classes[c].append(qid)
            calc[c] += has_calculation(r)
            for k in ks:
                kinds[k] = kinds.get(k, 0) + 1
        out[bank] = {"name": get_bank(cfg, bank)["long"], "classes": classes, "calculation": calc, "figure_kinds": kinds}
    return out


def markdown(res):
    lines = ["# Structured questions: what could be rewritten (estimate)", "",
             "Sorted by the key words in each figure's description, so treat the split between B and C as approximate.", "",
             "| Bank | Questions | A: no figure | B: redrawable | C: shuffle only | with a calculation (A+B) |", "|---|---|---|---|---|---|"]
    tot = [0, 0, 0, 0]
    for bank, r in res.items():
        a, b, c = (len(r["classes"][k]) for k in "ABC")
        calc = r["calculation"]["A"] + r["calculation"]["B"]
        lines.append(f"| {r['name']} ({bank}) | {a + b + c} | {a} | {b} | {c} | {calc} |")
        tot = [tot[0] + a, tot[1] + b, tot[2] + c, tot[3] + calc]
    lines += [f"| **All** | **{sum(tot[:3])}** | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{tot[3]}** |", "",
              "Figure kinds seen: " + ", ".join(f"{k} {n}" for k, n in sorted(
                  {k: sum(r['figure_kinds'].get(k, 0) for r in res.values()) for r in res.values() for k in r["figure_kinds"]}.items())) + ".", ""]
    return "\n".join(lines)


def main():
    cfg = load_config()
    banks = [bid for bid, b in iter_banks(cfg) if b.get("kind") == "structured"]
    res = audit(cfg, banks)
    out = HERE.parent.parent / "pilot-reports"
    out.mkdir(exist_ok=True)
    (out / "structured-audit.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    (out / "structured-audit.md").write_text(markdown(res), encoding="utf-8")
    print(markdown(res))


if __name__ == "__main__":
    main()
