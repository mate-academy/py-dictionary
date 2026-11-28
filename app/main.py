from dataclasses import dataclass
from typing import Callable, Any
_MISSING = object()
_DELETED = object()


@dataclass
class Node:
    key: object
    hashed: int
    value: object


class Dictionary:
    def __init__(self) -> None:
        self.length = 0
        self.capacity = 8
        self.load_factor = 2 / 3
        self.hash_table: list = [None] * self.capacity

    def resize_hash_table(self) -> None:
        if self.length > self.capacity * self.load_factor:
            self.capacity *= 2
            self.length = 0
            old_hash_table = self.hash_table
            self.hash_table = [None] * self.capacity
            for cell in old_hash_table:
                if cell is not None and cell is not _DELETED:
                    self.__setitem__(cell.key, cell.value)
            del old_hash_table

    def __setitem__(self, key: Callable, value: Any) -> None:
        new_el = Node(key, hash(key), value)
        cell_num = new_el.hashed % self.capacity
        deleted_cell = None
        for _ in range(self.capacity):
            cell = self.hash_table[cell_num]
            if cell is None:
                self.length += 1
                if deleted_cell is not None:
                    self.hash_table[deleted_cell] = new_el
                else:
                    self.hash_table[cell_num] = new_el
                self.resize_hash_table()
                break
            if cell is _DELETED:
                if deleted_cell is None:
                    deleted_cell = cell_num
            elif new_el.hashed == cell.hashed and new_el.key == cell.key:
                cell.value = new_el.value
                break
            if cell_num < self.capacity - 1:
                cell_num += 1
                continue
            cell_num = 0
        else:
            if deleted_cell is not None:
                self.hash_table[deleted_cell] = new_el
                self.length += 1
                self.resize_hash_table()

    def __getitem__(self, key: Callable) -> Any:
        hash_key = hash(key)
        cell_num = hash_key % self.capacity
        for _ in range(self.capacity):
            cell = self.hash_table[cell_num]
            if cell is None:
                break
            if cell is not _DELETED:
                if cell.key == key and cell.hashed == hash_key:
                    return cell.value
            if cell_num < self.capacity - 1:
                cell_num += 1
                continue
            cell_num = 0
        raise KeyError("The key is not found!")

    def __delitem__(self, key: Callable) -> None:
        hash_key = hash(key)
        cell_num = hash_key % self.capacity
        deleted = False
        for _ in range(self.capacity):
            cell = self.hash_table[cell_num]
            if cell is None:
                break
            if cell is not _DELETED:
                if cell.key == key and cell.hashed == hash_key:
                    self.length -= 1
                    deleted = True
                    self.hash_table[cell_num] = _DELETED
                    break
            if cell_num < self.capacity - 1:
                cell_num += 1
                continue
            cell_num = 0
        if deleted is False:
            raise KeyError("The key is not found!")

    def __len__(self) -> int:
        return self.length

    def __iter__(self) -> object:
        for cell in self.hash_table:
            if cell is not None and cell is not _DELETED:
                yield cell.key

    def clear(self) -> None:
        self.hash_table = [None] * self.capacity
        self.length = 0

    def get(self, key: Callable, default: Any = None) -> Any:
        try:
            return self.__getitem__(key)
        except KeyError:
            return default

    def pop(self, key: Callable, default: Any = _MISSING) -> Any:
        try:
            element_to_del = self.__getitem__(key)
        except KeyError:
            if default is _MISSING:
                raise KeyError("The key is not found!")
            return default
        self.__delitem__(key)
        return element_to_del

    def update(self, second_dict: "Dictionary") -> None:
        if not isinstance(second_dict, Dictionary):
            raise TypeError("The second dictionary is not a Dictionary!")
        for cell in second_dict.hash_table:
            if cell is not None and cell is not _DELETED:
                self.__setitem__(cell.key, cell.value)
