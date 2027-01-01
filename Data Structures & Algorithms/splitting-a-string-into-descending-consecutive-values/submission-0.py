class Solution:
    def splitString(self, s: str) -> bool:
        res=False
        subset=[]
        def b(start):
            #print(f"{subset}; {start}")
            nonlocal res
            if res :
                return
            if start==len(s) :
                if len(subset)>1:
                    res=True
                return
            for end in range(start+1,len(s)+1) :

                if not subset or int(subset[-1])-int(s[start:end])==1:
                    subset.append(s[start:end])
                    b(end)
                    subset.pop()
        b(0)
        return res