class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)

        for strr in strs:
            freq = [0] * 26
            for c in strr:
                freq[(ord(c) - ord('a'))] += 1
            dic[tuple(freq)].append(strr)
        return list(dic.values())       