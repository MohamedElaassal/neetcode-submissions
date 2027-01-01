class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        elem = 0
        for n in nums:
            elem ^= n

        return elem     