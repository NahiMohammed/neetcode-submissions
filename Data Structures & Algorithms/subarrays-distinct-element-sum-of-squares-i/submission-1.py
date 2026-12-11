from collections import defaultdict
from typing import List

class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        res = 0
        n = len(nums)

        for i in range(n):
            freq = defaultdict(int)
            distinct = 0

            for j in range(i, n):
                freq[nums[j]] += 1

                if freq[nums[j]] == 1:
                    distinct += 1

                res += distinct ** 2

        return res