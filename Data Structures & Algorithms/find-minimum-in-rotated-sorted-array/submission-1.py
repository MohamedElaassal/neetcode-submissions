class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0]
        l, r = 0, len(nums) - 1

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
            m = (r + l) // 2
            res = min(res, nums[m])
            if nums[l] <= nums[m]:
                #search in left
                l = m + 1
            else:
                r = m - 1
                #search in the right
        return res            
