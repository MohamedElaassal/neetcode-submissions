class Solution:
    def arrangeCoins(self, n: int) -> int:
        row = 0
        i = 0
        while i <= n:
            row = i
            n -= i
            i += 1

        return row    
