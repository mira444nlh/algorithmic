import itertools

import pytest

from algorithmic import generators as g

ALL = list(g.GENERATORS.items())


@pytest.mark.parametrize("name,gen", ALL)
def test_reproducible(name, gen):
    assert gen(100, 123) == gen(100, 123)


def test_different_seeds_differ():
    assert g.random_list(100, 1) != g.random_list(100, 2)


@pytest.mark.parametrize("name,gen", ALL)
def test_sizes(name, gen):
    assert len(gen(0, 1)) == 0
    assert len(gen(1, 1)) == 1
    assert len(gen(50, 1)) == 50


def test_shapes():
    s = g.sorted_list(100, 1)
    assert s == sorted(s)
    r = g.reversed_list(100, 1)
    assert r == sorted(r, reverse=True)
    near = g.nearly_sorted(1000, 1)
    near_inv = sum(a > b for a, b in itertools.pairwise(near))
    assert 0 < near_inv < 100
    assert len(set(g.many_duplicates(1000, 1, distinct=5))) <= 5


def test_has_negatives():
    assert any(x < 0 for x in g.random_list(200, 1))


def test_invalid_n():
    with pytest.raises(ValueError):
        g.random_list(-1)
    with pytest.raises(TypeError):
        g.random_list(1.5)
