# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head is None:
            return None
        a=head
        count=1
        while a.next:
            a=a.next
            count+=1
        k=k%count
        if k==0:
            return head
        pos=count-k
        i=0
        a=head
        b=head
        while i<pos:
            b=a
            a=a.next
            i+=1
        b.next=None
        b=a
        while a.next:
            a=a.next
        a.next=head
        return b


            