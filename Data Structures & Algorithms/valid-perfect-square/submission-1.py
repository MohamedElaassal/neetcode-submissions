class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        #brute force solution
        #sqrt
        sqrt = num ** 0.5
        print(sqrt)
        return sqrt.is_integer()

