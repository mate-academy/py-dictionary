from typing import Any, Hashable, Iterator


class Dictionary:
    def __init__(self) -> None:
        self._capacity = 8
        self._size = 0
        self._keys: list[Any] = [None] * self._capacity
        self._values: list[Any] = [None] * self._capacity

    def __len__(self) -> int:
        return self._size

    def _index(self, key: Hashable) -> int:
        return hash(key) % self._capacity

    def _resize(self) -> None:
        old_keys, old_values = self._keys, self._values
        self._capacity *= 2
        self._keys = [None] * self._capacity
        self._values = [None] * self._capacity
        self._size = 0
        for key, value in zip(old_keys, old_values):
            if key is not None:
                self[key] = value

    def __setitem__(self, key: Hashable, value: Any) -> None:
        index = self._index(key)
        while self._keys[index] is not None:
            if self._keys[index] == key:
                self._values[index] = value
                return
            index = (index + 1) % self._capacity
        self._keys[index] = key
        self._values[index] = value
        self._size += 1
        if self._size / self._capacity > 2 / 3:
            self._resize()

    def __getitem__(self, key: Hashable) -> Any:
        index = self._index(key)
        while self._keys[index] is not None:
            if self._keys[index] == key:
                return self._values[index]
            index = (index + 1) % self._capacity
        raise KeyError(key)

    def __delitem__(self, key: Hashable) -> None:
        items = [
            (k, v) for k, v in self.items() if k != key
        ]
        if len(items) == self._size:
            raise KeyError(key)
        capacity = self._capacity
        self._keys = [None] * capacity
        self._values = [None] * capacity
        self._size = 0
        for k, v in items:
            self[k] = v

    def __contains__(self, key: Hashable) -> bool:
        try:
            self[key]
        except KeyError:
            return False
        return True

    def __iter__(self) -> Iterator[Any]:
        return iter(self.keys())

    def get(self, key: Hashable, default: Any = None) -> Any:
        try:
            return self[key]
        except KeyError:
            return default

    def keys(self) -> list[Any]:
        return [k for k in self._keys if k is not None]

    def values(self) -> list[Any]:
        return [
            v
            for k, v in zip(self._keys, self._values)
            if k is not None
        ]

    def items(self) -> list[tuple[Any, Any]]:
        return [
            (k, v)
            for k, v in zip(self._keys, self._values)
            if k is not None
        ]

    def clear(self) -> None:
        self._capacity = 8
        self._size = 0
        self._keys = [None] * self._capacity
        self._values = [None] * self._capacity

    def update(self, other: Any) -> None:
        if hasattr(other, "items"):
            other = other.items()
        for key, value in other:
            self[key] = value
