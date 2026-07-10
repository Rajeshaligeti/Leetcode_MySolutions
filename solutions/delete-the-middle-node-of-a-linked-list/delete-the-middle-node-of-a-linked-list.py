# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head.next:
            return None
        sl=head
        fst=sl.next.next
        while fst and fst.next:
            sl=sl.next
            fst=fst.next.next
        sl.next=sl.next.next
        return head