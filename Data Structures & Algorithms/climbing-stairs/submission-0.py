class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        dep = [0] * (n + 1)

        dep[1] = 1
        dep[2] = 2

        for i in range(3, n + 1):
            dep[i] = dep[i - 1] + dep[i - 2]
        return dep[n]     