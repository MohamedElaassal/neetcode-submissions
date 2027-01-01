class Solution:
    def countBits(self, n: int) -> List[int]:
      out = []
      for i in range(n + 1):
        counter = 0
        while i:
          i &= (i - 1)
          counter += 1
        out.append(counter)
      return out      