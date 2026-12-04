from collections import deque

class Solution:
    def isEvenOddTree(self, root: Optional[TreeNode]) -> bool:
        def even_level_ok(vals):
            for i in range(len(vals)):
                if vals[i] % 2 == 0:                  # must be odd
                    return False
                if i > 0 and vals[i] <= vals[i - 1]:  # must strictly increase
                    return False
            return True

        def odd_level_ok(vals):
            for i in range(len(vals)):
                if vals[i] % 2 == 1:                  # must be even
                    return False
                if i > 0 and vals[i] >= vals[i - 1]:  # must strictly decrease
                    return False
            return True

        queue = deque([root])
        level = 0
        while queue:
            vals = []
            for _ in range(len(queue)):
                node = queue.popleft()
                vals.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            if level % 2 == 0:
                if not even_level_ok(vals):
                    return False
            else:
                if not odd_level_ok(vals):
                    return False
            level += 1

        return True