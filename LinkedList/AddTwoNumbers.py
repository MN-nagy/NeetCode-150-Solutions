# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        curr = dummy
        carry = 0
        while l1 or l2 or carry:

            if not l1: v1, nxt1 = 0, None
            else: v1, nxt1 = l1.val, l1.next

            if not l2: v2, nxt2 = 0, None
            else: v2, nxt2 = l2.val, l2.next

            total = v1 + v2 + carry
            curr.next = ListNode(total % 10, None)
            carry = total // 10
            curr = curr.next
            l1, l2 = nxt1, nxt2


        return dummy.next
