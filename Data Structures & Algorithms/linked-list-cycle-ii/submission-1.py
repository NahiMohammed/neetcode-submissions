# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head :
            return None
        seen = set()
        curr = head
        while curr.next not in seen and curr.next :
            seen.add(curr)
            curr=curr.next
        if curr.next in seen :
            return curr.next 
        return None