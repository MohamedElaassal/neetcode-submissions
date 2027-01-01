class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        maxx = 0

        for right in range(len(prices)):
            if prices[left] > prices[right]:
                left = right
            maxx = max(maxx, prices[right] - prices[left])

        return maxx        