class Solution:
    def smallestNumber(self, pattern: str) -> str:
        res=[]
        subset=[]
        s=set()
        def backtracking(last,idx):

            if len(subset)==len(pattern)+1:
                res.append("".join(str(x) for x in subset))
                return    

            ptrn=pattern[idx]
            if ptrn=="I":
                for i in range(last+1,10):

                    if i not in s:
                        s.add(i)                      
                        subset.append(i)
                        backtracking(i,idx+1)
                        subset.pop()
                        s.remove(i)
            else :
                for i in range(last-1,0,-1):

                    if i not in s:
                        s.add(i)
                        subset.append(i)
                        backtracking(i,idx+1)
                        subset.pop()
                        s.remove(i)



        for i in range(1,10):
            s.add(i)
            subset.append(i)
            backtracking(i,0)
            subset.pop()
            s.remove(i)
        res.sort()
        return res[0] 
