from dataclasses import dataclass
from typing import Any, Hashable, Iterator


@dataclass
class Node:
    key: Hashable
    hash: int
    value: Any


class Dictionary:
    def __init__(self) -> None:
        self._capacity = 8
        self._size = 0
        self._table: list[Node | None] = [None] * self._capacity

    def __len__(self) -> int:
        return self._size

    def _find(self, key: Hashable) -> int | None:
        key_hash = hash(key)
        index = key_hash % self._capacity
        while self._table[index] is not None:
            node = self._table[index]
            if node.hash == key_hash and node.key == key:
                return index
            index = (index + 1) % self._capacity
        return None

    def _insert_node(self, node: Node) -> None:
        index = node.hash % self._capacity
        while self._table[index] is not None:
            index = (index + 1) % self._capacity
        self._table[index] = node
        self._size += 1

    def _resize(self) -> None:
        old_table = self._table
        self._capacity *= 2
        self._table = [None] * self._capacity
        self._size = 0
        for node in old_table:
            if node is not None:
                self._insert_node(node)

    def __setitem__(self, key: Hashable, value: Any) -> None:
        index = self._find(key)
        if index is not None:
            self._table[index].value = value
            return
        self._insert_node(Node(key, hash(key), value))
        if self._size / self._capacity > 2 / 3:
            self._resize()

    def __getitem__(self, key: Hashable) -> Any:
        index = self._find(key)
        if index is None:
            raise KeyError(key)
        return self._table[index].value

    def __delitem__(self, key: Hashable) -> None:
        index = self._find(key)
        if index is None:
            raise KeyError(key)
        self._table[index] = None
        self._size -= 1
        next_index = (index + 1) % self._capacity
        while self._table[next_index] is not None:
            node = self._table[next_index]
            self._table[next_index] = None
            self._size -= 1
            self._insert_node(node)
            next_index = (next_index + 1) % self._capacity

    def __contains__(self, key: Hashable) -> bool:
        return self._find(key) is not None

    def __iter__(self) -> Iterator[Any]:
        return iter(self.keys())

    def get(self, key: Hashable, default: Any = None) -> Any:
        index = self._find(key)
        if index is None:
            return default
        return self._table[index].value

    def keys(self) -> list[Any]:
        return [
            node.key for node in self._table if node is not None
        ]

    def values(self) -> list[Any]:
        return [
            node.value
            for node in self._table
            if node is not None
        ]

    def items(self) -> list[tuple[Any, Any]]:
        return [
            (node.key, node.value)
            for node in self._table
            if node is not None
        ]

    def clear(self) -> None:
        self._capacity = 8
        self._size = 0
        self._table = [None] * self._capacity

    def update(self, other: Any) -> None:
        if hasattr(other, "items"):
            other = other.items()
        for key, value in other:
            self[key] = value
