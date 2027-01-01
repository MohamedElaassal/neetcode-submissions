class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #if they don't have the same size so they're not anagrams
        if len(s) != len(t):
            return False
        freq1 = Counter(s)       
        freq2 = Counter(t)

        return freq1 == freq2       