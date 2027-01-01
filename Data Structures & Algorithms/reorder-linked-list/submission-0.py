class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr = []
        curr = head

        while curr:
            arr.append(curr.val)
            curr = curr.next

        l, r = 0, len(arr) - 1
        new = []

        while l <= r:
            new.append(arr[l])
            l += 1

            if l <= r:
                new.append(arr[r])
                r -= 1

        dummy = newL = ListNode()

        for n in new:
            newL.next = ListNode(n)
            newL = newL.next

        curr = head
        newL = dummy.next

        while curr:
            curr.val = newL.val
            curr = curr.next
            newL = newL.next