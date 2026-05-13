# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        fp=sp=head
        while fp and fp.next:
            fp=fp.next.next
            sp=sp.next
            if (fp==sp):
                while head!=sp:
                    head=head.next
                    sp=sp.next
                return head
        return None