class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        elements = []
        n = len(nums)
        freq = {}
        for i in range(n):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        for i in range(n):
            if freq[nums[i]] > (n/3) and nums[i] not in elements:
                elements.append(nums[i])
        
        return elements          