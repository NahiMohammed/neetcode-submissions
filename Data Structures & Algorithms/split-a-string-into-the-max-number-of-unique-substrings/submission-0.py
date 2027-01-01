class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        substring = set()
        res = 0 
        def backtracking(start) :
            nonlocal res
            if start == len(s) : 
                res = max(res ,len(substring))
            for end in range(start+1 , len(s)+1) :
                if s[start : end] not in substring :
                    substring.add(s[start : end])
                    backtracking(end)
                    substring.remove(s[start : end])
        backtracking(0) 
        return res
        
