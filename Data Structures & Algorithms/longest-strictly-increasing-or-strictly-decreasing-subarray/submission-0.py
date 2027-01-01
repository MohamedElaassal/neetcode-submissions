class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        maxx = 1
        maxx1 = greater = smaller = 1
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                greater += 1
                maxx1 = max(greater, smaller)
                smaller = 1

            elif nums[i] < nums[i - 1]:
                smaller += 1
                maxx1 = max(smaller, greater)
                greater = 1
            else:
                greater = smaller = maxx1 = 1        
            maxx = max(maxx, maxx1)    
        return maxx