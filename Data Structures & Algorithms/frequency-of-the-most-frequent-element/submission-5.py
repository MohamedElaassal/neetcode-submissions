class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        left = 0
        res = 0
        nums.sort()
        total = 0
        for right in range(len(nums)):
            total += nums[right]
            while left < len(nums) and ((right - left + 1) * nums[right]) > total + k:
                total -= nums[left]
                left += 1

            res = max(res, right - left + 1)

        return res    

