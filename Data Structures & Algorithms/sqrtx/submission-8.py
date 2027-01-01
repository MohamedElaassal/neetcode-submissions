class Solution:
    #brute force in 8min
    def mySqrt(self, x: int) -> int:
        left, right = 0, x

        while left <= right:
            mid = (left + right) // 2
            
            sqrt = mid * mid 

            if sqrt == x:
                return mid

            elif sqrt > x:
                right = mid - 1

            else:
                left = mid + 1


        if sqrt < x:
            return mid
        else:
            return mid - 1                    


