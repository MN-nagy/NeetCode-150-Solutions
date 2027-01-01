class DouplyNode:
    def __init__(self, key, val, next, prev) -> None:
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev



class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lookup = {}
        self.head = DouplyNode(0, 0, None, None)
        self.tail = DouplyNode(0, 0, None, None)

        self.head.next =self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next

    def insert_f(self, node):
        self.head.next.prev = node
        node.next = self.head.next
        node.prev = self.head
        self.head.next = node

    def move_front(self, node):
        self.remove(node)
        self.insert_f(node)

    def evict(self):
        node = self.tail.prev
        self.remove(node)
        del self.lookup[node.key]


    def get(self, key: int) -> int:
        if key in self.lookup:
            node = self.lookup[key]
            self.move_front(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        if key in self.lookup:
            node = self.lookup[key]
            node.val = value
            self.move_front(node)
        else:
            node = DouplyNode(key, value, None, None)
            if len(self.lookup) == self.capacity:
                self.evict()

            self.insert_f(node)
            self.lookup[key] = node
