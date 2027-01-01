class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        m1 = {}
        out = [-1] * len(nums1)
        for idx, value in enumerate(nums1):
            m1[value] = idx

        for i in range(len(nums2)):
            if nums2[i] not in m1:
                continue

            for j in range(i + 1, len(nums2)):
                if nums2[j] > nums2[i]:
                    idx = m1[nums2[i]]
                    out[idx] = nums2[j]
                    break

        return out

