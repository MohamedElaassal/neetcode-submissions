class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """ Input : nums = [1,2,2,3,3,3], k = 2
          3 --> 3 times
          2 --> 2 times
          1 --> 1
          [1,5,2,3,3,4,4,4]

        Output: [2,3] 
        """

        hash_map = {}
        for i in nums:
           hash_map[i] = hash_map.get(i,0) + 1
        
        sorted_dict = (
            sorted(hash_map.items(), key=lambda item: item[1], reverse=True)
            )
        return [key for key, value in sorted_dict[:k]]          