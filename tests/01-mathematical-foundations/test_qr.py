"""Regression tests for the Chapter 04 QR solver and hand calculations."""

from pathlib import Path
from runpy import run_path

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[2]
qr = run_path(str(ROOT / "implementations/01-mathematical-foundations/qr.py"))
thin_qr = qr["thin_qr"]
back_substitute = qr["back_substitute"]
qr_fit = qr["qr_fit"]


@pytest.mark.parametrize("X, y, expected", [
    ([[1, 2], [1, 0], [0, 1]], [4, 0, -1], [1, 1]),
    ([[1, 0], [1, 1], [1, 2]], [2, 2, 5], [1.5, 1.5]),
    ([[1, 1], [0, 2], [1, 1]], [1, 4, 5], [1, 2]),
    ([[1, 1], [2, 0], [1, 1]], [1, 4, 5], [2, 1]),
    ([[-2]], [6], [-3]),
])
def test_hand_calculations(X, y, expected):
    Q, R = map(np.asarray, thin_qr(X))
    np.testing.assert_allclose(Q @ R, X, rtol=0, atol=1e-12)
    w = qr_fit(X, y)
    np.testing.assert_allclose(w, expected, rtol=0, atol=1e-12)
    np.testing.assert_allclose(np.transpose(X) @ (np.array(X) @ w - y), 0, atol=1e-12)


@pytest.mark.parametrize("shape", [(8, 8), (30, 5), (20, 1)])
def test_reference_factors_and_repeated_targets(shape):
    rng = np.random.default_rng(404)
    n, d = shape
    X = rng.normal(size=shape)
    original = X.copy()
    assert np.linalg.cond(X) < 100
    Q, R = map(np.asarray, thin_qr(X))
    assert Q.shape == shape and R.shape == (d, d)
    assert np.all(np.diag(R) > 0) and np.array_equal(R, np.triu(R))
    # Modest sizes and condition numbers allow a tight double-precision check.
    np.testing.assert_allclose(Q.T @ Q, np.eye(d), rtol=0, atol=1e-12)
    np.testing.assert_allclose(Q @ R, X, rtol=0, atol=1e-12)
    lib_Q, lib_R = np.linalg.qr(X, mode="reduced")
    signs = np.sign(np.diag(lib_R))
    np.testing.assert_allclose(Q, lib_Q * signs, rtol=0, atol=1e-12)
    np.testing.assert_allclose(R, signs[:, None] * lib_R, rtol=0, atol=1e-12)
    for y in [X @ rng.normal(size=d), rng.normal(size=n)]:
        reference = np.linalg.lstsq(X, y, rcond=None)[0]
        for w in [back_substitute(R, Q.T @ y), qr_fit(X, y)]:
            np.testing.assert_allclose(w, reference, rtol=1e-11, atol=1e-11)
            np.testing.assert_allclose(X.T @ (X @ w - y), 0, atol=1e-11)
    np.testing.assert_array_equal(X, original)


@pytest.mark.parametrize("matrix, message", [
    ([], "rectangular"), ([[]], "rectangular"), ([[1], [1, 2]], "rectangular"),
    ([1, 2], "matrix"), ([[1, 2]], "wide"), ([[0]], "dependent"),
    ([[1, 1], [2, 2], [3, 3]], "dependent"),
    ([[1, 0], [0, 1e-18]], "poorly resolved"),
    ([[np.inf]], "finite"), ([[np.nan]], "finite"),
])
def test_design_diagnostics(matrix, message):
    with pytest.raises(ValueError, match=message):
        thin_qr(matrix)


@pytest.mark.parametrize("R, c, message", [
    ([[1, 1]], [1], "square"),
    ([[1, 0], [1, 1]], [1, 2], "triangular"),
    ([[1, 2], [0, 0]], [3, 1], "pivot"),
    ([[1]], [1, 2], "length"),
    ([[1]], [np.nan], "finite"),
])
def test_triangular_diagnostics(R, c, message):
    with pytest.raises(ValueError, match=message):
        back_substitute(R, c)


def test_target_dimensions():
    with pytest.raises(ValueError, match="length"):
        qr_fit([[1], [1]], [1])
    with pytest.raises(ValueError, match="vector"):
        qr_fit([[1]], [[1]])


def test_disappearing_gram_pivot():
    X = np.array([[1., 1.], [0., 1e-8], [0., 0.]])
    y = [1., 1e-6, 1.]
    assert (X.T @ X)[1, 1] == 1.
    Q, R = map(np.asarray, thin_qr(X))
    assert R[1, 1] == 1e-8
    np.testing.assert_allclose(qr_fit(X, y), [-99, 100], rtol=0, atol=1e-10)
    np.testing.assert_allclose(qr_fit(X, y), np.linalg.lstsq(X, y, rcond=None)[0],
                               rtol=0, atol=1e-6)
    np.testing.assert_allclose(Q @ R, X, rtol=0, atol=1e-15)


def test_reconstruction_can_hide_loss_of_orthogonality():
    X = np.vstack((np.ones(3), 1e-8 * np.eye(3)))
    Q, R = map(np.asarray, thin_qr(X))
    assert np.linalg.norm(X - Q @ R) / np.linalg.norm(X) < 1e-12
    # The surviving cross products scale with the feature separation here.
    assert 1e-9 < np.linalg.norm(Q.T @ Q - np.eye(3)) < 1e-7
