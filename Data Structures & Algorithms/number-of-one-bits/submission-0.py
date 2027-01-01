class Solution:
    def hammingWeight(self, n: int) -> int:
        counter = 0
        while n: 
            n = n & (n - 1)
            counter += 1
        return counter  
        #Space Complexity : O(1) , time Complexity : O(n), n is the number of ones in the binary  
            