"""Teaching QR for real, finite, full-column-rank systems at ordinary scales."""

from math import fsum, hypot, isfinite
from sys import float_info


def _matrix(data):
    try:
        rows = [list(map(float, row)) for row in data]
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("expected a real matrix") from error
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("expected a nonempty rectangular matrix")
    if any(not all(map(isfinite, row)) for row in rows):
        raise ValueError("expected finite entries")
    return rows


def _vector(data, size):
    try:
        values = list(map(float, data))
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("expected a real vector") from error
    if len(values) != size or not all(map(isfinite, values)):
        raise ValueError("expected a finite vector of matching length")
    return values


def _checked(value):
    if not isfinite(value):
        raise ArithmeticError("rescale inputs to avoid overflow")
    return value


def _dot(a, b):
    return _checked(fsum(x * y for x, y in zip(a, b, strict=True)))


def thin_qr(X):
    """Return Q and R as rows, using one pass of modified Gram–Schmidt."""
    rows = _matrix(X)
    n, d = len(rows), len(rows[0])
    if n < d:
        raise ValueError("wide matrix cannot have independent columns")
    columns = list(zip(*rows))
    scale = _checked(max(hypot(*column) for column in columns))
    cutoff = n * float_info.epsilon * scale
    basis = []
    R = [[0.] * d for _ in range(d)]
    for j, column in enumerate(columns):
        v = list(column)
        for i, q in enumerate(basis):
            R[i][j] = _dot(q, v)
            v = [a - R[i][j] * b for a, b in zip(v, q)]
        R[j][j] = _checked(hypot(*v))
        if R[j][j] <= cutoff:
            raise ValueError("dependent or poorly resolved column")
        basis.append([a / R[j][j] for a in v])
    return [list(row) for row in zip(*basis)], R


def back_substitute(R, c):
    """Solve an upper triangular system, guarding against tiny pivots."""
    rows = _matrix(R)
    d = len(rows)
    if len(rows[0]) != d or any(any(row[:i]) for i, row in enumerate(rows)):
        raise ValueError("expected a square upper triangular matrix")
    rhs = _vector(c, d)
    cutoff = d * float_info.epsilon * max(abs(x) for row in rows for x in row)
    w = [0.] * d
    for i in reversed(range(d)):
        if abs(rows[i][i]) <= cutoff:
            raise ValueError("zero or poorly resolved pivot")
        known = _dot(rows[i][i+1:], w[i+1:])
        w[i] = _checked((rhs[i] - known) / rows[i][i])
    return w


def qr_fit(X, y):
    """Minimize squared error via thin QR, without forming the Gram matrix."""
    Q, R = thin_qr(X)
    target = _vector(y, len(Q))
    coordinates = [_dot(q, target) for q in zip(*Q)]
    return back_substitute(R, coordinates)
