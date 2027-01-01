class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        word3 = []         

        id1, id2 = 0, 0

        while id1 < len(word1) and id2 < len(word2):
            word3.append(word1[id1])
            word3.append(word2[id2])
            id1 += 1
            id2 += 1

        if id1 < len(word1):
            word3.extend(word1[id1:])
        if id2 < len(word2):
            word3.extend(word2[id2:])

        return "".join(word3)    