class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        res = 0
        seen = set()
        for width in range(1, len(nums) + 1):
            curr = deque(nums[:width])

            res += len(set(curr)) ** 2

            for i in range(width, len(nums)):
                curr.popleft()
                curr.append(nums[i])

                res += len(set(curr)) ** 2
        return res
