import pytest

from algorithmic import bubble_sort, merge_sort

SORTS = [bubble_sort, merge_sort]


@pytest.mark.parametrize("s", SORTS)
@pytest.mark.parametrize("data", [
    [], [1], [2, 1], [1, 2, 3, 4], [4, 3, 2, 1], [3, 1, 3, 1, 2, 2],
    [-5, 3, -1, 0, -5, 10], [0, 0, 0],
])
def test_basic(s, data):
    assert s(data) == sorted(data)


@pytest.mark.parametrize("s", SORTS)
def test_input_not_mutated(s):
    data = [3, 1, 2, 1]
    copy = list(data)
    result = s(data)
    assert data == copy
    assert result is not data


@pytest.mark.parametrize("s", SORTS)
def test_accepts_tuple_and_generator(s):
    assert s((3, 1, 2)) == [1, 2, 3]
    assert s(x for x in (3, 1, 2)) == [1, 2, 3]


@pytest.mark.parametrize("s", SORTS)
@pytest.mark.parametrize("bad", [5, None, "abc", b"abc"])
def test_wrong_type(s, bad):
    with pytest.raises(TypeError):
        s(bad)


@pytest.mark.parametrize("s", SORTS)
def test_incomparable_elements(s):
    with pytest.raises(TypeError):
        s([1, "a", 2])


@pytest.mark.parametrize("s", SORTS)
def test_non_callable_key(s):
    with pytest.raises(TypeError):
        s([1, 2], key=5)


@pytest.mark.parametrize("s", SORTS)
def test_key(s):
    assert s([-3, 1, -2], key=abs) == [1, -2, -3]
    assert s(["bb", "a", "ccc"], key=len) == ["a", "bb", "ccc"]


@pytest.mark.parametrize("s", SORTS)
def test_key_called_once_per_element(s):
    calls = []

    def k(x):
        calls.append(x)
        return x

    s([3, 1, 2, 5, 4], key=k)
    assert sorted(calls) == [1, 2, 3, 4, 5]
