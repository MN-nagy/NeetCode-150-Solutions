# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        memo = set()
        while head:
            if head in memo: return True
            memo.add(head)
            head = head.next
        return False




# apperantly we can only have a loop every other node, so n->y->x->n , you can't have n->y->n
# this make this an answer


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast: return True
        return False
