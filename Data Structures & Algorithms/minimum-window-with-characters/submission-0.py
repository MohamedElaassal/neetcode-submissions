class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""

        l = 0
        seen = {}
        need = Counter(t)

        have = 0
        required = len(need)

        window = float("inf")
        result = ""

        for r in range(len(s)):
            char = s[r]

            if char in need:
                seen[char] = seen.get(char, 0) + 1

                if seen[char] == need[char]:
                    have += 1

            while have == required:
                if (r - l + 1) < window:
                    window = r - l + 1
                    result = s[l:r + 1]

                left_char = s[l]

                if left_char in need:
                    if seen[left_char] == need[left_char]:
                        have -= 1

                    seen[left_char] -= 1

                l += 1

        return result

