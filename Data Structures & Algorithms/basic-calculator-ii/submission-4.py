class Solution:
    def calculate(self, s: str) -> int:
        st = []
        i = 0

        while i < len(s):
            if s[i] == " ":
                i += 1
                continue

            if s[i].isdigit():
                num = 0
                while i < len(s) and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i += 1
                st.append(num)

            elif s[i] == "*":
                i += 1
                while s[i] == " ":
                    i += 1
                num = 0
                while i < len(s) and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i += 1

                st[-1] *= num

            elif s[i] == "/":
                i += 1
                while s[i] == " ":
                    i += 1
                num = 0
                while i < len(s) and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i += 1

                a = st.pop()
                st.append(abs(a) // num * (1 if a >= 0 else -1))

            else:
                st.append(s[i])
                i += 1

        res = 0
        sign = 1

        for x in st:
            if x == "+":
                sign = 1
            elif x == "-":
                sign = -1
            else:
                res += sign * x

        return res