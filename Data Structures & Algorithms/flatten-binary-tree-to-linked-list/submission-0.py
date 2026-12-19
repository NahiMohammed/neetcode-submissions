class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        pre = []
        def preorder(node):
            if not node:
                return
            pre.append(node.val)
            preorder(node.left)
            preorder(node.right)

        preorder(root)
        if not root:
            return

        i = 0
        curr = root
        prev = None
        while i < len(pre) and curr:
            curr.val = pre[i]
            curr.left = None
            prev = curr
            curr = curr.right
            i += 1

        while i < len(pre):
            prev.right = TreeNode(pre[i])
            prev = prev.right
            i += 1