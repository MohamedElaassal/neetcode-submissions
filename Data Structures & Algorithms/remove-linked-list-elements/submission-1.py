# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = new = ListNode()

        while head:
            if head.val != val: 
                new.next = head
                new = new.next
            head = head.next
        new.next = None      

        return dummy.next             