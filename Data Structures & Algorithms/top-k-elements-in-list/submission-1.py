class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """ Input : nums = [1,2,2,3,3,3], k = 2
          3 --> 3 times
          2 --> 2 times
          1 --> 1
          [1,5,2,3,3,4,4,4]

        Output: [2,3] 
        """
        freq = {}
        for n in nums:
          if n in freq:
            freq[n] += 1
          else:
            freq[n] = 1

        keys = [k for k, v in sorted(freq.items(), key=lambda x: -x[1])]
        
        return keys[:k]      

