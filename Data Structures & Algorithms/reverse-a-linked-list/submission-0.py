# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        arr = []
        tmp = head
        while tmp:
            arr.append(tmp.val)
            tmp = tmp.next 

        arr.reverse()
        new_head = ListNode(arr[0])
        current = new_head
        for i in range(1, len(arr)):
            current.next = ListNode(arr[i])
            current = current.next
        return new_head           

        