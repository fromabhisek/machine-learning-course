"""Rebuild the SVG and compatibility PNG with python vector_figures.py. No random inputs."""

import math
from pathlib import Path

from matplotlib import rc_context
from matplotlib.figure import Figure
from matplotlib.patches import Arc, Circle, Polygon

BLUE, RED, INK = "#125c9c", "#aa390e", "#192f43"
ANGLES = (0, math.degrees(math.acos(24 / 25)), 45, 90, 135, 180)


def plane(limits, ticks, xlabel, ylabel):
    fig = Figure(figsize=(6.2, 6.2), dpi=110, facecolor="white")
    ax = fig.add_axes([0.15, 0.13, 0.79, 0.79], aspect="equal")
    ax.set(xlim=limits, ylim=limits, xticks=ticks, yticks=ticks)
    ax.set_xlabel(xlabel, fontsize=12, color=INK, labelpad=8)
    ax.set_ylabel(ylabel, fontsize=12, color=INK, labelpad=7)
    ax.tick_params(colors=INK, labelsize=11, length=0)
    ax.set_axisbelow(True)
    ax.grid(color="#d8e0e7", lw=0.8)
    ax.spines[:].set_visible(False)
    return fig, ax


def arrow(ax, x, y, color, width):
    # A polygon in data coordinates keeps the tip at the exact endpoint.
    r = math.hypot(x, y)
    u, v = x / r, y / r
    points = [(d*u - w*v, d*v + w*u) for d, w in
              [(0, -width), (.88*r, -width), (.88*r, -3*width), (r, 0),
               (.88*r, 3*width), (.88*r, width), (0, width)]]
    ax.add_patch(Polygon(points, color=color, lw=0, zorder=3))


def triangle():
    fig, ax = plane((-.45, 4.55), range(5),
                    "Short prompts (percentage points)", "Long prompts (percentage points)")
    ax.set_title("System A · Two changes, one displacement", color=INK, size=15, pad=12)
    ax.plot([0, 3, 3], [0, 0, 4], color=RED, lw=2.5)
    ax.plot([2.78, 2.78, 3], [0, .22, .22], color=RED)
    arrow(ax, 3, 4, BLUE, .028)
    ax.text(1.5, -.27, "3", ha="center", color=RED, size=14)
    ax.text(3.15, 2, "4", va="center", color=RED, size=14)
    ax.text(1.3, 2.2, "Length = 5", rotation=math.degrees(math.atan2(4, 3)),
            ha="center", va="center", color=BLUE, size=14)
    ax.text(3.08, 4.05, "A (3, 4)", color=INK, size=13)
    ax.text(-.1, -.25, "O", ha="right", color=INK, size=12)
    return fig


def turn(degrees):
    """Rotate the unit direction of A clockwise. Both axes are dimensionless."""
    theta = math.radians(degrees)
    start = math.atan2(4, 3)
    x, y = math.cos(start-theta), math.sin(start-theta)
    cosine = .6*x + .8*y
    separation = math.hypot(x-.6, y-.8)
    fig, ax = plane((-1.22, 1.22), [-1, -.5, 0, .5, 1],
                    "Short component (unitless)", "Long component (unitless)")
    ax.set_title(f"Turn {degrees:.2f}°   ·   Cosine {cosine:.2f}   ·   Distance {separation:.2f}",
                 color=INK, size=13, pad=12)
    ax.add_patch(Circle((0, 0), 1, fill=False, color="#8496a7", lw=1.2))
    # At 180 degrees the chord is the diameter. Keep its dashes visible.
    ax.plot([.6, x], [.8, y], "--", color=INK, lw=1.6, label="Tip distance", zorder=4)
    if degrees:
        ax.add_patch(Arc((0, 0), .52, .52, theta1=math.degrees(start)-degrees,
                         theta2=math.degrees(start), lw=1.8, color=INK))
    arrow(ax, .6, .8, BLUE, .013)
    arrow(ax, x, y, RED, .007 if not degrees else .013)
    for color, label in [(BLUE, "A (fixed)"), (RED, "Candidate")]:
        ax.plot([], [], color=color, lw=3, label=label)
    ax.legend(loc="upper left", fontsize=10, frameon=False, borderaxespad=0)
    return fig


if __name__ == "__main__":
    target = Path(__file__).with_name("vector-length.svg")
    # Stable element IDs and no timestamp keep repeated SVG exports identical.
    with rc_context({"svg.hashsalt": "chapter-01-vector-length"}):
        fig = triangle()
        fig.savefig(target, metadata={"Date": None, "Title": "System A — vector length"})
        # Matplotlib leaves trailing spaces in multiline path coordinates.
        lines = target.read_text(encoding="utf-8").splitlines()
        target.write_text("".join(line.rstrip() + "\n" for line in lines), encoding="utf-8")
        fig.savefig(target.with_suffix(".png"), dpi=160)
