# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fp=sp=head
        while fp is not None and fp.next is not None:
            fp=fp.next.next
            sp=sp.next

            if (fp==sp):
                return True
        return False