class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        left = right = 0 
        lenght = 0
        while right < len(nums):
            if nums[right] != 1:
                right += 1
                left = right
                continue
            lenght = max(lenght, right - left + 1) 
            right += 1  

        return lenght        