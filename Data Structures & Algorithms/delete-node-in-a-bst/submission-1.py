# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        res = []
        def preorder(root):
            if not root:
                return []

            return [root.val] + preorder(root.left) + preorder(root.right)
        preorder_list = preorder(root)
        if key in preorder_list :
            preorder_list.remove(key)
        i = 0
        def build(low, high):
            nonlocal i
            if i == len(preorder_list):
                return None
            val = preorder_list[i]
            if not low < val < high:
                return None
            i += 1
            root = TreeNode(val)
            root.left = build(low, val)
            root.right = build(val, high)
            return root
        return build(float('-inf'), float('inf'))
