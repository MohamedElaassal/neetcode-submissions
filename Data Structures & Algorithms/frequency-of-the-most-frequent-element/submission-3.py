class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        #nums = [1,4,8,13], k = 5

        #first thing: we should sort the array, we got something like 
        #nums = [1,4,8,13], k = 5

        #total and windwow
        nums.sort()

        total = res = 0
        left = 0

        for right in range(len(nums)):
            total += nums[right]
            while left < len(nums) and nums[right] * (right - left + 1) > total + k:
                total -= nums[left]
                left += 1

            res = max(res, right - left + 1)
        return res    