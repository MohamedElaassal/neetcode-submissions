class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = []
        for log in logs:
            if not stack and log == "../":
                continue 
            elif stack and log == "../":
                stack.pop()
            elif log == "./":
                continue
            else:
                stack.append(log)
        return len(stack)               
        