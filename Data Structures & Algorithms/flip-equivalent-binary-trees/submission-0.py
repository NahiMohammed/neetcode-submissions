# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def flipEquiv(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def val(n):
            return n.val if n else -1

        def normalize(n):
            if not n:
                return
            if val(n.left) > val(n.right):
                n.left, n.right = n.right, n.left
            normalize(n.left)
            normalize(n.right)

        def same(a, b):
            if not a or not b:
                return a is b
            return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

        normalize(root1)
        normalize(root2)
        return same(root1, root2) 