class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()

        left = 0
        minn = nums[k-1]
        for right in range(k-1, len(nums)):

            minn = min(minn, nums[right] - nums[left])
            left += 1

        return minn     


