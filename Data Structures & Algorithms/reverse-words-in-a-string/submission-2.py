class Solution:
    def reverseWords(self, s: str) -> str:
        s = list(s)

        def reverse(i, j):
            while i < j:
                s[i], s[j] = s[j], s[i]
                i += 1
                j -= 1
        reverse(0, len(s) - 1)
        i = 0
        while i < len(s):
            if s[i] == " ":
                i += 1
                continue
            j = i
            while j < len(s) and s[j] != " ":
                j += 1

            reverse(i, j - 1)
            i = j
            
        return " ".join("".join(s).split())