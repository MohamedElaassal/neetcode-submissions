class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        #s = "coachingding", t = "coding"
        left = 0
        right = 0

        while left < len(t) and right < len(s):
            if t[left] == s[right]:
                left += 1
            right += 1

        if left < len(t):
            return len(t[left:])
        elif left == len(t):
            return 0                