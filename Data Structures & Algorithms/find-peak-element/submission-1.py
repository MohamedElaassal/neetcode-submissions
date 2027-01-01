class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            #[5,4,3]
            if (mid - 1 < 0 or nums[mid] > nums[mid - 1]) and (mid + 1 == len(nums) or nums[mid] > nums[mid + 1]):
                return mid

            elif nums[mid] < nums[mid + 1]: #search in the right
                left = mid + 1

            else: #search in the left   
                right = mid - 1

        return -1             
        