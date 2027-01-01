class Solution:
    def numTilePossibilities(self, titles: str) -> int:
        used=[False]*len(titles)
        sub=[]
        res=0
        titles = sorted(titles)
        
        def backtracking():
            nonlocal res
            if len(sub)>=1 :
                res+=1
                if len(sub)==len(titles) :
                    return 


            for i in range(len(titles)):
                if i>0 and titles[i]==titles[i-1] and not used[i-1] :
                    continue
                if not used[i]:
                    used[i]=True
                    sub.append(titles[i])
                    backtracking()
                    sub.pop()
                    used[i]=False
        backtracking()
        return res
            

