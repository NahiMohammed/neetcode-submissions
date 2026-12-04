class Solution:
    def pseudoPalindromicPaths(self, root: Optional[TreeNode]) -> int:
        res = 0
        stack = [(root, set())]
        while stack:
            node, odd = stack.pop()
            odd = set(odd)              # own copy, so siblings aren't affected
            if node.val in odd:
                odd.remove(node.val)
            else:
                odd.add(node.val)
            if not node.left and not node.right:
                if len(odd) <= 1:
                    res += 1
            else:
                if node.left:
                    stack.append((node.left, odd))
                if node.right:
                    stack.append((node.right, odd))
        return res