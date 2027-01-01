class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i, j = 0, 0


        while i < len(word) and j < len(abbr):
            if word[i] == abbr[j]:
                i += 1
                j += 1
            elif abbr[j] == "0" or (not abbr[j].isdigit() and word[i] != abbr[j]):
                return False

            elif abbr[j].isdigit():
                digit = 0
                while j < len(abbr) and abbr[j].isdigit():
                    digit = digit * 10 + int(abbr[j])
                    j += 1 
                i += digit    

        return i == len(word) and j == len(abbr)                   