# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        q = deque([root]) 
        while q  :
            sub  = 0
            for _ in range(len(q)) :
                node = q.popleft()
                sub+=node.val
                if node.left :
                    q.append(node.left)
                if node.right :
                    q.append(node.right)
            res.append(sub)
        res.sort(reverse=True)
        return res[k-1] if k<=len(res) else -1
        