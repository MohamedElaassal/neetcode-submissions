class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (2 * n)
        j, i = 0, 0
        while i < (n*2) and j < n:
            ans[i] = nums[j]
            i += 1
            if i == n:
                j = 0
            else:    
                j += 1
        return ans
