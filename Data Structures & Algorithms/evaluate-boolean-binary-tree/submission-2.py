class Solution:
    def evaluateTree(self, root: TreeNode | None) -> bool:
        stack = [(root, False)]
        values = {}

        while stack:
            node, visited = stack.pop()

            if node.val in (0, 1):
                values[node] = bool(node.val)

            elif not visited:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))

            else:
                left = values[node.left]
                right = values[node.right]

                if node.val == 2:
                    values[node] = left or right
                else:  # node.val == 3
                    values[node] = left and right

        return values[root]
