# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



class Solution:
    def isSame(self, x: TreeNode | None, y: TreeNode | None) -> bool:
        if not x or not y: return x is y
        if x.val != y.val: return False
        left_same = self.isSame(x.left, y.left)
        right_same = self.isSame(x.right, y.right)
        return left_same and right_same


    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if not root: return root is subRoot
        if not subRoot: return True
        if root.val == subRoot.val and self.isSame(root, subRoot):
            return self.isSame(root, subRoot)
        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)
        return left or right

