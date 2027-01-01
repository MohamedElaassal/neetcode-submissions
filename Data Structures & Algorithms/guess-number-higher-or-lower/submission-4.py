# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        left, right = 0, n - 1
        if n <= 1:
            return n

        while left <= right:
            m = (left + right) // 2 
            Ithink = guess(m) 
            if Ithink == 0:
                return m
            elif Ithink == -1:
                right = m - 1
            else:
                left = m + 1  
        
        return m + 1          
