class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        out = [0] * n
        stack = [] #idx, value
        
        for i, v in  enumerate(temperatures):
            while stack and stack[-1][1] < v:
                idx, value = stack.pop()
                out[idx] = i - idx 
            stack.append([i,v])

        return out            