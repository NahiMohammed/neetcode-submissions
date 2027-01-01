class Solution:
    def smallestNumber(self, pattern: str) -> str:
        n = len(pattern) + 1
        res = []
        used = [False] * 10

        def backtrack(index, last):
            if index == n:
                return True
            for d in range(1, 10):
                if used[d]:
                    continue
                if index > 0:
                    prev = pattern[index - 1]
                    if prev == "I" and d <= last:
                        continue
                    if prev == "D" and d >= last:
                        continue
                used[d] = True
                res.append(str(d))
                if backtrack(index + 1, d):
                    return True
                res.pop()
                used[d] = False
            return False

        backtrack(0, 0)
        return "".join(res)