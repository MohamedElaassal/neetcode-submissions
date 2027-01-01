class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        #brute force solution
        #sqrt


        for i in range(1, num + 1):
            sq = i * i
            if sq > num: 
                return False
            elif sq == num:
                return True    

