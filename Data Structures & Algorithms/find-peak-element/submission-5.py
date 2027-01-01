class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
      #if there are multiple ones, return any of them

      # a = x,[4,2,3,1]  -> we have to greater elements (4,3), we should return just one of them
    
    #[1,2,3,1], if 1 > leftn and 1 > rightn, return 1
    # time complexity of O(n), while n is the length of the array
    # Space complexity of O(1)


    #[1,2,3,4],r 

        for i in range(len(nums)):
            if (i - 1 < 0 or nums[i] > nums[i - 1]) and ( i + 1 == len(nums) or nums[i] > nums[i + 1]):
                return i

        return -1        



        