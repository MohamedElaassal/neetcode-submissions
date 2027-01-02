class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        freq = defaultdict(int)
        res = 0

        for n in nums:
            if n in freq:
                res += freq[n]
            freq[n] += 1

        return res            