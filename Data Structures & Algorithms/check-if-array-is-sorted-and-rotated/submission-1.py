class Solution:
    def check(self, nums: List[int]) -> bool:
        left = 0
        n = len(nums)
        N = len(nums) * 2
        res = 0
        #[3,4,5,1,2 , 3,4,5,1,2]
        #n = 5 , N = 10
        for right in range(1, N):
            if nums[(right - 1) % n] <= nums[right % n]:
                res = max(res, right - left + 1)
            else:
                left = right

        return res == len(nums)        
                    

