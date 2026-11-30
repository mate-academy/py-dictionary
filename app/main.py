from typing import Any, Hashable, Iterator


class Node:
    def __init__(self, key: Hashable, hash_value: int, value: Any) -> None:
        self.key = key
        self.hash_value = hash_value
        self.value = value


class Dictionary:
    INITIAL_CAPACITY = 8
    LOAD_FACTOR = 2 / 3
    RESIZE_MULTIPLIER = 2

    def __init__(self) -> None:
        self.length = 0
        self.capacity = Dictionary.INITIAL_CAPACITY
        self.hash_table: list[list[Node]] = [
            [] for _ in range(self.capacity)
        ]

    def _find_node(self, key: Hashable) -> tuple[int, Node | None]:
        hash_value = hash(key)
        bucket = self.hash_table[hash_value % self.capacity]
        for node in bucket:
            if node.hash_value == hash_value and node.key == key:
                return hash_value, node
        return hash_value, None

    def _resize(self) -> None:
        old_table = self.hash_table
        self.capacity *= Dictionary.RESIZE_MULTIPLIER
        self.hash_table = [[] for _ in range(self.capacity)]
        for bucket in old_table:
            for node in bucket:
                self.hash_table[node.hash_value % self.capacity].append(node)

    def __setitem__(self, key: Hashable, value: Any) -> None:
        hash_value, node = self._find_node(key)
        if node is not None:
            node.value = value
            return
        self.hash_table[hash_value % self.capacity].append(
            Node(key, hash_value, value)
        )
        self.length += 1
        if self.length > self.capacity * Dictionary.LOAD_FACTOR:
            self._resize()

    def __getitem__(self, key: Hashable) -> Any:
        _, node = self._find_node(key)
        if node is None:
            raise KeyError(f"Key {key!r} is not in the dictionary")
        return node.value

    def __delitem__(self, key: Hashable) -> None:
        hash_value, node = self._find_node(key)
        if node is None:
            raise KeyError(f"Key {key!r} is not in the dictionary")
        self.hash_table[hash_value % self.capacity].remove(node)
        self.length -= 1

    def __len__(self) -> int:
        return self.length

    def __iter__(self) -> Iterator[Hashable]:
        for bucket in self.hash_table:
            for node in bucket:
                yield node.key

    def get(self, key: Hashable, default: Any = None) -> Any:
        _, node = self._find_node(key)
        return default if node is None else node.value

    def pop(self, key: Hashable, *default: Any) -> Any:
        _, node = self._find_node(key)
        if node is None:
            if default:
                return default[0]
            raise KeyError(f"Key {key!r} is not in the dictionary")
        del self[key]
        return node.value

    def clear(self) -> None:
        self.__init__()

    def update(self, other: Any) -> None:
        for key in other:
            self[key] = other[key]
