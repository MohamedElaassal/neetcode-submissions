class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        left, right = 0, 1
        n = len(nums)

        while right < len(nums):
            if nums[left] % 2 == nums[right] % 2:
                return False
            left += 1
            right += 1    

        return True            