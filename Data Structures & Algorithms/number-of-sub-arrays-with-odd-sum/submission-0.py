class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        count = {0 : 1}
        prefix = res = 0  
        for i in range(len(arr)) : 
            prefix = (prefix+arr[i])%2
            res+=count.get(1-prefix, 0)
            count[prefix] = count.get(prefix, 0)+ 1 
        return res
        