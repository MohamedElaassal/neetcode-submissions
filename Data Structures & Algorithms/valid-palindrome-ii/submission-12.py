class Solution:
    def validPalindrome(self, s: str) -> bool:

        l, r = 0, len(s) - 1

        # Normal case
        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                break

        # Already a palindrome
        if l == r:
            return True

        # Edge case 1: Skip left character
        left = l + 1
        right = r

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                break

        if left >= right:
            return True

        # Edge case 2: Skip right character
        left = l
        right = r - 1

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                return False

        return True