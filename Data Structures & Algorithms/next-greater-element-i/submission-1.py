class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        m1 = {}
        out = [-1] * len(nums1)
        for idx, value in enumerate(nums1):
            m1[value] = idx

        stack = []

        for i in range(len(nums2)):
            curr = nums2[i]
            while stack and stack[-1] < curr:
                val = stack.pop()
                idx = m1[val]
                out[idx] = curr
            if curr in m1:
                stack.append(curr)        

        return out

