class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)

        sorted_dict = dict(sorted(freq.items(), key=lambda item:item[1], reverse=True))

        print(sorted_dict)

        return list(sorted_dict.keys())[:k]