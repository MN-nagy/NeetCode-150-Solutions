# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        if not head:
            return head

        curr = head
        while curr:
            copy = Node(curr.val, curr.next, None)
            curr.next = copy
            curr = copy.next

        curr = head
        while curr:
            copy = curr.next
            if curr.random:
                copy.random = curr.random.next
            curr = copy.next

        curr = head
        c_curr = head.next
        while curr:
            copy = curr.next
            curr.next = copy.next

            if curr.next:
                copy.next = curr.next.next

            curr = curr.next


        return c_curr




# hash map solution
class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        if not head: return head

        curr = head
        hash_map = {}
        while curr:
            hash_map[curr] = Node(curr.val, None, None)
            curr = curr.next


        curr = head
        while curr:
            copy = hash_map[curr]
            copy.next = hash_map.get(curr.next)
            copy.random = hash_map.get(curr.random)
            curr = curr.next

        return hash_map[head]
