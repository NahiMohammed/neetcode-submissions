class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        n=len(nums[0])
        binary=["0","1"]
        subset=[]

        res=[]
        def b():
            if res :
                return

            if len(subset)==n :
                a="".join(subset) 
                if a not in nums :
                    res.append(a)
                return
            for i in binary  :
                subset.append(i)
                b()
                subset.pop()
        b()
        
        return res[0]
        