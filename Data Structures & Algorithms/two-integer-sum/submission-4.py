class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        """ 
          hash_map = {
          0 : 4,
          1 : 5,
          2 : 6
          }
       """

        for index, item in enumerate(nums): 
            diff = target - nums[index]
            if diff in hash_map:
                return [hash_map[diff], index]
            else:
                hash_map[item] = index
        return []           