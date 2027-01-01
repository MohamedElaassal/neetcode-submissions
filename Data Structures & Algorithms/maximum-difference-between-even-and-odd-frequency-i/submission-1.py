class Solution:
    def maxDifference(self, s: str) -> int:
        freq = Counter(s)
        s_without_dupl = list(set(s))

        maxx = float("-inf")

        for i in range(len(s_without_dupl)):
            for j in range(i + 1, len(s_without_dupl)):
                freq_i = freq[s_without_dupl[i]]
                freq_j = freq[s_without_dupl[j]]

                if freq_i % 2 == 1 and freq_j % 2 == 0:
                    maxx = max(maxx, freq_i - freq_j)

                elif freq_i % 2 == 0 and freq_j % 2 == 1:
                    maxx = max(maxx, freq_j - freq_i)

        return maxx