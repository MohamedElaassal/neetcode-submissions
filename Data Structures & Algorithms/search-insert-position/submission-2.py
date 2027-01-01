class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:

        #nums = [-1,0,2,4,6,8], target = 5

        for i in range(len(nums)):
            if nums[i] >= target:
                return i
        return i + 1        