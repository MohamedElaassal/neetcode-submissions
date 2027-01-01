class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = {
            "[":"]",
            "(":")",
            "{":"}",
        }
        stack = []
        for c in s:
            if c in hash_map.keys():
                stack.append(c)
                continue    

            else:
                if not stack or c != hash_map[stack.pop()]:
                    return False
                    
        return len(stack) == 0
        