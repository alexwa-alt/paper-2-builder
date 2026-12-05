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


def draw(fig_spec, dpi=200):
    """PNG bytes and (w_mm, h_mm) for a graph or grid spec."""
    graph = fig_spec.get("kind") == "graph"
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
