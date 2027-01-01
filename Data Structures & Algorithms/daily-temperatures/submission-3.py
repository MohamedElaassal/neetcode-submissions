class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
          out = [0] * len(temperatures)   

          stack = [] #pairs: index, value

          for i, v in enumerate(temperatures):
            while stack and v > stack[-1][1]:
                idx, value = stack.pop()
                out[idx] = i - idx

            stack.append([i,v])

          return out