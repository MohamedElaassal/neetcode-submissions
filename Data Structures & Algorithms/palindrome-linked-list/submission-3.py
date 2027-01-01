# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        #first step is reach the middle point:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #reverse the second part of the linkedList:
        prev, curr = None, slow

        while slow:
            tmp = slow.next
            slow.next = prev
            prev = slow
            slow = tmp

        #now iterate using left and right pointers:
        left, right = head, prev

        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next

        return True           







