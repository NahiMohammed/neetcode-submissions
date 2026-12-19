# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def amountOfTime(self, root: Optional[TreeNode], start: int) -> int:
        adja = defaultdict(list)
        q= deque([root]) 
        prev = None 
        while q  :
            for _ in range(len(q)):
                
                node=q.popleft()

                if node.left :
                    q.append(node.left)
                    adja[node.val].append(node.left.val)
                    adja[node.left.val].append(node.val)
                if node.right :
                    q.append(node.right)
                    adja[node.val].append(node.right.val)
                    adja[node.right.val].append(node.val)
        q = deque([start])
        infected = set()
        infected.add(start)
        time = -1

        while q :
            
            time+=1
            for _ in range(len(q)):
                n=q.popleft()
                for ad in adja[n] :
                    if ad not in infected :
                        q.append(ad)
                        infected.add(ad)

        return time
            
