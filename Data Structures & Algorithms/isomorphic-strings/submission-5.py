class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        ST, TS = {}, {}

        for i, j in zip(s, t):
            if (j in TS and TS[j] != i) or (i in ST and ST[i] != j):
                return False   
            ST[i] = j
            TS[j] = i

        return True    