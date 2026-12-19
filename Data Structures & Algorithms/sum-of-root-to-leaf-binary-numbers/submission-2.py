# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0

        res = 0
        q = deque([(root, 0)])

        while q:
            node, num = q.popleft()
            num = num * 2 + node.val

            if not node.left and not node.right:
                res += num
            else:
                if node.left:
                    q.append((node.left, num))
                if node.right:
                    q.append((node.right, num))

        return res
