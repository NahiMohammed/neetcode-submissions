# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: Optional[TreeNode]) -> int:
        res =  0 
        if not root :
            return res
        q= deque([(root,[root.val])])
        while q :
            node , path = q.popleft()
            if not node.left and not node.right :
                res+=sum(bit * 2**i for i, bit in enumerate(reversed(path)))
            else :
                if node.left :
                    q.append((node.left,path+[node.left.val]))
                if node.right :
                    q.append((node.right,path + [node.right.val]))
        return res
        
