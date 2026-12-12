"""Graphs and blank graph grids drawn in the style of Cambridge Paper 6 (black on white, 2 mm squares with
thicker lines every 1 cm), from the numbers in a draft's figure spec (schema.Figure). Never an AI picture."""
import io
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

MM = 1 / 25.4                     # inches per mm
GRID_W_MM, GRID_H_MM = 140, 100   # the plotting area: 70 x 50 small squares
FINE, BOLD = 0.25, 0.6            # line widths (points) of 2 mm and 1 cm lines


def nice_step(span, squares):
    """The smallest 1, 2, 2.5 or 5 x 10^k per 1 cm square that fits span into squares."""
    raw = span / squares
    k = 10 ** math.floor(math.log10(raw)) if raw > 0 else 1
    for m in (1, 2, 2.5, 5, 10):
        if m * k >= raw - 1e-12:
            return m * k
    return 10 * k


def label(v):
    return f"{v:g}"


MAX_W_MM = {"circuit": 120, "scale": 100, "keep": 140}      # widest these are printed (the page layout scales them down)
MAX_H_MM = {"circuit": 85, "scale": 80, "keep": 100}        # tallest these are printed


def draw(fig_spec, dpi=200):
    """PNG bytes and (w_mm, h_mm) for any figure spec: graph, grid, circuit or scale, or a kept original picture (kind "keep")."""
    if fig_spec.get("kind") == "keep":
        from pathlib import Path
        data = (Path(__file__).resolve().parent.parent.parent / fig_spec["image"]).read_bytes()
        return data, (float(fig_spec.get("w_mm") or 100), float(fig_spec.get("h_mm") or 70))
    if fig_spec.get("kind") == "circuit":
        import circuits
        return circuits.render(fig_spec, dpi=dpi)
    if fig_spec.get("kind") == "scale":
        return draw_scale(fig_spec, dpi=dpi)
    return draw_graph(fig_spec, dpi)


def preview_svg(fig_spec):
    """SVG text of a circuit or scale, for the staff draft preview (graphs are previewed in the browser)."""
    if fig_spec.get("kind") == "circuit":
        import circuits
        return circuits.render(fig_spec, fmt="svg")[0]
    if fig_spec.get("kind") == "scale":
        return draw_scale(fig_spec, fmt="svg")[0]
    return ""


def problems(fig_spec):
    """Reasons a circuit or scale spec can't be drawn (graphs and grids are checked in checks.py)."""
    if fig_spec.get("kind") == "keep":
        from pathlib import Path
        return [] if (Path(__file__).resolve().parent.parent.parent / (fig_spec.get("image") or "x")).is_file() else ["the kept picture is missing"]
    if fig_spec.get("kind") == "circuit":
        import circuits
        return circuits.problems(fig_spec)
    if fig_spec.get("kind") == "scale":
        return scale_problems(fig_spec)
    return []


def draw_graph(fig_spec, dpi=200):
    """PNG bytes and (w_mm, h_mm) for a graph or grid spec."""
    # A grid is blank graph paper, unless its spec gives axis labels and a scale (a question whose printed axes the student only
    # plots on): then it is drawn with its labelled, numbered axes.
    graph = fig_spec.get("kind") == "graph" or bool(
        fig_spec.get("kind") == "grid" and (fig_spec.get("x_label") or "").strip() and (fig_spec.get("y_label") or "").strip()
        and (fig_spec.get("x_max") or 0) > 0 and (fig_spec.get("y_max") or 0) > 0)
    left, bottom, right, top = (18, 14, 4, 4) if graph else (2, 2, 2, 2)     # margins in mm for axis labels
    w, h = GRID_W_MM + left + right, GRID_H_MM + bottom + top
    fig = plt.figure(figsize=(w * MM, h * MM), dpi=dpi)
    ax = fig.add_axes([left / w, bottom / h, GRID_W_MM / w, GRID_H_MM / h])
    nx, ny = GRID_W_MM // 10, GRID_H_MM // 10
    if graph:
        sx = nice_step(float(fig_spec.get("x_max") or 1), nx)
        sy = nice_step(float(fig_spec.get("y_max") or 1), ny)
    else:
        sx = sy = 1
    ax.set_xlim(0, nx * sx)
    ax.set_ylim(0, ny * sy)
    for i in range(nx * 5 + 1):
        ax.axvline(i * sx / 5, color="black", lw=BOLD if i % 5 == 0 else FINE, zorder=1)
    for j in range(ny * 5 + 1):
        ax.axhline(j * sy / 5, color="black", lw=BOLD if j % 5 == 0 else FINE, zorder=1)
    for s in ax.spines.values():
        s.set_linewidth(BOLD)
    if graph:
        ax.set_xticks([i * sx for i in range(nx + 1)], [label(i * sx) for i in range(nx + 1)], fontsize=7)
        ax.set_yticks([j * sy for j in range(ny + 1)], [label(j * sy) for j in range(ny + 1)], fontsize=7)
        ax.tick_params(length=2, width=BOLD, pad=1.5)
        ax.set_xlabel(fig_spec.get("x_label") or "", fontsize=8, labelpad=2)
        ax.set_ylabel(fig_spec.get("y_label") or "", fontsize=8, labelpad=3)
        pts = sorted((p[0], p[1]) for p in fig_spec.get("points") or [] if len(p) == 2)
        if pts:
            xs, ys = zip(*pts)
            ax.plot(xs, ys, "x", color="black", ms=5, mew=0.9, zorder=3)
            line = fig_spec.get("line")
            if line == "straight" and len(pts) >= 2:
                from checks import fit_line
                m, c, _ = fit_line(pts)
                x0, x1 = 0, max(xs) * 1.05
                # stop where the line leaves the grid
                ax.plot([x0, x1], [c + m * x0, c + m * x1], color="black", lw=0.9, zorder=2, clip_on=True)
            elif line == "curve" and len(pts) >= 3:
                import numpy as np
                deg = min(3, len(pts) - 1)
                poly = np.polyfit(xs, ys, deg)
                xx = np.linspace(min(xs), max(xs), 200)
                ax.plot(xx, np.polyval(poly, xx), color="black", lw=0.9, zorder=2)
    else:
        ax.set_xticks([])
        ax.set_yticks([])
    out = io.BytesIO()
    fig.savefig(out, format="png", dpi=dpi, facecolor="white")
    plt.close(fig)
    return out.getvalue(), (w, h)


# ---------------------------------------------------------------- instrument scales
INSTRUMENTS = ("ruler", "thermometer", "measuring_cylinder", "burette", "gas_syringe", "ammeter", "voltmeter",
               "newton_meter")
DIAL_SYMBOL = {"ammeter": "A", "voltmeter": "V", "newton_meter": "N"}


def scale_values(spec):
    lo, hi = float(spec["scale_min"]), float(spec["scale_max"])
    major = float(spec["major_step"])
    minor = major / max(1, int(spec.get("minor_per_major") or 1))
    return lo, hi, major, minor


def scale_problems(spec):
    """Reasons a scale spec can't be drawn or read (empty = fine)."""
    if spec.get("instrument") not in INSTRUMENTS:
        return [f"the scale's instrument must be one of {', '.join(INSTRUMENTS)}"]
    try:
        lo, hi, major, minor = scale_values(spec)
        reading = float(spec["reading"])
    except (KeyError, TypeError, ValueError):
        return ["give scale_min, scale_max, major_step, minor_per_major and reading as numbers"]
    errs = []
    if not hi > lo or major <= 0:
        errs.append("the scale needs scale_max above scale_min and a positive major_step")
        return errs
    n = (hi - lo) / major
    if abs(n - round(n)) > 1e-6 or not 2 <= round(n) <= 20:
        errs.append("major_step must divide the scale into 2 to 20 equal parts")
    if not lo <= reading <= hi:
        errs.append("the reading must lie on the scale")
    half = minor / 2
    if abs((reading - lo) / half - round((reading - lo) / half)) > 1e-6:
        errs.append("the reading must be on a division or halfway between two (what a student can read)")
    return errs


def _ticks(lo, hi, minor):
    n = int(round((hi - lo) / minor))
    return [lo + i * minor for i in range(n + 1)]


def _is_major(v, lo, major):
    k = (v - lo) / major
    return abs(k - round(k)) < 1e-6


def draw_scale(spec, dpi=200, fmt="png"):
    """PNG bytes (or SVG text with fmt="svg") and (w_mm, h_mm) of an instrument showing its reading."""
    lo, hi, major, minor = scale_values(spec)
    reading = float(spec["reading"])
    kind = spec["instrument"]
    unit = spec.get("unit") or ""
    if kind in DIAL_SYMBOL:
        w, h = 90, 62
    elif kind == "ruler":
        w, h = 150, 32
    elif kind == "gas_syringe":
        w, h = 150, 30
    else:
        w, h = 46, 120
    fig = plt.figure(figsize=(w * MM, h * MM), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ticks = _ticks(lo, hi, minor)
    if kind in DIAL_SYMBOL:
        ax.set_xlim(-1.25, 1.25)
        ax.set_ylim(-0.35, 1.38)
        ax.set_aspect("equal")
        a0, a1 = math.radians(150), math.radians(30)

        def ang(v):
            return a0 + (a1 - a0) * (v - lo) / (hi - lo)
        th = [a0 + (a1 - a0) * i / 200 for i in range(201)]
        ax.plot([math.cos(t) for t in th], [math.sin(t) for t in th], color="black", lw=0.9)
        for v in ticks:
            t, big = ang(v), _is_major(v, lo, major)
            r0 = 0.86 if big else 0.92
            ax.plot([r0 * math.cos(t), math.cos(t)], [r0 * math.sin(t), math.sin(t)], color="black",
                    lw=0.9 if big else 0.5)
            if big:
                ax.text(1.13 * math.cos(t), 1.13 * math.sin(t), label(round(v, 6)), ha="center", va="center",
                        fontsize=7)
        t = ang(reading)
        ax.plot([0, 0.95 * math.cos(t)], [0, 0.95 * math.sin(t)], color="black", lw=1.2)
        ax.add_patch(plt.Circle((0, 0), 0.05, color="black"))
        ax.text(0, 0.38, DIAL_SYMBOL[kind], ha="center", va="center", fontsize=12)
        ax.add_patch(plt.Rectangle((-1.2, -0.3), 2.4, 1.65, fill=False, lw=0.9))
    elif kind == "ruler":
        ax.set_xlim(-0.06, 1.06)
        ax.set_ylim(-0.15, 1.15)

        def X(v):
            return (v - lo) / (hi - lo)
        ax.add_patch(plt.Rectangle((-0.04, 0), 1.08, 0.55, fill=False, lw=0.9))
        for v in ticks:
            big = _is_major(v, lo, major)
            ax.plot([X(v), X(v)], [0.55, 0.55 - (0.22 if big else 0.11)], color="black", lw=0.7 if big else 0.4)
            if big:
                ax.text(X(v), 0.18, label(round(v, 6)), ha="center", va="center", fontsize=7)
        ax.text(1.02, 0.08, unit, ha="right", va="center", fontsize=7)
        # the object being measured, from the zero mark to the reading
        ax.add_patch(plt.Rectangle((X(lo), 0.62), X(reading) - X(lo), 0.28, facecolor="0.85", edgecolor="black",
                                   lw=0.8))
    elif kind == "gas_syringe":
        ax.set_xlim(-0.08, 1.3)
        ax.set_ylim(0.22, 1.02)

        def X(v):
            return (v - lo) / (hi - lo)
        ax.add_patch(plt.Rectangle((-0.02, 0.3), 1.06, 0.4, fill=False, lw=0.9))           # barrel
        ax.plot([-0.07, -0.02], [0.47, 0.47], color="black", lw=0.9)                        # nozzle
        ax.plot([-0.07, -0.02], [0.53, 0.53], color="black", lw=0.9)
        for v in ticks:
            big = _is_major(v, lo, major)
            ax.plot([X(v), X(v)], [0.7, 0.7 - (0.12 if big else 0.06)], color="black", lw=0.7 if big else 0.4)
            if big:
                ax.text(X(v), 0.82, label(round(v, 6)), ha="center", va="center", fontsize=7)
        ax.text(1.04, 0.95, unit, ha="right", va="center", fontsize=7)
        x = X(reading)                                                                      # plunger
        ax.add_patch(plt.Rectangle((x, 0.32), 0.025, 0.36, facecolor="0.55", edgecolor="black", lw=0.6))
        ax.add_patch(plt.Rectangle((x + 0.025, 0.46), 1.2 - x, 0.08, facecolor="0.85", edgecolor="black", lw=0.6))
        ax.add_patch(plt.Rectangle((1.22, 0.3), 0.03, 0.4, facecolor="0.55", edgecolor="black", lw=0.6))
    else:
        ax.set_xlim(0, 1)
        ax.set_ylim(-0.03, 1.04)

        def Y(v):
            f = (v - lo) / (hi - lo)
            return 0.08 + 0.84 * (1 - f if kind == "burette" else f)   # a burette's numbers go down the tube
        if kind == "thermometer":
            from matplotlib.patches import Ellipse
            ax.add_patch(plt.Rectangle((0.22, 0.05), 0.12, 0.93, fill=False, lw=0.9))
            # a round bulb: the axes are stretched (46 x 120 mm), so the ellipse is drawn squashed to look round
            ax.add_patch(Ellipse((0.28, 0.035), 0.2, 0.2 * w / h, facecolor="0.6", edgecolor="black", lw=0.9))
            ax.add_patch(plt.Rectangle((0.255, 0.04), 0.05, Y(reading) - 0.04, facecolor="0.6", lw=0))
            x_tick = 0.34
        else:      # measuring cylinder or burette with liquid to the reading (bottom of the meniscus)
            x0, wd = (0.12, 0.5) if kind == "measuring_cylinder" else (0.3, 0.3)
            ax.add_patch(plt.Rectangle((x0, 0.02), wd, 0.96, fill=False, lw=0.9))
            y = Y(reading)
            ax.add_patch(plt.Rectangle((x0, 0.02), wd, y - 0.02 + 0.012, facecolor="0.88", lw=0))
            xs = [x0 + wd * i / 40 for i in range(41)]
            ax.plot(xs, [y + 0.012 * (2 * (x - x0 - wd / 2) / wd) ** 2 for x in xs], color="black", lw=0.8)
            x_tick = x0 + wd
        for v in ticks:
            big = _is_major(v, lo, major)
            ln = 0.12 if big else 0.06
            x0 = x_tick - ln if kind != "thermometer" else x_tick
            x1 = x_tick if kind != "thermometer" else x_tick + ln
            ax.plot([x0, x1], [Y(v), Y(v)], color="black", lw=0.7 if big else 0.4)
            if big:
                ax.text(x_tick + 0.16 if kind == "thermometer" else x_tick + 0.04, Y(v), label(round(v, 6)),
                        ha="left", va="center", fontsize=7)
        ax.text(0.95, 0.99, unit, ha="right", va="top", fontsize=7)
    out = io.BytesIO()
    fig.savefig(out, format=fmt, dpi=dpi, facecolor="white")
    plt.close(fig)
    return (out.getvalue().decode() if fmt == "svg" else out.getvalue()), (w, h)
