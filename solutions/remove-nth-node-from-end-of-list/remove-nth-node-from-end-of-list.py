# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dum=ListNode(0,head)
        fp=sp=dum
        for _ in range(n+1):
            fp=fp.next
        while fp:
            fp=fp.next
            sp=sp.next
        sp.next=sp.next.next
        return dum.next
    