class Solution:
    def isValid(self, s: str) -> bool:
        #first thing, we need to map closing brackets into their opening brackets 
        dic = {
            '[' : ']',
            '{' : '}',
            '(' :  ')' 
        } 
        stack = []
        for c in s:
            if c in dic.keys():
                stack.append(c)

            else:
                if not stack or c != dic[stack.pop()]:
                    return False

        return len(stack) == 0             

