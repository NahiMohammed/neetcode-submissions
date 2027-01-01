class Solution:
    def maxLength(self, arr: list[str]) -> int:
        res = 0
        occ = [0] * 26
        def backtracking(i, length):
            nonlocal res
            res = max(res, length)
            if i >= len(arr):
                return
            
            # Check duplicates inside the current string
            if len(set(arr[i])) != len(arr[i]):
                backtracking(i + 1, length)
                return
            
            flag = False
            for c in arr[i]:
                if occ[ord(c) - ord('a')] > 0:
                    flag = True
                    break

            if not flag:
                for c in arr[i]:
                    occ[ord(c) - ord('a')] += 1

                backtracking(i + 1, length + len(arr[i]))

                for c in arr[i]:
                    occ[ord(c) - ord('a')] -= 1

            backtracking(i + 1, length)

        backtracking(0, 0)
        return res


    """
        res=0
        subset=[]
        def backtracking(i):
            nonlocal res 
            if len(subset)>=1:
                local=[]
                for s in subset :
                    local.extend(s)
                c = Counter(local)
                for k,v in c.items() :
                    if v>1 :
                        return 
                res=max(res,len(c))

            if i>=len(arr) :
                return 
                
            subset.append(arr[i])
            backtracking(i+1)

            subset.pop()
            backtracking(i+1)

        backtracking(0)
        return res
    """

        