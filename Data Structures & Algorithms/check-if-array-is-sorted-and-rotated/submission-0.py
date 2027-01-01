class Solution:
    def check(self, nums: List[int]) -> bool:
        n = len(nums)
        counter = 1
        
        for i in range(1, 2 * n):
            if counter == n:
                return True            
            if nums[ (i-1) % n ] <= nums[ i % n ]:
                counter += 1
            else:
                counter = 1

        return n == 1