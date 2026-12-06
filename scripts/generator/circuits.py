"""Circuit diagrams drawn by code (schemdraw, IEC symbols as IGCSE uses) from a draft's figure spec:

    {"kind": "circuit", "supply": "cell" | "battery" | "dc" | "ac",
     "series": ["switch", "resistor R1", "ammeter A1"],          # the main loop, after the supply
     "parallel": [["lamp L1"], ["resistor R2", "ammeter A2"]],   # branches between two junctions ([] if none)
     "voltmeters": ["R1"]}                                       # components a voltmeter is connected across

Layout (fixed, like most exam circuits): supply on the left, series components along the top, parallel branches
as columns on the right, the return wire along the bottom."""
import io
import re

import matplotlib

matplotlib.use("Agg")
import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

UNIT = 2.2           # schemdraw units per component slot
COMPONENTS = {       # token -> element maker
    "resistor": lambda: elm.ResistorIEC(),
    "variable resistor": lambda: elm.ResistorVarIEC(),
    "rheostat": lambda: elm.ResistorVarIEC(),
    "thermistor": lambda: elm.Thermistor(),
    "ldr": lambda: elm.PhotoresistorIEC(),
    "lamp": lambda: elm.Lamp2(),
    "ammeter": lambda: elm.MeterA(),
    "voltmeter": lambda: elm.MeterV(),
    "switch": lambda: elm.Switch(),
    "diode": lambda: elm.Diode(),
    "led": lambda: elm.LED(),
    "fuse": lambda: elm.FuseIEC(),
    "motor": lambda: elm.Motor(),
    "heater": lambda: elm.ResistorIEC(),
    "cell": lambda: elm.BatteryCell(),
}
SUPPLIES = {"cell": lambda: elm.BatteryCell(), "battery": lambda: elm.Battery(),
            "dc": lambda: elm.Battery(), "ac": lambda: elm.SourceSin()}
TOKEN = re.compile(r"^\s*(variable resistor|[a-zA-Z]+)\s*(.*)$")


def parse(token):
    """'resistor R1' -> ('resistor', 'R1'); 'LDR' -> ('ldr', ''). Raises ValueError for an unknown component."""
    m = TOKEN.match(str(token or ""))
    if not m:
        raise ValueError(f"unknown component {token!r}")
    kind, label = m.group(1).lower(), m.group(2).strip()
    if kind not in COMPONENTS:
        raise ValueError(f"unknown component {token!r}")
    return kind, label


def problems(spec):
    """Reasons a circuit spec can't be drawn (empty = fine)."""
    errs = []
    if spec.get("supply") not in SUPPLIES:
        errs.append("the circuit's supply must be cell, battery, dc or ac")
    labels, count = set(), 0
    for token in list(spec.get("series") or []) + [t for b in spec.get("parallel") or [] for t in b]:
        try:
            kind, label = parse(token)
        except ValueError:
            errs.append(f"unknown circuit component '{token}' (use: {', '.join(COMPONENTS)})")
            continue
        count += 1
        if label:
            labels.add(label)
    if count < 1:
        errs.append("a circuit needs at least one component besides the supply")
    if any(len(b) == 0 for b in spec.get("parallel") or []):
        errs.append("a parallel branch is empty")
    if len(spec.get("parallel") or []) == 1:
        errs.append("a parallel block needs at least two branches (put a single branch in series)")
    for v in spec.get("voltmeters") or []:
        if v not in labels:
            errs.append(f"the voltmeter is across '{v}', which is not a labelled component in the circuit")
    if len(spec.get("series") or []) > 5 or len(spec.get("parallel") or []) > 4 \
            or any(len(b) > 3 for b in spec.get("parallel") or []):
        errs.append("keep the circuit small: at most 5 series components, 4 branches of up to 3 components")
    return errs


def _part(kind, label):
    e = COMPONENTS[kind]()
    if label:
        e = e.label(label, fontsize=11)
    return e


def _voltmeter(d, comp, vertical):
    """A voltmeter connected across comp, drawn beside it."""
    a, b = comp.start, comp.end
    off = (1.4, 0) if vertical else (0, 1.4)
    p, q = (a[0] + off[0], a[1] + off[1]), (b[0] + off[0], b[1] + off[1])
    d.add(elm.Dot().at(a))
    d.add(elm.Dot().at(b))
    d.add(elm.Line().endpoints(a, p))
    d.add(elm.MeterV().endpoints(p, q))
    d.add(elm.Line().endpoints(q, b))


def draw_circuit(spec):
    """schemdraw.Drawing for a circuit spec (call problems() first)."""
    series = [parse(t) for t in spec.get("series") or []]
    branches = [[parse(t) for t in b] for b in spec.get("parallel") or []]
    across = set(spec.get("voltmeters") or [])
    d = schemdraw.Drawing(show=False)
    d.config(unit=UNIT, fontsize=11, lw=1.3)
    rows = max([len(b) for b in branches] + [1])
    height = max(UNIT * rows, UNIT) + (0.8 if branches else 0)
    start = (0, 0)
    sup = SUPPLIES[spec["supply"]]().endpoints(start, (0, height))
    d.add(sup.reverse() if spec["supply"] in ("cell", "battery", "dc") else sup)
    x = 0.0
    pos = (0, height)
    for kind, label in series:
        e = _part(kind, label).endpoints(pos, (x + UNIT, height))
        d.add(e)
        if label in across:
            _voltmeter(d, e, vertical=False)
        x += UNIT
        pos = (x, height)
    if not branches:
        right = x + UNIT * (0.6 if series else 1.5)
        d.add(elm.Line().endpoints(pos, (right, height)))
        d.add(elm.Line().endpoints((right, height), (right, 0)))
        d.add(elm.Line().endpoints((right, 0), start))
        return d
    # parallel block: a junction, a top rail across the branch columns, each column downwards, a bottom rail
    x0 = x + UNIT * 0.6
    gap = UNIT * 1.2
    cols = [x0 + i * gap for i in range(len(branches))]
    d.add(elm.Line().endpoints(pos, (cols[-1], height)))
    d.add(elm.Line().endpoints((cols[-1], 0), start))
    for i, (cx, branch) in enumerate(zip(cols, branches)):
        if i < len(branches) - 1:
            d.add(elm.Dot().at((cx, height)))
            d.add(elm.Dot().at((cx, 0)))
        y = height
        step = height / len(branch)
        for kind, label in branch:
            e = _part(kind, label).endpoints((cx, y), (cx, y - step))
            d.add(e)
            if label in across:
                _voltmeter(d, e, vertical=True)
            y -= step
    return d


def render(spec, fmt="png", dpi=200):
    """PNG bytes and their natural size (w_mm, h_mm); with fmt="svg", the SVG text and None."""
    d = draw_circuit(spec)
    if fmt == "svg":
        data = d.get_imagedata("svg")
        return (data.decode() if isinstance(data, bytes) else data), None
    fig = d.draw(show=False).fig
    out = io.BytesIO()
    fig.savefig(out, format="png", dpi=dpi, facecolor="white", bbox_inches="tight", pad_inches=0.05)
    import matplotlib.pyplot as plt
    plt.close(fig)
    from PIL import Image
    img = Image.open(io.BytesIO(out.getvalue()))
    return out.getvalue(), (round(img.width / dpi * 25.4, 1), round(img.height / dpi * 25.4, 1))
