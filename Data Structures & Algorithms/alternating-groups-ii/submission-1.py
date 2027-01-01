class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        pass

        N = len(colors)
        l = 0
        res = 0
        for r in range(1, N + k - 1):
            if colors[r % N] == colors[(r - 1) % N]:
                l = r
            if r - l + 1 >= k:
                l += 1
                res += 1


        return res        
