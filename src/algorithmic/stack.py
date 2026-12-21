from collections.abc import Iterator
from typing import Any


class EmptyStackError(IndexError):
    """Попытка pop/peek на пустом стеке."""
    pass

class Stack:
    def __init__(self, items=()):
        self._items: list[Any] = list(items)

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Any:
        if not self._items:
            raise EmptyStackError("pop из пустого стека")
        return self._items.pop()

    def peek(self) -> Any:
        if not self._items:
            raise EmptyStackError("peek пустого стека")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[Any]:
        return reversed(self._items)

    def __repr__(self) -> str:
        return f"Stack({self._items!r})"
