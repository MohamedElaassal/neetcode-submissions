class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left, right, out = [0] * n, [0] * n, [0] * n

        left[0] = nums[0]
        right[n-1] = nums[n-1]


        for i in range(1,n):
            left[i] = nums[i] * left[i-1]
            right[n-i-1] = nums[n-i-1] * right[n-i] 

        out[0], out[n-1] = right[1], left[n-2]
        for i in range(1,n-1):
            out[i] = left[i-1] * right[i+1]
        return out

