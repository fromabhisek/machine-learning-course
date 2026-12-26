"""Run python linear_maps.py to rebuild the area comparison beside this file."""

from pathlib import Path

import numpy as np
from matplotlib import rc_context
from matplotlib.figure import Figure


def area_comparison():
    fig = Figure(figsize=(10, 4.3), facecolor="white")
    fig.subplots_adjust(left=.07, right=.99, bottom=.19, top=.82, wspace=.19)
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
    maps = [np.eye(2), np.array([[1, 1], [1, 3]]), np.ones((2, 2))]
    for ax, matrix, title in zip(fig.subplots(1, 3), maps,
                                 ["Identity", "Distinct columns", "Identical columns"]):
        points = square @ matrix.T
        x, y = points.T
        ax.set_aspect("equal")
        ax.set(xlim=(-.35, 2.65), ylim=(-.4, 4.52), xticks=[0, 1, 2],
               yticks=range(5), xlabel="First coordinate")
        ax.set_axisbelow(True)
        ax.grid(color="#d9e2eb")
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, labelsize=11)
        ax.set_title(f"{title}\nArea = {abs(np.linalg.det(matrix)):.0f}", fontsize=13)
        ax.fill(x, y, facecolor="#cce5f4", edgecolor="#145887", linewidth=2)
        ax.scatter(x, y, color="#145887", zorder=3, s=35)
        ax.annotate("sum", (x[2], y[2]), xytext=(0, 8), textcoords="offset points",
                    ha="center", fontsize=11)
        if title == "Identical columns":
            ax.annotate("both columns", (1, 1), xytext=(8, -12),
                        textcoords="offset points", fontsize=10)
    fig.axes[0].set_ylabel("Second coordinate")
    return fig


if __name__ == "__main__":
    path = Path(__file__).with_name("area-comparison.svg")
    with rc_context({"svg.hashsalt": "linear-maps-area"}):
        area_comparison().savefig(path, metadata={"Date": None, "Title": "Area under three linear maps"})
    path.write_text("".join(line.rstrip() + "\n" for line in path.read_text().splitlines()))
