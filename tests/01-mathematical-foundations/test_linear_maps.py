"""Verify Chapter 02 code, the three system outcomes and the area diagram."""

from fractions import Fraction
from pathlib import Path
import re
import runpy

from matplotlib.backends.backend_agg import FigureCanvasAgg
import numpy as np
import pytest

MODULE = Path(__file__).parent.name
ROOT = Path(__file__).parents[2]


@pytest.fixture(scope="module")
def chapter():
    path = ROOT / "textbook" / MODULE / "02-linear-maps-and-systems.md"
    scope = {}
    blocks = re.findall(r"^```python\n(.*?)^```", path.read_text(), re.M | re.S)
    for block in blocks:
        exec(compile(block, str(path), "exec"), scope)
    return scope


@pytest.mark.parametrize("rows, target, expected", [
    ([[0, 2], [1, 1]], [4, 5], "unique"),
    ([[0, 2], [1, 1], [2, 2]], [4, 5, 10], "unique"),
    ([[0, 2], [1, 1], [2, 2]], [4, 5, 11], "none"),
    ([[1, 2], [2, 4]], [5, 10], "many"),
    ([[1, 2], [2, 4]], [5, 11], "none"),
    ([[0, 0, 1]], [2], "many"),
    ([[0, 0]], [0], "many"),
    ([[0, 0]], [1], "none"),
    ([[2]], [1], "unique"),
])
def test_systems(chapter, rows, target, expected):
    reduced, pivots, outcome = chapter["reduce_system"](rows, target)
    assert outcome == expected
    assert len(pivots) == np.linalg.matrix_rank(rows)
    if outcome != "none":
        weights = [0] * len(rows[0])
        for row, j in zip(reduced, pivots):
            weights[j] = row[-1]
        assert chapter["apply_rows"](rows, weights) == target
        if outcome == "unique" and len(rows) == len(weights):
            np.testing.assert_allclose(np.array(weights, float), np.linalg.solve(rows, target))


@pytest.mark.parametrize("rows, target", [([], []), ([[]], [0]), ([[1]], []), ([[1], [2, 3]], [1, 2])])
def test_bad_dimensions(chapter, rows, target):
    with pytest.raises(ValueError):
        chapter["reduce_system"](rows, target)


def test_exact_sensitivity(chapter):
    delta = Fraction(1, 10**6)
    rows = [[1, 1], [1, 1+delta]]
    for error, expected in [(0, [3, 0]), (10*delta, [-7, 10])]:
        reduced, _, status = chapter["reduce_system"](rows, [3, 3+error])
        assert status == "unique"
        assert [row[-1] for row in reduced] == expected
    assert chapter["det2"](rows) == delta


def test_extend_null_basis(chapter):
    rows = np.array([[1, 2, 0], [2, 4, 1], [3, 6, 1]])
    _, pivots, status = chapter["reduce_system"](rows.tolist(), [0]*3)
    assert pivots == [0, 2] and status == "many"
    basis = np.array([[-2, 1, 0], [1, 0, 0], [0, 0, 1]]).T
    assert np.linalg.matrix_rank(basis) == 3
    images = rows @ basis
    assert not images[:, 0].any()
    assert np.linalg.matrix_rank(images[:, 1:]) == 2


def test_area_geometry():
    source = ROOT / "visualizations" / MODULE / "linear_maps.py"
    fig = runpy.run_path(str(source))["area_comparison"]()
    canvas = FigureCanvasAgg(fig)
    canvas.draw()
    assert len(fig.axes) == 3
    for ax, area, tip in zip(fig.axes, [1, 2, 0], [[1, 1], [2, 4], [2, 2]]):
        points = ax.patches[0].get_xy()
        np.testing.assert_array_equal(points[2], tip)
        np.testing.assert_array_equal(points[1] + points[3], tip)
        assert np.isclose(abs(np.linalg.det(points[[1, 3]])), area)
        assert ax.get_aspect() == 1
        bounds = ax.get_tightbbox(canvas.get_renderer())
        assert fig.bbox.contains(*bounds.min) and fig.bbox.contains(*bounds.max)
