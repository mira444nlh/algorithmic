import math

import pytest

from algorithmic import gcd_iterative, gcd_recursive


@pytest.mark.parametrize("f", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize("a,b", [(12, 18), (0, 5), (5, 0), (0, 0), (-12, 18),
                                 (12, -18), (-4, -6), (17, 13), (1, 1),
                                 (10**100, 10**50 * 3)])
def test_matches_math_gcd(f, a, b):
    assert f(a, b) == math.gcd(a, b)

@pytest.mark.parametrize("f", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize("bad", [1.5, "3", None, True, [1]])
def test_invalid_input(f, bad):
    with pytest.raises(TypeError):
        f(bad, 4)
    with pytest.raises(TypeError):
        f(4, bad)
