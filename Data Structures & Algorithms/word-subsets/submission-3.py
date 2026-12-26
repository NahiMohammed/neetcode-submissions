class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        need = [0] * 26

        for word in words2:
            count = [0] * 26

            for c in word:
                count[ord(c) - ord('a')] += 1

            for i in range(26):
                need[i] = max(need[i], count[i])

        res = []

        for word in words1:
            count = [0] * 26

            for c in word:
                count[ord(c) - ord('a')] += 1

            if all(count[i] >= need[i] for i in range(26)):
                res.append(word)

        return res