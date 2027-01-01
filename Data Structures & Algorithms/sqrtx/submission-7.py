class Solution:
    #brute force in 8min
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x

        while left <= right:
            mid = (left + right) // 2
            sqrt = mid * mid
            if sqrt == x:
                return mid
            elif sqrt > x:
                right = mid - 1
            else:
                left = mid + 1
        if sqrt > x:
            return mid - 1
        else:
            return mid                    



