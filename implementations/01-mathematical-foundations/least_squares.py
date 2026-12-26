"""Teaching solver for finite real tall or square designs of full column rank."""

from math import fsum, isfinite
from sys import float_info


def normal_fit(X, y):
    """Return coefficients using normal equations and partial pivoting.

    Reject small pivots relative to the largest Gram entry. This heuristic
    guards the solve, but cannot certify accuracy or determine exact rank.
    """
    try:
        rows = [list(map(float, row)) for row in X]
        target = list(map(float, y))
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("expected a real matrix and a real target vector") from error
    if not rows or not rows[0]:
        raise ValueError("design must be nonempty")
    n, d = len(rows), len(rows[0])
    if len(target) != n or any(len(row) != d for row in rows):
        raise ValueError("inconsistent dimensions")
    if n < d:
        raise ValueError("wide design cannot have full column rank")
    if not all(map(isfinite, target)) or any(
        not all(map(isfinite, row)) for row in rows
    ):
        raise ValueError("expected finite data")

    def dot(a, b):
        try:
            value = fsum(x * z for x, z in zip(a, b))
        except (ValueError, OverflowError) as error:
            raise ArithmeticError("rescale data before forming products") from error
        if not isfinite(value):
            raise ArithmeticError("rescale data before forming products")
        return value

    columns = list(zip(*rows))
    system = [[dot(a, b) for b in columns] + [dot(a, target)] for a in columns]
    scale = max(abs(row[i]) for row in system for i in range(d))
    cutoff = d * float_info.epsilon * scale
    for k in range(d):
        pivot = max(range(k, d), key=lambda i: abs(system[i][k]))
        system[k], system[pivot] = system[pivot], system[k]
        if abs(system[k][k]) <= cutoff:
            raise ValueError("singular or poorly resolved normal matrix")
        for i in range(k + 1, d):
            factor = system[i][k] / system[k][k]
            for j in range(k, d + 1):
                system[i][j] -= factor * system[k][j]
                if not isfinite(system[i][j]):
                    raise ArithmeticError("rescale data before elimination")

    w = [0.0] * d
    for i in reversed(range(d)):
        row = system[i]
        w[i] = (row[d] - dot(row[i + 1:d], w[i + 1:])) / row[i]
        if not isfinite(w[i]):
            raise ArithmeticError("rescale data before solving")
    return w
