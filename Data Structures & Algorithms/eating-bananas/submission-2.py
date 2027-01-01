from math import ceil
class Solution:
    def helper(self, piles: List[int], mid: int) -> int:
      s = 0
      for p in piles:
        s += (ceil(float(p) / mid))

      return s


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
      left, right = 1, max(piles)
      res = 0
      ret = 0
      while left <= right:
        mid = (left + right) // 2
        res = self.helper(piles, mid)
        if res <= h:
          ret = mid
          right = mid - 1
        else :
          left = mid + 1

      return ret    