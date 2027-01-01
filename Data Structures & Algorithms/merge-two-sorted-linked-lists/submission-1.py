# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        arr1 = []
        arr2 = []
        arr = []
        tmp1 = list1
        tmp2 = list2
        while list1 :
            arr1.append(list1.val)
            list1 = list1.next
        while list2:
            arr2.append(list2.val)
            list2 = list2.next  

        i, j, ii, jj, k = 0, 0, len(arr1) - 1, len(arr2) - 1, 0    
        while i <= ii and j <= jj:
            if arr1[i] < arr2[j]:
                arr.append(arr1[i])
                i += 1
            else:
                arr.append(arr2[j])
                j += 1
            k += 1    
        while i <= ii:
            arr.append(arr1[i])
            k += 1
            i +=1
        while j <= jj:
            arr.append(arr2[j])
            k += 1
            j += 1

        #turn the sorted array into a linkedList
        if not arr:
            return None
        new_head = ListNode(arr[0])
        curr = new_head

        for i in range(1, len(arr)):
            curr.next = ListNode(arr[i])
            curr = curr.next

        return new_head    


