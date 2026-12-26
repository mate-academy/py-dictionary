import math


class Node:
    def __init__(
            self,
            node_key: any,
            node_hash: int,
            node_value: any
    ) -> None:
        self.node_key = node_key
        self.node_hash = node_hash
        self.node_value = node_value


class Dictionary:
    def __init__(self) -> None:
        self.length = 0
        self.nodes = [None] * 8
        self.capacity = 8

    def resize(self) -> None:
        self.nodes.extend([None] * self.capacity)
        collected_nodes = []
        for position in range(self.capacity):
            if self.nodes[position] is not None:
                collected_nodes.append(self.nodes[position])
                self.nodes[position] = None
        self.capacity *= 2
        self.length = 0
        for node in collected_nodes:
            index = node.node_hash % self.capacity
            node_at_index = self.nodes[index]
            if node_at_index is None:
                self.nodes[index] = node
                self.length += 1
            elif (node_at_index.node_key == node.node_key):
                self.nodes[index] = node
            else:
                slot_found = False
                next_index = index
                nr_probes = 0
                while slot_found is False and nr_probes < self.capacity:
                    next_index = next_index + 1
                    if next_index == self.capacity:
                        next_index = 0
                    if self.nodes[next_index] is None:
                        slot_found = True
                        self.nodes[next_index] = node
                        self.length += 1
                    elif self.nodes[next_index].node_key == node.node_key:
                        slot_found = True
                        self.nodes[next_index] = node
                    nr_probes += 1

    def __setitem__(self, key: any, value: any) -> None:
        if self.length > math.floor((2 / 3) * self.capacity):
            self.resize()
        key_hash = hash(key)
        index = key_hash % self.capacity
        node_at_index = self.nodes[index]
        if node_at_index is None:
            self.nodes[index] = Node(key, key_hash, value)
            self.length += 1
        elif (node_at_index.node_key == key):
            self.nodes[index] = Node(key, key_hash, value)
        else:
            slot_found = False
            next_index = index
            while slot_found is False:
                next_index = next_index + 1
                if next_index == self.capacity:
                    next_index = 0
                node_at_index = self.nodes[next_index]
                if node_at_index is None:
                    slot_found = True
                    self.nodes[next_index] = Node(key, key_hash, value)
                    self.length += 1
                elif node_at_index.node_key == key:
                    slot_found = True
                    self.nodes[next_index] = Node(key, key_hash, value)

    def __getitem__(self, key: any) -> any:
        key_hash = hash(key)
        index = key_hash % self.capacity
        node_at_index = self.nodes[index]
        if (node_at_index is not None and node_at_index.node_key == key):
            return node_at_index.node_value
        else:
            next_index = index
            while True:
                next_index = next_index + 1
                if next_index == index:
                    raise KeyError(f"{key} not found")
                if next_index == self.capacity:
                    next_index = 0
                node_at_index = self.nodes[next_index]
                if (node_at_index is not None
                        and node_at_index.node_key == key):
                    return node_at_index.node_value

    def __len__(self) -> int:
        return self.length
