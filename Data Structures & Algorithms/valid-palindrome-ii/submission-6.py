class Solution:
    def validPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        # Find the first mismatch
        while left <= right:
            if s[left] != s[right]:
                break
            left += 1
            right -= 1

        # Already a palindrome
        if left >= right:
            return True

        # Save the mismatch positions
        l, r = left, right

        # Case 1: delete the right character
        left, right = l, r - 1
        while left <= right:
            if s[left] != s[right]:
                break
            left += 1
            right -= 1
        else:
            return True

        # Case 2: delete the left character
        left, right = l + 1, r
        while left <= right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1

        return True