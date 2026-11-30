# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head==None:
            return
        cur = head
        prev = None
        nxt= cur.next
        while cur!=None:
            cur.next=prev
            prev=cur
            cur=nxt
            if nxt != None:
                nxt=nxt.next
        return prev
        