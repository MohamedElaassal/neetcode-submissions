class Solution:
    def hammingWeight(self, n: int) -> int:

        bin = format(n, 'b')
        counter = 0
        for char in bin:
            if char == "1":
                counter += 1



        return counter        

