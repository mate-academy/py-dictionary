from collections.abc import Hashable, Iterator
from typing import Any

INITIAL_CAPACITY = 8
LOAD_FACTOR = 2 / 3
RESIZE_FACTOR = 2
DELETED = object()


class Dictionary:
    def __init__(self) -> None:
        self.capacity = INITIAL_CAPACITY
        self.length = 0
        self.used = 0
        self.hash_table: list[Any] = [None] * self.capacity

    def _lookup(self, key: Hashable, key_hash: int) -> int | None:
        index = key_hash % self.capacity
        while self.hash_table[index] is not None:
            node = self.hash_table[index]
            if node is not DELETED and node[1] == key_hash:
                if node[0] is key or node[0] == key:
                    return index
            index = (index + 1) % self.capacity
        return None

    def _place_node(self, node: list[Any]) -> None:
        index = node[1] % self.capacity
        while self.hash_table[index] not in (None, DELETED):
            index = (index + 1) % self.capacity
        if self.hash_table[index] is None:
            self.used += 1
        self.hash_table[index] = node

    def _get_nodes(self) -> list[list[Any]]:
        return [
            node for node in self.hash_table
            if node is not None and node is not DELETED
        ]

    def _rebuild(self) -> None:
        nodes = self._get_nodes()
        if self.length + 1 > self.capacity * LOAD_FACTOR:
            self.capacity *= RESIZE_FACTOR
        self.hash_table = [None] * self.capacity
        self.used = 0
        for node in nodes:
            self._place_node(node)

    def __setitem__(self, key: Hashable, value: Any) -> None:
        key_hash = hash(key)
        index = self._lookup(key, key_hash)
        if index is not None:
            self.hash_table[index][2] = value
            return
        if self.used + 1 > self.capacity * LOAD_FACTOR:
            self._rebuild()
        self._place_node([key, key_hash, value])
        self.length += 1

    def __getitem__(self, key: Hashable) -> Any:
        index = self._lookup(key, hash(key))
        if index is None:
            raise KeyError(key)
        return self.hash_table[index][2]

    def __len__(self) -> int:
        return self.length

    def __delitem__(self, key: Hashable) -> None:
        index = self._lookup(key, hash(key))
        if index is None:
            raise KeyError(key)
        self.hash_table[index] = DELETED
        self.length -= 1

    def __iter__(self) -> Iterator[Hashable]:
        for node in self._get_nodes():
            yield node[0]

    def clear(self) -> None:
        self.capacity = INITIAL_CAPACITY
        self.length = 0
        self.used = 0
        self.hash_table = [None] * self.capacity

    def get(self, key: Hashable, default: Any = None) -> Any:
        try:
            return self[key]
        except KeyError:
            return default

    def pop(self, key: Hashable, *default: Any) -> Any:
        try:
            removed_value = self[key]
        except KeyError:
            if default:
                return default[0]
            raise
        del self[key]
        return removed_value

    def update(self, other: Any) -> None:
        for key in other:
            self[key] = other[key]
