class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = {
            "}" : "{",
            "]" : "[",
            ")" : "("
        }
        stack = []
        #s = "([{}])"
        for c in s:
            if c not in hash_map.keys():
                stack.append(c)

            else:
                if not stack or hash_map[c] != stack.pop():
                    return False

        return len(stack) == 0                             
