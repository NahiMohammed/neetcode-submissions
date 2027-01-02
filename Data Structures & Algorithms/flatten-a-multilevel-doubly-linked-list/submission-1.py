"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        def write(head) :
            res = []
            curr = head 
            while curr :
                res.append(curr.val)
                curr =curr.next
            return res
        st = []
        curr = head
        prev = None
        while curr :
            if curr.child :
                st.append(curr.next)
                curr.next =curr.child
                curr.next.prev = curr 
                curr.child = None
            prev = curr
            curr=curr.next 
        curr = prev
        while st :
            if not st[-1] :
                st.pop()
            else :

                while curr.next :
                    curr = curr.next 
                curr.next = st.pop()
                curr.next.prev = curr
        print(write(head))
                
        return head





















