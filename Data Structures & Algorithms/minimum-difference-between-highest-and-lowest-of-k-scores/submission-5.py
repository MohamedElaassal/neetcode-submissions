class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        #nums = [2, 5, 3, 1, 6, 3], k = 3
        nums.sort()

        #nums = [1, 2, 3, 3, 5, 6]

        l = 0
        res = max(nums)
        
        for r in range(k-1, len(nums)):
            score = nums[r] - nums[l]
            res = min(res, score)
            l += 1

        return res    