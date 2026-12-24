from dataclasses import dataclass
from typing import Any, List, Optional


@dataclass
class Node:
    key: Any
    hash: int
    value: Any


class Dictionary:
    def __init__(self) -> None:
        self.length = 0
        self.capacity = 8
        self.hash_table: List[Optional[List[Node]]] = [
            None
        ] * self.capacity

    def __len__(self) -> int:
        return self.length

    def __setitem__(self, key: Any, value: Any) -> None:
        key_hash = hash(key)
        index = key_hash % self.capacity

        bucket = self.hash_table[index]

        if bucket is not None:
            for node in bucket:
                if node.hash == key_hash and node.key == key:
                    node.value = value
                    return

        if self.length + 1 > self.capacity * 0.75:
            self._resize()
            index = key_hash % self.capacity
            bucket = self.hash_table[index]

        if bucket is None:
            bucket = []
            self.hash_table[index] = bucket

        bucket.append(Node(key, key_hash, value))
        self.length += 1

    def __getitem__(self, key: Any) -> Any:
        key_hash = hash(key)
        index = key_hash % self.capacity

        bucket = self.hash_table[index]

        if bucket is not None:
            for node in bucket:
                if node.hash == key_hash and node.key == key:
                    return node.value

        raise KeyError(f"Key not found: {key!r}")

    def _resize(self) -> None:
        old_table = self.hash_table

        self.capacity *= 2
        self.hash_table = [None] * self.capacity

        for bucket in old_table:
            if bucket is None:
                continue

            for node in bucket:
                index = node.hash % self.capacity

                if self.hash_table[index] is None:
                    self.hash_table[index] = []

                self.hash_table[index].append(node)
