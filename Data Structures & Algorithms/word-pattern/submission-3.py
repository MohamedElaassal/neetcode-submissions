class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        pattern_s, s_pattern = {}, {}
        
        words = s.split(" ")

        if len(pattern) != len(words):
            return False

        for i,j in zip(pattern, words):
            if (i in pattern_s and pattern_s[i] != j) or (j in s_pattern and s_pattern[j] != i):
                return False

            
            pattern_s[i] = j
            s_pattern[j] = i

        return True        


        