class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i, j = 0, 0

        while i < len(word) and j < len(abbr):
            if word[i] == abbr[j]:
                i += 1
                j += 1
            elif abbr[j].isalpha() or abbr[j] == "0":
                return False

            else:
                digit = 0
                while j < len(abbr) and abbr[j].isdigit():
                    digit = digit * 10  + int(abbr[j])
                    j += 1 

                i = i + digit

        return i == len(word) and j == len(abbr)                