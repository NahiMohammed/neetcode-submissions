class Solution:
    def constructFromPrePost(self, preorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        def build(pre, post):
            if not pre:
                return None
            node = TreeNode(pre[0])
            if len(pre) > 1:
                size = post.index(pre[1]) + 1
                node.left = build(pre[1 : size + 1], post[:size])
                node.right = build(pre[size + 1 :], post[size:-1])
            return node

        return build(preorder, postorder)
