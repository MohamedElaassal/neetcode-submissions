class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        profit = 0
        for right in range(1, len(prices)):
            if prices[left] > prices[right]:
                left = right
            profit = max(profit, prices[right] - prices[left] + profit)
            left = right
        return profit    