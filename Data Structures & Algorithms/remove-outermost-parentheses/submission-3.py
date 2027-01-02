class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        res= []
        i = 0 
        st = []
        for j , x in enumerate(s) :

            if x == ")" :
                if  st and st[-1]=="(" :
                    st.pop()
                if  st==[] and j!=0:
                    res.append(s[i:j+1])
                    i=j+1
            else :
                st.append("(")

        return ''.join(x[1:-1] for x in res)
        
