"""Run with Python and Matplotlib to regenerate projection.svg beside this file."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def render():
    p = np.array([2., 1.])
    y = np.array([1., 3.])
    q = 2 * p
    assert (p - y) @ (q - p) == 0
    assert [(v @ v) for v in (p - y, q - p, q - y)] == [5, 5, 10]
    blue, rust, ink = "#155990", "#a53813", "#162c3e"
    fig, ax = plt.subplots(figsize=(7.2, 5), layout="constrained")
    ax.set(xlim=(-.2, 4.9), ylim=(-.2, 3.45), aspect="equal",
           xlabel="First coordinate (unitless)", ylabel="Second coordinate (unitless)",
           xticks=range(5), yticks=range(4))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(alpha=.18)
    ax.plot(*np.array([-.1*p, 2.45*p]).T, color=blue, lw=1.4)
    ax.plot(*np.array([y, q]).T, color=ink, ls="--")
    for a, b, color in [(y, p, rust), (p, q, blue)]:
        ax.annotate("", xy=b, xytext=a,
                    arrowprops=dict(arrowstyle="-|>", lw=2.6, color=color,
                                    mutation_scale=17, shrinkB=3))
    u, v = .1 * (y - p), .1 * (q - p)
    ax.plot(*np.array([p+u, p+u+v, p+v]).T, color=ink)
    ax.scatter(*np.array([p, y, q]).T, color=ink, zorder=4)
    for x, h, label, color in [
        (.48, 3.14, "target y (1, 3)", ink), (1.86, .72, "nearest p (2, 1)", ink),
        (3.58, 1.66, "q (4, 2)", ink), (.12, 1.84, r"$\|p-y\|^2=5$", rust),
        (2.67, 1.02, r"$\|q-p\|^2=5$", blue),
        (2.48, 2.78, r"$\|q-y\|^2=10$", ink), (.12, .62, "span of p", blue)
    ]:
        ax.text(x, h, label, color=color, fontsize=12)
    path = Path(__file__).with_suffix(".svg")
    fig.savefig(path, metadata={"Date": None, "Title": "Squared distances to a line"})
    plt.close(fig)
    path.write_text("".join(line.rstrip() + "\n" for line in path.read_text().splitlines()))


if __name__ == "__main__":
    with plt.rc_context({"svg.hashsalt": "projection", "font.family": "DejaVu Sans"}):
        render()
