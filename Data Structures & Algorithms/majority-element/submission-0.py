class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = Counter(nums)
        uniq = set(nums)
        print(freq)
        most = 0
        
        for i in nums:
            if freq[i] > (len(nums) / 2):
                most = i

        return most