class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        c1 = Counter(s1)
        c2 = Counter(s2[:len(s1)])

        for r in range(len(s1), len(s2)):
            if c1 == c2:
                return True

            c2[s2[r]] += 1    
            c2[s2[l]] -= 1

            if c2[s2[l]] == 0:
                del c2[s2[l]] 
            l += 1

        return c1 == c2    