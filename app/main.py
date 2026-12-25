import math


class Node:
    def __init__(self, key, hash, value):
        self.key = key
        self.hash = hash
        self.value = value


class Dictionary:
    def __init__(self):
        self.length = 0
        self.nodes = [None] * 8
        self.capacity = 8

    def __setitem__(self, key: any, value: any) -> None:

        if self.length > math.floor((2 / 3) * self.capacity):

            current_nodes = []
            self.nodes.extend([None] * self.capacity)
            for i in range(self.capacity):
                if self.nodes[i] is not None:
                    current_nodes.append(self.nodes[i])
                    self.nodes[i] = None

            self.capacity *= 2
            self.length = 0

            for node in current_nodes:
                index = node.hash % self.capacity
                if self.nodes[index] is None:
                    self.nodes[index] = node
                    self.length += 1
                else:
                    for i in range(self.capacity):
                        if self.nodes[i] is None:
                            self.nodes[i] = node
                            break
                    self.length += 1

        hash_key = hash(key)
        key_already_exists = False

        for i in range(self.capacity):
            if self.nodes[i] is not None and self.nodes[i].key == key:
                key_already_exists = True
                self.nodes[i] = Node(key, hash_key, value)

        if key_already_exists is False:
            index = hash_key % self.capacity
            if self.nodes[index] is None:
                self.nodes[index] = Node(key, hash_key, value)
                self.length += 1
            else:
                for i in range(self.capacity):
                    if self.nodes[i] is None:
                        self.nodes[i] = Node(key, hash_key, value)
                        break
                self.length += 1

    def __getitem__(self, key: any) -> any:
        for i in range(self.capacity):
            if self.nodes[i] is not None and self.nodes[i].key == key:
                return self.nodes[i].value
        raise KeyError

    def __len__(self):
        return self.length
