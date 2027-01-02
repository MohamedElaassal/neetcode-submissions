class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        freq = Counter(nums)

        for item in freq.values():
            if item % 2 != 0:
                return False

        return True        