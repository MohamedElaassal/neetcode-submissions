class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        out = [0] * n
        for i,v in enumerate(temperatures):
            while stack and v > stack[-1][0]:
                stackV, stackIdx = stack.pop()
                out[stackIdx] = i - stackIdx

            stack.append([v,i])

        return out        