class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        leftS, rightS = 0, sum(nums)

        for i in range(len(nums)):
            if leftS == rightS - nums[i]:
                return i

            leftS += nums[i]    
            rightS -= nums[i]

        return -1      
