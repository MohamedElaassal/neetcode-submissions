class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        out = []

        for i in range(len(words)):
            for j in range(len(words)):
                if i == j: continue

                if words[j] in words[i] and words[j] not in out:
                    out.append(words[j])

        return out                