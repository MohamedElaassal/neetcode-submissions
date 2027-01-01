class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i, j = 0, 0
        if m == 0:
            nums1[:] = nums2
            return
        nums3 = []
        while i < m and j < n:
            if nums1[i] < nums2[j]:
                nums3.append(nums1[i])
                i +=1
            else:
                nums3.append(nums2[j])
                j +=1
            print(nums3)    
        if i < m:
            nums3.extend(nums1[i:m])                        
        if j < n:
            nums3.extend(nums2[j:n])
        print(nums3)
        nums1[:] = nums3            