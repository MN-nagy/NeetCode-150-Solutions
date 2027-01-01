# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


from collections import deque


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root: return 0
        q = deque([(root, root.val)])
        ans = 1
        while q:
            for _ in range(len(q)):
                curr, curr_v = q.popleft()
                if curr.left:
                    if curr.left.val >=  curr_v: ans+=1
                    q.append((curr.left, max(curr.left.val, curr_v)))
                if curr.right:
                    if curr.right.val >= curr_v: ans += 1
                    q.append((curr.right, max(curr.right.val, curr_v)))
        return ans
