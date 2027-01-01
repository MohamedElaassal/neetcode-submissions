class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = counter = 0
        
        for n in nums:
            if n: 
                counter += 1
            else:
                counter = 0    
            res = max(res, counter)

        return res    