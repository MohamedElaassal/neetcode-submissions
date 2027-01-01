class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        c1 = Counter(s1)
        c2 = Counter(s2[:len(s1)])



        left = 0
        for right in range(len(s1),len(s2)):
            if c1 == c2:
                return True
            c2[s2[right]] = c2.get(s2[right], 0) + 1

            c2[s2[left]] -= 1
            if c2[s2[left]] == 0:
                del c2[s2[left]]

            left += 1

        return c1 == c2        