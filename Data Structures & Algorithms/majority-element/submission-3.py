class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = Counter(nums)
        length = len(nums)
        print(freq)
        for n in nums:
            if freq[n] > (length / 2):
                return n
        return nums[-1]
        