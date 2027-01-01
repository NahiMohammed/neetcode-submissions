class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        dic = {}
        dic[1] = [1]

        i = 2
        while i<=numRows :
            l = [1]
            for j in range(1,i-1) :
                l.append(dic[i-1][j-1]+dic[i-1][j])
            l.append(1)
            dic[i] = l
            i+=1
   
        return [v for v in dic.values()]

        