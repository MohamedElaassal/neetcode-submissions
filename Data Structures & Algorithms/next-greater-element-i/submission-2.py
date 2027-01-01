class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
            hash_map = {}
            out = [-1] * len(nums1)
            for i, v in enumerate(nums1):
                hash_map[v] = i

            for i in range(len(nums2)):
                if nums2[i] in hash_map:
                    for j in range(i + 1, len(nums2)):
                        if nums2[j] > nums2[i]:
                            idx = nums2[j]
                            out[hash_map[nums2[i]]] = idx
                            break
   

            return out    