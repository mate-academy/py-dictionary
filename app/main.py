from typing import Any


class Dictionary:
    def __init__(self) -> None:
        self.length = 0
        self.max_len = 8
        self.hash_table: list = [None] * 8

    def __setitem__(self, key: Any, value: Any) -> None:
        index = self._find_index_cell(key)
        if index is not None:
            self.hash_table[index] = [value, key, self._get_hash(key)]
        else:
            self._add_new_cell(key, value)

    def __getitem__(self, key: Any) -> Any:
        index = self._find_index_cell(key)
        if index is not None:
            return self.hash_table[index][0]
        raise KeyError(f"Key {key} not found in dictionary")

    def __len__(self) -> int:
        return self.length

    def _get_hash(self, key: Any) -> int:
        return hash(key) % self.max_len

    def _is_hash_key_exists(self, key: Any) -> bool:
        hash_key: int = self._get_hash(key)
        if self.hash_table[hash_key] is None:
            return False
        elif isinstance(self.hash_table[hash_key], list):
            return True
        raise KeyError(f"Key {key} not found in dictionary")

    def _resize_hash_table(self) -> None:
        if self.length < self.max_len * 0.7:
            return
        old_hash_table = self.hash_table.copy()
        self.max_len *= 2
        self.hash_table = [None] * self.max_len
        self.length = 0
        for element in old_hash_table:
            if element is not None:
                self._insert_without_resize(element[1], element[0])

    def _insert_without_resize(self, key: Any, value: Any) -> None:
        index = self._get_hash(key)
        while self.hash_table[index] is not None:
            index = (index + 1) % self.max_len
        self.hash_table[index] = [value, key, self._get_hash(key)]
        self.length += 1

    def _add_new_cell(self, key: Any, value: Any) -> None:
        if (self.length + 1) / self.max_len >= 0.7:
            self._resize_hash_table()
        self._insert_without_resize(key, value)

    def _find_index_cell(self, key: Any) -> int | None:
        index = self._get_hash(key)
        for _ in range(self.max_len):
            if self.hash_table[index] is not None:
                if self.hash_table[index][1] == key:
                    return index
                index = (index + 1) % self.max_len
            else:
                return None
        return None

    def _update_cell(self, key: Any, value: Any) -> None:
        index = self._find_index_cell(key)
        if index is not None:
            self.hash_table[index] = [value, key, self._get_hash(key)]
        else:
            self._add_new_cell(key, value)
