class Solution:
    def getDirections(self, root: Optional[TreeNode], startValue: int, destValue: int) -> str:
        ancestors = defaultdict(int)
        val_node = {}
        q=deque([root]) 
        ancestors[root.val] = -1
        while q :
            for _ in range(len(q)) :
                node= q.popleft()
                val_node[node.val] = node
                if node.left :
                    ancestors[node.left.val] = node.val
                    
                    q.append(node.left)
                if node.right :
                    ancestors[node.right.val] = node.val
                    q.append(node.right)

        def lca(p,q) :
            s=set()
            while p!=-1 :
                s.add(p)
                p=ancestors[p]
            while q not in s :
                q=ancestors[q]
            return q
        lowest = lca(startValue, destValue)
        res = []

        if lowest == destValue :
            curr = startValue 
            while curr!=lowest :
                res.append("U")
                curr=ancestors[curr]
            return "".join(res)
        if lowest == startValue :
            q = deque([(val_node[lowest],[])])
            while q :
                node , path =q.popleft()
                if node.val == destValue:
                    return "".join(path)
                if node.left :
                    q.append([node.left,path+["L"]])
                if node.right :
                    q.append([node.right,path+["R"]])
                lowest = lca(startValue, destValue)

        ups = 0
        curr = startValue
        while curr != lowest:
            ups += 1
            curr = ancestors[curr]

        down = []
        curr = destValue
        while curr != lowest:
            parent = val_node[ancestors[curr]]
            down.append("L" if parent.left and parent.left.val == curr else "R")
            curr = parent.val
        down.reverse()

        return "U" * ups + "".join(down)



        
