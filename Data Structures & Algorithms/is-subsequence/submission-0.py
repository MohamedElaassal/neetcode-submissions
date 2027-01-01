class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        left = 0

        for right in t:
            if left < len(s) and s[left] == right:
                left += 1

        return left == len(s)         