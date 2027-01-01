class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      left, right = 0, len(nums) - 1

      arr = []
      for i,x in enumerate(nums):
          arr.append([x,i]) 

      arr.sort()    

      while left < right:
        s = arr[left][0] + arr[right][0]
        if s == target:
            if arr[right][1] < arr[left][1]:
                return [arr[right][1], arr[left][1]] 
            return [arr[left][1], arr[right][1]]
        elif s > target :
            right -= 1
        else:
            left += 1
      return []            