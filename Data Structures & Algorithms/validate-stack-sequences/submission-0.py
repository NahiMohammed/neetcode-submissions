class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        stack = []
        i = 0

        for x in pushed:
            stack.append(x)
            while stack and stack[-1] == popped[i]:
                stack.pop()
                i += 1

        return not stack



















        """
        stack=[]
        j=0
        i=0
        while j <len(pushed) :
            while stack and stack[-1]==popped[i]:
                stack.pop()
                i+=1
            stack.append(pushed[j])
            j+=1
        while stack and stack[-1]==popped[i]:
                stack.pop()
                i+=1
        return not stack

        stack = []
        i = 0

        for x in pushed:
            stack.append(x)
            while stack and stack[-1] == popped[i]:
                stack.pop()
                i += 1

        return not stack
                """
        