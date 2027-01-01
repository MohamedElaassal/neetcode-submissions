class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        maxx = maxInc = maxDec = 1



        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                maxInc += 1
                maxDec = 1

            elif nums[i] < nums[i - 1]:
                maxDec += 1
                maxInc = 1

            else:
               maxInc = maxDec = 1

            maxx = max(maxx, maxInc, maxDec)

        return maxx        

