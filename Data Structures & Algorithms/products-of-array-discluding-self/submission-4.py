class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left = [0] * len(nums)
        left[0] = nums[0]
        right = [0] * len(nums)
        right[-1] = nums[-1]
        n = len(nums)
        out = [0] * len(nums)

        for i in range(1, len(nums)):
            left[i] = left[i - 1] * nums[i]

        for i in range(len(nums) - 2, -1, -1):
            right[i] = right[i + 1] * nums[i]

        out[0] = right[1]
        out[-1] = left[n - 2]
        for i in range(1, n - 1):
            out[i] = left[i - 1] * right[i + 1]



        return out