"""Verify plotted geometry in data coordinates, independently of the labels."""

import math
import runpy
from pathlib import Path

import numpy as np
import pytest
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.patches import Polygon

folder = Path(__file__).parent
figures = runpy.run_path(str(folder.parents[1] / "visualizations" / folder.name / "vector_figures.py"))


def check_layout(fig):
    canvas = FigureCanvasAgg(fig)
    canvas.draw()
    ax = fig.axes[0]
    bounds = ax.get_tightbbox(canvas.get_renderer())
    assert fig.bbox.contains(*bounds.min) and fig.bbox.contains(*bounds.max)
    origin, right, up = ax.transData.transform([(0, 0), (1, 0), (0, 1)])
    assert np.linalg.norm(right - origin) == pytest.approx(np.linalg.norm(up - origin))
    return ax


def test_triangle():
    ax = check_layout(figures["triangle"]())
    np.testing.assert_allclose(ax.lines[0].get_xydata(), [(0, 0), (3, 0), (3, 4)])
    tip = ax.patches[0].get_xy()[3]
    np.testing.assert_allclose(tip, (3, 4))
    assert np.linalg.norm(tip) == pytest.approx(5)


@pytest.mark.parametrize("degrees", figures["ANGLES"])
def test_angle_preset(degrees):
    ax = check_layout(figures["turn"](degrees))
    assert ax.get_xlim() == ax.get_ylim() == (-1.22, 1.22)
    a, b = [p.get_xy()[3] for p in ax.patches if isinstance(p, Polygon)]
    np.testing.assert_allclose(a, [.6, .8])
    np.testing.assert_allclose(ax.lines[0].get_xydata(), [a, b], atol=1e-14)
    assert np.linalg.norm(b) == pytest.approx(1)
    theta = math.radians(degrees)
    assert a @ b == pytest.approx(math.cos(theta))
    assert a[0]*b[1] - a[1]*b[0] == pytest.approx(-math.sin(theta))
    assert np.linalg.norm(b - a)**2 == pytest.approx(2 - 2 * (a @ b))
