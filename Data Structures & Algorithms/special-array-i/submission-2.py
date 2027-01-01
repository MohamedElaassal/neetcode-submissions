class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:

        left, right = 0, 1

        while right < len(nums):
            if (nums[left] % 2 == 0 and nums[right] % 2 == 0) or (nums[left] % 2  and nums[right] % 2) :
                return False
            left += 1
            right += 1

        return True            