class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        arr = [0] * len(nums)
        i = 0
        while i < n:
            arr[i * 2] = nums[i]
            arr[i * 2 + 1] = nums[i + n]   
            i += 1 
            

        return arr