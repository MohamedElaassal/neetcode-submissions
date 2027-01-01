class Solution:
    def scoreOfString(self, s: str) -> int:
        somme = 0
        for i in range(1, len(s)):
            value = abs(ord(s[i]) - ord(s[i-1]))
            somme += value

        return somme    

        
        