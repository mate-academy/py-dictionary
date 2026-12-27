
from dataclasses import dataclass
from typing import Any


@dataclass
class Node:
    key: Any
    key_hash: int
    value: Any


class Dictionary:
    def __init__(self) -> None:
        self.hash_table: list[Node | None] = [None] * 8
        self.length = 0

    def _find_index(self, key: Any, key_hash: int) -> int:
        index = key_hash % len(self.hash_table)

        while True:
            node = self.hash_table[index]

            if node is None:
                return index

            if node.key_hash == key_hash and (
                node.key is key or node.key == key
            ):
                return index

            index = (index + 1) % len(self.hash_table)

    def _resize(self) -> None:
        old_table = self.hash_table
        self.hash_table = [None] * (len(old_table) * 2)

        for node in old_table:
            if node is not None:
                index = self._find_index(node.key, node.key_hash)
                self.hash_table[index] = node

    def __setitem__(self, key: Any, value: Any) -> None:
        key_hash = hash(key)
        index = self._find_index(key, key_hash)
        node = self.hash_table[index]

        if node is not None:
            node.value = value
            return

        if (self.length + 1) * 3 > len(self.hash_table) * 2:
            self._resize()
            index = self._find_index(key, key_hash)

        self.hash_table[index] = Node(key, key_hash, value)
        self.length += 1

    def __getitem__(self, key: Any) -> Any:
        index = self._find_index(key, hash(key))
        node = self.hash_table[index]

        if node is None:
            raise KeyError(f"Key {key!r} not found")

        return node.value

    def __len__(self) -> int:
        return self.length
