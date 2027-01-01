from math import ceil
class Solution:

    def helper(self, piles, m):
        s = 0
        for p in piles:
            s += (ceil(p / m))

        return s    

    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l, r = 1, max(piles)
        out = 0
        while l <= r:
            m = (l + r) // 2

            res = self.helper(piles, m)
            if res > h:
                l = m + 1

            else:
                out = m   
                r = m - 1
        return out