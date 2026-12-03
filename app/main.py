from typing import Any


class _Node:

    def __init__(self, key: Any, _hash: int, value: Any) -> None:
        self.key = key
        self.hash = _hash
        self.value = value


class Dictionary:

    def __init__(self) -> None:
        self.hash_table: list[Any] = [None] * 8
        self.length: int = 0

    def __len__(self) -> int:
        return self.length

    def _get_index(self, key_hash: int) -> int:
        return key_hash % len(self.hash_table)

    def __setitem__(self, key: Any, value: Any) -> None:
        key_hash = hash(key)
        index = self._get_index(key_hash)
        bucket = self.hash_table[index]
        if bucket is None:
            self.hash_table[index] = [_Node(key, key_hash, value)]
            self.length += 1
        else:
            for node in bucket:
                if node.hash == key_hash and node.key == key:
                    node.value = value
                    return
            bucket.append(_Node(key, key_hash, value))
            self.length += 1
        if self.length >= len(self.hash_table) * 0.75:
            self._resize()

    def _resize(self) -> None:
        old_table = self.hash_table
        new_capacity = len(old_table) * 2
        self.hash_table: list[Any] = [None] * new_capacity
        self.length = 0
        for bucket in old_table:
            if bucket is not None:
                for node in bucket:
                    new_index = self._get_index(node.hash)
                    new_node = _Node(node.key, node.hash, node.value)
                    if self.hash_table[new_index] is None:
                        self.hash_table[new_index] = [new_node]
                    else:
                        self.hash_table[new_index].append(new_node)
                    self.length += 1

    def __getitem__(self, key: Any) -> Any:
        key_hash = hash(key)
        index = self._get_index(key_hash)
        bucket = self.hash_table[index]
        if bucket is None:
            raise KeyError(f"Key {key!r} not found")
        for node in bucket:
            if node.key == key and node.hash == key_hash:
                return node.value
        raise KeyError(f"Key {key!r} not found")
