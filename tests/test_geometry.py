from fractions import Fraction

from hypothesis import given
from hypothesis import strategies as st

from atomroute.geometry import minimum, obstructed


def test_exact():
    a = ((0, 0), (10, 10), 0, 7)
    b = ((10, 0), (0, 10), 0, 7)
    assert minimum(a, b, 0, 7) == (0, Fraction(7, 2))
    assert minimum(a, b, 4, 6) == (Fraction(100, 49), 4)
    assert minimum(a, a, 1, 3) == (0, 1)
    assert minimum(((0, 0), (10, 0), 0, 10), ((4, 4), (4, 0), 2, 2), 2, 4) == (0, 4)
    assert not obstructed((0, 0), (10, 0), (5, 3), 3)
    assert obstructed((0, 0), (10, 0), (5, 2), 3)
    assert obstructed((1, 1), (1, 1), (1, 1), 1)


point = st.tuples(st.integers(-100, 100), st.integers(-100, 100))


@given(point, point, point, point)
def test_symmetry(p, q, x, y):
    a = (p, q, 2, 7)
    b = (x, y, 0, 8)
    d, t = minimum(a, b, 2, 8)
    assert (d, t) == minimum(b, a, 2, 8) and d >= 0 and 2 <= t <= 8
    assert obstructed(p, q, x, 5) == (minimum(a, (x, x, 0, 1), 2, 9)[0] < 25)
