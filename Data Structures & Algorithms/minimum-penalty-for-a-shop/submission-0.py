class Solution:
    def bestClosingTime(self, customers: str) -> int:
        n = len(customers)
        res = [0]*(n+1)
        prefixN = [0]*(n+1)
        suffixY = [0]*(n+1)

        # prefix N (open sans clients)
        for i in range(1, n+1):
            prefixN[i] = prefixN[i-1] + (1 if customers[i-1] == "N" else 0)

        # suffix Y (closed avec clients)
        for i in range(n-1, -1, -1):
            suffixY[i] = suffixY[i+1] + (1 if customers[i] == "Y" else 0)

        for i in range(n+1):
            res[i] = prefixN[i] + suffixY[i]

        return res.index(min(res))
