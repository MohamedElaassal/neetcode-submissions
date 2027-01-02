class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        exist = set()

        for n in nums:
            if n in exist:
                exist.remove(n)

            else:
                exist.add(n)

        return len(exist) == 0            