class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq = Counter(arr)
        distincts = []

        for key in freq.keys():
            if freq[key] == 1:
                distincts.append(key)

        if len(distincts) < k:
            return ""        

        return str(distincts[k-1])
        