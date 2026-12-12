class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        occ= [len(words[0])]*26
        for w in words :
            print(occ)
            freq = Counter(w)
            arr = [freq[chr(i)] for i in range(ord('a'), ord('z') + 1)]   
            for i  in range(26) :
                occ[i] = min(occ[i] , arr[i]) 
        res =[]
        print(occ)
        for i in range(26) :
            if occ[i]!=0 :
                for _ in range(occ[i]) :
                    res.append(chr(i+ord("a")))
        return res

        
        