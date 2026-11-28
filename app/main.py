from typing import Any


class Node:
    def __init__(
        self,
        key: Any,
        hash_code: int,
        value: Any
    ) -> None:
        self.key = key
        self.hash = hash_code
        self.value = value


class Dictionary:
    INITIAL_CAPACITY = 8
    LOAD_FACTOR = 2 / 3

    def __init__(self) -> None:
        self.capacity = self.INITIAL_CAPACITY
        self.size = 0
        self.table: list[Node | None] = [None] * self.capacity

    def __len__(self) -> int:
        return self.size

    def __setitem__(
        self,
        key: Any,
        value: Any
    ) -> None:
        hash_code = hash(key)

        if self._should_resize():
            self._resize()

        index = hash_code % self.capacity

        while self.table[index] is not None:
            node = self.table[index]

            if (
                node is not None
                and node.hash == hash_code
                and node.key == key
            ):
                node.value = value
                return

            index = (index + 1) % self.capacity

        self.table[index] = Node(
            key=key,
            hash_code=hash_code,
            value=value,
        )
        self.size += 1

    def __getitem__(self, key: Any) -> Any:
        hash_code = hash(key)
        index = hash_code % self.capacity
        start_index = index

        while self.table[index] is not None:
            node = self.table[index]

            if (
                node is not None
                and node.hash == hash_code
                and node.key == key
            ):
                return node.value

            index = (index + 1) % self.capacity

            if index == start_index:
                break

        raise KeyError(key)

    def _should_resize(self) -> bool:
        return self.size + 1 > self.capacity * self.LOAD_FACTOR

    def _resize(self) -> None:
        old_table = self.table

        self.capacity *= 2
        self.table = [None] * self.capacity
        self.size = 0

        for node in old_table:
            if node is not None:
                self[node.key] = node.value
