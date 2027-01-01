class Solution:
    #this helper function is for rotating an array
    def helper(self, array, left, right):
        while left < right:
            array[left], array[right] = array[right], array[left]
            left += 1
            right -= 1


    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k %= n
        self.helper(nums, 0, n-1)
        self.helper(nums, 0, k-1)
        self.helper(nums, k, n-1)

        print(nums)


        