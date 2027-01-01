class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        res = square = 0

        for i in range(n):
            seen = set()
            counter = 0
            for j in range(i, n):
                if nums[j] in seen:
                    res += square
                else:
                    seen.add(nums[j])
                    counter += 1
                    square = counter * counter
                    res += square

        return res                    

