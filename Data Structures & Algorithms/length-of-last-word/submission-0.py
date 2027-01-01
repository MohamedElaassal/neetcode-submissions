class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        counter = 0
        for i in range(len(s) - 1, -1 ,-1):
            if counter > 0 and s[i] == " ":
                break
            elif s[i] == " ":
                continue
            else:
                counter += 1

        return counter        
        