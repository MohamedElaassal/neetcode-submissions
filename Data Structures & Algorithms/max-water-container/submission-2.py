class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        maxx = 0
        while left < right:
            distance = right - left
            water = min(heights[right], heights[left])
            maxx = max(maxx, distance * water)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return maxx            