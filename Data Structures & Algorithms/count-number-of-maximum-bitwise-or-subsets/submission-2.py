class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        
        curr_max = 0
        for x in nums :
            curr_max=curr_max|x
        res = 0 
        def backtracking(i,xor) :
            nonlocal curr_max
            nonlocal res
            if i == len(nums) :
                if xor>=curr_max :
                    res +=1
                return 

            backtracking(i+1,xor|nums[i])
            backtracking(i+1,xor)
            
        backtracking(0 , 0)
        return res
