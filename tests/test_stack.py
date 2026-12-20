import pytest

from algorithmic import EmptyStackError, Stack


def test_lifo_and_len_bool():
    s = Stack()
    assert not s and len(s) == 0
    s.push(1); s.push(2)
    assert s and len(s) == 2
    assert s.peek() == 2 and len(s) == 2
    assert s.pop() == 2
    assert s.pop() == 1
    assert not s


def test_empty_errors():
    s = Stack()
    with pytest.raises(EmptyStackError):
        s.pop()
    with pytest.raises(EmptyStackError):
        s.peek()


def test_error_is_index_error():
    assert issubclass(EmptyStackError, IndexError)


def test_error_after_emptied():
    s = Stack([1])
    s.pop()
    with pytest.raises(EmptyStackError):
        s.pop()
