class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 1:
            return 1
        for i in range(x + 1):
            sqrt = i * i
            if sqrt > x:
                return i - 1

        return 0         


