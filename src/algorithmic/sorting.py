from collections.abc import Callable, Iterable
from typing import Any


def _prepare(data: Iterable[Any], key: Callable[[Any], Any] | None) -> list[tuple[Any, Any]]:
    if isinstance(data, (str, bytes)):
        raise TypeError("ожидается итерируемая коллекция элементов, не str/bytes")
    try:
        items = list(data)
    except TypeError:
        raise TypeError(
            f"ожидается итерируемый объект, получено {type(data).__name__}"
        ) from None
    if key is not None and not callable(key):
        raise TypeError("key должен быть вызываемым объектом или None")
    return [((key(x) if key else x), x) for x in items]


def bubble_sort(data: Iterable[Any], key: Callable[[Any], Any] | None = None) -> list[Any]:
    """Сортировка пузырьком."""
    pairs = _prepare(data, key)
    n = len(pairs)
    while n > 1:
        last_swap = 0
        for i in range(1, n):
            if pairs[i - 1][0] > pairs[i][0]:
                pairs[i - 1], pairs[i] = pairs[i], pairs[i - 1]
                last_swap = i
        n = last_swap
    return [x for _, x in pairs]

def _merge(pairs: list[tuple[Any, Any]]) -> list[tuple[Any, Any]]:
    if len(pairs) <= 1:
        return pairs[:]
    mid = len(pairs) // 2
    left = _merge(pairs[:mid])
    right = _merge(pairs[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if right[j][0] < left[i][0]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(data: Iterable[Any], key: Callable[[Any], Any] | None = None) -> list[Any]:
    """Сортировка слиянием."""
    pairs = _prepare(data, key)
    return [x for _, x in _merge(pairs)]
