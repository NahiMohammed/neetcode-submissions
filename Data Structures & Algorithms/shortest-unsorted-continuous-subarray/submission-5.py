class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = 0, -1
        max_seen, min_seen = nums[0], nums[-1]
        for i in range(n):
            max_seen = max(max_seen, nums[i])
            if nums[i] < max_seen:
                right = i
            j = n - 1 - i
            min_seen = min(min_seen, nums[j])
            if nums[j] > min_seen:
                left = j
        return right - left + 1
