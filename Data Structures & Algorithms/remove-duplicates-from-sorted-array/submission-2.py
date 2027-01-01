class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set()

        for n in nums[:]:
            if n in seen:
                continue
            else:
                seen.add(n)
        nums[:] = sorted(seen)
        return len(seen)            
        