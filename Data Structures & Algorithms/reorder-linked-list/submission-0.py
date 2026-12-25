# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #LL is empty
        if not head:
            return

        #FIND MIDDLE
        slow=head
        fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next

        #REVERSE SECOND HALF    
        second=slow.next
        first=head
        slow.next=None

        prev=None
        while second:
            next_node=second.next
            second.next=prev
            prev=second
            second=next_node

        #MERGE TWO HALFS
        second=prev
        while second:
            tmp1,tmp2=first.next,second.next
            first.next=second
            second.next=tmp1
            first=tmp1
            second=tmp2
        


        