class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        need = Counter()

        for word in words2:
            count = Counter(word)
            for char, freq in count.items():
                need[char] = max(need[char], freq)

        res = []

        for word in words1:
            count = Counter(word)

            if all(count[c] >= freq for c, freq in need.items()):
                res.append(word)

        return res