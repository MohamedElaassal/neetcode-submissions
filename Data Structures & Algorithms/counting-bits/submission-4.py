class Solution:
    def countBits(self, n: int) -> List[int]:
        out = [0] * (n+1)
        offset = 1

        for i in range(1, n+1):
            if  i == offset * 2:
                offset = i 
            out[i] = out[i-offset] + 1

        return out 