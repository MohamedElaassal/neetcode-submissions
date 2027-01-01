class Solution:
    def scoreOfString(self, s: str) -> int:
        n = len(s)
        left = 0
        som = 0
        for right in range(1, n):
            som += abs(ord(s[right]) - ord(s[left]))
            left += 1
            right += 1

        return som    
        