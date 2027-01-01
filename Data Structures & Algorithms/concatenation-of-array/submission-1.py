class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
       n = len(nums)
       out = [0] * (2 * n)
       i, j = 0, 0
       while i < n or j < (n*2):
            if j >= n:
                out[j] = nums[j - i]
            else:
                out[j] = nums[i]
                i += 1
            j += 1  
       return out            
