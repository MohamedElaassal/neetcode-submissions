class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        out = [0] * n
        for i,v in enumerate(temperatures):
            while stack and v > stack[-1][0]:
                out[stack[-1][1]] = i - stack[-1][1]
                stack.pop()

            stack.append([v,i])

        return out        