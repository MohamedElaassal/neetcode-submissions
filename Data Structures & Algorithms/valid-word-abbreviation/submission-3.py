class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i, j = 0, 0

        while i < len(word) and j < len(abbr):
            if not abbr[j].isdigit() and word[i] != abbr[j]:
                return False

            elif abbr[j] == "0":
                return False

            elif abbr[j].isdigit():
                number = 0
                while j < len(abbr) and abbr[j].isdigit():
                    number = number * 10 + int(abbr[j])
                    j += 1
                i += number
            else:
                i += 1    
                j += 1    

        return i == len(word) and j == len(abbr)                     
