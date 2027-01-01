class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        #s = "coachingding", t = "coding"
        right = left = 0

        while left < len(t) and right < len(s):
            if t[left] == s[right]:
                left += 1

            right += 1


        return len(t[left:])        
