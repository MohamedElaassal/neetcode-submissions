class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
      l = []
      nums.sort()
      print(nums)
      
      for i in range(len(nums) - 2):
        left, right = i + 1 , len(nums) - 1
        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s == 0:
                if [nums[i] , nums[left] , nums[right]] not in l:
                  l.append([nums[i] , nums[left] , nums[right]])
                right -= 1
                left += 1
            elif s > 0:
                right -= 1
            else:
                left +=1   
      return l