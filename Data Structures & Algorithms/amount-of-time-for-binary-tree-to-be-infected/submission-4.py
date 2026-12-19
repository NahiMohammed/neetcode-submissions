class Solution:
    def amountOfTime(self, root: Optional[TreeNode], start: int) -> int:
        ans = 0

        def dfs(node):
            nonlocal ans
            if not node:
                return 0
            l, r = dfs(node.left), dfs(node.right)

            if node.val == start:
                ans = max(l, r)          # infection spreading down from start
                return -1                # distance 1 for the parent

            if l >= 0 and r >= 0:        # start not below: return height
                return max(l, r) + 1

            # start is on one side: distance to start + height of the other side
            dist = -min(l, r)
            ans = max(ans, dist + max(l, r))
            return min(l, r) - 1

        dfs(root)
        return ans