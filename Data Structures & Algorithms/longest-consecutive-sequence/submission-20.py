class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        new = set(nums)
        maxx = 0
        counter = 0
        for i in new:
            if (i - 1) not in new:
                counter = 1
                while (i + counter) in new:   
                    counter += 1
                maxx = max(maxx, counter)

        return maxx    