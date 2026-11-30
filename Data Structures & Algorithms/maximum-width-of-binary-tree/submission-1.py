class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        q = deque([(root, 0)])
        while q:
            first = q[0][1]
            last = q[-1][1]
            res = max(res, last - first + 1)
            for _ in range(len(q)):
                node, i = q.popleft()

                if node.left:
                    q.append((node.left, 2 * i))
                if node.right:
                    q.append((node.right, 2 * i + 1))
        return res