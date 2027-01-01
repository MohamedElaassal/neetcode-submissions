class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        eme = 0

        for num in nums:
            eme ^= num
        return eme    