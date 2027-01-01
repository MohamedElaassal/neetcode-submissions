class Solution:
    def countBits(self, n: int) -> List[int]:
     
          nums = []
          for i in range(n + 1): #stop in n-1
             j = i
             counter = 0
             while j:
                j = j & (j - 1)
                counter += 1
             nums.append(counter)
          return nums      