class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        res= []
        freq = Counter(arr1)
        for i in range(len(arr2)) :
            if arr2[i] in freq :
                res.extend([arr2[i]]*freq[arr2[i]])
                del freq[arr2[i]]
        for x in sorted(freq):
            res.extend([x] * freq[x])

        return res
        