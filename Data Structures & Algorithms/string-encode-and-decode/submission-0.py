class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        data = []

        for s in strs:
            data.append(str(len(s)) + "?" + s)
        ans = "".join(data)
        return ans

    def decode(self, s: str) -> List[str]:
        idx = 0
        n = len(s)
        ans = []
        while idx < n:
            j = idx
            while s[j] != "?":
                j += 1
            lenword = int(s[idx:j])
            word = s[j+1:j + lenword + 1]
            ans.append(word)
            idx = j + lenword + 1
        return ans    
