class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        leftSum = 0
        total = sum(nums)
        for i in range(len(nums)):
            if total - nums[i] - leftSum == leftSum:
                return i
            leftSum += nums[i]     

        return -1