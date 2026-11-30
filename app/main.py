class Dictionary:
    def __init__(self) -> None:
        self.__table = [[]]
        self.__size = 0

    def __setitem__(self, key: object, value: object) -> None:
        index = hash(key) % len(self.__table)
        for position, (stored_key, _) in enumerate(self.__table[index]):
            if stored_key == key:
                self.__table[index][position] = (key, value)
                return
        self.__table[index].append((key, value))
        self.__size += 1

    def __getitem__(self, key: object) -> object:
        index = hash(key) % len(self.__table)
        for stored_key, stored_value in self.__table[index]:
            if stored_key == key:
                return stored_value
        raise KeyError(key)

    def __len__(self) -> int:
        return self.__size
