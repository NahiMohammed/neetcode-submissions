# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        q = deque([(root,0)])
        last_level = -1 
        res = 0
        while q : 
            node , level = q.popleft() 
            if level >last_level :
                res = node.val 
                last_level = level
            if node.left :
                q.append((node.left , level+1))
            if node.right :
                q.append((node.right , level+1))

        return res