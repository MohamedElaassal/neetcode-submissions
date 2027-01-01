class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        ele = 0

        for n in nums:
            ele ^= n

        return ele              