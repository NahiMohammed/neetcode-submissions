class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        s = set(['a', 'e', 'i', 'o', 'u'])
        pre = [0]*len(words)
        [1 , 1 , 2 , 3 ,4]
        for i in range(len(words)) :
            if words[i][0] in s and words[i][-1] in s :
                if i==0 :
                    pre[i] = 1 
                else :
                    pre[i] =pre[i-1]+1 
            else :
                if i!=0 :
                    pre[i]=pre[i-1]
        res =[]
        print(pre)
        for q in queries :
            if q[0]!=0 :

                res.append(pre[q[1]]-pre[q[0]-1])
            else :
                res.append(pre[q[1]])
        return res
