class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0
        hash_m = {}
        res = 0
        for right in range(len(s)):
            hash_m[s[right]] = hash_m.get(s[right], 0) + 1

            while (right - left + 1 ) - max(hash_m.values()) > k:
                hash_m[s[left]] -= 1
                left += 1

            res = max(res, right - left + 1)

        return res    