class Solution:
    def mySqrt(self, x: int) -> int:
        i, j = 0, 0
        while i <= x//2 and j < x:
            j = i * i
            if j < x:
                i += 1
                if (i * i) > x:
                    return i - 1
        return i    
        