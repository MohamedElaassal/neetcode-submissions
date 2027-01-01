class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:

        pattern_s, s_pattern = {} , {}

        words = s.split(" ")
        if len(pattern) != len(words):
            return False
        for char, word in zip(pattern, words):
            if (char in pattern_s and pattern_s[char] != word) or (word in s_pattern and s_pattern[word] != char):
                return False
            pattern_s[char] = word
            s_pattern[word] = char

        return True    
        