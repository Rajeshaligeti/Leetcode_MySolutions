# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        stack=[]
        val=0
        while head is not None:
            stack.append(head.val)
            head=head.next
        newt=None
        while stack or val !=0:
            newt=ListNode(0,newt)
            if stack:
               val+=stack.pop()*2
            newt.val=val%10
            val //=10

        return newt
