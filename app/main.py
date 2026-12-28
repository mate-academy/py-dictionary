from typing import Any, Hashable


class Dictionary:
    def __init__(
            self,
            initial_capacity: int = 8,
            load_factor: float = 2 / 3
    ) -> None:
        self.capacity: int = initial_capacity
        self.capacity_now: int = 0
        self.load_factor: float = load_factor
        self.data_list: list[list[Any] | None] = [None] * self.capacity

    def resize_strategy(self) -> None:
        old_data = self.data_list
        self.capacity *= 2
        self.data_list = [None] * self.capacity
        self.capacity_now = 0

        for entry in old_data:
            if entry is not None:
                key, key_hash, value = entry
                self._insert_with_hash(key, key_hash, value)

    def _insert_with_hash(
            self,
            key: Hashable,
            key_hash: int,
            value: Any
    ) -> None:
        start_index = key_hash % self.capacity

        for step in range(self.capacity):
            index = (start_index + step) % self.capacity
            entry = self.data_list[index]

            if entry is None:
                self.data_list[index] = [key, key_hash, value]
                self.capacity_now += 1
                return

            if entry[1] == key_hash and entry[0] == key:
                entry[2] = value
                return

        self.resize_strategy()
        self._insert_with_hash(key, key_hash, value)

    def __setitem__(self, key: Hashable, value: Any) -> None:
        if self.capacity_now >= self.capacity * self.load_factor:
            self.resize_strategy()

        key_hash = hash(key)
        self._insert_with_hash(key, key_hash, value)

    def __getitem__(self, key: Hashable) -> Any:
        key_hash = hash(key)
        start_index = key_hash % self.capacity

        for step in range(self.capacity):
            index = (start_index + step) % self.capacity
            entry = self.data_list[index]

            if entry is None:
                raise KeyError(key)

            if entry[1] == key_hash and entry[0] == key:
                return entry[2]

        raise KeyError(key)

    def __len__(self) -> int:
        return self.capacity_now
