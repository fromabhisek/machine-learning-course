"""Run the actual Chapter 01 examples and check their length function."""

import math
import re
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def scaled_length():
    module = Path(__file__).parent.name
    chapter = Path(__file__).parents[2] / "textbook" / module / "01-from-numbers-to-vectors.md"
    namespace = {}
    for block in re.findall(r"^```python\n(.*?)^```", chapter.read_text(), re.M | re.S):
        exec(compile(block, str(chapter), "exec"), namespace)
    return namespace["scaled_length"]


@pytest.mark.parametrize("x", [[], [0, math.nan], [math.inf], [1, -math.inf]])
def test_invalid_coordinates(scaled_length, x):
    with pytest.raises(ValueError):
        scaled_length(x)


@pytest.mark.parametrize("x", [[0, 0], [3, 4], [3e200, -4e200], [3e-200, -4e-200]])
def test_finite_length(scaled_length, x):
    # An absolute tolerance could hide a tiny nonzero length rounded to zero.
    assert math.isclose(scaled_length(x), math.hypot(*x), rel_tol=1e-14, abs_tol=0.0)
