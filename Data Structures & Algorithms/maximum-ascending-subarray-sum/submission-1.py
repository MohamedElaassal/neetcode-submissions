class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        s = nums[0]
        maxx = s
        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                s += nums[i]
                maxx = max(maxx, s)            
            else:
                s = nums[i]
        return maxx        

        