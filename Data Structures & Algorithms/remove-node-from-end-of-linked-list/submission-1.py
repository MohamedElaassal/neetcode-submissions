# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def reverse(head):
     prev, curr = None, head

     while curr:
        tmp = curr.next
        curr.next = prev
        prev = curr
        curr = tmp
     return prev   


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        last = reverse(head)

        if n == 1:
            last = last.next

        else:
            counter = 1
            tmp = last

            while counter < n - 1:
                tmp = tmp.next
                counter += 1

            tmp.next = tmp.next.next

        return reverse(last)      
