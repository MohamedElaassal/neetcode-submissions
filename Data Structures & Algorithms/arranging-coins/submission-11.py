class Solution:
    def arrangeCoins(self, n: int) -> int:

        left = 0
        right = n - 1

        res = 1
        
        while left <= right:
            mid = (left + right) // 2
            coins = (mid * (mid + 1) / 2)

            if coins > n:
                right = mid - 1

            else:
                left = mid + 1
                res = max(res, mid)

        return res        

        