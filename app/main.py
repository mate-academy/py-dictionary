from typing import Any


class Dictionary:

    def __init__(self) -> None:
        self.length = 0
        self.hash_table = [None] * 8

    def __setitem__(self, key: Any, value: Any) -> None:

        hash_key = hash(key)
        index = hash_key % len(self.hash_table)

        for _ in range(len(self.hash_table)):

            content = self.hash_table[index]

            if content is None:
                self.hash_table[index] = [hash_key, key, value]
                self.length += 1
                if self.length / len(self.hash_table) >= 2 / 3:
                    self._resize()
                return
            elif content[1] == key:
                content[2] = value
                return

            index = (index + 1) % len(self.hash_table)

    def _resize(self) -> None:

        old_table = self.hash_table
        new_table = [None] * len(old_table) * 2

        for content in old_table:
            if content is not None:
                hash_key = hash(content[1])
                index = hash_key % len(new_table)

                while new_table[index] is not None:
                    index = (index + 1) % len(new_table)

                new_table[index] = content

        self.hash_table = new_table

    def __getitem__(self, key: Any) -> Any:
        hash_key = hash(key)
        index = hash_key % len(self.hash_table)

        for _ in range(len(self.hash_table)):
            content = self.hash_table[index]
            if content is None:
                raise KeyError(key)
            elif content[1] == key:
                return content[2]

            index = (index + 1) % len(self.hash_table)

        raise KeyError(key)

    def __len__(self) -> int:
        return self.length
