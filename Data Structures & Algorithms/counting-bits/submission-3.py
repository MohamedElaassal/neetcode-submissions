class Solution:
    def countBits(self, n: int) -> List[int]:
        out = []

        for i in range(n+1):
            freq = 0
            while i:
                i &= (i-1)
                freq += 1
            out.append(freq)

        return out    
        