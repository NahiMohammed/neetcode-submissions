# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dic=defaultdict(int)
        curr = head
        while curr :
            dic[curr.val]+=1
            curr = curr.next
        dummy=ListNode(0)
        curr=dummy
        for k , v in dic.items() :
            if v==1 :
                curr.next = ListNode(k)
                curr=curr.next 
        


        return dummy.next
        