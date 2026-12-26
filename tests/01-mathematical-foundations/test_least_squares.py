"""Checks for Chapter 03 and the normal-equations portion of Lab A."""

from pathlib import Path
from runpy import run_path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
normal_fit = run_path(str(
    ROOT / "implementations/01-mathematical-foundations/least_squares.py"
))["normal_fit"]


@pytest.mark.parametrize("feature, scores, coefficients, residual", [
    ([-1, 0, 1], [1, 1, 7], [3, 3], [-1, 2, -1]),
    ([0, 1, 2], [2, 2, 5], [1.5, 1.5], [-.5, 1, -.5]),
    ([4, 5, 6], [1, 1, 7], [-12, 3], [-1, 2, -1]),
    ([0, 1, 2], [3, 5, 7], [3, 2], [0, 0, 0]),
])
def test_hand_fits(feature, scores, coefficients, residual):
    X = np.column_stack((np.ones(3), feature))
    w = normal_fit(X, scores)
    np.testing.assert_allclose(w, coefficients, rtol=0, atol=1e-12)
    np.testing.assert_allclose(X @ w - scores, residual, rtol=0, atol=1e-12)


def test_noisy_tall_fit_and_cost_certificate():
    rng = np.random.default_rng(310)
    X = rng.normal(size=(50, 4))
    y = X @ [0., -1., 2., 3.] + rng.normal(scale=.1, size=50)
    w = np.array(normal_fit(X, y))
    reference, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
    assert rank == 4 and np.linalg.cond(X) < 5
    # Allow for summation and elimination on this small well-conditioned design.
    np.testing.assert_allclose(w, reference, rtol=1e-12, atol=1e-12)
    r = X @ w - y
    np.testing.assert_allclose(X.T @ r, 0, atol=1e-12)
    h = rng.normal(size=4)
    new = X @ (w + h) - y
    np.testing.assert_allclose(new @ new, r @ r + (X @ h) @ (X @ h), rtol=1e-12)


@pytest.mark.parametrize("X, y, message", [
    ([1, 2], [1, 2], "matrix"),
    ([[1]], [[2]], "vector"),
    ([], [], "nonempty"),
    ([[]], [1], "nonempty"),
    ([[1], [2, 3]], [1, 2], "dimensions"),
    ([[1], [2]], [1], "dimensions"),
    ([[np.nan]], [1], "finite"),
    ([[1]], [np.inf], "finite"),
    ([[0]], [0], "singular"),
    ([[1, 1], [2, 2], [3, 3]], [1, 2, 3], "singular"),
    ([[1, 0, 1], [0, 1, 1]], [2, 3], "wide"),
])
def test_diagnostics(X, y, message):
    with pytest.raises(ValueError, match=message):
        normal_fit(X, y)


def test_overflowing_products():
    with pytest.raises(ArithmeticError, match="rescale"):
        normal_fit([[1e200]], [1])


def test_wide_minimum_length_reference():
    X = np.array([[1., 0., 1.], [0., 1., 1.]])
    w, _, rank, _ = np.linalg.lstsq(X, [2, 3], rcond=None)
    assert rank == 2
    np.testing.assert_allclose(w, [1/3, 4/3, 5/3], atol=1e-12, rtol=0)
    np.testing.assert_allclose(X @ w, [2, 3], atol=1e-12, rtol=0)
    assert abs(w @ [-1, -1, 1]) < 1e-12


def test_separation_and_rounding():
    y = [1., 1e-6, 1.]
    for gap in (1e-4, 1e-8):
        X = np.array([[1., 1.], [0., gap], [0., 0.]])
        expected = [1 - y[1]/gap, y[1]/gap]
        w, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
        assert rank == 2
        np.testing.assert_allclose(w, expected, rtol=0, atol=1e-6)
        if gap == 1e-4:
            # Cancellation loses about eight decimal digits in the pivot.
            np.testing.assert_allclose(normal_fit(X, y), expected, rtol=1e-7)
        else:
            assert (X.T @ X)[1, 1] == 1.
            with pytest.raises(ValueError, match="poorly resolved"):
                normal_fit(X, y)
