# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root :
            return True

        q = deque([root.left , root.right])
        while q : 
            l=0
            r=len(q)-1
            n=len(q)
            while l<r :
                n_l = q[l]
                n_r = q[r]
                if not n_l :
                    if n_r :
                        return False
                if not n_r :
                    if n_l :
                        return False
                if n_r and n_l :
                    if n_r.val!=n_l.val :
                        return False
                l+=1
                r-=1
            for i in range(n) :
                n=q.popleft()
                if n :
                    q.append(n.left)
                    q.append(n.right)
        return True
                

            


        