# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        res = []
        def inorder(root) :
            nonlocal res
            if not root :
                return 
            inorder(root.left)
            res.append(root.val)
            inorder(root.right)
        inorder(root)
        fin = res[-1]-res[-2]
        for i in range(1,len(res)) :
            fin = min(fin,res[i]-res[i-1])
        return fin
            
        
