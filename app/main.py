class Dictionary:
    def __init__(self) -> None:
        self.__table = [[] for _ in range(10)]
        self.__size = 0

    def _resize(self) -> None:
        old_table = self.__table
        new_table = [[] for _ in range(len(old_table) * 2)]
        for bucket in old_table:
            for key, key_hash, value in bucket:
                index = key_hash % len(new_table)
                new_table[index].append((key, key_hash, value))
        self.__table = new_table

    def __setitem__(self, key: object, value: object) -> None:
        key_hash = hash(key)
        index = key_hash % len(self.__table)
        for position, (stored_key, _, _) in enumerate(self.__table[index]):
            if stored_key == key:
                self.__table[index][position] = (key, key_hash, value)
                return
        self.__table[index].append((key, key_hash, value))
        self.__size += 1

        if self.__size / len(self.__table) > 0.75:
            self._resize()

    def __getitem__(self, key: object) -> object:
        index = hash(key) % len(self.__table)
        for stored_key, stored_hash, stored_value in self.__table[index]:
            if stored_key == key:
                return stored_value
        raise KeyError(key)

    def __len__(self) -> int:
        return self.__size
