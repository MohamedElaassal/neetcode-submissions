class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        out = [0] * n
        for i in range(n):
            out[(i + k) % n] = nums[i]


        nums[:] = out    



        