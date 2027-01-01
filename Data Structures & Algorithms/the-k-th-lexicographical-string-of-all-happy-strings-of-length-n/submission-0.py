class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        res = []
        path = []

        def backtrack():
            if len(path) == n:
                res.append("".join(path))
                return

            for c in "abc":
                if not path or path[-1] != c:
                    path.append(c)
                    backtrack()
                    path.pop()


        backtrack()

        return res[k - 1] if k <= len(res) else ""