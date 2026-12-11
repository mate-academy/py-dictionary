from typing import Any, Iterator


_SENTINEL = object()


class Node:
    def __init__(self, key: Any, hash_value: int, value: Any) -> None:
        self.key = key
        self.hash = hash_value
        self.value = value


class Dictionary:
    INITIAL_CAPACITY = 8
    LOAD_FACTOR = 0.75

    def __init__(self) -> None:
        self.capacity = self.INITIAL_CAPACITY
        self.length = 0
        self.table = [[] for _ in range(self.capacity)]

    def __setitem__(self, key: Any, value: Any) -> None:
        hash_value = hash(key)
        index = hash_value % self.capacity
        bucket = self.table[index]

        for node in bucket:
            if node.key == key:
                node.value = value
                return

        bucket.append(Node(key, hash_value, value))
        self.length += 1
        if self.length / self.capacity > self.LOAD_FACTOR:
            old_table = self.table

            self.capacity *= 2
            self.table = [[] for _ in range(self.capacity)]

            for bucket in old_table:
                for node in bucket:
                    index = node.hash % self.capacity
                    self.table[index].append(node)

    def __getitem__(self, key: Any) -> Any:
        hash_value = hash(key)
        index = hash_value % self.capacity
        bucket = self.table[index]

        for node in bucket:
            if node.key == key:
                return node.value

        raise KeyError(key)

    def __len__(self) -> int:
        return self.length

    def clear(self) -> None:
        self.table = [[] for _ in range(self.capacity)]
        self.length = 0

    def __delitem__(self, key: Any) -> None:
        hash_value = hash(key)
        index = hash_value % self.capacity
        bucket = self.table[index]
        for i, node in enumerate(bucket):
            if node.hash == hash_value and node.key == key:
                del bucket[i]
                self.length -= 1
                return

        raise KeyError(key)

    def get(self, key: Any, default: Any = None) -> Any:
        try:
            return self[key]
        except KeyError:
            return default

    def pop(self, key: Any, default: Any = None) -> Any:
        hash_value = hash(key)
        index = hash_value % self.capacity
        bucket = self.table[index]
        for i, node in enumerate(bucket):
            if node.hash == hash_value and node.key == key:
                value = node.value
                del bucket[i]
                self.length -= 1
                return value
        if default is not _SENTINEL:
            return default
        raise KeyError(key)

    def update(self, other: Any) -> None:
        for key, value in other:
            self[key] = value

    def __iter__(self) -> Iterator[Any]:
        for bucket in self.table:
            for node in bucket:
                yield node.key
