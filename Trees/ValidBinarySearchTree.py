# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, node, lower, upper):
        if not node: return True
        if not lower < node.val < upper: return False
        return self.helper(node.left, lower, node.val) and self.helper(node.right, node.val, upper)



    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root: return True
        return self.helper(root, float("-inf"), float("inf"))


from collections import deque


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root: return True
        q = deque([(root, float("-inf"), float("inf"))])
        while q:
            curr, lower, upper = q.popleft()
            if not lower < curr.val < upper: return False
            if curr.left:
                q.append((curr.left, lower, curr.val))
            if curr.right:
                q.append((curr.right, curr.val, upper))

        return True

