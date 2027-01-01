# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        l = [pairs.copy()]
        if len(pairs) == 0:
            return []  

        for i in range(1, len(pairs)):
            key_pair = pairs[i]
            k = key_pair.key
            j = i - 1

            while j >= 0 and pairs[j].key > k:
                pairs[j + 1] = pairs[j]   
                j -= 1

            pairs[j + 1] = key_pair       

            l.append(pairs.copy())        

        return l