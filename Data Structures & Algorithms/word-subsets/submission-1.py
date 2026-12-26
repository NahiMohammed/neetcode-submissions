class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        dic= defaultdict(list)
        for i in range(len(words1)) :
            dic[i] = Counter(words1[i])
        res = []

        need = defaultdict(int)
        for i , w in enumerate(words2) :
            occ = Counter(w)
            for k ,v in occ.items() :
                need[k] = max(need[k] , v)
        res =[]
        for i in range(len(words1)) :
            flag = False
            for  k , v in need.items() :
                if flag :
                    break
                if k not in dic[i] or dic[i][k]<v :
                    flag = True 
                    break
            if not flag :
                res.append(words1[i])
        return res

