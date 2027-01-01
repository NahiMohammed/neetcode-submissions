class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        values = defaultdict(int)
        curr_max = 0
        def backtracking(i,xor) :
            nonlocal curr_max
            if i == len(nums) :
                values[xor]+=1
                curr_max=max(curr_max,xor)
                return 

            backtracking(i+1,xor|nums[i])
            backtracking(i+1,xor)
            
        backtracking(0 , 0)
        return values[curr_max]
