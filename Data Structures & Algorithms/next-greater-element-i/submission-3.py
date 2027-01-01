class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        stack = []
        res = [-1] * len(nums1)

        for i in range(len(nums2)):
                while stack and nums2[stack[-1]] < nums2[i]:
                    idx = stack.pop()
                    res[nums1.index(nums2[idx])] = nums2[i]

                if nums2[i] in nums1:    
                    stack.append(i)

        return res        