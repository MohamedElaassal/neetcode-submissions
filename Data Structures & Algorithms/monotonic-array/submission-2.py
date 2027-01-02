class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        n = len(nums)
        increasing = False
        decreasing = False

        if n == 1: return True

        for i in range(1, n):
            if nums[i] == nums[i - 1]:
                if i == n - 1 and not increasing and not decreasing:
                    increasing = True
                else:
                    continue
            if nums[i] > nums[i - 1] :
                decreasing = True
            if nums[i] < nums[i - 1]:
                increasing = True    
        

        return (increasing and not decreasing) or (decreasing and not increasing)