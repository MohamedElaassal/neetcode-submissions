class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq1 = Counter(s)
        freq2 = Counter(t)

        return freq1 == freq2

   