class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        seen = set()

        for i in range(1, len(nums) + 1):
            seen.add(i)


        for n in nums:
            if n in seen:
                seen.remove(n)
        

        return list(seen)
