class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set()

        for n in nums[:]:
            if n in seen:
                nums.remove(n)
            else:
                seen.add(n)

        return len(nums)            
        