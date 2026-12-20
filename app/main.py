from collections.abc import Hashable, Iterator
from typing import Any

INITIAL_CAPACITY = 8
LOAD_FACTOR = 2 / 3
RESIZE_FACTOR = 2


class Dictionary:
    def __init__(self) -> None:
        self.capacity = INITIAL_CAPACITY
        self.length = 0
        self.hash_table: list[list[Any] | None] = [None] * self.capacity

    def _find_index(self, key: Hashable, key_hash: int) -> int:
        index = key_hash % self.capacity
        while self.hash_table[index] is not None:
            node = self.hash_table[index]
            if node[1] == key_hash and (node[0] is key or node[0] == key):
                return index
            index = (index + 1) % self.capacity
        return index

    def _place_node(self, node: list[Any]) -> None:
        index = node[1] % self.capacity
        while self.hash_table[index] is not None:
            index = (index + 1) % self.capacity
        self.hash_table[index] = node

    def _fill_table(self, nodes: list[list[Any]]) -> None:
        self.hash_table = [None] * self.capacity
        for node in nodes:
            self._place_node(node)

    def _get_nodes(self) -> list[list[Any]]:
        return [node for node in self.hash_table if node is not None]

    def _resize(self) -> None:
        nodes = self._get_nodes()
        self.capacity *= RESIZE_FACTOR
        self._fill_table(nodes)

    def __setitem__(self, key: Hashable, value: Any) -> None:
        key_hash = hash(key)
        index = self._find_index(key, key_hash)
        node = self.hash_table[index]
        if node is not None:
            node[2] = value
            return
        if self.length + 1 > self.capacity * LOAD_FACTOR:
            self._resize()
            index = self._find_index(key, key_hash)
        self.hash_table[index] = [key, key_hash, value]
        self.length += 1

    def __getitem__(self, key: Hashable) -> Any:
        index = self._find_index(key, hash(key))
        node = self.hash_table[index]
        if node is None:
            raise KeyError(key)
        return node[2]

    def __len__(self) -> int:
        return self.length

    def __delitem__(self, key: Hashable) -> None:
        index = self._find_index(key, hash(key))
        if self.hash_table[index] is None:
            raise KeyError(key)
        self.hash_table[index] = None
        self.length -= 1
        next_index = (index + 1) % self.capacity
        while self.hash_table[next_index] is not None:
            node = self.hash_table[next_index]
            self.hash_table[next_index] = None
            self._place_node(node)
            next_index = (next_index + 1) % self.capacity

    def __iter__(self) -> Iterator[Hashable]:
        for node in self._get_nodes():
            yield node[0]

    def clear(self) -> None:
        self.capacity = INITIAL_CAPACITY
        self.length = 0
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
