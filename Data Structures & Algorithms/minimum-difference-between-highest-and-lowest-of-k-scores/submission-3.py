class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
       #nums = [2,5,3,1,6,3], k = 3
        nums.sort()
        #nums = [1,2,3,3,5,6]
        res = nums[k-1]
        idx1, idx2 = 0, k-1
        while idx2 < len(nums):
            res = min(res, nums[idx2] - nums[idx1])
            idx1 += 1
            idx2 += 1

        return res    

