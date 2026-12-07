from collections.abc import Hashable
from dataclasses import dataclass
from typing import Any


@dataclass
class _Node:
    key: Hashable
    key_hash: int
    value: Any


class Dictionary:
    def __init__(self) -> None:
        self._table: list[_Node | None] = [None] * 8
        self._size = 0

    def __setitem__(self, key: Hashable, value: Any) -> None:
        key_hash = hash(key)
        index = self._find_slot(key, key_hash)
        node = self._table[index]
        if node is not None:
            node.value = value
            return

        self._table[index] = _Node(key, key_hash, value)
        self._size += 1
        if self._size * 3 >= len(self._table) * 2:
            self._resize()

    def __getitem__(self, key: Hashable) -> Any:
        index = self._find_slot(key, hash(key))
        node = self._table[index]
        if node is None:
            raise KeyError(key)
        return node.value

    def __len__(self) -> int:
        return self._size

    def _find_slot(self, key: Hashable, key_hash: int) -> int:
        capacity = len(self._table)
        index = key_hash % capacity
        while (node := self._table[index]) is not None:
            if node.key_hash == key_hash:
                if node.key is key or node.key == key:
                    break
            index = (index + 1) % capacity
        return index

    def _resize(self) -> None:
        capacity = len(self._table) * 2
        table: list[_Node | None] = [None] * capacity
        for node in self._table:
            if node is None:
                continue
            index = node.key_hash % capacity
            while table[index] is not None:
                index = (index + 1) % capacity
            table[index] = node
        self._table = table
