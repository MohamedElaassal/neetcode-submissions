class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        res = 0
        hash_map = {}
        for right in range(len(s)):
            hash_map[s[right]] = hash_map.get(s[right], 0) + 1

            while (right - left + 1) - max(hash_map.values()) > k:
                hash_map[s[left]] -= 1
                left += 1

            res = max(res, right - left + 1)

        return res    