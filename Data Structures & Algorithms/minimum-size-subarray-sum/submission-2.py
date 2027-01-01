class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        window = len(nums)
        l = 0
        total = 0
        for r in range(len(nums)):
            total += nums[r]

            while total >= target and l < len(nums):
                window = min(window, (r - l + 1))
                total -= nums[l]
                l += 1



        if sum(nums) < target: return 0
        else: return window    
