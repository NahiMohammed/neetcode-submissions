class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        nums.sort()
        sub = []
        res= 0
        def backtracking(i) :
            nonlocal res
            if len(sub)!=0 :
                res+=1
            if i>= len(nums) :
                return 
            for j in range(i,len(nums)) :
                can_be_addedd = True 
                for l in range(len(sub)) :
                    if nums[j]-sub[l] == k :
                        can_be_addedd = False 
                if can_be_addedd :
                    sub.append(nums[j])
                    backtracking(j+1)
                    sub.pop()

        backtracking(0)

        return res

        
