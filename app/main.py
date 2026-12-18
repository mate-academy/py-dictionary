from __future__ import annotations

from typing import Any, Hashable, Iterable, Iterator


class Node:
    def __init__(self, key: Hashable, key_hash: int, value: Any) -> None:
        self.key = key
        self.hash = key_hash
        self.value = value


DELETED = Node(None, 0, None)


class Dictionary:
    INITIAL_CAPACITY = 8
    LOAD_FACTOR = 2 / 3
    RESIZE_MULTIPLIER = 2

    def __init__(self) -> None:
        self.capacity = self.INITIAL_CAPACITY
        self.length = 0
        self.used_cells = 0
        self.hash_table: list[Node | None] = [None] * self.capacity

    def _find_index(self, key: Hashable, key_hash: int) -> int:
        index = key_hash % self.capacity
        first_deleted_index = None

        while True:
            node = self.hash_table[index]
            if node is None:
                if first_deleted_index is not None:
                    return first_deleted_index
                return index
            if node is DELETED:
                if first_deleted_index is None:
                    first_deleted_index = index
            elif node.hash == key_hash and node.key == key:
                return index
            index = (index + 1) % self.capacity

    def _find_existing_index(self, key: Hashable) -> int:
        key_hash = hash(key)
        index = key_hash % self.capacity

        while self.hash_table[index] is not None:
            node = self.hash_table[index]
            if (
                node is not DELETED
                and node.hash == key_hash
                and node.key == key
            ):
                return index
            index = (index + 1) % self.capacity

        raise KeyError(f"Key {key!r} is not in the dictionary")

    def _resize(self) -> None:
        old_nodes = [
            node for node in self.hash_table
            if node is not None and node is not DELETED
        ]
        self.capacity *= self.RESIZE_MULTIPLIER
        self.hash_table = [None] * self.capacity
        self.used_cells = len(old_nodes)

        for node in old_nodes:
            index = node.hash % self.capacity
            while self.hash_table[index] is not None:
                index = (index + 1) % self.capacity
            self.hash_table[index] = node

    def __setitem__(self, key: Hashable, value: Any) -> None:
        key_hash = hash(key)
        index = self._find_index(key, key_hash)
        node = self.hash_table[index]

        if node is not None and node is not DELETED:
            node.value = value
            return

        if node is None:
            self.used_cells += 1
        self.hash_table[index] = Node(key, key_hash, value)
        self.length += 1

        if self.used_cells > self.capacity * self.LOAD_FACTOR:
            self._resize()

    def __getitem__(self, key: Hashable) -> Any:
        return self.hash_table[self._find_existing_index(key)].value

    def __delitem__(self, key: Hashable) -> None:
        index = self._find_existing_index(key)
        self.hash_table[index] = DELETED
        self.length -= 1

    def __len__(self) -> int:
        return self.length

    def __iter__(self) -> Iterator[Hashable]:
        for node in self.hash_table:
            if node is not None and node is not DELETED:
                yield node.key

    def clear(self) -> None:
        self.capacity = self.INITIAL_CAPACITY
        self.length = 0
        self.used_cells = 0
        self.hash_table = [None] * self.capacity

    def get(self, key: Hashable, default: Any = None) -> Any:
        try:
            return self[key]
        except KeyError:
            return default

    def pop(self, key: Hashable, *default: Any) -> Any:
        try:
            value = self[key]
        except KeyError:
            if default:
                return default[0]
            raise
        del self[key]
        return value

    def update(
            self,
            other: Dictionary | Iterable[tuple[Hashable, Any]]
    ) -> None:
        if isinstance(other, Dictionary):
            for key in other:
                self[key] = other[key]
            return
        for key, value in other:
            self[key] = value
