class Solution:
    def findDuplicateSubtrees(self, root: Optional[TreeNode]) -> List[Optional[TreeNode]]:
        count = defaultdict(int)
        mapId = {}
        res = []
        def dfs(root) :
            if not root :
                return -1 
            cur_id = (dfs(root.left) , root.val , dfs(root.right))

            if cur_id not in mapId :
                mapId[cur_id] = len(mapId) + 1 
            ID = mapId[cur_id] 
            if count[ID] == 1 :
                res.append(root)
            count[ID]+=1
            return ID

        dfs(root) 
        return res
