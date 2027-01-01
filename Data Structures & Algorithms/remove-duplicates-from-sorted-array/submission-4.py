class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set()
        k = 0
        for n in nums:
            if n not in seen:
                seen.add(n)
                k += 1

        print(seen)        
        nums[:] = sorted(seen)
        
        return k     