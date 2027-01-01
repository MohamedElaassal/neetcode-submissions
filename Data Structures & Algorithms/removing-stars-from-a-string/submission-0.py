class Solution:
    def removeStars(self, s: str) -> str:
        stack = []

        for c in s:
            if c != "*":
                stack.append(c)

            else:
                stack.pop()    
        
        new_s = ""

        for char in stack:
            new_s += char

        return new_s
