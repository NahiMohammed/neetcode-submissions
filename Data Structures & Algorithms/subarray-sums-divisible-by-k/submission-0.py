class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        count = {0: 1}
        prefix = res = 0
        for n in nums:
            prefix = (prefix + n) % k
            res += count.get(prefix, 0)
            count[prefix] = count.get(prefix, 0)+1
        return res