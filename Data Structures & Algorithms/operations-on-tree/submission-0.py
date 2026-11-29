class LockingTree:
    def __init__(self, parent: List[int]):
        self.parent = parent 
        self.isLocked = [0]*len(self.parent)
        self.locked_by = {}
        self.childs= defaultdict(list)
        for i,father in enumerate(parent) :
            if father!=-1 :
                self.childs[father].append(i)



    def lock(self, num: int, user: int) -> bool:
        if self.isLocked[num]==1 :
            return False
        else :
            self.isLocked[num] = 1
            self.locked_by[num] = user
        return True

    def unlock(self, num: int, user: int) -> bool:
        if self.locked_by.get(num) == user:
            self.isLocked[num] = 0 
            del self.locked_by[num] 
            return True
        return False
    def upgrade(self, num: int, user: int) -> bool:
        is_unlocked = self.isLocked[num]==0
        if not is_unlocked :
            return False
        ancestors = set()
        num1 = num 
        while self.parent[num1]!=-1 :
            if self.isLocked[self.parent[num1]] == 1 :
                return False 
            num1 = self.parent[num1]
        flag = False 
        q= deque(self.childs[num])
        while q :
            node = q.popleft()
            if self.isLocked[node]==1 :
                flag = True 
                break 
            if len(self.childs[node])>0 :
                q.extend(self.childs[node])

        if not flag :
            return False 
        else :
            self.isLocked[num] = 1 
            self.locked_by[num] = user 
            q= deque(self.childs[num])
            while q  :
                node = q.popleft()
                if self.isLocked[node]==1  :
                    self.isLocked[node] = 0 
                    del self.locked_by[node] 
                if  len(self.childs[node])>0 :
                    q.extend(self.childs[node])

        return True

        
