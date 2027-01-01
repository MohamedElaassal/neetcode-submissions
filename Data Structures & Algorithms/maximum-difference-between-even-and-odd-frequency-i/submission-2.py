class Solution:
    def maxDifference(self, s: str) -> int:
        freq = Counter(s)
        s_without_dupl = list(set(s))

        maxx = float("-inf")

        for odd in freq.values():
            if odd % 2 == 0:
                continue
            for even in freq.values():
                if even % 2 == 1:
                    continue
                maxx = max(maxx, odd - even)        
        return maxx        