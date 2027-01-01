class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #problem understanding: 
        left = 0
        result = 0
        for right in range(len(prices)):
            if prices[right] < prices[left]:
                left = right

            result = max(result, prices[right] - prices[left])

        return result       