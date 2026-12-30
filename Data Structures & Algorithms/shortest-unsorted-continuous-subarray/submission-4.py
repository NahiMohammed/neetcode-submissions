class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        max_seen = float('-inf')
        right = -1

        for i in range(len(nums)):
            if nums[i] < max_seen:
                right = i
            else:
                max_seen = nums[i]

        min_seen = float('inf')
        left = -1

        for i in range(len(nums) - 1, -1, -1):
            if nums[i] > min_seen:
                left = i
            else:
                min_seen = nums[i]

        return 0 if right == -1 else right - left + 1