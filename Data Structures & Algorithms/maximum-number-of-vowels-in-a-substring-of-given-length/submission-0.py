class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        vowels = ['a', 'e', 'i', 'o', 'u']
        l = 0
        maxx = 0
        counter = 0
        for r in range(len(s)):
            if s[r] in vowels:
                counter += 1
            if (r - l + 1) >= k:
                maxx = max(maxx, counter)
                if s[l] in vowels:
                    counter -= 1
                l += 1

        return maxx