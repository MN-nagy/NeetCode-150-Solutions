# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        group_prev = dummy = ListNode(0, head)
        while True:
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            group_next_head = kth.next

            prev = group_next_head
            curr = group_prev.next
            while curr != group_next_head:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            prev_group_tail = group_prev.next
            group_prev.next = prev
            group_prev = prev_group_tail
