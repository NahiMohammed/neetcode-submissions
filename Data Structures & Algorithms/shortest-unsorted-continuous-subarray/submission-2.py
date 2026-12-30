class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        if len(nums)>1 :

            copy = nums.copy()
            copy.sort()
            l = 0 
            r = len(copy)-1
            while l<r and nums[l] == copy[l] :
                if nums[l] == copy[l] :
                    l+=1

            while l<=r and nums[r]==copy[r]:

                if nums[r]==copy[r] :
                    r-=1
            return r-l+1
        return 0
        
