class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = []
        for l in logs:
            if l == "./" or (l == "../" and not stack):
                continue
            elif l == "../" and stack:
                stack.pop()
            else:
                stack.append(l)


        return len(stack)                
