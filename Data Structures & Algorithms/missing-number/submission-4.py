class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums) 
        s1 = int((n + 1) * (n / 2))
        s2 = sum(nums)

        return s1 - s2