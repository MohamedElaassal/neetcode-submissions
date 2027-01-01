class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        left, right, out = 0, len(nums) - 1, []

        while left <= right:
            right_square = nums[right] * nums[right]
            left_square = nums[left] * nums[left]
            if left_square < right_square:
                out.append(right_square)
                right -= 1
            else:
                out.append(left_square)     
                left += 1

        return out[::-1]