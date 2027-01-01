class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums) 
        out = [0] * n 
        left = [0] * n 
        right = [0] * n 

        left[0] = nums[0]
        right[n-1] = nums[n-1]
        for i in range(1, n):
            left[i] = left[i-1] * nums[i]
            right[n-i-1] = right[n-i] * nums[n-i-1] 

        out[0] = right[1]    
        out[-1] = left[-2]    

        for i in range(1, n-1):
            out[i] = right[i+1] * left[i-1]

        return out        