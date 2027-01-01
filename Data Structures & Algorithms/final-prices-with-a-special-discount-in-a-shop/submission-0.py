class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        out = prices
        left = 0

        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                if prices[i] >= prices[j]:
                    out[i] = prices[i] - prices[j]
                    break


        return out            

