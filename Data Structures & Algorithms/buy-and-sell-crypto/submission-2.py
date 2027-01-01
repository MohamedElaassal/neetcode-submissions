class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        max_p = 0

        for right in range(1, len(prices)):
            s = prices[right] - prices[left]
            if s < 0:
                left = right

            else:
                max_p = max(max_p, s)

        return max_p            


