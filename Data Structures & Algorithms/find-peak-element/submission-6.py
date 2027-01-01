class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        #O(log(n)) -> is binary search

        #[1,2,1,3,4,5,8],x
        #[1,2,1]
        #[4,5,8]
        #we should search in the right portion, why:
        #we have 4 > 3, there are two remaining options:
        # 5 > rightNei or 5 < rightNei
        # 5 < rightNei

        #l = 0, r = len(nums) - 1, mid = (l + r) // 2
        #mid = 3, nums[mid] == 3
        l, r = 0, len(nums) - 1
  
        while l <= r:
            mid = (l + r) // 2
            if (mid - 1 < 0 or nums[mid] > nums[mid - 1]) and (mid + 1 == len(nums) or nums[mid] > nums[mid + 1]):
                return mid

            if nums[mid] < nums[mid + 1]:
                l = mid + 1
            else:
                r = mid - 1

     






        