class Solution:
    def customSortString(self, order: str, s: str) -> str:
        dic = {}
        for i in range(len(order)) :
            dic[order[i]]=1+len(dic)
        for i in range(26) :
            if chr(ord("a")+i) not in dic :
                dic[chr(ord("a")+i)] = 1+len(dic)
        return ''.join(sorted(s , key = lambda x : dic[x]))
        
