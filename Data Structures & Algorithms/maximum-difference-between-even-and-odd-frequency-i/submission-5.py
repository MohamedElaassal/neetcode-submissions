class Solution:
    def maxDifference(self, s: str) -> int:
        hash_map = Counter(s)
        res = float("-inf")

        for odd in hash_map.values():
            if odd % 2 == 0: continue
            for even in hash_map.values():
                if even % 2: continue

                res = max(res, odd - even)    



        return res



