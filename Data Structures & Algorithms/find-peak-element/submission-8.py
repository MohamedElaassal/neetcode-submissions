class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if (m - 1 < 0 or nums[m] > nums[m - 1]) and (m + 1 == len(nums) or nums[m] > nums[m + 1]):
                return m

            elif nums[m] < nums[m + 1]:
                l = m + 1

            else:
                r = m - 1

        return m                
     
     






        