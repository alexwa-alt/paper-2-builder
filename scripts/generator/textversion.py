"""A full text version of an AI-written structured question, in the same shape as the `enriched.json` entries that
scripts/enrich_claude.py makes for past-paper questions (context, tables, figures, parts, mark_scheme, concepts).

Why: the AI paper builder (scripts/aibuild/) reads questions as text. Past-paper questions get their text from
enrich_claude.py reading the page images; AI-written ones already exist as structured data, so this turns that data into
the same shape with no AI call. It is stored on the released (or reserved) entry as `text_version`.
"""


def _num(x):
    x = float(x)
    return str(int(x)) if x == int(x) else f"{x:g}"


def describe_figure(fig, number=1):
    """One sentence or two saying what a drawn figure shows, from the values the code drew it with."""
    kind = fig.get("kind")
    label = f"Fig. {number}"
    if kind == "graph":
        pts = "; ".join(f"({_num(x)}, {_num(y)})" for x, y in fig.get("points") or [])
        line = {"straight": "a straight line through them", "curve": "a smooth curve through them"}.get(fig.get("line"), "no line")
        return label, (f"Graph of {fig.get('y_label') or 'y'} (y-axis, 0 to {_num(fig.get('y_max', 0))}) against "
                       f"{fig.get('x_label') or 'x'} (x-axis, 0 to {_num(fig.get('x_max', 0))}). "
                       f"Points plotted as crosses: {pts or 'none'}; {line}.")
    if kind == "grid":
        return label, (f"Blank graph paper for the student to plot {fig.get('y_label') or 'y'} against "
                       f"{fig.get('x_label') or 'x'} (x-axis 0 to {_num(fig.get('x_max', 0))}, "
                       f"y-axis 0 to {_num(fig.get('y_max', 0))}).")
    if kind == "circuit":
        bits = [f"Circuit diagram with a {fig.get('supply') if fig.get('supply') not in (None, 'none') else 'supply'}"]
        if fig.get("series"):
            bits.append("in series: " + ", ".join(fig["series"]))
        for i, branch in enumerate(fig.get("parallel") or [], 1):
            bits.append(f"parallel branch {i}: " + ", ".join(branch))
        if fig.get("voltmeters"):
            bits.append("voltmeter across: " + ", ".join(fig["voltmeters"]))
        return label, "; ".join(bits) + "."
    if kind == "scale":
        return label, (f"A {str(fig.get('instrument', 'instrument')).replace('_', ' ')} with scale {_num(fig.get('scale_min', 0))} to "
                       f"{_num(fig.get('scale_max', 0))} {fig.get('unit', '')}, numbered every {_num(fig.get('major_step', 0))} with "
                       f"{fig.get('minor_per_major', 0)} small divisions between; it shows a reading of "
                       f"{_num(fig.get('reading', 0))} {fig.get('unit', '')}.").replace("  ", " ")
    return label, "A figure."


def text_version(draft):
    """The draft (a structured question as a dict, see schema.GenStructured) as an enriched.json-shaped dict."""
    tables = []
    if draft.get("table"):
        tables.append({"label": "Table 1", "rows": [[str(c) for c in row] for row in draft["table"]]})
    figures = []
    for i, fig in enumerate(draft.get("figures") or [], 1):
        label, text = describe_figure(fig, i)
        figures.append({"label": label, "description": text})
    parts, scheme = [], []
    for p in draft.get("parts") or []:
        marks = int(p.get("marks") or 0)
        parts.append({"label": p["label"], "marks": marks, "text": str(p["text"]).strip()})
        scheme.append({"label": p["label"], "marks": marks, "points": [str(m).strip() for m in p.get("mark_points") or []]})
    summary = str(draft.get("summary") or "").strip()
    return {"context": str(draft.get("context") or "").strip(), "tables": tables, "figures": figures, "parts": parts,
            "mark_scheme": scheme, "concepts": [summary] if summary else []}
